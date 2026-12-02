# Research Diary & Methodological Reflection

## Project Goal & Plain-Text Toolchain
This project began as an exploratory Digital Humanities workflow to collect and analyze how players evaluate representations of the past across Steam user reviews. Working within a plain-text, reproducible environment—**Python**, **Sublime Text**, **Notepad++**, **Obsidian**, and **GitHub**—I combined quantitative storefront metadata (overall approval scores and review volume) with keyword-filtered text mining (`histor*`, `accura*`, `authenti*`, `realis*`, `immersi*`, and related terms) to map patterns in historical game reception.

## Corpus Boundaries & Platform Limitations
To keep the dataset focused while capturing recent shifts in historical game discourse, I bounded my corpus to prominent historical games released over the past decade (2016–2025). Because Steam's storefront tagging mixes strict historical settings with broad fantasy or alternate-history titles, I compiled my initial candidate list through external searches for major historical games of the decade. 

An important limitation of relying on Steam's public review API is **platform exclusivity**: console-exclusive titles—such as *Ghost of Yōtei*—do not appear in Steam's storefront and are therefore absent from this dataset. Expanding future iterations to include cross-platform aggregators or console storefronts would help capture those missing voices.

## Learning to Code & Distant-to-Close Reading
Approaching this project with no prior coding background, I used online documentation and AI tools to troubleshoot syntax, refine regular expressions, and structure my scripts. Automating this pipeline allowed me to sift through hundreds of reviews within minutes and distinguish between a player's **overall game recommendation** (thumbs up vs. thumbs down) and **how they evaluated the game's historical representation**.

## Key Patterns in the Discourse
Moving from macro charts to reading the filtered review text revealed that players rarely judge historical games like academic monographs:
* **Immersion Over Strict Historiography:** Players overwhelmingly praise "realism" and "authenticity" when a game's sensory atmosphere, architecture, and daily life feel cohesive—even when taking creative liberties with specific historical events.
* **Split Sentiment:** A negative overall rating does not automatically signal historical failure; many critical reviews praised a title's historical world-building while downvoting it for technical performance, monetization, or pacing, whereas debates over anachronisms and cultural representation clustered heavily around specific flagship franchises.

## Making 900+ Lines of Text Accessible on GitHub
While charts summarize macro trends, over 900 lines of substantive player commentary initially sat inside raw `.csv` tables that were difficult to read in a web browser. To preserve the qualitative richness of these primary texts without sacrificing readability, I exported the sifted dataset into structured, game-by-game Markdown anthologies inside [`readable_reviews/`](readable_reviews/) alongside interlinked Obsidian notes in [`research_vault/`](research_vault/), allowing visitors to read the underlying player quotes directly on GitHub.