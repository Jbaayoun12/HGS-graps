import re
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud, STOPWORDS

# 1. Load your actual sifted reviews dataset
df = pd.read_csv("sifted_historical_reviews.csv")

# 2. Custom stopwords so generic gaming words don't drown out historical/attitudinal terms
custom_stops = set(STOPWORDS).union({
    "game", "games", "gaming", "play", "played", "playing", "player", "players",
    "one", "will", "just", "like", "get", "got", "even", "much", "many", "also",
    "really", "still", "make", "made", "way", "time", "times", "good", "great",
    "best", "better", "bad", "thing", "things", "lot", "bit", "well", "feel",
    "feels", "felt", "say", "said", "see", "look", "looks", "looking", "want",
    "new", "first", "hours", "hour", "steam", "pc", "buy", "worth", "review",
    "reviews", "recommend", "recommended", "people", "know", "think", "thought"
})

def clean_text(series):
    text = " ".join(series.dropna().astype(str)).lower()
    # Keep alphabetic words (3+ letters) so punctuation/numbers don't clutter bubbles
    words = re.findall(r"\b[a-z]{3,}\b", text)
    return " ".join(w for w in words if w not in custom_stops)

neg_text = clean_text(df[df["sentiment"] == "Negative"]["review_text"])
pos_text = clean_text(df[df["sentiment"] == "Positive"]["review_text"])

# 3. Create a crisp circular mask for the word bubbles
size = 900
y, x = np.ogrid[:size, :size]
center = size // 2
radius = size // 2 - 15
circle_mask = (x - center) ** 2 + (y - center) ** 2 > radius ** 2
mask_array = np.where(circle_mask, 255, 0).astype(np.uint8)

# 4. Generate both word clouds from real word frequencies
wc_critique = WordCloud(
    width=size, height=size,
    background_color="#f9f8f4",
    mask=mask_array,
    contour_width=4,
    contour_color="#c85a32",
    colormap="YlOrRd",
    max_words=45,
    collocations=True,
    random_state=42
).generate(neg_text)

wc_acclaim = WordCloud(
    width=size, height=size,
    background_color="#f9f8f4",
    mask=mask_array,
    contour_width=4,
    contour_color="#2a7b76",
    colormap="BuGn",
    max_words=45,
    collocations=True,
    random_state=42
).generate(pos_text)

# 5. Plot side-by-side circular word bubbles
fig, axes = plt.subplots(1, 2, figsize=(14, 7.5), facecolor="#f9f8f4", layout="constrained")

axes[0].imshow(wc_critique, interpolation="bilinear")
axes[0].set_title("CRITIQUE: Common Terms in Negative Reviews", fontsize=13, fontweight="bold", color="#b84323", pad=12)
axes[0].axis("off")

axes[1].imshow(wc_acclaim, interpolation="bilinear")
axes[1].set_title("ACCLAIM: Common Terms in Positive Reviews", fontsize=13, fontweight="bold", color="#236b66", pad=12)
axes[1].axis("off")

fig.suptitle("Lexical Landscape of Historical Game Reviews on Steam (2016–2025)", fontsize=16, fontweight="bold", color="#222222")
fig.text(
    0.5, -0.02,
    f"Generated programmatically from {len(df)} regex-sifted Steam reviews (sifted_historical_reviews.csv); word size reflects actual corpus frequency.",
    ha="center", fontsize=9.5, color="#555555"
)

plt.savefig("discourse_word_bubbles.png", dpi=300, bbox_inches="tight", facecolor="#f9f8f4")
print("Saved discourse_word_bubbles.png!")