import json
import time
import requests
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("corpus.csv")
results = []

for _, row in df.iterrows():
    url = "https://api.steampowered.com/IUserReviewsService/GetAppReviews/v1/"
    input_payload = {
        "appid": int(row["app_id"]),
        "filter": 1,            # 1 = recent (returns full lifetime summary)
        "languages": ["all"],
        "purchase_type": 1,     # 1 = all purchases
        "num_per_page": 1
    }
    params = {"input_json": json.dumps(input_payload)}
    
    res = requests.get(url, params=params, timeout=15).json()
    summary = res.get("response", {}).get("query_summary", {})
    
    total = summary.get("total_reviews", 0)
    positive = summary.get("total_positive", 0)
    pct_positive = (positive / total * 100) if total > 0 else 0
    
    results.append({
        "title": row["title"],
        "year": row["year"],
        "total_reviews": total,
        "pct_positive": round(pct_positive, 2)
    })
    print(f"Fetched {row['title']}: {total:,} reviews ({pct_positive:.1f}% positive)")
    time.sleep(0.5)

stats_df = pd.DataFrame(results)
stats_df.to_csv("game_stats.csv", index=False)

plt.figure(figsize=(11, 7))
scatter = plt.scatter(
    stats_df["total_reviews"],
    stats_df["pct_positive"],
    c=stats_df["year"],
    cmap="viridis",
    s=140,
    edgecolors="black",
    alpha=0.85
)

for _, r in stats_df.iterrows():
    plt.annotate(
        f"{r['title']} ({r['year']})",
        (r["total_reviews"], r["pct_positive"]),
        xytext=(6, 4),
        textcoords="offset points",
        fontsize=8.5
    )

plt.xscale("log")
plt.xlabel("Total Steam Reviews (Popularity — Log Scale)", fontsize=11)
plt.ylabel("Positive Reviews (%)", fontsize=11)
plt.title("Historical Video Games (2016–2025): Popularity vs. Reception", fontsize=13, fontweight="bold")
plt.colorbar(scatter, label="Steam Release Year")
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig("popularity_vs_score.png", dpi=300)
print("Saved popularity_vs_score.png and game_stats.csv!")