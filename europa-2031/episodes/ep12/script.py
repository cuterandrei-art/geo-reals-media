# EUROPA 2031 · Episode 12 · GREENLAND
# Fictional simulation, told live in present tense. Season 3, second episode. Continues from E11 (9 October 2035: Greenland calls Brussels, nobody picks up).
# Narrator: Chatterbox Turbo (MIT), timbre taken from the pilot's synthetic voice. Others: Kokoro / Piper.
# There is no Greenlandic voice in Piper or Kokoro: the pilots' lines are spoken in English and labelled TRANSLATED FROM GREENLANDIC.
VOICES = {
    "N":     ("chatterbox", "narr", None, 1.0),
    "EN1":   ("kokoro", "af_bella", "en-us", 1.08),    # WORLD NOW anchor
    "US":    ("kokoro", "am_michael", "en-us", 1.0),   # Washington, night desk (fictional)
    "UC":    ("kokoro", "am_fenrir", "en-us", 1.02),   # American captain (fictional)
    "AV":    ("kokoro", "bf_emma", "en-gb", 0.98),     # Aviaja, 36, harbour pilot, Nuuk (fictional)
    "MA":    ("kokoro", "bm_george", "en-gb", 0.98),   # Malik, her brother, pilot on the American ship (fictional)
    "CL":    ("kokoro", "ff_siwis", "fr-fr", 1.0),     # Claire, president of France (fictional)
    "RT":    ("piper", "lt_LT-ingute-medium", None, 0.95),  # Rūta, key number three (fictional)
    "DK":    ("piper", "da_DK-talesyntese-medium", None, 1.0),
    "DE":    ("piper", "de_DE-thorsten-medium", None, 0.95),
    "FR":    ("piper", "fr_FR-tom-medium", None, 1.0),
    "IT":    ("piper", "it_IT-paola-medium", None, 1.0),    # captain of the frigate Ventotene (fictional)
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
    RA("open", "AV", "Malik. Stop your ship.", "Malik. Stop your ship.", "CHANNEL 16 · NUUK FJORD", "EN", 0.4),
    N("c0a", "December 21st, 2035. The shortest day of the year, in a fjord outside Nuuk, in Greenland. Two warships are moving towards each other in the dark. One is American. One is European.",
      "December twenty-first, twenty thirty-five. The shortest day of the year, in a fjord outside Nook, in Greenland. Two warships are moving towards each other in the dark. One is American. One is European."),
    N("c0b", "Both have orders not to turn. On each bridge stands a local pilot, who knows the rocks. And the two pilots are brother and sister."),
    N("c0d", "This is a simulation. None of it has happened. Yet.", gap=0.4),
    ("title", None, "card", "EUROPA 2031", None, None, dict(kind="title"), 3.2),

    CH("ch1", 1, "THE SECOND NUMBER", "9 OCTOBER 2035 · BRUSSELS"),
    N("n1", "Ten weeks earlier. The whole of Europe is listening to a knock under the Black Sea. And in Brussels, a phone is ringing."),
    N("n2", "It is Greenland, with one question. If we vote to leave Denmark, will you protect us?"),
    N("n3", "It rings nineteen times. There is one officer on the night shift, and he is watching a submarine."),
    N("n4", "So Nuuk hangs up, and dials a second number. In Washington, somebody answers after the first ring.",
      "So Nook hangs up, and dials a second number. In Washington, somebody answers after the first ring."),
    ST("us1", "US", "Good evening, Nuuk. We were hoping you would call.", "Good evening, Nook. We were hoping you would call.", "WASHINGTON · NIGHT DESK", "us", "EN"),
    N("n5", "One missed call. People will argue about it for years. But Washington has wanted this island for a very long time.", gap=0.5),

    CH("ch2", 2, "PAID IN GOLD", "1941 – 1946 · REAL HISTORY"),
    N("n6", "This part is real. April 1941. Denmark is occupied by Nazi Germany. But its envoy in Washington signs a deal on his own. The Americans may build bases in Greenland, and defend it.",
      "This part is real. April, nineteen forty-one. Denmark is occupied by Nazi Germany. But its envoy in Washington signs a deal on his own. The Americans may build bases in Greenland, and defend it."),
    N("n7", "His own government says that he had no right to do it, and orders him home. The Americans keep the deal."),
    N("n8", "In the north-east, the army of Greenland is fifteen men with dog sleds. They watch seven hundred miles of coast. In 1943, they find a secret German weather station.",
      "In the north-east, the army of Greenland is fifteen men with dog sleds. They watch seven hundred miles of coast. In nineteen forty-three, they find a secret German weather station."),
    N("n9", "One of them is shot dead. But in the end, the patrol comes home with a German officer, as its prisoner."),
    N("n10", "Then, in 1946, Washington tries to buy the whole island. The price: one hundred million dollars, in gold. Denmark says no. The offer stays secret for decades.",
      "Then, in nineteen forty-six, Washington tries to buy the whole island. The price: one hundred million dollars, in gold. Denmark says no. The offer stays secret for decades.", 0.5),

    CH("ch3", 3, "THE TOWN UNDER THE ICE", "1958 – 1968 · REAL HISTORY"),
    N("n11", "The Americans stay anyway. At the end of the 1950s, they dig a small town into the ice. Camp Century. It even has its own nuclear reactor. They say that it is for science.",
      "The Americans stay anyway. At the end of the nineteen fifties, they dig a small town into the ice. Camp Century. It even has its own nuclear reactor. They say that it is for science."),
    N("n12", "But there is a secret plan, called Iceworm. Six hundred nuclear missiles, in thousands of miles of tunnels, under the ice."),
    N("n13", "It fails for a simple reason. Ice moves. In 1962, the plan is dropped. When the papers come out, in the nineties, they suggest that nobody had told Denmark.",
      "It fails for a simple reason. Ice moves. In nineteen sixty-two, the plan is dropped. When the papers come out, in the nineties, they suggest that nobody had told Denmark."),
    N("n14", "And in January 1968, an American bomber crashes on the sea ice, near the base in Thule. On board: four hydrogen bombs. There is no nuclear explosion. But the bombs break open, and one piece is never found.",
      "And in January, nineteen sixty-eight, an American bomber crashes on the sea ice, near the base in Toolay. On board: four hydrogen bombs. There is no nuclear explosion. But the bombs break open, and one piece is never found."),
    N("n15", "Remember the ice. In this story, it will save somebody.", gap=0.5),

    CH("ch4", 4, "THE YEAR IT ALMOST HAPPENED", "2026 · REAL EVENTS"),
    N("n16", "This is real too, and it is not even old. January 2026. The White House says that it wants Greenland, and that using the military is one of the options.",
      "This is real too, and it is not even old. January, twenty twenty-six. The White House says that it wants Greenland, and that using the military is one of the options."),
    N("n17", "Denmark flies in soldiers. France, Germany, Sweden and others send small teams. Officially, because of Russia."),
    N("n18", "Two months later, Danish television reports what else was on the planes. Explosives, to blow up the runways. And blood, for the wounded."),
    N("n19", "Think about that. One NATO country was getting ready to fight another one."),
    N("n20", "On January 21st, the American president says that he will not use force. In September, they sign a deal. More room for American bases. The island stays Danish. There is no end date.",
      "On January twenty-first, the American president says that he will not use force. In September, they sign a deal. More room for American bases. The island stays Danish. There is no end date."),
    N("n21", "And the people who live there? In a poll in 2025, eighty-five percent said that they did not want to be part of the United States.",
      "And the people who live there? In a poll, in twenty twenty-five, eighty-five percent said that they did not want to be part of the United States."),
    N("n22", "We made up the rest of this series. We did not make up this chapter.", gap=0.5),

    CH("ch5", 5, "ONE FOOTBALL STADIUM", "1 DECEMBER 2035 · NUUK"),
    N("n23", "Back to the simulation. December 1st, 2035. Greenland votes on independence. Fifty-seven thousand people. All of them would fit into one football stadium.",
      "Back to the simulation. December first, twenty thirty-five. Greenland votes on independence. Fifty-seven thousand people. All of them would fit into one football stadium."),
    N("n24", "They have walked out of a union before. In 1982, and this is real, fifty-three percent voted to leave the European Community. So everybody takes them seriously.",
      "They have walked out of a union before. In nineteen eighty-two, and this is real, fifty-three percent voted to leave the European Community. So everybody takes them seriously."),
    N("n25", "The ballot boxes travel by helicopter, by boat, and by dog sled. The last one is two days late. There was a storm. And a polar bear."),
    N("n26", "Yes wins, with sixty-one percent. In Nuuk, people stand in the snow and sing. And Denmark does something rare. It says: good luck.",
      "Yes wins, with sixty-one percent. In Nook, people stand in the snow and sing. And Denmark does something rare. It says: good luck."),
    TV("tv1a", "DK", "Greenland says yes.", "Grønland siger ja.", 1, "NORDEN NU", "DK", "GRØNLAND SIGER JA"),
    TV("tv1b", "FR", "The youngest country in the world.", "Le plus jeune pays du monde.", 1, "FRANCE DIRECT", "FR", "LE PLUS JEUNE PAYS DU MONDE"),
    TV("tv1c", "DE", "Who will protect Greenland now?", "Wer schützt jetzt Grönland?", 1, "BERLIN DIREKT", "DE", "WER SCHÜTZT GRÖNLAND?"),
    TV("tv1d", "EN1", "A new country, with no army.", "A new country, with no army.", 1, "WORLD NOW", "EN", "A COUNTRY WITH NO ARMY", 0.4),
    N("n27", "One of the singers is Aviaja. She is thirty-six, and she guides ships into the harbour. Her brother Malik does the same job, up north, for the American base.",
      "One of the singers is Aviaya. She is thirty-six, and she guides ships into the harbour. Her brother Malik does the same job, up north, for the American base."),
    N("n28", "That night, they dance together. It is the last time they agree about anything.", gap=0.5),

    CH("ch6", 6, "ONE MILLION DOLLARS", "5 DECEMBER 2035 · A KITCHEN IN NUUK"),
    N("n29", "Four days later, Washington makes an offer. One million dollars. Not for the island. For every person on it."),
    N("n30", "Every baby. Every fisherman. Every grandmother. For the richest army in the world, that is less than one month of money."),
    N("n31", "But read the last page. In return, America gets the defence, the harbours, and everything under the ice. For ninety-nine years."),
    N("n32", "In one kitchen in Nuuk, a family stops eating. Malik has three children, and a house with a wet wall. He wants to sign.",
      "In one kitchen in Nook, a family stops eating. Malik has three children, and a house with a wet wall. He wants to sign."),
    ST("ma1", "MA", "You cannot eat a flag.", "You cannot eat a flag.", "MALIK · HARBOUR PILOT", "gl", "EN"),
    ST("av1", "AV", "And you cannot buy back a harbour.", "And you cannot buy back a harbour.", "AVIAJA · HARBOUR PILOT", "gl", "EN"),
    N("n33", "He leaves without his coat. The next morning, he takes a job on an American destroyer. It is sailing south, to Nuuk. To protect the harbour, they say. Nobody in Nuuk has asked for it.",
      "He leaves without his coat. The next morning, he takes a job on an American destroyer. It is sailing south, to Nook. To protect the harbour, they say. Nobody in Nook has asked for it.", 0.5),

    CH("ch7", 7, "ELEVEN TO TEN", "12 DECEMBER 2035 · BRUSSELS"),
    N("n34", "So Greenland calls Brussels again. This time, somebody picks up before the first ring is over."),
    N("n35", "Now the federation has to choose. Help the smallest country it knows, and risk a fight with the strongest one. Twenty-one members vote."),
    N("n36", "Eleven say yes. Ten say no. The ships will go."),
    ST("cl1", "CL", "We missed one call. We will not miss this one.", "Nous avons manqué un appel. Nous ne manquerons pas celui-ci.", "CLAIRE · PARIS", "fr", "FR"),
    N("n37", "But most of the fleet is in the Black Sea, listening to Russian submarines. Brussels can send three ships. The first one is a frigate, the Ventotene.",
      "But most of the fleet is in the Black Sea, listening to Russian submarines. Brussels can send three ships. The first one is a frigate, the Vento-tennay."),
    N("n38", "Denmark once said no to this federation. Now it gives those ships its fuel, its harbours, and its old maps of the ice."),
    N("n39", "And Moscow? Moscow is the first to congratulate Greenland. It sends flowers."),
    ST("ru1", "RU2", "When two friends fight, you do not need to shoot.", "Когда дерутся двое друзей, стрелять не нужно.", "MOSCOW · 21:00", "ru", "RU"),
    N("n40", "And slowly, Brussels understands the three knocks in the Black Sea. Look here, they said. Do not look at the ice.", gap=0.5),

    CH("ch8", 8, "DO NOT TURN FIRST", "21 DECEMBER 2035 · 15:30"),
    N("n41", "December 21st. In Nuuk, the sun is up for about four hours. At half past three in the afternoon, the day is already over.",
      "December twenty-first. In Nook, the sun is up for about four hours. At half past three in the afternoon, the day is already over."),
    N("n42", "The American destroyer blocks the way to the harbour. The Ventotene comes in from the sea. Aviaja is on her bridge, because nobody enters this fjord without a pilot.",
      "The American destroyer blocks the way to the harbour. The Vento-tennay comes in from the sea. Aviaya is on her bridge, because nobody enters this fjord without a pilot."),
    RA("us2", "UC", "European warship. This harbour is under American protection. Turn around.", "European warship. This harbour is under American protection. Turn around.", "CHANNEL 16 · AMERICAN DESTROYER", "EN"),
    RA("it1", "IT", "This harbour belongs to Greenland. And Greenland has invited us.", "Questo porto è della Groenlandia. E la Groenlandia ci ha invitati.", "CHANNEL 16 · FRIGATE VENTOTENE", "IT"),
    N("n43", "Two kilometres. One kilometre. Both captains have the same two orders. Do not shoot first. And do not turn first."),
    N("n44", "Then the American radar locks on to the Ventotene. Three seconds later, the Ventotene does the same.",
      "Then the American radar locks on to the Vento-tennay. Three seconds later, the Vento-tennay does the same."),
    N("n45", "In Luxembourg, a red light goes on. Lena, the judge and Rūta sit down in front of their three keys. For the first time, the room is looking west.",
      "In Luxembourg, a red light goes on. Lena, the judge and Roota sit down in front of their three keys. For the first time, the room is looking west."),
    N("n46", "The computer asks for the name of the enemy. There is a list. America is not on it. Somebody would have to type it in."),
    ST("lt1", "RT", "Leave it empty.", "Palik tuščią.", "RŪTA · KEY 3", "lt", "LT"),
    N("n47", "Eight hundred metres. Six hundred. Four hundred.", gap=0.6),

    CH("ch9", 9, "BROTHER AND SISTER", "21 DECEMBER 2035 · 15:52"),
    N("n48", "On the American radio, somebody is reading out the depth of the water. Aviaja has known that voice all her life.",
      "On the American radio, somebody is reading out the depth of the water. Aviaya has known that voice all her life."),
    N("n49", "She takes the microphone, and she speaks Greenlandic. On two warships full of electronics, only one other person understands her."),
    RA("av2", "AV", "Malik. Stop your ship.", "Malik. Stop your ship.", "TRANSLATED FROM GREENLANDIC", "EN", 0.2),
    RA("ma2", "MA", "He will not stop for you.", "He will not stop for you.", "TRANSLATED FROM GREENLANDIC", "EN", 0.2),
    RA("av3", "AV", "Then tell him the ice is coming.", "Then tell him the ice is coming.", "TRANSLATED FROM GREENLANDIC", "EN", 0.4),
    RA("ma3", "MA", "There is no ice.", "There is no ice.", "TRANSLATED FROM GREENLANDIC", "EN", 0.6),
    RA("av4", "AV", "I know.", "I know.", "TRANSLATED FROM GREENLANDIC", "EN", 0.9),
    N("n50", "Three hundred metres. For four seconds, nobody says anything."),
    N("n51", "Then Malik turns to his captain, and points into the dark. Big ice, he says. Stop the engines. At the same moment, on the other ship, his sister says the same words."),
    N("n52", "The radar shows nothing. But low, black ice can hide from radar. And every captain remembers the Titanic."),
    N("n53", "Both ships stop. Ninety metres apart.", gap=1.4),
    N("n54", "Somewhere in that fjord, there is an iceberg that does not exist. And tonight, it has stopped a war between America and Europe.", gap=0.6),

    CH("ch10", 10, "THE THIRTEENTH NIGHT", "2 JANUARY 2036 · NUUK FJORD"),
    N("n55", "But to stop is not to leave. On Christmas Eve, the two ships are still there, face to face. The sailors can hear each other sing. It is the same song."),
    N("n56", "In Nuuk, people bring them fish. Half of the town feeds one ship, half of the town feeds the other. The million dollars are still on the table.",
      "In Nook, people bring them fish. Half of the town feeds one ship, half of the town feeds the other. The million dollars are still on the table."),
    N("n57", "And in Moscow, they write down one number. Four hundred metres. That is how far away the West was from the end."),
    N("n58", "Then comes January 2nd. At three in the morning, the American captain gets a message. He reads it twice.",
      "Then comes January second. At three in the morning, the American captain gets a message. He reads it twice."),
    N("n59", "It is not about Greenland. He has to leave tonight, and sail to the other side of the world. Every American ship is getting the same order."),
    N("n60", "Before he goes, he puts his pilot on land. Malik walks up the hill, to his sister's kitchen. His coat is still there. Nobody talks about money."),
    N("n61", "In Brussels, they think that they have won. Nobody has won. The order to the American fleet begins with one word. Taiwan.", gap=0.7),
    N("n62", "Who should protect Greenland? Comment one number. One: America. Two: Europe. Three: nobody but Greenland.", gap=0.6),
    N("end", "Next: episode 13. Taiwan.", "Next: episode thirteen. Taiwan.", 1.6),
]
