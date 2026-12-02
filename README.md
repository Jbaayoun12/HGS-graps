# Historical Video Game Reception on Steam (2016–2025)

A Digital Humanities pipeline querying Steam's `IUserReviewsService` API to analyze player discourse around historical accuracy, authenticity, and immersion across 13 major historical titles.

## 1. Macro Reception: Popularity vs. Positive Score
![Popularity vs Score](popularity_vs_score.png)

## 2. Historical Discourse Density (Regex-Sifted Reviews)
![Historical Discourse](historical_discourse_chart.png)

## Project Structure
- `corpus.csv` — Curated list of historical titles, Steam App IDs, and release years.
- `plot_popularity.py` — Fetches lifetime review totals and approval percentages.
- `02_sift_reviews.py` — Filters top helpful reviews via regular expressions (`histor*`, `accura*`, `authenti*`, `realis*`, `immersi*`) and exports Markdown notes.
- `03_plot_discourse.py` — Visualizes positive vs. negative historical discourse per title.
- `research_vault/` — Interlinked Markdown notes formatted for **Obsidian** and **Tangent**.