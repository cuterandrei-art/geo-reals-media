# EUROPA 2031 — episode engine

One episode = one folder with these files. Only `script.py` (and the scene list in `ep_tail.py`) change per episode.

| File | What it does |
| --- | --- |
| `script.py` | All lines: id, voice role, kind (narr / tv / radio / statement / chapter / card), English subtitle, spoken text, original-language text, metadata |
| `gen_narr.py` | Narrator lines with Chatterbox Turbo (MIT), checked with Whisper, retried up to 3 times. Needs the Python 3.11 venv with `chatterbox-tts` and `setuptools<81` |
| `make_voice.py` | Other voices (Kokoro, Piper), radio/TV processing, `timeline.json` |
| `align.py` | Word timings (Whisper) → `words.json` |
| `make_audio.py` | Synthesized score and sound effects, ducking → `audio/mix.wav` |
| `ep_base.py` + `ep_tail.py` → `ep_render.py` | Renderer. Base = map, text, subtitles, TV wall, statements. Tail = this episode's scenes, events, widgets, TikTok parts |
| `render_all.sh` | 16:9 episode + six 9:16 parts |
| `finish.py` | Mux, loudness, chapters, thumbnail, cover, zip |

Order: `gen_narr.py` → `make_voice.py` → `align.py` → `make_audio.py` → check sheet (`ep_render.py h sheet.jpg --sheet t1,t2,...`) → `render_all.sh` → `finish.py`.

Widgets in `ep_tail.py`: `notif_stack` (phone alerts), `timeline_bar`, `army_panel` (animated counters), `draw_ships` (AIS-style), `draw_planes` (flight radar), `ticker` (markets), `options_board`, `nuke_rings`, `big_title`, chapter and title cards, `part_overlay` (TikTok hooks and "Part N+1" card).

Rules: real events only up to Nov 2026, with sources in the description; fictional TV channels and alerts, always marked SIMULATION; no real leaders after 2026; A.I. label on every upload.

Speed on 2 CPUs: narrator ~30 s per line; render ~7 frames/s (16:9). Never run the renderer and the narrator at the same time (7 GB RAM).
