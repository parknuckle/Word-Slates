"""Cut Wordslates UI artwork from the approved Reference B mockup.

Run from the repo root:  python3 tools/extract_assets.py
Source:  art/reference/reference-b-word-entry.png  (1086x1448, phone mockup)
Output:  assets/img/*

Everything dynamic (tiles, letters, counters, button labels) is removed so the
game can draw it as real components on top.
"""
import os, sys
import numpy as np
import cv2
sys.path.insert(0, os.path.dirname(__file__))
from fill import plank_fill, erase_text_rows, erase_text_lerp

SRC = 'art/reference/reference-b-word-entry.png'
OUT = 'assets/img'
im = cv2.imread(SRC)
assert im is not None and im.shape[:2] == (1448, 1086), 'unexpected reference image'

def save(name, img, q=90):
    path = os.path.join(OUT, name)
    if name.endswith('.webp'):
        cv2.imwrite(path, img, [cv2.IMWRITE_WEBP_QUALITY, q])
    else:
        cv2.imwrite(path, img)
    print(f'{path}: {img.shape[1]}x{img.shape[0]}')

# ---- 1. Stage background: header, marquee board, chest (screen x 122..966) ----
bg = im.copy()
bg = plank_fill(bg, 250, 832, 186, 597, (212, 248), (834, 866))
bg[186:597, 250:832] = cv2.GaussianBlur(bg[186:597, 250:832], (31, 1), 0)
stage = bg[0:798, 122:966].copy()
# The mockup's phone bezel cuts the top corners; fade the top band to the
# curtain's dark tone (it sits under the phone status bar anyway).
h, w = stage.shape[:2]
dark = np.array([10, 12, 30], np.float32)  # BGR, near-black maroon
yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
for cx in (0, w - 1):
    d = np.sqrt((xx - cx) ** 2 + yy ** 2)
    a = np.clip((70 - d) / 30, 0, 1)[..., None]
    stage = (stage * (1 - a) + dark * a).astype(np.uint8)
save('stage-top.webp', stage, 92)

# ---- 2. Workbench pieces ----
def box(img, x0, y0, x1, y1):
    return img[y0:y1, x0:x1].copy()

def cutout(piece, tol=22):
    """Make the dark panel wood around a rim/button transparent by flood-filling
    from the edges of the crop, then feather the edge."""
    h, w = piece.shape[:2]
    mask = np.zeros((h + 2, w + 2), np.uint8)
    seeds = [(x, 0) for x in range(0, w, 6)] + [(x, h - 1) for x in range(0, w, 6)] + \
            [(0, y) for y in range(0, h, 4)] + [(w - 1, y) for y in range(0, h, 4)]
    flags = 4 | cv2.FLOODFILL_MASK_ONLY | cv2.FLOODFILL_FIXED_RANGE | (255 << 8)
    for sx, sy in seeds:
        if mask[sy + 1, sx + 1] == 0 and piece[sy, sx].astype(int).sum() < 300:
            cv2.floodFill(piece, mask, (sx, sy), 0, (tol,) * 3, (tol,) * 3, flags)
    bgmask = mask[1:-1, 1:-1].astype(np.float32) / 255
    bgmask = cv2.morphologyEx(bgmask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    fg = (bgmask < .5).astype(np.uint8)
    n, lab, stats, _ = cv2.connectedComponentsWithStats(fg, connectivity=4)
    if n > 1:  # keep only the main shape, dropping stray specks of glow
        keep = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
        bgmask = (lab != keep).astype(np.float32)
    alpha = cv2.GaussianBlur(1 - bgmask, (3, 3), 0) * 255
    return np.dstack([piece, alpha]).astype(np.uint8)

wb = im.copy()
# label bar text
wb = erase_text_rows(wb, 156, 932, 815, 858, [(540, 780)])
# button labels (icons + words are drawn by the game)
wb = erase_text_lerp(wb, 198, 324, 1242, 1290, (194, 198), (324, 328))
wb = erase_text_lerp(wb, 452, 632, 1240, 1294, (446, 452), (632, 638))
wb = erase_text_rows(wb, 730, 928, 1246, 1288, [(722, 730), (928, 936)])
# counter pills
wb = erase_text_lerp(wb, 170, 368, 1343, 1388, (164, 170), (368, 374))
# rack: rebuild the wood behind the illustrative letters
# rim + back wall rows are horizontally uniform: per-row median from the ends
wb = erase_text_rows(wb, 226, 862, 868, 890, [(212, 226), (862, 876)])
wb = plank_fill(wb, 226, 862, 890, 952, (205, 226), (862, 884))
wb[890:952, 226:862] = cv2.GaussianBlur(wb[890:952, 226:862], (41, 1), 0)
wb = erase_text_rows(wb, 226, 862, 952, 964, [(205, 226), (862, 884)])

save('label-bar.png', cutout(box(wb, 140, 803, 947, 869)))
save('rack.png', cutout(box(wb, 155, 866, 930, 988)))
save('btn-clear.png', cutout(box(wb, 138, 1221, 358, 1310)))
save('btn-submit.png', cutout(box(wb, 383, 1218, 700, 1312)))
save('pill.png', cutout(box(wb, 140, 1328, 396, 1402)))
save('coins-icon.png', box(im, 716, 1345, 760, 1383))

# ---- 3. Letter tile (blank cream) with alpha + feedback colour variants ----
t = im[364:411, 328:390].astype(np.float32)
lum = t.mean(axis=2)
alpha = np.clip((lum - 95) / 45, 0, 1)
alpha = cv2.GaussianBlur(alpha, (3, 3), 0)
face = lum[8:36, 10:50].mean()
def variant(rgb):
    target = np.array(rgb[::-1], np.float32)  # to BGR
    ratio = (lum / face)[..., None]
    col = np.clip(target * ratio + np.maximum(ratio - 1, 0) * 90, 0, 255)
    return col
def with_alpha(col):
    return np.dstack([col, alpha * 255]).astype(np.uint8)
save('tile-cream.png', with_alpha(t))
save('tile-green.png', with_alpha(variant((22, 132, 34))))
save('tile-amber.png', with_alpha(variant((240, 182, 22))))
save('tile-dark.png', with_alpha(variant((96, 60, 34))))
save('tile-lost.png', with_alpha(variant((122, 52, 42))))

# ---- 4. Solved check badge (circle cut from the TENT row) ----
c = im[196:229, 669:704].astype(np.float32)
hh, ww = c.shape[:2]
yy, xx = np.mgrid[0:hh, 0:ww]
r = np.sqrt((xx - ww / 2 + .5) ** 2 + (yy - hh / 2 + .5) ** 2)
a = np.clip((ww / 2 - 1 - r) / 1.5, 0, 1) * 255
save('check.png', np.dstack([c, a]).astype(np.uint8))
