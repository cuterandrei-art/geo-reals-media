# Episodul 2: planul de producție

Scenariul (`script.py`) și faptele (`facts.md`) sunt gata. Numărătoarea 193, 192, 149, 20, 12, 7, 2, 1 a ieșit exact din date: listele sunt în `data/world_lists.json`. Lipsesc tabla lumii și modul de randare *The Verdict*.

## Înainte de orice

Reconfirmă cele cinci puncte marcate în `facts.md` (lansări orbitale, litoralul R.D. Congo, Saint-Martin, titlurile nobiliare în Constituția SUA, statutul Chagos). Dacă tratatul Chagos a intrat în vigoare, Regatul Unit are opt fusuri: schimbă replica c4.

## 1. `engine/world.py`: tabla lumii

- Proiecție Equal Earth, centrată pe 10°E, 3840×2160, fără Antarctica. Hartă plină, fără margini albe.
- Granițe din `data/ctry10.json`, grupate după `SOVEREIGNT`, ca teritoriile să se aprindă odată cu țara lor. Atenție la trei cazuri: Palestina apare sub Israel și se desenează gri neutru; Crimeea se dă Ucrainei; zonele din `not_un` rămân gri, fără comentarii.
- Relief: Terrain Tiles la z=4, ca în `data/dem.py` și `prep.py`. Marea ca în episodul 1: bleumarin cu lumină la țărm.
- Insulele mici nu se văd la scara lumii. Desenează un cerc de minimum 7 px pentru țările sub un anumit număr de pixeli și pentru toate punctele din `pins_france` și `pins_usa`.
- Steaguri: `npm pack flag-icons`, varianta 4x3 (MIT), ca în `assets/flags`.

## 2. `engine/verdict.py`: randarea

Refolosește `art.py`, `Show.judge`, `bubble`, `stamp`, `cam_circle` din `hud.py` și funcțiile din `mix.py`. Timpii: replicile una după alta, cu durata reală a wav-ului, `gap` din script și 1,6 s pentru fiecare cartonaș.

Stările unei țări: suspectă (crem cald), pomenită acum (auriu, cu numele mare), achitată (verde scurt, apoi gri-albastru stins), vinovată (steagul ei). Permanent pe ecran: „SUSPECTS LEFT” cu numărul, numele probei, judecătorul în cerc, bula martorului.

| Secțiune | Ce se vede |
|---|---|
| Intrarea | Linia miezului de noapte trece peste lume, un cronometru urcă la 22 de ore. Punctele de start și final sunt „?”. Rusia se aprinde cu 11 fâșii și cade. |
| A, coasta | Cele 43 fără mare se ridică și se sting împreună. Nume mari pentru cele rostite. |
| B, un ceas | Val de 4 secunde de la vest la est: 125 de țări se sting. Apoi India, apoi zoom pe China cu cele cinci fusuri „după soare” tăiate și un singur ceas. |
| Votul | Grilă 5×4 cu cele 20 de steaguri și „WRITE YOUR VERDICT”. |
| C, coroana | Coroane mici peste cele 8 regate, cad pe rând. |
| D, ecuatorul | Linia ecuatorului se desenează peste hartă. Zoom pe Micronezia, distanța de un grad. |
| E, rampa | Zoom pe Alcântara, „0 / 3”. La telescop, locul e ascuns: „THE DEFENDANT'S TERRITORY: ?”. Apoi ecran împărțit SUA / Franța. |
| Numărătoarea | Punctele SUA se aprind pe rând, contor până la 11. „ONE SHORT”. |
| Verdictul | Toate teritoriile Franței se aprind odată. Cele 12 puncte în ordinea rostită, cu ora fiecăruia, contor până la 12. Zoom pe granița cu Brazilia, apoi pe Saint-Martin. |
| Obiecția | Zoom pe Clipperton, crabi desenați din cod. Tabelă: Russia 11, France 10. Întrebarea pentru comentarii. |
| Ieșirea | 12 devine 13. „NEXT TRIAL: AMERICAS, BUT COFFEE IS THE ARMY”, cu loc pentru end screen (864×486). |

Camera se mișcă lent, cu `ease`. Nicio imagine nu stă nemișcată peste 4 secunde.

## 3. Voci

Judecătorul ca în episodul 1 (`narr.sh`). Martorii în `wit.py`, voci neutre, fără accente caricaturale: Rusia am_onyx, China am_michael, Regatul Unit bm_lewis, Luxemburg bf_lily (+2), Brazilia am_puck, SUA am_adam, Franța bf_emma. Ascultă cu Whisper numele grele: Kerguelen, Marquesas, Réunion, Kiribati, Clipperton, Pitcairn.

## 4. Sunet

Muzică: tension la intrare, court la A, game1 la B, tension la vot, game2 la C și D, battle2 la E, tension la numărătoare, triumph la verdict, game1 la obiecție, court la ieșire. Ciocănel la fiecare cartonaș și verdict, clopoțel la fiecare punct din turul Franței.

## 5. Miniatura și titlul

Titlu: „193 Countries on Trial: Who Took 12 Time Zones?”. Miniatura: „12” uriaș, 12 puncte aurii pe harta lumii, ștampila „NOT RUSSIA”, judecătorul cu ochii mari. Fără steagul Franței: ar da răspunsul de gol.

## 6. Shorts

- **S1, sub 45 s:** „One country needs 22 hours to finish New Year's Eve.” Rusia cade, China cade, rămân 20. Se oprește la vot: „One of these twenty.” Nu spune răspunsul.
- **S2, sub 45 s, a doua zi:** SUA contra Franța, numărătoarea până la 11, apoi 12 și Clipperton cu crabii.

## 7. La final

Ciorne în vidIQ cu ora propusă: clipul lung și S1 duminică, 3 ianuarie (18:00 și 20:30), S2 luni, 4 ianuarie, 18:00. Apoi clipurile și întrebarea către Andrei. Nimic nu se publică fără „da”.
