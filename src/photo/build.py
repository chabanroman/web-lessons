# -*- coding: utf-8 -*-
"""Збирання фотокурсу Sony A7 IV + Tamron 28-75 G2.
python3 src/photo/build.py        → photo/index.html, photo/cheatsheets.html
python3 src/photo/build.py --pdf  → також photo/*.pdf (потрібен playwright + chromium)"""
import os, sys, re
sys.path.insert(0, os.path.dirname(__file__))
import svg
from h import box
from c1 import M1, M2
from c2 import M3, M4, M5
from c3 import M6, M7
from c4 import M8, M9, M10
from c5 import M11, M12
from c6 import M13, M14
from c7 import M15, APXA, APXB, SHEETS, sheet
from c8 import HOME, SHOOT, LIGHT, TOOLS, SHARP, EXTRA_SHEETS
from c5 import M11, M12  # noqa

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "photo")
os.makedirs(OUT, exist_ok=True)

TOC = [("m1", "1", "Знайомство з фотоапаратом"), ("m2", "2", "Об'єктив Tamron і Lens Utility"), ("m3", "3", "Основи фотографії"),
       ("m4", "4", "Режими зйомки"), ("m5", "5", "Автофокус і різкість"), ("m6", "6", "Путівник меню"),
       ("m7", "7", "Перше налаштування"), ("m8", "8", "Готові налаштування: 27 ситуацій"), ("m9", "9", "Як використовувати 28–75 мм"),
       ("m10", "10", "Композиція і світло"), ("m11", "11", "Основи відео"), ("m12", "12", "Перенесення й обробка"),
       ("m13", "13", "Курс на 14 днів"), ("m14", "14", "Проблеми та рішення"), ("m15", "15", "Шпаргалки"),
       ("apxA", "А", "Види об'єктивів"), ("apxB", "Б", "Словник термінів")]

CSS = r"""
:root{--bg:#FBF8F3;--ink:#1D1B26;--mut:#6B6878;--line:#E7E1D6;--card:#fff;--acc:#E8590C;--acc2:#2F6FEB;--ok:#18A058;--warn:#C9302C;--nv:#B7791F}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:400 16.5px/1.62 'Golos Text',Inter,system-ui,-apple-system,sans-serif}
a{color:var(--acc2)}
h1,h2,h3,h4{line-height:1.2}
h2{font:800 clamp(26px,4vw,40px)/1.1 'Unbounded','Inter',sans-serif;margin:.2em 0 .3em;letter-spacing:-.01em}
h3{font-size:22px;margin:2em 0 .6em;padding-top:.4em;border-top:1px solid var(--line)}
h4{font-size:17.5px;margin:0 0 .5em}
code{background:#F1ECE3;padding:1px 6px;border-radius:6px;font-size:.9em}
.layout{display:grid;grid-template-columns:290px 1fr;min-height:100vh}
nav.side{position:sticky;top:0;height:100vh;overflow:auto;background:#1D1B26;color:#EDEAF2;padding:22px 16px}
nav.side .brand{font:800 16px 'Unbounded',Inter,sans-serif;color:#fff;margin:0 0 4px}
nav.side .sub{font-size:13px;color:#A9A5B8;margin-bottom:16px}
nav.side a{display:flex;gap:10px;align-items:baseline;color:#D7D3E0;text-decoration:none;padding:7px 10px;border-radius:10px;font-size:14.5px}
nav.side a:hover,nav.side a.act{background:#2E2B3A;color:#fff}
nav.side a b{min-width:22px;color:var(--acc);font-weight:700}
nav.side a.d::after{content:"✓";margin-left:auto;color:#6BD49A}
nav.side .dl{margin-top:16px;border-top:1px solid #34313F;padding-top:14px}
nav.side .dl a{background:#2E2B3A;margin-bottom:6px}
.prog{height:6px;background:#34313F;border-radius:9px;margin:8px 0 14px;overflow:hidden}.prog i{display:block;height:100%;width:0;background:var(--acc);transition:.3s}
main{max-width:1000px;padding:34px 44px 120px;width:100%;min-width:0}
.cover{background:linear-gradient(135deg,#1D1B26,#3A2A4A);color:#fff;border-radius:28px;padding:48px 44px;margin-bottom:28px;position:relative;overflow:hidden}
.cover h1{font:800 clamp(30px,5vw,52px)/1.05 'Unbounded',Inter,sans-serif;margin:8px 0 14px}
.cover .kit{display:flex;flex-wrap:wrap;gap:8px;margin-top:18px}.cover .kit span{background:rgba(255,255,255,.12);padding:6px 12px;border-radius:99px;font-size:14px}
.cover .tag{color:#FFB287;font-weight:600;letter-spacing:.08em;text-transform:uppercase;font-size:13px}
.cover .lens{position:absolute;right:-60px;top:-60px;width:280px;height:280px;border-radius:50%;background:radial-gradient(circle at 40% 40%,#6E5BA8 0,#2A2340 40%,#0E0C14 62%,#3A3644 63%,#1A1820 70%,transparent 71%);opacity:.7}
.module{background:var(--card);border:1px solid var(--line);border-radius:26px;padding:34px 38px;margin:26px 0}
.mh .mnum{color:var(--acc);font-weight:700;letter-spacing:.08em;text-transform:uppercase;font-size:13px}
.lead{font-size:18px;color:var(--mut);margin:.2em 0 1em}
label.done{display:inline-flex;gap:8px;align-items:center;font-size:14px;color:var(--mut);background:#F5F1EA;padding:6px 12px;border-radius:99px;cursor:pointer}
.box{border-radius:16px;padding:14px 18px;margin:16px 0;border:1px solid;break-inside:avoid}
.box-t{font-weight:700;font-size:14px;margin-bottom:4px}
.box p{margin:.3em 0}.box ul,.box ol{margin:.3em 0;padding-left:1.3em}
.b-off{background:#EEF4FF;border-color:#C9D9FB}.b-off .box-t{color:#1F4FB8}
.b-pro{background:#FFF4EC;border-color:#F7CDB0}.b-pro .box-t{color:#B5440A}
.b-nv{background:#FFF8E6;border-color:#F1D79A}.b-nv .box-t{color:#8A5A00}
.b-tip{background:#EFFAF3;border-color:#BDE7CD}.b-tip .box-t{color:#137A42}
.b-warn{background:#FDEEEE;border-color:#F3C2C1}.b-warn .box-t{color:#A32420}
.b-ex{background:#F3F0FF;border-color:#D7CEFB}.b-ex .box-t{color:#5B3FD1}
.b-key{background:#1D1B26;color:#F3F1F7;border-color:#1D1B26}.b-key .box-t{color:#FFB287}
.legend{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}.legend .box{margin:0}
.nv-inline{background:#FFF8E6;padding:1px 6px;border-radius:6px}
.path{display:inline;background:#F1ECE3;border-radius:8px;padding:1px 7px;font-size:.88em;font-family:Inter,system-ui,sans-serif;white-space:normal}
.path i{font-style:normal;color:var(--acc)}
.tw{overflow-x:auto;margin:14px 0}
table{border-collapse:collapse;width:100%;font-size:14.5px;background:#fff}
th{background:#1D1B26;color:#fff;text-align:left;padding:9px 10px;font-weight:600}
td{border-bottom:1px solid var(--line);padding:8px 10px;vertical-align:top}
tr:nth-child(even) td{background:#FCFAF6}
table.fill td:nth-child(2),table.fill td:nth-child(3){min-width:180px}
table.menu td:first-child{min-width:170px}
.ctrls{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.ctrl{border:1px solid var(--line);border-radius:18px;padding:16px 18px;background:#FFFDF9;break-inside:avoid}
.ctrl.rare{opacity:.92}.ctrl.rare h4::after{content:"рідко";font-size:11px;background:#EEE;color:#777;padding:2px 8px;border-radius:99px;margin-left:8px;vertical-align:middle}
.ctrl h4 small{display:block;color:var(--mut);font-weight:500;font-size:13px;margin-top:2px}
.cn{display:inline-grid;place-items:center;min-width:26px;height:26px;padding:0 6px;border-radius:99px;background:var(--acc);color:#fff;font-size:13px;margin-right:8px;vertical-align:1px}
dl{margin:0}.ctrl dl,.mode dl,.day dl,.scard dl{display:grid;grid-template-columns:auto 1fr;gap:4px 12px;font-size:14.5px}
dt{font-weight:600;color:#45414F;white-space:nowrap}dd{margin:0}
.mode,.day{border:1px solid var(--line);border-radius:18px;padding:16px 20px;margin:12px 0;background:#FFFDF9;break-inside:avoid}
.days{display:grid;grid-template-columns:1fr 1fr;gap:14px}.day .dn{color:var(--acc);font-weight:700;font-size:13px;text-transform:uppercase}
.day dd ol{margin:0;padding-left:1.2em}
figure{margin:16px 0}
figure.diagram{background:#F6F3EE;border-radius:18px;padding:14px;break-inside:avoid}
figure.diagram svg{width:100%;height:auto;display:block}
figcaption{font-size:13px;color:var(--mut);margin-top:6px}
.strip{display:grid;grid-auto-flow:column;grid-auto-columns:1fr;gap:10px;margin:14px 0 4px}
.strip figure.scene{margin:0;flex:1 1 150px}
figure.scene svg{width:100%;height:auto;border-radius:12px;display:block}
figure.scene figcaption{text-align:center;font-weight:700;color:var(--ink);font-size:14px}
figure.scene.wide svg{max-width:640px}
figure.before svg{filter:saturate(.75) hue-rotate(12deg) contrast(.9)}
.strip-cap{font-size:12.5px;color:var(--mut);margin:2px 0 16px}
figure.histo{flex:1 1 200px;margin:0}figure.histo svg{width:100%;border-radius:10px}
.cmp{display:grid;grid-template-columns:1fr 1fr;gap:14px}.cmp figure{margin:0}.cmp svg{width:100%;border-radius:12px;display:block}
.cmp .ok figcaption{color:var(--ok);font-weight:600}.cmp .no figcaption{color:var(--warn);font-weight:600}
ol.steps li,ol.bigsteps li{margin:6px 0}
ol.bigsteps{counter-reset:s;list-style:none;padding:0}ol.bigsteps>li{counter-increment:s;position:relative;padding:12px 16px 12px 60px;border:1px solid var(--line);border-radius:16px;margin:10px 0;background:#FFFDF9;break-inside:avoid}
ol.bigsteps>li::before{content:counter(s);position:absolute;left:14px;top:12px;width:32px;height:32px;border-radius:10px;background:var(--acc);color:#fff;display:grid;place-items:center;font-weight:700}
ol.bigsteps h4{margin:2px 0 4px}ol.bigsteps p{margin:0}
.fn-grid{display:grid;grid-template-columns:repeat(6,1fr);gap:6px}.fn-grid span{background:#fff;border:1px solid #F7CDB0;border-radius:10px;padding:8px;font-size:12.5px;text-align:center}
.scards{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.scard{border:1px solid var(--line);border-radius:18px;padding:16px 18px;background:#FFFDF9;break-inside:avoid}
.scard h4{display:flex;gap:10px;align-items:center}.scard h4 span{font-size:24px}
.params{display:grid;grid-template-columns:repeat(3,1fr);gap:6px;margin:6px 0 10px}
.params div{background:#F5F1EA;border-radius:10px;padding:6px 8px}.params i{display:block;font-style:normal;font-size:11px;color:var(--mut);text-transform:uppercase;letter-spacing:.03em}.params b{font-size:13.5px;font-weight:600}
.fix{display:grid;gap:4px;margin-top:8px;font-size:13.5px}.fix span{background:#EEF4FF;border-radius:8px;padding:4px 8px}
details.srcs{margin:18px 0 0;background:#F6F3EE;border-radius:14px;padding:10px 16px;font-size:14px}
details.srcs summary{cursor:pointer;font-weight:600}details.srcs ul{margin:6px 0 0;padding-left:1.2em;columns:2}
.small{font-size:13.5px;color:var(--mut)}
.print-only{display:none}
.vcam,.dof,.calc180{background:#1D1B26;color:#fff;border-radius:22px;padding:18px;margin:18px 0}
.vcam .stage{position:relative}.vcam .stage svg{width:100%;height:auto;border-radius:14px;display:block}
.vcam .ctl{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-top:14px}
.vcam label,.dof label,.calc180 label{font-size:13px;color:#BDB8CC;display:block}
.vcam output,.dof output{font-weight:700;color:#fff;font-size:16px}
input[type=range]{width:100%;accent-color:var(--acc)}
.meter{display:flex;align-items:center;gap:10px;margin-top:12px;font-size:14px}.meter .bar{flex:1;height:10px;background:linear-gradient(90deg,#2F6FEB,#18A058 45%,#18A058 55%,#E8590C);border-radius:9px;position:relative}
.meter .bar i{position:absolute;top:-5px;width:4px;height:20px;background:#fff;border-radius:2px;left:50%}
.vcam .hint{font-size:13px;color:#BDB8CC;margin-top:8px}
.dof .row,.calc180 .row{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.dof .res{margin-top:12px;font-size:15px}
.dof select,.calc180 select{width:100%;padding:6px;border-radius:8px}
.sheets{display:grid;gap:16px}
.sheet{border:2px solid var(--ink);border-radius:20px;padding:18px 22px;background:#fff;break-inside:avoid}
.sheet h3{border:0;margin:0 0 8px;padding:0;font:800 20px 'Unbounded',Inter,sans-serif}
.sheet-foot{font-size:11px;color:var(--mut);margin-top:8px;text-align:right}
ul.check{list-style:none;padding:0;columns:1}ul.check li{padding:5px 0 5px 30px;position:relative;border-bottom:1px dashed var(--line)}ul.check li::before{content:"";position:absolute;left:2px;top:7px;width:16px;height:16px;border:2px solid var(--ink);border-radius:4px}
.glsearch{width:100%;padding:12px 16px;border-radius:14px;border:1px solid var(--line);font-size:16px;margin:6px 0 14px}
dl.gloss{display:grid;grid-template-columns:1fr 1fr;gap:8px 18px}dl.gloss div{border-bottom:1px solid var(--line);padding:6px 0;break-inside:avoid}dl.gloss dt{white-space:normal}dl.gloss dt small{color:var(--mut);font-weight:500}dl.gloss dd{font-size:14.5px}
.menu-btn{display:none}
.toc-print{display:none}
.intro p{margin:.5em 0}
@media screen and (max-width:900px){html,body{overflow-x:hidden}.layout{grid-template-columns:minmax(0,1fr)}nav.side{position:fixed;z-index:20;inset:0 30% 0 0;transform:translateX(-105%);transition:.25s}nav.side.open{transform:none}
.menu-btn{display:block;position:fixed;z-index:30;right:14px;bottom:14px;background:var(--acc);color:#fff;border:0;border-radius:99px;padding:12px 18px;font-weight:700;box-shadow:0 8px 24px rgba(0,0,0,.25)}
main{padding:16px 14px 100px}.strip{grid-auto-flow:row;grid-template-columns:1fr 1fr}.module{padding:22px 18px}.ctrls,.scards,.days,.legend,.cmp,dl.gloss{grid-template-columns:1fr}.vcam .ctl{grid-template-columns:1fr 1fr}.params{grid-template-columns:1fr 1fr}.fn-grid{grid-template-columns:repeat(3,1fr)}details.srcs ul{columns:1}.cover{padding:30px 22px}}
@page{size:A4;margin:14mm 12mm 16mm}
@media print{body{background:#fff;font-size:11pt}nav.side,.menu-btn,label.done,.vcam,.dof,.calc180,.glsearch,noscript{display:none!important}.layout{display:block}main{max-width:none;padding:0}
.print-only{display:block}.module{border:0;padding:0;margin:0;border-radius:0;break-before:page}.cover{break-after:page;border-radius:0;min-height:255mm;display:flex;flex-direction:column;justify-content:center;-webkit-print-color-adjust:exact;print-color-adjust:exact}
*{-webkit-print-color-adjust:exact;print-color-adjust:exact}h3{break-after:avoid}table{font-size:9.5pt}tr,figure,.box{break-inside:avoid}.ctrls,.scards,.days{display:block}.ctrl,.scard,.day,.mode{margin:8px 0}details.srcs ul{columns:1}
a{color:#1F4FB8;text-decoration:none}.toc-print{display:block!important;break-after:page}.sheet{break-before:page;border-width:1.5px}.sheets .sheet:first-child{break-before:auto}}
"""

