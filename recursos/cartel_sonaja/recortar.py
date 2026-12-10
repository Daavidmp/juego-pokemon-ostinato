# logo_sin_ondas.png (fondo blanco) -> piezas con transparencia, a su tamano final en una pantalla de 1920x1080.
# Cada pieza = una letra (o la pandereta) con su contorno y su sombra. Sale piezas.txt con nombre x y (en el logo).
import sys, glob, os
from collections import deque
from PIL import Image, ImageDraw
src, outdir = sys.argv[1], sys.argv[2]
ANCHO = 1180                                   # ancho del logo en pantalla (1920)
im = Image.open(src).convert('RGB')
L0 = im.convert('L')
bb = L0.point(lambda v: 255 if v < 245 else 0).getbbox()
pad = 24
im = im.crop((bb[0] - pad, bb[1] - pad, bb[2] + pad, bb[3] + pad))
s = ANCHO / (bb[2] - bb[0])
im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
W, H = im.size; px = im.load()
L = im.convert('L'); lp = L.load()
# fuera = lo claro conectado con el borde (y el hueco de la pandereta)
osc = L.point(lambda v: 255 if v < 110 else 0)
m = osc.copy(); ImageDraw.floodfill(m, (0, 0), 128)
# hueco de la pandereta: la mancha clara mas grande rodeada de oscuro con mucho blanco puro dentro
mp = m.load()
vis = set()
for y in range(H):
    for x in range(W):
        if mp[x, y] == 0 and px[x, y][2] > 248 and px[x, y][0] > 248 and (x, y) not in vis:
            # mancha blanca pura interior: miramos su tamano
            q = deque([(x, y)]); comp = []; vis.add((x, y))
            while q:
                a, b = q.popleft(); comp.append((a, b))
                for c, d in ((a+1,b),(a-1,b),(a,b+1),(a,b-1)):
                    if 0 <= c < W and 0 <= d < H and (c, d) not in vis and mp[c, d] == 0:
                        vis.add((c, d)); q.append((c, d))
            blancos = sum(1 for a, b in comp if px[a, b][2] > 248)
            if len(comp) > 2000 and blancos > 0.8 * len(comp):
                for a, b in comp: mp[a, b] = 128
fuera = m
fp = fuera.load()
# alfa: dentro opaco; fuera, "desmultiplicar" del blanco (borde suave y sombra)
rgba = Image.new('RGBA', (W, H)); rp = rgba.load()
for y in range(H):
    for x in range(W):
        r, g, b = px[x, y]
        if fp[x, y] != 128:
            rp[x, y] = (r, g, b, 255); continue
        a = max(255 - r, 255 - g, 255 - b) / 255.0
        if a < 0.035: rp[x, y] = (0, 0, 0, 0); continue
        f = lambda c: max(0, min(255, round((c - (1 - a) * 255) / a)))
        rp[x, y] = (f(r), f(g), f(b), round(a * 255))
# nucleos: rellenos claros dentro de cada letra (y el oro de la pandereta)
nuc = {}
vis = set(); comps = []
for y in range(H):
    for x in range(W):
        if fp[x, y] != 128 and lp[x, y] >= 110 and (x, y) not in vis:
            q = deque([(x, y)]); comp = []; vis.add((x, y))
            while q:
                a, b = q.popleft(); comp.append((a, b))
                for c, d in ((a+1,b),(a-1,b),(a,b+1),(a,b-1)):
                    if 0 <= c < W and 0 <= d < H and (c, d) not in vis and fp[c, d] != 128 and lp[c, d] >= 110:
                        vis.add((c, d)); q.append((c, d))
            if len(comp) > 30: comps.append(comp)
info = []
for comp in comps:
    xs = [p[0] for p in comp]; ys = [p[1] for p in comp]
    oro = sum(1 for a, b in comp if px[a, b][2] < 150) > 0.5 * len(comp)
    info.append([sum(xs) / len(xs), sum(ys) / len(ys), oro, comp, min(xs), max(xs)])
# la pandereta: todo lo dorado (aro + sonajas) que no es borde de letra
oros = [c for c in info if c[2]]
aro = max(oros, key=lambda c: len(c[3]))                 # el aro es la mancha dorada mas grande
ra = (aro[5] - aro[4]) / 2
oros = [c for c in oros if (c[0] - aro[0]) ** 2 + (c[1] - aro[1]) ** 2 < (ra * 1.35) ** 2]
cxo = sum(c[0] * len(c[3]) for c in oros) / sum(len(c[3]) for c in oros)
cyo = sum(c[1] * len(c[3]) for c in oros) / sum(len(c[3]) for c in oros)
letras = [c for c in info if not c[2] and len(c[3]) > 400]
grande = [c for c in letras if c[1] > cyo - 40]; peque = [c for c in letras if c[1] <= cyo - 40]
grande.sort(key=lambda c: c[0]); peque.sort(key=lambda c: c[0])
print('grandes', len(grande), 'pequenas', len(peque), 'oro', len(oros))
nombres = {}
etiq = {}
for i, c in enumerate(grande): nombres[i] = 'sonaja_%d' % i; [etiq.__setitem__(p, i) for p in c[3]]
for j, c in enumerate(peque): nombres[100 + j] = 'ciudad_%d' % j; [etiq.__setitem__(p, 100 + j) for p in c[3]]
for c in oros: [etiq.__setitem__(p, 50) for p in c[3]]
nombres[50] = 'pandereta'
# reparto: cada pixel visible va a la pieza cuyo nucleo esta mas cerca (busqueda en anchura)
q = deque(etiq.keys())
while q:
    a, b = q.popleft(); e = etiq[(a, b)]
    for c, d in ((a+1,b),(a-1,b),(a,b+1),(a,b-1)):
        if 0 <= c < W and 0 <= d < H and (c, d) not in etiq and rp[c, d][3] > 0:
            etiq[(c, d)] = e; q.append((c, d))
os.makedirs(outdir, exist_ok=True)
lineas = []
for e, nom in sorted(nombres.items(), key=lambda t: t[1]):
    pts = [p for p, v in etiq.items() if v == e]
    x0 = min(p[0] for p in pts); x1 = max(p[0] for p in pts); y0 = min(p[1] for p in pts); y1 = max(p[1] for p in pts)
    pz = Image.new('RGBA', (x1 - x0 + 1, y1 - y0 + 1), (0, 0, 0, 0)); pp = pz.load()
    for a, b in pts: pp[a - x0, b - y0] = rp[a, b]
    pz.save(outdir + '/' + nom + '.png')
    lineas.append('%s %d %d %d %d' % (nom, x0, y0, pz.width, pz.height))
NL = chr(10)
cab = 'logo %d %d' % (W, H) + NL + 'aro %d %d %d' % (round(aro[0]), round(aro[1]), round(ra)) + NL
open(outdir + '/piezas.txt', 'w').write(cab + NL.join(lineas) + NL)
rgba.save(outdir + '/_logo_entero.png')
print('\n'.join(lineas))
