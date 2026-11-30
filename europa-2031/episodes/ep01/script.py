# EUROPA 2031 · Episode 1: "World War III Started in the Black Sea". Fictional simulation, told live in present tense.
# Narrator: Chatterbox Turbo (MIT), timbre taken from the pilot's synthetic voice. Others: Kokoro / Piper.
VOICES = {
    "N":     ("chatterbox", "narr", None, 1.0),
    "EN1":   ("kokoro", "af_bella", "en-us", 1.08),    # WORLD NOW anchor
    "EN2":   ("kokoro", "bm_george", "en-gb", 1.05),   # GLOBAL ONE anchor
    "FR":    ("kokoro", "ff_siwis", "fr-fr", 1.05),    # EUROPA 24
    "RO":    ("piper", "ro_RO-mihai-medium", None, 0.95),
    "RU1":   ("piper", "ru_RU-denis-medium", None, 0.95),
    "RU2":   ("piper", "ru_RU-dmitri-medium", None, 1.05),
    "PL":    ("piper", "pl_PL-gosia-medium", None, 0.95),
    "DE":    ("piper", "de_DE-thorsten-medium", None, 0.95),
    "UA":    ("piper", "uk_UA-ukrainian_tts-medium", None, 0.95),
    "RADIO": ("kokoro", "am_michael", "en-us", 1.08),
    "US":    ("kokoro", "am_onyx", "en-us", 1.0),       # White House spokesperson
}

PORT = ("Constanța port control. We've lost all power. Is anyone receiving?",
        "Control port Constanța. Am pierdut complet curentul. Mă aude cineva?",
        "Control port Constanța. Am pierdut complet curentul. Mă aude cineva?")


def N(i, sub, spoken=None, gap=0.3):
    return (i, "N", "narr", sub, spoken or sub, None, {}, gap)


def CH(i, num, title, when):
    return (i, None, "chapter", f"CHAPTER {num} · {title}", None, None, dict(num=num, title=title, when=when), 2.6)


