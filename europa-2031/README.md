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

### From episode 10
Start the next `ep_tail.py` from `episodes/ep10/`: `assemble.py` joins `top10.py` + `places10.py` + `fx10.py` + `parts10.py` with the shared code from ep07. `fx10.py` stands alone: it no longer needs `fx9.py`.
New widgets in `fx10.py`: `versus` (bars on one scale: population, GDP, soldiers, money, warheads), `fedflag` (flag of the Federation, 20 stars, waving; the static file is written to `assets/flags/fed.png`), `council` (UN Security Council, 15 chairs), `calllog` (phone calls), `clocks` (time zones), `satcard` (synthetic satellite picture, always marked SIMULATED IMAGE), `icons` + `tank` / `launcher`, `votes`, `fourmin` (countdown), `fireworks`, `bridge` (schematic Narva), `wagons` (train on a route). `FEDS` lists the scenes with the bright federal border.
Sounds in `make_audio.py`: `rail`, `concert` (brass far away), `river`, `crackle` (fireworks), `ring`.
Extra Piper voices: `lv/lv_LV/aivars/medium`, `de/de_DE/kerstin/low` (Lena), `fr/fr_FR/tom/medium`, `it/it_IT/paola/medium`.
Check frames: `python3 big.py h t1,t2,t3,t4 out.jpg` draws four large frames in one picture.
9:16: keep important map points between y = 820 and y = 1180 (titles above, subtitles below). At 760 km width, one degree of latitude is about 170 px.
ffmpeg may be replaced by a faster preset in the sandbox: check the size after encoding and use two passes at 2400k for a part over 25 MB, 650k for the 16:9 (58 MB for 9:03).
Story facts for E11: the Federation is born on 9 May 2033 (flag with 20 stars, one phone number in Brussels). Three trains with warheads stopped in three simulated forests: Pskov region (30 km from Latvia), Belarus, Kaliningrad. Twelve launchers left Moscow's garages. Found by Jānis, 19, who collects trains (Latvia, fictional). The Federation keeps the French seat at the UN with a copy of Russia's 1991 letter. First federal decision: 13 to 7, publish the pictures; the French warheads did not move. Claire: "A bomb that moves in anger never goes home." Poland still has six days left on its clock. Moldova asked to join on 9 May 2033 (no answer yet). Captain Lena Vogt guards the bridge in Narva. Open question: with four minutes of flight time, who presses the button?

### From episode 11 (season 3)
Start the next `ep_tail.py` from `episodes/ep11/`: `assemble.py` joins `top11.py` + `places11.py` + `fx11.py` + `parts11.py` with the shared code from ep07. `fx11.py` stands alone.
`_win()` in `fx11.py` now knows the TikTok part: every title or panel waits for the hook card (2.4 s) and leaves before the "PART N+1" card. `bt()` and `ns()` inside `overlays` use it. A part may end on a chapter card (part 62): the "next part" card is drawn there too.
New widgets: `keyroom` (three locks, turning keys, countdown; `CD8` in `top11.py` is the clock), `missiles40` (tracks, or grey ghosts), `scope` (radar), `videocall` (20 tiles and a stopwatch), `flagrow`, `doorway`, `waves` (goose and drone sound), `counter`, `runs` (1,000 dots), `logfile`, `ears` + `WALL` (the wall of ears, border path from Finland to the Black Sea), `geese`, `fleet` + `shipicon` + `subicon`, `KNOCK` (times shared with `make_audio.py`). `COUNTRIES` only holds Europe: `fx11.py` adds GRL, USA, CAN, MEX (needed for E12).
Sounds in `make_audio.py`: `alarm`, `keyturn`, `honk`, `knock`, `ping`, `buzz`. Keep `alarm` under 0.05 below the narrator, louder hides the words.
`make_voice.py` keeps the pauses of line `n54` (a countdown): change the id if another episode needs it. Whisper `faster-whisper` cannot open files directly in this sandbox (PyAV version): pass it a numpy array.
The narrator says "leaders" like "liters" and "warned" like "worn": avoid both words.
Encoding: 16:9 of 9:59 at 640k + 128k audio = 59 MB. The Bash tool has no background mode: use `setsid nohup`, and pass `timeout: 600000` for long waits.
Story facts for E12: the federation holds the former French warheads since 14 February 2034 (US reading of the NPT from 1968: a federated Europe may inherit them). Three keys in Luxembourg, all three must turn within four minutes: Major Lena Vogt, a judge from Naples, Rūta. The Polish clock is dead for good. Britain keeps its submarines, one British officer sits in the room. Two Russian trains are still in their forests (F1 Pskov region, F2 Belarus). The wall of ears runs from Finland to the Black Sea; Jānis, 21, runs one section. 14 September 2035, 03:12: false alarm, forty missiles from the June war game (game 942); Rūta did not turn her key. Europe is split about her, she still has the key. Moscow: "We only need one that hesitates." Moldova is in the federation by October 2035. 9 October 2035, exercise Black Sea Shield: four submarines, one knocks three times. The same night Greenland calls Brussels and nobody picks up. HUD: 38,000 dead, 210,000 refugees, 3 detonations.

