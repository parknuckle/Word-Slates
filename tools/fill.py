import numpy as np
def mirror_tile(strip, width, offset=0):
    """Tile a (h,w,3) strip horizontally with mirroring to `width` columns."""
    h, w, _ = strip.shape
    both = np.concatenate([strip, strip[:, ::-1]], axis=1)
    reps = (width + offset) // both.shape[1] + 2
    big = np.concatenate([both] * reps, axis=1)
    return big[:, offset:offset + width]

def plank_fill(img, x0, x1, y0, y1, lstrip, rstrip, fade=None):
    """Replace img[y0:y1, x0:x1] with wood synthesized from clean side strips.
    lstrip/rstrip are (xa, xb) column ranges at the same rows."""
    a = img.astype(np.float32)
    W = x1 - x0
    L = a[y0:y1, lstrip[0]:lstrip[1]]
    R = a[y0:y1, rstrip[0]:rstrip[1]]
    tl = mirror_tile(L, W, 7)
    tr = mirror_tile(R[:, ::-1], W, 13)[:, ::-1]
    t = np.linspace(0, 1, W)[None, :, None]
    if fade is None:
        fade = W // 3
    # crossfade weight: mostly left on left half, right on right half
    wgt = np.clip((t * W - (W - fade) / 2) / fade, 0, 1)
    out = tl * (1 - wgt) + tr * wgt
    # match local mean brightness per row to a linear blend of the strip means
    lm = L.mean(axis=1, keepdims=True); rm = R.mean(axis=1, keepdims=True)
    target = lm * (1 - t) + rm * t
    cur = tl.mean(axis=1, keepdims=True) * (1 - wgt) + tr.mean(axis=1, keepdims=True) * wgt
    out = out - cur + target
    a[y0:y1, x0:x1] = out
    return np.clip(a, 0, 255).astype(np.uint8)

def erase_text_rows(img, x0, x1, y0, y1, sample_cols):
    """Replace a box with each row's median color from text-free columns (for
    horizontally uniform gradients like button faces and pill bars)."""
    a = img.copy()
    cols = np.concatenate([a[y0:y1, c0:c1] for c0, c1 in sample_cols], axis=1)
    med = np.median(cols, axis=1).astype(np.uint8)  # (h,3)
    a[y0:y1, x0:x1] = med[:, None, :]
    return a

def erase_text_lerp(img, x0, x1, y0, y1, left_cols, right_cols):
    """Like erase_text_rows, but blends per row from the left sample to the right
    one, so faces with a sideways sheen don't show a seam."""
    a = img.astype(np.float32)
    lc = a[y0:y1, left_cols[0]:left_cols[1]].mean(axis=1)
    rc = a[y0:y1, right_cols[0]:right_cols[1]].mean(axis=1)
    t = np.linspace(0, 1, x1 - x0)[None, :, None]
    a[y0:y1, x0:x1] = lc[:, None, :] * (1 - t) + rc[:, None, :] * t
    return np.clip(a, 0, 255).astype(np.uint8)
