#!/bin/sh
set -e

BASE="${BASE:-/home/bob/Documents}"
FLAG="${FLAG:-CIEL{find_et_grep_sont_vos_amis}}"

mkdir -p "$BASE/projets/2025" "$BASE/archives/compta" "$BASE/rh/.notes_internes"

cat > "$(dirname "$BASE")/LISEZMOI.txt" <<EOT
Bienvenue sur le serveur de la Cogip.
Un administrateur a oublié un secret quelque part dans le dossier Documents.
Retrouvez-le, il a la forme CIEL{...}
EOT

echo "Rapport trimestriel Q1 - RAS" > "$BASE/projets/2025/rapport.txt"
echo "Factures fournisseurs archivées" > "$BASE/archives/compta/suivi.log"
echo "Planning des congés équipe" > "$BASE/rh/planning.txt"

printf "%s" "$FLAG" | base64 > "$BASE/rh/.notes_internes/.secret_sauvegarde"
