import { leer, escribir, nueva } from "./png.mjs";
const SAL = "C:/Users/ASUS/Downloads/Mawile fantasma/tiras/nuevas/", N = 48, S2 = Math.PI * 2;
const tramo = (v) => (x) => { let r = null; for (const [c, b] of v) if (x >= c) r = b; return r; };
const CFG = {
  mega_frente: { lado: 128, hueco: [[73, 7, 88, 19], [60, 41, 71, 56], [82, 50, 86, 54], [3, 51, 5, 60], [43, 61, 45, 67], [32, 17, 32, 17], [27, 20, 27, 20], [36, 23, 36, 23], [24, 30, 25, 31], [34, 33, 34, 33], [23, 39, 24, 39]], motas: [[5, 16], [6, 17], [8, 20], [23, 20], [9, 54], [24, 30], [25, 31]], tapa: [[17, 46, 16, 46], [17, 47, 16, 47], [52, 51, 51, 51]],
    mand: tramo([[0, 999], [10, 59], [12, 54], [14, 55], [15, 56], [16, 63], [17, 64], [19, 59], [21, 61], [22, 62], [23, 63], [24, 64], [25, 63], [28, 57], [30, 59], [31, 60], [33, 61], [34, 60], [35, 59], [37, 58], [38, 57], [39, 56], [40, 50], [43, 51], [44, 52], [46, 999]]), dm: (x) => (46 - x) / 36,
    cab: tramo([[0, -1], [9, 20], [27, 19], [30, 17], [44, -1]]), dc: (x) => (44 - x) / 35,
    far: [{ en: (x, y) => x <= 8 && y >= 51, y0: 50, y1: 61, f: 0 }, { en: (x, y) => (y >= 61 && x >= 43 && x <= 45) || (y >= 68 && x >= 41 && x <= 48), y0: 60, y1: 69, f: 0.3 }],
    fuego: (x, y, m) => m && x <= 10 && y >= 24 && y <= 36, aro: (x, y, m, l) => x >= 72 && y <= 19 && (m || l > 600),
    dama: (x, y) => y <= 64 && !(x >= 90 && y > 50) && ((y >= 20 && y < 24 && x >= 74) || (y >= 24 && x >= 68) || (y >= 41 && x >= 67) || (y >= 43 && x >= 65) || (y >= 47 && x >= 61) || (y >= 49 && x >= 58)), velo: 92 },
  mega_espaldas: { lado: 96, hueco: [[10, 20, 22, 25], [27, 24, 34, 33], [55, 33, 60, 41], [65, 39, 65, 39], [67, 43, 71, 46], [29, 55, 40, 61], [26, 61, 30, 67], [64, 49, 70, 53], [59, 71, 59, 71], [86, 63, 86, 64], [85, 67, 85, 67]], motas: [[22, 29], [65, 49], [65, 50], [84, 62], [85, 62], [86, 62], [87, 62], [88, 62], [89, 62], [84, 63], [85, 63], [86, 63], [87, 63], [88, 63], [89, 63], [84, 64], [85, 64], [86, 64], [87, 64], [88, 64], [89, 64], [84, 65], [85, 65], [86, 65], [87, 65], [88, 65], [89, 65], [84, 66], [85, 66], [86, 66], [87, 66], [88, 66], [89, 66], [84, 67], [85, 67], [86, 67], [87, 67], [88, 67], [89, 67]], tapa: [[17, 16, 16, 16]],
    toca: [[81, 58, 158], [82, 58, 158], [83, 58, 158], [81, 59, 224], [81, 60, 224], [85, 62, 0], [87, 62, 0], [85, 63, 0], [87, 63, 0], [86, 64, 0], [85, 65, 0], [87, 65, 0], [85, 66, 0], [87, 66, 0], [86, 67, 0], [85, 67, 0], [87, 67, 0]], boca: (x, y) => { if (y < 48 || y > 66 || x < 64 || (y < 50 && x > 65)) return 0; const t = Math.max(0, (y - 56) / 10), l = 79 - 3 * t - 14 * t * (1 - t); return x <= l ? 1 : x < 80 ? -1 : 0; },
    mand: tramo([[0, 999], [58, 48], [60, 50], [61, 52], [62, 53], [63, 54], [65, 56], [66, 55], [67, 54], [68, 53], [69, 55], [70, 62], [71, 60], [72, 59], [74, 61], [75, 67], [76, 65], [78, 64], [79, 63], [80, 65], [81, 66], [82, 999]]), dm: (x) => (x - 56) / 25,
    cab: tramo([[0, -1], [54, 20], [63, 23], [84, -1]]), dc: (x) => (x - 53) / 30,
    far: [{ en: (x, y) => x >= 84 && y >= 61, y0: 60, y1: 68, f: 0 }, { en: (x, y) => (y >= 71 && x >= 57 && x <= 59) || (y >= 73 && x >= 55 && x <= 61), y0: 70, y1: 75, f: 0.3 }],
    fuego: () => false, aro: (x, y, m, l) => x <= 24 && y <= 27 && (m || l > 600), dama: null, velo: 999 } };
