import sys; sys.path.insert(0, sys.argv[1])
import kra, numpy as np
from PIL import Image
a = kra.leer('y/unnamed/layers/layer4', 2484, 1200)[:, ::-1, 3].copy()
old = np.array(Image.open(sys.argv[2]).convert('RGBA'))[...,3] > 128
H, W = old.shape; ex, ey = 2483-1071.5, 349.8
R = slice(0, 300)
best = None
for S in np.arange(1.60, 1.95, 0.01):
    big = np.asarray(Image.fromarray(a).resize((round(2484*S), round(1200*S)), Image.BILINEAR)) > 128
    for tx in range(370, 430, 3):
        for ty in range(130, 190, 3):
            ox = round(ex*S - tx); oy = round(ey*S - ty)
            if oy < 0: continue
            n = big[oy:oy+H, ox:ox+W]
            if n.shape != old.shape: continue
            iou = (n[R] & old[R]).sum() / (n[R] | old[R]).sum()
            if best is None or iou > best[0]: best = (iou, S, tx, ty)
print(best)
