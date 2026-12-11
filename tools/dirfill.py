import cv2, numpy as np
def dir_fill(img, mask, d):
    """Fill masked pixels by blending along direction d (unit vector) from the
    nearest unmasked pixels both ways: continues folds and edges that run in d."""
    out = img.astype(np.float32).copy()
    h, w = mask.shape
    d = np.array(d, np.float32); d /= np.linalg.norm(d)
    ys, xs = np.nonzero(mask)
    for y, x in zip(ys, xs):
        ends = []
        for sgn in (1, -1):
            for t in range(1, 300):
                px, py = x + sgn * d[0] * t, y + sgn * d[1] * t
                ix, iy = int(round(px)), int(round(py))
                if not (0 <= ix < w and 0 <= iy < h):
                    break
                if not mask[iy, ix]:
                    ends.append((t, img[iy, ix].astype(np.float32)))
                    break
        if len(ends) == 2:
            (t1, c1), (t2, c2) = ends
            out[y, x] = (c1 * t2 + c2 * t1) / (t1 + t2)
        elif ends:
            out[y, x] = ends[0][1]
    return out.astype(np.uint8)

def dir_copy(img, mask, d, period):
    """Fill masked pixels by copying from further along direction d in whole
    steps of `period` px, so repeating detail (a scalloped fringe, folds)
    continues in step instead of being smeared."""
    out = img.copy()
    h, w = mask.shape
    d = np.array(d, np.float32); d /= np.linalg.norm(d)
    ys, xs = np.nonzero(mask)
    for y, x in zip(ys, xs):
        for sgn in (1, -1):
            done = False
            for n in range(1, 40):
                ix = int(round(x + sgn * d[0] * period * n)); iy = int(round(y + sgn * d[1] * period * n))
                if not (0 <= ix < w and 0 <= iy < h):
                    break
                if not mask[iy, ix]:
                    out[y, x] = img[iy, ix]; done = True
                    break
            if done:
                break
    return out
