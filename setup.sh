#!/bin/bash
# Pregateste o sesiune noua. Ramura se cloneaza in /home/claude/mt (caile din cod sunt absolute).
set -e; cd /home/claude/mt
pip install --break-system-packages -q numba opencv-python-headless scipy soundfile pyloudnorm kokoro-onnx librosa pillow 2>&1 | tail -1
which fluidsynth rsvg-convert ffmpeg >/dev/null || (apt-get update -qq && apt-get install -y -qq ffmpeg librsvg2-bin fluidsynth fluid-soundfont-gm >/dev/null)
R=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -f assets/kokoro.onnx ] || curl -sL -o assets/kokoro.onnx $R/kokoro-v1.0.onnx; [ -f assets/voices.npz ] || curl -sL -o assets/voices.npz $R/voices-v1.0.bin
if [ ! -x /home/claude/tts2/venv/bin/python ]; then mkdir -p /home/claude/tts2; cd /home/claude/tts2; uv venv -q -p 3.11 venv; VIRTUAL_ENV=/home/claude/tts2/venv uv pip install -q chatterbox-tts "setuptools<81" faster-whisper librosa soundfile; cd /home/claude/mt; fi
bash engine/unpack.sh; echo SETUP_OK