### From episode 12
Start the next `ep_tail.py` from `episodes/ep12/`: `assemble.py` joins `top12.py` + `places12.py` + `art12.py` + `fxa12.py` + widgets cut out of `ep11/fx11.py` + `ovl12.py` + `parts12.py` with the shared code from ep07. It also patches `ep_base.py` (never edit the copy in the work folder: it is rewritten).
**Drawn scenes** (`art12.py`, scene ids listed in `ART`, no map underneath): `seascape` (two warships bow to bow at a distance in metres, northern lights, radar cones, voices, fishing boats), `kitchen` (two people at a table, window, coat), `iceworm` (tunnels under the ice). About 0.14 s per frame.
**Greenland and the Arctic** work now: ice sheet from `assets/glac_50m.geojson` (Natural Earth `ne_50m_glaciated_areas`, download it by hand), moonlit ice removed from the night lights, and in close-ups (map zoom 9 or more) the real coast is taken from the relief layer (`SEA_GREY = 88`). USA, Canada and Mexico are filled as land.
New widgets: `track` (growing arc), `sled`, `polldots` (100 people), `stadium`, `tally21`, `enemybox`, `msgcard`, `dist_tag`; `DIST` in `top12.py` is the distance between the ships.
Tools: `sh.py h|v out.jpg real scene:fraction,...` draws a small sheet by scene name; `shp.py out.jpg PART 0.1,0.5,...` shows frames of a TikTok part with its hook and end card. You can test all scenes before the narrator is ready with a fake timeline (`assemble.py fake`, `ep_fake.py`), but not while the narrator runs: it gets killed for lack of memory.
9:16 maps of the Atlantic need 4300 km or more to show Nuuk and Brussels together.
Sounds in `make_audio.py`: `wind`, `engine`, `choir`, `bark`, `crack` (ice), `locktone` (fire-control radar).
No Greenlandic voice exists in Piper or Kokoro: lines are in English with the label TRANSLATED FROM GREENLANDIC. Extra Piper voice: `da/da_DK/talesyntese/medium`.
The six parts do not cover the whole episode: chapters 2 (1941), 5, 7 and most of 8 are only in the long video.
Story facts for E13: Greenland voted yes on 1 December 2035 (61%) and is independent; it has not signed the American offer (one million dollars per person, for defence, harbours and minerals, 99 years). The federation voted 11 to 10 to send three ships (yes: France, Germany, Poland, Lithuania, Latvia, Estonia, Finland, Sweden, Romania, Luxembourg, Moldova). 21 December 2035: an American destroyer and the frigate Ventotene (Italian captain) stopped 90 metres apart, because the pilots Aviaja, 36, and her brother Malik (Nuuk, fictional) both lied about ice. Only the two of them know. In the key room, Rūta left the name of the enemy empty. The knocks in the Black Sea were a distraction; the rest of the federal fleet is still there. Moscow: "When two friends fight, you do not need to shoot." 2 January 2036, 03:00: every American ship in the Atlantic is ordered away; the first word of the order is Taiwan. The Ventotene stays alone in Nuuk. HUD: 38,000 dead, 210,000 refugees, 3 detonations.

