"""Cut the Mystery Bonus screen artwork from its mockup.

Run from the repo root:  python3 tools/extract_mystery_assets.py
Source:  art/reference/reference-d-mystery-bonus.png  (1086x1448, full screen)

The mockup has no keyboard, so the panel is made taller by repeating a slice
of its own frame (side bulbs repeat every 110 px) where the keyboard goes.
The chest lid is cut out as its own layer so it can open; the reward text is
removed so the values come from config.
"""
import os, sys
import numpy as np
import cv2
sys.path.insert(0, os.path.dirname(__file__))
from fill import erase_text_lerp
from extract_assets import cutout

OUT = 'assets/img'
M = cv2.imread('art/reference/reference-d-mystery-bonus.png')
assert M is not None and M.shape[:2] == (1448, 1086), 'unexpected mystery mockup'

def save(name, img, q=92):
    path = os.path.join(OUT, name)
    if name.endswith('.webp'):
        cv2.imwrite(path, img, [cv2.IMWRITE_WEBP_QUALITY, q])
    else:
        cv2.imwrite(path, img)
    print(f'{path}: {img.shape[1]}x{img.shape[0]}')

SPLIT = 1072          # between the hint line and Submit: the keyboard goes here
BAND_Y, BAND_P = 889, 110

# ---- Chest lid layer (mockup coordinates) ----
LID = (205, 228, 885, 406)  # x0, y0, x1, y1 of the lid's box
x0, y0, x1, y1 = LID
h, w = y1 - y0, x1 - x0
yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)

def rrect(px0, py0, px1, py1, r):
    cx = np.clip(xx, px0 + r, px1 - r); cy = np.clip(yy, py0 + r, py1 - r)
    d = np.hypot(xx - cx, yy - cy)
    return np.clip(r + 0.5 - d, 0, 1) * ((xx >= px0) & (xx <= px1) & (yy >= py0) & (yy <= py1))

# dome (rounded top corners) + the gold rim band, minus the "?" lock, which
# stays on the chest body. The hasp above the lock lifts with the lid.
dome = rrect(34, 20, 646, 176, 62)
rim = rrect(8, 140, 672, h - 1, 10)
lock = np.clip(np.hypot(xx - (540 - x0), yy - (472 - y0)) - 86, 0, 1)
alpha = np.maximum(dome, rim) * lock
alpha = cv2.GaussianBlur(alpha.astype(np.float32), (3, 3), 0)
lid = M[y0:y1, x0:x1].copy()
save('chest-lid.png', np.dstack([lid, (alpha * 255).astype(np.uint8)]))

# Base picture without the lid: fill where it was. The opening light covers
# this area, so a smooth fill is enough.
base = M.copy()
hole = np.zeros(M.shape[:2], np.uint8)
hole[y0:y1, x0:x1] = (alpha > 0.05).astype(np.uint8) * 255
hole = cv2.dilate(hole, np.ones((7, 7), np.uint8))
small = cv2.resize(base, None, fx=0.25, fy=0.25, interpolation=cv2.INTER_AREA)
hs = cv2.resize(hole, (small.shape[1], small.shape[0]), interpolation=cv2.INTER_NEAREST)
fill = cv2.inpaint(small, hs, 6, cv2.INPAINT_TELEA)
fill = cv2.GaussianBlur(cv2.resize(fill, (M.shape[1], M.shape[0])), (21, 21), 0)
hm = cv2.GaussianBlur(hole.astype(np.float32) / 255, (31, 31), 0)[..., None]
base_open = (fill * hm + base * (1 - hm)).astype(np.uint8)

# ---- Reward line text out (values come from config) ----
base_open = erase_text_lerp(base_open, 240, 952, 1262, 1318, (232, 240), (952, 960))

# ---- Panel slice to repeat for the keyboard area ----
band = base_open[BAND_Y:BAND_Y + BAND_P].copy()
# interior: replace with wood from just above the split, tiled, so the hint
# text and the entry board don't repeat (the keyboard tray covers most of it)
strip = base_open[SPLIT + 6:SPLIT + 12].astype(np.float32)  # below the hint text
inner = np.vstack([strip, strip[::-1]] * (BAND_P // 12 + 1))[:BAND_P]
band[:, 75:1011] = cv2.GaussianBlur(inner[:, 75:1011], (9, 41), 0).astype(np.uint8)

save('mystery-top.webp', base_open[:SPLIT].copy())
save('mystery-band.webp', band, 94)
save('mystery-bottom.webp', base_open[SPLIT:].copy())

# ---- Submit as a live element (pressed / disabled states) ----
save('mystery-submit.png', cutout(M[1088:1212, 306:780].copy(), tol=30))

# ---- Chest front panel as an overlay: the themed world rises from behind it,
#      so it looks like it comes up out of the chest. (Includes the "?" lock.)
FX0, FY0, FX1, FY1 = 205, 403, 885, 612  # starts where the lid ends (406)
fh, fw = FY1 - FY0, FX1 - FX0
yy2, xx2 = np.mgrid[0:fh, 0:fw].astype(np.float32)
body = ((xx2 >= 8) & (xx2 <= fw - 9) & (yy2 >= 2)).astype(np.float32)
lock2 = (np.hypot(xx2 - (540 - FX0), yy2 - (472 - FY0)) < 88).astype(np.float32)
fa = cv2.GaussianBlur(np.maximum(body, lock2), (5, 5), 0)
front = M[FY0:FY1, FX0:FX1].copy()
save('chest-front.png', np.dstack([front, (fa * 255).astype(np.uint8)]))
