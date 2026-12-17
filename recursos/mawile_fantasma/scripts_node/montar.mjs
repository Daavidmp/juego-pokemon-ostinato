import { mkdirSync } from "node:fs";
import { escribir, nueva } from "./png.mjs";
import { todas, recorta } from "./sacar.mjs";
const SAL = "C:/Users/ASUS/Downloads/Mawile fantasma/tiras/nuevas/"; mkdirSync(SAL, { recursive: true });
const LADO = 96, N = 48, lum = (f, x, y) => { const k = (y * f.w + x) * 4; return f.px[k] + f.px[k + 1] + f.px[k + 2]; }, op = (f, x, y) => x >= 0 && y >= 0 && x < f.w && y < f.h && f.px[(y * f.w + x) * 4 + 3] > 0;
function comps(f, ok, diag) { const v = new Uint8Array(f.w * f.h), r = []; for (let y = 0; y < f.h; y++) for (let x = 0; x < f.w; x++) { if (v[y * f.w + x] || !ok(x, y)) continue; const c = [], q = [[x, y]]; v[y * f.w + x] = 1; while (q.length) { const [a, b] = q.pop(); c.push([a, b]); for (let j = -1; j < 2; j++) for (let i = -1; i < 2; i++) { if (!diag && i && j) continue; const X = a + i, Y = b + j; if (X >= 0 && Y >= 0 && X < f.w && Y < f.h && !v[Y * f.w + X] && ok(X, Y)) { v[Y * f.w + X] = 1; q.push([X, Y]); } } } r.push(c); } return r.sort((a, b) => b.length - a.length); }
const borra = (f, c) => c.forEach(([x, y]) => { f.px[(y * f.w + x) * 4 + 3] = 0; });
function limpia(f, lado) { // keep the figure, open the background windows between the lady and the cage, drop light specks on the outline
  comps(f, (x, y) => op(f, x, y), true).slice(1).forEach((c) => borra(f, c)); f = recorta(f);
  const enHueco = lado === "espaldas" ? (x) => x >= 17 && x <= 30 : (x) => x >= f.w - 37 && x <= f.w - 20;
  comps(f, (x, y) => op(f, x, y) && lum(f, x, y) >= 705, false).forEach((c) => { const mx = c.reduce((a, [x]) => a + x, 0) / c.length, my = c.reduce((a, [, y]) => a + y, 0) / c.length; if (c.length >= 2 && enHueco(mx) && (my < f.h * 0.35 || my > f.h * 0.5) && !(lado === "espaldas" && mx > 28)) { if (process.env.VER) console.log(lado, "hueco", c.length, mx.toFixed(0), my.toFixed(0)); borra(f, c); } });
  const luz = []; for (let y = 0; y < f.h; y++) for (let x = 0; x < f.w; x++) if (op(f, x, y) && lum(f, x, y) > 560) { const t = [[1, 0], [-1, 0], [0, 1], [0, -1]].filter(([i, j]) => !op(f, x + i, y + j)).length; let cl = 0; for (let j = -1; j < 2; j++) for (let i = -1; i < 2; i++) if ((i || j) && op(f, x + i, y + j) && lum(f, x + i, y + j) > 500) cl++; if (t >= 1 && cl <= 1) luz.push([x, y]); }
  borra(f, luz); return repasa(recorta(f), lado); }
// white left next to the transparent area on the lady's side (also diagonally), light specks on the veil edge and grey bits outside the cage outline
function repasa(f, lado) {
  const dama = lado === "espaldas" ? (x) => x <= 30 : (x) => x >= f.w - 38, q4 = [[1, 0], [-1, 0], [0, 1], [0, -1]], q8 = [...q4, [1, 1], [1, -1], [-1, 1], [-1, -1]];
  const brazo = lado === "espaldas" ? (x) => x >= 17 && x <= 24 : (x) => (x >= f.w - 26 && x <= f.w - 19) || (x >= f.w - 15 && x <= f.w - 9);
  let n = 0, otra = true;
  while (otra) { const fuera = []; for (let y = 0; y < f.h; y++) for (let x = 0; x < f.w; x++) { if (!op(f, x, y)) continue; const k = (y * f.w + x) * 4, l = lum(f, x, y), gris = Math.max(f.px[k], f.px[k + 1], f.px[k + 2]) - Math.min(f.px[k], f.px[k + 1], f.px[k + 2]) < 30, t4 = q4.some(([i, j]) => !op(f, x + i, y + j)), t8 = q8.some(([i, j]) => !op(f, x + i, y + j));
      if (dama(x) ? (l >= 700 && (y > f.h * 0.6 ? brazo(x) : t8)) || (l > 570 && t4 && y < f.h * 0.6) : lado === "espaldas" && gris && l > 300 && t4 && (y < f.h * 0.25 || y > f.h * 0.9)) fuera.push([x, y]); }
    borra(f, fuera); n += fuera.length; otra = fuera.length > 0; }
  console.log(lado, "repaso:", n, "px"); return recorta(f); }