JS = r"""
(function(){
const store={get(k){try{return localStorage.getItem(k)}catch(e){return null}},set(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
// прогрес
const boxes=[...document.querySelectorAll('input[data-done]')];
function prog(){const mods=boxes.filter(b=>/^m\d+$/.test(b.dataset.done));const d=mods.filter(b=>b.checked).length;const p=document.querySelector('.prog i');if(p)p.style.width=(mods.length?d/mods.length*100:0)+'%';
mods.forEach(b=>{const a=document.querySelector('nav.side a[href="#'+b.dataset.done+'"]');if(a)a.classList.toggle('d',b.checked)});const t=document.getElementById('progt');if(t)t.textContent=d+' з '+mods.length+' модулів'}
boxes.forEach(b=>{b.checked=store.get('photo:'+b.dataset.done)==='1';b.addEventListener('change',()=>{store.set('photo:'+b.dataset.done,b.checked?'1':'0');prog()})});prog();
// активний пункт меню
const links=[...document.querySelectorAll('nav.side a[href^="#"]')];
const obs=new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting){links.forEach(l=>l.classList.toggle('act',l.getAttribute('href')==='#'+e.target.id))}})},{rootMargin:'-40% 0px -55% 0px'});
document.querySelectorAll('section.module').forEach(s=>obs.observe(s));
const nb=document.querySelector('.menu-btn'),nav=document.querySelector('nav.side');if(nb){nb.onclick=()=>nav.classList.toggle('open');links.forEach(l=>l.addEventListener('click',()=>nav.classList.remove('open')))}
// словник
const gs=document.querySelector('.glsearch');if(gs)gs.addEventListener('input',()=>{const q=gs.value.toLowerCase();document.querySelectorAll('dl.gloss>div').forEach(d=>d.style.display=d.textContent.toLowerCase().includes(q)?'':'none')});
// віртуальна камера
const vc=document.getElementById('vcam');
if(vc){vc.innerHTML='<div class="stage">'+VCAM_SVG+'</div><div class="ctl">'+
'<div><label>Діафрагма <output id="o-f"></output></label><input type="range" id="r-f" min="0" max="6" step="1" value="0"></div>'+
'<div><label>Витримка <output id="o-s"></output></label><input type="range" id="r-s" min="0" max="7" step="1" value="3"></div>'+
'<div><label>ISO <output id="o-i"></output></label><input type="range" id="r-i" min="0" max="7" step="1" value="2"></div>'+
'<div><label>Фокусна <output id="o-l"></output></label><input type="range" id="r-l" min="28" max="75" step="1" value="50"></div></div>'+
'<div class="meter"><span>темно</span><div class="bar"><i id="mi"></i></div><span>світло</span> <b id="ev"></b></div>'+
'<div class="hint">🧪 Демонстраційна модель. Норма для цієї сцени: f/2.8 · 1/125 · ISO 400. Зверніть увагу, як кожен параметр змінює яскравість <i>і</i> свій побічний ефект.</div>';
const F=[2.8,4,5.6,8,11,16,22],S=[1/15,1/30,1/60,1/125,1/250,1/500,1/1000,1/2000],SL=['1/15','1/30','1/60','1/125','1/250','1/500','1/1000','1/2000'],I=[100,200,400,800,1600,3200,6400,12800];
const svg=vc.querySelector('svg'),blurs=svg.querySelectorAll('feGaussianBlur'),noise=svg.querySelector('rect[filter]'),light=[...svg.querySelectorAll('rect')].pop(),tag=svg.querySelector('text');
function upd(){const n=F[+rf.value],s=S[+rs.value],iso=I[+ri.value],fl=+rl.value;
document.getElementById('o-f').textContent='f/'+n;document.getElementById('o-s').textContent=SL[+rs.value]+' с';document.getElementById('o-i').textContent=iso;document.getElementById('o-l').textContent=fl+' мм';
const vw=600*28/fl,vh=vw*2/3,vx=300-vw/2,vy=210-vh*.62;svg.setAttribute('viewBox',vx+' '+vy+' '+vw+' '+vh);
if(tag){tag.setAttribute('x',vx+vw*.87);tag.setAttribute('y',vy+vh*.08);tag.setAttribute('font-size',vw*.04)}
blurs[0].setAttribute('stdDeviation',(7.5*Math.pow(fl/75,2)*2.8/n).toFixed(2));blurs[1].setAttribute('stdDeviation',Math.min(60,900*s).toFixed(1)+' 0');
noise.setAttribute('opacity',Math.max(0,Math.min(.55,Math.log2(iso/100)*.085)).toFixed(2));
const ev=Math.log2(Math.pow(2.8/n,2)*(s*125)*(iso/400));const e=Math.max(-4,Math.min(4,ev));
light.setAttribute('fill',e>=0?'#fff':'#000');light.setAttribute('opacity',(e>=0?Math.min(.92,1-Math.pow(.5,e)):Math.min(.93,1-Math.pow(.5,-e))).toFixed(2));
document.getElementById('mi').style.left=(50+e*12)+'%';document.getElementById('ev').textContent=(ev>0?'+':'')+ev.toFixed(1)+' EV'}
const rf=document.getElementById('r-f'),rs=document.getElementById('r-s'),ri=document.getElementById('r-i'),rl=document.getElementById('r-l');[rf,rs,ri,rl].forEach(r=>r.addEventListener('input',upd));upd()}
// ГРІП
const df=document.getElementById('dof');
if(df){df.innerHTML='<b>📐 Калькулятор глибини різкості (повний кадр, CoC 0,03 мм)</b><div class="row" style="margin-top:10px">'+
'<div><label>Фокусна <output id="d-lo"></output></label><input type="range" id="d-l" min="28" max="75" value="75"></div>'+
'<div><label>Діафрагма</label><select id="d-f">'+[2.8,3.5,4,5.6,8,11,16,22].map(v=>'<option>'+v+'</option>').join('')+'</select></div>'+
'<div><label>Дистанція <output id="d-so"></output></label><input type="range" id="d-s" min="0.38" max="20" step="0.01" value="2"></div></div><div class="res" id="d-r"></div>';
function d(){const f=+document.getElementById('d-l').value,N=+document.getElementById('d-f').value,s=+document.getElementById('d-s').value*1000,c=.03;
document.getElementById('d-lo').textContent=f+' мм';document.getElementById('d-so').textContent=(s/1000).toFixed(2)+' м';
const H=f*f/(N*c)+f,near=s*(H-f)/(H+s-2*f),far=s<H?s*(H-f)/(H-s):Infinity;const m=x=>x===Infinity?'∞':(x/1000).toFixed(2)+' м';
document.getElementById('d-r').innerHTML='Різко від <b>'+m(near)+'</b> до <b>'+m(far)+'</b> · глибина: <b>'+(far===Infinity?'до нескінченності':((far-near)/10).toFixed(1)+' см')+'</b> · гіперфокальна: '+m(H)+(f<=28&&s<180?'<br>⚠️ ближче за MOD на 28 мм (0,18 м)':'')+(f>=75&&s<380?'<br>⚠️ ближче за MOD на 75 мм (0,38 м)':'')}
df.querySelectorAll('input,select').forEach(x=>x.addEventListener('input',d));d()}
// 180
const c1=document.getElementById('calc180');
if(c1){c1.innerHTML='<b>🎬 Правило 180°</b><div class="row" style="margin-top:10px"><div><label>Частота кадрів</label><select id="c-f"><option>24</option><option selected>25</option><option>30</option><option>50</option><option>60</option><option>100</option><option>120</option></select></div><div style="grid-column:span 2"><label>Рекомендована витримка</label><div id="c-r" style="font-size:22px;font-weight:800"></div></div></div>';
const sel=document.getElementById('c-f');function c(){const f=+sel.value;document.getElementById('c-r').textContent='1/'+(2*f)+' с'+(f%25===0?' · PAL':' · NTSC')}sel.onchange=c;c()}
})();
"""


