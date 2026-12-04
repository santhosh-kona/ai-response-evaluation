from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"

df = pd.read_csv(RESULTS / "blind_comparison.csv")

print("Dataset shape:", df.shape)
print("\nAvailable columns:")
print(df.columns.tolist())

print("\nFirst five records:")
print(df.head())

print("\nMissing values:")
print(df.isna().sum())

print("\nComparison dataset loaded successfully.")

summary = df.groupby("model")[
    ["overall_score_original", "overall_score_blind"]
].mean()

summary.columns = ["Original Evaluation", "Blind Evaluation"]

summary.to_csv(RESULTS / "blind_model_summary.csv")

ax = summary.plot(
    kind="bar",
    figsize=(9, 6),
    color=["#64748b", "#0d9488"],
    width=0.6
)

ax.set_title("Original vs Blind Evaluation")
ax.set_ylabel("Average Score")
ax.set_xlabel("Model")
ax.set_ylim(0, 5.8)
ax.legend(loc="lower center", bbox_to_anchor=(0.5, -0.18), ncol=2)
ax.tick_params(axis="x", rotation=0)

for container in ax.containers:
    ax.bar_label(container, fmt="%.3f", padding=4)

plt.tight_layout()
plt.savefig(
    RESULTS / "blind_evaluation_comparison.png",
    dpi=300
)
plt.close()

print("\nFinal model summary:")
print(summary)
print("\nComparison chart generated successfully.")
