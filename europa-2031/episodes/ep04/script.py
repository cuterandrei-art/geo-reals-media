# EUROPA 2031 · Episode 4 · BLACKOUT
# Fictional simulation, told live in present tense. Continues from E3 (16 March 2031, 08:00: Moscow offers a ceasefire to Europe only).
# Narrator: Chatterbox Turbo (MIT), timbre taken from the pilot's synthetic voice. Others: Kokoro / Piper.
VOICES = {
    "N":     ("chatterbox", "narr", None, 1.0),
    "EN1":   ("kokoro", "af_bella", "en-us", 1.08),    # WORLD NOW anchor
    "EN2":   ("kokoro", "bm_george", "en-gb", 1.05),   # GLOBAL ONE anchor
    "FR":    ("kokoro", "ff_siwis", "fr-fr", 1.05),    # EUROPA 24
    "RO":    ("piper", "ro_RO-mihai-medium", None, 0.95),
    "PL":    ("piper", "pl_PL-gosia-medium", None, 0.95),
    "DE":    ("piper", "de_DE-thorsten-medium", None, 0.95),
    "UA":    ("piper", "uk_UA-ukrainian_tts-medium", None, 0.95),
    "RADIO": ("kokoro", "am_michael", "en-us", 1.08),
    "US":    ("kokoro", "am_onyx", "en-us", 1.0),
}