COVER = f'''<header class="cover"><div class="lens"></div><div class="tag">Навчальний курс · українською</div>
<h1>Sony A7 IV<br>і Tamron 28–75 G2<br>від нуля до впевненості</h1>
<p style="max-width:620px;font-size:18px;color:#DCD6EA">Курс для тих, хто вперше взяв до рук професійну бездзеркальну камеру. 15 модулів, 27 готових сценаріїв зйомки, програма на 14 днів, шпаргалки і словник. Усе перевірено за офіційною документацією Sony і Tamron.</p>
<div class="kit"><span>📷 Sony α7 IV (ILCE-7M4) · 33 Мп · Full Frame</span><span>🔭 Tamron 28-75mm F/2.8 Di III VXD G2 (A063) · Sony E</span><span>💾 Kingston Canvas React Plus V60 · 256 GB</span></div>
<p style="font-size:13px;color:#A9A5B8;margin-top:22px">Перевірено станом на 27.11.2026: прошивка камери 6.02, прошивка об'єктива — версія 4, TAMRON Lens Utility 5.0.</p></header>'''

INTRO = f'''<section class="module intro" id="intro"><header class="mh"><div class="mnum">Перед стартом</div><h2>Як користуватися курсом</h2></header>
<p><b>Якщо хочете знімати вже зараз</b>, відкрийте <a href="#shoot">«Йду знімати»</a>: оберіть сюжет і отримаєте готові налаштування з кроками на камері. Налаштуйте <a href="#base">три базові набори</a> на диск 1·2·3, і перед зйомкою досить буде повернути диск.</p>
<p><b>Якщо хочете вчитися системно</b>, ідіть навчальним шляхом із головної: модуль 7 (налаштувати камеру) → модуль 3 і <a href="#light">Лабораторія світла</a> → модуль 5 (автофокус) → «Йду знімати» → <a href="#m13">14 днів практики</a> → модуль 12 (Lightroom). Інші модулі — довідник, до якого повертаються за потреби.</p>
<p><b>Шукайте</b> будь-що кнопкою 🔎 або клавішею <kbd>/</kbd>: назву кнопки (AF-ON), пункт меню (ISO AUTO Min. SS), проблему (жовтий, смуги), сюжет (захід сонця) чи термін (боке). На схемах камери можна натиснути на номер, і відкриється опис цього елемента.</p>
<p><b>Звідки інформація.</b> Технічну частину взято з <a href="https://helpguide.sony.net/ilc/2110/v1/en/index.html" target="_blank" rel="noopener">офіційного Sony Help Guide для ILCE-7M4</a>, <a href="https://www.sony.com/electronics/support/e-mount-body-ilce-7-series/ilce-7m4" target="_blank" rel="noopener">сторінки підтримки Sony</a>, <a href="https://www.tamron.com/global/consumer/lenses/a063/" target="_blank" rel="noopener">сторінки Tamron A063</a>, інструкції A063, <a href="https://www.tamron.com/global/consumer/soft/lensutility.html" target="_blank" rel="noopener">TAMRON Lens Utility</a> та <a href="https://www.tamron.com/global/consumer/support/download/firmware/a063/sony_e/" target="_blank" rel="noopener">сторінки прошивок A063</a>. Кожен технічний розділ закінчується прямими посиланнями.</p>
<div class="legend">{box("off", "<p>Перевірені факти з документації: назви, шляхи меню, характеристики, заводські значення.</p>")}{box("pro", "<p>Наші рекомендації. Виробник їх не дає, вони спираються на практику.</p>")}{box("nv", "<p>Чого немає в документації. Ми чесно позначаємо, що перевірити.</p>")}</div>
<p><b>Ілюстрації.</b> Схеми камери й об'єктива намальовано спеціально для курсу. Вони не є фотографіями й не передають масштаб, але їхня нумерація збігається з офіційною. Під кожною схемою є посилання на оригінальну ілюстрацію Sony чи Tamron. Сцени-порівняння (діафрагма, витримка, ISO тощо) — <b>демонстраційні моделі</b>, а не знімки з нашого обладнання. На них стоїть позначка «ДЕМО».</p>
<p><b>Назви меню</b> подано англійською, як вони виглядають на камері, з українським перекладом поруч.</p>
<label class="done"><input type="checkbox" data-done="intro"> Прочитано</label></section>'''

JS = re.sub(r"// активний пункт меню.*?links\.forEach\(l=>l\.addEventListener\('click',\(\)=>nav\.classList\.remove\('open'\)\)\)\}", "", JS, flags=re.S)

M5X = M5.replace('<details class="srcs"', SHARP + '<details class="srcs"', 1) if False else None
_i = M5.rfind('<details class="srcs"')
M5X = M5[:_i] + SHARP + M5[_i:]

