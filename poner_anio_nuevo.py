"""Pone (idempotente) el tema de Año Nuevo en un dashboard: fuegos artificiales suaves y gorro de fiesta sobre el logo (o 🎉).
Quita el tema navideño si estaba. Uso: python3 poner_anio_nuevo.py archivo.html ..."""
import re, sys
B = "<!--anionuevo-->"; E = "<!--/anionuevo-->"
JS = r"""<script>(function(){if(document.getElementById("ny-fx"))return;
var c=document.createElement("canvas");c.id="ny-fx";c.setAttribute("aria-hidden","true");
c.style.cssText="position:fixed;left:0;top:0;width:100%;height:100%;pointer-events:none;z-index:9998";document.body.appendChild(c);
var st=document.createElement("style");st.textContent="@media print{#ny-fx,.ny-hat{display:none!important}}";document.head.appendChild(st);
var HAT='<svg viewBox="0 0 100 100" width="100%"><path d="M50 10 L84 88 Q50 99 16 88 Z" fill="#6c3fc5"/><path d="M38 38 L66 46 M29 59 L75 72" stroke="#f4c430" stroke-width="8"/><circle cx="50" cy="11" r="10" fill="#f4c430"/></svg>';
var h=document.createElement("div");h.className="ny-hat";h.setAttribute("aria-hidden","true");h.style.cssText="position:absolute;pointer-events:none;z-index:9997";document.body.appendChild(h);
function hat(){if(document.querySelector("img[data-nohat]")){h.style.display="none";return}var L=[].slice.call(document.images).filter(function(i){var r=i.getBoundingClientRect();return r.width>=28&&r.width<=320&&r.height>=20&&r.top+scrollY<300})[0];
 if(L){var r=L.getBoundingClientRect(),w=Math.max(28,Math.min(46,r.width*.5));h.innerHTML=HAT;h.style.width=w+"px";h.style.left=(r.left+scrollX-w*.35)+"px";h.style.top=Math.max(0,r.top+scrollY-w*.6)+"px";h.style.fontSize=""}
 else{h.textContent="🎉";h.style.width="";h.style.left="8px";h.style.top="4px";h.style.fontSize="26px"}}
hat();addEventListener("load",hat);addEventListener("resize",hat);setTimeout(hat,800);setInterval(hat,3000);
if(matchMedia("(prefers-reduced-motion:reduce)").matches)return;
var x=c.getContext("2d"),W,H,P=[],n=0,C=["244,196,48","108,63,197","230,70,120","40,170,200","95,160,31"];function rs(){W=c.width=innerWidth;H=c.height=innerHeight}rs();addEventListener("resize",rs);
(function t(){x.clearRect(0,0,W,H);
if(n--<=0){n=70+Math.random()*60;var cx=W*(.1+Math.random()*.8),cy=H*(.08+Math.random()*.4),k=C[Math.random()*C.length|0];
for(var i=0;i<36;i++){var a=i/36*6.283,v=1+Math.random()*1.6;P.push({x:cx,y:cy,u:Math.cos(a)*v,v:Math.sin(a)*v,l:1,k:k})}}
P=P.filter(function(p){p.x+=p.u;p.y+=p.v;p.v+=.02;p.u*=.98;p.v*=.98;p.l-=.013;if(p.l<=0)return false;x.beginPath();x.arc(p.x,p.y,2,0,6.283);x.fillStyle="rgba("+p.k+","+p.l*.7+")";x.fill();return true});requestAnimationFrame(t)})();
})();</script>"""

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
