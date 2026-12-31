"""Pone (idempotente) el tema de Año Nuevo en un dashboard: fuegos artificiales suaves y gorro de fiesta sobre el logo (o 🎉).
Quita el tema navideño si estaba. Uso: python3 poner_anio_nuevo.py archivo.html ..."""
import re, sys
B = "<!--anionuevo-->"; E = "<!--/anionuevo-->"
JS = r"""<script>(function(){if(document.getElementById("ny-fx"))return;
var HOY=new Date();if(HOY>=new Date(2027,1,1)){meses(HOY.getMonth(),HOY.getDate());return}
if(HOY>=new Date(2027,0,12)){meses(0,HOY.getDate());return}
if(HOY>=new Date(2027,0,1)){reyes();return}
function reyes(){
 var d=document,calm=matchMedia("(prefers-reduced-motion:reduce)").matches;
 function el(t,id,css){var e=d.createElement(t);e.id=id;e.className="ny";e.setAttribute("aria-hidden","true");e.style.cssText=css+";pointer-events:none";d.body.appendChild(e);return e}
 var st=d.createElement("style");st.textContent="@media print{.ny{display:none!important}}@keyframes ryW{from{transform:translateX(-420px)}to{transform:translateX(100vw)}}@keyframes ryB{50%{transform:translateY(-4px)}}@keyframes ryS{0%,100%{opacity:.75}50%{opacity:1}}@keyframes ryT{0%,100%{opacity:.15}50%{opacity:1}}"+(calm?".ny *,.ny{animation:none!important}":"");d.head.appendChild(st);
 var sk="";for(var i=0;i<70;i++){var r=(i%7==0)?2.2:1.2;sk+='<i style="position:absolute;left:'+(Math.random()*100)+'%;top:'+(Math.random()*75)+'%;width:'+r*2+'px;height:'+r*2+'px;border-radius:50%;background:'+(i%3?"#ffd54a":"#8fc7ff")+';box-shadow:0 0 6px currentColor;color:#ffd54a;animation:ryT '+(2+Math.random()*3)+'s '+(Math.random()*3)+'s infinite"></i>'}
 el("div","ny-fx","position:fixed;inset:0;z-index:9995;overflow:hidden").innerHTML=sk;
 el("div","ny-star","position:fixed;right:8%;top:6px;width:170px;z-index:9996;animation:ryS 2.5s infinite;filter:drop-shadow(0 0 14px #ffd54a)").innerHTML='<svg viewBox="0 0 170 110" width="100%"><defs><linearGradient id="ryg"><stop offset="0" stop-color="#ffd54a" stop-opacity="0"/><stop offset="1" stop-color="#ffd54a"/></linearGradient></defs><path d="M0 96 L122 36 L128 50 Z" fill="url(#ryg)"/><path d="M125 2 L132 33 L166 42 L132 50 L125 100 L118 50 L86 42 L118 33 Z" fill="#ffe27a"/><path d="M105 22 L126 40 L146 22 L128 43 L146 64 L125 46 L105 64 L122 43Z" fill="#fff6c8"/></svg>';
 function rey(x,manto,corona,regalo,piel,barba){piel=piel||"#e8b98a";barba=barba||"#fff";return '<g transform="translate('+x+' 0)"><g style="animation:ryB 1.2s '+(x/300)+'s infinite"><path d="M30 70 Q22 70 20 88 L16 118 M42 74 L46 118 M70 74 L66 118 M82 70 Q90 90 92 118" stroke="#b9803f" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M22 72 Q24 52 40 56 Q52 34 66 56 Q80 56 86 68 Q84 80 56 80 Q28 82 22 72Z" fill="#d29a55"/><path d="M82 68 Q100 66 100 38 Q102 28 114 32 L116 40 L106 42 Q108 76 84 78Z" fill="#d29a55"/><circle cx="106" cy="35" r="1.8" fill="#3b2410"/><path d="M40 52 L52 22 L64 54 Z" fill="'+manto+'"/><circle cx="52" cy="20" r="8" fill="'+piel+'"/><path d="M45 25 Q52 40 59 25 Q52 30 45 25Z" fill="'+barba+'"/><path d="M43 14 L43 3 L48 9 L52 1 L56 9 L61 3 L61 14Z" fill="'+corona+'"/><rect x="62" y="38" width="12" height="11" rx="2" fill="'+regalo+'"/><path d="M68 38 V49" stroke="#fff" stroke-width="2"/></g></g>'}
 el("div","ny-dunas","position:fixed;left:0;right:0;bottom:0;height:46px;z-index:9996;opacity:.85").innerHTML='<svg viewBox="0 0 1200 46" width="100%" height="46" preserveAspectRatio="none"><path d="M0 30 Q150 2 320 28 T680 26 T1000 24 T1200 22 V46 H0Z" fill="#c9913f"/><path d="M0 42 Q220 20 460 40 T900 36 T1200 38 V46 H0Z" fill="#e2b261"/></svg>';
 el("div","ny-reyes","position:fixed;left:0;bottom:14px;width:380px;max-width:60vw;z-index:9997;"+(calm?"left:12px":"animation:ryW 45s linear infinite")).innerHTML='<svg viewBox="0 0 390 122" width="100%">'+rey(0,"#c62828","#ffd54a","#2e7d32")+rey(130,"#2e7d32","#ffd54a","#c62828","#d9a066","#8a5a2a")+rey(260,"#6a3fb5","#ffd54a","#1565c0","#5c3a21","#1d120a")+'</svg>';
 el("div","ny-msg","position:fixed;right:14px;bottom:56px;z-index:9998;padding:10px 20px;border-radius:999px;font:800 18px system-ui,sans-serif;color:#fff;background:linear-gradient(90deg,#1b2a6b,#6a3fb5,#c9913f);box-shadow:0 6px 22px rgba(255,213,74,.45);text-shadow:0 1px 3px rgba(0,0,0,.45)").textContent="👑 ¡Felices Reyes! ⭐";
 var h=el("div","ny-corona","position:absolute;z-index:9997;width:38px");h.innerHTML='<svg viewBox="0 0 60 44" width="100%"><path d="M4 40 L4 8 L18 22 L30 2 L42 22 L56 8 L56 40Z" fill="#ffd54a" stroke="#b8860b" stroke-width="2"/><circle cx="30" cy="30" r="5" fill="#c62828"/></svg>';
 function corona(){var L=[].slice.call(d.images).filter(function(i){var r=i.getBoundingClientRect();return r.width>=28&&r.width<=320&&r.height>=20&&r.top+scrollY<300})[0];if(!L||d.querySelector("img[data-nohat]")){h.style.display="none";return}var r=L.getBoundingClientRect();h.style.display="";h.style.left=(r.left+scrollX-8)+"px";h.style.top=Math.max(0,r.top+scrollY-20)+"px"}
 guirnalda("corona",["#ffd54a","#c62828","#6a3fb5","#2e9e4f"]);
 corona();addEventListener("resize",corona);setInterval(corona,3000);
}
var C=["#ffd700","#e8e8f0","#d4af37","#c0c4d0","#fff1a8","#ffffff"];
function el(t,id,css){var e=document.createElement(t);if(id)e.id=id;e.className="ny";e.setAttribute("aria-hidden","true");e.style.cssText=css;document.body.appendChild(e);return e}
var st=document.createElement("style");st.textContent="@media print{.ny{display:none!important}}";document.head.appendChild(st);
var c=el("canvas","ny-fx","position:fixed;left:0;top:0;width:100%;height:100%;pointer-events:none;z-index:9998");
var g="";for(var i=0;i<160;i++)g+='<path d="M'+i*50+' 4 h42 l-21 30 z" fill="'+C[i%6]+'"/>';
el("div","ny-flags","position:fixed;left:0;right:0;top:0;height:18px;overflow:hidden;pointer-events:none;z-index:9996").innerHTML='<svg width="5333" height="24" viewBox="0 0 8000 36"><path d="M0 4 H8000" stroke="#ffcb05" stroke-width="3"/>'+g+'</svg>';
el("div","ny-msg","position:fixed;left:0;right:0;bottom:8px;text-align:center;pointer-events:none;z-index:9997").innerHTML='<div style="display:inline-block;font:900 clamp(30px,5vw,58px)/1.05 Georgia,serif;letter-spacing:.03em;background:linear-gradient(100deg,#8a6a12,#ffd700 18%,#fff6c2 30%,#d4af37 45%,#f2f2f7 60%,#b9bdc9 70%,#ffd700 85%,#8a6a12);background-size:220% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 2px 1px rgba(0,0,0,.75)) drop-shadow(0 0 14px rgba(255,215,0,.55));animation:nyOro 4s linear infinite">✦ ¡Feliz 2027! ✦</div>';
st.textContent+="@keyframes nyOro{to{background-position:-220% 0}}@keyframes nyT{50%{opacity:.15;transform:scale(.5)}}@media (prefers-reduced-motion:reduce){.ny *{animation:none!important}}";
var br="";for(var j=0;j<46;j++){var z=8+Math.random()*14;br+='<svg width="'+z+'" height="'+z+'" viewBox="0 0 20 20" style="position:absolute;left:'+(Math.random()*98)+'%;top:'+(Math.random()*92)+'%;animation:nyT '+(1.4+Math.random()*2.5)+'s '+(-Math.random()*3)+'s infinite"><path d="M10 0L12 8L20 10L12 12L10 20L8 12L0 10L8 8Z" fill="'+C[j%6]+'"/></svg>'}
el("div","ny-brillos","position:fixed;inset:0;overflow:hidden;pointer-events:none;z-index:9995").innerHTML=br;
function copa(t){var b="";for(var i=0;i<7;i++)b+='<circle cx="'+(20+i*3.4)+'" cy="50" r="'+(1+i%3*.6)+'" fill="#fff"><animate attributeName="cy" values="52;22" dur="'+(1+i*.23)+'s" repeatCount="indefinite"/></circle>';
return '<g transform="'+t+'"><path d="M16 14 H46 Q46 58 31 60 Q16 58 16 14Z" fill="rgba(225,228,240,.35)" stroke="#d9dde8" stroke-width="2"/><path d="M17 24 H45 Q44 56 31 58 Q18 56 17 24Z" fill="#ffcf40"/><ellipse cx="31" cy="24" rx="14" ry="3" fill="#fff3b0"/>'+b+'<path d="M31 60 V92 M18 94 H44" stroke="#d9dde8" stroke-width="4" stroke-linecap="round"/></g>'}
st.textContent+="@keyframes nyL{0%,60%,100%{transform:rotate(0)}75%{transform:rotate(9deg)}}@keyframes nyR{0%,60%,100%{transform:rotate(0)}75%{transform:rotate(-9deg)}}#ny-copas .l{animation:nyL 2.4s infinite;transform-origin:35px 100px}#ny-copas .r{animation:nyR 2.4s infinite;transform-origin:95px 100px}@media (prefers-reduced-motion:reduce){#ny-copas g{animation:none!important}}@media (max-width:700px){#ny-copas{display:none}}";
el("div","ny-copas","position:fixed;left:10px;bottom:6px;width:96px;pointer-events:none;z-index:9997;filter:drop-shadow(0 4px 8px rgba(0,0,0,.35))").innerHTML='<svg viewBox="0 0 130 104" width="100%" style="overflow:visible"><g class="l">'+copa("translate(4 4) rotate(10 31 60)")+'</g><g class="r">'+copa("translate(64 4) rotate(-10 31 60)")+'</g><text x="65" y="12" text-anchor="middle" font-size="18">✨</text></svg>';
var HAT='<svg viewBox="0 0 100 100" width="100%"><path d="M50 10 L84 88 Q50 99 16 88 Z" fill="#d4af37"/><path d="M38 38 L66 46 M29 59 L75 72" stroke="#e8e8f0" stroke-width="8"/><circle cx="50" cy="11" r="11" fill="#ffd700"/></svg>';
var h=el("div",null,"position:absolute;pointer-events:none;z-index:9997");
function hat(){if(document.querySelector("img[data-nohat]")){h.style.display="none";return}var L=[].slice.call(document.images).filter(function(i){var r=i.getBoundingClientRect();return r.width>=28&&r.width<=320&&r.height>=20&&r.top+scrollY<300})[0];
 if(L){var r=L.getBoundingClientRect(),w=Math.max(28,Math.min(46,r.width*.5));h.innerHTML=HAT;h.style.display="";h.style.width=w+"px";h.style.left=(r.left+scrollX-w*.35)+"px";h.style.top=Math.max(0,r.top+scrollY-w*.6)+"px";h.style.fontSize=""}
 else{h.style.display="none"}}
hat();addEventListener("load",hat);addEventListener("resize",hat);setTimeout(hat,800);setInterval(hat,3000);
if(matchMedia("(prefers-reduced-motion:reduce)").matches)return;
var x=c.getContext("2d"),W,H,P=[],F=[],n=0;function rs(){W=c.width=innerWidth;H=c.height=innerHeight}rs();addEventListener("resize",rs);
var R=[];function rocket(){R.push({x:W*(.06+Math.random()*.88),y:H,t:H*(.06+Math.random()*.45),k:C[Math.random()*6|0]})}
function boom(cx,cy){var k=C[Math.random()*6|0],k2=C[Math.random()*6|0];for(var i=0;i<80;i++){var a=i/80*6.283,v=(i%2?1.6:2.8)+Math.random();P.push({x:cx,y:cy,u:Math.cos(a)*v,v:Math.sin(a)*v,l:1,k:i%2?k2:k})}}
for(var i=0;i<60;i++)F.push({x:Math.random()*W,y:Math.random()*H,v:.6+Math.random(),s:Math.random()*6.28,k:C[i%6],w:5+Math.random()*4});
boom(W*.2,H*.25);boom(W*.5,H*.14);boom(W*.8,H*.3);for(var i=0;i<4;i++)rocket();
(function t(){if(!c.isConnected)return;x.clearRect(0,0,W,H);
if(n--<=0){n=8+Math.random()*16;rocket();if(Math.random()<.35)rocket()}
R=R.filter(function(r){r.y-=9;x.globalAlpha=.9;x.fillStyle=r.k;x.fillRect(r.x-1.5,r.y,3,16);if(r.y>r.t)return true;boom(r.x,r.y);if(Math.random()<.3)boom(r.x+60-Math.random()*120,r.y+40);return false});
x.globalAlpha=.8;F.forEach(function(f){f.y+=f.v;f.s+=.05;f.x+=Math.sin(f.s*.5)*.7;if(f.y>H+10){f.y=-10;f.x=Math.random()*W}
x.save();x.translate(f.x,f.y);x.rotate(f.s);x.fillStyle=f.k;x.fillRect(-f.w/2,-2,f.w,4*Math.abs(Math.cos(f.s))+1);x.restore()});
P=P.filter(function(p){p.x+=p.u;p.y+=p.v;p.v+=.025;p.u*=.975;p.v*=.975;p.l-=.012;if(p.l<=0)return false;x.globalAlpha=p.l*.9;x.fillStyle=p.k;x.beginPath();x.arc(p.x,p.y,3,0,6.283);x.fill();x.fillRect(p.x-p.u*3,p.y-p.v*3,1.5,1.5);return true});
x.globalAlpha=1;requestAnimationFrame(t)})();
})();</script>"""

import os
_M = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "meses.js"), encoding="utf-8").read()
JS = JS.replace("var HOY=new Date();", _M + "var HOY=new Date();", 1)

def poner(s):
    for a, b in (("<!--navidad-->", "<!--/navidad-->"), (B, E)):
        s = re.sub(re.escape(a) + ".*?" + re.escape(b), "", s, flags=re.S)
    i = s.rfind("</body>")
    if i < 0:
        i = len(s)
    return s[:i] + B + JS + E + s[i:]

if __name__ == "__main__":
    for f in sys.argv[1:]:
        s = open(f, encoding="utf-8", newline="").read()
        open(f, "w", encoding="utf-8", newline="").write(poner(s))
        print("ok", f)
