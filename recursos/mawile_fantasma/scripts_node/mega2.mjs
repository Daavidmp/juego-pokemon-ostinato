import { leer, escribir, nueva } from "./png.mjs"; import { nativo } from "./sacar.mjs";
const D = "C:/Users/ASUS/Downloads/Mawile fantasma/";
const b = nativo(leer(D + "hojas_firefly/mega_espaldas_firefly.png"), { x: 61, y: 102, w: 923, h: 841 }, 10.24), f = nativo(leer(D + "disenos/mega_diseno_aprobado.png"), { x: 270, y: 60, w: 1070, h: 693 }, 8.99);

export function recorte(im, x0, y0, w, h, S, sal) { const o = nueva(w * S, h * S); for (let y = 0; y < o.h; y++) for (let x = 0; x < o.w; x++) { const X = x0 + (x / S | 0), Y = y0 + (y / S | 0), k = (Y * im.w + X) * 4; const en = X < im.w && Y < im.h; let c = en && im.px[k + 3] ? [...im.px.subarray(k, k + 3), 255] : [255, 120, 0, 255]; if (x % S === 0 && X % 5 === 0) c = X % 10 ? [0, 120, 0, 255] : [0, 255, 0, 255]; if (y % S === 0 && Y % 5 === 0) c = Y % 10 ? [0, 120, 0, 255] : [0, 255, 0, 255]; o.px.set(c, (y * o.w + x) * 4); } escribir(sal, o); }

