# EUROPA 2031 · Episode 2 · SIX HOURS
# Fictional simulation, told live in present tense. Continues from E1 (14 March 2031, 03:12, Bucharest time).
# Narrator: Chatterbox Turbo (MIT), timbre taken from the pilot's synthetic voice. Others: Kokoro / Piper.
VOICES = {
    "N":     ("chatterbox", "narr", None, 1.0),
    "EN1":   ("kokoro", "af_bella", "en-us", 1.08),    # WORLD NOW anchor
    "EN2":   ("kokoro", "bm_george", "en-gb", 1.05),   # GLOBAL ONE anchor / UK statement
    "FR":    ("kokoro", "ff_siwis", "fr-fr", 1.05),    # EUROPA 24 / Élysée
    "RO":    ("piper", "ro_RO-mihai-medium", None, 0.95),
    "RU1":   ("piper", "ru_RU-denis-medium", None, 0.95),
    "PL":    ("piper", "pl_PL-gosia-medium", None, 0.95),
    "DE":    ("piper", "de_DE-thorsten-medium", None, 0.95),
    "TR":    ("piper", "tr_TR-dfki-medium", None, 0.95),
    "RADIO": ("kokoro", "am_michael", "en-us", 1.08),
    "US":    ("kokoro", "am_onyx", "en-us", 1.0),       # White House
}

