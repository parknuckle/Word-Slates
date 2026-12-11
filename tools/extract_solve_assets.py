"""Cut Solve Mode artwork from the approved Solve Mode mockup.

Run from the repo root:  python3 tools/extract_solve_assets.py
Source:  art/reference/reference-c-solve-mode.png  (1024x1536, full screen)
Output:  assets/img/solve-*.{webp,png}

Guess tiles, rack letters, keyboard keys, button labels, the coin labels and
the score text are removed; the game draws those live.
"""
import os, sys
import numpy as np
import cv2
sys.path.insert(0, os.path.dirname(__file__))
from fill import plank_fill, erase_text_lerp
from extract_assets import save, cutout  # shared helpers (re-runs main cuts too)

SRC = 'art/reference/reference-c-solve-mode.png'
im = cv2.imread(SRC)
assert im is not None and im.shape[:2] == (1536, 1024), 'unexpected solve mockup'
bg = im.copy()

# 1. Guess board: rebuild the wood behind the six rows, band by band so the
#    gold separator lines between rows stay put.
bands = [(200, 300), (300, 405), (405, 510), (510, 615), (615, 708), (708, 800)]
for y0, y1 in bands:
    bg = plank_fill(bg, 250, 776, y0, y1, (160, 248), (778, 866))
for y0, y1 in bands:
    # soften synthetic seams but leave the 3px separator lines sharp
    a, b = y0 + 4, y1 - 3
    bg[a:b, 250:776] = cv2.GaussianBlur(bg[a:b, 250:776], (41, 1), 0)

# 2. Rack: remove the illustrative tiles.
bg = plank_fill(bg, 255, 772, 848, 942, (170, 252), (774, 856))
bg[848:942, 255:772] = cv2.GaussianBlur(bg[848:942, 255:772], (41, 1), 0)

# 3. Button labels.
bg = erase_text_lerp(bg, 100, 258, 1266, 1314, (92, 100), (258, 266))
bg = erase_text_lerp(bg, 408, 618, 1258, 1322, (396, 408), (618, 630))
bg = erase_text_lerp(bg, 740, 950, 1268, 1312, (734, 740), (950, 955))

# 4. Score bar text (the centre divider stays).
bg = erase_text_lerp(bg, 160, 425, 1424, 1480, (148, 160), (425, 437))
bg = erase_text_lerp(bg, 575, 885, 1418, 1484, (560, 575), (885, 900))

# 5. Menu button -> plain brass button for the Back arrow (drawn in code).
yy, xx = np.mgrid[0:im.shape[0], 0:im.shape[1]]
r = np.hypot(xx - 96, yy - 70)
lum = bg.mean(axis=2)
mask = ((r < 34) & (lum > 110)).astype(np.uint8) * 255
mask = cv2.dilate(mask, np.ones((5, 5), np.uint8))
bg = cv2.inpaint(bg, mask, 6, cv2.INPAINT_TELEA)

save('solve-bg.webp', bg, 92)

# Pieces drawn as live elements (pressed / disabled states, labels on top).
save('solve-btn-clear.png', cutout(bg[1238:1340, 48:310].copy()))
save('solve-btn-submit.png', cutout(bg[1234:1346, 319:704].copy()))
save('solve-btn-back.png', cutout(bg[1238:1340, 714:979].copy()))

# Coin price label for the bonus rows (stadium shape, text removed).
pill = erase_text_lerp(im, 467, 624, 644, 680, (462, 467), (624, 629))[632:690, 389:642].copy()
h, w = pill.shape[:2]
py, px = np.mgrid[0:h, 0:w].astype(np.float32)
x0, x1, y0, y1 = 4, 249, 4, 54  # pill bounds inside the crop
rad = (y1 - y0) / 2
cx = np.clip(px, x0 + rad, x1 - rad)
d = np.hypot(px - cx, py - (y0 + y1) / 2)
alpha = np.clip(rad + 0.5 - d, 0, 1) * 255
save('solve-coin-pill.png', np.dstack([pill, alpha]).astype(np.uint8))

# Grey locked tile for bonus rows, from the shared cream tile's shading.
t = cv2.imread('assets/img/tile-cream.png', cv2.IMREAD_UNCHANGED).astype(np.float32)
lumt = t[..., :3].mean(axis=2)
face = lumt[8:36, 10:50].mean()
grey = np.clip(np.array([128, 126, 124], np.float32) * (lumt / face)[..., None], 0, 255)
save('tile-locked.png', np.dstack([grey, t[..., 3]]).astype(np.uint8))

# Score / coins bar, reused at the bottom of the Main Board.
save('score-bar.png', cutout(bg[1390:1510, 24:1000].copy()))