NAV = [
    ("Почати", [("home", "🏠", "Головна"), ("intro", "📌", "Як користуватися курсом"), ("m7", "⚙️", "Перше налаштування")]),
    ("Знімати зараз", [("shoot", "📸", "Йду знімати"), ("base", "🎛", "Базові налаштування 1·2·3"), ("m15", "📋", "Шпаргалки")]),
    ("Світло", [("light", "💡", "Лабораторія світла"), ("m10", "🖼", "Композиція і світло"), ("golden", "🌅", "Золота година")]),
    ("Камера й об'єктив", [("m1", "🔘", "Кнопки й корпус"), ("m2", "🔭", "Об'єктив Tamron"), ("m4", "🎚", "Режими зйомки"), ("m5", "🎯", "Автофокус і різкість"),
                           ("m6", "📑", "Путівник меню"), ("m9", "📐", "Фокусні 28–75 мм"), ("apxA", "🧩", "Види об'єктивів")]),
    ("Теорія", [("m3", "☀️", "Основи: експозиція"), ("m11", "🎬", "Відео"), ("m12", "💻", "Перенесення й Lightroom")]),
    ("Практика", [("m13", "🎓", "Курс на 14 днів"), ("m8", "🗂", "27 сценаріїв (картки)"), ("quiz", "🧠", "Тренажер")]),
    ("Довідка", [("m14", "🆘", "Проблеми та рішення"), ("apxB", "📖", "Словник термінів"), ("apps", "📱", "Застосунки")]),
]
ORDER = ["home", "intro", "shoot", "light", "m1", "m2", "m3", "m4", "m5", "m6", "m7", "m8", "m9", "m10", "m11", "m12", "m13", "m14", "m15", "apxA", "apxB", "tools"]

CSS2 = r"""
body.app main>section{display:none}body.app main>section.on{display:block;animation:fade .25s}
@keyframes fade{from{opacity:0;transform:translateY(6px)}to{opacity:1}}
.layout{grid-template-columns:280px minmax(0,1fr)}
.topbar{position:sticky;top:0;z-index:15;display:flex;gap:10px;align-items:center;padding:10px 20px;background:rgba(251,248,243,.92);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.topbar .crumb{font-weight:600;color:var(--mut);font-size:14px;flex:1;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.topbar button,.topbar a.tb{border:1px solid var(--line);background:#fff;border-radius:12px;padding:8px 14px;font:inherit;font-size:14px;cursor:pointer;color:var(--ink);text-decoration:none}
.topbar .sbtn{min-width:240px;text-align:left;color:var(--mut)}.topbar kbd,.hsearch kbd{background:#F1ECE3;border-radius:6px;padding:1px 6px;font-size:12px;margin-left:8px}
nav.side h6{font-size:11px;text-transform:uppercase;letter-spacing:.1em;color:#8D88A0;margin:16px 10px 4px}
nav.side a span{width:22px;text-align:center}
.content{min-width:0}
main{max-width:1060px;margin:0 auto}
.home .hero{background:linear-gradient(135deg,#1D1B26,#3D2A55 60%,#6B3A2E);color:#fff;border-radius:28px;padding:40px 40px 30px;position:relative;overflow:hidden}
.home .hero h1{font:800 clamp(28px,4.4vw,46px)/1.1 'Unbounded',Inter,sans-serif;margin:8px 0 10px}
.home .hero p{color:#DCD6EA;max-width:560px}.home .hero>*{position:relative;z-index:1}.home .hero .lens{position:absolute;z-index:0}
.home .lens{position:absolute;right:-70px;top:-70px;width:300px;height:300px;border-radius:50%;background:radial-gradient(circle at 40% 40%,#8A6BD1 0,#2A2340 40%,#0E0C14 62%,#3A3644 63%,#1A1820 70%,transparent 71%);opacity:.6}
.home .tag{color:#FFB287;font-weight:600;letter-spacing:.08em;text-transform:uppercase;font-size:13px}
.hsearch{display:block;width:100%;max-width:560px;text-align:left;background:#fff;color:var(--mut);border:0;border-radius:16px;padding:14px 18px;font:inherit;font-size:16px;cursor:pointer;margin-top:14px;box-shadow:0 8px 30px rgba(0,0,0,.25)}
.tip-day{margin-top:16px;font-size:14.5px;color:#FFE3D1}
.continue a{display:block;margin:16px 0 0;background:#FFF4EC;border:1px solid #F7CDB0;border-radius:16px;padding:12px 18px;text-decoration:none;color:#B5440A}
.tiles{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin:18px 0}
.tile{display:flex;flex-direction:column;gap:4px;background:#fff;border:1px solid var(--line);border-radius:22px;padding:18px;text-decoration:none;color:var(--ink);transition:.15s;min-height:130px}
.tile:hover{transform:translateY(-3px);box-shadow:0 12px 30px rgba(29,27,38,.1)}
.tile span{font-size:30px}.tile b{font-size:17px}.tile small{color:var(--mut);font-size:13.5px;line-height:1.4}
.tile.big{grid-column:span 2;min-height:150px}.tile.t1{background:linear-gradient(135deg,#E8590C,#F08A3C);color:#fff;border:0}.tile.t1 small,.tile.t2 small{color:#FFF1E6}
.tile.t2{background:linear-gradient(135deg,#2F6FEB,#6A5BF0);color:#fff;border:0}
.hsec{border:0;margin-top:26px}
.path-line{display:grid;grid-template-columns:repeat(6,1fr);gap:10px}
.path-line a{background:#fff;border:1px solid var(--line);border-radius:18px;padding:14px;text-decoration:none;color:var(--ink);display:flex;flex-direction:column;gap:4px}
.path-line i{font-style:normal;width:28px;height:28px;border-radius:9px;background:var(--ink);color:#fff;display:grid;place-items:center;font-weight:700}
.path-line small{color:var(--mut);font-size:12.5px}
.pfilter{position:sticky;top:58px;z-index:5;background:var(--card);padding:8px 0 10px}
.psearch{width:100%;padding:13px 16px;border-radius:14px;border:1px solid var(--line);font-size:16px}
.pchips{display:flex;gap:8px;flex-wrap:wrap;margin-top:10px}
.pchips button{border:1px solid var(--line);background:#fff;border-radius:99px;padding:7px 13px;font:inherit;font-size:14px;cursor:pointer}
.pchips button.on{background:var(--ink);color:#fff;border-color:var(--ink)}
.presets{display:grid;gap:10px;margin:10px 0 18px}
.preset{border:1px solid var(--line);border-radius:18px;background:#FFFDF9;overflow:hidden}
.p-head{display:flex;gap:14px;align-items:center;width:100%;background:none;border:0;padding:14px 16px;text-align:left;font:inherit;cursor:pointer;color:var(--ink)}
.p-ic{font-size:28px}.p-t{flex:1}.p-t b{display:block;font-size:16.5px}.p-t small{color:var(--mut)}.p-arr{font-size:26px;color:var(--mut);transition:.2s}
.preset.open .p-arr{transform:rotate(90deg)}.p-body{display:none;padding:0 18px 16px}.preset.open .p-body{display:block}
.preset.open{border-color:#F7CDB0;box-shadow:0 10px 30px rgba(232,89,12,.08)}
.chips{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:10px}.chips span{background:#1D1B26;color:#fff;border-radius:12px;padding:6px 10px;font-size:14px;font-weight:600}.chips i{display:block;font-style:normal;font-size:10.5px;color:#BDB8CC;font-weight:500;text-transform:uppercase}
.p-cols{display:grid;grid-template-columns:1.1fr 1fr;gap:18px}.p-cols h5{margin:10px 0 4px;font-size:14px}.p-cols p{margin:0 0 4px;font-size:14.5px}
ol.p-steps{margin:0;padding-left:1.3em;font-size:14.5px}ol.p-steps li{margin:4px 0}
.fav{border:1px solid var(--line);background:#fff;border-radius:99px;padding:3px 10px;cursor:pointer;font:inherit;font-size:13px}.fav.on{background:#FFF4EC;border-color:#F7CDB0}
.bases{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.base{border:1px solid var(--line);border-radius:20px;padding:16px 18px;background:#FFFDF9;position:relative;break-inside:avoid}
.base .slot{position:absolute;right:16px;top:14px;width:46px;height:46px;border-radius:50%;background:#1D1B26;color:#fff;font:800 22px 'Unbounded',Inter;display:grid;place-items:center;border:4px solid #E7E1D6}
.base h4{margin-right:60px}.base details summary{cursor:pointer;font-weight:600;font-size:14px;margin-top:6px}.base details p{font-size:14.5px}
.llab{background:#141218;color:#fff;border-radius:22px;padding:16px;display:grid;grid-template-columns:1.2fr 1fr;gap:16px}
.llab canvas{width:100%;height:auto;border-radius:14px;display:block;background:#222}
.llab .lp{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:10px}.llab .lp button{background:#2E2B3A;color:#EDEAF2;border:0;border-radius:99px;padding:6px 11px;font:inherit;font-size:13px;cursor:pointer}.llab .lp button.on{background:var(--acc)}
.llab label{display:block;font-size:13px;color:#BDB8CC;margin-top:6px}.llab output{color:#fff;font-weight:700}
.llab .lt{background:#1F1C27;border-radius:14px;padding:12px 14px;margin-top:10px;font-size:14.5px;line-height:1.55}.llab .lt b{color:#FFB287}
.llab select{width:100%;padding:6px;border-radius:8px}
.sun{background:#1D1B26;color:#fff;border-radius:22px;padding:18px}
.sun .row{display:flex;gap:10px;flex-wrap:wrap;align-items:end}.sun select,.sun input{padding:8px;border-radius:10px;border:0;font:inherit}.sun button{background:var(--acc);color:#fff;border:0;border-radius:10px;padding:9px 14px;font:inherit;cursor:pointer}
.sun .bar{position:relative;height:46px;border-radius:12px;margin:16px 0 6px;overflow:hidden;background:#0D0B14}
.sun .bar i{position:absolute;top:0;bottom:0}.sun .ticks{display:flex;justify-content:space-between;font-size:11px;color:#8D88A0}
.sun .ev{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-top:12px}.sun .ev div{background:#2A2636;border-radius:12px;padding:10px}.sun .ev small{display:block;color:#BDB8CC;font-size:12px}.sun .ev b{font-size:17px}
.quiz .qz{border:1px solid var(--line);border-radius:16px;padding:12px 16px;margin:10px 0;background:#FFFDF9}
.qo{display:flex;flex-wrap:wrap;gap:8px}.qo button{border:1px solid var(--line);background:#fff;border-radius:12px;padding:8px 12px;font:inherit;font-size:14.5px;cursor:pointer;text-align:left}
.qo button.ok{background:#E3F6EA;border-color:#18A058}.qo button.bad{background:#FDEEEE;border-color:#C9302C}
.qw{background:#EEF4FF;border-radius:10px;padding:8px 12px;font-size:14.5px;margin:8px 0 0}
.qscore{position:sticky;top:58px;background:var(--card);padding:8px 0;font-size:15px;z-index:4}.qreset{margin-left:10px;border:1px solid var(--line);background:#fff;border-radius:99px;padding:3px 10px;cursor:pointer}
.srch{position:fixed;inset:0;z-index:50;background:rgba(20,18,26,.55);display:none;align-items:flex-start;justify-content:center;padding:8vh 14px}
.srch.open{display:flex}.srch .sb{background:#fff;border-radius:22px;width:min(720px,100%);max-height:80vh;display:flex;flex-direction:column;overflow:hidden;box-shadow:0 30px 80px rgba(0,0,0,.35)}
.srch input{border:0;border-bottom:1px solid var(--line);padding:18px 20px;font-size:18px;outline:0}
.srch .res{overflow:auto;padding:8px}.srch .res a{display:block;padding:10px 12px;border-radius:12px;text-decoration:none;color:var(--ink)}
.srch .res a:hover,.srch .res a.sel{background:#F5F1EA}.srch .res a b{display:block}.srch .res small{color:var(--mut)}.srch .res mark{background:#FFE3D1;border-radius:3px}
.srch .hint{padding:14px 18px;color:var(--mut);font-size:14px}
.flash{animation:flash 1.6s}@keyframes flash{0%,40%{box-shadow:0 0 0 4px var(--acc)}100%{box-shadow:0 0 0 0 transparent}}
.pn{display:flex;justify-content:space-between;gap:12px;margin:28px 0 0}.pn a{flex:1;border:1px solid var(--line);border-radius:16px;padding:12px 16px;text-decoration:none;color:var(--ink);background:#fff}.pn a small{display:block;color:var(--mut)}.pn a.nx{text-align:right}
figure.diagram circle[fill="#E8590C"],figure.diagram circle[fill="#E8590C"]+text{cursor:pointer}
figure.diagram .hs-note{font-size:13px;color:#B5440A;font-weight:600}
.bbar{display:none}
@media screen and (max-width:900px){.layout{grid-template-columns:minmax(0,1fr)}.hsearch kbd,.topbar kbd,.topbar .burger{display:none}.topbar{padding:10px 14px}.topbar .sbtn{min-width:0;flex:0}.topbar .sbtn span,.topbar .tb.pdf{display:none}.tiles{grid-template-columns:1fr 1fr}.tile.big{grid-column:span 2}.path-line{grid-template-columns:1fr 1fr}
.p-cols,.bases,.llab{grid-template-columns:1fr}.sun .ev{grid-template-columns:1fr 1fr}.home .hero{padding:26px 20px}.menu-btn{display:none!important}
.bbar{display:flex;position:fixed;bottom:0;left:0;right:0;z-index:25;background:#1D1B26;padding:6px 6px calc(6px + env(safe-area-inset-bottom))}
.bbar a,.bbar button{flex:1;color:#D7D3E0;background:none;border:0;font:inherit;font-size:11px;text-decoration:none;display:flex;flex-direction:column;align-items:center;gap:2px;padding:4px}
.bbar span{font-size:20px}.bbar .act{color:#FFB287}main{padding-bottom:110px}.pfilter,.qscore{top:52px}}
@media print{.topbar,.bbar,.srch,.pn,.home,.llab,.sun,.pfilter,.fav,.qreset{display:none!important}main>section{display:block!important}.preset .p-body{display:block}.p-head{padding:10px 0}.preset{border:0;border-bottom:1px solid var(--line);border-radius:0;break-inside:avoid}.p-arr{display:none}.qw{display:block!important}.bases{display:block}.base{margin:8px 0}}
"""

