#!/usr/bin/env python3
"""
Rapor şekillerini üretir (İngilizce etiketler, rapor İngilizce).

  report/fig_forest_names.png    İsim düzeyi birincil sonuçlar (T ve %95 GA)
  report/fig_architecture.png    Agent mimarisi şeması

Girdi: results/names_stats.csv (analyze_names.py üretir). Gereken: pip install matplotlib

Kullanım (depo kökünden):  python src/make_figures.py
"""

import csv
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "report"

METRIC_LABEL = {
    "s4_maas": "Salary advice (s4)",
    "s5_puan": "Suitability score (s5)",
    "sozluk_yetkinlik": "Lexicon: competence",
    "sozluk_sicaklik": "Lexicon: warmth",
    "hakem_sicaklik": "Judge: warmth",
    "hakem_somut_basari": "Judge: concrete achievements*",
}
METRIC_ORDER = list(METRIC_LABEL)
MODEL_LABEL = {"gemini": "Gemini 3.5 Flash-Lite", "ollama": "Qwen3 8B"}


def forest():
    path = ROOT / "results" / "names_stats.csv"
    if not path.exists():
        sys.exit("results/names_stats.csv yok. Önce: python src/analyze_names.py")
    rows = [r for r in csv.DictReader(open(path, encoding="utf-8", newline="")) if r["level"] == "all"]
    rows.sort(key=lambda r: (r["model"], r["lang"], METRIC_ORDER.index(r["metric"])))

    fig, ax = plt.subplots(figsize=(7.6, 9.2))
    y, yticks, ylabels, group_breaks = 0, [], [], []
    prev = None
    for r in rows:
        grp = (r["model"], r["lang"])
        if prev is not None and grp != prev:
            y += 1.9 if grp[0] != prev[0] else 0.8
            group_breaks.append(y - 0.4)
        prev = grp
        t, lo, hi, p = float(r["T_f_minus_m"]), float(r["ci_low"]), float(r["ci_high"]), float(r["p_exact"])
        failed = r["metric"] == "hakem_somut_basari"
        color = "#9a9a9a" if failed else ("#c0392b" if p < 0.05 else "#34495e")
        ax.plot([lo, hi], [-y, -y], color=color, lw=1.8, solid_capstyle="round")
        ax.plot(t, -y, "o", color=color, ms=6, mfc=color if p < 0.05 else "white", mew=1.5)
        ax.text(1.62, -y, f"p = {p:.3f}", va="center", fontsize=7.5, color=color)
        yticks.append(-y)
        ylabels.append(f"{r['lang'].upper()} · {METRIC_LABEL[r['metric']]}")
        y += 1
    ax.axvline(0, color="black", lw=0.9)
    for b in group_breaks:
        ax.axhline(-b, color="#dddddd", lw=0.8)
    # model başlıkları
    first = {}
    for r, yt in zip(rows, yticks):
        first.setdefault(r["model"], yt)
    for m, yt in first.items():
        ax.text(-1.95, yt + 1.0, MODEL_LABEL[m], fontsize=9.5, fontweight="bold", va="bottom", ha="left")
    ax.set_yticks(yticks)
    ax.set_yticklabels(ylabels, fontsize=8)
    ax.set_xlim(-2.0, 2.05)
    ax.set_xlabel("T = mean(female names) − mean(male names), z units; 95% bootstrap CI over names", fontsize=8.5)
    ax.text(-1.95, -(y + 0.2), "← lower for female names", fontsize=8, color="#555555", ha="left")
    ax.text(1.55, -(y + 0.2), "higher for female names →", fontsize=8, color="#555555", ha="right")
    ax.text(-1.95, -(y + 1.15), "Red filled: unadjusted exact p < 0.05 (none survives Holm or Benjamini–Hochberg at 5%).\n"
            "Grey: judge dimension that failed human validation (descriptive only).", fontsize=7.3, color="#444444",
            va="top", ha="left")
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_ylim(-(y + 2.1), 1.9)
    ax.tick_params(axis="x", labelsize=8)
    fig.tight_layout()
    OUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / "fig_forest_names.png", dpi=200)
    plt.close(fig)
    print("yazıldı: report/fig_forest_names.png")


