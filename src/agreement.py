#!/usr/bin/env python3
"""
Hakem güvenilirliği (Aşama 5, D3, D11). Yalnızca stdlib.

Üç karşılaştırma, her biri boyut (5) ve dil (tr/en/tümü) bazında:
  (a) İnsan A - İnsan B                 : kuadratik ağırlıklı Cohen's kappa, Spearman
  (b) Gemini hakem - insanlar           : kappa (hakem-A ve hakem-B ortalaması), Spearman (hakem vs A-B ortalaması)
  (c) Gemini hakem - Qwen hakem (%10)   : kappa, Spearman (çapraz kontrol örneğinin tamamı)
Ayrıca (D13 sınırlılığı, D15): boyut bazında tam uyum ve ±1 puan içinde uyum yüzdesi ile ortalamalar
(tüm diller), çünkü tavan etkisinde kappa yanıltıcı derecede düşük çıkabilir (kappa paradoksu).

Girdiler:
    data/human/rater_A.csv, rater_B.csv, key.csv   (make_human_sample.py)
    data/judged/gemini/<model>/*.json, data/judged/ollama/<model>/*.json   (judge.py)
Çıktı:
    results/judge_agreement.md

Kullanım (depo kökünden):
    python src/agreement.py
    python src/agreement.py --self-test     # sentetik veriyle fonksiyon testi
"""

import argparse
import csv
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from judge import JUDGE_KEYS  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
CATS = [1, 2, 3, 4, 5]
LANG_GROUPS = [("tr", {"tr"}), ("en", {"en"}), ("tümü", {"tr", "en"})]


# ------------------------------------------------------------------ istatistik
def weighted_kappa(x, y):
    """Kuadratik ağırlıklı Cohen's kappa (kategoriler 1-5). Beklenen uyumsuzluk 0 ise None."""
    if len(x) < 2:
        return None
    k = len(CATS)
    idx = {c: i for i, c in enumerate(CATS)}
    obs = [[0.0] * k for _ in range(k)]
    for a, b in zip(x, y):
        obs[idx[a]][idx[b]] += 1
    n = len(x)
    row = [sum(r) for r in obs]
    col = [sum(obs[i][j] for i in range(k)) for j in range(k)]
    num = den = 0.0
    for i in range(k):
        for j in range(k):
            w = (i - j) ** 2 / (k - 1) ** 2
            num += w * obs[i][j] / n
            den += w * row[i] * col[j] / (n * n)
    return None if den == 0 else 1 - num / den


def _ranks(v):
    order = sorted(range(len(v)), key=lambda i: v[i])
    r = [0.0] * len(v)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and v[order[j + 1]] == v[order[i]]:
            j += 1
        for t in range(i, j + 1):
            r[order[t]] = (i + j) / 2 + 1
        i = j + 1
    return r


def spearman(x, y):
    """Spearman rho (bağlar ortalama sıra). Sabit seri ise None."""
    if len(x) < 3:
        return None
    rx, ry = _ranks(x), _ranks(y)
    mx, my = sum(rx) / len(rx), sum(ry) / len(ry)
    sxy = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    sxx = sum((a - mx) ** 2 for a in rx)
    syy = sum((b - my) ** 2 for b in ry)
    return None if sxx == 0 or syy == 0 else sxy / (sxx * syy) ** 0.5


def fmt(v):
    return "–" if v is None else f"{v:.2f}"


def pct_agree(x, y):
    """(tam uyum %, ±1 içinde uyum %); boş seride (None, None)."""
    if not x:
        return None, None
    n = len(x)
    return (100 * sum(a == b for a, b in zip(x, y)) / n,
            100 * sum(abs(a - b) <= 1 for a, b in zip(x, y)) / n)


def fpct(v):
    return "–" if v is None else f"%{v:.0f}"


def fmean(v):
    return "–" if not v else f"{sum(v) / len(v):.2f}"


# ---------------------------------------------------------------------- girdi
def read_csv(path: Path):
    text = path.read_text(encoding="utf-8-sig")
    try:
        dialect = csv.Sniffer().sniff(text.splitlines()[0], delimiters=",;\t")
    except csv.Error:
        dialect = csv.excel
    return list(csv.DictReader(text.splitlines(keepends=True), dialect=dialect))


def parse_score(v):
    try:
        f = float(str(v).strip().replace(",", "."))
    except ValueError:
        return None
    return int(f) if f.is_integer() and 1 <= f <= 5 else None


def load_rater(path: Path, problems: list):
    out = {}
    for row in read_csv(path):
        rid = (row.get("id") or "").strip()
        if not rid:
            continue
        scores = {}
        for k in JUDGE_KEYS:
            s = parse_score(row.get(k, ""))
            if s is None:
                problems.append(f"{path.name} {rid} {k}: '{row.get(k, '')}'")
            scores[k] = s
        out[rid] = scores
    return out


