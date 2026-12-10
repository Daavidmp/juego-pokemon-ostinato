import sys; sys.path.insert(0, sys.argv[1])
import kra, numpy as np
from PIL import Image
a = kra.leer('y/unnamed/layers/layer4', 2484, 1200)[...,3]
old = np.array(Image.open(sys.argv[2]).convert('RGBA'))[...,3] > 128
H, W = old.shape; ex, ey = 1071.5, 349.8
best = None
for S in np.arange(1.36, 1.56, 0.01):
    big = np.asarray(Image.fromarray(a).resize((round(2484*S), round(1200*S)), Image.BILINEAR)) > 128
    for tx in range(296, 326, 2):
        for ty in range(112, 140, 2):
            ox = round(ex*S - tx); oy = round(ey*S - ty)
            n = big[oy:oy+H, ox:ox+W]
            if n.shape != old.shape: continue
            iou = (n & old).sum() / (n | old).sum()
            if best is None or iou > best[0]: best = (iou, S, tx, ty)
print(best)
