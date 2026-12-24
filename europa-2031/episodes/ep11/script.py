# EUROPA 2031 · Episode 11 · THE EUROPEAN BOMB
# Fictional simulation, told live in present tense. Season 3, first episode. Continues from E10 (May 2033: three trains, four minutes, who presses the button?).
# Narrator: Chatterbox Turbo (MIT), timbre taken from the pilot's synthetic voice. Others: Kokoro / Piper.
VOICES = {
    "N":     ("chatterbox", "narr", None, 1.0),
    "EN1":   ("kokoro", "af_bella", "en-us", 1.08),    # WORLD NOW anchor
    "CL":    ("kokoro", "ff_siwis", "fr-fr", 1.0),     # Claire, president of France (fictional)
    "RT":    ("piper", "lt_LT-ingute-medium", None, 0.95),  # Rūta, Vilnius (fictional): key number three
    "LV":    ("piper", "lv_LV-aivars-medium", None, 1.0),   # Jānis, 21, the wall of ears (fictional)
    "LE":    ("piper", "de_DE-kerstin-low", None, 1.0),     # Major Lena Vogt (fictional): key number one
    "DE":    ("piper", "de_DE-thorsten-medium", None, 0.95),
    "FR":    ("piper", "fr_FR-tom-medium", None, 1.0),
    "IT":    ("piper", "it_IT-paola-medium", None, 1.0),
    "RO":    ("piper", "ro_RO-mihai-medium", None, 0.95),
    "PL":    ("piper", "pl_PL-gosia-medium", None, 0.95),
    "RU2":   ("piper", "ru_RU-dmitri-medium", None, 0.95),
}


def N(i, sub, spoken=None, gap=0.3):
    return (i, "N", "narr", sub, spoken or sub, None, {}, gap)


def CH(i, num, title, when):
    return (i, None, "chapter", f"CHAPTER {num} · {title}", None, None, dict(num=num, title=title, when=when), 2.6)


def ST(i, role, sub, orig, who, flag, lang, gap=0.3):
    return (i, role, "statement", sub, orig, orig if lang != "EN" else None, dict(who=who, flag=flag, lang=lang), gap)


def TV(i, role, sub, orig, grid, ch, lang, head, gap=0.1):
    return (i, role, "tv", sub, orig, orig if lang != "EN" else None, dict(grid=grid, ch=ch, lang=lang, head=head), gap)


def RA(i, role, sub, orig, title, lang, gap=0.3):
    return (i, role, "radio", sub, orig, orig if lang != "EN" else None, dict(title=title, lang=lang), gap)


