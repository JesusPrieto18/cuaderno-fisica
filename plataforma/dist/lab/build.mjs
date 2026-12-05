import {writeFileSync} from 'node:fs';
import * as k from '/home/sondeluz/.agents/skills/anatomy/kit/iso-kit.mjs';
import {kitScript} from '/home/sondeluz/.agents/skills/anatomy/scripts/inline-kit.mjs';
// Figure inventory: 4 feet + 4 pads, base, inset, 4 base screws; tank floor,
// 2 opaque walls, 2 sight panes, 4 uprights, 8 rim bars, 16 frame screws;
// 2 guide mounts, guide, ruler, 2 stops, carriage, probe body, tip, 2 seals;
// gauge foot, post, bracket, case, bezel, face, hub, crown, signal conduit.
// World z=30 is h=10 m; z=230 is h=0 m. Representation is not to scale.
const P=k.fitProjection([...k.boxCorners({x:-130,y:-85,w:330,d:210,r:8},-20,285)],900,650,{pad:45,azimuth:42,elevation:28});
const at=p=>k.iso(p,P), path=ps=>k.pathOf(ps.map(at),true);
const S=(x,y,w,d,z,h,tone='mid')=>k.solidSvg(k.slabOf({x,y,w,d,r:1.5},z,h,P,4,.6),{tone});
const L=(a,b,color='#68645e',width=.8)=>`<path d="${k.segment(a,b,P)}" fill="none" stroke="${color}" stroke-width="${width}"/>`;
const face=(ps,fill,opacity=1)=>`<path d="${path(ps)}" fill="${fill}" fill-opacity="${opacity}" stroke="#89867f" stroke-width=".8"/>`;
const screw=(x,y,z)=>k.solidSvg(k.cylinder(x,y,2,z,.8,P,12),{tone:'hi'})+L([x-1,y,z+1],[x+1,y,z+1]);
let a='';
for(const x of [-115,175])for(const y of [-70,105])a+=S(x,y,16,16,-20,5,'lo')+S(x+3,y+3,10,10,-15,7);
a+=S(-130,-85,330,210,-8,8,'lo')+k.lineSvg(k.planOutline({x:-123,y:-78,w:316,d:196,r:5},.1,P),{tone:'faint'});
for(const x of [-118,188])for(const y of [-73,113])a+=screw(x,y,0);
// Rear structural shell and floor.
a+=S(-105,-55,170,135,0,17)+S(-100,-50,160,125,17,7,'hi');
a+=S(-105,-55,170,5,24,221)+S(-105,-50,5,125,24,221);
for(const [x,y] of [[-108,-58],[62,-58]])a+=S(x,y,7,139,245,5);
a+=S(-105,-55,170,5,250,4);
// Liquid: opaque back and bottom, translucent front; no back-edge wireframe.
a+=face([[-99,-49,30],[59,-49,30],[59,79,30],[-99,79,30]],'#d0d2cc');
a+=face([[-99,-49,230],[59,-49,230],[59,79,230],[-99,79,230]],'#dce0d9');
a+=face([[59,-49,30],[59,79,30],[59,79,230],[59,-49,230]],'#c5cbc4',.65);
// Rear guide with physical mounts, ruled strip and end stops.
a+=S(8,61,24,14,24,8)+S(8,61,24,14,253,8)+S(17,65,5,6,32,221,'hi');
a+=S(30,66,13,3,30,200,'hi');
for(let i=0;i<=50;i++)a+=L([43,70,230-i*4],[i%5?39:33,70,230-i*4],'#625d57',i%5?.55:1);
a+=S(13,62,13,12,28,4)+S(13,62,13,12,249,4);
let probe=S(10,60,20,15,225,10)+S(12,69,16,9,223,12,'hi')+S(15,71,10,7,228,4)+S(17,73,6,5,229,2);
probe+=face([[15,78,226],[25,78,226],[25,78,234],[15,78,234]],'#7e2836');
a+=`<g id="probe">${probe}</g>`;
// A straight telescoping electrical conduit, enclosed in the guide, terminates on carriage.
a+=`<path id="signal" d="${k.segment([20,68,255],[20,68,230],P)}" fill="none" stroke="#484640" stroke-width="2"/>`;
a+=face([[-99,79,30],[59,79,30],[59,79,230],[-99,79,230]],'#d8ded5',.26);
// Front glass, rails and retainers painted after the interior.
a+=face([[-100,81,24],[60,81,24],[60,81,245],[-100,81,245]],'#ffffff',.08);
for(const x of [-105,60])a+=S(x,78,5,7,24,221);
a+=S(-105,78,170,7,24,6)+S(-105,78,170,7,245,9);
for(const z of [39,98,171,235])for(const x of [-102,63]){
 const q=at([x,86,z]);a+=`<circle cx="${q[0]}" cy="${q[1]}" r="2" fill="#e9e6df" stroke="#777168" stroke-width=".6"/><circle cx="${q[0]}" cy="${q[1]}" r=".6" fill="#494640"/>`;
}
for(const x of [-90,48])for(const y of [-52,81])a+=screw(x,y,254);
// Gauge on the right of the tank; face lies in the horizontal world plane.
a+=S(105,-10,65,65,0,7)+S(131,16,13,13,7,142)+S(114,0,47,45,149,7);
for(const x of [112,162])for(const y of [-3,48])a+=screw(x,y,7);
a+=k.solidSvg(k.cylinder(138,22,43,156,13,P,80,1),{tone:'mid'});
a+=k.solidSvg(k.cylinder(138,22,39,169,2,P,80),{tone:'hi'});
a+=k.lineSvg(k.knurl(138,22,43,162,169,80,P),{tone:'lo'});
a+=k.lineSvg(k.ring(138,22,34,171,P,80),{tone:'mid'});
a+=k.lineSvg(k.ring(138,22,28,171,P,80),{tone:'faint'});
const ticks=k.radialTicks(138,22,34,60,10,171,[3,6],P,-Math.PI*.75,Math.PI*1.5);
a+=k.lineSvg(ticks.minor,{tone:'lo'})+k.lineSvg(ticks.major,{tone:'mid'});
a+=`<path id="needle" fill="none" stroke="#7e2836" stroke-width="2.8" stroke-linecap="round"/>`;
a+=k.solidSvg(k.cylinder(138,22,3,171,1,P,24),{tone:'mid'});
a+=S(178,18,7,9,158,6);
const svg=k.figureSvg({width:900,height:650,label:'Depósito abierto con visor transparente, regla de profundidad y sonda burdeos deslizante. A la derecha, manómetro de presión relativa con escala fija de 0 a 1500 kPa.',body:[a]});
const css=`*{box-sizing:border-box}html{color-scheme:light}body{margin:0;background:#f8f7f4;color:#242424;font:18px/1.5 'Times New Roman',serif}a{color:#7e2836;text-underline-offset:4px}main{max-width:1360px;margin:auto;padding:32px 40px 64px}nav{position:sticky;top:0;z-index:10;background:#f8f7f4;padding-top:12px;border-bottom:1px solid #cec9c0;padding-bottom:20px;display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap;font:16px/1.5 Arial,sans-serif}h1{font-size:clamp(38px,5vw,66px);font-weight:400;line-height:1.05;margin:28px 0 16px}h2{font-size:25px;font-weight:400;margin:0 0 18px}p{margin:0 0 16px}.eyebrow,.small,button,label,select,input,output,.meta{font:16px/1.5 Arial,sans-serif}.eyebrow{color:#7e2836;margin-top:30px}.intro{max-width:700px;font-size:21px}.layout{display:grid;grid-template-columns:minmax(0,1.8fr) minmax(300px,1fr);gap:32px;margin-top:32px;align-items:start}figure{margin:0}.instrument{border:1px solid #bdb7ad;background:#fcfbf8;padding:18px 22px}.figtop,.figbottom{display:flex;justify-content:space-between;gap:16px;font:16px/1.5 Arial,sans-serif}.figbottom{border-top:1px solid #d7d1c9;padding-top:14px;flex-wrap:wrap}svg{display:block;width:100%;height:auto}.iso{--anatomy-paper:#fcfbf8;--anatomy-top:#efede7;--anatomy-shade-0:#9f9d95;--anatomy-shade-1:#b2b0a8;--anatomy-shade-2:#c8c5bd;--anatomy-shade-3:#dfdcd4;--anatomy-hi:#494640;--anatomy-mid:#757168;--anatomy-lo:#a29c91;--anatomy-faint:#bcb6ab;--anatomy-lit:#7e2836;--anatomy-dot:#242424}.iso-solid{opacity:1!important}figcaption{padding:18px 0;font-size:18px}.key{display:inline-block;width:10px;height:10px;background:#7e2836;margin-right:8px}.panel{border-top:3px solid #7e2836;padding-top:22px}label{display:block;font-weight:600;margin-bottom:9px}.control{margin-bottom:24px}.depthrow{display:flex;align-items:center;justify-content:space-between;gap:16px}.depthrow input{width:100px}input[type=range]{width:100%;height:40px;accent-color:#7e2836;margin:8px 0;cursor:pointer}input[type=number],select{border:1px solid #aaa297;background:#fffefa;padding:10px;color:#242424;border-radius:0;min-height:46px}select{width:100%}.ends{display:flex;justify-content:space-between;font:16px Arial,sans-serif;color:#5e5951}.reading{border-top:1px solid #c7c0b5;padding-top:18px}.reading strong{display:block;color:#7e2836;font-size:42px;font-weight:400;line-height:1.2;font-variant-numeric:tabular-nums}.reading .secondary{font-size:25px;color:#242424;margin-top:14px}.formula{padding:16px 0;border-top:1px solid #c7c0b5;margin-top:22px;font-size:24px}.symbol-list{padding-left:1.25em;margin:0 0 16px}.symbol-list li+li{margin-top:8px}.equation{overflow-x:auto}.katex-display{margin:.4em 0}#controls{scroll-margin-top:110px}.substitution{font-size:16px;overflow-wrap:anywhere}button{min-height:46px;padding:10px 16px;border:1px solid #7e2836;background:transparent;color:#7e2836;cursor:pointer}button:hover{background:#efe5e5}button:disabled{opacity:.55;cursor:default}.buttons{display:flex;flex-wrap:wrap;gap:10px;margin-top:22px}:focus-visible{outline:3px solid #7e2836;outline-offset:4px}.notes{display:grid;grid-template-columns:repeat(3,1fr);gap:36px;border-top:1px solid #bdb7ad;margin-top:30px;padding-top:28px}.notes h2{font-size:24px}.notes p{font-size:18px}.sr{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap}.skip{font:16px/1.5 Arial,sans-serif;position:absolute;left:12px;top:-100px}.skip:focus{top:12px;background:white;padding:12px;z-index:20}@media(max-width:950px){main{padding:24px}.layout{grid-template-columns:1fr 320px;gap:22px}.instrument{padding:16px 12px}.figtop{flex-wrap:wrap}}@media(max-width:740px){main{padding:20px}.layout,.notes{grid-template-columns:1fr}.layout{gap:24px}h1{font-size:42px}.figtop,.figbottom{font-size:16px}.notes{gap:14px}nav{flex-wrap:nowrap;overflow-x:auto;white-space:nowrap;gap:18px;padding:12px 0;scrollbar-width:thin}nav>*{flex-shrink:0}#controls{scroll-margin-top:80px}input,select,button{scroll-margin-top:80px}.reading strong{font-size:38px}}@media(prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important;scroll-behavior:auto!important}}`;
const live=`
const projection=${JSON.stringify(P)};
const $=id=>document.getElementById(id);
const fmt=(n,d=2)=>n.toLocaleString('es-VE',{minimumFractionDigits:d,maximumFractionDigits:d});
const constants=Object.freeze({p0:101325,g:9.80665});
function model(h,rho){return {h,rho,relative:rho*constants.g*h,absolute:constants.p0+rho*constants.g*h,z:230-20*h};}
let target=4,shown=4,rho=1000,frame=0,last=0,visible=true,touring=false,tourTime=0,timer;
const reduced=matchMedia('(prefers-reduced-motion: reduce)');
function draw(){const m=model(shown,rho);$('probe').setAttribute('transform',translateAlong(projection,[0,0,m.z-230]));$('signal').setAttribute('d',segment([20,68,255],[20,68,m.z+5],projection));const angle=-Math.PI*.75+(m.relative/1500000)*Math.PI*1.5;$('needle').setAttribute('d',lineOnTop([138-Math.sin(angle)*5,22+Math.cos(angle)*5],[138+Math.sin(angle)*29,22-Math.cos(angle)*29],172,projection));$('absolute').textContent=fmt(m.absolute/1000,3)+' kPa';$('relative').textContent=fmt(m.relative/1000,3)+' kPa';$('figure-reading').textContent='h = '+fmt(m.h)+' m';$('calculation').textContent='101 325 + '+fmt(rho,0)+' × 9,80665 × '+fmt(m.h)+' = '+fmt(m.absolute,2)+' Pa';$('instrument').dataset.depth=m.h;$('instrument').dataset.pressure=m.absolute;}
function announce(){clearTimeout(timer);timer=setTimeout(()=>{const m=model(target,rho);$('status').textContent=$('fluid').selectedOptions[0].textContent+'. Profundidad '+fmt(target)+' metros. Presión absoluta '+fmt(m.absolute/1000,3)+' kilopascales; manométrica '+fmt(m.relative/1000,3)+' kilopascales.';},700);}
function sync(){ $('depth').value=target;$('depth-number').value=target.toFixed(2);$('depth').setAttribute('aria-valuetext',fmt(target)+' metros bajo la superficie');}
function tick(now){frame=0;const dt=last?Math.min((now-last)/1000,1/30):1/60;last=now;if(touring){tourTime+=dt;target=5-5*Math.cos(tourTime*.5);sync();}shown=reduced.matches?target:shown+(target-shown)*(1-Math.exp(-dt/.13));if(Math.abs(shown-target)<.0001)shown=target;draw();if(visible&&!document.hidden&&(shown!==target||touring))frame=requestAnimationFrame(tick);}
function run(){if(reduced.matches||!visible||document.hidden){shown=target;draw();return;}if(!frame){last=0;frame=requestAnimationFrame(tick);}}
function stopTour(){touring=false;$('tour').textContent='Recorrer profundidades';$('tour').setAttribute('aria-pressed','false');}
function setDepth(v){if(!Number.isFinite(v))return;stopTour();target=Math.round(Math.max(0,Math.min(10,v))*100)/100;sync();run();announce();}
$('depth').addEventListener('input',e=>setDepth(+e.target.value));

$('depth-number').addEventListener('change',e=>{setDepth(Number.isFinite(e.target.valueAsNumber)?e.target.valueAsNumber:target);sync();});
$('fluid').addEventListener('change',e=>{stopTour();rho=+e.target.value;shown=target;draw();announce();});
$('reset').addEventListener('click',()=>{rho=1000;$('fluid').value='1000';setDepth(4);});
$('tour').addEventListener('click',()=>{if(touring){stopTour();target=Math.round(shown*100)/100;sync();run();announce();return;}if(reduced.matches)return;touring=true;tourTime=Math.acos(1-target/5)/.5;$('tour').textContent='Pausar recorrido';$('tour').setAttribute('aria-pressed','true');run();});
function motionPreference(){if(reduced.matches){stopTour();cancelAnimationFrame(frame);frame=0;shown=target;draw();}$('tour').disabled=reduced.matches;$('motion-note').hidden=!reduced.matches;}
reduced.addEventListener('change',motionPreference);
new IntersectionObserver(entries=>{visible=entries.at(-1).isIntersecting;if(!visible){cancelAnimationFrame(frame);frame=0;}else run();}).observe($('instrument'));
document.addEventListener('visibilitychange',()=>{if(document.hidden){cancelAnimationFrame(frame);frame=0;}else run();});
for(const id of ['depth','depth-number','fluid'])$(id).addEventListener('focus',()=>{stopTour();announce();});
sync();draw();motionPreference();
`;
const math=(tex,fallback)=>`<span data-tex="${tex.replaceAll('&','&amp;').replaceAll('"','&quot;').replaceAll('<','&lt;').replaceAll('>','&gt;')}">${fallback}</span>`;
const html=`<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="Explora cómo cambia la presión de un fluido con la profundidad y la densidad en un laboratorio interactivo."><title>Laboratorio de presión hidrostática · Física</title><style>${k.ISO_CSS}\n${css}</style></head><body><a href="#controls" class="skip">Saltar a los controles</a><main><nav aria-label="Navegación"><a href="index.html">Volver a Física</a><a href="termico.html">Laboratorio térmico</a><a href="referencia.html">Unidades y referencia</a><a href="formulario.html">Formulario</a><span>Laboratorio / Fluidos</span></nav><header><p class="eyebrow">Hidrostática</p><h1>El peso de estar debajo.</h1><p class="intro">Desciende una sonda en un depósito abierto. Observa cómo la profundidad y la densidad del líquido determinan la presión en ese punto.</p></header><div class="layout"><figure><div class="instrument iso" id="instrument"><div class="figtop"><span>Banco de presión hidrostática</span></div>${svg}<div class="figbottom"><span>Mueve la sonda con el control de profundidad.</span><span id="figure-reading">h = 4,00 m</span></div></div><figcaption><span class="key"></span>La sonda burdeos señala el punto de medida. La superficie permanece fija; cada división mayor de la regla representa ${math("1\\,\\mathrm{m}","1 m")}. El manómetro indica <strong>presión manométrica</strong>: escala fija de 0 a ${math("1\\,500\\,\\mathrm{kPa}","1 500 kPa")}, de izquierda a derecha, en sentido horario (${math("250\\,\\mathrm{kPa}","250 kPa")} por división mayor). Representación esquemática, no a escala.</figcaption></figure><section class="panel" id="controls" aria-labelledby="control-title"><h2 id="control-title">Configura el experimento</h2><div class="control"><div class="depthrow"><label for="depth">Profundidad ${math("h","h")} (${math("\\mathrm{m}","m")})</label><input id="depth-number" type="number" min="0" max="10" step="0.01" value="4" aria-label="Profundidad exacta en metros" aria-describedby="depth-help"></div><input id="depth" type="range" min="0" max="10" step="0.01" value="4" aria-describedby="depth-help"><div class="ends"><span>${math("0\\,\\mathrm{m}","0 m")} · superficie</span><span>${math("10\\,\\mathrm{m}","10 m")} · fondo</span></div><p class="small" id="depth-help" style="margin-top:12px">Usa las flechas para pasos de ${math("0{,}01\\,\\mathrm{m}","0,01 m")}; Inicio y Fin llevan a los extremos. También puedes escribir un valor y pulsar Enter.</p></div><div class="control"><label for="fluid">Líquido y densidad ${math("\\rho","ρ")} (${math("\\mathrm{kg/m^3}","kg/m³")})</label><select id="fluid"><option value="1000">Agua · 1 000 kg/m³</option><option value="850">Aceite · 850 kg/m³</option><option value="13600">Mercurio · 13 600 kg/m³</option></select></div><div class="reading"><span>Presión absoluta · ${math("p","p")}</span><strong id="absolute">140,552 kPa</strong><span class="secondary" id="relative">39,227 kPa</span><p>Presión manométrica · ${math("p-p_0","p − p₀")}</p></div><div class="formula equation" data-tex="p = p_0 + \\rho g h">p = p₀ + ρgh</div><p class="substitution" id="calculation">101 325 + 1 000 × 9,80665 × 4 = 140 551,60 Pa</p><div class="buttons"><button id="reset" type="button">Restablecer</button><button id="tour" type="button" aria-pressed="false">Recorrer profundidades</button></div><p class="small" id="motion-note" hidden>Movimiento reducido activo: los controles actualizan el instrumento sin animación.</p><p id="status" class="sr" role="status" aria-live="polite" aria-atomic="true"></p></section></div><section class="notes" aria-label="Cómo interpretar el modelo"><div><h2>Una presión, dos referencias</h2><p>La presión absoluta incluye la atmósfera. La manométrica mide el exceso respecto a ella: ${math("\\rho gh","ρgh")}. En la superficie, ${math("h=0","h = 0")}: ${math("p=p_0","p = p₀")} y el manómetro marca cero.</p></div><div><h2>Unidades y constantes</h2><ul class="symbol-list"><li>${math("p","p")}: presión absoluta en ${math("\\mathrm{Pa}","Pa")}.</li><li>${math("p_0","p₀")}: presión en la superficie, ${math("p_0=101\\,325\\,\\mathrm{Pa}","p₀ = 101 325 Pa")}.</li><li>${math("\\rho","ρ")}: densidad en ${math("\\mathrm{kg/m^3}","kg/m³")}.</li><li>${math("g","g")}: aceleración gravitatoria, ${math("g=9{,}80665\\,\\mathrm{m/s^2}","g = 9,80665 m/s²")}.</li><li>${math("h","h")}: profundidad bajo la superficie en ${math("\\mathrm{m}","m")}.</li></ul><p>Un pascal es un ${math("\\mathrm{N/m^2}","N/m²")} y ${math("1\\,\\mathrm{kPa}=1\\,000\\,\\mathrm{Pa}","1 kPa = 1 000 Pa")}. Las lecturas se redondean; el cálculo conserva su precisión.</p></div><div><h2>Alcance del experimento</h2><p>Fluido en reposo, densidad uniforme y gravedad constante, entre ${math("0\\,\\mathrm{m}","0 m")} y ${math("10\\,\\mathrm{m}","10 m")}. Las densidades son valores modelo; no se considera temperatura, compresibilidad, capilaridad ni flujo. El visor permite ver el interior incluso al elegir mercurio.</p></div></section><noscript><p>Activa JavaScript para mover la sonda. La lectura inicial corresponde a agua a ${math("4\\,\\mathrm{m}","4 m")}: presión absoluta ${math("140\\,551{,}60\\,\\mathrm{Pa}","140 551,60 Pa")} y manométrica ${math("39\\,226{,}60\\,\\mathrm{Pa}","39 226,60 Pa")}.</p></noscript></main><script type="module">${kitScript().replaceAll("</script", "<\\/script")}\n${live}</script></body></html>`;
writeFileSync(new URL('../laboratorio.html',import.meta.url),html);
console.log('laboratorio.html generado: '+html.length+' caracteres');
