"""Cut the Main Board header into separate pieces so it can be spaced out.

Run from the repo root after tools/extract_assets.py:
    python3 tools/extract_header_assets.py

Every piece is existing artwork, cut as-is (no redrawing or resizing):
  header-logo.png      Wordslates logo        (Reference B)
  header-ribbon.png    subtitle ribbon        (Reference B)
  curtain-left/right   velvet swags with the menu / settings buttons
                       (the layout slides them toward the screen edges)
                       (Solve Mode mockup, which shows them full-bleed)
  board-band.webp      repeatable slice of the board (made from main-board.webp,
                       which tools/extract_assets.py cuts from Reference B)

Pieces sit on the dark stage backdrop, so their dark surroundings are keyed
out by brightness and blend into it.
"""
import os
import numpy as np
import cv2

OUT = 'assets/img'
B = cv2.imread('art/reference/reference-b-word-entry.png')
C = cv2.imread('art/reference/reference-c-solve-mode.png')

def save(name, img, q=92):
    path = os.path.join(OUT, name)
    if name.endswith('.webp'):
        cv2.imwrite(path, img, [cv2.IMWRITE_WEBP_QUALITY, q])
    else:
        cv2.imwrite(path, img)
    print(f'{path}: {img.shape[1]}x{img.shape[0]}')

def luma_key(img, lo=16, hi=70):
    """Alpha from brightness: the near-black stage behind a piece drops out."""
    m = img.max(axis=2).astype(np.float32)
    return np.clip((m - lo) / (hi - lo), 0, 1)

def edge_fade(h, w, top=0, bottom=0, left=0, right=0):
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    f = np.ones((h, w), np.float32)
    if top: f *= np.clip(yy / top, 0, 1)
    if bottom: f *= np.clip((h - 1 - yy) / bottom, 0, 1)
    if left: f *= np.clip(xx / left, 0, 1)
    if right: f *= np.clip((w - 1 - xx) / right, 0, 1)
    return f

def rgba(img, alpha):
    return np.dstack([img, (alpha * 255).astype(np.uint8)])

# Logo and ribbon (Reference B coordinates).
logo = B[9:91, 282:828].copy()
save('header-logo.png', rgba(logo, luma_key(logo, 26, 80) * edge_fade(*logo.shape[:2], top=6, bottom=4, left=8, right=8)))
rib = B[93:161, 252:846].copy()
save('header-ribbon.png', rgba(rib, luma_key(rib, 24, 80) * edge_fade(*rib.shape[:2], top=3, bottom=8, left=6, right=6)))

# Curtain swags with their buttons (Solve Mode mockup has them uncut by a
# phone frame). Stop above the marquee rail that starts lower down.
def curtain(x0, x1, rail_side):
    c = C[0:146, x0:x1].copy()
    h, w = c.shape[:2]
    a = luma_key(c, 14, 60)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    # drop the mockup's own logo/ribbon edge that reaches into the corner
    inner_x = (w - 1 - xx) if rail_side == 'left' else xx
    a *= 1 - np.clip((52 - inner_x) / 22, 0, 1) * np.clip((yy - 40) / 20, 0, 1)
    a *= np.clip((inner_x - 40) / 8, 0, 1)  # stray logo marks at the inner edge
    # keep only the drape near the outer edge below the rail line
    edge_x = xx if rail_side == 'left' else (w - 1 - xx)
    a *= edge_fade(h, w, bottom=40, **({'right': 16} if rail_side == 'left' else {'left': 16}))
    return rgba(c, a)
save('curtain-left.png', curtain(0, 250, 'left'))
save('curtain-right.png', curtain(1024 - 250, 1024, 'right'))

# Marquee bulb rail across the top of the stage, from the Solve Mode board's
# top rail. A clean stretch between the ribbon tails is repeated with soft
# joins in the gaps between bulbs (no stretching, so bulbs stay round).
seg = C[146:186, 335:647].astype(np.float32)
W, J = 900, 24
out = np.zeros((seg.shape[0], W, 3), np.float32)
x = 0
first = True
while x < W:
    n = min(seg.shape[1], W - x)
    piece = seg[:, :n]
    if first:
        out[:, x:x + n] = piece
        first = False
    else:
        k = min(J, n)
        t = np.linspace(0, 1, k)[None, :, None]
        out[:, x:x + k] = out[:, x:x + k] * (1 - t) + piece[:, :k] * t
        out[:, x + k:x + n] = piece[:, k:n]
    x += seg.shape[1] - J
rail = out.astype(np.uint8)
a = luma_key(rail, 14, 50) * edge_fade(*rail.shape[:2], top=4, bottom=6)
save('header-rail.png', rgba(rail, a))

# One repeatable slice of the marquee board: 58 px = one bulb + rivet cycle on
# the frame and one plank, taken where the barrel frame is straightest. The
# layout repeats it to make the board taller on tall phones.
board = cv2.imread(os.path.join(OUT, 'main-board.webp'))
save('board-band.webp', board[273:331].copy(), 94)
