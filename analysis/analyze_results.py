from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt


# Project paths
ROOT = Path(__file__).resolve().parents[1]
SCORES_FILE = ROOT / "evaluation" / "scores.csv"
OUTPUT_DIR = ROOT / "results"
OUTPUT_DIR.mkdir(exist_ok=True)

# Evaluation criteria
CRITERIA = [
    "factual_accuracy",
    "instruction_following",
    "relevance",
    "clarity",
    "completeness",
]

# Load evaluation dataset
df = pd.read_csv(SCORES_FILE)

# Validate dataset
assert len(df) == 100, "Expected 100 responses"
assert df["prompt_id"].nunique() == 50
assert not df.duplicated(
    ["prompt_id", "response_id"]
).any()

assert df[CRITERIA + ["overall_score"]].notna().all().all()
assert df[CRITERIA].isin(range(1, 6)).all().all()

assert (
    df[CRITERIA].mean(axis=1)
    .sub(df["overall_score"])
    .abs()
    .lt(0.000001)
    .all()
), "Incorrect overall scores"

assert df.groupby("prompt_id")["response_id"].apply(
    lambda x: set(x) == {"A", "B"}
).all()

assert df["preferred_response"].isin(
    ["A", "B", "Tie"]
).all()

assert df.groupby("prompt_id")[
    "preferred_response"
].nunique().eq(1).all()

print("Dataset validation successful.")

# Assign prompt categories
def get_category(prompt_id):
    number = int(prompt_id[1:])

    if 1 <= number <= 10:
        return "General Knowledge"
    elif 11 <= number <= 20:
        return "Logical Reasoning"
    elif 21 <= number <= 30:
        return "Mathematics"
    elif 31 <= number <= 40:
        return "Instruction Following"
    elif 41 <= number <= 50:
        return "Coding & Technology"

    raise ValueError(f"Invalid prompt ID: {prompt_id}")


df["category"] = df["prompt_id"].apply(get_category)

# Overall model performance
model_summary = df.groupby("model")[
    CRITERIA + ["overall_score"]
].mean().round(3)

print("\nOverall Model Performance:")
print(model_summary)

model_summary.to_csv(
    OUTPUT_DIR / "model_summary.csv"
)

# Category-wise performance
category_summary = df.pivot_table(
    index="category",
    columns="model",
    values="overall_score",
    aggfunc="mean",
).round(3)

print("\nCategory-wise Performance:")
print(category_summary)

category_summary.to_csv(
    OUTPUT_DIR / "category_summary.csv"
)

# Pairwise preference analysis
preferences = (
    df.drop_duplicates("prompt_id")["preferred_response"]
    .value_counts()
    .reindex(["A", "B", "Tie"], fill_value=0)
)

preferences.index = ["ChatGPT", "Gemini", "Tie"]

preference_summary = pd.DataFrame({
    "count": preferences,
    "percentage": preferences / 50 * 100,
})

print("\nResponse Preferences:")
print(preference_summary)

preference_summary.to_csv(
    OUTPUT_DIR / "preference_summary.csv"
)

# Chart 1: Overall model scores
ax = model_summary["overall_score"].plot(
    kind="bar",
    figsize=(8, 5),
    color=["#10A37F", "#4285F4"],
    rot=0,
)

ax.set_title("Overall Model Performance")
ax.set_ylabel("Average Score")
ax.set_ylim(0, 5.5)
ax.bar_label(ax.containers[0], fmt="%.3f")

plt.tight_layout()
plt.savefig(
    OUTPUT_DIR / "overall_performance.png",
    dpi=300,
)
plt.close()

# Chart 2: Category comparison
ax = category_summary.plot(
    kind="bar",
    figsize=(12, 6),
    color=["#10A37F", "#4285F4"],
    rot=20,
)

ax.set_title("Category-wise Model Performance")
ax.set_ylabel("Average Score")
ax.set_ylim(0, 5.5)
ax.legend(title="Model")

plt.tight_layout()
plt.savefig(
    OUTPUT_DIR / "category_comparison.png",
    dpi=300,
)
plt.close()

# Chart 3: Evaluation criteria
ax = model_summary[CRITERIA].T.plot(
    kind="bar",
    figsize=(12, 6),
    color=["#10A37F", "#4285F4"],
    rot=20,
)

ax.set_title("Evaluation Criteria Comparison")
ax.set_ylabel("Average Score")
ax.set_ylim(0, 5.5)

plt.tight_layout()
plt.savefig(
    OUTPUT_DIR / "criteria_comparison.png",
    dpi=300,
)
plt.close()

# Chart 4: Response preferences
preferences.plot(
    kind="pie",
    figsize=(7, 7),
    autopct="%1.1f%%",
    colors=["#10A37F", "#4285F4", "#94A3B8"],
    startangle=90,
    ylabel="",
)

plt.title("Pairwise Response Preferences")
plt.tight_layout()
plt.savefig(
    OUTPUT_DIR / "response_preferences.png",
    dpi=300,
)
plt.close()

print("\nAnalysis completed successfully.")
print(f"Results saved to: {OUTPUT_DIR}")

print(
    "\nNote: Scores are preliminary AI-assisted ratings. "
    "Self-evaluation bias and collection-formatting "
    "issues may affect the results."
)
