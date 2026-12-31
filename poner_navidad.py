"""Pone (idempotente) el tema navideño en un dashboard: nieve y gorro de Santa sobre el logo (o 🎄 si no hay logo).
Uso: python3 poner_navidad.py archivo.html ...      Para quitarlo después de la temporada: sacar su línea de publicar.sh y republicar."""
import re, sys
B = "<!--navidad-->"; E = "<!--/navidad-->"
JS = r"""<script>(function(){if(document.getElementById("nav-snow"))return;
var c=document.createElement("canvas");c.id="nav-snow";c.setAttribute("aria-hidden","true");
c.style.cssText="position:fixed;left:0;top:0;width:100%;height:100%;pointer-events:none;z-index:9998";document.body.appendChild(c);
var st=document.createElement("style");st.textContent="@media print{#nav-snow,.nav-hat{display:none!important}}";document.head.appendChild(st);
var HAT='<svg viewBox="0 0 100 96" width="100%"><path d="M8 70 C20 20 55 5 88 18 C70 30 62 50 60 70 Z" fill="#d62828"/><path d="M4 66 Q40 82 92 66 Q96 80 88 84 Q40 96 6 82 Q-2 74 4 66Z" fill="#fff"/><circle cx="90" cy="18" r="10" fill="#fff"/></svg>';
var h=document.createElement("div");h.className="nav-hat";h.setAttribute("aria-hidden","true");h.style.cssText="position:absolute;pointer-events:none;z-index:9997";document.body.appendChild(h);
function hat(){if(document.querySelector("img[data-nohat]")){h.style.display="none";return}var L=[].slice.call(document.images).filter(function(i){var r=i.getBoundingClientRect();return r.width>=28&&r.width<=320&&r.height>=20&&r.top+scrollY<300})[0];
 if(L){var r=L.getBoundingClientRect(),w=Math.max(30,Math.min(52,r.width*.55));h.innerHTML=HAT;h.style.width=w+"px";h.style.left=(r.left+scrollX-w*.3)+"px";h.style.top=Math.max(0,r.top+scrollY-w*.55)+"px";h.style.fontSize=""}
 else{h.textContent="🎄";h.style.width="";h.style.left="8px";h.style.top="4px";h.style.fontSize="26px"}}
hat();addEventListener("load",hat);addEventListener("resize",hat);setTimeout(hat,800);setInterval(hat,3000);
if(matchMedia("(prefers-reduced-motion:reduce)").matches)return;
var x=c.getContext("2d"),W,H,F=[];function rs(){W=c.width=innerWidth;H=c.height=innerHeight}rs();addEventListener("resize",rs);
for(var i=0;i<70;i++)F.push({x:Math.random()*W,y:Math.random()*H,r:Math.random()*2.2+.8,v:Math.random()*.5+.25,s:Math.random()*6.28,a:Math.random()*.35+.15});
(function t(){x.clearRect(0,0,W,H);F.forEach(function(f){f.y+=f.v;f.s+=.01;f.x+=Math.sin(f.s)*.35;if(f.y>H+5){f.y=-5;f.x=Math.random()*W}
x.beginPath();x.arc(f.x,f.y,f.r,0,6.283);x.fillStyle="rgba(150,190,240,"+(f.a+.2)+")";x.shadowColor="rgba(160,190,255,.5)";x.shadowBlur=3;x.fill()});requestAnimationFrame(t)})();
})();</script>"""

def poner(s):
    s = re.sub(re.escape(B) + ".*?" + re.escape(E), "", s, flags=re.S)
    i = s.rfind("</body>")
    if i < 0:
        i = len(s)
    return s[:i] + B + JS + E + s[i:]

if __name__ == "__main__":
    for f in sys.argv[1:]:
        s = open(f, encoding="utf-8", newline="").read()
        open(f, "w", encoding="utf-8", newline="").write(poner(s))
        print("ok", f)
