import { leer, escribir, nueva } from "./png.mjs"; import { recorta } from "./sacar.mjs"; import { recorte } from "./mega2.mjs";
const im = leer("C:/Users/ASUS/Downloads/Mawile fantasma/hojas_firefly/mega_espaldas_firefly_2.png"), A = 10.24, B = 12.8, n = 100, L = (x, y) => { const k = (y * im.w + x) * 4; return im.px[k] + im.px[k + 1] + im.px[k + 2]; };
const med = (x0, x1, y0, y1) => { const s = [[], [], []], mx = (x1 - x0) * 0.25, my = (y1 - y0) * 0.25; for (let y = Math.round(y0 + my); y < Math.round(y1 - my); y++) for (let x = Math.round(x0 + mx); x < Math.round(x1 - mx); x++) { const k = (y * im.w + x) * 4; for (let c = 0; c < 3; c++) s[c].push(im.px[k + c]); } return s.map((v) => v.sort((a, b) => a - b)[v.length >> 1]); };
const fit = (y, P) => { let c = 0, t = 0; for (let x = 1; x < im.w; x++) { const e = Math.abs(L(x, y) - L(x - 1, y)); if (e > 60) { c += e * Math.cos(2 * Math.PI * x / P); t += e; } } return t ? c / t : 0; };
const o = nueva(n, n), usa = []; for (let j = 0; j < n; j++) { const cy = (j + 0.5) * A, Py = cy < 512 ? A : B, y0 = Math.floor(cy / Py) * Py, yr = Math.round(y0 + Py / 2), Px = fit(yr, A) >= fit(yr, B) ? A : B; usa.push(Px === A ? "a" : "B");
  for (let i = 0; i < n; i++) { const x0 = Math.floor((i + 0.5) * A / Px) * Px; o.px.set([...med(x0, x0 + Px, y0, y0 + Py), 255], (j * n + i) * 4); } }
console.log(usa.join(""));
const q = [], ver = (x, y) => { if (x < 0 || y < 0 || x >= n || y >= n) return; const k = (y * n + x) * 4; if (o.px[k + 3] && o.px[k] + o.px[k + 1] + o.px[k + 2] >= 715) { o.px[k + 3] = 0; q.push([x, y]); } };
for (let i = 0; i < n; i++) { ver(i, 0); ver(i, n - 1); ver(0, i); ver(n - 1, i); } while (q.length) { const [x, y] = q.pop(); ver(x + 1, y); ver(x - 1, y); ver(x, y + 1); ver(x, y - 1); }
const r = recorta(o); console.log(r.w, r.h); escribir("mega_espaldas.png", r); recorte(r, 0, 0, r.w, r.h, 20, "mega_espaldas_z.png");
