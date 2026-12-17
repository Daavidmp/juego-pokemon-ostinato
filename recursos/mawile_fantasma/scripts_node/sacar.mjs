import { leer, escribir, nueva } from "./png.mjs";
import { figuras } from "./medir.mjs";
const D = "C:/Users/ASUS/Downloads/Mawile fantasma/";
// One figure -> native pixels: refine period/offset around the measured one, take the middle of each square, drop the outer white
export function nativo(im, b, P0) {
  const lum = (x, y) => { x = Math.min(im.w - 1, Math.max(0, x)); y = Math.min(im.h - 1, Math.max(0, y)); const k = (y * im.w + x) * 4; return im.px[k] + im.px[k + 1] + im.px[k + 2]; };
  const perf = (eje) => { const n = eje ? b.h : b.w, o = []; for (let i = -2; i < n + 3; i++) { let s = 0; for (let j = 0; j < (eje ? b.w : b.h); j++) s += eje ? Math.abs(lum(b.x + j, b.y + i) - lum(b.x + j, b.y + i - 1)) : Math.abs(lum(b.x + i, b.y + j) - lum(b.x + i - 1, b.y + j)); o.push(s); } return o; };
  const fase = (eje) => { const e = perf(eje), m = e.reduce((a, v) => a + v, 0) / e.length; let best = [0, 0, 0]; for (let P = P0 - 0.12; P <= P0 + 0.121; P += 0.005) { let c = 0, s = 0; e.forEach((v, i) => { c += (v - m) * Math.cos(2 * Math.PI * (i - 2) / P); s += (v - m) * Math.sin(2 * Math.PI * (i - 2) / P); }); const g = Math.hypot(c, s); if (g > best[0]) best = [g, P, Math.atan2(s, c) / (2 * Math.PI) * P]; } return best; };
  const [, Px, fx] = fase(0), [, Py, fy] = fase(1);
  const nx = Math.ceil(b.w / Px) + 4, ny = Math.ceil(b.h / Py) + 4, o = nueva(nx, ny);
  for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) { const cx = b.x + fx + (i - 2 + 0.5) * Px - 0.5, cy = b.y + fy + (j - 2 + 0.5) * Py - 0.5, r = Px > 6 ? 1.5 : 0.6, s = [[], [], []];
    for (let y = Math.round(cy - r); y <= Math.round(cy + r); y++) for (let x = Math.round(cx - r); x <= Math.round(cx + r); x++) if (x >= 0 && y >= 0 && x < im.w && y < im.h) for (let c = 0; c < 3; c++) s[c].push(im.px[(y * im.w + x) * 4 + c]);
    const k = (j * nx + i) * 4; for (let c = 0; c < 3; c++) { s[c].sort((a, z) => a - z); o.px[k + c] = s[c].length ? s[c][s[c].length >> 1] : 255; } o.px[k + 3] = 255; }
  const cola = []; const bl = (k) => o.px[k] + o.px[k + 1] + o.px[k + 2] >= 690; const ver = (x, y) => { if (x < 0 || y < 0 || x >= nx || y >= ny) return; const k = (y * nx + x) * 4; if (o.px[k + 3] && bl(k)) { o.px[k + 3] = 0; cola.push([x, y]); } };
  for (let i = 0; i < nx; i++) { ver(i, 0); ver(i, ny - 1); } for (let j = 0; j < ny; j++) { ver(0, j); ver(nx - 1, j); }
  while (cola.length) { const [x, y] = cola.pop(); ver(x + 1, y); ver(x - 1, y); ver(x, y + 1); ver(x, y - 1); }
  return { ...recorta(o), Px, Py };
}
export function recorta(o) { let a = 1e9, b = -1, c = 1e9, d = -1; for (let y = 0; y < o.h; y++) for (let x = 0; x < o.w; x++) if (o.px[(y * o.w + x) * 4 + 3]) { a = Math.min(a, x); b = Math.max(b, x); c = Math.min(c, y); d = Math.max(d, y); } const r = nueva(b - a + 1, d - c + 1); for (let y = 0; y < r.h; y++) for (let x = 0; x < r.w; x++) for (let k = 0; k < 4; k++) r.px[(y * r.w + x) * 4 + k] = o.px[((y + c) * o.w + x + a) * 4 + k]; return r; }
export function todas() {
  const H = "hojas_firefly/", e = leer(D + H + "base_espaldas_8_frames.png"), p1 = leer(D + H + "base_frente_poses_1.png"), p2 = leer(D + H + "base_frente_poses_2.png"), de = leer(D + "disenos/base_v2_espaldas_firefly.png");
  return { espaldas: figuras(e, 4, 2).map((b, i) => nativo(e, b, i < 4 ? 4.26 : 4)), frente: [...figuras(p1, 2, 2).map((b, i) => nativo(p1, b, i ? 7 : 7.71)), ...figuras(p2, 2, 2).map((b, i) => nativo(p2, b, i ? 7 : 7.71))], diseno: [nativo(de, figuras(de, 1, 1)[0], 14)] };
}
if (process.argv[1].endsWith("sacar.mjs")) {
  const t = todas(), S = 5, W = 4 * 84 * S, L = nueva(W, 5 * 60 * S); for (let i = 0; i < L.px.length; i += 4) { L.px[i] = 90; L.px[i + 1] = 140; L.px[i + 2] = 90; L.px[i + 3] = 255; }
  const lista = [...t.espaldas, ...t.frente, ...t.diseno]; lista.forEach((f, n) => { console.log(n, f.w + "x" + f.h, f.Px.toFixed(2), f.Py.toFixed(2)); const X = (n % 4) * 84 * S, Y = (n >> 2) * 60 * S; for (let y = 0; y < f.h * S; y++) for (let x = 0; x < f.w * S; x++) { const k = ((y / S | 0) * f.w + (x / S | 0)) * 4; if (f.px[k + 3]) for (let c = 0; c < 4; c++) L.px[((Y + y + 10) * W + X + x + 10) * 4 + c] = f.px[k + c]; } });
  escribir("lamina.png", L);
}
