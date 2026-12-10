import sys; sys.path.insert(0, sys.argv[1])
import kra, numpy as np
from PIL import Image
S = float(sys.argv[3]); W, H = int(sys.argv[4]), int(sys.argv[5]); ESP = sys.argv[8] == "1"
a = kra.leer('y/unnamed/layers/layer4', 2484, 1200)
a = a[:, ::-1].copy() if ESP else a
ex, ey = (2483 - 1071.5 if ESP else 1071.5), 349.8
tx, ty = float(sys.argv[6]), float(sys.argv[7])
# trozo fuente con margen
x0 = int(ex - tx / S) - 8; y0 = int(ey - ty / S) - 8
w = int(W / S) + 16; h = int(H / S) + 16
src = a[max(0,y0):y0+h, x0:x0+w].astype(float)
if y0 < 0: src = np.vstack([np.zeros((-y0, src.shape[1], 4)), src])
al = src[..., 3] / 255.0; rgb = src[..., :3]
# 1) colores sin linea (relleno con el vecino)
core = (al > 0) & (rgb.max(-1) < 53)
def dil(m):
    o = m.copy(); o[1:] |= m[:-1]; o[:-1] |= m[1:]; o[:, 1:] |= m[:, :-1]; o[:, :-1] |= m[:, 1:]; return o
line = dil(core) & (al > 0)
known = (al > 0) & ~line; col = rgb.copy(); col[~known] = 0
for it in range(40):
    todo = (al > 0) & ~known
    if not todo.any(): break
    s = np.zeros_like(col); n = np.zeros(al.shape)
    for dy, dx in [(-1,0),(1,0),(0,-1),(0,1),(-1,-1),(-1,1),(1,-1),(1,1)]:
        k = np.roll(np.roll(known, dy, 0), dx, 1); c = np.roll(np.roll(col, dy, 0), dx, 1)
        s += c * k[..., None]; n += k
    nu = todo & (n > 0); col[nu] = s[nu] / n[nu][:, None]; known |= nu
lum = lambda c: c[..., 0]*.3 + c[..., 1]*.59 + c[..., 2]*.11
t = np.where(line, 1 - lum(rgb) / np.maximum(lum(col), 1), 0).clip(0, 1)
# 2) ampliar por separado
def up(x):
    return np.asarray(Image.fromarray(x.astype(np.float32)).resize((round(x.shape[1]*S), round(x.shape[0]*S)), Image.LANCZOS))
A = up(al).clip(0, 1); C = np.stack([up(col[..., i]*al) for i in range(3)], -1)
C = C / np.maximum(A, 1e-4)[..., None]
T = up(t).clip(0, 1)
def afilar(v, w):   # curva en S: borde nitido sin perder el antialias
    z = ((v - 0.5) / w + 0.5).clip(0, 1); return z*z*(3 - 2*z)
T2 = afilar(T, 0.55); A2 = afilar(A, 0.6)
out = C * (1 - T2[..., None])            # linea negra encima del color
res = np.dstack([out.clip(0, 255), A2 * 255]).astype(np.uint8)
ox = round((x0 - (ex - tx / S)) * S); oy = round((y0 - (ey - ty / S)) * S)
fin = np.zeros((H, W, 4), np.uint8)
fin[:, :] = res[-oy:-oy+H, -ox:-ox+W] if True else 0
Image.fromarray(fin).save(sys.argv[2])
# comparacion: lanczos directo
L = Image.fromarray(a[max(0,y0):y0+h, x0:x0+w]).resize((round(w*S), round(h*S)), Image.LANCZOS)
Image.fromarray(np.asarray(L)[-oy:-oy+H, -ox:-ox+W]).save('ret_lanczos.png')
print('ok', ox, oy, res.shape)
