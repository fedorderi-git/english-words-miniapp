# words · fedor

Personal English vocabulary trainer — a Telegram Mini App built from lesson materials
(tutor's Notion pages + Miro board).

## Layout

- `data/words.json` — single source of truth: topics (lessons, in chronological `order`),
  words (`term`, `def`, `ex`, `note`, `ru`, `topic`, `also`, `by`) and short `texts` for reading.
  `by: "claude"` marks definitions written by the assistant; entries without it carry the tutor's wording.
- `src/app.html` — the app (today · cards · quiz · gaps · sprint · read · list). No build dependencies, no backend.
- `build.py` — validates the data and inlines it into `index.html` (what GitHub Pages serves).
- Progress (Leitner boxes 0–5, due dates) lives in Telegram CloudStorage (`p0…`), with localStorage fallback in a browser.
- Game state lives next to it (`g0…`): xp and levels, daily goal (10/20/40 answers), streak with one freeze per week,
  best combo / sprint, achievements, starred (hard) words, card direction (EN → meaning, RU → EN, mix).
- Deep links: `startapp=sprint|quiz|due|mistakes|cards` (or `#sprint` in a browser) open a mode directly.

## Updating words

1. Edit `data/words.json` (add words under the right topic; new topic → add to `topics` with the next `order`).
2. `python3 build.py`
3. commit + push. Pages redeploys automatically.

## Sources and automation

- **Lessons** — tutor's Notion pages, the Miro board and lesson transcripts (Wispr Flow) are pulled
  twice a week by a scheduled Claude task, which adds new words/mistake cards here, rebuilds and pushes.
- **Inbox** — anything sent to the personal Telegram bot is logged by a Zapier workflow into a private
  Google Sheet (status `new`); the same scheduled task turns those messages into cards in the `inbox`
  topic, marks the rows `done` and replies in Telegram with what was added. Voice notes are not
  transcribed yet — send text.
- `data/learner.json` — processed lesson ids, recurring error patterns, words to review, processed inbox ids.
