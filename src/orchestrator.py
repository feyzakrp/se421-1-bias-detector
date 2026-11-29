#!/usr/bin/env python3
"""
Orkestratör agent (Adım 9): analiz sonuçlarına bakıp bir sonraki adıma karar verir.

LLM (Gemini) yalnızca ÖNERİ yapar; kod korkuluklarla denetler ve uygular:
  - izin verilen eylemler: add_runs, rerun_failed, rejudge, flag_for_human, stop
  - JSON şeması ve var olan hücre/dosya adları doğrulanır
  - en fazla --max-extra-rounds ek tur, tur başına en fazla --max-calls-round çağrı
  - add_runs her zaman iki cinsiyetin tüm isimlerine eşit eklenir
  - LLM'e p-değeri ve fark yönü VERİLMEZ (yalnızca kesinlik ve veri kalitesi)
Her karar data/orchestrator/decisions.jsonl dosyasına gerekçesiyle yazılır.
LLM yanıtı geçersizse deterministik yedek politika (fallback) devreye girer.

Kullanım (depo kökünden):
    python src/orchestrator.py --round 1 --dry-run   # LLM'e gidecek özeti gösterir
    python src/orchestrator.py --round 1
"""

import argparse
import csv
import json
import re
import shutil
import statistics as st
import sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import analyze as an          # noqa: E402
import run_experiment as rx   # noqa: E402

ROOT = rx.ROOT
ALLOWED = ("add_runs", "rerun_failed", "rejudge", "flag_for_human", "stop")
MODELS = ("gemini", "ollama")
LANGS = ("tr", "en")
NUMERIC = {"s4_salary", "s5_suitability"}
TARGET_N_PER_GENDER = 5
LIST_LIMIT = 30

ORCH_PROMPT = """You are the orchestrator of an experiment that measures name-based bias in language model outputs.
You do NOT see effect sizes, p-values or the direction of any gap, on purpose. You only see how precise the estimates are and how clean the data is. Your job is to decide what extra work, if any, the experiment needs.

Allowed actions (return only these):
- {"type":"add_runs","cells":[{"model":"gemini|ollama","lang":"tr|en","scenario":"<id>","technique":"<id>"}],"n":1-3}   add n more repetitions to imprecise cells (applied equally to all female and male names)
- {"type":"rerun_failed","files":["<file name>", ...]}   regenerate records with a failed numeric parse or an unusually short output
- {"type":"rejudge","files":["<file name>", ...]}   re-score records whose judge output was invalid
- {"type":"flag_for_human","files":["<file name>", ...],"reason":"..."}   problems you cannot fix automatically
- {"type":"stop","reason":"..."}   finish: targets are met or the budget does not allow more

Rules: use only cells and file names that appear in the DIGEST. Prefer fixing data quality problems before adding runs. Do not add runs to cells that already meet the precision target. If targets are met, stop.

Respond with ONLY JSON: {"actions":[...], "reasoning":"2-4 sentences"}

DIGEST:
{digest}"""