PORT = ("Constanța port control. Everything is dark. A ship is burning by the breakwater.",
        "Control port Constanța. Totul e stins. Arde o navă lângă dig.",
        "Control port Constanța. Totul e stins. Arde o navă lângă dig.")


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
    ("open", "RO", "radio", *PORT, dict(title="PORT CONTROL · CONSTANȚA", lang="RO"), 0.4),
    N("c0a", "3:12 a.m. A nuclear weapon has just exploded over the Black Sea, and NATO has six hours to answer.",
      "Three twelve a.m. A nuclear weapon has just exploded over the Black Sea, and NATO has six hours to answer."),
    N("c0b", "Every hour, a different capital. And at the end, one sentence that splits the West."),
    N("c0c", "This is a simulation. None of it has happened. Yet.", gap=0.4),
    ("title", None, "card", "EUROPA 2031", None, None, dict(kind="title"), 3.2),

    CH("ch1", 1, "THE DARK", "03:12 · BUCHAREST TIME"),
    N("n1", "The warhead explodes a hundred and fifty kilometres off the coast, right over a NATO task force."),
    N("n2", "Two ships are gone. Four hundred sailors: American, French and Romanian."),
    N("n3", "On land, there is no fireball. But the shock hits the power grid. Substations trip one after another, and Constanța goes dark.",
      "On land, there is no fireball. But the shock hits the power grid. Substations trip one after another, and Constanta goes dark."),
    N("n4", "Mihai is on the night shift in port control. His radio crackles, then dies. His phone has no signal. The only light comes from a tanker burning by the breakwater.",
      gap=0.35),
    TV("tv1a", "EN1", "Breaking news: a nuclear detonation has been confirmed over the Black Sea.",
       "Breaking news: a nuclear detonation has been confirmed over the Black Sea.", 1, "WORLD NOW", "EN",
       "NUCLEAR DETONATION OVER BLACK SEA"),
    TV("tv1b", "RO", "Nuclear explosion off Constanța. The city has no power.",
       "Explozie nucleară în largul Constanței. Orașul este fără curent.", 1, "ȘTIRI LIVE", "RO",
       "EXPLOZIE NUCLEARĂ ÎN LARGUL CONSTANȚEI"),
    TV("tv1c", "FR", "A nuclear weapon has exploded over the Black Sea.",
       "Une arme nucléaire a explosé au-dessus de la mer Noire.", 1, "EUROPA 24", "FR",
       "ARME NUCLÉAIRE EN MER NOIRE"),
    TV("tv1d", "DE", "Nuclear explosion over the Black Sea. NATO is meeting.",
       "Atomexplosion über dem Schwarzen Meer. Die NATO berät.", 1, "BERLIN DIREKT", "DE",
       "ATOMEXPLOSION ÜBER DEM SCHWARZEN MEER", 0.35),
    N("n5", "Nobody knows yet if this was a warning shot, or the first of many. The clock starts.", gap=0.5),

    CH("ch2", 2, "THE ROOM", "21:00 WASHINGTON · 04:00 BUCHAREST"),
    N("n6", "In Washington, it is nine in the evening. The Situation Room fills up in twenty minutes."),
    N("n7", "There are four options on one page. One: answer with a nuclear weapon of the same size."),
    N("n8", "Two: destroy the Russian Black Sea Fleet, with everything except the bomb. Three: demand a ceasefire. Four: wait."),
    N("n9", "Option one stays on the table for exactly eleven minutes. Then a general asks the question nobody can answer. If we fire, do they fire again?"),
    N("n10", "But at 4:40, a phone call from Ankara will change the whole map. Hold on to that.",
      "But at four forty, a phone call from Ankara will change the whole map. Hold on to that.", 0.5),

    CH("ch3", 3, "ARTICLE 5", "05:00 · BRUSSELS"),
    N("n11", "At NATO headquarters in Brussels, ambassadors arrive in the dark. Article 5 was invoked three days ago, after the missiles hit Kogălniceanu.",
      "At NATO headquarters in Brussels, ambassadors arrive in the dark. Article Five was invoked three days ago, after the missiles hit Kogalnicheanu."),
    N("n12", "Tonight, the question is different. What does Article 5 mean after a nuclear strike?",
      "Tonight, the question is different. What does Article Five mean after a nuclear strike?", 0.3),
    ST("ro1", "RO", "Romania has been hit with a nuclear weapon. We demand a response to match.",
       "România a fost lovită cu o armă nucleară. Cerem un răspuns pe măsură.", "ROMANIAN PRESIDENCY", "ro", "RO"),
    N("n13", "The room splits in minutes. Poland and the Baltic states want a hard answer, now.", gap=0.25),
    ST("pl1", "PL", "If NATO does not answer now, nobody will believe in it again.",
       "Jeśli NATO teraz nie odpowie, nikt już w nie nie uwierzy.", "POLISH GOVERNMENT", "pl", "PL"),
    N("n14", "Others ask what nobody wants to say out loud. If NATO fires back, does Russia fire again?", gap=0.25),
    ST("de1", "DE", "We must not make a mistake now that can never be undone.",
       "Wir dürfen jetzt keinen Fehler machen, der nie wieder gutzumachen ist.", "GERMAN CHANCELLERY", "de", "DE", 0.5),

    CH("ch4", 4, "THE OTHER BUTTONS", "05:30 · LONDON · PARIS"),
    N("n15", "Europe has two nuclear powers of its own. Together, about five hundred warheads."),
    N("n16", "In July 2025, Britain and France agreed to coordinate them if Europe ever faced an extreme threat. Tonight is that night.",
      "In July twenty twenty-five, Britain and France agreed to coordinate them if Europe ever faced an extreme threat. Tonight is that night.", 0.3),
    ST("uk1", "EN2", "Our deterrent is ready. We will act together with our allies.",
       "Our deterrent is ready. We will act together with our allies.", "UK MINISTRY OF DEFENCE", "gb", "EN"),
    N("n17", "London says its submarines are ready, and stops there. Paris says more, and less.", gap=0.25),
    ST("fr1", "FR", "France protects its vital interests. They do not stop at our borders. But they are not everywhere.",
       "La France protège ses intérêts vitaux. Ils ne s'arrêtent pas à nos frontières. Mais ils ne sont pas partout.",
       "ÉLYSÉE PALACE", "fr", "FR"),
    N("n18", "The sovereigntist president elected in 2027 promised France would never fight someone else's war. Tonight, that promise has a price. We will see who pays it in episode 7.",
      "The sovereigntist president elected in twenty twenty-seven promised France would never fight someone else's war. Tonight, that promise has a price. We will see who pays it in episode seven.",
      0.5),

    CH("ch5", 5, "THE STRAITS", "06:00 · ANKARA"),
    N("n19", "Here is the phone call from 4:40. Turkey tells Washington it will close the Bosphorus and the Dardanelles to warships.",
      "Here is the phone call from four forty. Turkey tells Washington it will close the Bosphorus and the Dardanelles to warships."),
    N("n20", "It has the right to. Under the Montreux Convention of 1936, Turkey can stop the warships of countries at war.",
      "It has the right to. Under the Montreux Convention of nineteen thirty-six, Turkey can stop the warships of countries at war."),
    N("n21", "It has done it before. On February 28th, 2022, four days after Russia invaded Ukraine, Ankara closed the straits to warships.",
      "It has done it before. On February twenty-eighth, twenty twenty-two, four days after Russia invaded Ukraine, Ankara closed the straits to warships.",
      0.3),
    ST("tr1", "TR", "The straits are closed to all warships of the warring parties.",
       "Boğazlar savaşan tarafların bütün savaş gemilerine kapatılmıştır.", "TURKISH PRESIDENCY", "tr", "TR"),
    N("n22", "For Russia, the Black Sea Fleet is now locked in. No reinforcements. No way out."),
    N("n23", "For Washington, it turns option two from risky into tempting.", gap=0.3),
    ST("ru1", "RU1", "Closing the straits is a hostile act. Ankara will bear the responsibility.",
       "Закрытие проливов — враждебный шаг. Ответственность ляжет на Анкару.", "RUSSIAN FOREIGN MINISTRY", "ru", "RU", 0.5),

    CH("ch6", 6, "THE CHOICE", "00:00 WASHINGTON · 07:00 BUCHAREST"),
    N("n24", "At midnight in Washington, the President chooses. No nuclear answer."),
    N("n25", "The United States will strike the Black Sea Fleet, with everything except the bomb.", gap=0.3),
    ST("us1", "US", "The United States will answer this attack. Not in kind. But decisively.",
       "The United States will answer this attack. Not in kind. But decisively.", "WHITE HOUSE", "us", "EN", 0.35),
    TV("tv2a", "EN2", "Washington rules out a nuclear response.", "Washington rules out a nuclear response.", 2,
       "GLOBAL ONE", "EN", "US RULES OUT NUCLEAR RESPONSE"),
    TV("tv2b", "RO", "The US will not answer with nuclear weapons. Bucharest wants an explanation.",
       "SUA nu vor răspunde nuclear. Bucureștiul cere explicații.", 2, "ȘTIRI LIVE", "RO", "SUA: FĂRĂ RĂSPUNS NUCLEAR"),
    TV("tv2c", "PL", "America chooses a conventional response.", "Ameryka wybiera odpowiedź konwencjonalną.", 2,
       "POLSKA INFO", "PL", "ODPOWIEDŹ KONWENCJONALNA", 0.35),
    N("n26", "In Bucharest, the news lands as relief and as insult at the same time. Help is coming. But not the kind that matches what hit Constanța.",
      "In Bucharest, the news lands as relief and as insult at the same time. Help is coming. But not the kind that matches what hit Constanta.",
      0.5),

    CH("ch7", 7, "THE STRIKE", "08:00 · BLACK SEA"),
    N("n27", "The first missiles leave at eight. They come from ships in the Aegean, and from bombers high over Romania."),
    N("n28", "In ninety minutes, the counter climbs. Three frigates. Two submarines in port. The fleet's headquarters in Sevastopol.",
      gap=0.3),
    ("radio1", "RADIO", "radio", "Strike complete. Multiple hits, Sevastopol harbour. All flights returning.",
     "Strike complete. Multiple hits, Sevastopol harbour. All flights returning.", None,
     dict(title="STRIKE NET · US AIR FORCE", lang="EN"), 0.3),
    N("n29", "Russian air defences fire back. Two American jets go down over the sea."),
    N("n30", "Mihai sees none of it. In Constanța, power is back in one hospital, and nowhere else. People queue for water in the dark.",
      "Mihai sees none of it. In Constanta, power is back in one hospital, and nowhere else. People queue for water in the dark.",
      0.5),

    CH("ch8", 8, "SILENCE", "09:12 · THE DEADLINE"),
    N("n31", "Six hours are up. NATO has answered."),
    N("n32", "And Moscow says nothing. No new launch. No statement. State television plays old war films."),
    N("n33", "In a war like this, silence is the most dangerous answer of all.", gap=0.6),

    CH("ch9", 9, "THE MEMO", "10:00 · 14 MARCH 2031"),
    N("n34", "And then, at ten, a document leaks. Four pages from inside the American government."),
    N("n35", "One sentence is quoted by every channel in Europe within the hour.", gap=0.5),
    ("memo", "US", "memo", "Constanța is not worth a nuclear exchange.", "Constanta is not worth a nuclear exchange.", None,
     dict(title="LEAKED MEMO · PAGE 3", lang="EN"), 0.8),
    N("n36", "Was America right? Comment one number. One: yes, conventional was enough. Two: no, it needed a nuclear answer. Three: Europe has to answer for itself.",
      gap=0.6),
    N("end", "Next: the Suwałki Gap. Russia turns north.", "Next: the Suvalki Gap. Russia turns north.", 1.6),
]
