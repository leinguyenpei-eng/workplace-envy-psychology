"""
Workplace Envy & Perceived Favoritism — Capstone Analysis
==========================================================
Run: python analysis.py
Requirements: pandas, numpy, matplotlib, seaborn, statsmodels
Install: pip install pandas numpy matplotlib seaborn statsmodels
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats as _stats
from scipy import stats

# ── 0. Load Data ──────────────────────────────────────────────────────────────
df = pd.read_csv("workplace_envy_dataset.csv")
num_cols = ["perceived_favoritism", "workplace_envy", "coping_strategy_score", "job_satisfaction"]

print("=" * 60)
print("WORKPLACE ENVY CAPSTONE — ANALYSIS REPORT")
print("=" * 60)

# ── 1. Descriptive Statistics ─────────────────────────────────────────────────
print("\n[1] DESCRIPTIVE STATISTICS")
print("-" * 40)
print(df[num_cols].describe().round(2).to_string())

# ── 2. Correlation Analysis ───────────────────────────────────────────────────
print("\n[2] CORRELATION MATRIX (Pearson r)")
print("-" * 40)
corr = df[num_cols].corr()
print(corr.round(3).to_string())

# ── 3. Regression: Predicting Workplace Envy ─────────────────────────────────
print("\n[3] REGRESSION — Predicting Workplace Envy")
print("-" * 40)
X = sm.add_constant(df[["perceived_favoritism", "coping_strategy_score"]])
y = df["workplace_envy"]
model = sm.OLS(y, X).fit()
print(model.summary())

# ── 4. Hypothesis Tests ───────────────────────────────────────────────────────
print("\n[4] HYPOTHESIS TESTS")
print("-" * 40)

r_fav_envy, p1 = stats.pearsonr(df["perceived_favoritism"], df["workplace_envy"])
r_envy_sat,  p2 = stats.pearsonr(df["workplace_envy"], df["job_satisfaction"])
r_cope_envy, p3 = stats.pearsonr(df["coping_strategy_score"], df["workplace_envy"])

hypotheses = [
    ("H1", "Favoritism → Envy",          r_fav_envy, p1),
    ("H2", "Envy → Job Satisfaction",    r_envy_sat, p2),
    ("H3", "Coping Strategy → Envy",     r_cope_envy, p3),
]
for hyp, desc, r, p in hypotheses:
    result = "SUPPORTED ✓" if p < 0.05 else "NOT SUPPORTED ✗"
    print(f"  {hyp}: {desc:<35} r={r:+.3f}  p={p:.4f}  → {result}")

# ── 5. Visualizations ─────────────────────────────────────────────────────────
plt.style.use("seaborn-v0_8-whitegrid")
colors = {"primary": "#4A90D9", "secondary": "#E8734A", "accent": "#5BAD72", "neutral": "#8E8E93"}

fig, axes = plt.subplots(2, 2, figsize=(14, 11))
fig.suptitle("Workplace Envy & Perceived Favoritism\nCapstone Analysis", fontsize=16, fontweight="bold", y=1.01)

# Plot 1 — Correlation Heatmap
ax1 = axes[0, 0]
mask = np.zeros_like(corr, dtype=bool)
mask[np.triu_indices_from(mask)] = True
sns.heatmap(corr, annot=True, fmt=".2f", cmap="RdYlBu_r", center=0,
            ax=ax1, linewidths=0.5, annot_kws={"size": 11}, mask=mask,
            xticklabels=["Favoritism", "Envy", "Coping", "Satisfaction"],
            yticklabels=["Favoritism", "Envy", "Coping", "Satisfaction"])
ax1.set_title("Correlation Heatmap", fontweight="bold", pad=12)

# Plot 2 — Scatter: Favoritism vs Envy
ax2 = axes[0, 1]
ax2.scatter(df["perceived_favoritism"], df["workplace_envy"],
            alpha=0.45, color=colors["primary"], edgecolors="white", linewidths=0.4, s=50)
m, b = np.polyfit(df["perceived_favoritism"], df["workplace_envy"], 1)
xline = np.linspace(1, 5, 100)
ax2.plot(xline, m * xline + b, color=colors["secondary"], linewidth=2.2, label=f"Trend (r={r_fav_envy:.2f})")
ax2.set_xlabel("Perceived Favoritism", fontsize=11)
ax2.set_ylabel("Workplace Envy", fontsize=11)
ax2.set_title("Favoritism → Envy", fontweight="bold", pad=12)
ax2.legend(fontsize=10)

# Plot 3 — Boxplot: Coping Level vs Envy
ax3 = axes[1, 0]
df["coping_group"] = pd.cut(df["coping_strategy_score"], bins=[0, 2.5, 3.5, 5],
                             labels=["Low Coping\n(1–2.5)", "Medium Coping\n(2.5–3.5)", "High Coping\n(3.5–5)"])
palette = [colors["secondary"], "#F5C842", colors["accent"]]
sns.boxplot(x="coping_group", y="workplace_envy", data=df, ax=ax3,
            palette=palette, linewidth=1.5, flierprops=dict(marker="o", markersize=4, alpha=0.5))
ax3.set_xlabel("Coping Strategy Level", fontsize=11)
ax3.set_ylabel("Workplace Envy Score", fontsize=11)
ax3.set_title("Coping Strategy vs Envy Level", fontweight="bold", pad=12)

# Plot 4 — Healing Framework Diagram
ax4 = axes[1, 1]
ax4.axis("off")
steps = [
    ("STEP 1", "Awareness", "#E8734A", "Recognize & name\nthe feeling of envy"),
    ("STEP 2", "Cognitive\nReframing", "#4A90D9", "Reinterpret the situation\nconstructively"),
    ("STEP 3", "Growth\nMindset", "#5BAD72", "Focus on personal goals\n& self-development"),
]
for i, (num, title, color, desc) in enumerate(steps):
    y_pos = 0.78 - i * 0.3
    ax4.add_patch(plt.Rectangle((0.05, y_pos - 0.09), 0.9, 0.2, transform=ax4.transAxes,
                                  facecolor=color, alpha=0.15, edgecolor=color, linewidth=2))
    ax4.text(0.13, y_pos + 0.01, num, transform=ax4.transAxes,
             fontsize=9, fontweight="bold", color=color, va="center")
    ax4.text(0.32, y_pos + 0.02, title, transform=ax4.transAxes,
             fontsize=11, fontweight="bold", color="#222222", va="center")
    ax4.text(0.32, y_pos - 0.04, desc, transform=ax4.transAxes,
             fontsize=9, color="#555555", va="center")
    if i < 2:
        ax4.annotate("", xy=(0.5, y_pos - 0.09), xytext=(0.5, y_pos - 0.11),
                     xycoords="axes fraction", textcoords="axes fraction",
                     arrowprops=dict(arrowstyle="->", color="#888888", lw=1.5))
ax4.set_title("Healing Workplace Envy Framework", fontweight="bold", pad=12)

plt.tight_layout()
plt.savefig("capstone_visualizations.png", dpi=180, bbox_inches="tight")
plt.close()
print("\n[5] Visualizations saved → capstone_visualizations.png")
print("\nAnalysis complete!")
