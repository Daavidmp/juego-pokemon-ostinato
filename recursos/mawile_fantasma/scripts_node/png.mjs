import { readFileSync, writeFileSync } from "node:fs";
import { inflateSync, deflateSync, crc32 } from "node:zlib";
export function leer(p) {
  const b = readFileSync(p); let o = 8, w, h, ct, bd, pal, trns; const id = [];
  while (o < b.length) { const n = b.readUInt32BE(o), t = b.toString("latin1", o + 4, o + 8), d = b.subarray(o + 8, o + 8 + n);
    if (t === "IHDR") { w = d.readUInt32BE(0); h = d.readUInt32BE(4); bd = d[8]; ct = d[9]; if (d[12]) throw new Error("entrelazado"); }
    if (t === "PLTE") pal = d; if (t === "tRNS") trns = d; if (t === "IDAT") id.push(d); o += 12 + n; }
  const r = inflateSync(Buffer.concat(id)), ch = { 0: 1, 2: 3, 3: 1, 4: 2, 6: 4 }[ct], bpp = Math.max(1, ch * bd >> 3), st = Math.ceil(w * ch * bd / 8);
  const raw = Buffer.alloc(st * h); let q = 0;
  for (let y = 0; y < h; y++) { const f = r[q++]; for (let x = 0; x < st; x++) { const i = y * st + x, A = x >= bpp ? raw[i - bpp] : 0, B = y ? raw[i - st] : 0, C = x >= bpp && y ? raw[i - st - bpp] : 0; let v = r[q++];
    if (f === 1) v += A; else if (f === 2) v += B; else if (f === 3) v += (A + B) >> 1; else if (f === 4) { const p = A + B - C, a = Math.abs(p - A), bb = Math.abs(p - B), c = Math.abs(p - C); v += a <= bb && a <= c ? A : bb <= c ? B : C; } raw[i] = v; } }
  const px = new Uint8Array(w * h * 4);
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const j = (y * w + x) * 4;
    if (ct === 3) { const s = raw[y * st + (x * bd >> 3)], k = (s >> (8 - bd - (x * bd % 8))) & ((1 << bd) - 1); px[j] = pal[k * 3]; px[j + 1] = pal[k * 3 + 1]; px[j + 2] = pal[k * 3 + 2]; px[j + 3] = trns && k < trns.length ? trns[k] : 255; }
    else { const i = y * st + x * ch; px[j] = raw[i]; px[j + 1] = raw[i + (ch > 2 ? 1 : 0)]; px[j + 2] = raw[i + (ch > 2 ? 2 : 0)]; px[j + 3] = ch === 4 ? raw[i + 3] : 255; } }
  return { w, h, px };
}
export function escribir(p, { w, h, px }) {
  const raw = Buffer.alloc((w * 4 + 1) * h); for (let y = 0; y < h; y++) Buffer.from(px.buffer, px.byteOffset + y * w * 4, w * 4).copy(raw, y * (w * 4 + 1) + 1);
  const ck = (t, d) => { const c = Buffer.alloc(12 + d.length); c.writeUInt32BE(d.length, 0); c.write(t, 4, "latin1"); d.copy(c, 8); c.writeUInt32BE(crc32(c.subarray(4, 8 + d.length)), 8 + d.length); return c; };
  const ih = Buffer.alloc(13); ih.writeUInt32BE(w, 0); ih.writeUInt32BE(h, 4); ih[8] = 8; ih[9] = 6;
  writeFileSync(p, Buffer.concat([Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]), ck("IHDR", ih), ck("IDAT", deflateSync(raw, { level: 9 })), ck("IEND", Buffer.alloc(0))]));
}
export const nueva = (w, h) => ({ w, h, px: new Uint8Array(w * h * 4) });