// same pose with the lady's head (face and veil) one pixel lower; cage, strap, arms and dress stay
function cabecea(f, lado) {
  const zona = (x, y) => (lado === "espaldas" ? x <= 23 : x >= f.w - 26) && f.h - 1 - y >= (lado === "espaldas" ? 18 : 20);
  const m = new Set(comps(f, (x, y) => op(f, x, y) && zona(x, y) && lum(f, x, y) > 330, false)[0].map(([x, y]) => y * f.w + x));
  for (let y = 0; y < f.h; y++) for (let x = 0; x < f.w; x++) { const b = f.h - 1 - y; // rows above the feet
    if (op(f, x, y) && b >= 8 && b <= (lado === "espaldas" ? 18 : 23) && (lado === "espaldas" ? x <= 24 + (18 - b) * 0.8 : x >= f.w - 26 - Math.min(7, Math.max(0, 22 - b)))) m.add(y * f.w + x); }
  const en = (x, y) => m.has(y * f.w + x), libre = new Set(), q = [];
  const ver = (x, y) => { if (x < -1 || y < -1 || x > f.w || y > f.h) return; const k = (y + 1) * (f.w + 2) + x + 1; if (libre.has(k) || (x >= 0 && x < f.w && en(x, y))) return; libre.add(k); q.push([x, y]); };
  ver(-1, -1); while (q.length) { const [x, y] = q.pop(); ver(x + 1, y); ver(x - 1, y); ver(x, y + 1); ver(x, y - 1); }
  for (let y = 0; y < f.h; y++) for (let x = 0; x < f.w; x++) if (!libre.has((y + 1) * (f.w + 2) + x + 1)) m.add(y * f.w + x);
  const o = nueva(f.w, f.h); o.px.set(f.px);
  for (const k of m) { const x = k % f.w, y = (k / f.w) | 0; if (!en(x, y - 1)) { const a = ((y - 1) * f.w + x) * 4; if (y > 0 && f.px[a + 3]) o.px.set(f.px.subarray(a, a + 4), k * 4); else o.px[k * 4 + 3] = 0; } }
  for (const k of m) o.px.set(f.px.subarray(k * 4, k * 4 + 4), (k + f.w) * 4);
  console.log(lado, "cabeza", m.size, "px"); return o; }
