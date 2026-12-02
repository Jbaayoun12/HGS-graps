import os
import re
import pandas as pd

df = pd.read_csv("sifted_historical_reviews.csv")
os.makedirs("readable_reviews", exist_ok=True)

index_lines = [
    "# Sifted Steam Reviews Anthology (900+ Lines of Player Discourse)\n",
    "Browse the full regex-filtered player reviews grouped by title:\n"
]

for title, group in df.groupby("title"):
    safe_name = re.sub(r"[^A-Za-z0-9_-]+", "_", title).strip("_")
    filename = f"{safe_name}.md"
    filepath = os.path.join("readable_reviews", filename)
    
    pos_count = (group["sentiment"] == "Positive").sum()
    neg_count = (group["sentiment"] == "Negative").sum()
    index_lines.append(f"- **[{title}]({filename})** — {len(group)} reviews ({pos_count} Positive, {neg_count} Negative)")
    
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(f"# {title} — Historical Discourse Reviews\n\n")
        f.write(f"**Total Sifted Reviews:** {len(group)} ({pos_count} Recommended | {neg_count} Not Recommended)\n\n---\n\n")
        
        for i, (_, row) in enumerate(group.iterrows(), 1):
            badge = "🟢 Recommended" if row["sentiment"] == "Positive" else "🔴 Not Recommended"
            hours = round(row.get("playtime_hours", 0), 1)
            # Clean line breaks so blockquotes render cleanly on GitHub
            text = str(row["review_text"]).strip().replace("\n", "\n> ")
            
            f.write(f"### Review #{i} — {badge} ({hours} hrs played)\n")
            f.write(f"> {text}\n\n---\n\n")

with open(os.path.join("readable_reviews", "README.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(index_lines))

print(f"Created readable_reviews/ folder with {df['title'].nunique()} game anthologies!")