import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("sifted_historical_reviews.csv")

# Count Positive vs. Negative historical reviews per game
counts = df.groupby(["title", "sentiment"]).size().unstack(fill_value=0)

for col in ["Positive", "Negative"]:
    if col not in counts.columns:
        counts[col] = 0

counts["Total"] = counts["Positive"] + counts["Negative"]
counts = counts.sort_values("Total", ascending=True)

fig, ax = plt.subplots(figsize=(11, 7), layout="constrained")

ax.barh(counts.index, counts["Positive"], color="#2a9d8f", label="Positive Review (Praises History / Immersion)")
ax.barh(counts.index, counts["Negative"], left=counts["Positive"], color="#e76f51", label="Negative Review (Critiques Accuracy / Representation)")

for i, (title, row) in enumerate(counts.iterrows()):
    ax.text(row["Total"] + 0.5, i, f"{int(row['Total'])}", va="center", fontsize=9, fontweight="bold")

ax.set_xlabel("Number of Reviews Mentioning Historical Terms (out of top 100 helpful reviews)", fontsize=10.5)
ax.set_title("Historical Discourse Density & Sentiment Across Steam Reviews (2016–2025)", fontsize=12.5, fontweight="bold")
ax.spines[["top", "right"]].set_visible(False)
ax.grid(axis="x", linestyle="--", alpha=0.4)
ax.legend(loc="lower right")

plt.savefig("historical_discourse_chart.png", dpi=300)
print("Saved historical_discourse_chart.png!")