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

## Fresh container (each episode runs in a new session)
`bash engine/setup.sh /home/claude/epNN` downloads Natural Earth, fonts, flags, Kokoro + Piper models, installs packages, builds the Python 3.11 Chatterbox venv in /home/claude/tts2 and the narrator reference. ~5 min. Then copy `engine/*` and the previous episode's `ep_tail.py` into the folder, set the paths in `render_all.sh`.
Run long steps with the Bash background mode (not `nohup &`): plain background jobs get killed.
If the Bash tool in that session has no background mode, start the step fully detached instead: `setsid nohup bash -c '...' >/dev/null 2>&1 < /dev/null & disown` (this survived in the E3 session) and check the log every 8–10 minutes.
Narrator: use `run_narr.sh`, not `gen_narr.py` directly. Chatterbox grows to ~6 GB after ~25 lines and is OOM-killed; the wrapper restarts it and `gen_narr.py` skips lines already on disk.
`align.py` maps Whisper's words back onto the script text (names like Rūta or Suwałki, numbers), so the 9:16 word subtitles show the script spelling.
`finish.py`: set `EP`, `COLD`, `THUMBS` and `COVER` at the top; part numbers follow `6 * (EP - 1)`. Thumbnail bases are frames: `python3 ep_render.py h thumb_a.png --frame T` (and `v cover_base.png --frame T` for the cover).
Voices in setup: Piper RO, RU, PL, DE, UA, TR, FR, LT (lt_LT-ingute, added for E3).

## Publishing (TikTok @mapthepower via Metricool)
Push the six parts to `europa-2031/epNN/` here, then Metricool createScheduledPost, blogId 8189137, provider tiktok, media = raw.githubusercontent.com URL, tiktokData with title, privacyOption PUBLIC_TO_EVERYONE, isAigc true; text ends with "Fictional simulation. More on Instagram: @cuterandreidaniel" + hashtags. One part a day at 19:30 Europe/Bucharest, continuing the numbering (E2 = parts 7–12, E3 = 13–18).

### patch_tail.py (from episode 6)
Run after assembling `ep_tail.py`: `python3 engine/patch_tail.py ep_tail.py`. It shrinks 9:16 subtitles that would be wider than the frame and keeps `big_title` above the subtitle band in 9:16 (y ≤ 980). Keep poll-board titles under about 36 characters and put legends at y = 1470 in 9:16 so they do not collide with subtitles.
