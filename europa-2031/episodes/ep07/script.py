# EUROPA 2031 · Episode 7 · WHO HOLDS THE BUTTON?
# Fictional simulation, told live in present tense. Continues from E6 (4 December 2031: a federation of 18 founders, without France).
# Narrator: Chatterbox Turbo (MIT), timbre taken from the pilot's synthetic voice. Others: Kokoro / Piper.
VOICES = {
    "N":     ("chatterbox", "narr", None, 1.0),
    "EN1":   ("kokoro", "af_bella", "en-us", 1.08),    # WORLD NOW anchor
    "EN2":   ("kokoro", "bm_george", "en-gb", 1.05),   # GLOBAL ONE anchor
    "UK":    ("kokoro", "bf_emma", "en-gb", 1.03),     # British government
    "FR":    ("kokoro", "ff_siwis", "fr-fr", 1.05),    # EUROPA 24 / Élysée
    "FRM":   ("piper", "fr_FR-tom-medium", None, 1.0), # French air control
    "NO":    ("piper", "no_NO-talesyntese-medium", None, 1.0),
    "RO":    ("piper", "ro_RO-mihai-medium", None, 0.95),
    "RU":    ("piper", "ru_RU-denis-medium", None, 0.95),
    "PL":    ("piper", "pl_PL-gosia-medium", None, 0.95),
    "DE":    ("piper", "de_DE-thorsten-medium", None, 0.95),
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
    RA("open", "FRM", "Authorization confirmed. One weapon. No second one.", "Autorisation confirmée. Une seule arme. Pas de deuxième.",
       "FRENCH STRATEGIC AIR FORCES", "FR", 0.4),
    N("c0a", "February 14th, 2032. 4:40 in the morning. Off northern Norway, a French jet drops a nuclear missile. It will fly for eight minutes.",
      "February fourteenth, twenty thirty-two. Four forty in the morning. Off northern Norway, a French jet drops a nuclear missile. It will fly for eight minutes."),
    N("c0b", "One man gave the order. He asked nobody else in Europe."),
    N("c0d", "This is a simulation. None of it has happened. Yet.", gap=0.4),
    ("title", None, "card", "EUROPA 2031", None, None, dict(kind="title"), 3.2),

    CH("ch1", 1, "NO UMBRELLA", "JANUARY 2032 · WARSAW"),
    N("n1", "Rewind five weeks. Europe's new federation has eighteen founding countries, a budget, and a plan for one army."),
    N("n2", "It does not have a single nuclear weapon."),
    N("n3", "For eighty years, that was America's job. Then came Constanța, and one leaked sentence from Washington: the city was not worth a nuclear exchange.",
      "For eighty years, that was America's job. Then came Constanta, and one leaked sentence from Washington: the city was not worth a nuclear exchange."),
    N("n4", "Nobody in Warsaw, Bucharest or Vilnius has forgotten it."),
    N("n4b", "In Constanța, Mihai's port is still half rebuilt. The clock at the grain terminal stopped at twelve minutes past three. Nobody wants to fix it.",
      "In Constanta, Mihai's port is still half rebuilt. The clock at the grain terminal stopped at twelve minutes past three. Nobody wants to fix it."),
    N("n5", "So in January, the founders meet in Warsaw with one question on the table. If Russia uses the bomb again, who answers?"),
    N("n6", "In the whole European Union, only one country could. And it has just walked out of the room.", gap=0.5),

    CH("ch2", 2, "ONE MAN, ONE BUTTON", "HOW IT REALLY WORKS"),
    N("n7", "This part is real. France has about two hundred and ninety nuclear warheads."),
    N("n8", "Most of them are on four submarines, based at Île Longue, in Brittany. At least one is always at sea, hidden.",
      "Most of them are on four submarines, based at Eel Long, in Brittany. At least one is always at sea, hidden."),
    N("n9", "The rest are carried by Rafale fighter jets: about fifty aircraft, with a missile that flies up to five hundred kilometres.",
      "The rest are carried by Rafahl fighter jets: about fifty aircraft, with a missile that flies up to five hundred kilometers."),
    N("n9b", "Russia has about fifteen times more. But the French idea was never to win a nuclear war. It is to make one cost more than France is worth."),
    N("n10", "Only one person can order their use: the president of France. No parliament votes on it. No ally has a say."),
    N("n11", "In March 2026, Paris offered Europe something new. It was called forward deterrence. French nuclear jets could be sent, for a time, to allied countries.",
      "In March twenty twenty-six, Paris offered Europe something new. It was called forward deterrence. French nuclear jets could be sent, for a time, to allied countries."),
    N("n12", "By that October, ten countries had joined, from Germany and Poland to Norway. Romania and the Baltic states were not on the list."),
    N("n13", "And there was one condition, in the president's own speech: there will be no sharing of the ultimate decision.", gap=0.5),

    CH("ch3", 3, "PARIS SAYS NO", "19 JANUARY 2032 · ÉLYSÉE PALACE"),
    N("n14", "Now the simulation. The founders send Paris an offer."),
    N("n15", "Europe will help pay for France's nuclear weapons. In return, it wants a seat at the table: a council of five countries that must be asked before any launch."),
    N("n16", "France's sovereigntist president reads it, and calls the cameras."),
    ST("fr1", "FR", "The French bomb protects France. We do not share the button.",
       "La bombe française protège la France. On ne partage pas le bouton.", "ÉLYSÉE PALACE", "fr", "FR"),
    N("n17", "Then he goes further. He ends forward deterrence. The French jets stationed in Poland fly home the same week."),
    N("n18", "At the air base, Polish crews watch them leave. Nobody waves."),
    N("n19", "France votes in April. In Paris, saying no to Europe wins votes. In Warsaw, it sounds like an alarm.", gap=0.5),

    CH("ch4", 4, "HALF AN UMBRELLA", "22 JANUARY 2032 · LONDON"),
    N("n20", "There is a second button in Europe. It is in London, outside the European Union."),
    N("n21", "Britain has four nuclear submarines too. It has kept one at sea since 1969, and it assigns them to the defence of NATO.",
      "Britain has four nuclear submarines too. It has kept one at sea since nineteen sixty-nine, and it assigns them to the defence of NATO."),
    N("n22", "In July 2025, London and Paris even signed a declaration. There is no extreme threat to Europe, it says, that would not prompt a response by our two nations.",
      "In July twenty twenty-five, London and Paris even signed a declaration. There is no extreme threat to Europe, it says, that would not prompt a response by our two nations."),
    N("n23", "But Britain buys its Trident missiles from the United States. And after Constanța, every European general asks how long that can be trusted.",
      "But Britain buys its Trident missiles from the United States. And after Constanta, every European general asks how long that can be trusted."),
    ST("uk1", "UK", "A nuclear attack on the federation would meet a British answer. The decision stays in London.",
       "A nuclear attack on the federation would meet a British answer. The decision stays in London.", "BRITISH GOVERNMENT", "gb", "EN"),
    N("n24", "It covers a nuclear attack. It does not cover blackmail, or drones, or a blockade. The newspapers call it half an umbrella."),
    N("n25", "Moscow reads the newspapers too.", gap=0.5),

    CH("ch5", 5, "THE HARBOUR", "2 FEBRUARY 2032 · BRITTANY"),
    N("n26", "February 2nd, before dawn. An explosion under water, at the mouth of the harbour of Brest.",
      "February second, before dawn. An explosion under water, at the mouth of the harbour of Brest."),
    N("n27", "It is a drone, the size of a car. It was waiting on the sea floor. It misses the submarine by three hundred metres."),
    N("n28", "Nobody dies. But the only way out of Île Longue is now a minefield. Three of France's four submarines are locked inside.",
      "Nobody dies. But the only way out of Eel Long is now a minefield. Three of France's four submarines are locked inside."),
    N("n29", "The fourth is somewhere in the Atlantic. Alone."),
    N("n29b", "In Paris, the generals repeat two words from French doctrine: vital interests. Touch them, and France may use the bomb. No president has ever said exactly what they are. That is the point."),
    TV("tv1a", "FR", "Explosion off Brest. The navy closes the harbour.", "Explosion au large de Brest. La marine ferme la rade.", 1,
       "EUROPA 24", "FR", "EXPLOSION DEVANT BREST"),
    TV("tv1b", "EN2", "Someone has just attacked France's nuclear deterrent.", "Someone has just attacked France's nuclear deterrent.", 1,
       "GLOBAL ONE", "EN", "FRENCH NUCLEAR PORT BLOCKED"),
    TV("tv1c", "DE", "Berlin asks: was it a test?", "Berlin fragt: War das ein Test?", 1,
       "BERLIN DIREKT", "DE", "WAR DAS EIN TEST?", 0.4),
    N("n30", "Moscow says it knows nothing. Eight days later, it says a lot more.", gap=0.5),

    CH("ch6", 6, "THE ULTIMATUM", "10 FEBRUARY 2032 · MOSCOW"),
    N("n31", "On February 10th, the Kremlin publishes one page.", "On February tenth, the Kremlin publishes one page."),
    N("n32", "France must never join the federation. It must never again send nuclear weapons east of the Rhine. It has seventy-two hours to sign."),
    ST("ru1", "RU", "If Paris refuses, Paris will be a target.",
       "Если Париж откажется, Париж станет целью.", "RUSSIAN DEFENCE MINISTRY", "ru", "RU"),
    N("n33", "In Kaliningrad, missile launchers leave their hangars. This time, they want to be seen."),
    N("n33b", "From Kaliningrad to Paris, it is about fourteen hundred kilometres. A ballistic missile needs about ten minutes.",
      "From Kaliningrad to Paris, it is about fourteen hundred kilometers. A ballistic missile needs about ten minutes."),
    N("n34", "In Paris, the motorways fill up in one night. Trains to the south are sold out. The Metro opens its deepest stations as shelters."),
    N("n35", "In Vilnius, Rūta sends her children to the countryside. She has already lived through one nuclear flash. She tells a friend in Paris: fill the bathtub, buy a radio.",
      "In Vilnius, Roota sends her children to the countryside. She has already lived through one nuclear flash. She tells a friend in Paris: fill the bathtub, buy a radio."),
    N("n36", "The eighteen founders promise France their help. The president answers with two words. No, thank you.", gap=0.5),

    CH("ch7", 7, "THE FINAL WARNING", "12 FEBRUARY 2032 · THE BUNKER"),
    N("n37", "Under the Élysée Palace, four options are on the table.", "Under the Elysay Palace, four options are on the table."),
    N("n38", "One: sign. Two: ask Washington for help. Three: strike Kaliningrad with ordinary missiles, and risk a real war."),
    N("n39", "And four. The one only France has.", gap=0.4),
    N("n40", "This is real too. French doctrine allows a nuclear warning shot. It was designed in the 1970s, and it is called the final warning.",
      "This is real too. French doctrine allows a nuclear warning shot. It was designed in the nineteen seventies, and it is called the final warning."),
    N("n41", "It is limited. It can only happen once. Its message is simple: you have reached our vital interests. The next one is not a warning."),
    N("n42", "No president has ever used it."),
    N("n42b", "Someone in the room asks what happens if the warning fails. Nobody answers."),
    N("n43", "At nine in the evening on the 13th, one hour before the ultimatum ends, this one picks up the phone.",
      "At nine in the evening on the thirteenth, one hour before the ultimatum ends, this one picks up the phone."),
    N("n44", "Washington and London are told. Berlin and Warsaw are not."),
    N("n44b", "At ten, the deadline passes. Paris has not signed.", gap=0.5),

    CH("ch8", 8, "EIGHT MINUTES", "14 FEBRUARY 2032 · BARENTS SEA"),
    N("n45", "Just after midnight, two Rafales take off from Saint-Dizier, in eastern France. Only one carries the weapon.",
      "Just after midnight, two Rafahls take off from San Deezyay, in eastern France. Only one carries the weapon."),
    N("n45b", "The pilot has trained for this flight for ten years. He was always told it would never happen."),
    N("n46", "They fly north for more than four hours. Over the North Sea, then along the coast of Norway. Tankers refuel them in the dark."),
    N("n47", "Norwegian radar sees them. Oslo calls Paris. Nobody picks up."),
    N("n48", "At 4:40, the missile drops, and its engine lights. The target is an empty piece of sea, four hundred kilometres from the nearest coast.",
      "At four forty, the missile drops, and its engine lights. The target is an empty piece of sea, four hundred kilometers from the nearest coast."),
    N("n49", "Eight minutes.", gap=0.8),
    N("n50", "At 4:48, a second sun rises over the Barents Sea.",
      "At four forty-eight, a second sun rises over the Barents Sea.", 1.2),
    N("n51", "It is the first French nuclear explosion since January 1996. And the third in Europe in less than a year.",
      "It is the first French nuclear explosion since January nineteen ninety-six. And the third in Europe in less than a year."),
    ST("fr2", "FR", "This was our only warning. There will not be another.",
       "C'était notre unique avertissement. Il n'y en aura pas d'autre.", "ÉLYSÉE PALACE", "fr", "FR", 0.5),

    CH("ch9", 9, "THE LONGEST MORNING", "14 FEBRUARY 2032 · 05:00"),
    N("n52", "For five hours, Moscow says nothing. Every radar in Europe is pointed east."),
    TV("tv2a", "NO", "Nuclear explosion over the Barents Sea. Stay indoors.", "Atomeksplosjon over Barentshavet. Hold dere innendørs.", 2,
       "NORDIC 1", "NO", "ATOMEKSPLOSJON I BARENTSHAVET"),
    TV("tv2b", "EN1", "France has fired a nuclear weapon. We are waiting for Moscow.", "France has fired a nuclear weapon. We are waiting for Moscow.", 2,
       "WORLD NOW", "EN", "FRANCE FIRES NUCLEAR WARNING"),
    TV("tv2c", "RO", "France used the bomb. For itself, not for Europe.", "Franța a folosit bomba. Pentru ea, nu pentru Europa.", 2,
       "ȘTIRI LIVE", "RO", "FRANȚA A TRAS. PENTRU EA."),
    TV("tv2d", "PL", "Warsaw learned about it from television.", "Warszawa dowiedziała się o tym z telewizji.", 2,
       "POLSKA INFO", "PL", "WARSZAWA NIC NIE WIEDZIAŁA", 0.4),
    N("n53", "In northern Norway, pharmacies hand out iodine tablets. The fishing fleet is called back to port. The wind, this time, blows away from land."),
    N("n53b", "A Norwegian captain filmed it from his deck, far to the south. By breakfast, half the planet has seen his video."),
    N("n54", "Then, at ten in the morning, satellites see it. In Kaliningrad, the launchers go back into their hangars."),
    N("n55", "The ultimatum is never mentioned again. The warning worked."),
    N("n56", "In Paris, some people dance in the street. Others stand in silence with candles. In nine weeks, all of them will vote."),
    N("n57", "But in the east, people notice something else. When Constanța burned, France did not fire. When Lithuania went dark, France did not fire.",
      "But in the east, people notice something else. When Constanta burned, France did not fire. When Lithuania went dark, France did not fire."),
    N("n58", "France fired for France.", gap=0.5),

    CH("ch10", 10, "WARSAW", "20 FEBRUARY 2032 · POLAND"),
    N("n59", "Six days later, Poland speaks. The idea is not new. In February 2026, Poland's real president already called for a path to Polish nuclear potential.",
      "Six days later, Poland speaks. The idea is not new. In February twenty twenty-six, Poland's real president already called for a path to Polish nuclear potential."),
    N("n60", "Back then, it was a debate. Tonight, it is an announcement."),
    ST("pl1", "PL", "Nobody else will press the button for us. Poland is starting its own nuclear programme.",
       "Nikt nie naciśnie przycisku za nas. Polska rozpoczyna własny program nuklearny.", "POLISH GOVERNMENT", "pl", "PL"),
    N("n61", "Poland signed the treaty that forbids it. To leave, a country must give three months' notice. The clock starts tonight."),
    N("n61b", "Building a bomb would take Poland years. But everyone in the region hears the same message: do not wait for Paris, do not wait for Washington."),
    N("n62", "Within hours, Ankara says it is watching closely. So does Stockholm."),
    N("n63", "One warning shot stopped one war. It may have started a race."),
    N("n64", "So who should hold Europe's button? Comment one number. One: France alone. Two: Europe, together. Three: nobody.", gap=0.6),
    N("end", "Next: episode 8. The French election.", "Next: episode eight. The French election.", 1.6),
]
