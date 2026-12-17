import { readFileSync, writeFileSync } from "node:fs";
import { leer } from "./png.mjs";
const J = "C:/Users/ASUS/Music/Pokemon Ostinato/Pokémon Ostinato/", T = "C:/Users/ASUS/Downloads/Mawile fantasma/tiras/nuevas/", UI = J + "Graphics/UI/Ostinato/Combate/", A = J + "Graphics/Pokemon/Animados/";
const u = (p, m = "image/png") => `data:${m};base64,${readFileSync(p).toString("base64")}`;
const tira = (p, ms) => { const t = leer(p), L = t.h; let vacio = 0; fila: for (let y = L - 1; y >= 0; y--) { for (let x = 0; x < L; x++) if (t.px[(y * t.w + x) * 4 + 3]) break fila; vacio++; } return { src: u(p), lado: L, n: t.w / L, vacio, ms }; };
const S = { mf: tira(T + "base_frente_tira_96x48.png", 60), me: tira(T + "base_espaldas_tira_96x48.png", 60), kf: tira(A + "Front/MUDKIP.png", 60), ke: tira(A + "Back/MUDKIP.png", 60), gf: tira(T + "mega_frente_tira_128x48.png", 60), ge: tira(T + "mega_espaldas_tira_96x48.png", 60) };
const f = (n) => `@font-face{font-family:${n};src:url(${u(J + "Fonts/" + n + ".ttf", "font/ttf")})}`;
writeFileSync("C:/Users/ASUS/Downloads/Mawile fantasma/ver_en_combate.html", `<!doctype html><html lang="es"><meta charset="utf-8"><title>Mawile fantasma en combate</title><style>${["OstEtiqueta", "OstNombre", "OstTexto"].map(f).join("")}
body{margin:0;background:#000;overflow:hidden}canvas{display:block;position:absolute;inset:0;margin:auto;max-width:100vw;max-height:100vh}
nav{position:fixed;left:16px;top:16px;display:flex;gap:8px}button{font:20px OstEtiqueta;min-height:44px;padding:8px 16px;border:2px solid #fff;border-radius:8px;background:#141a2e;color:#fff;cursor:pointer}button[aria-pressed=true]{background:#fff;color:#141a2e}</style>
<canvas id="c" width="1920" height="1080"></canvas><nav><button id="b0" aria-pressed="true">De frente (rival)</button><button id="b1" aria-pressed="false">De espaldas (tuya)</button><button id="b2" aria-pressed="false">Mega</button></nav><script>
const S=${JSON.stringify(S)},U={bg:"${u(J + "Graphics/Battlebacks/tunel_bg.png")}",fr:"${u(UI + "ficha_rival.png")}",fp:"${u(UI + "ficha_propia.png")}",ba:"${u(UI + "banda_mensaje.png")}"},I={};
let vista=location.hash.includes("espaldas")?1:0,mega=location.hash.includes("mega");const g=document.getElementById("c").getContext("2d");
const carga=(k,src)=>new Promise(r=>{const i=new Image;i.onload=r;i.onerror=r;i.src=src;I[k]=i});
function pkmn(k,cx,suelo,z,t){const s=S[k],i=Math.floor(t/s.ms)%s.n,l=s.lado*z;g.drawImage(I[k],i*s.lado,0,s.lado,s.lado,Math.round(cx-l/2),Math.round(suelo-l+s.vacio*z),l,l)}
function dibuja(t){g.imageSmoothingEnabled=false;g.drawImage(I.bg,0,0,1920,1080);
g.fillStyle="rgba(0,0,0,.35)";g.beginPath();g.ellipse(1010,576,vista?100:mega?230:150,16,0,0,7);g.fill();
pkmn(vista?"kf":mega?"gf":"mf",1010,586,4,t);pkmn(vista?mega?"ge":"me":"ke",760,1080,6,t);
g.drawImage(I.fr,1403,18);
g.fillStyle="#232323";g.font="34px OstNombre";g.fillText(vista?"Mudkip":mega?"Mega-Mawile":"Mawile",1478,62);
if(t-t0>3000)return;g.drawImage(I.ba,0,936);g.fillStyle="#fff";g.font="46px OstEtiqueta";g.fillText(vista?"¡Adelante, Mawile!":"¡Un Mawile salvaje te corta el paso!",560,1022)}
let t0=0;function pon(v){vista=v;t0=performance.now();b0.setAttribute("aria-pressed",!v);b1.setAttribute("aria-pressed",!!v)}b0.onclick=()=>pon(0);b1.onclick=()=>pon(1);b2.onclick=()=>{mega=!mega;b2.setAttribute("aria-pressed",mega)};b2.setAttribute("aria-pressed",mega);pon(vista);
Promise.all([...Object.entries(S).map(([k,s])=>carga(k,s.src)),...Object.entries(U).map(([k,s])=>carga(k,s)),...["OstEtiqueta","OstNombre"].map(n=>document.fonts.load("40px "+n))]).then(()=>{const fijo=new URLSearchParams(location.search).get("t");if(fijo!==null)return dibuja(+fijo);const b=t=>{dibuja(t);requestAnimationFrame(b)};requestAnimationFrame(b)});
</script></html>`);
console.log(Object.entries(S).map(([k, s]) => `${k} ${s.lado}x${s.n} vacío ${s.vacio}`).join(" | "));
