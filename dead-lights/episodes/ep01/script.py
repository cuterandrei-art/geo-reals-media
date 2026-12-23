# DEAD LIGHTS · Episode 1 · 72 HOURS
# A fictional zombie outbreak told live, in present tense, on a real map. Numbers come from model.py (stats.json).
VOICES = {
    "N":     ("chatterbox", "narr", None, 1.0),
    "EN1":   ("kokoro", "af_bella", "en-us", 1.08),
    "EN2":   ("kokoro", "bm_george", "en-gb", 1.05),
    "FR":    ("kokoro", "ff_siwis", "fr-fr", 1.05),
    "NL":    ("piper", "nl_BE-nathalie-medium", None, 0.95),      # Ilse
    "NLTV":  ("piper", "nl_BE-nathalie-medium", None, 1.1),
    "RO":    ("piper", "ro_RO-mihai-medium", None, 0.95),
    "PL":    ("piper", "pl_PL-gosia-medium", None, 0.95),
    "DE":    ("piper", "de_DE-thorsten-medium", None, 0.95),
    "RADIO": ("kokoro", "am_michael", "en-us", 1.08),
    "UK":    ("kokoro", "bm_lewis", "en-gb", 1.0),
}


def N(i, sub, spoken=None, gap=0.3):
    return (i, "N", "narr", sub, spoken or sub, None, {}, gap)


def CH(i, num, title, when):
    return (i, None, "chapter", f"CHAPTER {num} · {title}", None, None, dict(num=num, title=title, when=when), 2.4)


def ST(i, role, sub, orig, who, flag, lang, gap=0.3):
    return (i, role, "statement", sub, orig, orig if lang != "EN" else None, dict(who=who, flag=flag, lang=lang), gap)


def RA(i, role, sub, orig, title, lang, gap=0.35):
    return (i, role, "radio", sub, orig, orig if lang != "EN" else None, dict(title=title, lang=lang), gap)


def TV(i, role, sub, orig, grid, ch, lang, head, gap=0.1):
    return (i, role, "tv", sub, orig, orig if lang != "EN" else None, dict(grid=grid, ch=ch, lang=lang, head=head), gap)


