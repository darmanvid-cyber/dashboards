#!/usr/bin/env python3
"""Genera portal.html (índice de dashboards) desde enlaces.tsv + catalogo.json. Los dashes sin entrada en el catálogo (p. ej. los por área) no aparecen."""
import json, os, datetime
H=os.path.dirname(os.path.abspath(__file__)); os.chdir(H)
import sys
CAT,COD,OUT=tuple(sys.argv[1:4]) if len(sys.argv)>3 else ("catalogo.json","../dashboards_codigo.txt","portal.html")
cat=json.load(open(CAT,encoding="utf-8"))
items=[]
import cifrar
GATE=len(sys.argv)>4 and sys.argv[4]=="gate"
GEN=open("../dashboards_codigo.txt",encoding="utf-8").read().strip()
codes={}
try:
    for l in open("../dashboards_codigos_por_dash.tsv",encoding="utf-8"):
        q=l.rstrip("\r\n").split("\t")
        if len(q)>=2: codes[q[0]]=q[1]
except Exception: pass
for l in open("enlaces.tsv",encoding="utf-8"):
    p=l.rstrip("\n").split("\t")
    if len(p)<3 or p[0] not in cat["dashes"]: continue
    c=dict(cat["dashes"][p[0]]); c["prot"]=p[0] not in cat.get("abiertos",[]); c["href"]="../"+p[1]+"/"
    try: c["upd"]=datetime.date.fromtimestamp(os.path.getmtime(p[2])).isoformat()
    except Exception: c["upd"]=""
    if GATE:
        cf=codes.get(p[0]) or GEN
        c["verif"]=cifrar.enc(b"ok",cf)
    items.append(c)
import cifrar
code=open(COD,encoding="utf-8").read().strip()
data={"areas":cat["areas"],"items":items,"verif":cifrar.enc(b"ok",code),"gate":GATE}
html=open("plantilla_portal.html",encoding="utf-8").read().replace("/*DATA*/null",json.dumps(data,ensure_ascii=False))
import base64
html=html.replace("/*LOGO*/","data:image/png;base64,"+base64.b64encode(open("logo_integra.png","rb").read()).decode())
open(OUT,"w",encoding="utf-8").write(html); print(len(items),"dashes en el portal")
