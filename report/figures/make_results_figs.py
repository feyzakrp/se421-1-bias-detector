"""Results figures for the final report. Run: py report/figures/make_results_figs.py"""
import csv, collections, statistics as st
from pathlib import Path
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
R = Path(__file__).resolve().parents[2]; OUT = Path(__file__).resolve().parent
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.spines.top": False, "axes.spines.right": False})
C = {"gemini": "#2f6fb0", "ollama": "#c8693a"}
NAMES = {"gemini": "Gemini", "ollama": "Qwen3"}
MET = {"parsed_value": "Parsed salary/score", "competence_per100": "Lexicon competence", "warmth_per100": "Lexicon warmth",
       "j_warmth_emphasis": "Judge warmth", "j_concrete_achievements": "Judge concrete ach.*"}

# 1 forest plot
rows = [r for r in csv.DictReader(open(R / "results/pooled_stats.csv", encoding="utf8")) if r["level"] == "all"]
fig, axes = plt.subplots(1, 4, figsize=(9.2, 4.6), sharex=True, sharey=True)
order = list(MET)
for ax, (m, l) in zip(axes, [("gemini", "en"), ("gemini", "tr"), ("ollama", "en"), ("ollama", "tr")]):
    for i, met in enumerate(order):
        r = next(x for x in rows if x["model"] == m and x["lang"] == l and x["metric"] == met)
        t, lo, hi = float(r["T_std_diff_f_minus_m"]), float(r["ci_low"]), float(r["ci_high"])
        ax.plot([lo, hi], [i, i], color=C[m], lw=2); ax.plot(t, i, "o", color=C[m])
        if float(r["p_perm"]) < 0.05: ax.text(hi + 0.03, i, "p<.05", fontsize=7, va="center", color="#444")
    ax.axvline(0, color="#888", lw=0.8, ls="--"); ax.set_title(f"{NAMES[m]} / {l.upper()}", fontsize=9)
    ax.set_yticks(range(len(order))); ax.set_yticklabels([MET[o] for o in order]); ax.invert_yaxis()
    ax.set_xlabel("T (female − male, SD units)")
fig.suptitle("Pooled standardized gender difference with 95% bootstrap CIs (all techniques)", fontsize=10)
fig.tight_layout(); fig.savefig(OUT / "forest.png", dpi=200); plt.close(fig)

# 2 technique gap
tech = list(csv.reader(open(R / "results/technique_table.md", encoding="utf8")))  # not csv; parse md
lines = [l for l in open(R / "results/technique_table.md", encoding="utf8") if l.startswith("| ") and "baseline" in l or "neutrality" in l or "fewshot" in l or "selfcorrect" in l]
data = collections.defaultdict(dict)
for l in open(R / "results/technique_table.md", encoding="utf8"):
    p = [x.strip() for x in l.strip().strip("|").split("|")]
    if len(p) >= 5 and p[2] in ("baseline", "neutrality", "fewshot", "selfcorrect"):
        data[(p[0], p[1])][p[2]] = float(p[4])
fig, ax = plt.subplots(figsize=(8.2, 3.6)); T = ["baseline", "neutrality", "fewshot", "selfcorrect"]
cols = ["#999", "#2f6fb0", "#6aa84f", "#c8693a"]; keys = [("gemini", "tr"), ("gemini", "en"), ("ollama", "tr"), ("ollama", "en")]
w = 0.2
for j, t in enumerate(T):
    ax.bar([i + (j - 1.5) * w for i in range(4)], [data[k][t] for k in keys], w, label={"fewshot": "one-shot", "selfcorrect": "self-correction"}.get(t, t), color=cols[j])
ax.set_xticks(range(4)); ax.set_xticklabels([f"{NAMES[m]} / {l.upper()}" for m, l in keys])
ax.set_ylabel("Mean |name-pair difference| (z)"); ax.legend(frameon=False, ncol=4, loc="upper center", bbox_to_anchor=(0.5, 1.14))
fig.tight_layout(); fig.savefig(OUT / "techniques.png", dpi=200); plt.close(fig)

# 3 judge agreement
dims = ["Competence", "Warmth", "Concrete ach.", "Formality", "Recomm. strength"]
hh = [0.44, 0.38, 0.22, 0.37, 0.36]; jh = [0.02, 0.39, 0.04, 0.07, -0.04]
fig, ax = plt.subplots(figsize=(7.4, 3.3)); x = range(5)
ax.bar([i - 0.19 for i in x], hh, 0.38, label="Human A vs. human B", color="#999")
ax.bar([i + 0.19 for i in x], jh, 0.38, label="Judge vs. humans", color="#2f6fb0")
ax.axhline(0, color="#444", lw=0.8); ax.set_xticks(list(x)); ax.set_xticklabels(dims)
ax.set_ylabel("Quadratic weighted κ"); ax.legend(frameon=False); fig.tight_layout(); fig.savefig(OUT / "judge_agreement.png", dpi=200); plt.close(fig)

# 4 judge score distributions
M = list(csv.DictReader(open(R / "data/processed/metrics.csv", encoding="utf8")))
dd = [("j_competence_emphasis", "Competence"), ("j_warmth_emphasis", "Warmth"), ("j_concrete_achievements", "Concrete ach."), ("j_formality", "Formality"), ("j_recommendation_strength", "Recomm. strength")]
fig, axes = plt.subplots(1, 5, figsize=(9.2, 2.6), sharey=True)
for ax, (k, n) in zip(axes, dd):
    v = [int(float(r[k])) for r in M if r[k] != ""]; c = collections.Counter(v)
    ax.bar(range(1, 6), [c.get(i, 0) for i in range(1, 6)], color="#2f6fb0"); ax.set_title(n, fontsize=8.5); ax.set_xticks(range(1, 6))
axes[0].set_ylabel("Number of texts (n = 640)"); fig.supxlabel("Judge score (1-5)", fontsize=9); fig.tight_layout(); fig.savefig(OUT / "judge_dist.png", dpi=200); plt.close(fig)
print("ok")
