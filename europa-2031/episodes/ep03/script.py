# EUROPA 2031 · Episode 3 · THE SUWAŁKI GAP
# Fictional simulation, told live in present tense. Continues from E2 (14 March 2031, 10:00, the leaked memo).
# Narrator: Chatterbox Turbo (MIT), timbre taken from the pilot's synthetic voice. Others: Kokoro / Piper.
VOICES = {
    "N":     ("chatterbox", "narr", None, 1.0),
    "EN1":   ("kokoro", "af_bella", "en-us", 1.08),    # WORLD NOW anchor
    "EN2":   ("kokoro", "bm_george", "en-gb", 1.05),   # GLOBAL ONE anchor
    "FR":    ("kokoro", "ff_siwis", "fr-fr", 1.05),    # EUROPA 24
    "LT":    ("piper", "lt_LT-ingute-medium", None, 0.95),
    "RU1":   ("piper", "ru_RU-denis-medium", None, 0.95),
    "RU2":   ("piper", "ru_RU-dmitri-medium", None, 0.95),
    "PL":    ("piper", "pl_PL-gosia-medium", None, 0.95),
    "DE":    ("piper", "de_DE-thorsten-medium", None, 0.95),
    "RADIO": ("kokoro", "am_michael", "en-us", 1.08),
    "US":    ("kokoro", "am_onyx", "en-us", 1.0),
}

GRID = ("Vilnius grid control. We are losing the whole system. Everything is going down.",
        "Vilniaus tinklo valdymas. Prarandame visą sistemą. Viskas išsijungia.",
        "Vilniaus tinklo valdymas. Prarandame visą sistemą. Viskas išsijungia.")


def N(i, sub, spoken=None, gap=0.3):
    return (i, "N", "narr", sub, spoken or sub, None, {}, gap)


def CH(i, num, title, when):
    return (i, None, "chapter", f"CHAPTER {num} · {title}", None, None, dict(num=num, title=title, when=when), 2.6)


def ST(i, role, sub, orig, who, flag, lang, gap=0.3):
    return (i, role, "statement", sub, orig, orig if lang != "EN" else None, dict(who=who, flag=flag, lang=lang), gap)


def TV(i, role, sub, orig, grid, ch, lang, head, gap=0.1):
    return (i, role, "tv", sub, orig, orig if lang != "EN" else None, dict(grid=grid, ch=ch, lang=lang, head=head), gap)


