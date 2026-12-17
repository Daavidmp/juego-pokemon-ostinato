import { leer } from "./png.mjs";
const D = "C:/Users/ASUS/Downloads/Mawile fantasma/";
export function figuras(im, cols, rows) { // bbox of non-white pixels in each cell of the sheet
  const r = []; for (let j = 0; j < rows; j++) for (let i = 0; i < cols; i++) { const x0 = Math.round(i * im.w / cols), x1 = Math.round((i + 1) * im.w / cols), y0 = Math.round(j * im.h / rows), y1 = Math.round((j + 1) * im.h / rows);
    const cx = new Map(), cy = new Map(); for (let y = y0; y < y1; y++) for (let x = x0; x < x1; x++) { const k = (y * im.w + x) * 4; if (im.px[k] + im.px[k + 1] + im.px[k + 2] < 600) { cx.set(x, (cx.get(x) || 0) + 1); cy.set(y, (cy.get(y) || 0) + 1); } }
    const f = (m) => { const a = [...m].filter(([, n]) => n > 1).map(([v]) => v); return [Math.min(...a), Math.max(...a)]; }; const X = f(cx), Y = f(cy); r.push({ x: X[0], y: Y[0], w: X[1] - X[0] + 1, h: Y[1] - Y[0] + 1 }); } return r; }
export function periodo(im, b) { // strongest grid period, from the edge profile's Fourier magnitude
  const L = (x, y) => { const k = (y * im.w + x) * 4; return im.px[k] + im.px[k + 1] + im.px[k + 2]; };
  const ex = [], ey = []; for (let x = b.x; x < b.x + b.w; x++) { let s = 0; for (let y = b.y; y < b.y + b.h; y++) s += Math.abs(L(x, y) - L(x - 1, y)); ex.push(s); }
  for (let y = b.y; y < b.y + b.h; y++) { let s = 0; for (let x = b.x; x < b.x + b.w; x++) s += Math.abs(L(x, y) - L(x, y - 1)); ey.push(s); }
  const mag = (e, P) => { const m = e.reduce((a, v) => a + v, 0) / e.length; let c = 0, s = 0, n = 0; e.forEach((v, i) => { c += (v - m) * Math.cos(2 * Math.PI * i / P); s += (v - m) * Math.sin(2 * Math.PI * i / P); n += Math.abs(v - m); }); return Math.hypot(c, s) / n; };
  const r = []; for (let P = 3; P <= 18; P += 0.01) r.push([P, mag(ex, P) + mag(ey, P)]); r.sort((a, z) => z[1] - a[1]); const out = []; for (const v of r) { if (!out.some((o) => Math.abs(o[0] - v[0]) < 0.35)) out.push(v); if (out.length === 3) break; } return out.map(([P, m]) => `${P.toFixed(2)}(${m.toFixed(2)})`).join(" ");
}
if (process.argv[1].endsWith("medir.mjs")) for (const [f, c, r] of [["hojas_firefly/base_espaldas_8_frames.png", 4, 2], ["hojas_firefly/base_frente_8_frames.png", 4, 2], ["hojas_firefly/base_frente_poses_1.png", 2, 2], ["hojas_firefly/base_frente_poses_2.png", 2, 2], ["disenos/base_v2_espaldas_firefly.png", 1, 1]]) { const im = leer(D + f); console.log(f); figuras(im, c, r).forEach((b, i) => console.log(" ", i, JSON.stringify(b), periodo(im, b))); }
if (process.argv[1].endsWith("medir.mjs")) { const t = leer(D + "tiras/base_frente_tira_96x16.png"); const o = []; for (let i = 0; i < 16; i++) { let a = 99, b = -1, c = 99, d = -1; for (let y = 0; y < 96; y++) for (let x = 0; x < 96; x++) if (t.px[(y * t.w + i * 96 + x) * 4 + 3]) { a = Math.min(a, x); b = Math.max(b, x); c = Math.min(c, y); d = Math.max(d, y); } o.push(`${b - a + 1}x${d - c + 1}`); } console.log("tira frente:", o.join(" ")); }