# (id, role, kind, english subtitle, spoken text, original-language line or None, meta, gap after)
LINES = [
    ("open", "RO", "radio", *PORT, dict(title="PORT CONTROL · CONSTANȚA", lang="RO"), 0.5),
    N("n0a", "March 14th, 2031. 3:12 a.m. A nuclear weapon has just exploded over the Black Sea.",
      "March fourteenth, twenty thirty-one. Three twelve a.m. A nuclear weapon has just exploded over the Black Sea."),
    N("n0b", "It is the first nuclear weapon used in war since 1945. And it was fired at NATO.",
      "It is the first nuclear weapon used in war since nineteen forty-five. And it was fired at NATO."),
    N("n0c", "This is a simulation. Every step is built from things already happening today. And it all starts with one drone.",
      gap=0.4),
    ("title", None, "card", "EUROPA 2031", None, None, dict(kind="title"), 3.4),

    CH("ch1", 1, "THE WARNINGS", "2026"),
    N("n1", "To understand 2031, go back to 2026. The war in Ukraine is in its fifth year, and the Black Sea is where it spills over.",
      "To understand twenty thirty-one, go back to twenty twenty-six. The war in Ukraine is in its fifth year, and the Black Sea is where it spills over."),
    N("n2", "Russian drones keep crossing into Romania. In May, one hits an apartment building. In July, Romania shoots down a Russian drone for the first time."),
    N("n3", "In October, Romanian F-16s destroy two attack drones over the sea, and NATO calls emergency talks on the Black Sea.",
      "In October, Romanian F sixteens destroy two attack drones over the sea, and NATO calls emergency talks on the Black Sea."),
    N("n4", "A year earlier, Washington pulled a brigade out of Romania. About a thousand American soldiers stay. America's attention is moving to the Pacific."),
    N("n5", "In November 2026, Russia and Ukraine meet in Abu Dhabi. They agree to swap prisoners. Nothing else.",
      "In November twenty twenty-six, Russia and Ukraine meet in Abu Dhabi. They agree to swap prisoners. Nothing else.", 0.5),

    CH("ch2", 2, "THE QUIET YEARS", "2027–2030"),
    N("n6", "This is where the simulation begins. In 2027, the guns in Ukraine fall silent. Not peace: an armistice along the front line, with no European troops allowed to guard it.",
      "This is where the simulation begins. In twenty twenty-seven, the guns in Ukraine fall silent. Not peace: an armistice along the front line, with no European troops allowed to guard it."),
    N("n7", "That spring, France elects a sovereigntist president, who promises to put France first and keep Brussels out of defence."),
    N("n12", "In 2027, Neptun Deep starts pumping gas from under the Black Sea. The sea is no longer just a border. It is Europe's energy.",
      "In twenty twenty-seven, Neptun Deep starts pumping gas from under the Black Sea. The sea is no longer just a border. It is Europe's energy."),
    N("n8", "In 2028, the new American president keeps moving ships and soldiers toward Asia. Europe promises to spend more on defence, but its factories are slow.",
      "In twenty twenty-eight, the new American president keeps moving ships and soldiers toward Asia. Europe promises to spend more on defence, but its factories are slow."),
    N("n9", "Russia uses the quiet to rebuild. By 2030, its army has one and a half million soldiers, more than before the war.",
      "Russia uses the quiet to rebuild. By twenty thirty, its army has one and a half million soldiers, more than before the war."),
    N("n10", "In Moscow, planners keep asking one question: would America really fight for Constanța?",
      "In Moscow, planners keep asking one question: would America really fight for Constanta?"),
    N("n11", "Every month, another drone strays over Romania, Poland or the Baltic states. People stop reading the alerts."),
    N("n13", "By March 2031, Europe is halfway through rearming. America is busy elsewhere. Moscow sees a window.",
      "By March twenty thirty-one, Europe is halfway through rearming. America is busy elsewhere. Moscow sees a window.", 0.5),

    CH("ch3", 3, "THE DRONE", "DAY 0 · 5 MARCH 2031"),
    N("n14", "Wednesday, March 5th, 2031. Twenty to seven in the morning. A grain ship waits to enter the Sulina channel, inside Romanian waters.",
      "Wednesday, March fifth, twenty thirty-one. Twenty to seven in the morning. A grain ship waits to enter the Sulina channel, inside Romanian waters."),
    N("n15", "A drone comes in low from the sea and hits the ship near the waterline. Three sailors die.", gap=0.35),
    ("tv1a", "EN1", "tv", "Breaking news out of Romania: a cargo ship has been hit in the Black Sea.",
     "Breaking news out of Romania: a cargo ship has been hit in the Black Sea.", None,
     dict(grid=1, ch="WORLD NOW", lang="EN", head="CARGO SHIP HIT IN BLACK SEA"), 0.1),
    ("tv1b", "FR", "tv", "A cargo ship hit by a drone off Romania.",
     "Un cargo touché par un drone au large de la Roumanie.", "Un cargo touché par un drone au large de la Roumanie.",
     dict(grid=1, ch="EUROPA 24", lang="FR", head="CARGO TOUCHÉ AU LARGE DE LA ROUMANIE"), 0.1),
    ("tv1c", "RO", "tv", "Explosion in Romanian waters, near Sulina.",
     "Explozie în apele românești, lângă Sulina.", "Explozie în apele românești, lângă Sulina.",
     dict(grid=1, ch="ȘTIRI LIVE", lang="RO", head="EXPLOZIE LÂNGĂ SULINA"), 0.3),
    N("n16", "Nobody claims it. Moscow says it has no information. Kyiv says the drone was Russian. Bucharest says it will find out.", gap=0.5),

    CH("ch4", 4, "THE BLOCKADE", "DAY 1 · 6 MARCH 2031"),
    N("n17", "The next morning, Moscow closes the western Black Sea, for what it calls naval exercises.", gap=0.25),
    ("rumod", "RU1", "statement", "The western Black Sea is closed to all vessels until further notice.",
     "Западная часть Чёрного моря закрыта для всех судов до особого распоряжения.",
     "Западная часть Чёрного моря закрыта для всех судов до особого распоряжения.",
     dict(who="RUSSIAN MINISTRY OF DEFENCE", flag="ru", lang="RU"), 0.25),
    N("n18", "Within hours, the ships stop. Tankers turn back toward the Bosphorus. Insurance for Black Sea cargo jumps tenfold."),
    N("n19", "Romania's navy has three frigates. Russia's rebuilt Black Sea Fleet has many times that. Turkey, which controls the Bosphorus, says nothing.", gap=0.25),
    ("ropres", "RO", "statement", "Romania requests urgent consultations under Article 4 of the NATO Treaty.",
     "România solicită consultări urgente în baza Articolului 4 al Tratatului NATO.",
     "România solicită consultări urgente în baza Articolului 4 al Tratatului NATO.",
     dict(who="ROMANIAN PRESIDENCY", flag="ro", lang="RO"), 0.25),
    N("n20", "Airlines reroute. On the flight radar, the sky over the Black Sea empties.", gap=0.5),

    CH("ch5", 5, "MOLDOVA", "DAYS 3–4 · 8–9 MARCH 2031"),
    N("n21", "Day 3. In Chișinău, crowds storm the parliament. At the same moment, Russian troops in Transnistria move west.",
      "Day three. In Kishinau, crowds storm the parliament. At the same moment, Russian troops in Transnistria move west."),
    N("n22", "Moldova's army has about six thousand soldiers. Its government asks Romania for help, and Bucharest has hours to decide."),
    N("n23", "Day 4. Romanian units cross the Prut. For the first time, a NATO army is fighting Russian soldiers.",
      "Day four. Romanian units cross the Prut. For the first time, a NATO army is fighting Russian soldiers.", 0.5),

    CH("ch6", 6, "THE AIR BASE", "DAY 6 · 11 MARCH 2031"),
    N("n24", "Day 6. Just before dawn, at the NATO air base near Constanța.",
      "Day six. Just before dawn, at the NATO air base near Constanta.", 0.25),
    ("radar", "RADIO", "radio", "Kogălniceanu, two fast movers, low over the sea. Inbound. Ninety seconds.",
     "Kogalnicheanu, two fast movers, low over the sea. Inbound. Ninety seconds.", None,
     dict(title="RADAR · KOGĂLNICEANU AIR BASE", lang="EN"), 0.3),
    N("n25", "Two missiles hit Mihail Kogălniceanu air base. Forty-one dead: Romanian, American and French soldiers.",
      "Two missiles hit Mihail Kogalnicheanu air base. Forty-one dead: Romanian, American and French soldiers."),
    N("n26", "This is no longer an incident. It is an attack on NATO territory.", gap=0.35),
    ("tv2a", "EN2", "tv", "NATO has invoked Article 5.", "NATO has invoked Article Five.", None,
     dict(grid=2, ch="GLOBAL ONE", lang="EN", head="NATO INVOKES ARTICLE 5"), 0.1),
    ("tv2b", "PL", "tv", "NATO triggers Article 5. Poland puts its army on alert.",
     "NATO uruchamia artykuł piąty. Polska stawia armię w stan gotowości.",
     "NATO uruchamia artykuł piąty. Polska stawia armię w stan gotowości.",
     dict(grid=2, ch="POLSKA INFO", lang="PL", head="ARTYKUŁ 5 URUCHOMIONY"), 0.1),
    ("tv2c", "DE", "tv", "NATO declares the alliance case.",
     "Die Nato ruft den Bündnisfall aus.", "Die NATO ruft den Bündnisfall aus.",
     dict(grid=2, ch="BERLIN DIREKT", lang="DE", head="NATO RUFT BÜNDNISFALL AUS"), 0.1),
    ("tv2d", "UA", "tv", "Europe is at war.", "європа у стані війни.", "Європа у стані війни.",
     dict(grid=2, ch="UA NOW", lang="UA", head="ЄВРОПА У СТАНІ ВІЙНИ"), 0.5),

    CH("ch7", 7, "THE GAP", "DAY 7 · 12 MARCH 2031"),
    N("n27", "Day 7. Russian and Belarusian columns move on the Suwałki Gap, the strip of land between Belarus and Kaliningrad.",
      "Day seven. Russian and Belarusian columns move on the Suvalki Gap, the strip of land between Belarus and Kaliningrad."),
    N("n28", "It is only sixty-five kilometres wide, and it is the only land link between six million people in the Baltic states and the rest of NATO."),
    N("n29", "The German brigade in Lithuania is cut off from the south. Poland mobilises."),
    N("n30", "That night, NATO jets strike the Russian airfields in Crimea, where the missiles came from.", gap=0.5),

    CH("ch8", 8, "THE WAIT", "DAY 8 · 13 MARCH 2031"),
    N("n31", "Day 8. Europe holds its breath. Stock markets fall eleven percent. Gas prices triple. Flights over Eastern Europe stop.",
      "Day eight. Europe holds its breath. Stock markets fall eleven percent. Gas prices triple. Flights over Eastern Europe stop.", 0.3),
    ("usstm", "US", "statement", "The United States will defend every inch of NATO territory.",
     "The United States will defend every inch of NATO territory.", None,
     dict(who="WHITE HOUSE", flag="us", lang="EN"), 0.3),
    N("n32", "In private, the President's advisers warn against anything that could start a nuclear exchange.", gap=0.3),
    ("rustm", "RU1", "statement", "Any strike on Russian territory will be answered with all available means.",
     "Любой удар по территории России получит ответ всеми имеющимися средствами.",
     "Любой удар по территории России получит ответ всеми имеющимися средствами.",
     dict(who="KREMLIN", flag="ru", lang="RU"), 0.3),
    N("n33", "Moscow calls the strikes in Crimea an attack on Russia itself.", gap=0.5),

    CH("ch9", 9, "03:12", "DAY 9 · 14 MARCH 2031"),
    N("n34", "Day 9. A NATO naval task force sails a hundred and fifty kilometres off the Romanian coast.",
      "Day nine. A NATO naval task force sails a hundred and fifty kilometres off the Romanian coast."),
    N("n35", "At 3:12 a.m., a single missile leaves Crimea. It is not aimed at a city. It is aimed at the sea.",
      "At three twelve a.m., a single missile leaves Crimea. It is not aimed at a city. It is aimed at the sea."),
    N("n36", "A low-yield nuclear warhead explodes over the task force.", gap=1.4),
    ("rutv", "RU2", "statement", "That was a warning. There won't be another.",
     "Это было предупреждение. Другого не будет.", "Это было предупреждение. Другого не будет.",
     dict(who="RUSSIAN STATE TELEVISION", flag="ru", lang="RU"), 0.3),
    N("n37", "The pulse knocks out the power grid along the coast. The lights of Constanța go out.",
      "The pulse knocks out the power grid along the coast. The lights of Constanta go out.", 0.3),
    ("open2", "RO", "radio", *PORT, dict(title="PORT CONTROL · CONSTANȚA", lang="RO"), 0.4),
    N("n38", "NATO has six hours to answer. It has four options."),
    N("n39", "Answer with one nuclear strike on a Russian military target. Hit the Black Sea Fleet with everything else. Call for a ceasefire now. Or absorb the blow, and wait.",
      gap=0.6),
    N("end", "What would you do? Tell us in the comments. Next: Six Hours. NATO's answer, hour by hour.", gap=1.5),
]