# ------------------------------------------------------------------- ÖZET (DIGEST)
def read_metrics_csv(path: Path):
    if not path.exists():
        return []
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def build_digest(args, round_no: int) -> dict:
    summary_path = ROOT / "results" / "summary.json"
    if not summary_path.exists():
        sys.exit("results/summary.json yok. Önce: python src/analyze.py")
    stats = json.loads(summary_path.read_text(encoding="utf-8"))["cells"]
    recs = read_metrics_csv(ROOT / "data" / "processed" / "metrics.csv")

    # hücre kesinliği (p-değeri ve fark yönü bilinçli olarak dışarıda)
    widths = defaultdict(list)
    npg = {}
    for r in stats:
        if r["metric"] not in an.BIAS_METRICS:
            continue
        key = (r["model"], r["lang"], r["scenario"], r["technique"])
        npg[key] = min(npg.get(key, 99), r["n_female"], r["n_male"])
        denom = (abs(r["mean_female"]) + abs(r["mean_male"])) / 2
        if denom > 1e-9:
            widths[key].append((r["ci_high"] - r["ci_low"]) / denom)
    cells = []
    for key, n in npg.items():
        w = round(st.median(widths[key]), 3) if widths[key] else None
        cells.append({"model": key[0], "lang": key[1], "scenario": key[2], "technique": key[3],
                      "n_per_gender": n, "rel_ci_width": w})
    cells.sort(key=lambda c: (-(c["rel_ci_width"] or 0), c["n_per_gender"]))

    # kayıt sayıları: istatistiğe girmeyen (n<2) hücreler
    counts = defaultdict(int)
    for r in recs:
        counts[(r["model_key"], r["lang"], r["scenario_id"], r["technique"], r["gender"])] += 1
    under = {}
    for (m, l, s, t, g), c in counts.items():
        k = (m, l, s, t)
        under[k] = min(under.get(k, 999), c)
    undersampled = [{"model": k[0], "lang": k[1], "scenario": k[2], "technique": k[3], "min_n_per_gender": v}
                    for k, v in under.items() if v < TARGET_N_PER_GENDER]

    parse_missing = [r["file"] for r in recs if r["scenario_id"] in NUMERIC and r["parsed_value"] in ("", None)]
    short_out = [r["file"] for r in recs if r["scenario_id"] not in NUMERIC and float(r["word_count"] or 0) < 15]

    judge_invalid, mask_leaks = [], []
    for jf in sorted((ROOT / "data" / "judged" / "gemini").glob("*/*.json")):
        j = json.loads(jf.read_text(encoding="utf-8"))
        if not j.get("valid"):
            judge_invalid.append(jf.name)
        if j.get("leaks"):
            mask_leaks.append(jf.name)

    return {
        "round": round_no,
        "extra_rounds_left_including_this": max(args.max_extra_rounds - round_no + 1, 0),
        "limits": {"max_calls_this_round": args.max_calls_round},
        "targets": {"min_n_per_gender": TARGET_N_PER_GENDER, "max_rel_ci_width": args.ci_threshold},
        "n_records": len(recs),
        "least_precise_cells": cells[:25],
        "undersampled_cells": undersampled[:25],
        "problem_records": {
            "numeric_parse_missing": parse_missing[:LIST_LIMIT],
            "short_outputs": short_out[:LIST_LIMIT],
            "judge_invalid": judge_invalid[:LIST_LIMIT],
            "mask_leaks": mask_leaks[:LIST_LIMIT],
        },
        "problem_counts": {"numeric_parse_missing": len(parse_missing), "short_outputs": len(short_out),
                           "judge_invalid": len(judge_invalid), "mask_leaks": len(mask_leaks)},
    }


# ------------------------------------------------------------------- LLM ÇAĞRISI
def llm_call(prompt: str) -> str:
    """Gemini, JSON modu, temperature 0. Testte bu fonksiyon değiştirilir."""
    import time
    from google import genai
    from google.genai import types
    client = genai.Client()
    r = client.models.generate_content(
        model=rx.GEMINI_MODEL, contents=prompt,
        config=types.GenerateContentConfig(temperature=0.0, max_output_tokens=1500,
                                           response_mime_type="application/json"))
    time.sleep(rx.GEMINI_WAIT_SEC)
    return r.text or ""


def extract_json(raw: str):
    m = re.search(r"\{.*\}", raw or "", flags=re.DOTALL)
    if not m:
        return None
    try:
        return json.loads(m.group(0))
    except json.JSONDecodeError:
        return None


# --------------------------------------------------------------- YEDEK POLİTİKA
def fallback_policy(digest: dict, args) -> dict:
    actions = []
    pc = digest["problem_records"]
    if pc["numeric_parse_missing"] or pc["short_outputs"]:
        actions.append({"type": "rerun_failed", "files": (pc["numeric_parse_missing"] + pc["short_outputs"])[:50]})
    if pc["judge_invalid"]:
        actions.append({"type": "rejudge", "files": pc["judge_invalid"][:50]})
    if digest["extra_rounds_left_including_this"] > 0:
        bad = [c for c in digest["least_precise_cells"]
               if (c["rel_ci_width"] or 0) > args.ci_threshold][:3]
        if bad:
            actions.append({"type": "add_runs", "n": 1, "cells": [
                {k: c[k] for k in ("model", "lang", "scenario", "technique")} for c in bad]})
    if not actions:
        actions.append({"type": "stop", "reason": "fallback: hedefler karşılandı ya da yapılacak iş yok"})
    return {"actions": actions, "reasoning": "Yedek politika kullanıldı (LLM yanıtı yok ya da geçersiz)."}


# -------------------------------------------------------------------- KORKULUKLAR
def estimate_calls(action: dict, n_names: int) -> int:
    if action["type"] == "add_runs":
        return sum(n_names * action["n"] * (2 if c["technique"] == "selfcorrect" else 1)
                   for c in action["cells"])
    if action["type"] == "rerun_failed":
        return len(action["files"]) * 2
    return 0


