import { leer, escribir, nueva } from "./png.mjs";
const esp = leer("C:/Users/ASUS/Downloads/A single vertical legendary swor 744890 Dfd (1).png");
const pk = leer("C:/Users/ASUS/Downloads/Clean white line art on a plain  423235 P0x.png");
const lum=(im,x,y)=>{const i=(y*im.w+x)*4;return (im.px[i]+im.px[i+1]+im.px[i+2])/3;};
function caja(im,x0,y0,x1,y1){let a=1e9,b=1e9,c=-1,d=-1;for(let y=y0;y<y1;y++)for(let x=x0;x<x1;x++)if(lum(im,x,y)>90){if(x<a)a=x;if(y<b)b=y;if(x>c)c=x;if(y>d)d=y;}return [a,b,c+1,d+1];}
const W=868,H=1288;
function escalar(im,[x0,y0,x1,y1],ancho){const s=ancho/(x1-x0),w=Math.round((x1-x0)*s),h=Math.round((y1-y0)*s),b=new Float32Array(w*h);
  for(let y=0;y<h;y++)for(let x=0;x<w;x++){let t=0,n=0;for(let yy=Math.floor(y0+y/s);yy<Math.ceil(y0+(y+1)/s);yy++)for(let xx=Math.floor(x0+x/s);xx<Math.ceil(x0+(x+1)/s);xx++){if(xx>=im.w||yy>=im.h)continue;t+=lum(im,xx,yy);n++;}b[y*w+x]=n?t/n:0;}return {w,h,b};}
function engordar({w,h,b},R){const o=new Float32Array(w*h);for(let y=0;y<h;y++)for(let x=0;x<w;x++){let m=0;for(let dy=-R;dy<=R;dy++)for(let dx=-R;dx<=R;dx++){if(dx*dx+dy*dy>R*R+1)continue;const X=x+dx,Y=y+dy;if(X<0||Y<0||X>=w||Y>=h)continue;if(b[Y*w+X]>m)m=b[Y*w+X];}o[y*w+x]=m;}return {w,h,b:o};}
// silueta: todo lo que no se alcanza desde el borde sin cruzar linea
function silueta({w,h,b}){const P=2,ww=w+2*P,hh=h+2*P,fuera=new Uint8Array(ww*hh),q=[0];fuera[0]=1;const lin=(x,y)=>{x-=P;y-=P;return x>=0&&y>=0&&x<w&&y<h&&b[y*w+x]>60;};
  while(q.length){const k=q.pop(),x=k%ww,y=(k/ww)|0;for(const[dx,dy]of[[1,0],[-1,0],[0,1],[0,-1]]){const X=x+dx,Y=y+dy;if(X<0||Y<0||X>=ww||Y>=hh)continue;const n=Y*ww+X;if(fuera[n]||lin(X,Y))continue;fuera[n]=1;q.push(n);}}
  const m=new Uint8Array(w*h);for(let y=0;y<h;y++)for(let x=0;x<w;x++)m[y*w+x]=fuera[(y+P)*ww+x+P]?0:1;return m;}
const capa=new Float32Array(W*H), tapa=new Uint8Array(W*H);
const cEsp=caja(esp,450,0,930,768);
const ae=Math.round((cEsp[2]-cEsp[0])*1230/(cEsp[3]-cEsp[1])), E=escalar(esp,cEsp,ae), ex=Math.round((W-ae)/2), ey=28;
const espada=new Float32Array(W*H);for(let y=0;y<E.h;y++)for(let x=0;x<E.w;x++){const X=ex+x,Y=ey+y;if(X<W&&Y<H)espada[Y*W+X]=E.b[y*E.w+x];}
const poks=[[caja(pk,60,10,560,420),0,380,430],[caja(pk,880,10,1340,420),438,500,430],[caja(pk,100,420,540,740),0,830,430],[caja(pk,870,400,1320,740),448,915,420]];
for(const[c,dx,dy,an]of poks){const L=engordar(escalar(pk,c,an),2),m=silueta(L);
  for(let y=0;y<L.h;y++)for(let x=0;x<L.w;x++){const X=dx+x,Y=dy+y;if(X<0||Y<0||X>=W||Y>=H)continue;capa[Y*W+X]=Math.max(capa[Y*W+X],L.b[y*L.w+x]);if(m[y*L.w+x])tapa[Y*W+X]=1;}}
// margen alrededor de la silueta para que la espada no toque al pokemon
const M=10,tapa2=new Uint8Array(W*H);for(let y=0;y<H;y++)for(let x=0;x<W;x++){if(!tapa[y*W+x])continue;for(let dy=-M;dy<=M;dy++)for(let dx=-M;dx<=M;dx++){if(dx*dx+dy*dy>M*M)continue;const X=x+dx,Y=y+dy;if(X>=0&&Y>=0&&X<W&&Y<H)tapa2[Y*W+X]=1;}}
const out=new Float32Array(W*H);for(let k=0;k<W*H;k++)out[k]=Math.max(capa[k],tapa2[k]?0:espada[k]);
const o=nueva(W,H);for(let k=0;k<W*H;k++){o.px[k*4]=127;o.px[k*4+1]=219;o.px[k*4+2]=255;o.px[k*4+3]=Math.max(0,Math.min(255,(out[k]-25)*1.3));}
escribir("C:/Users/ASUS/Music/Pokemon Ostinato/locke-y/espada/assets/grabado-vidas.png",o);
const v=nueva(W,H);for(let k=0;k<W*H;k++){const a=o.px[k*4+3]/255*0.35,bg=[10,19,48],c=[127,219,255];for(let j=0;j<3;j++)v.px[k*4+j]=Math.round(c[j]*a+bg[j]*(1-a));v.px[k*4+3]=255;}
escribir("vista_grabado.png",v);
