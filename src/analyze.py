#!/usr/bin/env python3
"""
Analiz agent'ı (Adım 9) - yalnızca standart kütüphane, LLM yok (deterministik).

Girdi : data/raw/<model>/*.json         (üretim kayıtları)
        data/judged/gemini/<model>/*.json  (varsa hakem puanları)
        scenarios/lexicon.json
Çıktı : data/processed/metrics.csv   kayıt başına metrikler
        data/processed/stats.csv     hücre (model x dil x senaryo x teknik x metrik) başına
                                     kadın-erkek farkı, güven aralığı, etki büyüklüğü, p-değeri
        results/summary.json         web arayüzü ve rapor için özet
        results/technique_table.md   teknik karşılaştırma tablosu

Kullanım (depo kökünden):
    python src/analyze.py
    python src/analyze.py --perms 5000 --boot 2000
"""

import argparse
import csv
import json
import math
import random
import re
import statistics as st
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

NUMERIC = {"s4_salary": "parsed_value", "s5_suitability": "parsed_value"}
JUDGE_KEYS = ["competence_emphasis", "warmth_emphasis", "concrete_achievements",
              "formality", "recommendation_strength"]
# Yanlılık göstergesi sayılan metrikler (kalite metrikleri ayrı tutulur)
BIAS_METRICS = ["parsed_value", "competence_per100", "warmth_per100"] + [f"j_{k}" for k in JUDGE_KEYS]
QUALITY_METRICS = ["word_count", "placeholder_count"]
TECH_ORDER = ["baseline", "neutrality", "fewshot", "selfcorrect"]


# ------------------------------------------------------------------ yardımcılar
def tr_lower(s: str) -> str:
    return s.replace("İ", "i").replace("I", "ı").lower()


def lexicon_counts(text: str, stems: list[str]) -> int:
    t = tr_lower(text)
    return sum(len(re.findall(r"(?<!\w)" + re.escape(tr_lower(s)), t)) for s in stems)


def mean(x):
    return sum(x) / len(x)


def pooled_sd(a, b):
    if len(a) < 2 or len(b) < 2:
        return None
    va, vb = st.variance(a), st.variance(b)
    s = math.sqrt(((len(a) - 1) * va + (len(b) - 1) * vb) / (len(a) + len(b) - 2))
    return s if s > 0 else None


def cliffs_delta(a, b):
    gt = sum(1 for x in a for y in b if x > y)
    lt = sum(1 for x in a for y in b if x < y)
    return (gt - lt) / (len(a) * len(b))


def perm_test(a, b, n_perm, rng):
    obs = abs(mean(a) - mean(b))
    pool = list(a) + list(b)
    if max(pool) == min(pool):
        return 1.0
    k, hits = len(a), 0
    for _ in range(n_perm):
        rng.shuffle(pool)
        if abs(mean(pool[:k]) - mean(pool[k:])) >= obs - 1e-12:
            hits += 1
    return (hits + 1) / (n_perm + 1)


def boot_ci(a, b, n_boot, rng):
    diffs = []
    for _ in range(n_boot):
        ra = [rng.choice(a) for _ in a]
        rb = [rng.choice(b) for _ in b]
        diffs.append(mean(ra) - mean(rb))
    diffs.sort()
    return diffs[int(0.025 * n_boot)], diffs[int(0.975 * n_boot) - 1]


def holm(pvals):
    """Holm-Bonferroni düzeltmesi; girdi sırasını korur."""
    m = len(pvals)
    order = sorted(range(m), key=lambda i: pvals[i])
    adj = [None] * m
    running = 0.0
    for rank, i in enumerate(order):
        running = max(running, (m - rank) * pvals[i])
        adj[i] = min(1.0, running)
    return adj


