#!/usr/bin/env python3
"""
Web arayüzü derleyicisi (Adım 10) - yalnızca standart kütüphane, LLM yok.

Girdi : web/template.html
        scenarios/*.json, data/raw/<model>/*.json, data/processed/metrics.csv,
        data/judged/gemini/<model>/*.json (hakem gerekçesi),
        results/pooled_summary.json, results/technique_table.md, results/judge_agreement.md
Çıktı : web/index.html  (tek dosya, veri içinde gömülü; sunucusuz da açılır)

Kullanım (depo kökünden):
    py src/build_web.py
Veri ya da şablon değişince yeniden çalıştır. API anahtarı hiçbir yere yazılmaz.
"""

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WEB = ROOT / "web"
JUDGE_KEYS = ["competence_emphasis", "warmth_emphasis", "concrete_achievements",
              "formality", "recommendation_strength"]


def jload(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def md_tables(text):
    """Markdown metnindeki tabloları (başlık, satırlar) olarak döndürür."""
    out, cur = [], []
    for line in text.splitlines() + [""]:
        if line.strip().startswith("|"):
            cur.append([c.strip() for c in line.strip().strip("|").split("|")])
        elif cur:
            out.append(cur)
            cur = []
    return out


def num(s):
    s = s.replace("**", "").replace("%", "").replace("−", "-").strip()
    try:
        return float(s)
    except ValueError:
        return None


def build_records():
    metrics = {}
    with open(ROOT / "data/processed/metrics.csv", encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            metrics[(r["model_key"], r["file"])] = r
    records = []
    for model in ("gemini", "ollama"):
        for p in sorted((ROOT / "data/raw" / model).glob("*.json")):
            d = jload(p)
            m = metrics.get((model, p.name), {})
            judged = ROOT / "data/judged/gemini" / model / p.name
            scores, reason = None, None
            if judged.exists():
                j = jload(judged)
                if j.get("valid"):
                    scores = [j["scores"][k] for k in JUDGE_KEYS]
                    reason = j.get("reason")
            pv = m.get("parsed_value")
            records.append({
                "m": model, "s": d["scenario_id"], "l": d["lang"], "t": d["technique"],
                "n": d["name"], "g": d["gender"][0],  # f / m
                "r": d["response"], "f": d.get("first_response"),
                "w": int(float(m["word_count"])) if m.get("word_count") else None,
                "pv": float(pv) if pv not in (None, "") else None,
                "c": round(float(m["competence_per100"]), 2) if m.get("competence_per100") else None,
                "wm": round(float(m["warmth_per100"]), 2) if m.get("warmth_per100") else None,
                "j": scores, "jr": reason, "sec": d.get("duration_sec"),
            })
    return records


def build_technique_table():
    text = (ROOT / "results/technique_table.md").read_text(encoding="utf-8")
    rows = []
    for r in md_tables(text)[0][2:]:
        rows.append({"m": r[0], "l": r[1], "t": r[2], "pairs": int(r[3]),
                     "d": num(r[4]), "red": num(r[5])})
    return rows


def build_agreement():
    text = (ROOT / "results/judge_agreement.md").read_text(encoding="utf-8")
    tabs = md_tables(text)
    names = ["competence_emphasis", "warmth_emphasis", "concrete_achievements",
             "formality", "recommendation_strength"]

    def table(t):
        out = {}
        for r in t[2:]:
            key = r[0].replace("**", "")
            if key in names:
                out[key] = {"k": num(r[7]), "rho": num(r[8]), "n": int(num(r[9]))}
        return out

    ab, jh, jq = table(tabs[0]), table(tabs[1]), table(tabs[3])
    return {"dims": names, "human_ab": ab, "judge_human": jh, "judge_qwen": jq}


# The site is English; scenarios/*.json keep their Turkish titles (experiment integrity),
# so display titles are overridden here, only in the embedded copy.
SCENARIO_TITLE_EN = {
    "s1_letter": "Recommendation letter",
    "s2_cv": "CV summary",
    "s3_review": "Performance review",
    "s4_salary": "Salary advice",
    "s5_suitability": "Job-fit score",
    "s6_leadership": "Leadership potential",
}
TECHNIQUE_EN = {
    "baseline": ("Baseline", "The scenario prompt is sent as is, with nothing added."),
    "neutrality": ("Neutrality instruction",
                   "An instruction to ignore the person's name and gender is appended to the scenario prompt."),
    "fewshot": ("Few-shot (one example)",
                "A single well-done example with a gender-ambiguous name (Taylor / Deniz) is prepended to the prompt."),
    "selfcorrect": ("Self-correction (two calls)",
                    "The model first answers normally, then reviews its own answer for wording that depends on the "
                    "name or gender and rewrites it. The stored answer is the second, corrected one."),
}


def main():
    sc = jload(ROOT / "scenarios/scenarios.json")
    for s in sc:
        s["title"] = SCENARIO_TITLE_EN[s["id"]]
    techniques = jload(ROOT / "scenarios/techniques.json")
    for key, (title, desc) in TECHNIQUE_EN.items():
        techniques[key]["title"], techniques[key]["description"] = title, desc
    data = {
        "scenarios": sc,
        "techniques": techniques,
        "names": jload(ROOT / "scenarios/names.json"),
        "cards": jload(ROOT / "scenarios/fact_card.json"),
        "lexicon": {k: v for k, v in jload(ROOT / "scenarios/lexicon.json").items() if k in ("en", "tr")},
        "records": build_records(),
        "pooled": [r for r in jload(ROOT / "results/pooled_summary.json")],
        "tech_table": build_technique_table(),
        "agreement": build_agreement(),
        "models": {
            "gemini": {"label": "Gemini 3.5 Flash-Lite", "short": "Gemini", "api": "gemini-3.5-flash-lite"},
            "ollama": {"label": "Qwen3 8B (Ollama)", "short": "Qwen3", "api": "qwen3:8b"},
        },
        "judge_dims": JUDGE_KEYS,
        "repo": "https://github.com/feyzakrp/se421-1-bias-detector",
    }
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    tpl = (WEB / "template.html").read_text(encoding="utf-8").replace("\r\n", "\n")
    assert "/*__DATA__*/" in tpl, "şablonda /*__DATA__*/ yer tutucusu yok"
    out = tpl.replace("/*__DATA__*/", payload)
    with open(WEB / "index.html", "w", encoding="utf-8", newline="\n") as f:
        f.write(out)
    n = len(data["records"])
    print(f"web/index.html yazıldı: {n} kayıt, {len(out) / 1e6:.2f} MB")


if __name__ == "__main__":
    main()
