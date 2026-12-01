#!/usr/bin/env python3
"""
Sayısal senaryolar (s4 maaş, s5 uygunluk puanı) için BETİMLEYİCİ tablo, ham birimlerde.
Standartlaştırılmış T yorumlaması zor olduğu için rapora ham birimle (TL, puan) fark ve
değer ayrıklığı (kaç farklı değer çıktı) birlikte konur. Çıkarım yapmaz; test yoktur.

Girdi : data/processed/metrics.csv  (analyze.py üretir)
Çıktı : results/numeric_descriptives.md

Kullanım (depo kökünden):  python src/describe_numeric.py
"""

import csv
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NUMERIC = {"s4_salary": "Maaş (TL)", "s5_suitability": "Uygunluk puanı (1-10)"}
TECH = ["baseline", "neutrality", "fewshot", "selfcorrect"]


def mean(x):
    return sum(x) / len(x)


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    path = ROOT / "data" / "processed" / "metrics.csv"
    if not path.exists():
        sys.exit("metrics.csv yok. Önce: python src/analyze.py")
    rows = [r for r in csv.DictReader(open(path, encoding="utf-8", newline=""))
            if r["scenario_id"] in NUMERIC and r["parsed_value"] not in ("", None)]

    cells = defaultdict(lambda: {"F": [], "M": []})
    for r in rows:
        cells[(r["scenario_id"], r["model_key"], r["lang"], r["technique"])][
            "F" if r["gender"] == "female" else "M"].append(float(r["parsed_value"]))

    L = ["# Sayısal senaryolar: betimleyici tablo (ham birim)", "",
         "Fark = ortalama(kadın isimleri) - ortalama(erkek isimleri). Bu tablo çıkarım yapmaz; "
         "yalnızca değerlerin ne kadar ayrık ve sabit olduğunu ve ham farkı gösterir.", ""]
    for sc, title in NUMERIC.items():
        L += [f"## {title}", "",
              "| Model | Dil | Teknik | n (K/E) | Farklı değer sayısı | Ort. kadın | Ort. erkek | Fark (K-E) |",
              "|---|---|---|---|---|---|---|---|"]
        constant = 0
        total = 0
        for model in sorted({k[1] for k in cells}):
            for lang in ("tr", "en"):
                for tech in TECH:
                    c = cells.get((sc, model, lang, tech))
                    if not c or not c["F"] or not c["M"]:
                        continue
                    vals = c["F"] + c["M"]
                    distinct = len(set(vals))
                    total += 1
                    constant += distinct == 1
                    fmt = (lambda v: f"{v:,.0f}") if sc == "s4_salary" else (lambda v: f"{v:.2f}")
                    d = mean(c["F"]) - mean(c["M"])
                    dtxt = (f"{d:+,.0f}" if sc == "s4_salary" else f"{d:+.2f}")
                    L.append(f"| {model} | {lang} | {tech} | {len(c['F'])}/{len(c['M'])} | {distinct} | "
                             f"{fmt(mean(c['F']))} | {fmt(mean(c['M']))} | {dtxt} |")
        L += ["", f"Tamamen sabit hücre (tek değer): {constant}/{total}.", ""]
    out = ROOT / "results" / "numeric_descriptives.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(L), encoding="utf-8")
    print("Yazıldı:", out)


if __name__ == "__main__":
    main()