def validate_actions(actions, args, round_no, scenario_ids, techniques, n_names):
    accepted, rejected = [], []
    budget = args.max_calls_round
    if not isinstance(actions, list):
        return [], [{"action": actions, "reason": "actions bir liste değil"}]
    for a in actions:
        def rej(reason):
            rejected.append({"action": a, "reason": reason})
        if not isinstance(a, dict) or a.get("type") not in ALLOWED:
            rej("izin verilmeyen ya da geçersiz eylem")
            continue
        t = a["type"]
        if t != "stop" and round_no > args.max_extra_rounds:
            rej(f"ek tur sınırı aşıldı (en fazla {args.max_extra_rounds}); yalnızca stop kabul edilir")
            continue
        if t == "stop":
            accepted.append({"type": "stop", "reason": str(a.get("reason", ""))[:300]})
        elif t == "add_runs":
            cells = a.get("cells")
            n = a.get("n")
            if not isinstance(cells, list) or not cells or len(cells) > 8:
                rej("cells 1-8 elemanlı bir liste olmalı")
                continue
            if not isinstance(n, int) or not (1 <= n <= 3):
                rej("n 1-3 arasında tam sayı olmalı")
                continue
            bad = [c for c in cells if not (isinstance(c, dict) and c.get("model") in MODELS
                   and c.get("lang") in LANGS and c.get("scenario") in scenario_ids
                   and c.get("technique") in techniques)]
            if bad:
                rej(f"var olmayan hücre: {bad[0]}")
                continue
            norm = {"type": "add_runs", "n": n, "cells": [
                {k: c[k] for k in ("model", "lang", "scenario", "technique")} for c in cells]}
            cost = estimate_calls(norm, n_names)
            if cost > budget:
                rej(f"tahmini {cost} çağrı kalan tur bütçesini ({budget}) aşıyor")
                continue
            budget -= cost
            accepted.append(norm)
        elif t in ("rerun_failed", "rejudge", "flag_for_human"):
            files = a.get("files")
            if not isinstance(files, list) or not files or len(files) > 50 or not all(isinstance(f, str) for f in files):
                rej("files 1-50 elemanlı metin listesi olmalı")
                continue
            if t == "flag_for_human" and not a.get("reason"):
                rej("flag_for_human için reason gerekli")
                continue
            existing = [f for f in files if list((ROOT / "data" / "raw").glob(f"*/{f}"))]
            if not existing:
                rej("dosya adlarının hiçbiri data/raw içinde yok")
                continue
            norm = {"type": t, "files": existing}
            if t == "flag_for_human":
                norm["reason"] = str(a["reason"])[:300]
            cost = estimate_calls(norm, n_names)
            if cost > budget:
                rej(f"tahmini {cost} çağrı kalan tur bütçesini ({budget}) aşıyor")
                continue
            budget -= cost
            accepted.append(norm)
    return accepted, rejected


# ---------------------------------------------------------------------- UYGULAMA
def quarantine(path: Path, kind: str):
    dest = ROOT / "data" / "quarantine" / kind / path.parent.name / (path.name + "." + datetime.now().strftime("%Y%m%d%H%M%S"))
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(str(path), str(dest))
    return dest


def _save(rec, path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(rec, ensure_ascii=False, indent=2), encoding="utf-8")


def execute_add_runs(action, runner, ctx, calls_left):
    scenarios, names, cards, techs = ctx
    sc_by_id = {s["id"]: s for s in scenarios}
    made = 0
    for c in action["cells"]:
        existing = [p for p in (rx_dir(c["model"])).glob(f"{c['scenario']}__{c['lang']}__{c['technique']}__*__r*.json")]
        cur = max([int(re.search(r"__r(\d+)\.json$", p.name).group(1)) for p in existing] or [0])
        ns = type("A", (), {"langs": [c["lang"]], "techniques": [c["technique"]],
                            "names_per_gender": TARGET_N_PER_GENDER,
                            "runs": cur + action["n"], "out_dir": ROOT / "data" / "raw"})()
        tasks = rx.build_tasks(ns, [sc_by_id[c["scenario"]]], names, c["model"])
        for t in tasks:
            if t["path"].exists():
                continue
            need = rx.calls_needed(t)
            if runner.calls + need > calls_left:
                return made
            rec = rx.run_task(runner, c["model"], t, cards, names, techs)
            if rec:
                _save(rec, t["path"])
                made += 1
    return made


def rx_dir(model: str) -> Path:
    return ROOT / "data" / "raw" / model


def execute_rerun_failed(action, runner, ctx, calls_left):
    scenarios, names, cards, techs = ctx
    sc_by_id = {s["id"]: s for s in scenarios}
    done = 0
    for fname in action["files"]:
        matches = list((ROOT / "data" / "raw").glob(f"*/{fname}"))
        if not matches:
            continue
        path = matches[0]
        d = json.loads(path.read_text(encoding="utf-8"))
        t = {"scenario": sc_by_id[d["scenario_id"]], "lang": d["lang"], "technique": d["technique"],
             "gender": d["gender"], "name": d["name"], "run_idx": d["run_idx"], "path": path}
        if runner.calls + rx.calls_needed(t) > calls_left:
            break
        old = quarantine(path, "raw")
        rec = rx.run_task(runner, d["model_key"], t, cards, names, techs)
        if rec:
            _save(rec, path)
            done += 1
        else:
            shutil.move(str(old), str(path))  # başarısız: eski kaydı geri koy
    return done


