# Wordslates

Mobile-first (portrait) word puzzle game: pick hidden words from the Main Board, solve each one on its own Solve Mode screen with Wordle-style wooden tiles, then name the mystery that connects them.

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
assets/img/           artwork cut from the mockups (tools/extract_assets.py, tools/extract_solve_assets.py)
assets/fonts/         Bitter, Libre Baskerville (OFL)
src/data/levels.js    level words, mystery answers, reward values
src/game/             rules and level state (no DOM)
src/ui/               main board, solve mode, dialog, shared tile, stage scaling
styles/main.css
tests/                rules tests
docs/                 checkpoint notes
```

## Rules in brief

- Each word: 4 included guesses. Rows 5 and 6 can be bought for 10 then 30 coins (once each).
- Out of tries with a row still buyable: buy it, give up, or decide later. Lost only when given up or after 6 misses.
- Solving pays points and coins (`REWARDS` in `src/data/levels.js`, placeholders). Spending coins never reduces points.

## Status

- [x] Checkpoint 1: artwork audit (`docs/artwork-audit.md`)
- [x] Checkpoint 2: idle board and selected-word screen
- [x] Checkpoint 3: rack, keyboard, Clear / Backspace / Submit, word switching with per-word state
- [x] Checkpoint 4: 5 guesses per word, feedback with duplicate-letter handling, solved / lost words
- [x] Solved words show green tiles on the Main Board
- [x] Solve Mode (Dec 11): separate screen per word, 4 included guesses + bonus rows for 10 and 30 coins,
      buy-or-give-up offer when out of tries, back arrow to the board, placeholder rewards paid on solve
- [ ] Checkpoint 5: Mystery screen, points and coins, win animation
- [ ] Checkpoint 6: device testing