LINES = [
    RA("open", "RT", "I will not turn it.", "Aš jo nesuksiu.", "KEY ROOM · LUXEMBOURG", "LT", 0.4),
    N("c0a", "September 14th, 2035. A room without windows, deep underground, in Luxembourg. On the screens, forty missiles are flying towards Europe.",
      "September fourteenth, twenty thirty-five. A room without windows, deep underground, in Luxembourg. On the screens, forty missiles are flying towards Europe."),
    N("c0b", "Three people hold three keys. If all three turn, Europe fires its nuclear weapons. Two have turned. The third key belongs to a mother of two. She has fifty-one seconds."),
    N("c0d", "This is a simulation. None of it has happened. Yet.", gap=0.4),
    ("title", None, "card", "EUROPA 2031", None, None, dict(kind="title"), 3.2),

    CH("ch1", 1, "FOUR MINUTES", "25 JANUARY 1995 · REAL HISTORY"),
    N("n1", "To understand her, go back forty years. This part is real."),
    N("n2", "January 25th, 1995. Norway launches a rocket to study the northern lights. The Norwegians told Moscow weeks before. But nobody told the men at the Russian radar.",
      "January twenty-fifth, nineteen ninety-five. Norway launches a rocket to study the northern lights. The Norwegians told Moscow weeks before. But nobody told the men at the Russian radar."),
    N("n3", "They see something that looks like an American missile, fired from a submarine. If it is real, it can reach Russia in ten minutes."),
    N("n4", "The alarm goes all the way up. The next day, the Russian president says that he has used his nuclear briefcase, for the first time."),
    N("n5", "For four minutes, his commanders wait for the order to launch. It does not come. The rocket falls into the sea."),
    N("n6", "Experts still argue about how close it really was. But the lesson is simple. A machine can show you a war that is not there. Remember that.", gap=0.5),

    CH("ch2", 2, "TWENTY LEADERS, ONE CALL", "AUTUMN 2033 · BRUSSELS"),
    N("n7", "Back to the simulation. Autumn 2033. Three Russian trains with warheads still stand in three forests. From there, a missile needs four minutes.",
      "Back to the simulation. Autumn, twenty thirty-three. Three Russian trains with warheads still stand in three forests. From there, a missile needs four minutes."),
    N("n8", "So the new superpower runs a test. Twenty countries, on one video call, with one question. Do we fire back?"),
    N("n9", "One prime minister is on a plane. One is at the dentist. One is on mute, and does not know it."),
    N("n10", "The answer takes fifty-one minutes. By then, the missiles would have landed forty-seven minutes ago."),
    N("n11", "So who presses the button? One president, alone? A machine? For months, nobody finds an answer. The strange thing is, Europe has looked for one before.", gap=0.5),

    CH("ch3", 3, "THE SMALL DOOR", "1957 – 1968 · REAL HISTORY"),
    N("n12", "This part is real. In 1957, twelve years after the war, France, West Germany and Italy secretly agree to work on nuclear weapons together. A few months later, Paris stops it.",
      "This part is real. In nineteen fifty-seven, twelve years after the war, France, West Germany and Italy secretly agree to work on nuclear weapons together. A few months later, Paris stops it."),
    N("n13", "In 1964, the Americans try something else. One warship, with sailors from seven countries. It is a test, for a nuclear fleet that NATO would run together.",
      "In nineteen sixty-four, the Americans try something else. One warship, with sailors from seven countries. It is a test, for a nuclear fleet that NATO would run together."),
    N("n14", "They all speak English. They do not sleep country by country. Even the menu is international. The navy calls it a success. The fleet is never built."),
    N("n15", "Then, in 1968, comes the treaty against the spread of nuclear weapons. But Washington leaves a small door open.",
      "Then, in nineteen sixty-eight, comes the treaty against the spread of nuclear weapons. But Washington leaves a small door open."),
    N("n16", "If Europe ever becomes one state, it tells its allies, that state could inherit the bomb of one of its members. On one condition. It must control its own defence."),
    N("n17", "For sixty-five years, nobody could walk through that door. There was no such country. Now there is.", gap=0.5),

    CH("ch4", 4, "THE HANDOVER", "14 FEBRUARY 2034 · PARIS"),
    N("n18", "February 14th, 2034. Two years after France fired its final warning, Claire puts the French codes on the table.",
      "February fourteenth, twenty thirty-four. Two years after France fired its final warning, Claire puts the French codes on the table."),
    N("n19", "Outside, three hundred thousand people are shouting: the bomb is French. She knows. That is why she has a condition."),
    ST("cl1", "CL", "I give it to you on one condition. Nobody ever holds it alone.", "Je vous la donne à une condition. Que personne ne la tienne jamais seul.", "CLAIRE · PARIS", "fr", "FR"),
    TV("tv1a", "FR", "The French bomb is no longer French.", "La bombe française n'est plus française.", 1, "FRANCE DIRECT", "FR", "LA BOMBE CHANGE DE MAINS"),
    TV("tv1b", "PL", "Poland stops its clock for good.", "Polska zatrzymuje zegar na zawsze.", 1, "POLSKA INFO", "PL", "KONIEC POLSKIEGO ZEGARA"),
    TV("tv1c", "DE", "Whose finger is on the button?", "Wessen Finger liegt auf dem Knopf?", 1, "BERLIN DIREKT", "DE", "WER DRÜCKT DEN KNOPF?"),
    TV("tv1d", "EN1", "Europe now has a bomb of its own.", "Europe now has a bomb of its own.", 1, "WORLD NOW", "EN", "THE EUROPEAN BOMB", 0.4),
    N("n21", "In Warsaw, the Polish clock finally dies, with six days left on it. The engineers who kept their notes bring them to a common lab."),
    N("n22", "Britain stays outside, and keeps its own submarines. But from now on, a British officer sits in the room."),
    N("n23", "Now look at the planes. In 2026, and this is real, about a hundred American nuclear bombs are stored in Europe. European pilots train to carry them. The codes stay in American hands.",
      "Now look at the planes. In twenty twenty-six, and this is real, about a hundred American nuclear bombs are stored in Europe. European pilots train to carry them. The codes stay in American hands."),
    N("n24", "In the simulation, the planes are German, Polish and Swedish. The warheads used to be French. And for the first time, the codes are European."),
    N("n25", "In spring, one Russian train leaves its forest, and goes home. Two of them stay.", gap=0.5),

    CH("ch5", 5, "THREE KEYS", "OCTOBER 2034 · LUXEMBOURG"),
    N("n26", "But who holds the codes? After a year of fighting about it, Europe picks the strangest answer in nuclear history."),
    N("n27", "The president gives the order. Then three people must agree. Three keys, four minutes. If one key does not turn, nothing flies."),
    N("n28", "The first key goes to a soldier. Major Lena Vogt, who guarded the bridge in Narva. The second goes to a judge, from Naples.",
      "The first key goes to a soldier. Major Lena Fogt, who guarded the bridge in Narva. The second goes to a judge, from Naples."),
    N("n29", "The third goes to an ordinary person, from a place that has already seen the flash. Eleven thousand people volunteer."),
    N("n30", "But Rūta is not one of them. She was in the control room when Lithuania went dark, and she wants to forget it. A colleague writes down her name.",
      "But Roota is not one of them. She was in the control room when Lithuania went dark, and she wants to forget it. A colleague writes down her name."),
    N("n31", "They ask her only one question. Why should we give it to you?"),
    ST("lt1", "RT", "Whoever wants this key should never get it.", "Kas nori šito rakto, tam jo duoti negalima.", "RŪTA · VILNIUS", "lt", "LT"),
    N("n32", "She gets it. That night, a general writes in his diary: we have given the bomb a conscience. He does not mean it as a compliment.", gap=0.5),

    CH("ch6", 6, "THE WALL OF EARS", "FINLAND TO THE BLACK SEA"),
    N("n33", "But a bomb is no use against a small drone. This is real: in September 2025, about twenty Russian drones flew into Poland in one night. NATO jets shot down a few, with missiles that cost hundreds of thousands of euros each.",
      "But a bomb is no use against a small drone. This is real: in September, twenty twenty-five, about twenty Russian drones flew into Poland in one night. NATO jets shot down a few, with missiles that cost hundreds of thousands of euros each."),
    N("n34", "Ukraine had a cheaper idea. A microphone and a mobile phone, on top of a pole. Almost ten thousand of them, listening for engines in the dark."),
    N("n35", "One night, they heard eighty-four drones coming. Eighty were shot down. Real, too."),
    N("n36", "In the simulation, Europe builds the same thing, from Finland to the Black Sea. Two hundred thousand ears. And next to them, small cheap drones that hunt other drones."),
    N("n37", "One part of the wall belongs to Jānis. He is twenty-one now, and he still collects trains. On the first night, his wall raises the alarm eleven thousand times. It has discovered wild geese.",
      "One part of the wall belongs to Yahnis. He is twenty-one now, and he still collects trains. On the first night, his wall raises the alarm eleven thousand times. It has discovered wild geese."),
    N("n38", "He spends the whole autumn teaching a machine what a goose sounds like. Everybody laughs at him. Remember the geese."),
    N("n39", "That winter, three hundred drones come out of Belarus, all at once. The wall stops two hundred and ninety-six. For the price of three big missiles.", gap=0.5),

    CH("ch7", 7, "THE WAR GAME", "GERMANY 2025 – BRUSSELS 2035"),
    N("n40", "So, would Russia still attack? People have played that game before. In December 2025, and this is real, sixteen former officials and experts in Germany play a Russian attack on a Lithuanian city.",
      "So, would Russia still attack? People have played that game before. In December, twenty twenty-five, and this is real, sixteen former officials and experts in Germany play a Russian attack on a Lithuanian city."),
    N("n41", "In the game, Russia needs about fifteen thousand soldiers, and a few days. Not because Europe is weak. Because nobody decides."),
    N("n42", "In the Baltic states, officials call it insulting. We are not just a place on a map, they say. We would fight."),
    N("n43", "June 2035. In the simulation, the federation plays the same attack again, on a computer. One thousand times.",
      "June, twenty thirty-five. In the simulation, the federation plays the same attack again, on a computer. One thousand times."),
    N("n44", "In nine hundred and forty-one games, Moscow looks at the wall, the army and the three keys, and stays at home."),
    N("n45", "In fifty-nine games, there is a war. And all fifty-nine begin in the same way. Not with tanks. With a mistake.", gap=0.5),

    CH("ch8", 8, "FIFTY-ONE SECONDS", "14 SEPTEMBER 2035 · 03:12"),
    N("n46", "September 14th. Twelve minutes past three in the morning. The same minute when Constanța went dark.",
      "September fourteenth. Twelve minutes past three in the morning. The same minute when Constanta went dark."),
    N("n47", "The alarm goes off in Luxembourg. Forty missiles, from the east. The first one lands in four minutes. The president gives the order: fire back."),
    N("n48", "Lena turns her key. She has trained for this. Her hand does not even shake."),
    N("n49", "The judge reads the order twice. It is legal. The second key turns."),
    N("n50", "And everybody looks at Rūta.", "And everybody looks at Roota."),
    N("n51", "She remembers the night when it was real. Everything failed at once. The lights, the phones, the radar. But here, everything works. Only one screen is red."),
    N("n52", "She picks up the phone, and calls the wall. One question. What do you hear?"),
    ST("lv1", "LV", "Nothing. Only geese.", "Neko. Tikai zosis.", "JĀNIS · THE WALL", "lv", "LV"),
    N("n53", "Fifty-one seconds. Lena shouts at her. The judge closes his eyes."),
    ST("lt2", "RT", "I will not turn it.", "Aš jo nesuksiu.", "RŪTA · KEY 3", "lt", "LT", 0.5),
    N("n54", "Ten. Five. Zero.", "Ten. ... Five. ... Zero.", 1.8),
    N("n55", "Nothing. No flash. No sound. In Warsaw, a baker opens his shop.", gap=0.6),

    CH("ch9", 9, "THE GHOST", "14 SEPTEMBER 2035 · THE MORNING AFTER"),
    N("n56", "By noon, they have found it. In the night, somebody updated the computer, and loaded the wrong file. It was the war game from June. The forty missiles were game number nine hundred and forty-two."),
    N("n57", "This has happened before. On November 9th, 1979, American screens showed a massive Soviet attack. A test had slipped into the real warning system. It took them almost six minutes to be sure. Real.",
      "This has happened before. On November ninth, nineteen seventy-nine, American screens showed a massive Soviet attack. A test had slipped into the real warning system. It took them almost six minutes to be sure. Real."),
    N("n58", "So a war game almost started the war. One more turn of a key, and Europe would have fired at a ghost."),
    N("n59", "Half of Europe wants to give Rūta a medal. The other half wants to take away her key.", "Half of Europe wants to give Roota a medal. The other half wants to take away her key."),
    TV("tv2a", "IT", "One woman said no.", "Una donna ha detto no.", 2, "ITALIA ORA", "IT", "UNA DONNA HA DETTO NO"),
    TV("tv2b", "RO", "She saved us. This time.", "Ne-a salvat. De data asta.", 2, "ȘTIRI LIVE", "RO", "NE-A SALVAT. DE DATA ASTA"),
    TV("tv2c", "PL", "And if it had been real?", "A gdyby to była prawda?", 2, "POLSKA INFO", "PL", "A GDYBY TO BYŁA PRAWDA?"),
    TV("tv2d", "EN1", "Hero, or weak link?", "Hero, or weak link?", 2, "WORLD NOW", "EN", "HERO OR WEAK LINK?", 0.4),
    ST("le1", "LE", "I obeyed. She was thinking.", "Ich habe gehorcht. Sie hat nachgedacht.", "MAJOR LENA VOGT · KEY 1", "de", "DE"),
    N("n60", "And in Moscow, they have just learned something that no spy could ever tell them."),
    ST("ru1", "RU2", "Europe has three keys. We only need one that hesitates.", "У Европы три ключа. Нам хватит одного, который дрогнет.", "MOSCOW · 21:00", "ru", "RU", 0.5),

    CH("ch10", 10, "THREE KNOCKS", "9 OCTOBER 2035 · BLACK SEA"),
    N("n61", "Four weeks later, off Constanța. The exercise is called Black Sea Shield. Sixty ships, one flag. Even Moldova, the newest member, has sent one. It is a very small ship.",
      "Four weeks later, off Constanta. The exercise is called Black Sea Shield. Sixty ships, one flag. Even Moldova, the newest member, has sent one. It is a very small ship."),
    N("n62", "Mihai watches them from his crane. Then, one after the other, the sixty ships stop their engines. They are listening."),
    N("n63", "There are submarines under the fleet. Four of them. They are not hiding. They want to be heard."),
    N("n64", "At eleven at night, one of them begins to knock. Three knocks. A pause. Three knocks.", gap=3.8),
    RA("ro1", "RO", "Somebody is knocking. Like at a door.", "Bate cineva. Ca la ușă.", "MIHAI · PORT RADIO", "RO", 0.4),
    N("n65", "Three knocks, for three keys. They know about the room. They know about her."),
    N("n66", "In Vilnius, Rūta has left every light on again. She still has the key. Nobody has dared to ask for it back.",
      "In Vilnius, Roota has left every light on again. She still has the key. Nobody has dared to ask for it back.", 0.5),
    N("n67", "And tonight, while the whole continent listens to the Black Sea, a phone rings in Brussels. It rings, and rings. Nobody picks up. It is Greenland.", gap=0.6),
    N("n68", "Would you have turned your key? Comment one number. One: yes. Two: no. Three: I would never take it.", gap=0.6),
    N("end", "Next: episode 12. Greenland.", "Next: episode twelve. Greenland.", 1.6),
]