GRIDCALL = ("All stations, all stations. Frequency forty-nine point one and falling. Shedding load now.",
            "All stations, all stations. Frequency forty-nine point one and falling. Shedding load now.")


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
    ("open", "RADIO", "radio", *GRIDCALL, None, dict(title="GRID CONTROL · CONTINENTAL EUROPE", lang="EN"), 0.4),
    N("c0a", "March 17th, 2031. 7:02 p.m. In ninety seconds, the lights go out in eleven countries.",
      "March seventeenth, twenty thirty-one. Seven oh two p.m. In ninety seconds, the lights go out in eleven countries."),
    N("c0b", "No bomb falls on Paris, Berlin or Warsaw. The war simply comes home, through the wires."),
    N("c0c", "And by morning, Europe learns it can only defend its sky for six more days."),
    N("c0d", "This is a simulation. None of it has happened. Yet.", gap=0.4),
    ("title", None, "card", "EUROPA 2031", None, None, dict(kind="title"), 3.2),

    CH("ch1", 1, "THE OFFER", "DAY 11 · 16 MARCH 2031 · 10:00 · BRUSSELS"),
    N("n1", "Rewind one day. In Brussels, twenty-seven governments read Moscow's offer. Stop the war. Leave America out."),
    N("n2", "Some capitals want to say yes before lunch. Their people have seen a nuclear flash twice in one week."),
    N("n2b", "In Paris, a crowd outside parliament chants one word: paix. Peace."),
    N("n3", "Warsaw, Vilnius and Bucharest say no. A deal without America, they say, is an invitation to come back.", gap=0.3),
    ST("pl1", "PL", "A ceasefire without the United States is a gift to Moscow.",
       "Zawieszenie broni bez Stanów Zjednoczonych to prezent dla Moskwy.", "POLISH GOVERNMENT", "pl", "PL"),
    N("n3b", "At the corridor, Lena reads the news on a soldier's phone. If Europe signs now, her brigade stays where it is. Surrounded on three sides.", gap=0.3),
    N("n4", "Washington answers within the hour.", gap=0.25),
    ST("us1", "US", "A separate deal with Moscow would mean a separate war. Without us.",
       "A separate deal with Moscow would mean a separate war. Without us.", "WHITE HOUSE", "us", "EN"),
    N("n5", "By evening, nothing is decided. And Moscow does not wait for answers. It opens a different front. Not at the border. At home.",
      gap=0.5),

    CH("ch2", 2, "ONE MACHINE", "22:00 · EUROPE'S GRID"),
    N("n6", "To understand what comes next, look at Europe at night."),
    N("n7", "From Lisbon to Vilnius, from Sicily to Denmark, most of the continent runs on one electrical grid. One frequency: fifty hertz. About four hundred million people, one machine."),
    N("n7b", "It is so tightly linked that a power station in Portugal feels a breaker opening in Poland a fraction of a second later."),
    N("n8", "If the frequency falls too far, power plants disconnect to protect themselves. Then the next one. Then the next."),
    N("n8b", "Engineers call it a cascade. It can cross a continent faster than a phone call connects."),
    N("n9", "This is real. On April 28th, 2025, Spain and Portugal lost almost all their power in seconds. Some places stayed dark for ten hours. Investigators found no single cause.",
      "This is real. On April twenty-eighth, twenty twenty-five, Spain and Portugal lost almost all their power in seconds. Some places stayed dark for ten hours. Investigators found no single cause."),
    N("n10", "That was an accident. Now imagine someone planning it.", gap=0.5),

    CH("ch3", 3, "THE FIRST NIGHT", "DAY 12 · 17 MARCH · 02:00 · GERMANY"),
    N("n11", "At two in the morning, small drones rise from the backs of trucks parked on European motorways."),
    N("n12", "They do not fly far. Their targets are the big transformer stations that link one country's grid to the next."),
    N("n12b", "Each of those transformers weighs as much as a house, and takes a year or more to build. Europe keeps only a few spares."),
    N("n13", "At the same time, control rooms receive orders nobody sent. Breakers open by themselves. The screens say everything is normal."),
    N("n13b", "In one control room in Poland, the operators watch their own mouse cursor move across the screen and click switches by itself."),
    N("n14", "There is a model for this. On December 23rd, 2015, hackers took over three power companies in western Ukraine and cut power to about two hundred and thirty thousand people. The attack was blamed on a Russian military hacking group called Sandworm.",
      "There is a model for this. On December twenty-third, twenty fifteen, hackers took over three power companies in western Ukraine and cut power to about two hundred and thirty thousand people. The attack was blamed on a Russian military hacking group called Sandworm."),
    N("n15", "Tonight, nine substations burn in Germany, Poland and Czechia. The grid holds. Barely.", gap=0.5),

    N("n15b", "In a control room near Frankfurt, an engineer named Jonas cuts a whole district off by hand, to stop the damage spreading.", gap=0.5),
    CH("ch4", 4, "THE RAILS", "06:00 · POLAND"),
    N("n16", "At dawn, the second wave hits the railways."),
    N("n17", "This has happened before too. In November 2025, an explosion damaged the line from Warsaw to Lublin, a route that carries aid to Ukraine. Poland called it an unprecedented act of sabotage, and blamed two men working for Russia's FSB.",
      "This has happened before too. In November twenty twenty-five, an explosion damaged the line from Warsaw to Lublin, a route that carries aid to Ukraine. Poland called it an unprecedented act of sabotage, and blamed two men working for Russia's F S B."),
    N("n18", "Now there are forty attacks in one morning. Bridges in Poland. Signal cables in Germany. A fire in a tunnel under the Alps."),
    N("n18b", "Each attack is small. A cut cable, a burned signal box. Together, they stop half of Poland's freight trains."),
    N("n19", "A train full of ammunition for the Suwałki corridor stops in a field outside Białystok.",
      "A train full of ammunition for the Suvalki corridor stops in a field outside Bee-a-wistok.", 0.3),
    ("radio1", "RADIO", "radio", "Train four-four-seven holding at kilometre one-twelve. Track cut ahead. No estimate.",
     "Train four-four-seven holding at kilometre one-twelve. Track cut ahead. No estimate.", None,
     dict(title="RAIL CONTROL · BIAŁYSTOK", lang="EN"), 0.3),
    N("n20", "It waits there for nineteen hours. At the corridor, Lena's tanks count every shell.", gap=0.5),

    CH("ch5", 5, "THE WALL", "09:00 · EVERY PHONE IN EUROPE"),
    N("n21", "By nine, the war is on every phone in Europe."),
    N("n22", "A video shows the German chancellor saying Berlin accepts Moscow's offer. It is fake. It has forty million views before lunch."),
    N("n23", "Another shows Romania's president telling soldiers to go home. Also fake. Also everywhere."),
    N("n24", "This is not new either. In March 2022, a fake video of Ukraine's president asking his soldiers to surrender spread online, until platforms took it down.",
      "This is not new either. In March twenty twenty-two, a fake video of Ukraine's president asking his soldiers to surrender spread online, until platforms took it down."),
    N("n24b", "Fact-checkers label the videos within minutes. The labels get a few thousand views. The fakes get millions."),
    N("n25", "This time, the fakes are better. And they come by the thousand.", gap=0.3),
    N("n25b", "By the afternoon, polls say one European in three now wants to accept Moscow's offer."),
    ST("de1", "DE", "The video is fake. Germany has signed nothing.",
       "Das Video ist gefälscht. Deutschland hat nichts unterschrieben.", "GERMAN GOVERNMENT", "de", "DE", 0.5),

    CH("ch6", 6, "THE ROADS WEST", "12:00 · ODESA · THE PRUT"),
    N("n26", "In the south, the war never stopped."),
    N("n27", "Since day three, Moldova has been a battlefield. Today, Russian artillery reaches the edge of Odesa."),
    N("n28", "Half a million people take the roads west. Into Moldova, and across the Prut and the Danube into Romania."),
    N("n28b", "Moldova has about two and a half million people. By evening, one car in ten on its roads has Ukrainian plates."),
    N("n29", "At the Isaccea ferry on the Danube, the line of cars is eleven kilometres long.",
      "At the Isaccha ferry on the Danube, the line of cars is eleven kilometres long."),
    N("n30", "Mihai, the port controller from Constanța, drives a bus of children from the ferry to a school gym. His city has had no power for three days. It takes them in anyway.",
      "Mihai, the port controller from Constanta, drives a bus of children from the ferry to a school gym. His city has had no power for three days. It takes them in anyway.",
      0.3),
    ST("ro1", "RO", "Romania opens every border crossing. No one will be turned away.",
       "România deschide toate punctele de frontieră. Nimeni nu va fi întors din drum.", "ROMANIAN GOVERNMENT", "ro", "RO", 0.35),
    TV("tv1a", "RO", "Half a million refugees at the border.",
       "Jumătate de milion de refugiați la graniță.", 1, "ȘTIRI LIVE", "RO", "500.000 DE REFUGIAȚI LA GRANIȚĂ"),
    TV("tv1b", "UA", "Odesa under fire. The evacuation continues.",
       "Одеса під обстрілом. Евакуація триває.", 1, "UA NOW", "UA", "ОДЕСА ПІД ОБСТРІЛОМ"),
    TV("tv1c", "FR", "The war arrives in European homes.",
       "La guerre arrive dans les foyers européens.", 1, "EUROPA 24", "FR", "LA GUERRE ARRIVE À LA MAISON"),
    TV("tv1d", "EN1", "Sabotage, cyberattacks and fake videos: Europe's home front is under attack.",
       "Sabotage, cyberattacks and fake videos: Europe's home front is under attack.", 1, "WORLD NOW", "EN",
       "EUROPE'S HOME FRONT UNDER ATTACK", 0.5),

    CH("ch7", 7, "19:02", "DAY 12 · 17 MARCH · EVENING"),
    N("n31", "At 7:02 p.m., it all comes together.", "At seven oh two p.m., it all comes together."),
    N("n32", "Three big links trip at once: France to Germany, Germany to Poland, Austria to Italy. In four control rooms, hackers open the breakers. The frequency falls."),
    N("n32b", "The links were built so neighbours could share power. Tonight, they pass the failure from one country to the next."),
    N("n33", "Fifty hertz. Forty-nine point five. Forty-nine point two. At forty-nine, automatic systems start cutting whole regions off, to save the rest.",
      gap=0.3),
    ("radio2", "RADIO", "radio", "Load shedding stage three. Repeat, stage three. Isolate and hold.",
     "Load shedding stage three. Repeat, stage three. Isolate and hold.", None,
     dict(title="GRID CONTROL · CONTINENTAL EUROPE", lang="EN"), 0.3),
    N("n34", "In ninety seconds, the lights go out in eleven countries. More than two hundred million people."),
    N("n35", "Seen from space, Europe suddenly looks the way it did a hundred years ago."),

    N("n35b", "In Berlin, Paris and Warsaw, people step onto their balconies and see the stars above their city for the first time in their lives.", gap=0.6),
    CH("ch8", 8, "THE DARK CONTINENT", "22:00 · EUROPE"),
    N("n36", "Trains stop between stations. Lifts stop between floors. Phone masts run a few hours on batteries, then go quiet."),
    N("n36b", "In Warsaw, a metro train stops in a tunnel under the Vistula. The passengers walk out by phone light, in silence."),
    N("n37", "Hospitals switch to diesel. In Constanța, they have done this for three days. In Vilnius, Rūta's city, for two.",
      "Hospitals switch to diesel. In Constanta, they have done this for three days. In Vilnius, Roota's city, for two."),
    N("n37b", "In Lithuania, Lena's brigade runs on its own generators. For the first time, the soldiers at the front have more light than their families at home."),
    N("n38", "Then the engineers start the long climb back. One power station, one city at a time. They call it a black start."),
    N("n38b", "It is slow on purpose. Turn a city back on too fast, and the grid falls again."),
    N("n39", "By morning, Paris and Madrid have light again. Berlin has half. Warsaw has almost none.", gap=0.5),

    CH("ch9", 9, "THE SHIELD", "DAY 13 · 18 MARCH · 03:00"),
    N("n40", "And then, while half of Europe is still dark, the missiles come."),
    N("n41", "Two hundred drones and forty cruise missiles fly at power plants in Poland, Germany and Romania."),
    N("n41b", "They come low and slow, in waves, to make the defenders fire as many missiles as possible. A drone can cost less than a family car. A Patriot interceptor costs millions."),
    N("n42", "Europe's air defences are real, and growing. Since 2022, more than twenty countries have joined the European Sky Shield Initiative, to buy and run them together.",
      "Europe's air defences are real, and growing. Since twenty twenty-two, more than twenty countries have joined the European Sky Shield Initiative, to buy and run them together."),
    N("n43", "But interceptors are expensive and slow to make. In 2025, the main factory for Patriot missiles delivered about six hundred in a whole year.",
      "But interceptors are expensive and slow to make. In twenty twenty-five, the main factory for Patriot missiles delivered about six hundred in a whole year."),
    N("n44", "Tonight, Europe fires a hundred and ten of them in four hours. Most of the drones fall. Three power plants burn anyway."),

    N("n44b", "On Romania's coast, already dark for four days, the last drones of the night hit the port of Constanța.", "On Romania's coast, already dark for four days, the last drones of the night hit the port of Constanta.", 0.5),
    CH("ch10", 10, "SIX DAYS", "09:00 · NATO HQ · BRUSSELS"),
    N("n45", "At nine, Europe's air defence chiefs meet in Brussels. One slide decides the room."),
    N("n45b", "Generals from twenty countries sit around one table. For a long moment, nobody speaks."),
    N("n46", "At this rate, Europe has air-defence missiles for six more days."),
    N("n46b", "The arithmetic is simple. Europe fires about a hundred and twenty interceptors a night. It has about seven hundred left. The factories add a handful a week."),
    N("n47", "After that, every power plant, every city and every base is open. And Moscow's offer is still on the table.",
      gap=0.5),
    N("n47b", "Washington has more missiles. But since the memo, nobody in Brussels is sure they will come.", gap=0.5),
    N("n48", "What should Europe do? Comment one number. One: take Moscow's offer. Two: ask Washington for every missile it has. Three: strike the launchers inside Russia.",
      gap=0.6),
    N("end", "Next: episode 5. The Istanbul Armistice.", gap=1.6),
]
