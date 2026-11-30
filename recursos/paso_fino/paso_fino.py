"""Quita los bloqueos invisibles: casillas bloqueadas en las que casi todo es suelo (la esquina de un coche torcido,
el borde de una caja...) pasan a ser pisables. RMXP mueve por casillas, asi que esto es lo mas fino que se puede:
una casilla solo bloquea si el objeto la ocupa de verdad.
   python3 paso_fino.py <id mapa> [<id mapa> ...] [--umbral 0.85] [--no x,y ...] [--si x,y ...] [--escribir]
   (--no y --si son para un solo mapa: casillas que no se abren aunque lo parezca / que se abren a mano)

Como decide, en cada mapa:
- Suelo = los colores (32 niveles por canal) que hacen el 95 % de las casillas pisables rodeadas de pisables.
- Candidata = casilla bloqueada, pegada (4 lados) a una pisable, sin terrain tag (agua...), con >= umbral de pixeles
  de suelo en la casilla entera Y en su mitad de abajo (donde pisa Kaia).
- Se descarta si al abrirla une dos zonas que antes estaban separadas (cruzaria una pared) o si toca el borde del mapa.
- Solo una pasada: no se va comiendo los objetos casilla a casilla.
Sin --escribir solo dibuja Descargas/paso_fino/paso_fino_mapaNN.png (al doble, con las coordenadas): rojo = bloqueada, verde = se abre, amarillo = descartada.
Al escribir: si el tile de la casilla solo sale en esa casilla se le quita el bloqueo en el tileset; si se repite en
otras casillas, se hace una copia del tile (al final de la hoja) sin bloqueo y se pone solo ahi.
"""
import os
import shutil
import sys
import time
from collections import Counter, deque

import numpy as np

sys.path.insert(0, "/mnt/c/Users/david.martinez/pkmn-devkit")
from devkit.rxdata import marshal  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

AQUI = os.path.dirname(os.path.abspath(__file__))
J = os.path.join(AQUI, "..", "..", "Pokémon Ostinato") + "/"
DATA = J + "Data/"
DESCARGAS = "/mnt/c/Users/david.martinez/Downloads/paso_fino/"
T = 32
args = sys.argv[1:]
ESCRIBIR = "--escribir" in args
UMBRAL = float(args[args.index("--umbral") + 1]) if "--umbral" in args else 0.85
COBERTURA = 0.95
NO = {tuple(map(int, args[i + 1].split(","))) for i, a in enumerate(args) if a == "--no"}
SI = {tuple(map(int, args[i + 1].split(","))) for i, a in enumerate(args) if a == "--si"}
MAPAS = [int(a) for i, a in enumerate(args) if a.isdigit() and (i == 0 or args[i - 1] not in ("--umbral",))]


def texto(v):
    v = getattr(v, "value", v)
    return v.decode("utf-8", "replace") if isinstance(v, bytes) else str(v)


tilesets = marshal.load_file(DATA + "Tilesets.rxdata")
hojas_cambiadas, copiar = {}, []