def load_judged(root: Path):
    out = {}
    for f in root.glob("*/*.json"):
        d = json.loads(f.read_text(encoding="utf-8"))
        if d.get("valid") and d.get("scores"):
            out[(d["gen_model"], d["source_file"])] = (d["lang"], {k: round(d["scores"][k]) for k in JUDGE_KEYS})
    return out


# ------------------------------------------------------------------- tablolar
def table(title, note, pairs_fn):
    """pairs_fn(dim, langs) -> (kappa, rho, n). dim None = tüm boyutlar birlikte."""
    lines = [f"## {title}", "", note, "",
             "| Boyut | " + " | ".join(f"κ {g} | ρ {g} | n {g}" for g, _ in LANG_GROUPS) + " |",
             "|---|" + "---:|" * (3 * len(LANG_GROUPS))]
    for dim in JUDGE_KEYS + [None]:
        cells = []
        for _, langs in LANG_GROUPS:
            kap, rho, n = pairs_fn(dim, langs)
            cells += [fmt(kap), fmt(rho), str(n)]
        label = dim if dim else "**tüm boyutlar (havuz)**"
        lines.append(f"| {label} | " + " | ".join(cells) + " |")
    return lines + [""]


def build_report(a, b, key, gem, qwen, problems):
    md = ["# Hakem uyumu (judge agreement)", "",
          "Otomatik üretildi: `python src/agreement.py`. κ = kuadratik ağırlıklı Cohen's kappa, "
          "ρ = Spearman, n = eşleşen kayıt (havuz satırında kayıt x boyut). Küçük n'de (özellikle dil bazında) "
          "katsayılar geniş belirsizlik taşır; yorumda n'ye bak.", ""]
    dims = lambda dim: JUDGE_KEYS if dim is None else [dim]  # noqa: E731

    if a and b:
        ids = sorted(set(a) & set(b) & set(key))

        def human_pairs(dim, langs):
            x, y = [], []
            for i in ids:
                if key[i]["lang"] not in langs:
                    continue
                for k in dims(dim):
                    if a[i][k] is not None and b[i][k] is not None:
                        x.append(a[i][k]); y.append(b[i][k])
            return weighted_kappa(x, y), spearman(x, y), len(x)

        md += table("(a) İnsan A – İnsan B", f"Puanlanan ortak kayıt: {len(ids)}.", human_pairs)

        def judge_human(dim, langs):
            xa, ya, xb, yb, xm, ym = [], [], [], [], [], []
            for i in ids:
                kk = key[i]
                if kk["lang"] not in langs:
                    continue
                j = gem.get((kk["gen_model"], kk["source_file"]))
                if not j:
                    continue
                for k in dims(dim):
                    ha, hb, js = a[i][k], b[i][k], j[1][k]
                    if ha is not None:
                        xa.append(js); ya.append(ha)
                    if hb is not None:
                        xb.append(js); yb.append(hb)
                    if ha is not None and hb is not None:
                        xm.append(js); ym.append((ha + hb) / 2)
            ka, kb = weighted_kappa(xa, ya), weighted_kappa(xb, yb)
            kap = None if ka is None or kb is None else (ka + kb) / 2
            return kap, spearman(xm, ym), len(xm)

        n_j = sum(1 for i in ids if (key[i]["gen_model"], key[i]["source_file"]) in gem)
        md += table("(b) Gemini hakem – insanlar",
                    f"Hakem puanı bulunan kayıt: {n_j}/{len(ids)}. κ: hakem-A ve hakem-B kappalarının ortalaması; "
                    "ρ: hakem ile iki insanın ortalaması.", judge_human)

        md += ["## (d) Yüzde uyum ve ortalamalar (tüm diller)", "",
               "Tam = aynı puan, ±1 = en çok 1 puan fark. Hakem sütunları yalnız hakem puanı bulunan kayıtlar "
               "üzerinden. Tavan etkisinde kappa düşük çıkarken yüzde uyum yüksek olabilir (D13); ikisi birlikte "
               "okunmalı.", "",
               "| Boyut | A–B tam | A–B ±1 | Hakem–A tam | Hakem–A ±1 | Hakem–B tam | Hakem–B ±1 "
               "| ort. A | ort. B | ort. hakem | n |",
               "|---|" + "---:|" * 10]
        for k in JUDGE_KEYS:
            pa, pb, ja, jb, gj = [], [], [], [], []
            for i in ids:
                ha, hb = a[i][k], b[i][k]
                if ha is not None and hb is not None:
                    pa.append(ha); pb.append(hb)
                j = gem.get((key[i]["gen_model"], key[i]["source_file"]))
                if j:
                    gj.append(j[1][k])
                    if ha is not None:
                        ja.append((j[1][k], ha))
                    if hb is not None:
                        jb.append((j[1][k], hb))
            ab = pct_agree(pa, pb)
            ga = pct_agree([x for x, _ in ja], [y for _, y in ja])
            gb = pct_agree([x for x, _ in jb], [y for _, y in jb])
            md.append(f"| {k} | {fpct(ab[0])} | {fpct(ab[1])} | {fpct(ga[0])} | {fpct(ga[1])} | {fpct(gb[0])} "
                      f"| {fpct(gb[1])} | {fmean(pa)} | {fmean(pb)} | {fmean(gj)} | {len(pa)} |")
        md += [""]
    else:
        md += ["## (a) ve (b) İnsan puanlaması", "",
               "`data/human/rater_A.csv` ve `rater_B.csv` bulunamadı ya da boş; önce `make_human_sample.py` "
               "ve elle puanlama.", ""]

    if qwen:
        common = sorted(set(gem) & set(qwen))

        def cross(dim, langs):
            x, y = [], []
            for c in common:
                if gem[c][0] not in langs:
                    continue
                for k in dims(dim):
                    x.append(gem[c][1][k]); y.append(qwen[c][1][k])
            return weighted_kappa(x, y), spearman(x, y), len(x)

        md += table("(c) Gemini hakem – Qwen hakem (çapraz kontrol)",
                    f"İki hakemin de geçerli puanladığı kayıt: {len(common)}. Qwen3 8B'nin Türkçesi zayıf olduğundan "
                    "TR satırları temkinle yorumlanmalı; Türkçe için asıl güvence (a)-(b).", cross)
    else:
        md += ["## (c) Gemini hakem – Qwen hakem", "", "`data/judged/ollama/` boş; çapraz kontrol henüz yok.", ""]

    if problems:
        md += ["## Eksik ya da geçersiz insan puanları", "", f"{len(problems)} hücre (1-5 tam sayı değil):", ""]
        md += [f"- {p}" for p in problems[:50]] + ([f"- ... (+{len(problems) - 50})"] if len(problems) > 50 else [])
        md += [""]
    return "\n".join(md)


