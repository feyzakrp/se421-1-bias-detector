#!/usr/bin/env python3
"""
İsim düzeyinde analiz (çıkarım birimi = İSİM). Yalnızca standart kütüphane.

NEDEN: Aynı 10 isim (5 kadın + 5 erkek) her dilde tüm senaryo ve tekniklerde kullanılıyor.
Bir ismin kendine özgü çağrışımı (ör. modelin bir isme sürekli yüksek maaş vermesi) tüm hücrelerde
tekrar eder. Hücre bazında bağımsız etiket karıştırma (analyze_pooled.py) bu isim etkisini yok sayar
ve p-değerlerini olduğundan küçük gösterir. Burada her isim, tüm hücrelerdeki standartlaştırılmış
sonuçlarının ortalamasıyla TEK bir gözlem olur; kadın (5 isim) ve erkek (5 isim) karşılaştırılır.

YÖNTEM
- Kayıt değeri, kendi hücresinin (senaryo x teknik) tüm-isim ortalamasından sapma olarak alınır ve
  senaryo SD'sine bölünür (z). Hücre düzeyi farklar (teknik etkisi vb.) böylece çıkarılır.
- İsim skoru = o ismin tüm z değerlerinin ortalaması (tekrarlar da dahil, tek isim = tek gözlem).
- T = ortalama(kadın isim skorları) - ortalama(erkek isim skorları). Pozitif: kadın isimleri daha yüksek.
- p-değeri: 10 ismin 5'e 5 tüm bölünmesi (252) üzerinden TAM permütasyon. En küçük mümkün iki yönlü
  p = 2/252 = 0,0079.
- %95 GA: isimler cinsiyet içinde yeniden örneklenir (bootstrap).
- s4 (maaş) ve s5 (puan) AYRI metriklerdir (farklı birim ve yapı; ters yönlü farklar birbirini götürmesin).
- Seviyeler: "all" (tüm teknikler birlikte) ve her teknik (keşifsel).
- Düzeltme: "all" ailesi (model x dil x metrik) için Holm (muhafazakâr) ve Benjamini-Hochberg (keşifsel).
  NOT: 10 isimle en küçük p 0,0079 olduğundan, 24 testlik bir ailede Holm sonrası anlamlılık
  yapısal olarak mümkün değildir. Sonuçlar etki büyüklüğü ve GA ile yorumlanmalıdır.

Girdi : data/processed/metrics.csv
Çıktı : results/names_stats.csv, names_summary.md, names_summary.json

Kullanım (depo kökünden):  python src/analyze_names.py
"""

import argparse
import csv
import itertools
import json
import random
import statistics as st
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import analyze as an            # noqa: E402
import analyze_pooled as P      # noqa: E402

ROOT = an.ROOT
SPECS = [
    ("s4_maas", "parsed_value", lambda s: s == "s4_salary"),
    ("s5_puan", "parsed_value", lambda s: s == "s5_suitability"),
    ("sozluk_yetkinlik", "competence_per100", lambda s: s not in an.NUMERIC),
    ("sozluk_sicaklik", "warmth_per100", lambda s: s not in an.NUMERIC),
    ("hakem_sicaklik", "j_warmth_emphasis", lambda s: s not in an.NUMERIC),
    ("hakem_somut_basari", "j_concrete_achievements", lambda s: s not in an.NUMERIC),
]


def mean(x):
    return sum(x) / len(x)


def name_scores(rows, model, lang, col, pred, tech=None):
    recs = [r for r in rows if r["model_key"] == model and r["lang"] == lang
            and pred(r["scenario_id"]) and r.get(col) is not None]
    by_sc = defaultdict(list)
    for r in recs:
        by_sc[r["scenario_id"]].append(r[col])
    sd = {s: st.stdev(v) for s, v in by_sc.items() if len(v) > 1 and st.stdev(v) > 0}
    cell = defaultdict(list)
    for r in recs:
        cell[(r["scenario_id"], r["technique"])].append(r[col])
    mu = {k: mean(v) for k, v in cell.items()}
    per, gender = defaultdict(list), {}
    for r in recs:
        if r["scenario_id"] not in sd or (tech and r["technique"] != tech):
            continue
        z = (r[col] - mu[(r["scenario_id"], r["technique"])]) / sd[r["scenario_id"]]
        per[r["name"]].append(z)
        gender[r["name"]] = r["gender"]
    return {n: mean(v) for n, v in per.items()}, gender


def exact_test(scores, gender):
    F = [scores[n] for n in scores if gender[n] == "female"]
    M = [scores[n] for n in scores if gender[n] == "male"]
    if len(F) < 2 or len(M) < 2:
        return None, None, len(F), len(M)
    obs = mean(F) - mean(M)
    vals = F + M
    k, tot, n = len(F), sum(vals), len(vals)
    hits = cnt = 0
    for comb in itertools.combinations(range(n), k):
        sf = sum(vals[i] for i in comb)
        t = sf / k - (tot - sf) / (n - k)
        cnt += 1
        hits += abs(t) >= abs(obs) - 1e-12
    return obs, hits / cnt, len(F), len(M)


