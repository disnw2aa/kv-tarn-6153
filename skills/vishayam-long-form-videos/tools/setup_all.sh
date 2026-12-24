#!/usr/bin/env bash
# One-time setup for a fresh container (added 2026-12-20). Run from the skill folder:  bash tools/setup_all.sh
# Needs network access to: pypi, huggingface.co, cdn-lfs.huggingface.co, cas-bridge.xethub.hf.co, us.aws.cdn.hf.co
set -e
echo "== python packages =="
pip install --break-system-packages -q scipy opencv-python-headless faster-whisper onnxruntime pillow numpy praat-parselmouth soundfile playwright unidecode || true
pip install --break-system-packages -q setuptools==68.2.2 wheel || true
pip install --break-system-packages -q --no-build-isolation ctc-forced-aligner unidecode || echo "ctc-forced-aligner not installed: ask the user to allow the package hosts"
echo "== music instruments =="
(command -v fluidsynth >/dev/null && [ -f /usr/share/sounds/sf2/FluidR3_GM.sf2 ]) || { apt-get update -qq; apt-get install -y -qq fluidsynth fluid-soundfont-gm; } || echo "fluidsynth not installed: tools/music.py can only use saved tracks, not compose new ones"
pip install --break-system-packages -q mido || true
echo "== upscaler model =="
mkdir -p /home/claude/models
if [ ! -s /home/claude/models/esrgan_gen.onnx ]; then
  curl -fL -o /home/claude/models/esrgan_gen.onnx https://huggingface.co/julienkay/Real-ESRGAN-onnx/resolve/main/onnx/realesr-general-x4v3.onnx || echo "upscaler model not downloaded: allow huggingface.co and retry"
fi
echo "== panel checker smoke test =="
(cd engine && python3 qa_panels.py ../samples/qa_smoke_plan.py --out /tmp/qa_smoke) && echo "panel checker OK" || echo "panel checker found problems: read the list above"
echo "Next: copy engine/ to the project folder, then: python tools/get_characters.py PROJECT/engine  and  cd PROJECT/engine && python setup.py"