def procesa(mid):
    mapa = marshal.load_file(DATA + "Map%03d.rxdata" % mid)
    tid = mapa["tileset_id"]
    ts = tilesets[tid]
    P, Q, TT = ts["passages"], ts["priorities"], ts["terrain_tags"]
    ruta_hoja = J + "Graphics/Tilesets/" + texto(ts["tileset_name"]) + ".png"
    hoja = hojas_cambiadas.get(ruta_hoja) or Image.open(ruta_hoja).convert("RGBA")
    D = mapa["data"]
    W, H = D.xsize, D.ysize

    def tile(t):
        i = t - 384
        return hoja.crop(((i % 8) * T, (i // 8) * T, (i % 8) * T + T, (i // 8) * T + T))

    def bloq(x, y):
        for z in (2, 1, 0):
            t = D[x, y, z]
            if not t:
                continue
            if P[t] & 0x0f == 0x0f:
                return True
            if Q[t] == 0:
                return False
        return False

    def tag(x, y):
        return any(D[x, y, z] and TT[D[x, y, z]] for z in range(3))

    img = Image.new("RGB", (W * T, H * T))
    for z in range(3):
        for y in range(H):
            for x in range(W):
                t = D[x, y, z]
                if t >= 384:
                    img.paste(tile(t), (x * T, y * T), tile(t))
    A = np.asarray(img) // 8                                   # 32 niveles por canal
    clave = A[..., 0].astype(np.int32) * 1024 + A[..., 1] * 32 + A[..., 2]
    eventos = {(e["x"], e["y"]) for e in mapa["events"].values()}
    B = [[bloq(x, y) for y in range(H)] for x in range(W)]
    suelo = Counter()                                          # solo casillas pisables rodeadas de pisables
    for x in range(1, W - 1):
        for y in range(1, H - 1):
            if all(not B[x + a][y + b] and (x + a, y + b) not in eventos for a in (-1, 0, 1) for b in (-1, 0, 1)):
                suelo.update(clave[y * T:y * T + T, x * T:x * T + T].ravel().tolist())
    total, acum, buenos = sum(suelo.values()), 0, []
    for k, v in suelo.most_common():                           # los colores que hacen el 95 % del suelo
        if acum >= total * COBERTURA:
            break
        buenos.append(k); acum += v
    buenos = np.array(sorted(buenos))
    es_suelo = np.isin(clave, buenos)

    # zonas pisables de antes
    zona = [[-1] * H for _ in range(W)]
    nz = 0
    for x in range(W):
        for y in range(H):
            if not B[x][y] and zona[x][y] < 0:
                cola = deque([(x, y)]); zona[x][y] = nz
                while cola:
                    a, b = cola.popleft()
                    for c, d in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
                        if 0 <= c < W and 0 <= d < H and not B[c][d] and zona[c][d] < 0:
                            zona[c][d] = nz; cola.append((c, d))
                nz += 1
    abrir, descartes = [], []
    for x in range(W):
        for y in range(H):
            if not B[x][y] or (x, y) in NO or tag(x, y):
                continue
            if (x, y) in SI:
                abrir.append((x, y))
                continue
            vecinas = {zona[c][d] for c, d in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1))
                       if 0 <= c < W and 0 <= d < H and not B[c][d]}
            if not vecinas:
                continue
            caja = es_suelo[y * T:y * T + T, x * T:x * T + T]
            if caja.mean() < UMBRAL or caja[T // 2:].mean() < UMBRAL:
                continue
            if len(vecinas) > 1 or x in (0, W - 1) or y in (0, H - 1):
                descartes.append((x, y))
            else:
                abrir.append((x, y))

    vista = img.convert("RGBA")
    for x in range(W):
        for y in range(H):
            col = (0, 200, 0, 120) if (x, y) in abrir else (255, 210, 0, 140) if (x, y) in descartes else \
                (255, 0, 0, 70) if B[x][y] else None
            if col:
                vista.alpha_composite(Image.new("RGBA", (T, T), col), (x * T, y * T))
    vista = vista.resize((W * T * 2, H * T * 2), Image.NEAREST)          # al doble, con las coordenadas escritas
    d = ImageDraw.Draw(vista)
    for x, y in abrir + descartes:
        d.rectangle([x * 2 * T, y * 2 * T, x * 2 * T + 2 * T - 1, y * 2 * T + 2 * T - 1], outline=(255, 255, 255))
        d.text((x * 2 * T + 3, y * 2 * T + 3), f"{x},{y}", fill=(0, 0, 0))
        d.text((x * 2 * T + 2, y * 2 * T + 2), f"{x},{y}", fill=(255, 255, 255))
    os.makedirs(DESCARGAS, exist_ok=True)
    vista.convert("RGB").save(DESCARGAS + "paso_fino_mapa%02d.png" % mid)
    print(f"mapa {mid}: {len(abrir)} casillas se abren, {len(descartes)} descartadas (unirian zonas o borde)")

    if not ESCRIBIR or not abrir:
        return
    uso = Counter(D[x, y, z] for x in range(W) for y in range(H) for z in range(3))
    vals = list(D.values)
    nuevos = []
    for x, y in abrir:
        for z in (2, 1, 0):
            t = D[x, y, z]
            if not t or not (P[t] & 0x0f):
                if t and Q[t] == 0:
                    break
                continue
            if uso[t] == 1:
                P.values[t] = P[t] & ~0x0f
            else:                                               # copia del tile solo para esta casilla
                nuevos.append((t, x, y, z))
            if Q[t] == 0:
                break
    if nuevos:
        base = 384 + hoja.height // T * 8
        filas = (len(nuevos) + 7) // 8
        hoja2 = Image.new("RGBA", (hoja.width, hoja.height + filas * T))
        hoja2.paste(hoja, (0, 0))
        for k, (t, x, y, z) in enumerate(nuevos):
            hoja2.paste(tile(t), ((k % 8) * T, hoja.height + (k // 8) * T))
            vals[x + y * W + z * W * H] = base + k
        n = base - 384
        for tabla, f in ((P, lambda t: P[t] & ~0x0f), (Q, lambda t: Q[t]), (TT, lambda t: TT[t])):
            tabla.values = tabla.values[:384 + n] + [0] * (384 + n - len(tabla.values)) + [f(t) for t, *_ in nuevos]
            tabla.xsize = 384 + n + len(nuevos)
        hojas_cambiadas[ruta_hoja] = hoja2
        D.values = vals
    copiar.append((mapa, mid))


for m in MAPAS:
    procesa(m)
if ESCRIBIR and copiar:
    copia = os.path.join(AQUI, "copias", time.strftime("%Y%m%d_%H%M%S"))
    os.makedirs(copia, exist_ok=True)
    shutil.copy2(DATA + "Tilesets.rxdata", copia)
    for mapa, mid in copiar:
        shutil.copy2(DATA + "Map%03d.rxdata" % mid, copia)
        marshal.dump_file(DATA + "Map%03d.rxdata" % mid, mapa)
    for ruta, hoja in hojas_cambiadas.items():
        shutil.copy2(ruta, copia)
        hoja.save(ruta)
    marshal.dump_file(DATA + "Tilesets.rxdata", tilesets)
    print("escrito; copia en", copia)
