"""Recorta las hojas de Firefly (4x2 sobre verde) en fotogramas sin fondo, a la escala del lienzo de 320x180."""
from PIL import Image


def es_verde(p):
    r, g, b = p[:3]
    return g > 120 and g - max(r, b) > 50


def sin_verde(img):
    img = img.convert('RGBA')
    d = img.load()
    for y in range(img.height):
        for x in range(img.width):
            r, g, b, a = d[x, y]
            if es_verde((r, g, b)):
                d[x, y] = (0, 0, 0, 0)
            elif g > max(r, b):                       # quita el reflejo verde de los bordes (los caballeros no llevan verde)
                d[x, y] = (r, max(r, b), b, a)
    return img


def perfil(img, eje, desde, hasta):
    """Cuántos píxeles con algo hay en cada fila (eje='y') o columna (eje='x') dentro de una franja."""
    a = img.getchannel('A').point(lambda v: 255 if v > 0 else 0)
    if eje == 'y':
        a = a.crop((0, desde, img.width, hasta)).resize((1, hasta - desde), Image.BOX)
    else:
        a = a.crop((desde, 0, img.width, hasta)) if False else a.crop((0, desde, img.width, hasta)).resize((img.width, 1), Image.BOX)
    return list(a.getdata())


def franjas(img):
    filas = perfil(img, 'y', 0, img.height)
    bandas, dentro = [], None
    for y, v in enumerate(filas + [0]):
        if v > 0 and dentro is None:
            dentro = y
        elif v == 0 and dentro is not None:
            if bandas and dentro - bandas[-1][1] < 14:
                bandas[-1] = (bandas[-1][0], y)
            else:
                bandas.append((dentro, y))
            dentro = None
    bandas = [b for b in bandas if b[1] - b[0] > 40]
    return bandas[:2]


def cortes(img, banda, n=4):
    cols = perfil(img, 'x', *banda)
    paso, out = img.width / n, [0]
    for k in range(1, n):
        nom = int(k * paso)
        cand = range(max(1, nom - 90), min(img.width - 1, nom + 90))
        mejor = min(cand, key=lambda x: (cols[x], abs(x - nom)))
        out.append(mejor)
    return out + [img.width]


def recortar(ruta, alto_heroe, parte_heroe=1.0, esc=None):
    """Devuelve [(imagen RGBA a escala, ancla_x, ancla_y)] en orden; el ancla es el centro de la celda y la base de la fila.
    La escala hace que el caballero de plata (en la parte izquierda `parte_heroe` del primer fotograma) mida alto_heroe px."""
    hoja = sin_verde(Image.open(ruta))
    celdas = []
    for banda in franjas(hoja):
        cs = cortes(hoja, banda)
        for i in range(4):
            celdas.append((hoja.crop((cs[i], banda[0], cs[i + 1], banda[1])), banda[1] - banda[0]))
    primera = celdas[0][0]
    izq = primera.crop((0, 0, int(primera.width * parte_heroe), primera.height)).getbbox()
    esc = esc or alto_heroe / (izq[3] - izq[1])
    out = []
    for img, alto in celdas:
        w, h = max(1, round(img.width * esc)), max(1, round(img.height * esc))
        color = img.resize((w, h), Image.BOX)
        alfa = img.getchannel('A').resize((w, h), Image.BOX).point(lambda v: 255 if v > 110 else 0)
        color.putalpha(alfa)
        out.append((color, w / 2, h))
    recortar.ultima_escala = esc
    return out
