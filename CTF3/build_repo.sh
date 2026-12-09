#!/bin/sh
set -e

REPO_BASE="${REPO_BASE:-/srv/git}"
FLAG="${FLAG:-CIEL{git_n_oublie_jamais}}"
WORK_DIR="/tmp/cogip-work"

rm -rf "$WORK_DIR" "$REPO_BASE"
mkdir -p "$WORK_DIR" "$REPO_BASE"

cd "$WORK_DIR"
git init
git config user.name "Dev Cogip"
git config user.email "dev@cogip.local"

# Commit 1 : initialisation du projet
cat > config.py <<EOF
APP_NAME = "Intranet Cogip"
DEBUG = False
EOF
git add config.py
git commit -m "Initialisation de la configuration"

# Commit 2 : erreur du développeur (ajout du flag en clair)
cat > config.py <<EOF
APP_NAME = "Intranet Cogip"
DEBUG = False
API_KEY = "$FLAG"
EOF
git add config.py
git commit -m "Ajout de la clé d'API pour les tests"

# Commit 3 : suppression du secret
cat > config.py <<EOF
APP_NAME = "Intranet Cogip"
DEBUG = False
API_KEY = ""
EOF
git add config.py
git commit -m "Oups, retrait de la clé d'API"

# Export en dépôt nu (bare) pour git daemon
git clone --bare "$WORK_DIR" "$REPO_BASE/cogip.git"
rm -rf "$WORK_DIR"