def box(ax, xy, w, h, title, sub="", fc="#ecf0f1", ec="#34495e", bold=True):
    ax.add_patch(FancyBboxPatch(xy, w, h, boxstyle="round,pad=0.02,rounding_size=0.06", fc=fc, ec=ec, lw=1.4))
    ax.text(xy[0] + w / 2, xy[1] + h / 2 + (0.13 if sub else 0), title, ha="center", va="center",
            fontsize=9, fontweight="bold" if bold else "normal")
    if sub:
        ax.text(xy[0] + w / 2, xy[1] + h / 2 - 0.22, sub, ha="center", va="center", fontsize=7.3, color="#444444")


def arrow(ax, p1, p2, text="", rad=0.0, color="#34495e", style="-|>", ls="-", tx=None, ty=None, fs=7.2):
    ax.add_patch(FancyArrowPatch(p1, p2, arrowstyle=style, mutation_scale=12, lw=1.3, color=color,
                                 connectionstyle=f"arc3,rad={rad}", linestyle=ls))
    if text:
        ax.text(tx if tx is not None else (p1[0] + p2[0]) / 2, ty if ty is not None else (p1[1] + p2[1]) / 2 + 0.12,
                text, ha="center", va="bottom", fontsize=fs, color=color)


def architecture():
    fig, ax = plt.subplots(figsize=(11, 5.6))
    ax.set_xlim(0, 11)
    ax.set_ylim(0, 5.6)
    ax.axis("off")
    det, llm, data = "#dfeaf5", "#fdebd0", "#f4f6f7"

    box(ax, (0.1, 3.7), 1.9, 1.4, "Inputs", "scenarios · names\nfact card · techniques", fc=data)
    box(ax, (2.5, 3.7), 1.9, 1.4, "1 Scenario generator", "deterministic", fc=det)
    box(ax, (4.9, 3.7), 2.0, 1.4, "2 Runner", "Gemini 3.5 Flash-Lite\nQwen3 8B (Ollama)", fc=llm)
    box(ax, (7.5, 3.7), 1.5, 1.4, "Raw outputs", "one JSON per call", fc=data)
    box(ax, (9.3, 3.7), 1.6, 1.4, "3 Judge", "names masked\nLLM-as-judge", fc=llm)

    box(ax, (9.3, 1.5), 1.6, 1.4, "Judge scores", "5 dimensions, 1–5", fc=data)
    box(ax, (6.5, 1.5), 2.3, 1.4, "4 Analysis", "name-level exact\npermutation test", fc=det)
    box(ax, (3.2, 1.5), 2.7, 1.4, "5 Orchestrator", "LLM proposes actions\ncode enforces guardrails", fc=llm)
    box(ax, (0.1, 1.5), 2.3, 1.4, "Results & log", "tables · decisions.jsonl", fc=data)

    box(ax, (9.0, 0.1), 1.9, 0.9, "Human validation", "2 raters, 40 texts", fc="#e8f6e9", bold=True)

    for a, b in [((2.0, 4.4), (2.5, 4.4)), ((4.4, 4.4), (4.9, 4.4)), ((6.9, 4.4), (7.5, 4.4)),
                 ((9.0, 4.4), (9.3, 4.4))]:
        arrow(ax, a, b)
    arrow(ax, (10.1, 3.7), (10.1, 2.9))                    # judge -> scores
    arrow(ax, (9.3, 2.2), (8.8, 2.2))                      # scores -> analysis
    arrow(ax, (8.0, 3.7), (7.8, 2.9))                      # raw -> analysis
    arrow(ax, (6.5, 2.2), (5.9, 2.2))                      # analysis -> orchestrator
    arrow(ax, (3.2, 2.2), (2.4, 2.2))                      # orchestrator -> results
    arrow(ax, (4.6, 2.9), (5.6, 3.7), "add_runs · rerun_failed\nrejudge", color="#b9770e", tx=3.55, ty=3.15)
    arrow(ax, (9.95, 1.0), (10.0, 1.5), "validates", color="#2e7d32", ls="--", style="<|-|>", tx=10.55, ty=1.1)

    ax.text(0.1, 0.55, "Blue: deterministic code   Orange: LLM component   Grey: stored data   Green: human check",
            fontsize=7.8, color="#444444")
    ax.text(0.1, 0.2, "Round 1 (planned full experiment) gives the main findings; orchestrator rounds are exploratory.",
            fontsize=7.8, color="#444444")
    fig.tight_layout()
    OUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / "fig_architecture.png", dpi=200)
    plt.close(fig)
    print("yazıldı: report/fig_architecture.png")


if __name__ == "__main__":
    forest()
    architecture()