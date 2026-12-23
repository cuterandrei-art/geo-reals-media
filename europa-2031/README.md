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

## Publishing (TikTok @mapthepower via Buffer)
Metricool's free quota is used up, so the series goes out through Buffer (org 6afcc4e20f3540ca1a68b2ef, TikTok channel 6afcc5f0ece6dfde5ffec030, max 10 scheduled posts at a time). Each finished episode adds `captions/epNN.json`; a daily task takes the next parts from there. One part a day at 19:30 Europe/Bucharest. See RUN_NEXT.md.

### patch_tail.py (from episode 6)
Run after assembling `ep_tail.py`: `python3 engine/patch_tail.py ep_tail.py`. It shrinks 9:16 subtitles that would be wider than the frame and keeps `big_title` above the subtitle band in 9:16 (y ≤ 980). Keep poll-board titles under about 36 characters and put legends at y = 1470 in 9:16 so they do not collide with subtitles.

### From episode 7
`render_par.sh` renders the 16:9 episode and the parts side by side (about 4 GB RAM, ~40 min instead of ~70) and skips finished files on a re-run. Encode afterwards: parts `-crf 24` (10–23 MB each), 16:9 in two passes at 690k (under 60 MB).
Start the next `ep_tail.py` from `episodes/ep07/ep_tail.py`: panel rows appear when they are spoken, the HUD clock no longer runs under DEAD, and phone alerts sit below the status pill in 16:9. `make_audio.py` of ep07 has no drum tick in the 9:16 mix, because the vertical camera no longer cuts inside a scene.
Extra Piper voices used in E7: `fr/fr_FR/tom/medium`, `no/no_NO/talesyntese/medium` (not in `setup.sh`).

### From episode 8
Start the next `ep_tail.py` from `episodes/ep08/`: `assemble.py` joins `top8.py` (HUD, status pill) + `places8.py` (cameras; a chapter can now hold several scenes) + `fx8.py` + `parts8.py` with the shared code from ep07.
New widgets in `fx8.py`: `dept_layer` (map of France by department, needs `assets/departements-version-simplifiee.geojson` from github.com/gregoiredavid/france-geojson), `gauge` (live vote count), `inset`, `poll_chart`, `poster`, `recording` (A.I. fake voice), `duel`, `two_clocks`, `rain`.
`make_voice.py` accepts a speaker number for multi-speaker Piper voices: `fr_FR-upmc-medium#1`. Extra voices used: `fr/fr_FR/tom/medium`, `fr/fr_FR/upmc/medium`. `LN[id]['meta']['tag']` changes the label of a statement card (rally, debate, phone video).
`thumbs.py` renders clean thumbnail and cover bases (no HUD, titles or labels). Encode with a target bitrate in two passes: parts over 25 MB at about 2400k, 16:9 at 635k (59 MB for 9:19).
The word "Brest" sounds like "breast" in the narrator's voice: use it sparingly.
Story facts for E9: Claire (navy doctor, fictional) wins 50.4 to 49.6 on 2 May 2032 and takes office on 14 May; Poland stops its treaty exit six days before the end (stopped, not cancelled); all 27 countries vote on the same night; Moscow prepares 27 fake voices.

### From episode 9
Start the next `ep_tail.py` from `episodes/ep09/`: `assemble.py` joins `top9.py` + `places9.py` + `fx9.py` + `parts9.py` with the shared code from ep07.
New widgets in `fx9.py`: `tally` (27 boxes, yes / no and the line at twenty), `turnbar` (turnout with a 50% line, `big=True` for the finale), `crowd` + `streets` + `_snake` (a line of people on a schematic street grid; the city-lights map is overexposed below about 40 km, so close-ups need this and a light factor near 0.05), `islands` (hand-drawn outline: small islands are missing from the base map), `voicemsg` (fake call with counter and stamp), `paper` (now on the left in 16:9). `YES` / `NO` in `top9.py` hold the reveal time of every country: reuse them for the map of the federation.
Extra Piper voices: `hu/hu_HU/{anna,berta,imre}/medium`, `it/it_IT/paola/medium`, `nl/nl_NL/mls/medium` (as `nl_NL-mls-medium#0`). Extra flags: at ie mt cy si hr pt.
`gen_narr.py` takes line ids to redo single lines: `/home/claude/tts2/venv/bin/python gen_narr.py n2 n52`. The same text gives the same take: change a word to get a new one.
The narrator needs about 36 s per line and grows to 6 GB: run nothing heavy next to it.
Story facts for E10: 27 March 2033, twenty referendums in one night. IN (20): the 18 founders + France (51.3%) + Hungary (63% yes, turnout 50.3%). OUT, still in the EU (7): Denmark (50.7% no), Netherlands, Austria, Ireland, Malta, Czechia, Slovakia. The federation is born on 9 May 2033, about 395 million people. The French bomb stays French "for now" (page nine). Article 40 lets a country leave after one more vote and two years: planted for E14. Last image: a train without a number rolls west in Russia (E10: warheads closer to the border). Eszter (bicycle courier, Budapest) and Lena (Potsdam) are fictional. The Polish clock is still stopped, not cancelled.
