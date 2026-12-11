# Wordslates

Mobile-first (portrait) word puzzle game: solve hidden words with Wordle-style wooden tiles, then name the mystery that connects them.

## Run it

No build step. Serve the folder and open it on a phone or in a phone-sized browser window:

```sh
python3 -m http.server 8000
# open http://localhost:8000
```

Tests: `npm test` (Node 18+).

## Layout

```
art/reference/        approved mockups (visual source of truth)
assets/img/           artwork cut from the mockups (tools/extract_assets.py)
assets/fonts/         Bitter, Libre Baskerville (OFL)
src/data/levels.js    level words, mystery answers, reward values
src/game/             rules and level state (no DOM)
src/ui/               board, workbench, shared tile, stage scaling
styles/main.css
tests/                rules tests
docs/                 checkpoint notes
```

## Status

- [x] Checkpoint 1: artwork audit (`docs/artwork-audit.md`)
- [x] Checkpoint 2: idle board and selected-word screen
- [x] Checkpoint 3: rack, keyboard, Clear / Backspace / Submit, word switching with per-word state
- [x] Checkpoint 4: 5 guesses per word, feedback with duplicate-letter handling, solved / lost words
- [x] Guess history slate over the chest while a word is open; solved words show green tiles
- [ ] Checkpoint 5: Mystery screen, points and coins, win animation
- [ ] Checkpoint 6: device testing
