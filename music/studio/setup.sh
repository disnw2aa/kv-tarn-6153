#!/usr/bin/env bash
# One time per container (about 2 minutes, 2 GB). Free sounds: VSCO-2-CE (CC0, recorded instruments) and MuseScore General (MIT).
set -e
pip install --break-system-packages -q numpy scipy numba soundfile mido
apt-get update -qq; apt-get install -y -qq fluidsynth musescore-general-soundfont-lossless
D=${SND_DIR:-/home/claude/snd}; mkdir -p "$D"; cd "$D"
[ -d vsco ] || git clone -q --depth 1 --filter=blob:none --no-checkout https://github.com/sgossner/VSCO-2-CE vsco
cd vsco; git sparse-checkout set --no-cone /Strings/ /Woodwinds/ /Brass/ '/Percussion/' '/VSCO 1 Percussion/'; git checkout -q master