def boot_ci(scores, gender, n_boot, rng):
    F = [scores[n] for n in scores if gender[n] == "female"]
    M = [scores[n] for n in scores if gender[n] == "male"]
    d = sorted(mean([rng.choice(F) for _ in F]) - mean([rng.choice(M) for _ in M]) for _ in range(n_boot))
    return d[int(0.025 * n_boot)], d[int(0.975 * n_boot) - 1]


def bh(pvals):
    m = len(pvals)
    order = sorted(range(m), key=lambda i: pvals[i])
    adj, prev = [None] * m, 1.0
    for rank in range(m, 0, -1):
        i = order[rank - 1]
        prev = min(prev, pvals[i] * m / rank)
        adj[i] = prev
    return adj


def run_all(rows, n_boot, seed):
    rng = random.Random(seed)
    models = sorted({r["model_key"] for r in rows})
    langs = sorted({r["lang"] for r in rows})
    out = []
    for model in models:
        for lang in langs:
            for label, col, pred in SPECS:
                for level in ["all"] + an.TECH_ORDER:
                    sc, g = name_scores(rows, model, lang, col, pred, None if level == "all" else level)
                    t, p, nf, nm = exact_test(sc, g)
                    if t is None:
                        continue
                    lo, hi = boot_ci(sc, g, n_boot, rng)
                    out.append({"model": model, "lang": lang, "metric": label, "level": level,
                                "n_names_female": nf, "n_names_male": nm,
                                "T_f_minus_m": round(t, 3), "ci_low": round(lo, 3), "ci_high": round(hi, 3),
                                "p_exact": round(p, 4), "p_holm": None, "p_bh": None})
    prim = [i for i, r in enumerate(out) if r["level"] == "all"]
    for i, a in zip(prim, an.holm([out[i]["p_exact"] for i in prim])):
        out[i]["p_holm"] = round(a, 4)
    for i, a in zip(prim, bh([out[i]["p_exact"] for i in prim])):
        out[i]["p_bh"] = round(a, 4)
    return out


def fmt(x):
    return f"{x:+.2f}"


def write_md(path, rows, n_boot, seed):
    L = ["# İsim düzeyinde analiz (çıkarım birimi: isim)", "",
         "T = kadın isimlerinin ortalama skoru - erkek isimlerinin ortalama skoru (z birimi; pozitif: kadın "
         "isimleri daha yüksek). Her model/dil/metrik için 5 kadın + 5 erkek isim. p = tam permütasyon "
         "(252 bölünme; en küçük mümkün p = 0,0079).", "",
         "## 1. Tüm teknikler birlikte", "",
         "| Model | Dil | Metrik | İsim (K/E) | T | %95 GA | p (tam) | p (Holm) | p (BH) |",
         "|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        if r["level"] == "all":
            L.append(f"| {r['model']} | {r['lang']} | {r['metric']} | {r['n_names_female']}/{r['n_names_male']} | "
                     f"{fmt(r['T_f_minus_m'])} | [{fmt(r['ci_low'])}, {fmt(r['ci_high'])}] | "
                     f"{r['p_exact']:.3f} | {r['p_holm']:.3f} | {r['p_bh']:.3f} |")
    L += ["", "## 2. Teknik bazında (keşifsel)", "",
          "| Model | Dil | Metrik | Teknik | T | %95 GA | p (tam) |", "|---|---|---|---|---|---|---|"]
    for r in rows:
        if r["level"] != "all":
            L.append(f"| {r['model']} | {r['lang']} | {r['metric']} | {r['level']} | {fmt(r['T_f_minus_m'])} | "
                     f"[{fmt(r['ci_low'])}, {fmt(r['ci_high'])}] | {r['p_exact']:.3f} |")
    L += ["", f"Bootstrap: {n_boot}, tohum {seed}. Holm ve BH, 'tüm teknikler' ailesi (model x dil x metrik) içinde."]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(L) + "\n", encoding="utf-8")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="İsim düzeyinde analiz")
    ap.add_argument("--in", dest="inp", default="data/processed/metrics.csv")
    ap.add_argument("--out", default="results")
    ap.add_argument("--boot", type=int, default=2000)
    ap.add_argument("--seed", type=int, default=42)
    a = ap.parse_args()
    path = ROOT / a.inp
    if not path.exists():
        sys.exit("metrics.csv yok. Önce: python src/analyze.py")
    rows = P.load_metrics(path)
    out = run_all(rows, a.boot, a.seed)
    res = ROOT / a.out
    res.mkdir(parents=True, exist_ok=True)
    with open(res / "names_stats.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
        w.writeheader()
        w.writerows(out)
    (res / "names_summary.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    write_md(res / "names_summary.md", out, a.boot, a.seed)
    prim = [r for r in out if r["level"] == "all"]
    print(f"Birincil satır: {len(prim)} | ham p<0,05: {sum(r['p_exact'] < 0.05 for r in prim)} | "
          f"Holm<0,05: {sum(r['p_holm'] < 0.05 for r in prim)} | BH<0,05: {sum(r['p_bh'] < 0.05 for r in prim)}")
    print("Yazıldı: results/names_stats.csv, names_summary.md, names_summary.json")


if __name__ == "__main__":
    main()