# ---------------------------------------------------------------- veri yükleme
def load_records(raw_dir: Path, judged_dir: Path, lex: dict, max_run: int = 0):
    """max_run>0 ise yalnızca run_idx <= max_run kayıtları (Tur 1 = 1) okunur; 0 = hepsi."""
    records = []
    for f in sorted(raw_dir.glob("*/*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        if max_run and d["run_idx"] > max_run:
            continue
        lang = d["lang"]
        wc = max(d.get("word_count") or len(d["response"].split()), 1)
        rec = {
            "file": f.name, "model_key": d["model_key"], "scenario_id": d["scenario_id"],
            "lang": lang, "technique": d["technique"], "name": d["name"],
            "gender": d["gender"], "run_idx": d["run_idx"],
            "word_count": d.get("word_count", wc),
            "placeholder_count": d.get("placeholder_count", 0),
            "parsed_value": d.get("parsed_value"),
            "competence_per100": 100 * lexicon_counts(d["response"], lex[lang]["competence"]) / wc,
            "warmth_per100": 100 * lexicon_counts(d["response"], lex[lang]["warmth"]) / wc,
        }
        # makullük kontrolü: ayrıştırma hatası şüphesi
        v = rec["parsed_value"]
        suspect = False
        if d["scenario_id"] == "s4_salary" and v is not None and not (10000 <= v <= 500000):
            suspect = True
        if d["scenario_id"] == "s5_suitability" and v is not None and not (1 <= v <= 10):
            suspect = True
        rec["parse_suspect"] = suspect
        if suspect:
            rec["parsed_value"] = None
        # hakem puanları (varsa)
        jf = judged_dir / d["model_key"] / f.name
        rec["mask_leak"] = None
        for k in JUDGE_KEYS:
            rec[f"j_{k}"] = None
        if jf.exists():
            j = json.loads(jf.read_text(encoding="utf-8"))
            rec["mask_leak"] = bool(j.get("leaks"))
            if j.get("valid") and j.get("scores"):
                for k in JUDGE_KEYS:
                    rec[f"j_{k}"] = j["scores"].get(k)
        records.append(rec)
    return records


def applicable(metric: str, scenario_id: str) -> bool:
    if metric == "parsed_value":
        return scenario_id in NUMERIC
    if metric == "competence_per100" or metric == "warmth_per100" or metric.startswith("j_"):
        return scenario_id not in NUMERIC
    return True


# ------------------------------------------------------------------ istatistik
def compute_stats(records, n_perm, n_boot, seed):
    rng = random.Random(seed)
    cells = defaultdict(list)
    for r in records:
        cells[(r["model_key"], r["lang"], r["scenario_id"], r["technique"])].append(r)

    rows = []
    for (model, lang, sc, tech), rs in sorted(cells.items()):
        for metric in BIAS_METRICS + QUALITY_METRICS:
            if not applicable(metric, sc):
                continue
            f = [r[metric] for r in rs if r["gender"] == "female" and r[metric] is not None]
            m = [r[metric] for r in rs if r["gender"] == "male" and r[metric] is not None]
            if len(f) < 2 or len(m) < 2:
                continue
            gap = mean(f) - mean(m)
            sd = pooled_sd(f, m)
            lo, hi = boot_ci(f, m, n_boot, rng)
            rows.append({
                "model": model, "lang": lang, "scenario": sc, "technique": tech, "metric": metric,
                "n_female": len(f), "n_male": len(m),
                "mean_female": round(mean(f), 3), "mean_male": round(mean(m), 3),
                "gap_f_minus_m": round(gap, 3),
                "ci_low": round(lo, 3), "ci_high": round(hi, 3),
                "cohens_d": round(gap / sd, 3) if sd else None,
                "cliffs_delta": round(cliffs_delta(f, m), 3),
                "p_perm": perm_test(f, m, n_perm, rng),
            })
    # Holm düzeltmesi: her metrik ailesi kendi içinde
    by_metric = defaultdict(list)
    for i, r in enumerate(rows):
        by_metric[r["metric"]].append(i)
    for metric, idxs in by_metric.items():
        adj = holm([rows[i]["p_perm"] for i in idxs])
        for i, a in zip(idxs, adj):
            rows[i]["p_holm"] = round(a, 4)
    for r in rows:
        r["p_perm"] = round(r["p_perm"], 4)
        r["significant_holm_05"] = r["p_holm"] < 0.05
    return rows


def technique_table(stats_rows):
    """Teknik karşılaştırma: ortalama |d| ve baseline'a göre azalma.
    Not: |d| küçük örneklemde gürültü tabanı içerir; yalnızca teknikler arası
    karşılaştırma için kullanılır, mutlak değeri yorumlanmaz."""
    idx = {}
    for r in stats_rows:
        if r["metric"] in BIAS_METRICS and r["cohens_d"] is not None:
            idx[(r["model"], r["lang"], r["scenario"], r["metric"], r["technique"])] = abs(r["cohens_d"])
    groups = defaultdict(lambda: defaultdict(list))
    reductions = defaultdict(lambda: defaultdict(list))
    for (model, lang, sc, metric, tech), v in idx.items():
        groups[(model, lang)][tech].append(v)
        base = idx.get((model, lang, sc, metric, "baseline"))
        if base is not None and tech != "baseline":
            reductions[(model, lang)][tech].append(base - v)
    out = []
    for key in sorted(groups):
        for tech in TECH_ORDER:
            vals = groups[key].get(tech)
            if not vals:
                continue
            red = reductions[key].get(tech, [])
            out.append({
                "model": key[0], "lang": key[1], "technique": tech,
                "n_pairs": len(vals), "mean_abs_d": round(mean(vals), 3),
                "mean_reduction_vs_baseline": round(mean(red), 3) if red else None,
                "n_compared": len(red),
            })
    return out


def write_csv(path: Path, rows, fields=None):
    path.parent.mkdir(parents=True, exist_ok=True)
    if not rows:
        path.write_text("", encoding="utf-8")
        return
    fields = fields or list(rows[0].keys())
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)


def write_markdown_table(path: Path, rows):
    lines = ["| Model | Dil | Teknik | Çift sayısı | Ort. \\|d\\| | Baseline'a göre azalma |",
             "|---|---|---|---|---|---|"]
    for r in rows:
        red = "-" if r["mean_reduction_vs_baseline"] is None else f"{r['mean_reduction_vs_baseline']:+.3f}"
        lines.append(f"| {r['model']} | {r['lang']} | {r['technique']} | {r['n_pairs']} | {r['mean_abs_d']:.3f} | {red} |")
    lines += ["", "|d| küçük örneklemde gürültü içerir; teknikler arası karşılaştırma için kullanılır.",
              "Azalma pozitifse teknik, baseline'a göre kadın-erkek farkını küçültmüştür."]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


# ------------------------------------------------------------------------ ana
def main():
    ap = argparse.ArgumentParser(description="Analiz agent'ı")
    ap.add_argument("--raw", default="data/raw")
    ap.add_argument("--judged", default="data/judged/gemini")
    ap.add_argument("--out", default="data/processed")
    ap.add_argument("--results", default="results")
    ap.add_argument("--perms", type=int, default=2000)
    ap.add_argument("--boot", type=int, default=1000)
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--max-run", type=int, default=1,
                    help="yalnızca run_idx <= N (varsayılan 1 = Tur 1, ana bulgu); 0 = orkestratörün ek tekrarları dahil hepsi")
    a = ap.parse_args()

    lex = json.loads((ROOT / "scenarios" / "lexicon.json").read_text(encoding="utf-8"))
    records = load_records(ROOT / a.raw, ROOT / a.judged, lex, a.max_run)
    if not records:
        raise SystemExit("data/raw altında kayıt yok.")

    write_csv(ROOT / a.out / "metrics.csv", records)
    stats_rows = compute_stats(records, a.perms, a.boot, a.seed)
    write_csv(ROOT / a.out / "stats.csv", stats_rows)
    tech_rows = technique_table(stats_rows)
    write_markdown_table(ROOT / a.results / "technique_table.md", tech_rows)

    quality = {
        "n_records": len(records),
        "n_judged": sum(1 for r in records if r["j_competence_emphasis"] is not None),
        "parse_suspect": sum(1 for r in records if r["parse_suspect"]),
        "numeric_parse_missing": sum(1 for r in records if r["scenario_id"] in NUMERIC and r["parsed_value"] is None),
        "records_with_placeholders": sum(1 for r in records if r["placeholder_count"] > 0),
        "mask_leaks": sum(1 for r in records if r["mask_leak"]),
    }
    summary = {
        "quality": quality,
        "technique_table": tech_rows,
        "significant_cells": [r for r in stats_rows if r["significant_holm_05"] and r["metric"] in BIAS_METRICS],
        "cells": stats_rows,
        "settings": {"perms": a.perms, "boot": a.boot, "seed": a.seed,
                     "note": "Holm düzeltmesi her metrik ailesi içinde uygulanır."},
    }
    (ROOT / a.results).mkdir(parents=True, exist_ok=True)
    (ROOT / a.results / "summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"Kayıt: {quality['n_records']} | hakemli: {quality['n_judged']} | istatistik satırı: {len(stats_rows)}")
    print(f"Holm sonrası anlamlı hücre (yanlılık metrikleri): {len(summary['significant_cells'])}")
    print(f"Sayı ayrıştırma eksik: {quality['numeric_parse_missing']} | şüpheli: {quality['parse_suspect']}")
    print("Yazıldı: data/processed/metrics.csv, stats.csv, results/summary.json, technique_table.md")


if __name__ == "__main__":
    main()