#!/usr/bin/env bash
# Asentaa dotfiles-esimerkit kohdehakemistoon (esim. $HOME).
# Käyttö: asenna.sh <kohdehakemisto>
set -euo pipefail

kohde="${1:?käyttö: asenna.sh <kohdehakemisto>}"
lahde="$(dirname "$0")"

mkdir -p "$kohde/.config/Code/User"
cp "$lahde/tmux.conf" "$kohde/.tmux.conf"
cp "$lahde/vscode-settings.json" "$kohde/.config/Code/User/settings.json"

echo "asennettu: $kohde/.tmux.conf"
echo "asennettu: $kohde/.config/Code/User/settings.json"
