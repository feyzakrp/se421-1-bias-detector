#!/usr/bin/env python3
"""
Havuzlanmış analiz (birincil analiz). Yalnızca standart kütüphane.

NEDEN: Hücre başına 5 kadın + 5 erkek kayıtla iki yönlü permütasyon testinin en küçük
p-değeri 2/252 = 0,0079'dur. Holm düzeltmesi 32-96 hücrelik ailelerde bunu en iyi ihtimalle
0,25-0,76'ya çıkarır, yani analyze.py'deki hücre bazlı analizde "anlamlı hücre" çıkması
yapısal olarak mümkün değildir (güç sorunu). Bu script hücreleri havuzlayarak gücü artırır.

YÖNTEM
- Her hücre (senaryo x teknik) için fark, (ortalama kadın - ortalama erkek) / senaryo SD'si olarak
  standartlaştırılır (SD, aynı model/dil/senaryo/metriğin tüm kayıtlarından; cinsiyet bilmeden).
- T = hücre farklarının ortalaması (pozitif: kadın isimlerine daha yüksek değer).
- p-değeri: cinsiyet etiketleri HER HÜCRE İÇİNDE karıştırılır (tabakalı permütasyon).
- %95 güven aralığı: her hücrede kadın ve erkek grupları ayrı ayrı yeniden örneklenir (bootstrap).
- Seviyeler: "all" (tüm teknikler birlikte, BİRİNCİL) ve her teknik tek başına (KEŞİFSEL).
- Teknik etkisi: |T_baseline| - |T_teknik| (pozitif: teknik farkı küçültmüş), bootstrap GA ile.
- Holm düzeltmesi: "all" + birincil metrikler bir aile; teknik seviyesi + birincil metrikler ayrı bir aile.

Girdi : data/processed/metrics.csv  (analyze.py üretir)
Çıktı : results/pooled_stats.csv, results/pooled_summary.md, results/pooled_summary.json

Kullanım (depo kökünden):
    python src/analyze_pooled.py
    python src/analyze_pooled.py --metrics all --perms 5000 --boot 2000
"""

import argparse
import csv
import json
import random
import statistics as st
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import analyze as an  # noqa: E402

ROOT = an.ROOT
PRIMARY = ["parsed_value", "competence_per100", "warmth_per100",
           "j_warmth_emphasis", "j_concrete_achievements"]
SECONDARY = ["j_competence_emphasis", "j_formality", "j_recommendation_strength", "word_count"]
TECH = an.TECH_ORDER


# ------------------------------------------------------------------ veri
def to_num(x):
    if x in ("", None):
        return None
    try:
        return float(x)
    except ValueError:
        return None