### From episode 13
Start the next `ep_tail.py` from `episodes/ep13/`: `assemble.py` joins `top13.py` + `places13.py` + `art13.py` + `fx13.py` + `_win`, `panel`, `keyroom` cut out of `ep11/fx11.py` + `ovl13.py` + `parts13.py` with the shared code from ep07, and patches `ep_base.py` as in ep12.
**The whole world** is on the map now: `fx13.py` loads every country (Russia up to 180° E), so any scene can be in Asia, Africa or America. City lights are strong in China and Taiwan: factor 0.2 for a close-up of 60 km, 0.45 for a region.
**Chinese text** works: `text_spr` switches to `assets/NotoSansSC.ttf` when it finds Chinese characters (download by hand from google/fonts `ofl/notosanssc`). Flags added: tw jp kr ph in gl.
**Drawn scenes** (`art13.py`, no map): `undersea` (submarine `eu` / `ru` / `62`, torpedo with bubbles, depth charges, antenna at the surface, white flash), `boats40` (white coast guard ships, forty fishing boats, gas ship), `whitesea` (hill of water after an underwater explosion), `city` (blocks lose or get light, the hospital stays lit), `terminal` (gas tanks with a level), `pier` (Mihai's room in Constanța, with the cat, the port radio and the phone), `smithy` (a shell becomes a knife). About 0.1–0.2 s per frame.
New widgets in `ovl13.py`: `gasdays`, `tally` (nuclear tests since 1945), `chip`, `seismo`, `waterfall` (sonar), `letter` (typed message with a word count), `vote2`, `names` / `names13`.
Sounds in `make_audio.py`: `torp`, `deep`, `quake`, `screw`, `putt`, `valve_`, `clang`, `rainy`, `scrape`, `meow`.
`tails.py` (run after the narrator, before `make_voice.py`) cuts the small noises that Chatterbox leaves after the last word; the untouched files stay in `audio/narr_raw`.
Voices: Piper `zh/zh_CN/huayan/medium` works; `chaowen` and `xiao_ya` need tables that are missing here. `make_voice.py` pitches it down for role `CN` (Beijing).
The narrator says "Barents" like "parents" unless it is spelled "Barrents" in the spoken text, and "nobody" at the start of a line can sound like "no one tea".
Test before the narrator is ready: only drawn scenes (about 0.5 GB). Test maps after it has finished.
Rendering took about 60 minutes (16:9 at 5.4 frames/s next to the parts).
The six parts do not cover chapters 3, 4, 6 and most of 8 (chips, forty fishing boats, Arkhipov): they are only in the long video.
Story facts for E14: China blocked Taiwan on 2 January 2036 ("customs inspections"), tested a bomb at Lop Nur on 11 January, and lets one gas ship a day through since forty fishing boats crossed the line on day eleven. The American fleet has to stay in the Pacific, maybe for years: the Atlantic is empty. On 23 January eleven Russian submarines left the Kola bases for the Atlantic. 24 January, 04:19: one Russian nuclear torpedo destroys the federal submarine Calypso in the Barents Sea (61 dead, among them Ilinca, 24, sonar operator, the daughter of Mihai). An officer on the Russian submarine had said no. Moscow calls it an accident. 25 January: the federation votes 14 to 7 to answer with one bomb on the submarine that fired; Lena, the judge from Naples and Rūta all turn their keys; 73 Russians die. 27 January: Russia tests at Novaya Zemlya (first since 1990), and America says that it will test again. Mihai still writes his sixty words. HUD: 38,134 dead, 210,000 refugees, 7 detonations. Open for E14: seven members voted no; Article 40 lets a country leave after one more vote and two years.

### From episode 14
Start the next `ep_tail.py` from `episodes/ep14/`: `assemble.py` joins `top14.py` + `places14.py` + `art14.py` + `fx14.py` + `_win`, `panel` cut out of `ep11/fx11.py` + `ovl14.py` + `parts14.py` with the shared code from ep07, and patches `ep_base.py` as in ep13 (the Greenland colours now start at 66° N: put 59.0 back in `assemble.py` for a Greenland episode).
**Drawn scenes** (`art14.py`, no map): `stairs` + `money` (envelope), `street` (parallax, day / night, `cargo`, `granny`), `doors` and `photos` (built from `doorpic`), `desk` (a politician without a face; `pill` / `boat`), `kitchen`, `ballot` (`code` = flag), `bridge` (trucks, crowd with candles, Lena), `river` (Budapest: two banks, fireworks, two people on the bridge), `swans` (television with a ballet). People: `cyclist`, `stander`. About 0.05–0.25 s per frame.
**Parts of countries**: `ADM` (Western Australia, Quebec, Alberta) from Natural Earth `ne_50m_admin_1_states_provinces` saved as `assets/adm1_50.geojson`, `HUC` (counties of Hungary) from `ne_10m_admin_1_states_provinces` filtered to HUN and saved as `assets/hun_adm1.geojson`; `fill_arr` paints them. Crimea is drawn as Ukraine (Natural Earth puts it with Russia).
New widgets in `ovl14.py`: `split` (two sides of a vote with the 50% line), `paper` (document with a stamp), `numbox`, `mid_title`.
Sounds in `make_audio.py`: `wheels`, `paperfx`, `murmur`, `camclick`, `phonebuzz`, `doorbell`, `baby`, `harp` (an original waltz for the ballet, not Tchaikovsky).
Drawn scenes can be tested with a fake timeline (`assemble.py fake`) while the narrator runs, but one test can still get the narrator killed (it restarts on its own).
Extra Piper voices: `hu/hu_HU/{anna,berta,imre}/medium` (grandmother = berta pitched down, role `GM`). Extra flags: au ca.
The six parts do not cover chapters 2, 3, 5 and 7 (Western Australia, the four bombs and the Budapest Memorandum, Moldova, Quebec): they are only in the long video.
Story facts for E15: Hungary voted on 15 June 2036 to leave the federation: 50.03% against 49.97%, 3,412 votes, turnout almost 80%. The same night every newspaper got thousands of photographs of the courier Eszter with envelopes (100,000 forints and a card "Leave"); the sender was the man who paid her, because Moscow wanted doubt, not an exit. The federal court in Luxembourg stopped the exit; the prime minister (fictional, no name) says "We are out". Buda waves the flag of Europe, Pest the flag of Hungary. Eszter's grandmother, 87, voted leave "for free" and took her home from the bridge. The four federal bombs left Hungary in a bakery van on 9 June; the twelve trucks that Lena led were empty, and people know that they were lied to. 22 June 2036, 21:00: Moscow stops writing and every Russian channel shows a ballet: the man in the Kremlin is dead (it is not said how, and not confirmed). End card: "Who has the codes now?" HUD: 38,134 dead, 210,000 refugees, 7 detonations.

### From episode 15
Start the next `ep_tail.py` from `episodes/ep15/`: `assemble.py` joins `top15.py` + `places15.py` + `art15.py` + `fx15.py` + `_win`, `panel`, `keyglyph`, `keyroom` cut out of `ep11/fx11.py` + `ovl15.py` + `parts15.py` with the shared code from ep07, and patches `ep_base.py` as in ep14 (plus the handwriting font `hand` = `assets/Caveat.ttf`, google/fonts `ofl/caveat`, Cyrillic works).
**Drawn scenes** (`art15.py`, no map): `tower` (the Kremlin clock tower with a real clock: any time, `night` / `day` / `dawn` / `old`, `lit`, bell rings) and on top of it `redsq` (ambulance, morning, 1917, dawn) and `square` (three armies, shooting, the shot at the clock); `clockroom` (gears, pendulum, desk, phone; `old=True` = 1918), `bookpage` (handwriting that appears), `bunker` (three men; `hl` = who is in the light), `dacha`, `corridor`, `table53`, `cases`, `redphone`, `vault`, `tvset` (news / order / ballet), `bells`, `dust` (stairs, flashlight), `forest` (Jānis and a sound wave). `bust(fr, kind, x, y, h)` draws a person at a table: pavel, sonya, general, guard, money, janis, man, beria. Also `tank`, `soldier`, `rusflag`, `case`, `gear`, `clockface`, `onion`. About 0.05–0.2 s per frame.
`arttest.py h|v out.jpg "expr;;expr"` draws these scenes without the map engine (100 MB): use it while the narrator runs.
A scene in `places15.py` may start at a moment (a float) instead of a line id.
New widgets in `ovl15.py`: `calls` (red phone log). In `fx15.py`: `way` (a route along points), `CITY` (Russian cities for clouds of phones).
Maps from Rostov or Crimea to Moscow need 2100 km in 16:9, or Moscow hides under the HUD. All of Russia in 9:16: centre 57° E, 5000 km.
Sounds in `make_audio.py`: `tbell` (big tower bell), `oldring` (old telephone), `shot`, `gen` (generator), `clocktick`.
Voices: Piper `ru_RU` irina, ruslan, denis, dmitri; `make_voice.py` pitches roles `PV` (down) and `MO` (up).
The narrator ended a rule with "keys" instead of "tanks" and Whisper scored it high: read the last word of important lines in the `align.py` output. "traitors" sounds like "traders".
The six parts do not cover chapters 2, 4, 6 and 8 (Stalin 1953, the briefcases, Wagner 2023, the clock in 1917): they are only in the long video.
Story facts for E16 (season 4 begins): the man in the Kremlin died on Thursday 19 June 2036 at 03:31; three men hid it for three days: the chief of the guards (briefcase 1), the general (army, briefcase 2) and the man with the money (banks, television, 20,000 private soldiers). The prime minister, who has the law, sits in his country house without a phone. On Saturday 21 June the dead man "signed" an order for one nuclear base; nobody says what is in it. Pavel, 71, keeper of the Kremlin clock, and his granddaughter Sonya, 19, posted his book (90 million views). On 24 June, three armies fought on Red Square; Pavel turned on the bells and for one minute the shooting stopped; a tank hit the clock, and it stands at 3:31. Pavel is alive. 140 dead. The general has the Kremlin and all the briefcases; the chief of the guards is in a cell; the man with the money has flown away. Every nuclear base answered the general except one: the train in the forest in the Pskov region, 30 km from Latvia. Jānis, 22, heard its generator stop ("There is nobody there"). The dead man's order went there. End card: "Where is the train?" The question to the audience: who should Europe call, the general, the prime minister, or nobody. The Hungarian question from E14 is still open and was not mentioned. HUD: 38,274 dead, 210,000 refugees, 7 detonations.