# (id, role, kind, english subtitle, spoken text, original-language line or None, meta, gap after)
LINES = [
    ("open", "LT", "radio", *GRID, dict(title="GRID CONTROL · VILNIUS", lang="LT"), 0.4),
    N("c0a", "March 15th, 2031. 1:40 p.m. A second sun appears a hundred kilometres above Lithuania.",
      "March fifteenth, twenty thirty-one. One forty p.m. A second sun appears a hundred kilometres above Lithuania."),
    N("c0b", "There is no blast on the ground. No crater. But in one second, a whole country goes dark."),
    N("c0c", "It is the second nuclear weapon of this war. And this time, nobody was looking north."),
    N("c0d", "This is a simulation. None of it has happened. Yet.", gap=0.4),
    ("title", None, "card", "EUROPA 2031", None, None, dict(kind="title"), 3.2),

    CH("ch1", 1, "THE GAP", "DAY 9 · 14 MARCH 2031 · 10:30"),
    N("n1", "Rewind one day. The American strike on the Black Sea Fleet is over, and the whole world is still looking south."),
    N("n2", "But for a week, the real danger has been in the north. Here. The Suwałki Gap.",
      "But for a week, the real danger has been in the north. Here. The Suvalki Gap."),
    N("n3", "A strip of farmland and forest, sixty-five kilometres wide, between Belarus and Russia's exclave of Kaliningrad."),
    N("n4", "It is the only land route from the rest of NATO to Lithuania, Latvia and Estonia. Close it, and six million people are on an island."),
    N("n4b", "And look at the two sides. Kaliningrad is Russia's most heavily armed corner: the Baltic Fleet, Iskander missiles, air defences that reach deep into Poland and Lithuania."),
    N("n4c", "Belarus is on the other side. In December 2025, Moscow said its new Oreshnik missile was on combat duty there.",
      "Belarus is on the other side. In December twenty twenty-five, Moscow said its new Oreshnik missile was on combat duty there."),
    N("n5", "On day seven, Russian and Belarusian columns moved up to the gap. Now they wait. The question is: what are they waiting for?",
      gap=0.5),

    CH("ch2", 2, "THE BRIGADE", "11:00 · RŪDNINKAI, LITHUANIA"),
    N("n6", "Twenty kilometres south of Vilnius, Captain Lena Vogt checks her tanks for the fourth time this morning."),
    N("n7", "She serves in the German brigade in Lithuania. That brigade is real. Germany inaugurated it in Vilnius in May 2025, its first combat brigade stationed permanently outside Germany.",
      "She serves in the German brigade in Lithuania. That brigade is real. Germany inaugurated it in Vilnius in May twenty twenty-five, its first combat brigade stationed permanently outside Germany."),
    N("n8", "The plan was about five thousand soldiers by 2027. In this simulation, they are all here. And since day seven, they are cut off from the south.",
      "The plan was about five thousand soldiers by twenty twenty-seven. In this simulation, they are all here. And since day seven, they are cut off from the south."),
    N("n9", "Lena's orders are simple. Hold the line around Vilnius. Wait for the Poles to open the corridor. Nobody tells her how long that will take.",
      gap=0.3),
    N("n9b", "Her family is in Bavaria. Her last message home was three days ago. It said: we are fine, do not watch the news."),
    ST("de1", "DE", "The brigade stays. We defend Lithuania as we would defend Germany.",
       "Die Brigade bleibt. Wir verteidigen Litauen wie Deutschland selbst.", "GERMAN DEFENCE MINISTRY", "de", "DE", 0.5),

    CH("ch3", 3, "THE READING", "12:00 · VILNIUS · MOSCOW"),
    N("n10", "Two hours earlier, the American memo leaked. One sentence. Constanța is not worth a nuclear exchange.",
      "Two hours earlier, the American memo leaked. One sentence. Constanta is not worth a nuclear exchange."),
    N("n11", "In Vilnius, people read it in a second. If Constanța is not worth it, what are we worth?",
      "In Vilnius, people read it in a second. If Constanta is not worth it, what are we worth?", 0.3),
    ST("lt1", "LT", "We are not a bargaining chip. Lithuania is NATO.",
       "Mes nesame derybų korta. Lietuva yra NATO.", "LITHUANIAN PRESIDENCY", "lt", "LT"),
    N("n12", "In Moscow, they read the same sentence. And they reach a different conclusion.", gap=0.35),
    N("n12b", "On state television, a Kremlin adviser calls NATO a club that protects some members, and not others.", gap=0.35),
    TV("tv1a", "EN1", "The leaked memo raises new doubts about America's commitment to the Baltic states.",
       "The leaked memo raises new doubts about America's commitment to the Baltic states.", 1, "WORLD NOW", "EN",
       "MEMO RAISES DOUBTS OVER BALTIC DEFENCE"),
    TV("tv1b", "LT", "Lithuania asks one question: will NATO defend us?",
       "Lietuva klausia vieno: ar NATO mus apgins?", 1, "BALTIJOS ŽINIOS", "LT", "AR NATO MUS APGINS?"),
    TV("tv1c", "PL", "Poland sends two more divisions to the north-east.",
       "Polska wysyła dwie kolejne dywizje na północny wschód.", 1, "POLSKA INFO", "PL",
       "DWIE DYWIZJE NA PÓŁNOCNY WSCHÓD"),
    TV("tv1d", "RU1", "The West will not die for Vilnius.",
       "Запад не станет умирать за Вильнюс.", 1, "NOVOSTI 1", "RU", "ЗАПАД НЕ УМРЁТ ЗА ВИЛЬНЮС", 0.35),
    N("n13", "By the evening, the waiting is over.", gap=0.5),

    CH("ch4", 4, "THE CABLES", "23:00 · BALTIC SEA"),
    N("n14", "The first blow does not come from the tanks. It comes from the seabed."),
    N("n15", "This has happened before, for real. On Christmas Day 2024, the Estlink 2 power cable between Finland and Estonia was cut. Finnish investigators blamed the anchor of a tanker called Eagle S.",
      "This has happened before, for real. On Christmas Day twenty twenty-four, the Estlink two power cable between Finland and Estonia was cut. Finnish investigators blamed the anchor of a tanker called Eagle S."),
    N("n16", "Six weeks later, in February 2025, the Baltic states unplugged from Russia's power grid and joined Europe's. Since then, their power comes from the west. Under the sea from Sweden and Finland, and over land from Poland.",
      "Six weeks later, in February twenty twenty-five, the Baltic states unplugged from Russia's power grid and joined Europe's. Since then, their power comes from the west. Under the sea from Sweden and Finland, and over land from Poland."),
    N("n17", "Tonight, three old tankers drop anchor at the same time. By midnight, every power cable under the Baltic Sea is dead."),
    N("n18", "One link is left. A single high-voltage line from Poland into Lithuania. And it runs straight through the Suwałki Gap.",
      "One link is left. A single high-voltage line from Poland into Lithuania. And it runs straight through the Suvalki Gap."),
    N("n19", "In the grid control room in Vilnius, an engineer named Rūta watches the map of her country turn from green to yellow.",
      "In the grid control room in Vilnius, an engineer named Roota watches the map of her country turn from green to yellow.",
      0.5),

    CH("ch5", 5, "KALININGRAD", "DAY 10 · 15 MARCH · 02:00"),
    N("n20", "At two in the morning, Kaliningrad fires."),
    N("n21", "Iskander missiles hit the bridges and the railway at Suwałki and Ełk, the roads NATO needs for reinforcements. And one substation, on the Polish side.",
      "Iskander missiles hit the bridges and the railway at Suvalki and Ehlk, the roads NATO needs for reinforcements. And one substation, on the Polish side."),
    N("n22", "Lithuania is now an island in its own grid. Rūta's team has trained for this. The country can run alone, on its own power plants. For a while.",
      "Lithuania is now an island in its own grid. Roota's team has trained for this. The country can run alone, on its own power plants. For a while."),
    N("n22b", "Her job tonight is balance. Every power plant and every city has to be matched, second by second. One mistake, and the whole island trips."),
    N("n23", "At four, the columns move. From Belarus in the east, and from Kaliningrad in the west. They want to meet in the middle.",
      gap=0.3),
    N("n23b", "By five, the two Russian spearheads are twenty kilometres apart. Twenty kilometres from cutting NATO in two.", gap=0.3),
    ST("ru1", "RU1", "Our forces are securing the transit route to Kaliningrad.",
       "Наши войска обеспечивают безопасность транзита в Калининград.", "RUSSIAN DEFENCE MINISTRY", "ru", "RU"),
    ST("pl1", "PL", "Every metre of Polish land will be defended.",
       "Każdy metr polskiej ziemi będzie broniony.", "POLISH GOVERNMENT", "pl", "PL", 0.5),

    CH("ch6", 6, "THE SKY", "05:00 · OVER THE GAP"),
    N("n24", "At five, the sky over the gap fills up. It is the first big air battle of this war, and almost every pilot in it is European."),
    N("n25", "The Americans are still busy over the Black Sea. So it is Polish and Finnish F-35s, Swedish Gripens, German and Italian Eurofighters, Dutch and Norwegian jets.",
      "The Americans are still busy over the Black Sea. So it is Polish and Finnish F thirty-fives, Swedish Gripens, German and Italian Eurofighters, Dutch and Norwegian jets."),
    N("n26", "They have done a small version of this before. In September 2025, Russian drones crossed into Poland. Polish and Dutch fighters shot several down, and NATO launched Eastern Sentry.",
      "They have done a small version of this before. In September twenty twenty-five, Russian drones crossed into Poland. Polish and Dutch fighters shot several down, and NATO launched Eastern Sentry.",
      0.3),
    ("radio1", "RADIO", "radio", "Two bandits down, east of Suwałki. Fox three. Fox three. Splash one.",
     "Two bandits down, east of Suvalki. Fox three. Fox three. Splash one.", None,
     dict(title="AIR NET · NORTH", lang="EN"), 0.3),
    N("n27", "In three hours, Europe loses fourteen jets. Russia loses thirty-one. And the columns on the ground lose their cover."),
    N("n28", "For the first time in this war, Europe is winning something. On its own.", gap=0.5),

    CH("ch7", 7, "THE CORRIDOR", "09:00 · SUWAŁKI GAP"),
    N("n29", "Now the ground war. Polish armoured divisions push north. Lena's brigade pushes south, out of Lithuania, toward them."),
    N("n30", "By noon, the two forces can see each other's smoke. Between them, there is a corridor eight kilometres wide."),
    N("n30b", "The fighting is in villages most Europeans have never heard of. Puńsk. Sejny. Lazdijai. Each one changes hands twice before noon.",
      "The fighting is in villages most Europeans have never heard of. Poonsk. Seiny. Lazdiyai. Each one changes hands twice before noon."),
    N("n30c", "Lena loses four tanks in a single field near the border. She does not stop."),
    N("n31", "It holds. Just. And then Moscow speaks.", gap=0.3),
    ST("ru2", "RU2", "If NATO forces advance any further, Russia will use means that NATO cannot match.",
       "Если силы НАТО продвинутся дальше, Россия применит средства, которым НАТО нечего противопоставить.",
       "RUSSIAN FOREIGN MINISTRY", "ru", "RU", 0.35),
    N("n32", "Everyone remembers 3:12 a.m. over the Black Sea. Nobody knows what Moscow means this time.",
      "Everyone remembers three twelve a.m. over the Black Sea. Nobody knows what Moscow means this time.", 0.5),

    CH("ch8", 8, "THE SECOND SUN", "13:40 · 100 KM ABOVE LITHUANIA"),
    N("n33", "At 1:40 p.m., a single missile rises from Kaliningrad. It does not come down.",
      "At one forty p.m., a single missile rises from Kaliningrad. It does not come down."),
    N("n34", "It explodes a hundred kilometres up, over the middle of Lithuania. Far too high to kill anyone with heat or blast."),
    N("n35", "What it sends down is a pulse. A wave of energy that hits every wire in the country at once. Power lines. Transformers. Phone masts. Cars."),
    N("n36", "This is real physics. In July 1962, America tested a bomb four hundred kilometres above the Pacific. Fourteen hundred kilometres away, in Hawaii, about three hundred streetlights went out.",
      "This is real physics. In July nineteen sixty-two, America tested a bomb four hundred kilometres above the Pacific. Fourteen hundred kilometres away, in Hawaii, about three hundred streetlights went out.",
      0.3),
    N("n37", "In Vilnius, Rūta's screens go black. Then the lights. Then the backup lights. A grid that survived the night on its own is gone in one second.",
      "In Vilnius, Roota's screens go black. Then the lights. Then the backup lights. A grid that survived the night on its own is gone in one second."),
    N("n38", "Nearly three million people. No power. No phones. No internet. In March.", gap=0.6),

    CH("ch9", 9, "THE DARK NORTH", "18:00 · VILNIUS"),
    N("n39", "By evening, it is minus four in Vilnius. The heating is off, because the pumps are off. Water stops on the upper floors."),
    N("n40", "Hospitals run on generators. The ones that still start. Old diesel cars still drive. New ones sit dead in the streets."),
    N("n41", "Lena's tanks are built to survive the pulse. Most of them restart. Her radios work. But the city she guards has gone silent around her.",
      gap=0.35),
    N("n41b", "On the roads south, a line of old cars heads for Poland. Families who still own something that starts.", gap=0.35),
    TV("tv2a", "EN2", "A second nuclear detonation. Lithuania is without power.",
       "A second nuclear detonation. Lithuania is without power.", 2, "GLOBAL ONE", "EN", "NUCLEAR PULSE OVER LITHUANIA"),
    TV("tv2b", "PL", "Lithuania in the dark. Poland sends generators and soldiers.",
       "Litwa w ciemności. Polska wysyła agregaty i żołnierzy.", 2, "POLSKA INFO", "PL", "LITWA W CIEMNOŚCI"),
    TV("tv2c", "FR", "Second nuclear explosion. Europe stands alone in the north.",
       "Deuxième explosion nucléaire. L'Europe est seule au nord.", 2, "EUROPA 24", "FR", "L'EUROPE SEULE AU NORD"),
    TV("tv2d", "DE", "Our soldiers in Lithuania are safe and in position.",
       "Unsere Soldaten in Litauen sind in Sicherheit und in Stellung.", 2, "BERLIN DIREKT", "DE",
       "BRIGADE LITAUEN HÄLT", 0.35),
    N("n42", "Washington condemns the blast in one sentence. It does not say what it will do. After the memo, nobody in Europe expects much."),
    N("n43", "And the corridor holds. Eight kilometres of mud, and the only road north.", gap=0.6),

    CH("ch10", 10, "THE OFFER", "DAY 11 · 16 MARCH · 08:00"),
    N("n44", "The next morning, Moscow makes an offer. Not to NATO. Not to Washington. To Europe.", gap=0.3),
    ST("ru3", "RU2", "We propose an immediate ceasefire to the European states. Without the United States.",
       "Мы предлагаем европейским государствам немедленное прекращение огня. Без Соединённых Штатов.",
       "THE KREMLIN", "ru", "RU", 0.35),
    N("n45", "The terms. The lines freeze where they are. The corridor stays open, under neutral observers. And American troops leave the Baltic states."),
    N("n46", "It is a ceasefire. And it is a wedge, driven straight between Europe and America."),
    N("n46b", "For some capitals, it is tempting. The fighting stops, and nobody has to wait for Washington. For Warsaw and Vilnius, it is a trap. Without America, who stops the next attack?",
      "For some capitals, it is tempting. The fighting stops, and nobody has to wait for Washington. For Warsaw and Vilnius, it is a trap. Without America, who stops the next attack?"),
    N("n47", "In Vilnius, the lights are still out. Rūta works by candlelight. She does not know yet that her country is on the table.",
      "In Vilnius, the lights are still out. Roota works by candlelight. She does not know yet that her country is on the table.",
      0.5),
    N("n48", "Should Europe sign? Comment one number. One: yes, sign without America. Two: no, NATO stays together. Three: only if Washington agrees.",
      gap=0.6),
    N("end", "Next: episode 4. Blackout. The war comes home.", gap=1.6),
]
