# Historical Video Game Reception on Steam (2016–2025)

A Digital Humanities pipeline querying Steam's public `IUserReviewsService` API to analyze player discourse around historical accuracy, authenticity, and immersion across 13 major historical titles.

---

## 1. Macro Reception: Popularity vs. Positive Score
![Popularity vs Score](popularity_vs_score.png)

* **How this chart is formed:** Queries lifetime review totals (`total_reviews`) and positive recommendation percentages (`total_positive / total_reviews`) across all languages and purchase types via `plot_popularity.py`.
* **Axes:** Total review volume is plotted on a logarithmic (`log10`) X-axis to allow direct comparison between micro-historical indies (e.g., *Pentiment*, ~10k reviews) and AAA blockbusters (e.g., *Red Dead Redemption 2*, ~963k reviews), color-coded by Steam release year.

---

## 2. Historical Discourse Density (Regex-Sifted Reviews)
![Historical Discourse](historical_discourse_chart.png)

* **Sample:** The top **100 most community-upvoted ("helpful") English-language reviews** per title (`filter=0`, `num_per_page=100`), extracted via `02_sift_reviews.py`.
* **Filtering Rules:** Reviews are retained in `sifted_historical_reviews.csv` only if they are **at least 150 characters long** and match at least one historiographical or authenticity keyword using regular expressions:
  ```regex
  \b(histor\w*|accura\w*|authenti\w*|realis\w*|immersi\w*|period|medieval|samurai|feudal|propaganda|agenda|woke|anachronis\w*)\b