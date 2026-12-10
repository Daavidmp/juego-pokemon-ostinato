# Lector/escritor mínimo de capas de Krita (formato de teselas VERSION 2, LZF, BGRA planar).
import numpy as np

def lzf_dec(src, n):
    out = bytearray(); i = 0
    while i < len(src):
        c = src[i]; i += 1
        if c < 32:
            out += src[i:i + c + 1]; i += c + 1
        else:
            l = c >> 5
            if l == 7: l += src[i]; i += 1
            ref = len(out) - ((c & 31) << 8) - src[i] - 1; i += 1
            for _ in range(l + 2): out.append(out[ref]); ref += 1
    return bytes(out[:n])

def lzf_comp_literal(data):
    # "compresión" válida solo con literales (bloques de hasta 32 bytes)
    out = bytearray()
    for i in range(0, len(data), 32):
        ch = data[i:i + 32]; out.append(len(ch) - 1); out += ch
    return bytes(out)

def leer(path, W, H):
    d = open(path, 'rb').read()
    img = np.zeros((H, W, 4), np.uint8)
    lines = d.split(b'\n', 5)
    tw = int(lines[1].split()[1]); th = int(lines[2].split()[1]); ps = int(lines[3].split()[1]); n = int(lines[4].split()[1])
    pos = len(b'\n'.join(lines[:5])) + 1
    for _ in range(n):
        e = d.index(b'\n', pos); cab = d[pos:e].decode(); pos = e + 1
        x, y, _, size = cab.split(','); x = int(x); y = int(y); size = int(size)
        blob = d[pos:pos + size]; pos += size
        raw = lzf_dec(blob[1:], tw * th * ps) if blob[0] == 1 else blob[1:]
        a = np.frombuffer(raw, np.uint8).reshape(ps, th, tw)          # planar B,G,R,A
        t = np.stack([a[2], a[1], a[0], a[3]], -1)
        y0, x0 = y, x
        ys, xs = max(0, -y0), max(0, -x0)
        ye, xe = min(th, H - y0), min(tw, W - x0)
        if ye > ys and xe > xs:
            img[y0 + ys:y0 + ye, x0 + xs:x0 + xe] = t[ys:ye, xs:xe]
    return img

def escribir(path, img, tw=64, th=64):
    H, W, _ = img.shape
    tiles = []
    for y in range(0, H, th):
        for x in range(0, W, tw):
            t = np.zeros((th, tw, 4), np.uint8); c = img[y:y + th, x:x + tw]; t[:c.shape[0], :c.shape[1]] = c
            if not t[..., 3].any(): continue
            planar = np.stack([t[..., 2], t[..., 1], t[..., 0], t[..., 3]]).tobytes()
            bgra = np.stack([t[..., 2], t[..., 1], t[..., 0], t[..., 3]], -1).tobytes()
            blob = b'\x00' + bgra                        # sin comprimir: BGRA por píxel, no por canales
            tiles.append(b'%d,%d,LZF,%d\n' % (x, y, len(blob)) + blob)
    cab = b'VERSION 2\nTILEWIDTH %d\nTILEHEIGHT %d\nPIXELSIZE 4\nDATA %d\n' % (tw, th, len(tiles))
    open(path, 'wb').write(cab + b''.join(tiles))
