#!/usr/bin/env bash
# Stellt den aktuellen Stand als Online-Version auf Vercel.
# Voraussetzung (einmalig): npx vercel login
# Aufruf: bash tools/online_stellen.sh            → Vorschau-Deploy (Test-URL)
#         bash tools/online_stellen.sh --prod     → produktiv (die echte Adresse)
set -euo pipefail
cd "$(dirname "$0")/.."

SITE="dist/online"
rm -rf "$SITE"
mkdir -p "$SITE"

# Gleicher Stand wie im ZIP; index.html = Kopie der Programmdatei,
# damit die nackte Adresse direkt das Programm öffnet.
cp -R "Unterlagen-Sortierer/." "$SITE/"
cp "Unterlagen-Sortierer/Unterlagen-Sortierer.html" "$SITE/index.html"

# Header: Regel-/Marken-Updates sofort ausliefern (kein veralteter Cache).
cat > "$SITE/vercel.json" <<'JSON'
{
  "headers": [
    {
      "source": "/programm/(.*)",
      "headers": [{ "key": "Cache-Control", "value": "no-cache" }]
    },
    {
      "source": "/(.*)",
      "headers": [{ "key": "X-Content-Type-Options", "value": "nosniff" }]
    }
  ]
}
JSON

# Projekt-Verknüpfung (einmalig per "npx vercel link --yes --project unterlagen-sortierer"
# im Repo-Stamm erzeugt) in den Deploy-Ordner mitnehmen
[ -d .vercel ] && cp -R .vercel "$SITE/.vercel"

cd "$SITE"
if [ "${1:-}" = "--prod" ]; then
  npx -y vercel deploy --prod --yes
else
  npx -y vercel deploy --yes
fi