JS2 = r"""
(function(){
const S={get(k){try{return localStorage.getItem(k)}catch(e){return null}},set(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
document.body.classList.add('app');
const main=document.querySelector('main'),secs=[...main.querySelectorAll(':scope>section')];
const ORDER=__ORDER__,TITLES={};
secs.forEach(s=>{const h=s.querySelector('h2,h1');TITLES[s.id]=h?h.textContent.trim():s.id});
const crumb=document.querySelector('.crumb');
// prev/next
ORDER.forEach((id,i)=>{const s=document.getElementById(id);if(!s||id==='home')return;const p=ORDER[i-1],n=ORDER[i+1];const d=document.createElement('div');d.className='pn';
d.innerHTML=(p?'<a href="#'+p+'"><small>← Назад</small>'+TITLES[p]+'</a>':'<span></span>')+(n?'<a class="nx" href="#'+n+'"><small>Далі →</small>'+TITLES[n]+'</a>':'');s.appendChild(d)});
function route(){const id=decodeURIComponent(location.hash.slice(1))||'home';let el=document.getElementById(id);if(!el)el=document.getElementById('home');
const sec=el.closest('main>section')||document.getElementById('home');
secs.forEach(s=>s.classList.toggle('on',s===sec));
document.querySelectorAll('nav.side a,.bbar a').forEach(a=>{const h=a.getAttribute('href').slice(1);const t=document.getElementById(h);a.classList.toggle('act',!!t&&(h===id||(t===sec&&!sec.querySelector('#'+CSS.escape(id))) ))});
if(crumb)crumb.textContent=sec.id==='home'?'Фотокурс · Sony A7 IV + Tamron 28–75 G2':TITLES[sec.id];
if(sec.id!=='home')S.set('photo:last',sec.id);
if(el.classList.contains('preset'))el.classList.add('open');
requestAnimationFrame(()=>{if(el===sec)window.scrollTo({top:0,behavior:'instant'});else{const off=sec.id==='shoot'&&el.closest('.presets')?(innerWidth<900?250:230):(el.closest('.quiz')?130:76);const y=el.getBoundingClientRect().top+scrollY-off;window.scrollTo({top:y,behavior:'instant'});el.classList.add('flash');setTimeout(()=>el.classList.remove('flash'),1700)}});
document.querySelector('nav.side').classList.remove('open');document.title=(sec.id==='home'?'':TITLES[sec.id]+' · ')+'Фотокурс A7 IV'}
addEventListener('hashchange',route);route();
// продовжити
const last=S.get('photo:last'),cont=document.querySelector('.continue');if(last&&cont&&TITLES[last]){cont.hidden=false;const a=cont.querySelector('a');a.href='#'+last;a.querySelector('b').textContent=TITLES[last]}
// порада дня
try{const tips=JSON.parse(document.getElementById('tips').textContent);document.getElementById('tipday').textContent=tips[Math.floor(Date.now()/864e5)%tips.length]}catch(e){}
// меню
document.querySelectorAll('[data-nav]').forEach(b=>b.addEventListener('click',()=>document.querySelector('nav.side').classList.toggle('open')));
// ===== пошук =====
const idx=[];let n=0;
function add(el,title,sub){if(!el.id)el.id='q'+(n++);const sec=el.closest('main>section');if(!sec||sec.id==='home'||sec.classList.contains('toc-print'))return;idx.push({id:el.id,t:title.replace(/\s+/g,' ').trim(),x:(sub||'').replace(/\s+/g,' ').trim().toLowerCase(),s:TITLES[sec.id]})}
main.querySelectorAll('h2,h3,h4:not(.ctrl h4):not(.scard h4)').forEach(e=>{if(e.closest('.ctrl,.scard,.preset,.base,.mode,.day'))return;add(e,e.textContent,(e.nextElementSibling||{}).textContent||'')});
main.querySelectorAll('.ctrl,.scard,.mode,.day,.base,.sheet').forEach(e=>{const h=e.querySelector('h4,h3');add(e,h?h.textContent:'',e.textContent)});
main.querySelectorAll('.preset').forEach(e=>add(e,'📸 '+e.querySelector('.p-t b').textContent+' — готові налаштування',e.textContent));
main.querySelectorAll('dl.gloss>div').forEach(e=>add(e,'📖 '+e.querySelector('dt').textContent,e.textContent));
main.querySelectorAll('table tbody tr').forEach(e=>{const c=e.cells[0];if(c&&c.textContent.trim().length>2)add(e,c.textContent,e.textContent)});
main.querySelectorAll('.qz').forEach(e=>add(e,'🧠 '+e.querySelector('p').textContent,e.textContent));
const sr=document.querySelector('.srch'),si=sr.querySelector('input'),res=sr.querySelector('.res');let sel=0;
function esc(s){return s.replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]))}
function hl(s,ws){let o=esc(s);ws.forEach(w=>{if(w.length>1)o=o.replace(new RegExp('('+w.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+')','ig'),'<mark>$1</mark>')});return o}
function doSearch(){const q=si.value.trim().toLowerCase();if(q.length<2){res.innerHTML='<div class="hint">Спробуйте: <b>око</b>, <b>діти</b>, <b>ISO</b>, <b>вікно</b>, <b>AF-ON</b>, <b>жовтий</b>, <b>RAW</b>, <b>захід сонця</b></div>';return}
const ws=q.split(/\s+/).map(w=>w.length>4?w.slice(0,-1):w);const B='(^|[^a-zа-яіїєґ0-9\'ʼ])';const res_=ws.map(w=>new RegExp(B+w.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')));const r=[];for(const it of idx){const tl=it.t.toLowerCase();let sc=0,ok=true;ws.forEach((w,k)=>{if(!ok)return;if(res_[k].test(tl))sc+=30;else if(tl.includes(w))sc+=8;else if(res_[k].test(it.x))sc+=4;else if(it.x.includes(w))sc+=1;else ok=false});if(ok)r.push([sc+(it.t.startsWith('📸')?3:0)-it.t.length/200,it])}
r.sort((a,b)=>b[0]-a[0]);sel=0;
res.innerHTML=r.length?r.slice(0,40).map(([s,it],i)=>{let sn='';const p=it.x.indexOf(ws[0]);if(p>=0)sn=it.x.slice(Math.max(0,p-50),p+90);return '<a href="#'+it.id+'"'+(i?'':' class="sel"')+'><b>'+hl(it.t.slice(0,110),ws)+'</b><small>'+esc(it.s)+(sn?' · …'+hl(sn,ws)+'…':'')+'</small></a>'}).join(''):'<div class="hint">Нічого не знайдено 🤷 Спробуйте інше слово чи англійську назву пункту меню.</div>'}
function openS(){sr.classList.add('open');si.value='';doSearch();setTimeout(()=>si.focus(),30)}
function closeS(){sr.classList.remove('open')}
document.querySelectorAll('[data-search],.hsearch').forEach(b=>b.addEventListener('click',openS));
si.addEventListener('input',doSearch);sr.addEventListener('click',e=>{if(e.target===sr)closeS();if(e.target.closest('a'))closeS()});
addEventListener('keydown',e=>{if(e.key==='/'&&!/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName)){e.preventDefault();openS()}if((e.metaKey||e.ctrlKey)&&e.key==='k'){e.preventDefault();openS()}
if(!sr.classList.contains('open'))return;const as=[...res.querySelectorAll('a')];if(e.key==='Escape')closeS();if(e.key==='ArrowDown'||e.key==='ArrowUp'){e.preventDefault();sel=Math.max(0,Math.min(as.length-1,sel+(e.key==='ArrowDown'?1:-1)));as.forEach((a,i)=>a.classList.toggle('sel',i===sel));as[sel]&&as[sel].scrollIntoView({block:'nearest'})}
if(e.key==='Enter'&&as[sel]){location.hash=as[sel].getAttribute('href');closeS()}});
// ===== клікабельні схеми =====
document.querySelectorAll('figure.diagram').forEach(f=>{let c=f.nextElementSibling;while(c&&!c.classList.contains('ctrls'))c=c.nextElementSibling;if(!c)return;
const cap=f.querySelector('figcaption');if(cap)cap.insertAdjacentHTML('afterbegin','<span class="hs-note">👆 Натисніть на номер, щоб відкрити опис. </span>');
f.querySelector('svg').addEventListener('click',e=>{const t=e.target;let num=null;if(t.tagName==='text')num=t.textContent;else if(t.tagName==='circle'&&t.nextElementSibling&&t.nextElementSibling.tagName==='text')num=t.nextElementSibling.textContent;if(!num||!/^\d+$/.test(num))return;
const v=+num;const card=[...c.querySelectorAll('.ctrl')].find(k=>{const cn=k.querySelector('.cn');if(!cn)return false;const m=cn.textContent.split(/[–-]/).map(Number);return m.length>1?v>=m[0]&&v<=m[1]:m[0]===v});
if(card){if(!card.id)card.id='c'+Math.random().toString(36).slice(2,8);location.hash=card.id}})});
// ===== пресети =====
const favs=new Set(JSON.parse(S.get('photo:fav')||'[]'));
document.querySelectorAll('.preset').forEach(p=>{p.querySelector('.p-head').addEventListener('click',()=>{p.classList.toggle('open');p.querySelector('.p-head').setAttribute('aria-expanded',p.classList.contains('open'))});
const fb=p.querySelector('.fav');const id=fb.dataset.fav;const sync=()=>{fb.classList.toggle('on',favs.has(id));fb.textContent=favs.has(id)?'★ В обраному':'☆ В обране'};sync();
fb.addEventListener('click',()=>{favs.has(id)?favs.delete(id):favs.add(id);S.set('photo:fav',JSON.stringify([...favs]));sync()})});
let cat='all';const ps=document.querySelector('.psearch');
function filt(){const q=(ps.value||'').toLowerCase().trim();let any=false;document.querySelectorAll('.preset').forEach(p=>{const okC=cat==='all'||(cat==='fav'?favs.has(p.querySelector('.fav').dataset.fav):p.dataset.tags.split(' ').includes(cat));const okQ=!q||p.textContent.toLowerCase().includes(q);p.hidden=!(okC&&okQ);if(!p.hidden)any=true});document.querySelector('.pempty').hidden=any}
document.querySelectorAll('.pchips button').forEach(b=>b.addEventListener('click',()=>{cat=b.dataset.cat;document.querySelectorAll('.pchips button').forEach(x=>x.classList.toggle('on',x===b));filt()}));if(ps)ps.addEventListener('input',filt);
// ===== тренажер =====
let score=0;const qs=document.getElementById('qs');
document.querySelectorAll('.qz').forEach(z=>z.querySelectorAll('.qo button').forEach(b=>b.addEventListener('click',()=>{if(z.dataset.done)return;z.dataset.done=1;const ok=b.dataset.ok==='1';b.classList.add(ok?'ok':'bad');if(ok){score++;qs.textContent=score}else z.querySelector('[data-ok="1"]').classList.add('ok');z.querySelector('.qw').hidden=false})));
const qr=document.querySelector('.qreset');if(qr)qr.onclick=()=>{score=0;qs.textContent=0;document.querySelectorAll('.qz').forEach(z=>{delete z.dataset.done;z.querySelectorAll('button').forEach(b=>b.classList.remove('ok','bad'));z.querySelector('.qw').hidden=true})};
// ===== сонце =====
const rad=Math.PI/180,dayMs=864e5,J1970=2440588,J2000=2451545,e=rad*23.4397;
function toDays(d){return d.valueOf()/dayMs-0.5+J1970-J2000}function fromJ(j){return new Date((j+0.5-J1970)*dayMs)}
function sunTimes(date,lat,lng){const lw=rad*-lng,phi=rad*lat,d=toDays(date),n=Math.round(d-0.0009-lw/(2*Math.PI)),ds=0.0009+lw/(2*Math.PI)+n,M=rad*(357.5291+0.98560028*ds),C=rad*(1.9148*Math.sin(M)+0.02*Math.sin(2*M)+0.0003*Math.sin(3*M)),L=M+C+rad*102.9372+Math.PI,dec=Math.asin(Math.sin(e)*Math.sin(L)),Jn=J2000+ds+0.0053*Math.sin(M)-0.0069*Math.sin(2*L);
const t={noon:fromJ(Jn)};[['r6',-6],['r4',-4],['r0',-0.833],['g6',6]].forEach(([k,h])=>{const w=Math.acos((Math.sin(h*rad)-Math.sin(phi)*Math.sin(dec))/(Math.cos(phi)*Math.cos(dec)));const a=0.0009+(w+lw)/(2*Math.PI)+n;const Js=J2000+a+0.0053*Math.sin(M)-0.0069*Math.sin(2*L);t['s'+k]=fromJ(Js);t['m'+k]=fromJ(Jn-(Js-Jn))});return t}
const tf=d=>isNaN(d)?'—':d.toLocaleTimeString('uk-UA',{hour:'2-digit',minute:'2-digit'});
const sunEl=document.getElementById('sun');
function sunSummary(lat,lng,date){const t=sunTimes(date,lat,lng);return t}
if(sunEl){const C=JSON.parse(sunEl.dataset.cities);const saved=JSON.parse(S.get('photo:city')||'null');
sunEl.innerHTML='<div class="row"><div><label class="small" style="color:#BDB8CC">Місто</label><br><select id="sc">'+C.map((c,i)=>'<option value="'+i+'">'+c[0]+'</option>').join('')+'<option value="geo">📍 Моє місце</option></select></div><div><label class="small" style="color:#BDB8CC">Дата</label><br><input type="date" id="sd"></div><button type="button" id="sg">📍 Визначити моє місце</button></div><div class="bar" id="sbar"></div><div class="ticks"><span>00</span><span>06</span><span>12</span><span>18</span><span>24</span></div><div class="ev" id="sev"></div>';
const sc=document.getElementById('sc'),sd=document.getElementById('sd');sd.valueAsDate=new Date();let pos=saved&&saved.lat?saved:{lat:C[0][1],lng:C[0][2],i:0};if(saved&&saved.i!=null)sc.value=saved.i;else if(saved)sc.value='geo';
function draw(){const [y,mo,da]=sd.value.split('-').map(Number);const date=new Date(y,mo-1,da,12);const t=sunTimes(date,pos.lat,pos.lng);const day0=new Date(y,mo-1,da).getTime();const P=d=>Math.max(0,Math.min(100,(d-day0)/864e5*100));
const seg=(a,b,c)=>isNaN(a)||isNaN(b)?'':'<i style="left:'+P(a)+'%;width:'+(P(b)-P(a))+'%;background:'+c+'"></i>';
document.getElementById('sbar').innerHTML=seg(t.mr0,t.sr0,'#3B5B8F')+seg(t.mr6,t.mr4,'#3D5BD9')+seg(t.mr4,t.mg6,'#F0A030')+seg(t.sg6,t.sr4,'#F0A030')+seg(t.sr4,t.sr6,'#3D5BD9')+seg(t.mg6,t.sg6,'#6E8FC8');
document.getElementById('sev').innerHTML=[['🔵 Ранкова блакитна',t.mr6,t.mr4],['🟠 Ранкова золота',t.mr4,t.mg6],['🟠 Вечірня золота',t.sg6,t.sr4],['🔵 Вечірня блакитна',t.sr4,t.sr6]].map(([n,a,b])=>'<div><small>'+n+'</small><b>'+tf(a)+' – '+tf(b)+'</b></div>').join('')+'<div><small>🌅 Схід</small><b>'+tf(t.mr0)+'</b></div><div><small>🌇 Захід</small><b>'+tf(t.sr0)+'</b></div><div><small>☀️ Сонце найвище</small><b>'+tf(t.noon)+'</b></div>'}
function geo(){if(!navigator.geolocation)return alert('Геолокація недоступна');navigator.geolocation.getCurrentPosition(p=>{pos={lat:p.coords.latitude,lng:p.coords.longitude};S.set('photo:city',JSON.stringify(pos));sc.value='geo';draw();tile()},()=>{})}
sc.onchange=()=>{if(sc.value==='geo')return geo();const c=C[+sc.value];pos={lat:c[1],lng:c[2],i:+sc.value};S.set('photo:city',JSON.stringify(pos));draw();tile()};sd.onchange=draw;document.getElementById('sg').onclick=geo;draw();
function tile(){const t=sunTimes(new Date(),pos.lat,pos.lng);const el=document.getElementById('sun-tile');if(el)el.textContent='Сьогодні ввечері: '+tf(t.sg6)+' – '+tf(t.sr4)+(pos.i!=null?' ('+C[pos.i][0]+')':'')}tile()}
// прогрес на плитці
const pt=document.getElementById('prog-tile');if(pt){let d=0;for(let i=1;i<=14;i++)if(S.get('photo:day'+i)==='1')d++;if(d)pt.textContent='Пройдено днів: '+d+' з 14'}
// ===== лабораторія світла =====
const lab=document.getElementById('llab');
if(lab){const PR=__LIGHT__;
lab.innerHTML='<div><canvas id="lc" width="440" height="360"></canvas><div class="lt" id="ltxt"></div></div><div><div class="lp">'+PR.map((p,i)=>'<button type="button" data-i="'+i+'">'+p[1]+'</button>').join('')+'</div>'+
'<label>Напрямок (навколо людини) <output id="o-az"></output></label><input type="range" id="l-az" min="-180" max="180" value="70">'+
'<label>Висота джерела <output id="o-el"></output></label><input type="range" id="l-el" min="-60" max="85" value="10">'+
'<label>М\'якість (розмір джерела) <output id="o-so"></output></label><input type="range" id="l-so" min="0" max="100" value="80">'+
'<label>Колір світла <output id="o-k"></output></label><input type="range" id="l-k" min="1900" max="9000" step="100" value="5600">'+
'<label>Рефлектор з тіньового боку <output id="o-rf"></output></label><input type="range" id="l-rf" min="0" max="100" value="0">'+
'<label>Баланс білого в камері</label><select id="l-wb"><option value="auto">AWB (авто)</option><option value="5500">Daylight 5500 K</option><option value="3200">Incandescent 3200 K</option><option value="6500">Cloudy 6500 K</option></select>'+
'<label>Експокорекція <output id="o-ev"></output></label><input type="range" id="l-ev" min="-2.1" max="2.1" step="0.3" value="0"></div>';
const cv=document.getElementById('lc'),cx=cv.getContext('2d'),W=cv.width,H=cv.height,img=cx.createImageData(W,H);
function kel(k){k/=100;let r,g,b;if(k<=66){r=255;g=99.47*Math.log(k)-161.12;b=k<=19?0:138.52*Math.log(k-10)-305.04}else{r=329.7*Math.pow(k-60,-0.1332);g=288.12*Math.pow(k-60,-0.0755);b=255}const c=x=>Math.max(0,Math.min(255,x))/255;return[c(r),c(g),c(b)]}
const $=id=>document.getElementById(id);
function render(){const az=+$('l-az').value*rad,el=+$('l-el').value*rad,soft=+$('l-so').value/100,K=+$('l-k').value,rf=+$('l-rf').value/100,ev=+$('l-ev').value,wbs=$('l-wb').value;
$('o-az').textContent=$('l-az').value+'°';$('o-el').textContent=$('l-el').value+'°';$('o-so').textContent=soft<.3?'жорстке':soft>.65?'м\'яке':'середнє';$('o-k').textContent=K+' K';$('o-rf').textContent=rf?Math.round(rf*100)+'%':'немає';$('o-ev').textContent=(ev>0?'+':'')+ev.toFixed(1)+' EV';
const lx=Math.sin(az)*Math.cos(el),ly=-Math.sin(el),lz=Math.cos(az)*Math.cos(el);const fx=-Math.sin(az)*.9,fy=-.1,fz=Math.cos(az)*.4+.5,fl=Math.hypot(fx,fy,fz);
const lc=kel(K);const wb=wbs==='auto'?kel(5500+(K-5500)*.75):kel(+wbs);const tint=[lc[0]/wb[0],lc[1]/wb[1],lc[2]/wb[2]];const m=Math.max(...tint);for(let i=0;i<3;i++)tint[i]/=m;
const gain=Math.pow(2,ev)*1.05,w=soft*.95,sh=1-soft*.75;
const hx=220,hy=165,hrx=82,hry=104,nxC=220,nyC=180,nrx=11,nry=24;
const offN=[-lx*18/Math.max(.3,Math.abs(lz)),-ly*18/Math.max(.3,Math.abs(lz))];const offH=[-lx*70,-ly*70];
const d=img.data;let p=0;
function lit(nx,ny,nz,base,shadow){let dif=(nx*lx+ny*ly+nz*lz+w)/(1+w);dif=Math.max(0,dif)*shadow;let fill=rf*.55*Math.max(0,(nx*fx+ny*fy+nz*fz)/fl*.5+.5);
let rim=0;if(lz<0){const pl=Math.hypot(lx,ly)+1e-3;rim=Math.pow(Math.max(0,1-nz),2.2)*Math.max(0,(nx*lx+ny*ly)/pl)*(-lz+.25)*1.6}
let spec=0;if(soft<.5&&lz>-.2){const hz=nz*2*(nx*lx+ny*ly+nz*lz)-lz;spec=Math.pow(Math.max(0,hz),40)*(.5-soft)*.6}
const v=(dif*.95+fill+rim+.07)*gain;return[base[0]*v*tint[0]+spec*255,base[1]*v*tint[1]+spec*255,base[2]*v*tint[2]+spec*255]}
const skin=[236,186,156],hair=[70,48,36],shirt=[70,96,140],wall=[150,146,140];
for(let y=0;y<H;y++)for(let x=0;x<W;x++){let c;
let ex=(x-hx)/hrx,ey=(y-hy)/hry,r2=ex*ex+ey*ey;
let bx=(x-220)/170,by=(y-395)/120,b2=bx*bx+by*by;
if(r2<1){const nz=Math.sqrt(1-r2);let nx=ex,ny=ey;let base=skin;
if(ey<-.45+0.25*ex*ex)base=hair;
let shadow=1;const ux=(x-offN[0]-nxC)/nrx,uy=(y-offN[1]-nyC)/nry;const un=ux*ux+uy*uy;if(lz>-.2&&un<1.6)shadow*=sh+(1-sh)*Math.min(1,Math.max(0,(un-.6)/1));
const qx=(x-nxC)/nrx,qy=(y-nyC)/nry,q2=qx*qx+qy*qy;if(q2<1){const k=Math.sqrt(1-q2);nx=nx*.4+qx*.6;ny=ny*.4+qy*.6;const nz2=nz*.4+k*.6;const L=Math.hypot(nx,ny,nz2);c=lit(nx/L,ny/L,nz2/L,base,1)}
else{for(const [ox,oy] of [[-30,-12],[30,-12]]){const eh=((x-hx-ox)/16)**2+((y-hy-oy)/9)**2;if(eh<1){shadow*=sh*.9+.1;}}
const brow=(y<hy-28&&y>hy-48&&Math.abs(Math.abs(x-hx)-30)<20);if(brow&&lz>0&&ly<-0.2){}c=lit(nx,ny,nz,base,shadow)}
const ex1=((x-hx+30)/9)**2+((y-hy+12)/5)**2,ex2=((x-hx-30)/9)**2+((y-hy+12)/5)**2;if(ex1<1||ex2<1)c=[c[0]*.25,c[1]*.25,c[2]*.25];
const mo=((x-hx)/24)**2+((y-hy-48)/4)**2;if(mo<1)c=[c[0]*.7,c[1]*.45,c[2]*.45]}
else if(b2<1&&y>hy+60){const nz=Math.sqrt(1-b2);c=lit(bx,by,nz,shirt,1)}
else{let shadow=1;if(lz>.05){const sx=(x-hx-offH[0])/(hrx*1.05),sy=(y-hy-offH[1])/(hry*1.05),s2=sx*sx+sy*sy;const edge=.08+soft*.9;if(s2<1+edge)shadow=sh*.85+(1-sh*.85)*Math.min(1,Math.max(0,(s2-1+edge)/(2*edge)))}
const wl=(Math.max(0,lz*.6+.35)+ (lz<0?.35:0))*shadow+.08;const gx=1-Math.abs(x-W/2)/W*.3;const v=wl*gx*gain;c=[wall[0]*v*tint[0],wall[1]*v*tint[1],wall[2]*v*tint[2]];
if(lz<-.3){const gl=Math.exp(-(((x-hx)/150)**2+((y-hy)/170)**2))*(-lz)*120*gain;c=[c[0]+gl*tint[0],c[1]+gl*tint[1],c[2]+gl*tint[2]]}}
d[p++]=Math.min(255,c[0]);d[p++]=Math.min(255,c[1]);d[p++]=Math.min(255,c[2]);d[p++]=255}
cx.putImageData(img,0,0);cx.fillStyle='rgba(255,255,255,.7)';cx.font='12px Inter,sans-serif';cx.fillText('ДЕМО-модель',W-88,18);
const A=Math.abs(+$('l-az').value),E=+$('l-el').value;let name,why;
if(E>60){name='Світло згори';why='Тіні в очницях і під носом. Обличчя «втомлене». Так світять полуденне сонце і стельова лампа. Рішення: тінь, вікно, відбивач знизу.'}
else if(E<-20){name='Світло знизу';why='Неприродне для нас світло, бо в природі воно майже не трапляється. Тому обличчя здається моторошним. Інколи так світить сніг або вода (тоді це м\'яке заповнення).'}
else if(A<20){name='Фронтальне';why='Тіні ховаються за обличчям, тож воно виглядає рівним і пласким. Добре видно риси, але мало об\'єму.'}
else if(A<60){name='Під 45° (рембрандтівське)';why='Одна щока в світлі, друга в тіні, але на ній світлий трикутник. Найуніверсальніше портретне світло: об\'єм і м\'якість.'}
else if(A<110){name='Бокове';why='Обличчя ділиться на світлу й темну половини. Видно фактуру шкіри. Драма, характер.'}
else if(A<150){name='Ззаду-збоку';why='Світлий контур щоки й волосся, а обличчя переважно в тіні. Додайте рефлектор, щоб відкрити очі.'}
else{name='Контрове';why='Світиться контур голови й волосся. Камера темнить обличчя, тож додайте +1 EV або рефлектор спереду.'}
const hard=soft<.3?'<b>Жорстке</b>: маленьке або далеке джерело (сонце, гола лампа, спалах) дає різку межу тіні.':soft>.65?'<b>М\'яке</b>: велике близьке джерело (вікно, хмари, софтбокс) дає плавний перехід, і шкіра виглядає гладкою.':'<b>Середнє</b>: межа тіні помітна, але не різка.';
const col=K<3300?'<b>Тепле</b> (≈'+K+' K): лампи, свічки, захід сонця.':K>6200?'<b>Холодне</b> (≈'+K+' K): тінь, похмуре небо, ранкові сутінки.':'<b>Нейтральне</b> (≈'+K+' K): денне світло.';
const wbt=wbs==='auto'?'AWB частково нейтралізує колір і залишає трохи «атмосфери».':'Фіксований WB '+wbs+' K: якщо світло тепліше, кадр стане жовтим, якщо холодніше — синім.';
$('ltxt').innerHTML='<b>'+name+'.</b> '+why+'<br>'+hard+'<br>'+col+' '+wbt+(rf?'<br><b>Рефлектор</b> повертає світло в тінь і зменшує контраст.':'')+(cur!=null?'<hr style="border-color:#333">'+PR[cur][7]:'')}
let cur=1;function setP(i){cur=i;const p=PR[i];$('l-az').value=p[2];$('l-el').value=p[3];$('l-so').value=Math.round(p[4]*100);$('l-k').value=p[5];$('l-rf').value=Math.round(p[6]*100);lab.querySelectorAll('.lp button').forEach((b,j)=>b.classList.toggle('on',j===i));render()}
lab.querySelectorAll('.lp button').forEach(b=>b.addEventListener('click',()=>setP(+b.dataset.i)));
lab.querySelectorAll('input,select').forEach(x=>x.addEventListener('input',()=>{cur=null;lab.querySelectorAll('.lp button').forEach(b=>b.classList.remove('on'));render()}));setP(1)}
})();
"""