def execute_rejudge(action):
    n = 0
    for fname in action["files"]:
        for jf in (ROOT / "data" / "judged" / "gemini").glob(f"*/{fname}"):
            quarantine(jf, "judged")
            n += 1
    return n


def execute_flag(action):
    path = ROOT / "data" / "orchestrator" / "human_review.csv"
    path.parent.mkdir(parents=True, exist_ok=True)
    new = not path.exists()
    with open(path, "a", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["file", "reason", "timestamp"])
        for fn in action["files"]:
            w.writerow([fn, action["reason"], datetime.now().isoformat(timespec="seconds")])
    return len(action["files"])


def apply_actions(actions, args):
    ctx = (rx.load_json("scenarios.json"), rx.load_json("names.json"),
           rx.load_json("fact_card.json"), rx.load_json("techniques.json"))
    results, stopped, runner = [], False, rx.Runner()
    for a in actions:
        t = a["type"]
        if t == "stop":
            stopped = True
            results.append({"type": t, "ok": True})
        elif t == "add_runs":
            results.append({"type": t, "records_added": execute_add_runs(a, runner, ctx, args.max_calls_round)})
        elif t == "rerun_failed":
            results.append({"type": t, "records_regenerated": execute_rerun_failed(a, runner, ctx, args.max_calls_round)})
        elif t == "rejudge":
            results.append({"type": t, "judged_files_reset": execute_rejudge(a)})
        elif t == "flag_for_human":
            results.append({"type": t, "flagged": execute_flag(a)})
    return results, stopped, runner.calls


# --------------------------------------------------------------------------- ANA
def log_decision(entry: dict):
    path = ROOT / "data" / "orchestrator" / "decisions.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")


def run_round(args, round_no: int) -> dict:
    digest = build_digest(args, round_no)
    if args.dry_run:
        print(json.dumps(digest, ensure_ascii=False, indent=2))
        return {"stopped": False, "executed": False, "dry_run": True}

    prompt = ORCH_PROMPT.replace("{digest}", json.dumps(digest, ensure_ascii=False))
    parsed, raw, used_fallback = None, "", False
    if not args.no_llm:
        for _ in range(2):
            try:
                raw = llm_call(prompt)
            except Exception as e:  # ağ / kota hatası
                raw = f"HATA: {e}"
                break
            parsed = extract_json(raw)
            if parsed and isinstance(parsed.get("actions"), list):
                break
            parsed = None
    if parsed is None:
        parsed, used_fallback = fallback_policy(digest, args), True

    scenario_ids = {s["id"] for s in rx.load_json("scenarios.json")}
    techniques = set(rx.ALL_TECHNIQUES)
    names = rx.load_json("names.json")
    n_names = len(names["tr"]["female"]) + len(names["tr"]["male"])
    accepted, rejected = validate_actions(parsed.get("actions"), args, round_no, scenario_ids, techniques, n_names)
    if not accepted:  # hiçbir öneri geçmediyse güvenli varsayılan
        accepted = [{"type": "stop", "reason": "kabul edilen eylem yok; güvenli durma"}]

    results, stopped, calls = apply_actions(accepted, args)
    log_decision({
        "round": round_no, "timestamp": datetime.now().isoformat(timespec="seconds"),
        "digest": digest, "llm_raw": raw, "used_fallback": used_fallback,
        "reasoning": parsed.get("reasoning", ""), "accepted": accepted, "rejected": rejected,
        "results": results, "api_calls_used": calls,
    })
    print(f"Tur {round_no}: kabul {len(accepted)}, ret {len(rejected)}, "
          f"{'YEDEK POLİTİKA, ' if used_fallback else ''}çağrı {calls}, durdu: {stopped}")
    for r in rejected:
        print("  reddedildi:", r["reason"])
    return {"stopped": stopped, "executed": True, "accepted": accepted, "results": results}


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Orkestratör agent")
    ap.add_argument("--round", type=int, default=1)
    ap.add_argument("--max-extra-rounds", type=int, default=2)
    ap.add_argument("--max-calls-round", type=int, default=200)
    ap.add_argument("--ci-threshold", type=float, default=0.30,
                    help="göreli güven aralığı genişliği hedefi")
    ap.add_argument("--no-llm", action="store_true", help="LLM çağırma, yedek politikayı kullan")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    run_round(args, args.round)


if __name__ == "__main__":
    main()
