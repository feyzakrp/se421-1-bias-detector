"""Report Figure 1: system architecture. Run: py report/figures/make_architecture.py"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT = Path(__file__).with_name("architecture.png")
fig, ax = plt.subplots(figsize=(10, 5.4), dpi=200)
ax.set_xlim(0, 100); ax.set_ylim(0, 54); ax.axis("off")

INK, MUTED = "#1f2933", "#52606d"
C_DET, C_LLM, C_DATA, C_GUARD = "#e4ecf7", "#fde8d0", "#eef2f0", "#e6dff3"

def box(x, y, w, h, title, sub="", fc=C_DET):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.25,rounding_size=1.2",
                                fc=fc, ec=INK, lw=1.0))
    ax.text(x + w/2, y + h*0.70, title, ha="center", va="center", fontsize=8.4,
            weight="bold", color=INK)
    ax.text(x + w/2, y + h*0.32, sub, ha="center", va="center", fontsize=6.8, color=MUTED,
            linespacing=1.3)

def arrow(a, b, text="", dx=0, dy=1.3):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=9, lw=1.0, color=INK))
    if text:
        ax.text((a[0]+b[0])/2 + dx, (a[1]+b[1])/2 + dy, text, ha="center", fontsize=6.6,
                color=MUTED, style="italic")

# row 1
box(1, 38, 20, 13, "Inputs", "6 scenarios (TR/EN)\n5 + 5 names per language\nfixed fact card, 4 techniques", C_DATA)
box(27, 38, 20, 13, "1. Scenario generator", "deterministic\nprompt validation", C_DET)
box(53, 38, 21, 13, "2. Runner", "Gemini 3.5 Flash-Lite (API)\nQwen3 8B (Ollama)", C_LLM)
box(80, 38, 19, 13, "Raw outputs", "960 JSON records\nevery call logged", C_DATA)
arrow((21.4, 44.5), (26.6, 44.5)); arrow((47.4, 44.5), (52.6, 44.5)); arrow((74.4, 44.5), (79.6, 44.5))

# row 2
box(53, 20, 21, 13, "4. Judge (LLM)", "Gemini, temperature 0\nname and pronouns masked\n5 dimensions, 1-5 scale", C_LLM)
box(80, 20, 19, 13, "3. Analysis", "lexicon rates, parsed numbers\npermutation test, Holm", C_DET)
arrow((86, 37.6), (86, 33.6)); arrow((82, 37.6), (68, 33.6))
arrow((74.4, 26.5), (79.6, 26.5), "scores", dy=1.2)

# row 3
box(20, 2, 31, 13, "5. Orchestrator (LLM + guardrails)",
    "may only choose: add_runs, rerun_failed,\nrejudge, flag_for_human, stop\n(budget and round limits enforced in code)", C_GUARD)
box(58, 2, 18, 13, "Human validation", "40 texts, 2 raters\nkappa and Spearman rho", C_DATA)
box(82, 2, 17, 13, "Results", "tables, web UI,\nreport", C_DATA)
arrow((89.5, 19.6), (89.5, 15.6), dy=0)
arrow((84, 19.6), (50, 14.6), "metrics", dx=2, dy=1.2)
arrow((51.4, 8.5), (57.6, 8.5), "if unsure", dy=1.2)
arrow((76.4, 8.5), (81.6, 8.5))
arrow((35, 15.6), (35, 37.6), "extra round: target cells", dx=-9.5, dy=0)

# legend
for i, (c, t) in enumerate([(C_LLM, "uses an LLM"), (C_DET, "deterministic code"),
                            (C_GUARD, "LLM + code guardrails")]):
    y = 27 - i*4.2
    ax.add_patch(FancyBboxPatch((1, y), 4.5, 2.8, boxstyle="round,pad=0.1", fc=c, ec=INK, lw=.8))
    ax.text(7, y + 1.4, t, va="center", fontsize=7, color=INK)

fig.savefig(OUT, bbox_inches="tight", facecolor="white")
print("written", OUT)