const golpe = (n, ini, v) => v[n - ini] || 0;
for (const [nombre, c] of Object.entries(CFG)) {
  const f = leer(nombre + ".png"), w = f.w, h = f.h, at = (x, y) => (y * w + x) * 4, op = (x, y) => x >= 0 && y >= 0 && x < w && y < h && f.px[at(x, y) + 3] > 0, lum = (x, y) => { const k = at(x, y); return f.px[k] + f.px[k + 1] + f.px[k + 2]; };
  const mor = (x, y) => { const k = at(x, y); return f.px[k + 2] - f.px[k + 1] > 50; };
  for (const [a, b, d, e] of c.hueco) for (let y = b; y <= e; y++) for (let x = a; x <= d; x++) if (op(x, y) && lum(x, y) >= 690) f.px[at(x, y) + 3] = 0;
  for (const [x, y] of c.motas) f.px[at(x, y) + 3] = 0; for (const [x, y, a, b] of c.tapa) f.px.set(f.px.slice(at(a, b), at(a, b) + 4), at(x, y));
  // lady of the back view: the veil is the light grey patch, the rest of her is left of the cage
  for (const [x, y, v] of c.toca || []) f.px.set([v, v, v, 255], at(x, y));
  if (c.boca) for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const z = c.boca(x, y); if (z > 0 && !op(x, y)) f.px.set([116, 60, 184, 255], at(x, y)); else if (z < 0 && op(x, y) && mor(x, y)) f.px[at(x, y) + 3] = 0; }
  const velo = new Set(); if (!c.dama) { const q = [[15, 40]]; while (q.length) { const [x, y] = q.pop(), k = y * w + x; if (velo.has(k) || !op(x, y) || x > 56 || y < 29 || y > 60 || lum(x, y) < 375 || mor(x, y)) continue; velo.add(k); q.push([x + 1, y], [x - 1, y], [x, y + 1], [x, y - 1]); } }
  const dama = c.dama || ((x, y) => velo.has(y * w + x) || (y >= 56 && y <= 72 && x <= (y >= 62 ? 40 : 39)));
  const capa = (x, y) => { const m = mor(x, y), l = lum(x, y); if (c.aro(x, y, m, l)) return "aro"; if (c.fuego(x, y, m)) return "fuego"; const i = c.far.findIndex((a) => a.en(x, y)); if (i >= 0) return "far" + i; if (dama(x, y)) return "dama"; if (y >= c.mand(x)) return "mand"; if (y <= c.cab(x)) return "cab"; return "fijo"; };
  const P = {}; for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) if (op(x, y)) (P[capa(x, y)] ||= []).push([x, y]);
  console.log(nombre, Object.entries(P).map(([k, v]) => k + ":" + v.length).join(" "));
  { const S = 9, W = 1376, A = 768, q = nueva(W, A), ox = Math.round((W - w * S) / 2), oy = Math.round((A - h * S) / 2); q.px.fill(255); for (let y = 0; y < h * S; y++) for (let x = 0; x < w * S; x++) { const k = at(x / S | 0, y / S | 0); if (f.px[k + 3]) q.px.set(f.px.subarray(k, k + 4), ((oy + y) * W + ox + x) * 4); } escribir("C:/Users/ASUS/Downloads/Mawile fantasma/disenos/" + nombre + "_referencia_firefly_16x9.png", q); }
  // palette
  const cnt = new Map(); for (let k = 0; k < f.px.length; k += 4) if (f.px[k + 3]) { const v = (f.px[k] >> 2 << 16) | (f.px[k + 1] >> 2 << 8) | (f.px[k + 2] >> 2); cnt.set(v, (cnt.get(v) || 0) + 1); } const Q = [...cnt].map(([v, n]) => [(v >> 16 & 63) * 4 + 2, (v >> 8 & 63) * 4 + 2, (v & 63) * 4 + 2, n]), d2 = (a, b) => (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2, C = [[0, 0, 0], [255, 255, 255]];
  while (C.length < 32) { let b = [0]; for (const p of Q) { const v = Math.min(...C.map((e) => d2(p, e))) * Math.sqrt(p[3]); if (v > b[0]) b = [v, p]; } C.push(b[1].slice(0, 3)); }
  for (let k = 0; k < f.px.length; k += 4) if (f.px[k + 3]) { const p = f.px.subarray(k, k + 3); f.px.set(C.reduce((a, e) => (d2(p, e) < d2(p, a) ? e : a)), k); f.px[k + 3] = 255; }
  const L = c.lado, X0 = Math.round((L - w) / 2), Y0 = L - 3 - h, t = nueva(L * N, L), enDama = new Set((P.dama || []).map(([x, y]) => y * w + x));
  for (let n = 0; n < N; n++) {
    const pon = (x, y, k) => { x += X0; y += Y0; if (x >= 0 && y >= 0 && x < L && y < L) t.px.set(f.px.subarray(k, k + 4), (y * t.w + n * L + x) * 4); }, baja = n % 24 >= 6 && n % 24 < 18 ? 1 : 0;
    const km = golpe(n, 27, [1, 3, 5, 5, 3, 1]), kc = golpe(n, 8, [1, 3, 4, 3, 1]) || golpe(n, 14, [2, 4, 2]);
    const ola = (x) => (x >= c.velo ? Math.round(Math.sin(S2 * (n / 24 - (x - c.velo) / 26)) * Math.min(1.6, (x - c.velo) / 9)) : 0);
    for (const [x, y] of P.fijo) pon(x, y, at(x, y));
    for (const [x, y] of P.cab) pon(x, y + Math.round(kc * c.dc(x)), at(x, y));
    for (const [x, y] of P.mand) pon(x, y - Math.round(km * c.dm(x)), at(x, y));
    if (baja) for (const [x, y] of P.dama) if (!enDama.has((y - 1) * w + x) && op(x, y - 1) && x < c.velo) pon(x, y, at(x, y - 1));
    for (const [x, y] of P.dama) pon(x, y + (x >= c.velo ? ola(x) : 0) + baja, at(x, y));
    c.far.forEach((a, i) => { const g = 2 * Math.sin(S2 * (n / N + a.f)); for (const [x, y] of P["far" + i] || []) pon(x + Math.round(g * Math.min(1, (y - a.y0) / (a.y1 - a.y0))), y, at(x, y)); });
    for (const [x, y] of P.aro || []) pon(x, y + Math.round(Math.sin(S2 * n / 24 + 1)), at(x, y));
    for (const [x, y] of P.fuego || []) pon(x + (y < 30 ? Math.round(0.7 * Math.sin(S2 * n / 12 + y / 3)) : 0), y + Math.round(Math.sin(S2 * n / 16)), at(x, y));
  }
  escribir(`${SAL}${nombre}_tira_${L}x${N}.png`, t);
  const fj = nueva(2 * L, 2 * L); for (let y = 0; y < 2 * L; y++) for (let x = 0; x < 2 * L; x++) { const k = ((y >> 1) * t.w + (x >> 1)) * 4; fj.px.set(t.px.subarray(k, k + 4), (y * 2 * L + x) * 4); } escribir(`${SAL}${nombre}_fijo_${2 * L}.png`, fj);
  const S = L === 96 ? 10 : 8, fs = [0, 10, 18, 29], o = nueva(L * S * 2, (h + 4) * S * 2); for (let i = 0; i < o.px.length; i += 4) o.px.set([255, 120, 0, 255], i);
  fs.forEach((n, q) => { for (let y = 0; y < (h + 4) * S; y++) for (let x = 0; x < L * S; x++) { const k = ((L - h - 5 + (y / S | 0)) * t.w + n * L + (x / S | 0)) * 4; if (t.px[k + 3]) o.px.set(t.px.subarray(k, k + 4), (((q >> 1) * (h + 4) * S + y) * o.w + (q & 1) * L * S + x) * 4); } }); escribir(`zoom_${nombre}.png`, o);
}
