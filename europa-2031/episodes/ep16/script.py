# EUROPA 2031 · Episode 16 · LOOSE NUKES
# Fictional simulation, told live in present tense. Season 4, first episode. Continues from E15 (24 June 2036: one nuclear train does not answer the general).
# Narrator: Chatterbox Turbo (MIT), timbre taken from the pilot's synthetic voice. Others: Kokoro / Piper.
# Jānis, Kostya, Sonya, Lena, Rūta, the general and the prime minister of 2036 are invented; nobody here is a real person.
VOICES = {
    "N":     ("chatterbox", "narr", None, 1.0),
    "EN1":   ("kokoro", "af_bella", "en-us", 1.08),    # WORLD NOW anchor
    "US":    ("kokoro", "am_michael", "en-us", 1.0),   # Washington (fictional)
    "CN":    ("piper", "zh_CN-huayan-medium", None, 0.92),  # Beijing (fictional; pitched down in make_voice.py)
    "LV":    ("piper", "lv_LV-aivars-medium", None, 0.95),  # Jānis, 22 (fictional)
    "KO":    ("piper", "ru_RU-denis-medium", None, 1.05),   # Kostya, 19 (fictional; pitched up in make_voice.py)
    "LE":    ("piper", "de_DE-kerstin-low", None, 0.95),    # Lena (fictional)
    "PM":    ("piper", "ru_RU-ruslan-medium", None, 0.88),  # the prime minister (fictional; pitched down)
    "RU2":   ("piper", "ru_RU-dmitri-medium", None, 0.90),  # the general (fictional)
    "RI":    ("piper", "ru_RU-irina-medium", None, 1.10),   # television, Moscow (fictional)
    "RO":    ("piper", "ro_RO-mihai-medium", None, 1.0),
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
    ST("open", "LV", "Eleven. One is missing.", "Vienpadsmit. Viena trūkst.", "JĀNIS · INSIDE THE TRAIN", "lv", "LV", 0.4),
    N("c0a", "June 25th, 2036. A forest in Russia. A train with an open door, and nobody at the door. Inside, a young man from Latvia is counting nuclear bombs.",
      "June twenty-fifth, twenty thirty-six. A forest in Russia. A train with an open door, and nobody at the door. Inside, a young man from Latvia is counting nuclear bombs."),
    N("c0b", "He counts them three times. There are eleven. But on the wall, there is a list. And the list says twelve."),
    N("c0c", "So tonight, somewhere in Europe, somebody is driving around with a nuclear bomb."),
    N("c0d", "This is a simulation. None of it has happened. Yet.", gap=0.4),
    ("title", None, "card", "EUROPA 2031", None, None, dict(kind="title"), 3.2),

    CH("ch1", 1, "THE BOMB IS ALONE", "24 JUNE 2036 · 07:12"),
    N("n1", "One day earlier. The general has won the night in Moscow. He has all the briefcases. And every nuclear base has answered his call. Only one train, in a forest, is silent."),
    N("n2", "At eight, a satellite looks down. The doors of the train are open. Forty soldiers are walking away, along the road. Their president is dead. Nobody has paid them for two months. They are going home."),
    N("n3", "The forest is thirty kilometres from Latvia. On that side, Jānis takes off his headphones. He is twenty-two. He has listened to this train for three years. He calls Brussels, and he says one sentence.",
      "The forest is thirty kilometres from Latvia. On that side, Yahnis takes off his headphones. He is twenty-two. He has listened to this train for three years. He calls Brussels, and he says one sentence."),
    ST("lv1", "LV", "The bomb is alone.", "Bumba ir palikusi viena.", "JĀNIS · THE WALL OF EARS", "lv", "LV", 2.3),
    N("n4", "Brussels understands. The general's army is still fighting, far away, in the cities. So whoever walks into this forest first, owns twelve nuclear bombs.", gap=0.5),

    CH("ch2", 2, "POTATOES", "27 NOVEMBER 1993 · REAL HISTORY"),
    N("n5", "This part is real. November 1993. A shipyard in Murmansk, in the north of Russia. A navy captain climbs through a hole in the fence.",
      "This part is real. November, nineteen ninety-three. A shipyard in Murmansk, in the north of Russia. A navy captain climbs through a hole in the fence."),
    N("n6", "He saws through a padlock on the back door. And he walks out with four and a half kilos of enriched uranium. It is fuel for submarines. He hides it in a garage."),
    N("n7", "He makes only one mistake. He does not close the door. And that is how they notice. Without that open door, says the prosecutor, nobody would have known for ten years."),
    N("n8", "And then he says: potatoes were guarded better. It takes six months to find the uranium. It is still in the garage."),
    N("n8b", "So remember this. The end of the world does not need a genius. It only needs a bad padlock.", gap=0.5),

    CH("ch3", 3, "THREE CITIES, ONE LINE", "24 JUNE 2036 · 09:00"),
    N("n9", "Back to the simulation. Nine in the morning. Three cities are on one line. Brussels, Washington, Beijing. For years, they have not agreed on anything. But today, all three are afraid of the same door."),
    N("n10", "Nine twenty. Washington wants to send helicopters."),
    ST("us1", "US", "We can be there in two hours.", "We can be there in two hours.", "WASHINGTON · 09:20", "us", "EN", 0.4),
    N("n11", "Nine thirty. Beijing says no."),
    ST("cn1", "CN", "If one soldier crosses that border, it is war.", "只要有一名士兵越过边境，就是战争。", "BEIJING · 09:30", "cn", "ZH", 0.4),
    N("n12", "Ten o'clock. They call the general together. Does he need help? He answers after nine seconds."),
    ST("ru1", "RU2", "Everything is under control. Nothing is missing.", "Всё под контролем. Ничего не пропало.", "THE GENERAL · 10:00", "ru", "RU", 1.1),
    N("n13", "But they had not asked him if something was missing.", gap=1.2),
    N("n13b", "For a moment, the line is quiet. Then three countries that do not trust each other begin to work together. No cameras. No flags. Only one map, and one clock.", gap=0.5),

    CH("ch4", 4, "SOUP", "24 JUNE 2036 · 15:00"),
    N("n14", "No soldier may go in. But somebody must close that door. So Brussels does not need an army. It needs one person. And it needs permission."),
    N("n15", "But from whom? By law, Russia's new leader is the prime minister. He sits in his country house, without a phone. And there are guards at his gate."),
    N("n16", "At three in the afternoon, a girl comes up the road. It is Sonya. She is nineteen. Two days ago, she told the world that the president was dead. Now she says: I am bringing soup for my uncle."),
    N("n17", "The guards look into the pot. It is soup. But the pot has a second floor. And under the soup, there is a phone."),
    N("n18", "For five days, the prime minister has had no power at all. Now he has one minute. He uses it for one sentence."),
    ST("pm1", "PM", "Close the door. And take nothing.", "Закройте дверь. И ничего не берите.", "THE PRIME MINISTER · 15:20", "ru", "RU", 0.5),
    N("n19", "It is his first order as the leader of Russia. And nobody in Russia hears it.", gap=0.5),

    CH("ch5", 5, "THE OLD PADLOCK", "1994 · REAL HISTORY"),
    N("n20", "Has something like this ever worked? Yes. And this is real, too. 1994. The Soviet Union is gone. In a factory in Kazakhstan, there are six hundred kilos of uranium. Enough for about twenty bombs. And on the door, there is an old padlock.",
      "Has something like this ever worked? Yes. And this is real, too. Nineteen ninety-four. The Soviet Union is gone. In a factory in Kazakhstan, there are six hundred kilos of uranium. Enough for about twenty bombs. And on the door, there is an old padlock."),
    N("n21", "Washington asks if it can take the uranium away. And the president of Kazakhstan does not say no."),
    N("n22", "Thirty-one Americans fly in, in secret. For four weeks, they work twelve hours a day, and pack everything into barrels. Then three giant planes carry it away."),
    N("n23", "The world only hears about it when it is over. Not one shot. Because somebody asked first.", gap=0.5),

    CH("ch6", 6, "THIRTY KILOMETRES", "24 JUNE 2036 · 23:00"),
    N("n24", "Back to the simulation. Eleven at night. The door is still open. The prime minister of Russia has said: close it, and take nothing. And one man knows this train better than anybody else in Europe."),
    N("n25", "Jānis has no weapon, no uniform and no flag. Lena drives him to the border. She is a soldier, so she has to stop here. She gives him a lamp, and a padlock from the village shop. It costs eleven euros.",
      "Yahnis has no weapon, no uniform and no flag. Lena drives him to the border. She is a soldier, so she has to stop here. She gives him a lamp, and a padlock from the village shop. It costs eleven euros."),
    ST("le1", "LE", "If you hear an engine, you run.", "Wenn du einen Motor hörst, dann läufst du.", "LENA · THE BORDER", "de", "DE", 0.4),
    N("n26", "An old railway line goes through the forest. Jānis has a handcar, like a hundred years ago. You push the bar up, and down. Up, and down. For thirty kilometres.",
      "An old railway line goes through the forest. Yahnis has a handcar, like a hundred years ago. You push the bar up, and down. Up, and down. For thirty kilometres."),
    N("n27", "For three years, he has only heard this forest. Now he is inside."),
    N("n28", "At three in the morning, he sees the train. It is much bigger than he thought. And there is light in the last wagon.", gap=0.5),

    CH("ch7", 7, "ELEVEN", "25 JUNE 2036 · 03:10"),
    N("n29", "Inside, it is warm. There is tea on the table. And along the wall, there are white boxes, each one as big as a fridge. Jānis counts them. Then he looks at the list. Then he counts them again.",
      "Inside, it is warm. There is tea on the table. And along the wall, there are white boxes, each one as big as a fridge. Yahnis counts them. Then he looks at the list. Then he counts them again."),
    N("n30", "And behind him, somebody turns on a lamp."),
    ST("ko1", "KO", "Are you from Moscow?", "Вы из Москвы?", "KOSTYA · 19", "ru", "RU", 0.6),
    N("n31", "It is a soldier. Kostya. He is nineteen. All the others have gone home. He stayed, because somebody has to feed the dog."),
    N("n32", "And Kostya talks about Saturday night. A white truck came through the forest, with four men. They had an order on paper. It said: give one box to these men. And it was signed by the president."),
    N("n33", "So the soldiers gave them one. An order is an order."),
    N("n34", "But on Saturday night, the president had been dead for two days.", gap=0.8),
    N("n34b", "That was the last order of the dead man. Somebody used his name, to take a nuclear bomb.", gap=0.5),

    CH("ch8", 8, "THIRTY-SIX HOURS", "29 AUGUST 2007 · REAL HISTORY"),
    N("n35", "Can you lose a nuclear bomb, and not notice it? Yes. This is real. August 2007. An American air base in North Dakota. Somebody takes the wrong missiles out of the bunker.",
      "Can you lose a nuclear bomb, and not notice it? Yes. This is real. August, two thousand and seven. An American air base in North Dakota. Somebody takes the wrong missiles out of the bunker."),
    N("n36", "Six of them carry real nuclear warheads. They hang under a bomber all night, without the special guards. In the morning, the plane flies across America, to Louisiana."),
    N("n37", "There, it stands for nine more hours. Until one man takes his flashlight, and looks a little closer."),
    N("n38", "For thirty-six hours, six nuclear warheads were gone. And at the first base, they had not missed them.", gap=0.5),

    CH("ch9", 9, "ELEVEN EUROS", "25 JUNE 2036 · 04:30"),
    N("n39", "Back to the simulation. Jānis takes a photo of the order. Then he closes the door of the train. The padlock from the village makes a small click. Eleven euros, for eleven bombs.",
      "Back to the simulation. Yahnis takes a photo of the order. Then he closes the door of the train. The padlock from the village makes a small click. Eleven euros, for eleven bombs."),
    N("n40", "Then he hears an engine. Helicopters. The general is coming after all. Kostya pushes him to the handcar. He himself will not leave the dog."),
    ST("ko2", "KO", "Run. I will say that I was asleep.", "Беги. Я скажу, что спал.", "KOSTYA · 19", "ru", "RU", 0.5),
    N("n41", "Up, and down. Up, and down. Behind him, white lights are searching the forest. At seven, he crosses the border. But his hands do not open any more. Lena has to help him, finger by finger."),
    N("n42", "At eight in the evening, the general speaks on television. And he shows a picture. It is Jānis, at the door of the train.",
      "At eight in the evening, the general speaks on television. And he shows a picture. It is Yahnis, at the door of the train."),
    ST("ru2", "RU2", "Europe has stolen our bomb.", "Европа украла нашу бомбу.", "THE GENERAL · 20:00", "ru", "RU", 0.5),
    TV("tv1a", "RI", "This is the thief.", "Вот этот вор.", 1, "МОСКВА ЛАЙВ", "RU", "ВОТ ЭТОТ ВОР"),
    TV("tv1b", "CN", "Who is lying?", "谁在说谎？", 1, "ORIENT 24", "ZH", "谁在说谎"),
    TV("tv1c", "RO", "He only closed the door!", "El doar a închis ușa!", 1, "ȘTIRI LIVE", "RO", "EL DOAR A ÎNCHIS UȘA"),
    TV("tv1d", "EN1", "Where is number twelve?", "Where is number twelve?", 1, "WORLD NOW", "EN", "WHERE IS NUMBER TWELVE?", 0.4),
    N("n43", "Brussels shows the order, with a dead man's signature. The general says that it is a fake. Now half of the world believes one picture. And half believes the other one.", gap=0.5),

    CH("ch10", 10, "NUMBER TWELVE", "25 JUNE 2036 · 22:00"),
    N("n44", "Ten at night. The three cities are on the line again. And this time, they do not argue. All of them are looking for the same thing. A white truck."),
    N("n45", "In 1997, and this was real, a Russian general said on television that more than one hundred small nuclear bombs were missing. Moscow said: nonsense. It was never proved. But this time, there is a list.",
      "In nineteen ninety-seven, and this was real, a Russian general said on television that more than one hundred small nuclear bombs were missing. Moscow said: nonsense. It was never proved. But this time, there is a list."),
    N("n46", "At eleven, a computer finds the truck. One camera, at one petrol station, on Sunday morning. There is an ice cream painted on the side. And a little boy is waving at it.", gap=0.7),
    N("n47", "It is driving south. To the Black Sea."),
    N("n48", "In Luxembourg, Rūta looks at her key. She has four minutes to answer a missile. But this bomb is not a missile. It has no flag, and no sender. If it explodes, who do you answer?",
      "In Luxembourg, Roota looks at her key. She has four minutes to answer a missile. But this bomb is not a missile. It has no flag, and no sender. If it explodes, who do you answer?"),
    N("n49", "And in Moscow, the general gives a new command. The whole army goes south. To look for the bomb, he says. He does not say where it will stop.", gap=0.6),
    N("n50", "So, who has the bomb? Comment one number. One: the man with the money. Two: the general himself. Three: somebody that we have not met yet.", gap=0.6),
    N("end", "Next: episode 17. Return to the Black Sea.", "Next: episode seventeen. Return to the Black Sea.", 1.6),
]