def vcam_svg():
    s = svg.scene(f=2.8, ss=1 / 125, iso=200, focal=50, ev=0.01, w=640)
    return s.replace('<figure class="scene">', '').replace('</figure>', '')


def navhtml():
    g = ""
    for title, items in NAV:
        g += f"<h6>{title}</h6>" + "".join(f'<a href="#{i}"><span>{e}</span>{t}</a>' for i, e, t in items)
    return f'''<nav class="side"><div class="brand">📷 Фотокурс</div><div class="sub">Sony A7 IV · Tamron 28–75 G2</div>
<div class="prog"><i></i></div><div class="sub" id="progt"></div>{g}
<div class="dl"><a href="sony-a7iv-course.pdf" download><span>⬇</span>PDF курсу (iPad / друк)</a><a href="cheatsheets.pdf" download><span>⬇</span>PDF шпаргалок</a><a href="../"><span>←</span>Усі курси</a></div></nav>'''


def shell(title, body, nav=True):
    from c8 import LIGHT_PRESETS
    import json
    js2 = JS2.replace("__ORDER__", json.dumps(ORDER)).replace("__LIGHT__", json.dumps(LIGHT_PRESETS, ensure_ascii=False))
    head = f'''<!DOCTYPE html><html lang="uk"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<meta name="theme-color" content="#1D1B26"><title>{title}</title><link rel="icon" type="image/svg+xml" href="../favicon.svg">
<link href="https://fonts.googleapis.com/css2?family=Golos+Text:wght@400;500;600;700&family=Unbounded:wght@800&display=swap" rel="stylesheet">
<style>{CSS}{CSS2 if nav else ""}</style></head><body>'''
    if not nav:
        return head + f'<main style="padding:24px">{body}</main></body></html>'
    top = '''<div class="topbar"><button type="button" data-nav aria-label="Меню" class="burger">☰</button><div class="crumb"></div>
<button type="button" class="sbtn" data-search>🔎 <span>Пошук у курсі</span><kbd>/</kbd></button><a class="tb pdf" href="sony-a7iv-course.pdf" download>⬇ PDF</a></div>'''
    bbar = '''<div class="bbar"><a href="#home"><span>🏠</span>Головна</a><a href="#shoot"><span>📸</span>Знімати</a><a href="#light"><span>💡</span>Світло</a><button type="button" data-search><span>🔎</span>Пошук</button><button type="button" data-nav><span>☰</span>Зміст</button></div>'''
    srch = '<div class="srch" role="dialog" aria-label="Пошук"><div class="sb"><input type="search" placeholder="Що шукаємо? Кнопка, меню, сюжет, термін…"><div class="res"></div></div></div>'
    return head + f'''<div class="layout">{navhtml()}<div class="content">{top}<main id="top">{body}</main></div></div>{bbar}{srch}
<script>const VCAM_SVG={vcam_svg()!r};</script><script>{JS}</script><script>{js2}</script></body></html>'''


