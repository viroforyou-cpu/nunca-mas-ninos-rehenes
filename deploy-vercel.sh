#!/bin/sh
# Publica el sitio en Vercel.
#   ./deploy-vercel.sh            -> producción
#   ./deploy-vercel.sh --preview  -> URL de preview (no toca producción)
# Requiere Node 18+; el CLI de Vercel se baja con npx, nada global.
# Con VERCEL_TOKEN definido no pide login interactivo.
set -eu
cd "$(dirname "$0")"

PROJECT="${VERCEL_PROJECT:-nunca-mas-ninos-rehenes}"

vercel() {
  if [ -n "${VERCEL_TOKEN:-}" ]; then
    npx --yes vercel@latest --token "$VERCEL_TOKEN" "$@"
  else
    npx --yes vercel@latest "$@"
  fi
}

command -v node >/dev/null 2>&1 || {
  echo "Falta Node.js (18 o superior)." >&2
  exit 1
}

if [ "${1:-}" = "--preview" ]; then
  vercel deploy --yes --project "$PROJECT" --create-if-missing
else
  vercel deploy --prod --yes --project "$PROJECT" --create-if-missing
fi