function paleta(fs, K) { const m = new Map(); fs.forEach((f) => { for (let i = 0; i < f.px.length; i += 4) if (f.px[i + 3]) { const k = (f.px[i] >> 2 << 16) | (f.px[i + 1] >> 2 << 8) | (f.px[i + 2] >> 2); m.set(k, (m.get(k) || 0) + 1); } }); const P = [...m].map(([k, n]) => [(k >> 16 & 63) * 4 + 2, (k >> 8 & 63) * 4 + 2, (k & 63) * 4 + 2, n]), d = (a, b) => (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2;
  const C = [[0, 0, 0], [255, 255, 255]]; while (C.length < K) { let b = [0]; for (const p of P) { const v = Math.min(...C.map((c) => d(p, c))) * Math.sqrt(p[3]); if (v > b[0]) b = [v, p]; } C.push(b[1].slice(0, 3)); }
  for (let t = 0; t < 12; t++) { const s = C.map(() => [0, 0, 0, 0]); for (const p of P) { let b = 0; C.forEach((c, i) => { if (d(p, c) < d(p, C[b])) b = i; }); for (let i = 0; i < 3; i++) s[b][i] += p[i] * p[3]; s[b][3] += p[3]; } s.forEach((v, i) => { if (i > 1 && v[3]) C[i] = v.slice(0, 3).map((q) => Math.round(q / v[3])); }); } return C; }
const pinta = (f, C) => { for (let i = 0; i < f.px.length; i += 4) if (f.px[i + 3]) { let b = C[0], e = 1e9; for (const c of C) { const q = (c[0] - f.px[i]) ** 2 + (c[1] - f.px[i + 1]) ** 2 + (c[2] - f.px[i + 2]) ** 2; if (q < e) { e = q; b = c; } } f.px.set([...b, 255], i); } };
function encaja(ref, f, dama) { let best = [1e12]; for (let dy = -10; dy <= 10; dy++) for (let dx = -10; dx <= 10; dx++) { let s = 0; for (let y = 0; y < ref.h; y++) for (let x = dama[0]; x < dama[1]; x++) { const A = op(ref, x, y), B = op(f, x - dx, y - dy); if (A !== B) s += 300; else if (A) s += Math.abs(lum(ref, x, y) - lum(f, x - dx, y - dy)); } if (s < best[0]) best = [s, dx, dy]; } return best.slice(1); }
function monta(nombre, poses, dama, orden) {
  const C = paleta(poses, 30); poses.forEach((p) => pinta(p, C)); const ref = poses[0]; let des = poses.map((p) => encaja(ref, p, dama)); console.log(nombre, poses.map((p, i) => `${p.w}x${p.h}@${des[i]}`).join("  "));
  const x0 = Math.min(...des.map((d) => d[0])), x1 = Math.max(...poses.map((p, i) => p.w + des[i][0])), y1 = Math.max(...poses.map((p, i) => p.h + des[i][1])), y0 = Math.min(...des.map((d) => d[1])); if (x1 - x0 > LADO || y1 - y0 + 4 > LADO) throw new Error("no cabe");
  const lado = nombre.slice(5), cw = x1 - x0, ch = y1 - y0;
  poses = poses.map((p, i) => { const o = nueva(cw, ch); for (let y = 0; y < p.h; y++) for (let x = 0; x < p.w; x++) { const k = (y * p.w + x) * 4; if (p.px[k + 3]) o.px.set(p.px.subarray(k, k + 4), ((y + des[i][1] - y0) * cw + x + des[i][0] - x0) * 4); } return o; });
  const cuerpo = (x, y) => { const b = ch - 1 - y; return lado === "espaldas" ? (x <= 21 && b >= 0 && b <= (x >= 18 ? 33 : 37)) || (x <= 27 && b <= 18) : (x >= cw - 25 && b <= 38) || (x >= cw - 34 && b <= 19); };
  poses.slice(1).forEach((p) => { for (let y = 0; y < ch; y++) for (let x = 0; x < cw; x++) if (cuerpo(x, y)) { const k = (y * cw + x) * 4; p.px.set(poses[0].px.subarray(k, k + 4), k); } });
  des = poses.map(() => [0, 0]);
  const bajas = poses.map((p) => cabecea(p, nombre.slice(5)));
  const X = Math.round((LADO - (x1 - x0)) / 2) * 1, Y = LADO - 3 - ch, t = nueva(LADO * N, LADO);
  for (let n = 0; n < N; n++) { const p = (n % 24 >= 6 && n % 24 < 18 ? bajas : poses)[orden[n]], [dx, dy] = des[orden[n]]; for (let y = 0; y < p.h; y++) for (let x = 0; x < p.w; x++) { const k = (y * p.w + x) * 4; if (p.px[k + 3]) t.px.set(p.px.subarray(k, k + 4), ((Y + dy + y) * t.w + n * LADO + X + dx + x) * 4); } }
  escribir(`${SAL}${nombre}_tira_96x48.png`, t);
  const L = nombre.includes("frente") ? 192 : 192, fj = nueva(L, L); for (let y = 0; y < L; y++) for (let x = 0; x < L; x++) { const k = ((y >> 1) * t.w + (x >> 1)) * 4; fj.px.set(t.px.subarray(k, k + 4), (y * L + x) * 4); } escribir(`${SAL}${nombre}_fijo_192.png`, fj);
  const S = 5, lam = nueva(poses.length * 96 * S, 96 * S); for (let i = 0; i < lam.px.length; i += 4) lam.px.set([90, 140, 90, 255], i); poses.forEach((p, i) => { for (let y = 0; y < p.h * S; y++) for (let x = 0; x < p.w * S; x++) { const k = ((y / S | 0) * p.w + (x / S | 0)) * 4; if (p.px[k + 3]) lam.px.set(p.px.subarray(k, k + 4), ((y + (Y + des[i][1]) * S) * lam.w + (i * 96 + X + des[i][0]) * S + x) * 4); } }); escribir(`lam_${nombre}.png`, lam);
}
// the open pose with its own upper jaw lowered by whole pixels, column by column from the hinge: same teeth in every pose
function bisagra(f, lado, k) {
  const fr = lado === "frente", tramos = fr ? [[22, 27], [27, 27], [32, 21], [35, 25], [38, 21], [41, 19], [44, 18]] : [[32, 8], [38, 10], [43, 15], [49, 16], [51, 18], [99, 29]];
  const lim = (x) => (fr && x > 44) || (!fr && x < 26) ? -1 : tramos.find(([c]) => x <= c)[1], baja = (x) => Math.round(fr ? k * (45 - x) / 45 : k * (x - 25) / 50);
  const o = nueva(f.w, f.h), pon = (x, y, d) => { const a = (y * f.w + x) * 4; if (y + d < f.h) o.px.set(f.px.subarray(a, a + 4), ((y + d) * f.w + x) * 4); };
  const morado = (x, y) => { const a = (y * f.w + x) * 4; return f.px[a + 2] - f.px[a + 1] > 50; }, capa = (ok, mov) => { for (let y = 0; y < f.h; y++) for (let x = 0; x < f.w; x++) if (op(f, x, y) && ok(x, y)) pon(x, y, mov ? baja(x) : 0); };
  const arriba = (x, y) => y <= lim(x), paladar = (x, y) => !fr && arriba(x, y) && y > 14 && morado(x, y);
  capa(paladar, true); capa((x, y) => !arriba(x, y), false); capa((x, y) => arriba(x, y) && !paladar(x, y), true); return o; }
// background seen between the cage bars (the approved design has it transparent)
function barrotes(f, [x0, x1, y0, y1]) { let n = 0; comps(f, (x, y) => op(f, x, y) && x >= x0 && x <= x1 && y >= y0 && y <= y1 && lum(f, x, y) > 600, true).forEach((c) => { if (c.some(([x, y]) => lum(f, x, y) >= 690)) { borra(f, c); n += c.length; } }); console.log("barrotes", n, "px"); return f; }
const t = todas(), rep = (...p) => p.flatMap(([v, n]) => Array(n).fill(v));
const fc = barrotes(limpia(t.frente[3], "frente"), [12, 29, 11, 29]), fa = barrotes(limpia(t.frente[2], "frente"), [15, 31, 4, 18]), ec = barrotes(limpia(t.espaldas[0], "espaldas"), [40, 56, 8, 23]), ea = barrotes(limpia(t.espaldas[4], "espaldas"), [42, 59, 4, 13]);
// back view: teeth the sheet left hollow or without outline
const toca = (f, l) => l.forEach(([x, y, c]) => f.px.set([...{ n: [0, 0, 0], b: [255, 255, 255], g: [225, 222, 230], m: [120, 60, 204] }[c], 255], (y * f.w + x) * 4));
const quita = (f, l) => borra(f, l); // background specks around the arms
quita(ec, [[25, 30], [10, 32], [5, 34], [26, 35]]); quita(fc, [[48, 33]]);
// back view: the purple ends on a curve from the second upper tooth to the lower jaw, nothing hangs outside the mouth
function boca(f, k) { const y0 = 17 + Math.round(k * 39 / 50), y1 = 34;
  for (let y = 14; y <= y1; y++) { const t = Math.max(0, (y - y0) / (y1 - y0)), lim = 64 - 7 * t - 12 * t * (1 - t);
    for (let x = 43; x < f.w; x++) { const a = (y * f.w + x) * 4; if (op(f, x, y)) { if (x > lim && f.px[a + 2] - f.px[a + 1] > 35) f.px[a + 3] = 0; } else if (x <= lim && y > y0) f.px.set([112, 52, 204, 255], a); } }
  for (let y = 18; y < f.h; y++) for (let x = 46; x < f.w; x++) { const a = (y * f.w + x) * 4; if (!op(f, x, y) || f.px[a + 2] - f.px[a + 1] <= 35) continue;
    if (y > y1 && x > 61) f.px[a + 3] = 0; else if (x > 49 && y > y0) f.px.set([112, 52, 204, 255], a); }
  return f; }
toca(ec, [[66, 34, "n"], [65, 35, "n"]]);
toca(ea, [[57, 31, "n"], [56, 31, "b"], [56, 32, "b"], [56, 33, "g"], [53, 32, "m"], [47, 24, "n"], [48, 25, "n"], [49, 26, "n"], [50, 26, "n"]]);
monta("base_frente", [fc, bisagra(fa, "frente", 13), bisagra(fa, "frente", 6), fa], [50, 78], rep([0, 22], [1, 2], [2, 2], [3, 8], [2, 2], [1, 3], [0, 9]));
monta("base_espaldas", [ec, boca(bisagra(ea, "espaldas", 11), 11), boca(bisagra(ea, "espaldas", 5), 5), boca(bisagra(ea, "espaldas", 0), 0)], [0, 22], rep([0, 22], [1, 2], [2, 2], [3, 8], [2, 2], [1, 3], [0, 9]));
