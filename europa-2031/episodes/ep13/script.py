# EUROPA 2031 · Episode 13 · THE TAIWAN STRAIT
# Fictional simulation, told live in present tense. Season 3, third episode. Continues from E12 (2 January 2036: every American ship leaves the Atlantic for Taiwan).
# Narrator: Chatterbox Turbo (MIT), timbre taken from the pilot's synthetic voice. Others: Kokoro / Piper.
# Mihai's daughter Ilinca speaks English on board (the working language of the federal fleet; there is no female Romanian voice in Piper).
VOICES = {
    "N":     ("chatterbox", "narr", None, 1.0),
    "EN1":   ("kokoro", "af_bella", "en-us", 1.08),    # WORLD NOW anchor
    "IL":    ("kokoro", "af_sarah", "en-us", 1.0),     # Ilinca, 24, sonar operator, daughter of Mihai (fictional)
    "CP":    ("kokoro", "bm_daniel", "en-gb", 1.0),    # captain of the federal submarine Calypso (fictional)
    "LE":    ("piper", "de_DE-kerstin-low", None, 0.95),    # Lena, key number one (fictional)
    "RT":    ("piper", "lt_LT-ingute-medium", None, 0.95),  # Rūta, key number three (fictional)
    "RO":    ("piper", "ro_RO-mihai-medium", None, 0.95),   # Mihai, port of Constanța (fictional)
    "CN":    ("piper", "zh_CN-huayan-medium", None, 0.92),  # Beijing, statement (pitched down in make_voice.py)
    "TW":    ("piper", "zh_CN-huayan-medium", None, 1.0),   # Taiwanese TV (fictional)
    "DE":    ("piper", "de_DE-thorsten-medium", None, 0.95),
    "FR":    ("piper", "fr_FR-tom-medium", None, 1.0),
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
    RA("open", "IL", "Control room, sonar. Torpedo in the water.", "Control room, sonar. Torpedo in the water.", "SUBMARINE CALYPSO", "EN", 0.4),
    N("c0a", "January 24th, 2036. We are in the Barents Sea, two hundred metres down. Ilinca is twenty-four. She listens to the sea for a living. And she has just heard the worst sound there is.",
      "January twenty-fourth, twenty thirty-six. We are in the Barrents Sea, two hundred metres down. Ileenka is twenty-four. She listens to the sea for a living. And she has just heard the worst sound there is."),
    N("c0b", "Her submarine is European. The torpedo is Russian. And the American fleet, which might have helped, is on the other side of the world."),
    N("c0d", "This is a simulation. None of it has happened. Yet.", gap=0.4),
    ("title", None, "card", "EUROPA 2031", None, None, dict(kind="title"), 3.2),

    CH("ch1", 1, "JUST PAPERWORK", "2 JANUARY 2036 · TAIWAN STRAIT"),
    N("n1", "Three weeks earlier. Eight in the morning, in Taiwan. Mei works in a gas terminal on the west coast. All day, she watches ships on a screen. And today, all the ships stop."),
    N("n2", "Between them and the harbour, there is a line of white ships. The Chinese coast guard. Behind the white ships, there are grey ones. Nobody fires a shot."),
    ST("cn1", "CN", "This is not a blockade. It is only a customs inspection.", "这不是封锁。这只是海关检查。", "BEIJING · 09:00", "cn", "ZH"),
    N("n3", "Every ship may come in, says Beijing. After a check. And how long does one check take? About three weeks."),
    N("n4", "Now, two real numbers. Taiwan makes almost half of its electricity from gas, and the gas comes by ship. Its tanks hold enough for about eleven days."),
    N("n5", "Mei looks at her tanks. She takes a pen, and writes a number on her hand. Eleven.", gap=0.5),

    CH("ch2", 2, "THE ISLAND OF KNIVES", "1958 · REAL HISTORY"),
    N("n6", "It is not the first time. This part is real. Kinmen is a small island that belongs to Taiwan. But it lies right in front of China. The beaches are only a few kilometres apart.",
      "It is not the first time. This part is real. Kin-men is a small island that belongs to Taiwan. But it lies right in front of China. The beaches are only a few kilometres apart."),
    N("n7", "On August 23rd, 1958, China opens fire. In forty-four days, almost half a million shells fall on an island the size of Brooklyn.",
      "On August twenty-third, nineteen fifty-eight, China opens fire. In forty-four days, almost half a million shells fall on an island the size of Brooklyn."),
    N("n8", "In Washington, the generals have a plan. First, nuclear weapons on Chinese air bases. And if that is not enough, nuclear weapons deep inside China. As far as Shanghai."),
    N("n9", "The president says: not yet. Ordinary weapons first. A secret study, published only in 2021, says that America came fairly close to using the bomb.",
      "The president says: not yet. Ordinary weapons first. A secret study, published only in twenty twenty-one, says that America came fairly close to using the bomb."),
    N("n10", "And the shells? The people of Kinmen turn them into kitchen knives. One blacksmith thinks that he has made four hundred thousand. The war that did not happen is cutting vegetables.",
      "And the shells? The people of Kin-men turn them into kitchen knives. One blacksmith thinks that he has made four hundred thousand. The war that did not happen is cutting vegetables.", 0.5),

    CH("ch3", 3, "THE DRILL WITHOUT A NAME", "2023 – 2026 · REAL EVENTS"),
    N("n11", "This is real too. February 2023. The two cables that bring the internet to the Matsu islands are cut, six days apart. Taiwan blames two Chinese ships, but cannot prove that it was on purpose.",
      "This is real too. February, twenty twenty-three. The two cables that bring the internet to the Matsoo islands are cut, six days apart. Taiwan blames two Chinese ships, but cannot prove that it was on purpose."),
    N("n12", "For fifty days, about thirteen thousand people live almost without internet. One text message can take twenty minutes."),
    N("n13", "Then, autumn 2026. More than one hundred Chinese navy and coast guard ships are at sea, around Taiwan and far behind it. Usually, a drill like this gets a name. This one has nothing. Routine, says Beijing.",
      "Then, autumn, twenty twenty-six. More than one hundred Chinese navy and coast guard ships are at sea, around Taiwan and far behind it. Usually, a drill like this gets a name. This one has nothing. Routine, says Beijing."),
    N("n14", "Some analysts see something else. A rehearsal. Not for landing on the island. For closing it, and for keeping everybody else out."),
    N("n15", "Why should you care? Because about ninety percent of the world's most advanced chips are made on this island. The one in your phone. And the ones that made this voice.", gap=0.5),

    CH("ch4", 4, "THE SEVENTH NIGHT", "9 JANUARY 2036 · TAICHUNG"),
    N("n16", "Back to the simulation. Day seven. In Taichung, the street lights are off. The number on Mei's hand is now a four.",
      "Back to the simulation. Day seven. In Tie-choong, the street lights are off. The number on Mei's hand is now a four."),
    N("n17", "Hospitals get power first. Then the chip factories. Then everybody else, for two hours a day. And in Germany, three car factories have already stopped."),
    TV("tv1a", "TW", "Seven days. Not one ship.", "七天了，没有一艘船。", 1, "FORMOSA LIVE", "ZH", "七天了 没有一艘船"),
    TV("tv1b", "DE", "No chips, no cars.", "Keine Chips, keine Autos.", 1, "BERLIN DIREKT", "DE", "KEINE CHIPS, KEINE AUTOS"),
    TV("tv1c", "FR", "The world is holding its breath.", "Le monde retient son souffle.", 1, "FRANCE DIRECT", "FR", "LE MONDE RETIENT SON SOUFFLE"),
    TV("tv1d", "EN1", "Taiwan has gas for four days.", "Taiwan has gas for four days.", 1, "WORLD NOW", "EN", "GAS FOR FOUR DAYS", 0.4),
    N("n18", "The American fleet is coming. From Japan. From Hawaii. From the Atlantic. Its order is simple. Bring in one gas ship, with a warship on each side."),
    N("n19", "China sees them coming. And China has one card that it has not played for almost forty years.", gap=0.5),

    CH("ch5", 5, "A SENTENCE UNDER THE DESERT", "11 JANUARY 2036 · LOP NUR"),
    N("n20", "January 11th. At six in the morning, the ground jumps in a desert in the west of China. It is called Lop Nur. Within minutes, the whole world can read it on its instruments.",
      "January eleventh. At six in the morning, the ground jumps in a desert in the west of China. It is called Lop Noor. Within minutes, the whole world can read it on its instruments."),
    N("n21", "It is not an earthquake. It is a nuclear test. The last one that China admits to was on July 29th, 1996.",
      "It is not an earthquake. It is a nuclear test. The last one that China admits to was on July twenty-ninth, nineteen ninety-six."),
    N("n22", "Real numbers again. Since 1945, the world has tested more than two thousand nuclear bombs. America, one thousand and thirty. The Soviet Union, seven hundred and fifteen. China, forty-five.",
      "Real numbers again. Since nineteen forty-five, the world has tested more than two thousand nuclear bombs. America, one thousand and thirty. The Soviet Union, seven hundred and fifteen. China, forty-five."),
    N("n23", "Then, one after the other, they stopped. In this century, only one country has openly tested a bomb. North Korea."),
    N("n24", "So nobody is hurt in the desert. This bomb is not a weapon. It is a sentence, and it was written for one reader. The American admiral."),
    ST("cn2", "CN", "The next one will not be under the ground.", "下一次，不会在地下。", "BEIJING · 07:30", "cn", "ZH", 0.5),
    N("n25", "Nine hundred kilometres east of Taiwan, the American fleet slows down. And then, it stops.", gap=0.5),

    CH("ch6", 6, "FORTY FISHING BOATS", "13 JANUARY 2036 · TAIWAN"),
    N("n26", "Day eleven. The number on Mei's hand is zero. At nine in the evening, the island goes dark. Twenty-three million people. Seen from space, Taiwan is gone."),
    N("n27", "And then somebody does something that is not in any plan. Forty fishing boats leave the harbour, without lights. They sail straight at the line of white ships."),
    N("n28", "They have no weapons. They have grandmothers, and soup. On the other side of the line, a gas ship has been waiting for eleven days. They sail around it, like dogs around a cow, and they bring it home.",
      "They have no weapons. They have grandmothers, and soup. On the other side of the line, a gas ship has been waiting for eleven days. They sail around it, like dogs around a cow, and they bring it home."),
    N("n29", "One Chinese captain is in their way. He has orders to stop ships. Nobody has told him what to do about soup. For six minutes, he waits for an answer from Beijing. Then he moves aside."),
    N("n30", "The next day, everybody says that it was their idea. Taiwan gets one gas ship a day. China keeps its line. And the American fleet has to stay, to make sure that one does not become zero. Maybe for years."),
    N("n31", "At four in the morning, Mei opens the valve. Street after street, the island comes back. But on the other side of the world, an ocean is now empty.", gap=0.5),

    CH("ch7", 7, "SIXTY WORDS", "20 JANUARY 2036 · CONSTANȚA"),
    N("n32", "In Constanța, a crane driver is writing a letter. His name is Mihai. The war began in front of his window, five years ago. His daughter Ilinca was nineteen. The next day, she joined the navy.",
      "In Constanta, a crane driver is writing a letter. His name is Mihai. The war began in front of his window, five years ago. His daughter Ileenka was nineteen. The next day, she joined the navy."),
    N("n33", "Now she is on the Calypso, a federal submarine. Twice a week, her family may send her sixty words. She can read them. But she cannot answer. On British submarines, this rule is real."),
    N("n34", "There is a second rule. If something bad happens at home, nobody tells her until the end of the trip. So Mihai only writes good news."),
    ST("ro1", "RO", "The crane is fixed. The cat is fat. Come home.", "Macaraua merge. Pisica s-a îngrășat. Hai acasă.", "MIHAI · CONSTANȚA", "ro", "RO"),
    N("n35", "The Calypso has sixty-one people on board, and it is alone. The rest of the fleet is still in the Black Sea. The Americans, who used to watch these waters, are gone."),
    N("n36", "On January 23rd, Ilinca hears engines. Not one Russian submarine. Eleven. They are all leaving port on the same night, and they are going to the empty ocean.",
      "On January twenty-third, Ileenka hears engines. Not one Russian submarine. Eleven. They are all leaving port on the same night, and they are going to the empty ocean."),
    N("n37", "Somebody has to tell Brussels. But to send a message, the Calypso must go up, almost to the surface. And anybody who is listening will know where she is. The captain looks at Ilinca. They go up.",
      "Somebody has to tell Brussels. But to send a message, the Calypso must go up, almost to the surface. And anybody who is listening will know where she is. The captain looks at Ileenka. They go up.", 0.5),

    CH("ch8", 8, "THE MAN WHO SAID NO", "27 OCTOBER 1962 · REAL HISTORY"),
    N("n38", "One last true story. October 27th, 1962. The Cuban missile crisis. American ships find a Soviet submarine, and drop small explosives around it, to make it come up. Inside, it is so hot that men faint.",
      "One last true story. October twenty-seventh, nineteen sixty-two. The Cuban missile crisis. American ships find a Soviet submarine, and drop small explosives around it, to make it come up. Inside, it is so hot that men faint."),
    N("n39", "The Americans do not know that it carries a nuclear torpedo. The captain thinks that the war has begun. Men who were there say that he called for the torpedo to be made ready."),
    N("n40", "Another officer talks to him, and calms him down. His name is Vasili Arkhipov. The submarine comes up. The world hears this story more than thirty years later.",
      "Another officer talks to him, and calms him down. His name is Vasily Arkheepov. The submarine comes up. The world hears this story more than thirty years later."),
    N("n41", "No navy has ever used a nuclear torpedo in a war. But they work. In 1957, in this same cold sea, a Soviet submarine fired one from ten kilometres away, and sank two of its own old submarines.",
      "No navy has ever used a nuclear torpedo in a war. But they work. In nineteen fifty-seven, in this same cold sea, a Soviet submarine fired one from ten kilometres away, and sank two of its own old submarines."),
    N("n42", "In our simulation, there is an officer on the Russian submarine too. He says no. This time, nobody listens.", gap=0.5),

    CH("ch9", 9, "TWO HUNDRED METRES DOWN", "24 JANUARY 2036 · 04:17 · BARENTS SEA"),
    N("n43", "Four seventeen in the morning. The message is out. Eleven submarines, eleven positions. The Calypso is going down again. And Ilinca hears a door open, somewhere in the water.",
      "Four seventeen in the morning. The message is out. Eleven submarines, eleven positions. The Calypso is going down again. And Ileenka hears a door open, somewhere in the water."),
    RA("il2", "IL", "Control room, sonar. Torpedo in the water.", "Control room, sonar. Torpedo in the water.", "ILINCA · SONAR", "EN", 0.3),
    RA("cp1", "CP", "How many?", "How many?", "CAPTAIN · CONTROL ROOM", "EN", 0.5),
    RA("il3", "IL", "One. Only one.", "One. Only one.", "ILINCA · SONAR", "EN", 0.6),
    N("n44", "One is strange. Usually, they fire two, in case the first one misses. You only fire one, if one is enough."),
    N("n45", "Nobody in the room says the word. Ilinca takes off her headphones. In her pocket, there is a piece of paper. It says something about a crane, and a cat.",
      "Nobody in the room says the word. Ileenka takes off her headphones. In her pocket, there is a piece of paper. It says something about a crane, and a cat.", 2.6),
    N("n46", "On the surface, the sea turns white. A hill of water stands up in the dark, and falls down again. Then there is nothing. Sixty-one people."),
    ST("ru1", "RU2", "A European submarine has had an accident. We are very sorry.", "На европейской подводной лодке произошла авария. Мы очень сожалеем.", "MOSCOW · 09:00", "ru", "RU"),
    N("n47", "But water has a memory. By noon, a Swedish plane has found traces in the air that no accident can leave. It was a small nuclear bomb. And everybody knows whose.", gap=0.5),

    CH("ch10", 10, "THE SEVENTH", "25 JANUARY 2036 · LUXEMBOURG"),
    N("n48", "In the key room, there is no countdown this time. No missile is coming. They have a whole day to think. It does not help."),
    N("n49", "The plan is one page long. The same sea. The same size. One bomb, for the one submarine that fired. Twenty-one members vote. Fourteen say yes."),
    N("n50", "Lena turns her key. The judge reads sixty-one names, out loud. Then he turns his. And everybody looks at Rūta. She is the one who says no. Moscow is counting on it.",
      "Lena turns her key. The judge reads sixty-one names, out loud. Then he turns his. And everybody looks at Roota. She is the one who says no. Moscow is counting on it."),
    ST("lt1", "RT", "How old was the youngest?", "Kiek metų buvo jauniausiam?", "RŪTA · KEY 3", "lt", "LT", 0.4),
    ST("le1", "LE", "Twenty-four.", "Vierundzwanzig.", "LENA · KEY 1", "de", "DE", 1.0),
    N("n51", "Rūta turns her key.", "Roota turns her key.", 1.6),
    N("n52", "At two in the afternoon, the sea turns white again. The Russian submarine was one hour away from home. There were seventy-three people on board. Somebody was writing letters to them, too."),
    N("n53", "Two days later, an Arctic island jumps. Novaya Zemlya. Russia has not tested a nuclear bomb since 1990. This one is a hundred times bigger than the two in the sea. The next day, America says that it will test again.",
      "Two days later, an Arctic island jumps. Novaya Zemlia. Russia has not tested a nuclear bomb since nineteen ninety. This one is a hundred times bigger than the two in the sea. The next day, America says that it will test again."),
    N("n54", "Three weeks ago, this story had seen three nuclear explosions. Now, it has seen seven. And people are starting to get used to it."),
    N("n55", "In Constanța, it is letter day. The phone has been ringing since the morning. Mihai does not pick it up. He sits down, and he writes his words.",
      "In Constanta, it is letter day. The phone has been ringing since the morning. Mihai does not pick it up. He sits down, and he writes his words.", 0.4),
    RA("ro2", "RO", "Ilinca, it's Dad. Can anybody hear me?", "Ilinca, sunt tata. Mă aude cineva?", "MIHAI · PORT RADIO", "RO", 1.2),
    N("n56", "Should Europe have answered? Comment one number. One: yes, with the same bomb. Two: yes, but without it. Three: no.", gap=0.6),
    N("end", "Next: episode 14. The First Exit.", "Next: episode fourteen. The First Exit.", 1.6),
]
