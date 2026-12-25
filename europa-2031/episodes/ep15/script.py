# EUROPA 2031 · Episode 15 · THE KREMLIN CLOCK
# Fictional simulation, told live in present tense. Season 3, last episode. Continues from E14 (22 June 2036, 21:00: every Russian channel shows a ballet).
# Narrator: Chatterbox Turbo (MIT), timbre taken from the pilot's synthetic voice. Others: Kokoro / Piper.
# Pavel (keeper of the Kremlin clock), Sonya, the three men and the prime minister of 2036 are invented; nobody here is a real person. Jānis comes back from E10–E11, Rūta from E3–E13.
VOICES = {
    "N":     ("chatterbox", "narr", None, 1.0),
    "EN1":   ("kokoro", "af_bella", "en-us", 1.08),    # WORLD NOW anchor
    "PV":    ("piper", "ru_RU-denis-medium", None, 0.82),  # Pavel, 71 (fictional; pitched down in make_voice.py)
    "SO":    ("piper", "ru_RU-irina-medium", None, 1.05),  # Sonya, 19 (fictional)
    "SV":    ("piper", "ru_RU-ruslan-medium", None, 0.95), # the chief of the guards (fictional)
    "RU2":   ("piper", "ru_RU-dmitri-medium", None, 0.90), # the general (fictional)
    "MO":    ("piper", "ru_RU-denis-medium", None, 1.10),  # the man with the money (fictional; pitched up in make_voice.py)
    "LV":    ("piper", "lv_LV-aivars-medium", None, 0.95), # Jānis, 22 (fictional)
    "RO":    ("piper", "ro_RO-mihai-medium", None, 1.0),
    "PL":    ("piper", "pl_PL-gosia-medium", None, 1.0),
    "FR":    ("piper", "fr_FR-siwis-medium", None, 1.0),
}


def N(i, sub, spoken=None, gap=0.3):
    return (i, "N", "narr", sub, spoken or sub, None, {}, gap)


def CH(i, num, title, when):
    return (i, None, "chapter", f"CHAPTER {num} · {title}", None, None, dict(num=num, title=title, when=when), 2.6)


def ST(i, role, sub, orig, who, flag, lang, gap=0.3):
    return (i, role, "statement", sub, orig, orig if lang != "EN" else None, dict(who=who, flag=flag, lang=lang), gap)


def TV(i, role, sub, orig, grid, ch, lang, head, gap=0.1):
    return (i, role, "tv", sub, orig, orig if lang != "EN" else None, dict(grid=grid, ch=ch, lang=lang, head=head), gap)


