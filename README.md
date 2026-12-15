# words · fedor

Personal English vocabulary trainer — a Telegram Mini App built from lesson materials
(tutor's Notion pages + Miro board).

## Layout

- `data/words.json` — single source of truth: topics (lessons, in chronological `order`),
  words (`term`, `def`, `ex`, `note`, `ru`, `topic`, `also`, `by`) and short `texts` for reading.
  `by: "claude"` marks definitions written by the assistant; entries without it carry the tutor's wording.
- `src/app.html` — the app (cards · quiz · gaps · read · list). No build dependencies, no backend.
- `build.py` — validates the data and inlines it into `index.html` (what GitHub Pages serves).
- Progress (Leitner boxes 0–5, due dates) lives in Telegram CloudStorage, with localStorage fallback in a browser.

## Updating words

1. Edit `data/words.json` (add words under the right topic; new topic → add to `topics` with the next `order`).
2. `python3 build.py`
3. commit + push. Pages redeploys automatically.
