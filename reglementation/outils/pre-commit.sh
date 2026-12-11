#!/bin/sh
# Hook pre-commit du dépôt sfd-docs. Installation (une fois par poste, depuis sfd-docs/) :
#   ln -sf ../../reglementation/outils/pre-commit.sh .git/hooks/pre-commit
# Si reglementation/ est touché : contrôle du format (0 erreur) et fichiers générés à jour.
git diff --cached --name-only | grep -q '^reglementation/' || exit 0
racine=$(git rev-parse --show-toplevel)/reglementation
journal=$(mktemp)
if ! python3 "$racine/outils/build_index.py" >"$journal" 2>&1; then
  grep -E '^ERREUR|erreur\(s\)' "$journal"
  echo "Réglementation : corriger les erreurs (FORMAT.md, skill reglementation) puis recommiter."
  exit 1
fi
if ! git diff --quiet -- "$racine/index.json" "$racine/INDEX.md" "$racine/site/index.html"; then
  echo "Réglementation : index.json / INDEX.md / site/index.html régénérés. Les ajouter (git add) puis recommiter."
  exit 1
fi
exit 0
