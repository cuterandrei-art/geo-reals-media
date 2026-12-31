# Map Trials: motorul video

Canal YouTube @maptrials, fără față: judecătorul Meridian (un glob cu perucă) judecă țări pe hartă. Două formate: *Trial by Combat* (bătălie simulată) și *The Verdict* (193 de țări acuzate, probele le achită pe rând). Harta, simularea, vocea, muzica, efectele și miniatura ies toate din cod.

## Pornire

```
git clone -q -b map-trials --single-branch --depth 1 https://github.com/cuterandrei-art/geo-reals-media /home/claude/mt
bash /home/claude/mt/setup.sh
```

Căile din cod sunt absolute, deci ramura stă în `/home/claude/mt`.

## Formula de scenariu (obligatorie de la clipul 2)

`python3 engine/formula.py epNN` verifică scenariul înainte de voce și de randare. Un scenariu care nu trece se rescrie.

- Prima propoziție confirmă titlul, cel mult 14 cuvinte. Prima eliminare în primele 30 de secunde.
- 6–9 secțiuni cu cartonaș pe ecran, 20–110 secunde fiecare: întrebare, complicație, verdict, legătură („but”, „so”; niciodată „and then”).
- Răsturnare la 25–36% din clip și alta la 55–70%. Votul în comentarii până la 40%.
- A doua cea mai bună probă la început, cea mai bună la final. Ieșirea ține cel mult 25 de secunde.
- Orice cifră rostită are sursa în `epNN/facts.md`.
- Regulile se spun în timp ce harta se mișcă.

În `script.py`, `L` e lista de replici `(id, cine, tick sau suspecți rămași, text, opțiuni)`. Marcajele formulei: `sec`, `q`, `pay`, `link`, `tw`, `vote`, `end`, `src`.

## Un episod Trial by Combat

1. `engine/prep.py` face tabla (granițe Natural Earth, relief Terrain Tiles, populație ONU). Europa e gata în `data/board.*`.
2. `engine/sim.py` simulează cu un seed, `engine/evs.py` arată povestea. Se încearcă mai multe seed-uri și se alege povestea cea mai bună.
3. Se scrie `epNN/script.py`, apoi `engine/formula.py`. `engine/nums.py EP` arată ce scrie pe ecran la fiecare replică: orice cifră rostită se compară cu ea.
4. Voci: `engine/narr.sh EP` (judecătorul, Chatterbox Turbo, verificat cu Whisper) și `engine/wit.py EP` (martorii, Kokoro). O replică neclară se reface cu `engine/fixline.py`.
5. `MAXS=52 engine/timeline.py EP`, `engine/mix.py EP` (sunet la -14 LUFS), `engine/hear.py EP` (se aude vocea peste muzică?).
6. `engine/render.py EP x --still=5,40` scoate cadre de probă, `engine/sheet.py EP 3 640` le pune într-o planșă. `engine/full.sh EP` randează tot (circa 25 de minute).
7. `engine/thumb.py EP tick cx cy zoom out.jpg` face miniatura.
8. Shorts: `epNN/s1/script.py`, `engine/words.py`, `engine/short.py EP/s1 --mix`, `engine/render.py EP/s1 out.mp4 --v`.

## The Verdict

Scenariul clipului 2 e gata în `ep02/script.py`, cu dosarul de fapte în `ep02/facts.md`. Modul de randare pentru harta lumii cu 193 de suspecți nu există încă.

## Reguli

- Nimic nu se publică fără acordul lui Andrei pe varianta finală.
- `sim.py` și `PAR` nu se modifică pentru un episod deja scris: seed-ul ar da altă poveste.
- Fără hărți, muzică sau personaje luate de la alții.
- În descriere apar mereu: simulare fictivă (la bătălii), voci A.I., sursele de date.
- Memorie: Chatterbox ajunge la 4–6 GB. Nu rula randarea în același timp.

## Surse și licențe

Natural Earth (domeniu public), Terrain Tiles (Mapzen, AWS), ONU World Population Prospects 2024 (CC BY 3.0 IGO), fonturile Anton și Barlow Condensed (OFL), sunetele FluidR3 GM. Muzica e compusă pentru canal.
