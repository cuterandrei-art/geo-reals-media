set -x
export W=${1:-/home/claude/ep03}; mkdir -p $W/assets/flags $W/models/piper /home/claude/tts2/out
cd $W/assets
curl -sL -o ne_10m_admin_0_countries.geojson https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_admin_0_countries.geojson
curl -sL -o Oswald.ttf "https://raw.githubusercontent.com/google/fonts/main/ofl/oswald/Oswald%5Bwght%5D.ttf"
curl -sL -o Montserrat.ttf "https://raw.githubusercontent.com/google/fonts/main/ofl/montserrat/Montserrat%5Bwght%5D.ttf"
curl -sL -o IBMPlexMono-Medium.ttf https://raw.githubusercontent.com/google/fonts/main/ofl/ibmplexmono/IBMPlexMono-Medium.ttf
for c in ro ru us fr gb de pl tr ua md bg eu hu it es nl be gr fi se no ee lv lt sk cz by cn dk; do curl -sL -o flags/$c.png https://flagcdn.com/w320/$c.png; done
curl -sL -o ne_10m_rivers.geojson https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_rivers_lake_centerlines.geojson
cd $W/models
curl -sL -o model.onnx https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
curl -sL -o voices.npz https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
HF=https://huggingface.co/rhasspy/piper-voices/resolve/main
for v in ro/ro_RO/mihai/medium/ro_RO-mihai-medium ru/ru_RU/denis/medium/ru_RU-denis-medium ru/ru_RU/dmitri/medium/ru_RU-dmitri-medium pl/pl_PL/gosia/medium/pl_PL-gosia-medium de/de_DE/thorsten/medium/de_DE-thorsten-medium uk/uk_UA/ukrainian_tts/medium/uk_UA-ukrainian_tts-medium lt/lt_LT/ingute/medium/lt_LT-ingute-medium tr/tr_TR/dfki/medium/tr_TR-dfki-medium fr/fr_FR/siwis/medium/fr_FR-siwis-medium; do b=$(basename $v); curl -sL -o piper/$b.onnx $HF/$v.onnx; curl -sL -o piper/$b.onnx.json $HF/$v.onnx.json; done
pip install --break-system-packages -q kokoro-onnx piper-tts shapely faster-whisper soundfile librosa 2>&1 | tail -3
cd /home/claude/tts2 && uv venv -p 3.11 venv && VIRTUAL_ENV=/home/claude/tts2/venv uv pip install -q "chatterbox-tts" "setuptools<81" faster-whisper librosa soundfile 2>&1 | tail -3
ls -la $W/assets $W/assets/flags | head -50; ls -la $W/models $W/models/piper
# NATO-style emblem (no official flag file on flagcdn): dark blue with a white compass rose
python3 - <<'PY2'
from PIL import Image, ImageDraw
import math, os
p = os.path.join(os.environ.get('W', '/home/claude/ep03'), 'assets/flags/nato.png')
im = Image.new('RGB', (320, 240), (0, 40, 104)); d = ImageDraw.Draw(im); cx, cy = 160, 120
d.ellipse([cx - 46, cy - 46, cx + 46, cy + 46], outline=(255, 255, 255), width=6)
for k in range(4):
    a = k * math.pi / 2
    tip = (cx + 92 * math.cos(a), cy + 92 * math.sin(a)); l = (cx + 14 * math.cos(a + math.pi / 2), cy + 14 * math.sin(a + math.pi / 2))
    r = (cx + 14 * math.cos(a - math.pi / 2), cy + 14 * math.sin(a - math.pi / 2)); d.polygon([tip, l, (cx, cy), r], fill=(255, 255, 255))
im.save(p)
PY2
echo SETUP_DONE
# narrator reference (synthetic Kokoro af_heart, pilot lines) for Chatterbox
cd $W && python3 - <<'PY'
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro('models/model.onnx', 'models/voices.npz')
L = ["March fifth, twenty thirty-one. A drone hits a grain ship off Suleena, inside Romanian waters.",
     "No one claims it. The next morning, Moscow closes the western Black Sea.",
     "Day six. Missiles hit the NATO air base near Constanta. Forty-one dead.",
     "Day nine. Three twelve a.m. A low-yield nuclear warhead explodes over a NATO task force at sea.",
     "The lights of Constanta go out. NATO has six hours to answer."]
ref = []
for l in L:
    a, sr = k.create(l, voice='af_heart', speed=1.06, lang='en-us')
    ref += [a, np.zeros(int(sr * 0.3))]
sf.write('/home/claude/tts2/out/ref_kokoro.wav', np.concatenate(ref), sr)
PY
echo REF_DONE
