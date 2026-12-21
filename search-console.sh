#!/usr/bin/env bash
# ESTADO (20-dic-2026): INACTIVO. Search Console rechazó la cuenta de servicio
# («correo no encontrado») en «Añadir usuario» y en «Agregar propietario»; el
# sitemap se reenvía a mano (PARASHA_PIPELINE.md, paso 3). Se conserva por si
# Google cambia o se opta por OAuth con la cuenta de marca.
# Search Console por API: reenvía los sitemaps a Google tras cada entrega.
# Es lo único de Search Console que Google permite automatizar para este tipo
# de páginas: la «solicitud de indexación» de una URL suelta NO tiene API
# legítima (la Indexing API es sólo para ofertas de empleo y transmisiones en
# vivo; usarla para otra cosa viola sus términos). Reenviar el sitemap fue lo
# que destrabó el descubrimiento en agosto de 2026 (SEO.md).
#
#   ./search-console.sh                 → reenvía los dos sitemaps y lista el estado
#   ./search-console.sh --estado        → sólo lista el estado
#   ./search-console.sh --configurar    → UNA vez, el dueño: crea la cuenta de servicio
#
# Autenticación sin archivo de llave: gcloud pide un token de 1 h «suplantando»
# a la cuenta de servicio zl-search-console del proyecto elegido. Esa cuenta
# debe figurar como usuario Completo (o propietario) en la propiedad sc-domain:zoharlatinoamerica.site
# (paso manual de --configurar, cuenta zoharlatinoamerica@gmail.com).
set -euo pipefail
# La configuración global de gcloud de esta PC fija un quota_project de otro
# producto (tikunframework); con otra cuenta eso da USER_PROJECT_DENIED. Aquí
# se ignora: cuota del cliente de gcloud (LEGACY).
export CLOUDSDK_BILLING_QUOTA_PROJECT=LEGACY

# Cuenta y proyecto de Google Cloud: en .search-console.env (git-ignorado; este
# repo es público y no debe llevar correos). Formato:
#   GCLOUD_ACCOUNT=tu-cuenta@gmail.com
#   GCP_PROJECT=id-del-proyecto
# --configurar lo crea la primera vez.
CONF="$(dirname "$0")/.search-console.env"
[ -f "$CONF" ] && . "$CONF"
ACCOUNT="${GCLOUD_ACCOUNT:-}"
PROJECT="${GCP_PROJECT:-}"
if [ -z "$ACCOUNT" ] || [ -z "$PROJECT" ]; then
  if [ "${1:-}" = "--configurar" ]; then
    echo "Cuentas de Google con sesión en gcloud:"; gcloud auth list --format="value(account)" | sed 's/^/  /'
    read -r -p "¿Con qué cuenta de Google? (si no está en la lista, se abrirá el navegador): " ACCOUNT
    gcloud auth list --format="value(account)" | grep -qx "$ACCOUNT" || gcloud auth login "$ACCOUNT"
    read -r -p "ID de un proyecto de Google Cloud de esa cuenta (o uno nuevo, p. ej. zoharlatinoamerica-sc): " PROJECT
    gcloud projects describe "$PROJECT" --account="$ACCOUNT" >/dev/null 2>&1 \
      || gcloud projects create "$PROJECT" --name="Zohar Latinoamerica" --account="$ACCOUNT"
    printf 'GCLOUD_ACCOUNT=%s\nGCP_PROJECT=%s\n' "$ACCOUNT" "$PROJECT" > "$CONF"
  else
    echo "FALLA: falta $CONF. Corre primero ./search-console.sh --configurar" >&2; exit 1
  fi
fi
SA="zl-search-console@${PROJECT}.iam.gserviceaccount.com"
SITE="sc-domain:zoharlatinoamerica.site"
SITE_ENC="sc-domain%3Azoharlatinoamerica.site"
API="https://www.googleapis.com/webmasters/v3/sites/${SITE_ENC}/sitemaps"
SITEMAPS=(
  "https://zoharlatinoamerica.site/sitemap.xml"
  "https://calendario.zoharlatinoamerica.site/sitemap.xml"
)
VIEJOS=("https://zoharlatinoamerica.site/sitemap.rss")   # 404 desde 2025: se retira

enc() { python -c 'import sys,urllib.parse;print(urllib.parse.quote(sys.argv[1],safe=""))' "$1"; }

if [ "${1:-}" = "--configurar" ]; then
  A=(--account="$ACCOUNT" --project="$PROJECT")
  gcloud services enable searchconsole.googleapis.com iamcredentials.googleapis.com "${A[@]}"
  gcloud iam service-accounts describe "$SA" "${A[@]}" >/dev/null 2>&1 \
    || gcloud iam service-accounts create zl-search-console \
         --display-name="Zohar Latinoamerica - Search Console (sitemap)" "${A[@]}"
  gcloud iam service-accounts add-iam-policy-binding "$SA" \
    --member="user:$ACCOUNT" --role=roles/iam.serviceAccountTokenCreator "${A[@]}" --format=none
  cat <<EOF

Cuenta de servicio lista: $SA

Falta un paso a mano (2 minutos):
  1. Abre https://search.google.com/search-console/users?resource_id=$SITE_ENC
     con la cuenta zoharlatinoamerica@gmail.com.
  2. Espera ~10 min (una cuenta de servicio recién creada da «correo no encontrado»).
  3. «Agregar usuario» → pega: $SA → permiso «Completo» → Agregar.
     Si insiste en «correo no encontrado»: menú ⋮ → «Administrar propietarios
     de la propiedad» → «Agregar propietario» → la misma dirección.
  4. Comprueba: ./search-console.sh
EOF
  exit 0
fi

TOKEN=$(gcloud auth print-access-token --account="$ACCOUNT" \
          --impersonate-service-account="$SA" \
          --scopes=https://www.googleapis.com/auth/webmasters 2>/dev/null) \
  || { echo "FALLA: sin token. ¿Corriste ./search-console.sh --configurar y terminó bien?" >&2; exit 1; }
H=(-H "Authorization: Bearer $TOKEN")

if [ "${1:-}" != "--estado" ]; then
  for s in "${SITEMAPS[@]}"; do
    code=$(curl -s -o /dev/null -w '%{http_code}' -X PUT "${H[@]}" "$API/$(enc "$s")")
    echo "reenviado $s → HTTP $code"
    [ "$code" = "204" ] || [ "$code" = "200" ] || { echo "FALLA (403 = la cuenta de servicio aún no es usuario Completo en Search Console)" >&2; exit 1; }
  done
  for s in "${VIEJOS[@]}"; do
    code=$(curl -s -o /dev/null -w '%{http_code}' -X DELETE "${H[@]}" "$API/$(enc "$s")")
    [ "$code" = "204" ] && echo "retirado $s (respondía 404)"
  done
fi

echo "Estado en Search Console:"
curl -s "${H[@]}" "$API" | python -c '
import json,sys
d=json.load(sys.stdin)
if "error" in d: print("  FALLA:", d["error"].get("message")); sys.exit(1)
for s in d.get("sitemap",[]):
    c=sum(int(x.get("submitted",0)) for x in s.get("contents",[]))
    g=lambda k,d="-": s.get(k,d)
    print("  %s\n    enviado %s · leído %s · %d URLs · errores %s · avisos %s"
          % (g("path"), g("lastSubmitted"), g("lastDownloaded"), c, g("errors",0), g("warnings",0)))
'