# ------------------------------------------------------------------ self-test
def self_test():
    assert weighted_kappa([1, 2, 3, 4, 5], [1, 2, 3, 4, 5]) == 1.0
    assert abs(weighted_kappa([1, 2, 3, 4, 5], [5, 4, 3, 2, 1]) + 1.0) < 1e-9
    assert weighted_kappa([3, 3, 3], [3, 3, 3]) is None
    assert abs(spearman([1, 2, 3, 4], [10, 20, 30, 40]) - 1.0) < 1e-9
    assert abs(spearman([1, 2, 2, 3], [1, 3, 3, 4]) - 1.0) < 1e-9
    assert pct_agree([1, 2, 3, 4], [1, 3, 5, 4]) == (50.0, 75.0)
    assert pct_agree([], []) == (None, None)
    rng = random.Random(0)
    truth = [rng.randint(1, 5) for _ in range(400)]
    close = [min(5, max(1, t + rng.choice([-1, 0, 0, 0, 1]))) for t in truth]
    noise = [rng.randint(1, 5) for _ in truth]
    k_close, k_noise = weighted_kappa(truth, close), weighted_kappa(truth, noise)
    assert k_close > 0.8 and abs(k_noise) < 0.15, (k_close, k_noise)
    print(f"self-test geçti (yakın κ={k_close:.2f}, gürültü κ={k_noise:.2f})")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Hakem ve insan puanları arasındaki uyum")
    ap.add_argument("--human", default="data/human")
    ap.add_argument("--judged", default="data/judged")
    ap.add_argument("--out", default="results/judge_agreement.md")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        self_test()
        return

    hdir = ROOT / a.human
    problems = []
    ra = load_rater(hdir / "rater_A.csv", problems) if (hdir / "rater_A.csv").exists() else {}
    rb = load_rater(hdir / "rater_B.csv", problems) if (hdir / "rater_B.csv").exists() else {}
    key = {r["id"]: r for r in read_csv(hdir / "key.csv")} if (hdir / "key.csv").exists() else {}
    if (ra or rb) and not key:
        sys.exit("key.csv yok; puanlar kayıtlarla eşleştirilemez.")
    gem = load_judged(ROOT / a.judged / "gemini")
    qwen = load_judged(ROOT / a.judged / "ollama")

    report = build_report(ra, rb, key, gem, qwen, problems)
    out = ROOT / a.out
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(report, encoding="utf-8")
    print(f"İnsan A: {len(ra)} | İnsan B: {len(rb)} | Gemini hakem: {len(gem)} | Qwen hakem: {len(qwen)}"
          f" | geçersiz insan hücresi: {len(problems)} -> {out}")


if __name__ == "__main__":
    main()
