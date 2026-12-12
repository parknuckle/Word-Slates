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
assets/img/           artwork cut from the mockups (tools/extract_assets.py, extract_solve_assets.py, extract_header_assets.py)
assets/fonts/         Bitter, Libre Baskerville (OFL)
tools/build_dictionary.py  regenerates data/dictionary/words.txt from SCOWL
assets/themes/<theme>/world.svg  miniature world revealed when the theme is solved
data/levels.json      level content: answers in play order, mystery, letters, points, difficulty, association
data/dictionary/      guess dictionary: words.txt (generated), allow.txt, deny.txt
src/data/config.js    guesses, bonus prices, rewards, answer-length rules
src/game/             rules and level state (no DOM)
src/ui/               main board, solve mode, dialog, shared tile, stage scaling
styles/main.css
tests/                rules tests
docs/                 checkpoint notes
```

## Rules in brief

- Each word: 4 included guesses. Rows 5 and 6 can be bought for 10 then 30 coins (once each).
- Out of tries with a row still buyable: buy it, give up, or decide later. Lost only when given up or after 6 misses.
- Solving pays the word's points (from `data/levels.json`) plus a bonus per unused guess, and coins (`REWARDS` in `src/data/config.js`, placeholders). Spending coins never reduces points.
- Answers are 5-7 letters (6 worth more than 5, 7 the most), ordered from most indirect to most direct clue. `npm test` checks every level against these rules.
- Guesses must be real words from the dictionary. A non-word is refused without using a guess.
- Mystery Bonus: shows one blank tile per letter of the answer (`MYSTERY.showLength`, or `mysteryShowLength` per level); entries must fill every tile, and an incomplete entry uses no try. Letters only; alternates via `mysteryAccept`. `MYSTERY` in `src/data/config.js` sets tries (3); the bonus is `REWARDS.mystery*`. A wrong final answer ends the round without the bonus or revealing the theme.

## Status

- [x] Checkpoint 1: artwork audit (`docs/artwork-audit.md`)
- [x] Checkpoint 2: idle board and selected-word screen
- [x] Checkpoint 3: rack, keyboard, Clear / Backspace / Submit, word switching with per-word state
- [x] Checkpoint 4: 5 guesses per word, feedback with duplicate-letter handling, solved / lost words
- [x] Solved words show green tiles on the Main Board
- [x] Main Board header (Dec 11): logo, ribbon, curtains and bulb rail as separate pieces with more room; board grows on taller phones; safe areas
- [x] Solve Mode (Dec 11): separate screen per word, 4 included guesses + bonus rows for 10 and 30 coins,
      buy-or-give-up offer when out of tries, back arrow to the board, placeholder rewards paid on solve
- [x] Mystery Bonus (Dec 11): separate screen after all words; free-length answer shown as tiles (no length hint); 3 tries; chest-opening animation (`src/ui/chest.js`, reusable) and theme reveal; placeholder level-complete card
- [x] Level 1 is Carnival (Dec 11): RIDES, SNACKS, PRIZE, TICKET, GAMES; mystery CARNIVAL shown as 8 blank tiles; carnival midway reveal (`tools/themes/carnival_world.py`). The earlier Circus world is kept in `assets/themes/circus/` for a future level
- [x] Themed-world reveal (Dec 11): the level's miniature world (`reveal.world` in the level data, an SVG in `assets/themes/<theme>/`) rises out of the opened chest, settles and keeps moving; "<THEME> UNLOCKED!" celebration. Circus world drawn by `tools/themes/circus_world.py`
- [x] Levels 1–6 (Dec 12): Carnival, Pirates, Camping, Magician, Halloween, Breakfast, each with its own miniature world (`tools/themes/<theme>_world.py`, shared helpers in `tools/themes/scene.py`). Next-level button; score and coins carry over; `#level-N` opens a level directly for review
- [ ] Final rewards and retry policy, saved progress
- [ ] Checkpoint 6: device testing
