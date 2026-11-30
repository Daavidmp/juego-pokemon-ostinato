"""pinta.py <MapXXX.rxdata> <tileset.png> <salida.png>: capas 0-2 (tiles >=384 de la hoja; autotiles en magenta)."""
import sys
sys.path.insert(0, "/mnt/c/Users/david.martinez/pkmn-devkit")
from devkit.rxdata import marshal
from PIL import Image


def pinta(m, hoja, T=32):
    D = m["data"]; W, H = D.xsize, D.ysize
    img = Image.new("RGBA", (W * T, H * T), (0, 0, 0, 255)); cache = {}
    for z in range(3):
        for y in range(H):
            for x in range(W):
                t = D[x, y, z]
                if not t:
                    continue
                if t not in cache:
                    if t >= 384:
                        i = t - 384
                        cache[t] = hoja.crop(((i % 8) * T, (i // 8) * T, (i % 8) * T + T, (i // 8) * T + T))
                    else:
                        cache[t] = Image.new("RGBA", (T, T), (255, 0, 255, 120))
                img.alpha_composite(cache[t], (x * T, y * T))
    return img


if __name__ == "__main__":
    pinta(marshal.load_file(sys.argv[1]), Image.open(sys.argv[2]).convert("RGBA")).save(sys.argv[3])
