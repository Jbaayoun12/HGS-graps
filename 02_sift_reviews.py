import os
import re
import json
import time
import requests
import pandas as pd

df = pd.read_csv("corpus.csv")
os.makedirs("research_vault/Games", exist_ok=True)
os.makedirs("research_vault/Reviews", exist_ok=True)

# Regex pattern targeting historiographical & authenticity vocabulary
HIST_PATTERN = re.compile(
    r"\b(histor\w*|accura\w*|authenti\w*|realis\w*|immersi\w*|period|medieval|samurai|feudal|propaganda|agenda|woke|anachronis\w*)\b",
    re.IGNORECASE
)

sifted_rows = []
REVIEWS_PER_GAME = 100  # Pull top 100 helpful English reviews per title

for _, row in df.iterrows():
    title = row["title"]
    app_id = int(row["app_id"])
    year = row["year"]
    
    url = "https://api.steampowered.com/IUserReviewsService/GetAppReviews/v1/"
    input_payload = {
        "appid": app_id,
        "filter": 0,                 # 0 = all (sorted by helpfulness)
        "languages": ["english"],
        "purchase_type": 1,
        "num_per_page": REVIEWS_PER_GAME
    }
    
    res = requests.get(url, params={"input_json": json.dumps(input_payload)}, timeout=15).json()
    reviews = res.get("response", {}).get("reviews", [])
    
    matches_for_game = 0
    for idx, rev in enumerate(reviews):
        text = rev.get("review", "").strip()
        # Strip Steam BBCode tags like [b], [h1], [url=...]
        clean_text = re.sub(r"\[/?[a-zA-Z0-9_=:/.\-]+\]", "", text)
        
        keywords_found = list(set(m.lower() for m in HIST_PATTERN.findall(clean_text)))
        
        # Keep substantive reviews (>150 chars) that mention at least one historical term
        if len(clean_text) >= 150 and keywords_found:
            matches_for_game += 1
            sentiment = "Positive" if rev.get("voted_up") else "Negative"
            playtime_hrs = round(rev.get("author", {}).get("playtime_at_review", 0) / 60, 1)
            
            sifted_rows.append({
                "title": title,
                "year": year,
                "sentiment": sentiment,
                "playtime_hrs": playtime_hrs,
                "matched_terms": ", ".join(sorted(keywords_found)),
                "term_count": len(keywords_found),
                "review_text": clean_text.replace("\n", " ")
            })
            
            # Export top 5 richest historical reviews per game as Markdown for Obsidian/Tangent
            if matches_for_game <= 5:
                safe_title = re.sub(r"[^\w\s-]", "", title).strip()
                tag_links = " ".join(f"#{k}" for k in sorted(keywords_found)[:5])
                md_path = f"research_vault/Reviews/{safe_title}_rev_{matches_for_game}.md"
                with open(md_path, "w", encoding="utf-8") as f:
                    f.write(f"# Review Excerpt: [[{safe_title}]]\n\n")
                    f.write(f"- **Release Year:** {year}\n")
                    f.write(f"- **Sentiment:** #{sentiment}\n")
                    f.write(f"- **Playtime at Review:** {playtime_hrs} hrs\n")
                    f.write(f"- **Detected Terms:** {tag_links}\n\n")
                    f.write(f"## Review Text\n\n> {clean_text}\n")

    # Create a hub note for each game in the vault
    safe_title = re.sub(r"[^\w\s-]", "", title).strip()
    with open(f"research_vault/Games/{safe_title}.md", "w", encoding="utf-8") as f:
        f.write(f"# {title} ({year})\n\n")
        f.write(f"- **Steam App ID:** `{app_id}`\n")
        f.write(f"- **Historical Discourse Matches (in top {REVIEWS_PER_GAME} reviews):** {matches_for_game}\n")

    print(f"Sifted {title}: {matches_for_game}/{len(reviews)} reviews matched historical regex")
    time.sleep(0.5)

out_df = pd.DataFrame(sifted_rows)
out_df.to_csv("sifted_historical_reviews.csv", index=False)
print(f"\nDone! Saved {len(out_df)} sifted reviews to CSV and built research_vault/ for Obsidian & Tangent.")