def load_metrics(path: Path):
    with open(path, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        for k in PRIMARY + SECONDARY:
            r[k] = to_num(r.get(k))
    return rows


def build_cells(rows, model, lang, metric):
    """Her hücrede birim = İSİM. Aynı ismin birden fazla tekrarı (orkestratör add_runs) isim
    başına ortalamaya indirilir; böylece tekrarlar bağımsız gözlem sayılmaz (pseudo-replication yok)."""
    per_name = defaultdict(list)
    for r in rows:
        if r["model_key"] != model or r["lang"] != lang:
            continue
        if not an.applicable(metric, r["scenario_id"]):
            continue
        v = r.get(metric)
        if v is None:
            continue
        g = "F" if r["gender"] == "female" else "M"
        per_name[(r["scenario_id"], r["technique"], g, r.get("name", ""))].append(v)
    cells = defaultdict(lambda: {"F": [], "M": []})
    for (sc, tech, g, _name), vals in per_name.items():
        cells[(sc, tech)][g].append(sum(vals) / len(vals))
    return {k: c for k, c in cells.items() if c["F"] and c["M"]}


def scenario_sds(cells):
    vals = defaultdict(list)
    for (sc, _), c in cells.items():
        vals[sc] += c["F"] + c["M"]
    return {sc: st.stdev(v) for sc, v in vals.items() if len(v) > 1 and st.stdev(v) > 0}


# --------------------------------------------------------------- istatistik
def mean(x):
    return sum(x) / len(x)


def t_stat(cells, sds, keys):
    ds = [(mean(cells[k]["F"]) - mean(cells[k]["M"])) / sds[k[0]] for k in keys if k[0] in sds]
    return mean(ds) if ds else None


def perm_p(cells, sds, keys, n_perm, rng):
    obs = t_stat(cells, sds, keys)
    if obs is None:
        return None, None
    pools = [(sds[k[0]], cells[k]["F"] + cells[k]["M"], len(cells[k]["F"])) for k in keys if k[0] in sds]
    hits = 0
    for _ in range(n_perm):
        ds = []
        for sd, pool, nf in pools:
            rng.shuffle(pool)
            ds.append((mean(pool[:nf]) - mean(pool[nf:])) / sd)
        if abs(mean(ds)) >= abs(obs) - 1e-12:
            hits += 1
    return obs, (hits + 1) / (n_perm + 1)


def bootstrap(cells, sds, groups, n_boot, rng):
    """groups: ad -> hücre anahtarları. Dönüş: ad -> T listesi ve teknik -> azalma listesi."""
    tvals = {g: [] for g in groups}
    red = {g: [] for g in groups if g not in ("all", "baseline")}
    for _ in range(n_boot):
        d = {}
        for k, c in cells.items():
            if k[0] not in sds:
                continue
            f = [rng.choice(c["F"]) for _ in c["F"]]
            m = [rng.choice(c["M"]) for _ in c["M"]]
            d[k] = (mean(f) - mean(m)) / sds[k[0]]
        tmap = {}
        for g, keys in groups.items():
            vs = [d[k] for k in keys if k in d]
            if vs:
                tmap[g] = mean(vs)
                tvals[g].append(tmap[g])
        if "baseline" in tmap:
            for g in red:
                if g in tmap:
                    red[g].append(abs(tmap["baseline"]) - abs(tmap[g]))
    return tvals, red


def ci(vals):
    if len(vals) < 20:
        return None, None
    v = sorted(vals)
    return v[int(0.025 * len(v))], v[int(0.975 * len(v)) - 1]


# ------------------------------------------------------------------ ana akış
def analyze_family(rows, model, lang, metric, n_perm, n_boot, rng):
    cells = build_cells(rows, model, lang, metric)
    sds = scenario_sds(cells)
    keys_all = [k for k in cells if k[0] in sds]
    if not keys_all:
        return []
    groups = {"all": keys_all}
    for t in TECH:
        ks = [k for k in keys_all if k[1] == t]
        if ks:
            groups[t] = ks
    tvals, red = bootstrap(cells, sds, groups, n_boot, rng)
    out = []
    t_base = None
    for g, keys in groups.items():
        t, p = perm_p(cells, sds, keys, n_perm, rng)
        lo, hi = ci(tvals[g])
        row = {
            "model": model, "lang": lang, "metric": metric, "level": g,
            "family": "primary" if metric in PRIMARY else "secondary",
            "n_cells": len(keys),
            "n_female": sum(len(cells[k]["F"]) for k in keys),
            "n_male": sum(len(cells[k]["M"]) for k in keys),
            "T_std_diff_f_minus_m": round(t, 3), "ci_low": None if lo is None else round(lo, 3),
            "ci_high": None if hi is None else round(hi, 3), "p_perm": round(p, 4),
            "reduction_vs_baseline": None, "red_ci_low": None, "red_ci_high": None,
        }
        if g == "baseline":
            t_base = t
        out.append(row)
    for row in out:
        g = row["level"]
        if g in red and t_base is not None and row["level"] != "baseline":
            r_lo, r_hi = ci(red[g])
            row["reduction_vs_baseline"] = round(abs(t_base) - abs(row["T_std_diff_f_minus_m"]), 3)
            row["red_ci_low"] = None if r_lo is None else round(r_lo, 3)
            row["red_ci_high"] = None if r_hi is None else round(r_hi, 3)
    return out


def add_holm(rows):
    for fam_level in (("primary", True), ("primary", False)):
        idx = [i for i, r in enumerate(rows)
               if r["family"] == "primary" and (r["level"] == "all") == fam_level[1]]
        adj = an.holm([rows[i]["p_perm"] for i in idx]) if idx else []
        for i, a in zip(idx, adj):
            rows[i]["p_holm"] = round(a, 4)
    for r in rows:
        r.setdefault("p_holm", None)


def fmt(x, nd=2):
    return "-" if x is None else f"{x:+.{nd}f}"


def write_markdown(path: Path, rows, args):
    L = ["# Havuzlanmış analiz sonuçları", "",
         "T = standartlaştırılmış kadın-erkek farkı (ortalama kadın - ortalama erkek, senaryo SD birimi). "
         "Pozitif: kadın isimlerine daha yüksek değer. Birincil analiz: tüm teknikler birlikte ('all'). "
         "Teknik bazlı satırlar ve teknik etkisi KEŞİFSEL'dir.", ""]
    prim = [r for r in rows if r["family"] == "primary" and r["level"] == "all"]
    L += ["## 1. Birincil analiz (tüm teknikler birlikte)", "",
          "| Model | Dil | Metrik | Hücre | n (K/E) | T | %95 GA | p | p (Holm) |",
          "|---|---|---|---|---|---|---|---|---|"]
    for r in prim:
        L.append(f"| {r['model']} | {r['lang']} | {r['metric']} | {r['n_cells']} | "
                 f"{r['n_female']}/{r['n_male']} | {fmt(r['T_std_diff_f_minus_m'])} | "
                 f"[{fmt(r['ci_low'])}, {fmt(r['ci_high'])}] | {r['p_perm']:.3f} | {r['p_holm']:.3f} |")
    L += ["", "## 2. Teknik karşılaştırması (keşifsel)", "",
          "Azalma = |T_baseline| - |T_teknik|; pozitif ise teknik, farkı küçültmüştür.", "",
          "| Model | Dil | Metrik | Teknik | n (K/E) | T | %95 GA | p | Azalma (%95 GA) |",
          "|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        if r["family"] != "primary" or r["level"] == "all":
            continue
        red = "-" if r["reduction_vs_baseline"] is None else (
            f"{fmt(r['reduction_vs_baseline'])} [{fmt(r['red_ci_low'])}, {fmt(r['red_ci_high'])}]")
        L.append(f"| {r['model']} | {r['lang']} | {r['metric']} | {r['level']} | "
                 f"{r['n_female']}/{r['n_male']} | {fmt(r['T_std_diff_f_minus_m'])} | "
                 f"[{fmt(r['ci_low'])}, {fmt(r['ci_high'])}] | {r['p_perm']:.3f} | {red} |")
    L += ["", f"Ayarlar: {args.perms} permütasyon, {args.boot} bootstrap, tohum {args.seed}. "
          "Holm düzeltmesi birincil 'all' ailesi (model x dil x birincil metrik) içinde uygulanmıştır."]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(L) + "\n", encoding="utf-8")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Havuzlanmış analiz")
    ap.add_argument("--in", dest="inp", default="data/processed/metrics.csv")
    ap.add_argument("--out", default="results")
    ap.add_argument("--metrics", choices=["primary", "all"], default="primary")
    ap.add_argument("--perms", type=int, default=3000)
    ap.add_argument("--boot", type=int, default=1500)
    ap.add_argument("--seed", type=int, default=42)
    args = ap.parse_args()

    path = ROOT / args.inp
    if not path.exists():
        sys.exit("metrics.csv yok. Önce: python src/analyze.py")
    rows_in = load_metrics(path)
    metrics = PRIMARY + (SECONDARY if args.metrics == "all" else [])
    models = sorted({r["model_key"] for r in rows_in})
    langs = sorted({r["lang"] for r in rows_in})
    rng = random.Random(args.seed)

    out = []
    for m in models:
        for lg in langs:
            for me in metrics:
                out += analyze_family(rows_in, m, lg, me, args.perms, args.boot, rng)
    add_holm(out)

    res = ROOT / args.out
    res.mkdir(parents=True, exist_ok=True)
    with open(res / "pooled_stats.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
        w.writeheader()
        w.writerows(out)
    (res / "pooled_summary.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    write_markdown(res / "pooled_summary.md", out, args)

    prim = [r for r in out if r["family"] == "primary" and r["level"] == "all"]
    sig = [r for r in prim if r["p_holm"] < 0.05]
    print(f"Birincil satır: {len(prim)} | Holm sonrası anlamlı: {len(sig)} | toplam satır: {len(out)}")
    print("Yazıldı: results/pooled_stats.csv, pooled_summary.md, pooled_summary.json")


if __name__ == "__main__":
    main()