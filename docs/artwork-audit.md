# Checkpoint 1 — Artwork audit

## Supplied images

| Source | File | Size | Format | Alpha | Use |
|---|---|---|---|---|---|
| Brief p.1 & p.3 | `art/reference/reference-a-idle.png` | 1152×1536 | PNG RGB | No | Reference only (older idle layout) |
| Brief p.4 / photo | `art/reference/reference-b-word-entry.png` | 1086×1448 | PNG RGB | No | **Main-screen source of truth**, cut into the assets below |

Both are complete phone mockups (screen area ≈ 845 px wide) in a phone frame over a carnival backdrop.
No separate asset files were supplied.

## Decisions (Dec 10, 2026)

- Cut artwork from Reference B rather than redraw it.
- Reference B is the main screen. No Theme button; the mystery appears on its own after all words are attempted (later build).
- Board tiles stay blank until a word is solved. The label never names the word ("Word 3 · 8 letters").
- Star rating left out for now.
- Mockup row lengths (4-5-9-7-5-7-9) are illustrative; the board follows the level's real words.

## Assets produced by `tools/extract_assets.py`

| Asset | Size | Alpha | How |
|---|---|---|---|
| `stage-top.webp` | 844×798 | No | Header, logo, marquee board, chest. Board tiles removed and wood planks rebuilt. |
| `label-bar.png` | 807×66 | Yes | Text erased |
| `rack.png` | 775×122 | Yes | Illustrative letters removed, wood rebuilt |
| `btn-clear.png` | 220×89 | Yes | Label erased (also used, stretched, for Backspace) |
| `btn-submit.png` | 317×94 | Yes | Label erased |
| `pill.png` | 256×74 | Yes | Text erased (Score and Coins) |
| `coins-icon.png` | 44×38 | No | As cut |
| `tile-cream.png` | 62×47 | Yes | Blank board tile |
| `tile-green/amber/dark/lost.png` | 62×47 | Yes | Recoloured from the cream tile, keeping its bevel and shading |
| `check.png` | 35×33 | Yes | Solved badge |

Drawn in code: keyboard tray, workbench panel, selected-row glow, lost badge, letters (Bitter 800), labels (Libre Baskerville 700).

## Gaps / limits

- Source resolution: the mockup screen is ~845 px wide, a bit under 3× density on a 390-pt phone, so the art is slightly soft on the sharpest screens. Higher-resolution or layered source art would fix this.
- The rebuilt wood behind the board and rack is synthesised and is mostly covered by tiles.
- Mystery screen, chest-open glow and win animation have no reference art yet.