LINES = [
    N("c0a", "Day 28. This is Europe at night. Every black hole on this map was a city.",
      "Day twenty-eight. This is Europe at night. Every black hole on this map was a city."),
    N("c0b", "Paris. Berlin. Milan. Madrid. All dark."),
    N("c0c", "It started with one ship, one bite, and one train that left on time.", gap=0.35),
    N("c0d", "This is a simulation. The outbreak is fiction. The map, the cities and the math are real.", gap=0.4),
    ("title", None, "card", "DEAD LIGHTS", None, None, dict(kind="title"), 3.2),

    CH("ch1", 1, "THE SHIP", "DAY 0 · 02:10 · ANTWERP"),
    N("n1", "Antwerp, Belgium. One of the biggest ports in Europe. It is ten past two in the morning."),
    N("n2", "A cargo ship has not answered its radio for nine hours. It drifts into the harbour with its engine running, and nobody at the wheel."),
    N("n3", "Six men go on board. Four come back. One of them has a bite on his hand."),
    N("n4", "He says it was a sailor. He says the sailor was already dead.", gap=0.5),

    CH("ch2", 2, "THE BITE", "DAY 0 · 04:30 · THE HOSPITAL"),
    N("n5", "Ilse is a nurse on the night shift. She cleans the wound. She writes down one word: rabies?",
      "Ilsa is a nurse on the night shift. She cleans the wound. She writes down one word: rabies. With a question mark."),
    N("n6", "It is a good guess. Rabies is real. It travels by bite. It attacks the brain. It can make people violent, and afraid of water."),
    N("n7", "And once the symptoms start, it is almost always fatal. But real rabies is slow. It usually takes two to three months to show."),
    N("n8", "This one takes six hours."),
    N("n9", "At half past eight, the patient dies. At eight thirty-four, he sits up.", gap=0.35),
    RA("il1", "NL", "Room twelve. He's standing up. He has no pulse, and he's standing up.",
       "Kamer twaalf. Hij staat recht. Hij heeft geen hartslag, en hij staat recht.", "HOSPITAL PHONE · ILSE", "NL", 0.5),

    CH("ch3", 3, "THE TRAIN", "DAY 1 · 07:52 · ANTWERP CENTRAL"),
    N("n10", "By the next morning, eleven people have been bitten. Nine are in quarantine. Two went home."),
    N("n11", "One of them takes the 7:52 to Brussels. He has a fever, and a meeting at nine.",
      "One of them takes the seven fifty-two to Brussels. He has a fever, and a meeting at nine."),
    N("n12", "The train is full. It arrives on time."),
    N("n13", "Brussels is the capital of the European Union, and the home of NATO. By noon, it has its first street closed by police.", gap=0.3),
    TV("tv1a", "NLTV", "Several people attacked at Brussels Central station.",
       "Meerdere mensen aangevallen in station Brussel-Centraal.", 1, "VLAANDEREN LIVE", "NL", "AANVAL IN BRUSSEL-CENTRAAL"),
    TV("tv1b", "FR", "Police ask people in Brussels to stay at home.",
       "La police demande aux Bruxellois de rester chez eux.", 1, "EUROPA 24", "FR", "BRUXELLES : RESTEZ CHEZ VOUS"),
    TV("tv1c", "EN1", "Officials say there is no reason to panic.", "Officials say there is no reason to panic.", 1,
       "WORLD NOW", "EN", "NO REASON TO PANIC", 0.5),

    CH("ch4", 4, "THE MATH", "DAY 1 · 21:00"),
    N("n14", "Here is why they are wrong. In 2015, physicists at Cornell University simulated a zombie outbreak across the whole United States.",
      "Here is why they are wrong. In twenty fifteen, physicists at Cornell University simulated a zombie outbreak across the whole United States."),
    N("n15", "Their study was serious. Zombies are a good way to teach how real epidemics move. And their conclusion was short: we are largely doomed."),
    N("n16", "Big cities fall first, and fast. Empty places can hold for weeks, even months."),
    N("n17", "So we built our own model, for Europe. Every light on this map is people. More light means more bites. The dead walk slowly. The trains do not.", gap=0.3),
    N("n18", "One city on day one. Fourteen million people behind the line on day two. More than twenty million on day three.", gap=0.5),

    CH("ch5", 5, "THE AIRPORTS", "DAY 2 · 06:00 · FRANKFURT"),
    N("n19", "On day two, one question decides everything. Do you close the airports?"),
    N("n20", "Closing them costs billions. Keeping them open costs more. The ministers argue for five hours."),
    N("n21", "In those five hours, more than four hundred planes take off from Brussels, Amsterdam, Paris and Frankfurt.", gap=0.3),
    ST("de1", "DE", "We are acting calmly and proportionately.", "Wir handeln ruhig und verhältnismäßig.", "GERMAN GOVERNMENT", "de", "DE"),
    N("n22", "Milan has its first case at lunch on day three. Then Berlin. Then Madrid, before midnight.", gap=0.35),
    N("n23", "Only one country did not wait. At hour forty, before anyone else, London closed everything. The airports. The ferries. The tunnel.", gap=0.3),
    ST("uk1", "UK", "The United Kingdom is closed. No one comes in. No exceptions.",
       "The United Kingdom is closed. No one comes in. No exceptions.", "UK GOVERNMENT", "gb", "EN", 0.5),

    CH("ch6", 6, "THE PLAN", "DAY 2 · 23:00 · NATO"),
    N("n24", "The strange thing is that somebody did write a plan. It is called CONPLAN 8888, Counter-Zombie Dominance.",
      "The strange thing is that somebody did write a plan. It is called con plan eighty-eight eighty-eight. Counter-Zombie Dominance."),
    N("n25", "It is a real document of the United States Strategic Command, from 2011. Young officers used it as a training exercise.",
      "It is a real document of the United States Strategic Command, from twenty eleven. Young officers used it as a training exercise."),
    N("n26", "The authors chose zombies because nobody could ever mistake that for a real plan."),
    N("n27", "Tonight, someone at NATO prints it.", gap=0.5),

    CH("ch7", 7, "THE BRIDGES", "DAY 3 · 18:00 · THE RHINE"),
    N("n28", "The new plan is simple. The dead cannot swim. So hold the rivers."),
    N("n29", "From Rotterdam to Basel, soldiers close the bridges over the Rhine. On the western side, two hundred thousand people are waiting to cross.",
      "From Rotterdam to Basel, soldiers close the bridges over the Rhine. On the western side, two hundred thousand people are waiting to cross."),
    N("n30", "The order is clear. Nobody crosses. For two hours, the line holds.", gap=0.3),
    RA("ra1", "RADIO", "Cologne bridge. They're not dead. They're families. I can't give that order.",
       "Cologne bridge. They're not dead. They're families. I can't give that order.", "NATO NET · COLOGNE", "EN", 0.35),
    N("n31", "At eight in the evening, one officer opens one bridge. Eleven thousand people run across. Three of them have been bitten.", gap=0.6),

    CH("ch8", 8, "LIGHTS OUT", "DAY 3 · 23:40 · ANTWERP"),
    N("n32", "In Antwerp, nobody is left to run the power station. The city goes dark, one street at a time."),
    N("n33", "Ilse is on the hospital roof, with nine patients and one radio. She can see the road to Brussels. There are no headlights on it. Only people, walking.",
      "Ilsa is on the hospital roof, with nine patients and one radio. She can see the road to Brussels. There are no headlights on it. Only people, walking.", 0.35),
    RA("il2", "NL", "This is Antwerp. We are ten. We are still alive. Is anyone listening?",
       "Hier Antwerpen. Wij zijn met tien. Wij leven nog. Luistert er iemand?", "RADIO · ANTWERP · ILSE", "NL", 0.6),

    CH("ch9", 9, "DAY 28", "THE MAP AFTER FOUR WEEKS"),
    N("n34", "Now let the clock run. One week. Seventy-nine million people behind the line."),
    N("n35", "Two weeks. The clusters touch. Three weeks. Hamburg. Budapest."),
    N("n36", "Day 28. The dead hold only a quarter of the land. But half of the people in Europe's cities used to live there.",
      "Day twenty-eight. The dead hold only a quarter of the land. But half of the people in Europe's cities used to live there."),
    N("n37", "The mountains still have light. So does the north. And one island, that closed its doors in time.", gap=0.35),
    N("n38", "Or almost in time.", gap=0.6),
    N("n39", "Where would you go? Comment one number. One: the mountains. Two: an island. Three: stay home, and lock the door.", gap=0.6),
    N("end", "Next: The Island. A ferry is missing in the Channel.", gap=1.6),
]