COVER = COVER.replace('<header class="cover">', '<header class="cover print-only">')
TOC_PRINT = '<section class="toc-print"><h2>Зміст</h2><ol style="font-size:12.5pt;line-height:1.9">' + "".join(
    f"<li>{t}</li>" for t in ["Як користуватися курсом", "⚡ Йду знімати: 27 сюжетів і базові налаштування 1·2·3", "💡 Лабораторія світла"] +
    [("Модуль " + n + ". " if n.isdigit() else "Додаток " + n + ". ") + t for i, n, t in TOC] + ["🧰 Інструменти: золота година, тренажер, застосунки"]) + '</ol></section>'

body = COVER + TOC_PRINT + HOME + INTRO + SHOOT + LIGHT + "".join([M1, M2, M3, M4, M5X, M6, M7, M8, M9, M10, M11, M12, M13, M14, M15, APXA, APXB]) + TOOLS
open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(shell("Фотокурс: Sony A7 IV + Tamron 28–75 G2", body))

ALL_SHEETS = SHEETS + [sheet(t, b) for t, b in EXTRA_SHEETS]
cs_cover = '''<header class="cover" style="padding:34px"><div class="tag">Шпаргалки фотографа</div><h1 style="font-size:38px">Sony A7 IV · Tamron 28–75 G2</h1><p style="color:#DCD6EA">16 сторінок для друку або телефону. Повний курс: <a style="color:#FFB287" href="index.html">index.html</a></p></header>'''
open(os.path.join(OUT, "cheatsheets.html"), "w", encoding="utf-8").write(
    shell("Шпаргалки: Sony A7 IV + Tamron 28–75 G2", cs_cover + '<div class="sheets">' + "".join(ALL_SHEETS) + '</div>', nav=False))
print("HTML:", os.path.getsize(os.path.join(OUT, "index.html")) // 1024, "KB")

if "--pdf" in sys.argv:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome") if os.path.exists("/usr/bin/google-chrome") else p.chromium.launch()
        pg = b.new_page()
        pg.route(re.compile(r"https?://fonts\.(googleapis|gstatic)\.com/.*"), lambda r: r.abort())
        foot = '<div style="font-size:8px;color:#888;width:100%;text-align:center;font-family:Inter,sans-serif">Фотокурс · Sony A7 IV + Tamron 28–75 G2 · <span class="pageNumber"></span> / <span class="totalPages"></span></div>'
        for src, dst in (("index.html", "sony-a7iv-course.pdf"), ("cheatsheets.html", "cheatsheets.pdf")):
            pg.goto("file://" + os.path.join(OUT, src), wait_until="load")
            pg.emulate_media(media="print")
            pg.pdf(path=os.path.join(OUT, dst), format="A4", print_background=True, display_header_footer=True,
                   header_template="<div></div>", footer_template=foot, margin={"top": "14mm", "bottom": "16mm", "left": "12mm", "right": "12mm"})
            print("PDF:", dst, os.path.getsize(os.path.join(OUT, dst)) // 1024, "KB")
        b.close()
