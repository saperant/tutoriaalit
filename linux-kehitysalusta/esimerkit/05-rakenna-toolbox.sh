#!/usr/bin/env bash
# Oman toolbox-kuvan rakennus: tarkistaa Containerfilen ja tulostaa
# komennot (ajaa ne itse, kun konttityökalut ovat käytössä).
set -euo pipefail

if [ ! -f "$(dirname "$0")/Containerfile" ]; then
    echo "virhe: Containerfile puuttuu" >&2
    exit 1
fi

echo "podman build -t oma-toolbox -f Containerfile ."
echo "distrobox create --name oma --image oma-toolbox"
echo "distrobox enter oma"
