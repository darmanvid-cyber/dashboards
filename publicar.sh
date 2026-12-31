#!/bin/bash
# Copia los dashboards más recientes a carpetas con nombre aleatorio y los sube a GitHub Pages.
# Uso: bash publicar.sh ["mensaje"]      (lee enlaces.tsv: slug <TAB> token <TAB> origen)
cd "$(dirname "$0")" || exit 1
ONLY="${*:2}"
python3 generar_portal.py
python3 generar_portal.py catalogo_areas.json ../dashboards_codigo_areas.txt portal_areas.html gate
PORTAL_AREAS=$(awk -F"\t" '$1=="portal-areas"{print $2}' enlaces.tsv)
PORTAL=$(awk -F"\t" '$1=="portal"{print $2}' enlaces.tsv)
while IFS=$'\t' read -r slug token src; do
  # solo los dashes pedidos: bash publicar.sh "mensaje" slug1 slug2  (sin slugs = todos)
  [ -n "$ONLY" ] && case " $ONLY " in *" $slug "*) ;; *) continue;; esac
  [ -f "$src" ] || { echo "FALTA: $src"; continue; }
  mkdir -p "$token"
  # noindex: que Google no lo indexe aunque alguien publique el enlace
  python3 - "$src" "$token/index.html" <<'PY'
import sys
s = open(sys.argv[1], encoding='utf-8').read()
if 'name="robots"' not in s:
    s = s.replace('<head>', '<head><meta name="robots" content="noindex,nofollow">', 1)
open(sys.argv[2], 'w', encoding='utf-8').write(s)
PY
  python3 poner_version.py --version 3.0 "$token/index.html" >/dev/null
  case "$slug" in portal|portal-areas) ;; *) python3 poner_anio_nuevo.py "$token/index.html" >/dev/null ;; esac  # temporada de Año Nuevo: quitar a mediados de enero
  case "$slug" in portal|portal-areas) ;; integra-*) [ "$slug" != "integra" ] && python3 poner_volver.py "../$PORTAL_AREAS/" "$token/index.html" >/dev/null || python3 poner_volver.py "../$PORTAL/" "$token/index.html" >/dev/null ;; *) python3 poner_volver.py "../$PORTAL/" "$token/index.html" >/dev/null ;; esac
  python3 -c "import json,sys;sys.exit(0 if sys.argv[1] in json.load(open('catalogo.json'))['abiertos'] else 1)" "$slug" || { CF=../dashboards_codigo.txt; X=$(awk -F"\t" -v s="$slug" '$1==s{print $2}' ../dashboards_codigos_por_dash.tsv 2>/dev/null | tr -d "\r"); [ -n "$X" ] && { printf "%s" "$X" > /tmp/.cod_$$; CF=/tmp/.cod_$$; }; python3 cifrar.py "$CF" "$token/index.html" "$token/index.html"; rm -f /tmp/.cod_$$; }
  case "$slug" in portal|portal-areas) ;; *) python3 poner_guardia.py "$PORTAL" "$PORTAL_AREAS" "$token/index.html" >/dev/null ;; esac
done < enlaces.tsv
printf 'User-agent: *\nDisallow: /\n' > robots.txt
touch .nojekyll
git add -A
git diff --cached --quiet && { echo "Sin cambios que publicar."; exit 0; }
git commit -q -m "${1:-Actualizar dashboards}" && git push -q && echo "Publicado."
