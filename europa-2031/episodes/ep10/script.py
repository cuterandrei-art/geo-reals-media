# EUROPA 2031 · Episode 10 · BIRTH OF A SUPERPOWER
# Fictional simulation, told live in present tense. Continues from E9 (March 2033: twenty yes votes; a train without a number rolls west).
# Narrator: Chatterbox Turbo (MIT), timbre taken from the pilot's synthetic voice. Others: Kokoro / Piper.
VOICES = {
    "N":     ("chatterbox", "narr", None, 1.0),
    "EN1":   ("kokoro", "af_bella", "en-us", 1.08),    # WORLD NOW anchor
    "CL":    ("kokoro", "ff_siwis", "fr-fr", 1.0),     # Claire, president of France (fictional)
    "LV":    ("piper", "lv_LV-aivars-medium", None, 1.0),   # Jānis, 19, collects trains (fictional)
    "LE":    ("piper", "de_DE-kerstin-low", None, 1.0),     # Captain Lena Vogt (fictional)
    "DE":    ("piper", "de_DE-thorsten-medium", None, 0.95),
    "FR":    ("piper", "fr_FR-tom-medium", None, 1.0),
    "IT":    ("piper", "it_IT-paola-medium", None, 1.0),
    "LT":    ("piper", "lt_LT-ingute-medium", None, 1.0),
    "RO":    ("piper", "ro_RO-mihai-medium", None, 0.95),
    "PL":    ("piper", "pl_PL-gosia-medium", None, 0.95),
    "RU1":   ("piper", "ru_RU-denis-medium", None, 0.95),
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
    RA("open", "LV", "The train has stopped. In the forest.", "Vilciens apstājās. Mežā.",
       "PHONE CALL · LATVIA", "LV", 0.4),
    N("c0a", "May 9th, 2033. Seven minutes past midnight in Brussels. Europe has been a country for seven minutes.",
      "May ninth, twenty thirty-three. Seven minutes past midnight in Brussels. Europe has been a country for seven minutes."),
    N("c0b", "There are fireworks over twenty capitals. And thirty kilometres from the new border, a Russian train has just stopped in a forest. It carries nuclear warheads."),
    N("c0d", "This is a simulation. None of it has happened. Yet.", gap=0.4),
    ("title", None, "card", "EUROPA 2031", None, None, dict(kind="title"), 3.2),

    CH("ch1", 1, "TWO NINTHS OF MAY", "1945 – 1950 · REAL HISTORY"),
    N("n1", "Why May 9th? Because Europe has two of them. This part is real.", "Why May ninth? Because Europe has two of them. This part is real."),
    N("n2", "1945. Nazi Germany surrenders. In Moscow, it is already after midnight. That is why Russia celebrates Victory Day on May 9th.",
      "Nineteen forty-five. Nazi Germany surrenders. In Moscow, it is already after midnight. That is why Russia celebrates Victory Day on May ninth."),
    N("n3", "1950, exactly five years later. Paris, six in the evening. The French foreign minister, Robert Schuman, reads a short text to a few journalists.",
      "Nineteen fifty, exactly five years later. Paris, six in the evening. The French foreign minister, Robert Shooman, reads a short text to a few journalists."),
    N("n4", "France and Germany will share their coal and their steel. War between them must become, in his words, materially impossible."),
    N("n5", "And he already says the word. Federation. A European federation."),
    N("n6", "There is not one photographer in the room. He has to read it all again later, for the record."),
    N("n6b", "Eighty-three years later, nobody forgets the cameras.", gap=0.5),

    CH("ch2", 2, "THE BRIDGE", "8 MAY 2033 · NARVA, ESTONIA"),
    N("n7", "Back to the simulation. Narva, in Estonia. A river, a bridge, and on the other bank, Russia."),
    N("n8", "Since 2023, and this is real, Russia puts up a stage here every May 9th, and plays its Victory concert across the water, for the Estonian side.",
      "Since twenty twenty-three, and this is real, Russia puts up a stage here every May ninth, and plays its Victory concert across the water, for the Estonian side."),
    N("n9", "Tonight, the music is louder than ever. On the bridge stands Captain Lena Vogt, from Potsdam, with forty soldiers from eleven countries.",
      "Tonight, the music is louder than ever. On the bridge stands Captain Lena Fogt, from Potsdam, with forty soldiers from eleven countries."),
    N("n10", "The new country has three time zones. It is born at midnight in Brussels, at eleven in Lisbon, and here, at one in the morning."),
    N("n11", "The old flags stay. A new one goes up between them. Twenty stars, in one circle."),
    N("n12", "A Russian officer calls to her across the bridge. Are you lost? Germany is far away."),
    ST("le1", "LE", "No. This is my border now.", "Nein. Das ist jetzt meine Grenze.", "CAPTAIN LENA VOGT · NARVA", "de", "DE", 0.4),
    TV("tv1a", "FR", "A power is born tonight.", "Une puissance est née cette nuit.", 1, "FRANCE DIRECT", "FR", "UNE PUISSANCE EST NÉE"),
    TV("tv1b", "IT", "Twenty countries, one flag.", "Venti paesi, una bandiera.", 1, "ITALIA ORA", "IT", "UNA BANDIERA"),
    TV("tv1c", "PL", "From tonight, one border.", "Od dziś jedna granica.", 1, "POLSKA INFO", "PL", "JEDNA GRANICA"),
    TV("tv1d", "EN1", "There is a new country on the map.", "There is a new country on the map.", 1, "WORLD NOW", "EN", "A NEW COUNTRY ON THE MAP", 0.4),

    CH("ch3", 3, "ONE PHONE NUMBER", "9 MAY 2033 · 00:01 · BRUSSELS"),
    N("n13", "There is an old joke among diplomats. Who do I call, if I want to call Europe?"),
    N("n14", "Everybody says it comes from Henry Kissinger. In 2012, he answered: I am not sure I actually said it. But it is a good line, so why not take the credit.",
      "Everybody says it comes from Henry Kissinger. In twenty twelve, he answered: I am not sure I actually said it. But it is a good line, so why not take the credit."),
    N("n15", "Tonight, Europe finally has a number. One phone, in one room. Twenty people stare at it."),
    N("n16", "One minute past midnight. It rings. It is not Washington. It is Beijing."),
    N("n17", "China wants to be the first to recognise the new state. And it has a small question, about trade."),
    N("n18", "Washington calls half an hour later. The congratulations take forty seconds. The questions about American bases take twenty minutes."),
    N("n19", "Moscow does not call at all."),
    N("n20", "But in the press office, another phone is ringing. It is a boy from Latvia. He says that he is watching a train. They hang up.", gap=0.5),

    CH("ch4", 4, "THE REAL NUMBERS", "TWENTY COUNTRIES · 2026 DATA"),
    N("n21", "While he dials again, look at what has just been born. These numbers are real, from 2026. We only added up the twenty countries.",
      "While he dials again, look at what has just been born. These numbers are real, from twenty twenty-six. We only added up the twenty countries."),
    N("n22", "People. Three hundred and ninety-five million. More than the United States. More than twice as many as Russia."),
    N("n23", "Economy. Nineteen trillion dollars. America has thirty-two. China has almost twenty-one. Russia has less than three."),
    N("n24", "So on its first morning, it is the third economy in the world, right behind China. And seven times the size of Russia."),
    N("n25", "Soldiers. One point three million. Almost exactly as many as America."),
    N("n26", "Money for defence. About three hundred and seventy billion dollars a year. America spends more than twice that. But it is more than China, and almost double Russia."),
    N("n27", "Now, the warheads. Russia has more than four thousand. France has about two hundred and ninety. And they stay French, for now."),
    N("n28", "On paper, a giant is born. The problem is the word paper.", gap=0.5),

    CH("ch5", 5, "THE BOY AND THE TRAIN", "9 MAY 2033 · 00:40 · LATVIA"),
    N("n29", "Jānis is nineteen. He lives near the Russian border, and he collects trains, the way other people collect stamps.",
      "Yahnis is nineteen. He lives near the Russian border, and he collects trains, the way other people collect stamps."),
    N("n30", "Six weeks ago, in a video from a Russian train fan, he saw one without a number. Soldiers in the first car. Soldiers in the last car."),
    N("n31", "His friends told him to forget it. In October 2022, and this is real, a video like that went around the world: a train linked to Russia's nuclear guards. Experts said it proved nothing.",
      "His friends told him to forget it. In October twenty twenty-two, and this is real, a video like that went around the world: a train linked to Russia's nuclear guards. Experts said it proved nothing."),
    N("n32", "So he posted nothing. He spent his birthday money on satellite pictures, and followed the train, stop after stop."),
    N("n33", "Tonight, it stopped. In a forest, next to a bunker, behind three new fences."),
    N("n34", "He knows what the fences mean. In Belarus, real satellite pictures showed the same thing: fence after fence around an old depot, and a new railway platform."),
    N("n35", "On his fourth call, somebody finally listens. And then he says one more sentence, and the party in Brussels is over."),
    ST("lv1", "LV", "It is not one train. There are three.", "Tas nav viens vilciens. Tie ir trīs.", "JĀNIS · LATVIA", "lv", "LV", 0.5),

    CH("ch6", 6, "TWENTY LEFT HANDS", "9 MAY 2033 · 05:00"),
    N("n36", "Five in the morning. The first order to the new army. Send tanks from France to the eastern border. Now."),
    N("n37", "In October 2022, and this is real, France sent a dozen tanks to Romania. Germany stopped them. The trucks were too heavy for German road rules. The tanks had to take the train.",
      "In October twenty twenty-two, and this is real, France sent a dozen tanks to Romania. Germany stopped them. The trucks were too heavy for German road rules. The tanks had to take the train."),
    N("n38", "This time, there is no border to ask. One law, one signature, four minutes. The road is open."),
    N("n39", "And then, at the first fuel stop, nothing fits. The French hose does not fit the Polish truck. The radios do not understand each other."),
    N("n40", "In 2019, a German defence magazine counted eleven types of battle tank in the European Union. America has one. Also real.",
      "In twenty nineteen, a German defence magazine counted eleven types of battle tank in the European Union. America has one. Also real."),
    N("n41", "Europe is a giant. But it has twenty left hands."),
    N("n42", "By noon, a French mechanic and a Polish mechanic have built an adapter, out of a beer tap. It works. It is the first weapon ever made by the Federation.", gap=0.5),

    CH("ch7", 7, "THE MISSING TRUCKS", "9 MAY 2033 · 10:00 · MOSCOW"),
    N("n43", "Ten in the morning in Moscow. Victory Day."),
    N("n44", "In 2026, and this is real, the parade had no tanks and no missiles, for the first time in almost twenty years. Officials spoke of the threat of Ukrainian attacks.",
      "In twenty twenty-six, and this is real, the parade had no tanks and no missiles, for the first time in almost twenty years. Officials spoke of the threat of Ukrainian attacks."),
    N("n45", "In 2033, the tanks are back. Russian television shows every one of them, with pride.", "In twenty thirty-three, the tanks are back. Russian television shows every one of them, with pride."),
    N("n46", "But in Latvia, Jānis is counting. At the rehearsal, there were twelve missile launchers. Today, there are none.",
      "But in Latvia, Yahnis is counting. At the rehearsal, there were twelve missile launchers. Today, there are none."),
    N("n47", "Warheads in three forests. And now, launchers on the road. It is not an attack. It is a hand, placed slowly on the table.", gap=0.5),

    CH("ch8", 8, "THE EMPTY CHAIR", "9 MAY 2033 · NEW YORK"),
    N("n48", "New York, the same day. The Security Council has five permanent seats. One of them says: France."),
    N("n49", "And Moscow has been waiting for this moment."),
    ST("ru1", "RU1", "France no longer exists. Nobody can sit in this chair.", "Франции больше нет. На этом месте сидеть некому.",
       "RUSSIAN AMBASSADOR · UN", "ru", "RU"),
    N("n50", "Then Europe's lawyer opens a folder, and takes out one page. It is a real one."),
    N("n51", "December 24th, 1991. The Soviet Union is falling apart. Russia sends the United Nations a letter. We continue in the Soviet seat, it says. There was no vote. Nobody challenged it.",
      "December twenty-fourth, nineteen ninety-one. The Soviet Union is falling apart. Russia sends the United Nations a letter. We continue in the Soviet seat, it says. There was no vote. Nobody challenged it."),
    N("n52", "Europe's letter is the same letter. Only the names are different."),
    ST("it1", "IT", "If our letter is worth nothing, then neither is yours.", "Se la nostra lettera non vale niente, non vale niente neanche la vostra.",
       "EUROPE'S LAWYER · UN", "it", "IT"),
    N("n53", "For eleven seconds, nobody speaks. The chair stays. Only the sign changes.", gap=0.5),

    CH("ch9", 9, "THE FIRST DECISION", "9 MAY 2033 · 18:00 · BRUSSELS"),
    N("n54", "Six in the evening. Twenty leaders, one table, and for the first time, one decision for everybody."),
    N("n55", "There are three options. One: move the French warheads to the east, tonight. Two: call Moscow, in secret. Three: show the pictures to the whole world."),
    N("n56", "Poland wants the first one. And everybody remembers the Polish clock. It is stopped, six days before the end. It can start again."),
    N("n57", "They all look at Claire. The bombs are still hers."),
    ST("cl1", "CL", "A bomb that moves in anger never goes home.", "Une bombe qu'on déplace par colère ne rentre jamais à la maison.", "CLAIRE · BRUSSELS", "fr", "FR"),
    N("n58", "Thirteen to seven. They choose the pictures. At seven, they are on every phone in Europe. Three forests. Three trains. Photo credit: Jānis.",
      "Thirteen to seven. They choose the pictures. At seven, they are on every phone in Europe. Three forests. Three trains. Photo credit: Yahnis."),
    TV("tv2a", "DE", "Three trains. Three forests.", "Drei Züge. Drei Wälder.", 2, "BERLIN DIREKT", "DE", "DREI ZÜGE, DREI WÄLDER"),
    TV("tv2b", "LT", "Nuclear warheads next to our border.", "Branduoliniai užtaisai prie mūsų sienos.", 2, "BALTIC 1", "LT", "PRIE MŪSŲ SIENOS"),
    TV("tv2c", "RO", "A nineteen-year-old found them.", "Le-a găsit un tânăr de nouăsprezece ani.", 2, "ȘTIRI LIVE", "RO", "GĂSITE DE UN TÂNĂR DE 19 ANI"),
    TV("tv2d", "EN1", "Moscow has not denied it.", "Moscow has not denied it.", 2, "WORLD NOW", "EN", "MOSCOW DOES NOT DENY IT", 0.4),
    ST("ru2", "RU2", "You drew a new border. We are protecting ours.", "Вы провели новую границу. Мы защищаем свою.", "MOSCOW · 21:00", "ru", "RU", 0.5),

    CH("ch10", 10, "FOUR MINUTES", "9 MAY 2033 · 22:00"),
    N("n59", "In Vilnius, Rūta has left every light in her house on since March.", "In Vilnius, Roota has left every light in her house on since March."),
    N("n60", "She works with maps and numbers, so she does the maths. From the forest to her kitchen: three hundred kilometres. For a missile, about four minutes.",
      "She works with maps and numbers, so she does the math. From the forest to her kitchen: three hundred kilometres. For a missile, about four minutes."),
    N("n61", "Four minutes is not enough to wake two children and find a shelter."),
    N("n62", "She puts her hand on the light switch. And she leaves the lights on.", gap=0.5),
    N("n63", "In Constanța, Mihai watches the fireworks from his crane. For two years, every bang in the sky has made him lie down on the floor. Tonight, he stays on his feet.",
      "In Constanta, Mihai watches the fireworks from his crane. For two years, every bang in the sky has made him lie down on the floor. Tonight, he stays on his feet."),
    N("n64", "At nine, Moldova asks to come in. Not next year. Now.", gap=0.5),
    N("n65", "In Narva, the two concerts end at the same moment. For one minute, all you can hear is the river."),
    N("n66", "The new superpower is one day old. It has a flag, a chair and a phone. It has no answer to one question. If there are only four minutes, who presses the button?", gap=0.5),
    N("n67", "What would you do tonight? One: move the French bombs east. Two: call Moscow. Three: build a European bomb.", gap=0.6),
    N("end", "Next: episode 11. The European bomb.", "Next: episode eleven. The European bomb.", 1.6),
]
