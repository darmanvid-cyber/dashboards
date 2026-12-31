"""Pone (idempotente) una guardia al inicio de un dashboard: si no se llegó desde un portal, redirige al portal general.
Uso: python3 poner_guardia.py <token_portal_general> <token_portal_areas> archivo.html ..."""
import sys,re
P,A=sys.argv[1],sys.argv[2]
B="<!--guardia-->";E="<!--/guardia-->"
blk=(B+'<script>(function(){try{if(sessionStorage.getItem("via")==="1")return;'
 'if(/\\/('+P+'|'+A+')\\//.test(document.referrer)){sessionStorage.setItem("via","1");return}'
 'location.replace("../'+P+'/")}catch(e){}})()</script>'+E)
for f in sys.argv[3:]:
    s=open(f,encoding="utf-8",newline="").read()
    s=re.sub(re.escape(B)+".*?"+re.escape(E),"",s,flags=re.S)
    i=s.find("<head>")
    if i<0: print("SIN <head>:",f); continue
    i+=6
    open(f,"w",encoding="utf-8",newline="").write(s[:i]+blk+s[i:]); print("ok",f)