LINES = [
    ST("open", "PV", "He did not die today.", "Он умер не сегодня.", "PAVEL · THE KREMLIN CLOCK TOWER", "ru", "RU", 0.4),
    N("c0a", "June 22nd, 2036. Every channel in Russia is showing a ballet. That means one thing. The man in the Kremlin is dead.",
      "June twenty-second, twenty thirty-six. Every channel in Russia is showing a ballet. That means one thing. The man in the Kremlin is dead."),
    N("c0b", "But high above Red Square, an old man opens a book. And the book says that he has been dead for three days."),
    N("c0c", "Yesterday, the dead man signed an order. For a nuclear base."),
    N("c0d", "This is a simulation. None of it has happened. Yet.", gap=0.4),
    ("title", None, "card", "EUROPA 2031", None, None, dict(kind="title"), 3.2),

    CH("ch1", 1, "TURN OFF THE BELLS", "19 JUNE 2036 · 03:31"),
    N("n1", "Three days earlier. In the clock tower of the Kremlin, a telephone rings. Pavel is seventy-one. He has looked after this clock for forty years.",
      "Three days earlier. In the clock tower of the Kremlin, a telephone rings. Pahvel is seventy-one. He has looked after this clock for forty years."),
    N("n2", "Turn off the bells, says the voice. The president cannot sleep. For how long, asks Pavel. Until we call you.",
      "Turn off the bells, says the voice. The president cannot sleep. For how long, asks Pahvel. Until we call you."),
    N("n3", "So the hands keep moving, but the bells are silent. And Pavel writes the minute into his book, as always. It is 3:31.",
      "So the hands keep moving, but the bells are silent. And Pahvel writes the minute into his book, as always. It is three thirty-one."),
    N("n4", "Nine minutes later, an ambulance leaves the Kremlin. No siren. No blue light. And it is not in a hurry. He writes that down, too."),
    N("n5", "In the morning, people on Red Square stop, and look up. Then they walk on. It is not a good idea to ask why a clock is silent.", gap=0.5),

    CH("ch2", 2, "NOBODY OPENS THE DOOR", "1 MARCH 1953 · REAL HISTORY"),
    N("n6", "This part is real. March 1st, 1953. Stalin does not come out of his room. Not at noon. Not in the evening. His guards say later that they were too scared to disturb him.",
      "This part is real. March first, nineteen fifty-three. Stalin does not come out of his room. Not at noon. Not in the evening. His guards say later that they were too scared to disturb him."),
    N("n7", "At about half past ten at night, somebody finally goes in. He is lying on the floor. And the doctors only come the next day."),
    N("n7b", "For hours, nobody wants to be the one who decides."),
    N("n8", "On March 5th, he is dead. Now everybody is afraid of one man. Beria. He has the secret police.",
      "On March fifth, he is dead. Now everybody is afraid of one man. Berria. He has the secret police."),
    N("n9", "In June, there is a meeting. Somebody presses a button. The door opens, and Marshal Zhukov comes in, with armed officers. Beria never comes back.",
      "In June, there is a meeting. Somebody presses a button. The door opens, and Marshal Zhukov comes in, with armed officers. Berria never comes back."),
    N("n10", "So remember the rule. In Moscow, it is good to have the keys. But it is better to have the tanks.", gap=0.5),

    CH("ch3", 3, "THREE MEN", "19 JUNE 2036 · 05:00"),
    N("n11", "Back to the simulation. A room under the Kremlin, without windows. Three men know that the president is dead. And none of them trusts the other two."),
    N("n12", "The first one is the chief of the guards. He was standing at the door. So now, he has the president's nuclear briefcase."),
    N("n13", "The second one is a general. He has the army. And he has a nuclear briefcase, too."),
    N("n14", "The third one has no uniform. He has the banks, the television, and twenty thousand private soldiers."),
    N("n15", "And there is a fourth man. By law, the power now goes to the prime minister, and in three months, Russia must vote. But the prime minister is at his country house. And somebody has taken his phone."),
    N("n16", "So the three men make a deal. They will tell nobody, until they agree who comes next."),
    ST("ru1", "RU2", "For now, he is sleeping.", "Пока что он спит.", "THE GENERAL · 05:20", "ru", "RU", 0.4),
    N("n17", "They need one night. They take three days.", gap=0.5),

    CH("ch4", 4, "THREE BRIEFCASES", "1991 – 1995 · REAL HISTORY"),
    N("n18", "The briefcases are real. There are three of them. One for the president, one for the minister of defence, and one for the chief of the general staff. There is no red button inside. It is a machine that gives permission."),
    N("n19", "January 25th, 1995. A rocket flies up from Norway, to study the northern lights. Norway had told Moscow. But in Moscow, nobody told the radar operators.",
      "January twenty-fifth, nineteen ninety-five. A rocket flies up from Norway, to study the northern lights. Norway had told Moscow. But in Moscow, nobody told the radar operators."),
    N("n20", "The president opens his briefcase. He has about ten minutes. Then the rocket falls into the sea. As far as we know, no other president has ever done that in an alarm."),
    N("n21", "And before that, August 1991. A coup. Gorbachev is locked in his holiday house at the Black Sea. His phones are dead. And his briefcase flies back to Moscow, without him.",
      "And before that, August, nineteen ninety-one. A coup. Gorbachev is locked in his holiday house at the Black Sea. His phones are dead. And his briefcase flies back to Moscow, without him."),
    N("n22", "A Russian newspaper has counted the hours. Seventy-three. For three days, the Soviet bomb was in the hands of the generals. And now, it happens again.", gap=0.5),

    CH("ch5", 5, "THREE PHONE CALLS", "22 JUNE 2036 · 22:00"),
    N("n23", "Back to the simulation. Sunday evening. The ballet is still on. At ten, Brussels picks up the red phone, and calls the Kremlin. A man answers."),
    ST("ca1", "SV", "I am Russia.", "Россия — это я.", "CHIEF OF THE GUARDS · 22:00", "ru", "RU", 0.4),
    N("n24", "Ten minutes later, the phone rings. It is another man, with another number."),
    ST("ca2", "RU2", "I am Russia.", "Россия — это я.", "THE GENERAL · 22:10", "ru", "RU", 0.4),
    N("n25", "And at half past ten, a third one."),
    ST("ca3", "MO", "I am Russia. How much do you need?", "Россия — это я. Сколько вам нужно?", "THE MAN WITH THE MONEY · 22:30", "ru", "RU", 0.5),
    N("n25b", "Washington has the same problem. So does Beijing. Everybody has a phone number. Nobody has a president."),
    TV("tv1a", "RO", "Who is in charge in Moscow?", "Cine conduce la Moscova?", 1, "ȘTIRI LIVE", "RO", "CINE CONDUCE LA MOSCOVA?"),
    TV("tv1b", "PL", "The Kremlin is silent.", "Kreml milczy.", 1, "POLSKA INFO", "PL", "KREML MILCZY"),
    TV("tv1c", "FR", "Three men, one briefcase?", "Trois hommes, une valise ?", 1, "FRANCE MONDE", "FR", "TROIS HOMMES, UNE VALISE ?"),
    TV("tv1d", "EN1", "Who has the codes?", "Who has the codes?", 1, "WORLD NOW", "EN", "WHO HAS THE CODES?", 0.4),
    N("n26", "In Luxembourg, Rūta sits down in front of her lock again. Russia has more than four thousand warheads. She only wants to know one thing. Whose are they tonight?",
      "In Luxembourg, Roota sits down in front of her lock again. Russia has more than four thousand warheads. She only wants to know one thing. Whose are they tonight?"),
    N("n26b", "And in Brussels, twenty-one governments must choose one number. Because if you help the wrong man, you have made an enemy. With a briefcase.", gap=0.5),

    CH("ch6", 6, "TWO HUNDRED KILOMETRES", "24 JUNE 2023 · REAL EVENTS"),
    N("n27", "What happens when a private army drives to Moscow? This is real, too. June 24th, 2023. The fighters of the Wagner group are on the motorway.",
      "What happens when a private army drives to Moscow? This is real, too. June twenty-fourth, twenty twenty-three. The fighters of the Wagner group are on the motorway."),
    N("n28", "Two hundred kilometres before Moscow, there is a deal, and they turn around. In one day, it is over."),
    N("n29", "But one group had left the road. Reuters followed it, on videos, for hundreds of kilometres. The trail goes cold about one hundred kilometres from a nuclear base."),
    N("n30", "The head of Ukraine's military intelligence says: they reached the base, and the doors were closed. Washington says: we cannot confirm that. So a closed door was perhaps the last lock."),
    N("n30b", "Thirteen years later, a rich man in Moscow has studied every mistake of that day.", gap=0.5),

    CH("ch7", 7, "THE BOOK", "23 JUNE 2036 · 08:00"),
    N("n31", "Back to the simulation. Monday morning. The ballet stops, and the news begins. The president died last night, at eight forty. In his sleep."),
    N("n32", "Pavel puts down his tea. He opens the book, and turns back the pages. Thursday. 3:31. Turn off the bells. 3:40. An ambulance, very slow.",
      "Pahvel puts down his tea. He opens the book, and turns back the pages. Thursday. Three thirty-one. Turn off the bells. Three forty. An ambulance, very slow."),
    N("n33", "Then the television shows the president's last order. The text is secret. But everybody can read the date. Saturday.", gap=0.8),
    N("n34", "Dead men do not sign orders. So Pavel calls the only person that he trusts. Sonya, his granddaughter. She is nineteen. She brings soup, and a phone.",
      "Dead men do not sign orders. So Pahvel calls the only person that he trusts. Sonya, his granddaughter. She is nineteen. She brings soup, and a phone."),
    N("n34b", "She reads the page twice. She knows what happens to people who find something like this."),
    ST("so1", "SO", "Grandpa, if I post this, we can never go home.", "Деда, если я это выложу, домой нам уже нельзя.", "SONYA · 19", "ru", "RU", 0.5),
    ST("pv2", "PV", "Post it.", "Выкладывай.", "PAVEL · 71", "ru", "RU", 0.6),
    N("n35", "One photo. One page, in blue ink. By midnight, ninety million people have seen it. And Russia understands. For three days, a dead man had the bomb."),
    N("n35b", "And the deal of the three men is over. Each of them says that the other two did it."),
    N("n36", "Only one question is left. What was in the order? Nobody in Moscow wants to say it.", gap=0.5),

    CH("ch8", 8, "WHEN THE CLOCK STOPPED", "NOVEMBER 1917 · REAL HISTORY"),
    N("n37", "One last true story. November 1917. The Bolsheviks are fighting for the Kremlin. A shell hits the clock, and the hands stop.",
      "One last true story. November, nineteen seventeen. The Bolsheviks are fighting for the Kremlin. A shell hits the clock, and the hands stop."),
    N("n38", "For almost a year, the most famous clock in Russia shows the wrong time. Then a watchmaker climbs up. Nikolai Behrens. He gives it a new pendulum. Thirty-two kilos, covered with gold.",
      "For almost a year, the most famous clock in Russia shows the wrong time. Then a watchmaker climbs up. Nikolai Bearens. He gives it a new pendulum. Thirty-two kilos, covered with gold."),
    N("n38b", "The clock has seen them all. The tsars, Lenin, Stalin, and everybody after them. It has never taken sides."),
    N("n39", "And the bells learn a new song. The Internationale. Today, it is the national anthem. In Moscow, the winner chooses the music.", gap=0.5),

    CH("ch9", 9, "THE BELLS", "24 JUNE 2036 · 02:40"),
    N("n40", "Back to the simulation. Tuesday, two forty at night. Twenty thousand private soldiers are driving to Moscow. And this time, nobody turns around."),
    N("n41", "The guards close the gates of the Kremlin. The general's tanks roll onto Red Square. Three armies, and all three have the same flag. The prime minister watches it on television."),
    N("n42", "From the tower, Sonya can see their faces. They are as old as she is. On every side, somebody has told them that the others are the enemy."),
    N("n42b", "Pavel has looked after these bells for forty years. And he has never asked himself what they are good for.",
      "Pahvel has looked after these bells for forty years. And he has never asked himself what they are good for."),
    N("n43", "Until we call you, said the voice. But nobody has ever called. So Pavel does not wait any more. He turns on the bells.",
      "Until we call you, said the voice. But nobody has ever called. So Pahvel does not wait any more. He turns on the bells.", 2.2),
    N("n44", "And down on the square, the shooting stops. For one minute, everybody looks up."),
    N("n45", "Then one tank fires. The lights on the clock go out. And the hands stand still. At 3:31.",
      "Then one tank fires. The lights on the clock go out. And the hands stand still. At three thirty-one.", 0.6),
    ST("so2", "SO", "Grandpa? Grandpa!", "Деда? Деда!", "SONYA · 03:32", "ru", "RU", 0.6),
    N("n46", "She finds him on the stairs, white with dust. He is alive, and he is holding the book. What time is it, he asks.", gap=0.6),

    CH("ch10", 10, "NO ANSWER", "24 JUNE 2036 · 06:00"),
    N("n47", "Six in the morning. One hundred and forty people are dead. The man with the money has flown away. The chief of the guards is in a cell. And the general walks into the Kremlin."),
    ST("ru2", "RU2", "There is order again.", "Порядок восстановлен.", "THE GENERAL · 06:10", "ru", "RU", 0.4),
    N("n47b", "But high above him, the clock has not moved. It still says 3:31.", "But high above him, the clock has not moved. It still says three thirty-one."),
    N("n48", "Now he has all the briefcases. His first command: every nuclear base in Russia must call him. One after the other, they answer. Here. Here. Here."),
    N("n49", "One of them does not answer.", gap=0.9),
    N("n50", "It is the train in the forest, thirty kilometres from the border of Europe. On the other side, Jānis is listening. For three years, he has heard the same sound every night. One generator.",
      "It is the train in the forest, thirty kilometres from the border of Europe. On the other side, Yahnis is listening. For three years, he has heard the same sound every night. One generator."),
    ST("lv1", "LV", "It has stopped. There is nobody there.", "Tas ir apklusis. Tur neviena vairs nav.", "JĀNIS · THE WALL OF EARS", "lv", "LV", 0.7),
    N("n51", "And now we know where the dead man's order went.", gap=0.7),
    N("n52", "So, who should Europe call? Comment one number. One: the general, he has the tanks. Two: the prime minister, he has the law. Three: nobody. Lock the door.", gap=0.6),
    N("end", "Next: episode 16. Loose Nukes.", "Next: episode sixteen. Loose Nukes.", 1.6),
]
