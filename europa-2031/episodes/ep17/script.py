# EUROPA 2031 · Episode 17 · RETURN TO THE BLACK SEA
# Fictional simulation, told live in present tense. Season 4, second episode. Continues from E16 (25 June 2036: warhead number twelve drives south in an ice cream truck, and the whole Russian army goes after it).
# Narrator: Chatterbox Turbo (MIT), timbre taken from the pilot's synthetic voice. Others: Kokoro / Piper.
# Nelu, Hanna, Kostya, Jānis, Lena, Rūta, Mihai and the general of 2036 are invented; nobody here is a real person.
VOICES = {
    "N":     ("chatterbox", "narr", None, 1.0),
    "EN1":   ("kokoro", "af_bella", "en-us", 1.08),    # WORLD NOW anchor
    "NE":    ("piper", "ro_RO-mihai-medium", None, 0.92),   # Nelu, 63 (fictional; pitched down in make_voice.py)
    "RO":    ("piper", "ro_RO-mihai-medium", None, 1.0),    # Mihai / Romanian television
    "FR":    ("piper", "fr_FR-tom-medium", None, 0.95),     # Brussels (fictional)
    "PL":    ("piper", "pl_PL-gosia-medium", None, 0.95),   # Colonel Hanna, 44 (fictional)
    "KO":    ("piper", "ru_RU-denis-medium", None, 1.0),    # Kostya, 19 (fictional; pitched up in make_voice.py)
    "RU2":   ("piper", "ru_RU-dmitri-medium", None, 0.90),  # the general (fictional)
    "RI":    ("piper", "ru_RU-irina-medium", None, 1.10),   # television, Moscow (fictional)
    "DE":    ("piper", "de_DE-thorsten-medium", None, 1.0),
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
    ST("open", "NE", "Follow the music!", "Veniți după muzică!", "NELU · ICE CREAM SELLER", "md", "RO", 0.5),
    N("c0a", "June 30th, 2036. Half past two in the morning. A field in Moldova. An ice cream truck is playing its little song. And behind it, in the dark, four thousand soldiers are running.",
      "June thirtieth, twenty thirty-six. Half past two in the morning. A field in Moldova. An ice cream truck is playing its little song. And behind it, in the dark, four thousand soldiers are running."),
    N("c0b", "Yesterday, they won a battle. Now they are running after an ice cream truck. Because in forty minutes, a nuclear bomb will explode over this field."),
    N("c0d", "This is a simulation. None of it has happened. Yet.", gap=0.4),
    ("title", None, "card", "EUROPA 2031", None, None, dict(kind="title"), 3.2),

    CH("ch1", 1, "THE WRONG TRUCK", "26 JUNE 2036 · 20:00"),
    N("n1", "Four days earlier. One Russian nuclear bomb is missing. It was last seen in a white truck, with an ice cream on the side. And the whole Russian army is driving south, to look for it."),
    N("n2", "At eight in the evening, the general is on television. He has a new picture. A white truck, with an ice cream on the side. It is in Moldova. And Moldova is part of the European Federation."),
    ST("ru1", "RU2", "Moldova has our bomb. You have twenty-four hours to give it back.", "Наша бомба в Молдавии. У вас двадцать четыре часа, чтобы её вернуть.", "THE GENERAL · 20:00", "ru", "RU", 0.4),
    N("n3", "There is only one problem. It is the wrong truck. This one belongs to Nelu. He is sixty-three. He sells ice cream in the villages, and his truck plays a little song.",
      "There is only one problem. It is the wrong truck. This one belongs to Neloo. He is sixty-three. He sells ice cream in the villages, and his truck plays a little song."),
    N("n4", "The police open the back door. They find vanilla, chocolate and cherry. Nelu gives one to every policeman.",
      "The police open the back door. They find vanilla, chocolate and cherry. Neloo gives one to every policeman."),
    N("n5", "Brussels sends the pictures to Moscow. But the general does not answer. He does not need the bomb. He needs a reason.", gap=0.5),

    CH("ch2", 2, "THE RED PENCIL", "26 JUNE 1940 · REAL HISTORY"),
    N("n6", "This part is real. June 26th, 1940. Ten in the evening, in Moscow. The Soviet foreign minister gives Romania a piece of paper. He wants Bessarabia. Most of it is called Moldova today. And he gives Romania twenty-four hours.",
      "This part is real. June twenty-sixth, nineteen forty. Ten in the evening, in Moscow. The Soviet foreign minister gives Romania a piece of paper. He wants Bessarabia. Most of it is called Moldova today. And he gives Romania twenty-four hours."),
    N("n7", "There is a map, too. The new border is drawn on it, with a red pencil. But the pencil is thick. On the ground, that line is more than ten kilometres wide."),
    N("n8", "Under the line, there is a small town. Herța. The paper does not even name it. But the tanks come anyway, and a Romanian captain dies there.",
      "Under the line, there is a small town. Hertsa. The paper does not even name it. But the tanks come anyway, and a Romanian captain dies there."),
    N("n9", "Romania gives in. On June 28th, the Red Army crosses the river. And Herța never comes back. Today, it is in Ukraine. Some historians say that it was lost because of a pencil.",
      "Romania gives in. On June twenty-eighth, the Red Army crosses the river. And Hertsa never comes back. Today, it is in Ukraine. Some historians say that it was lost because of a pencil.", gap=0.5),

    CH("ch3", 3, "THE SAME DATE", "28 JUNE 2036 · 03:50"),
    N("n10", "Back to the simulation. The twenty-four hours are over. And the calendar says June 28th again. Ninety-six years later, to the day.",
      "Back to the simulation. The twenty-four hours are over. And the calendar says June twenty-eighth again. Ninety-six years later, to the day."),
    N("n11", "At ten to four, missiles hit Chișinău, the capital. At four, big grey planes land in Tiraspol, in the east of the country. Russian soldiers have been there since 1992. Now, there are nine thousand of them.",
      "At ten to four, missiles hit Kishinau, the capital. At four, big grey planes land in Tiraspol, in the east of the country. Russian soldiers have been there since nineteen ninety-two. Now, there are nine thousand of them."),
    N("n12", "At sea, the lights go out on a gas platform off Romania. It is the same sea where this story began, five years ago."),
    N("n13", "Back then, Europe called Washington, and waited for six hours. This time, Washington says: we are very sorry. Our ships are on the other side of the world."),
    N("n14", "So twenty-one countries must decide alone. It takes them forty-seven minutes. Twenty-one say yes."),
    ST("fr1", "FR", "This time, we are not waiting for anybody.", "Cette fois, nous n'attendons personne.", "BRUSSELS · 04:47", "fed", "FR", 0.5),

    CH("ch4", 4, "DRINKING WITH THE ENEMY", "1992 · REAL HISTORY"),
    N("n15", "One more true story, from the same river. 1992. The Soviet Union is gone. The east of Moldova breaks away, and Russian soldiers help it. A small war begins.",
      "One more true story, from the same river. Nineteen ninety-two. The Soviet Union is gone. The east of Moldova breaks away, and Russian soldiers help it. A small war begins."),
    N("n16", "Close to a thousand people die. But there is a strange story about that war. By day, the two sides shoot at each other. And at night, some of them meet, and drink together. They even make a deal. Tomorrow, I will not shoot at you."),
    N("n17", "On July 21st, the guns stop. But the Russian soldiers never leave. And their ammunition is still there, too. In 2026, Moldova counts it. Fourteen thousand tons, next to one small village. Most of it is very old.",
      "On July twenty-first, the guns stop. But the Russian soldiers never leave. And their ammunition is still there, too. In twenty twenty-six, Moldova counts it. Fourteen thousand tons, next to one small village. Most of it is very old.", gap=0.5),

    CH("ch5", 5, "TWENTY-TWO HOURS", "28 JUNE 2036 · 05:00"),
    N("n18", "Five in the morning. The Russians want to cross the river, and be in Chișinău by lunch. Between them and the city, there is one European brigade. Four thousand soldiers, from eleven countries.",
      "Five in the morning. The Russians want to cross the river, and be in Kishinau by lunch. Between them and the city, there is one European brigade. Four thousand soldiers, from eleven countries."),
    N("n19", "Their colonel is Hanna, from Poland. And she has one problem. An order in eleven languages takes too long. Remember that."),
    N("n20", "But this is not 2031. Six thousand drones take off, from barns and car parks. Before noon, every bridge on the river is gone. No more planes can land. And the Russian ships go back to Crimea.",
      "But this is not twenty thirty-one. Six thousand drones take off, from barns and car parks. Before noon, every bridge on the river is gone. No more planes can land. And the Russian ships go back to Crimea."),
    N("n21", "Now nine thousand Russians are alone, in a long, thin piece of land. They open the old ammunition. Half of it is older than their fathers. It makes a small click. And then, nothing."),
    N("n22", "At three in the morning, they stop shooting. After twenty-two hours. It is the first war that Europe has ever won alone. In Chișinău, people dance in the streets. And Nelu gives away all of his ice cream.",
      "At three in the morning, they stop shooting. After twenty-two hours. It is the first war that Europe has ever won alone. In Kishinau, people dance in the streets. And Neloo gives away all of his ice cream."),
    N("n23", "Only Hanna does not dance. She is thinking about the general. He has lost, and the whole world has seen it."),
    ST("pl1", "PL", "Now he has only one thing left.", "Teraz została mu tylko jedna rzecz.", "COLONEL HANNA · THE BRIGADE", "pl", "PL", 0.7),

    CH("ch6", 6, "BOX NUMBER FOUR", "29 JUNE 2036 · 22:30"),
    N("n24", "The same evening, in Crimea. A white box is standing between the trees. The soldier next to it is Kostya. He is nineteen. Last week, he guarded eleven of these boxes, on a train in a forest. With a dog."),
    N("n25", "This is number four. He knows it well. There is a little dog on the lid. He drew it himself, with chalk, on a very long night."),
    N("n26", "But tonight, the lid is open. And the box is empty.", gap=0.9),
    N("n27", "At first, he is happy. Then he sees the tracks in the grass. They go from the box, to a missile."),
    N("n28", "Kostya has a radio, and maybe one minute. He knows only one person in Europe. But that person listens to everything."),
    ST("ko1", "KO", "Jānis, it's me. With the dog. Number four is empty.", "Янис, это я. С собакой. Четвёртый пустой.", "KOSTYA · 22:31", "ru", "RU", 0.6),
    N("n29", "In Latvia, Jānis drops his cup. Brussels does not understand. An empty box, isn't that good news? No, says Jānis. A bomb leaves its box for only one reason.",
      "In Latvia, Yahnis drops his cup. Brussels does not understand. An empty box, isn't that good news? No, says Yahnis. A bomb leaves its box for only one reason.", gap=0.6),

    CH("ch7", 7, "WATERMELON", "14 SEPTEMBER 1954 · REAL HISTORY"),
    N("n30", "What can an army do under a nuclear bomb? Somebody has tried it. And this is real. September 1954. The Soviet Union wants to know if soldiers can attack, right after an atomic explosion. So it takes forty-five thousand of its own.",
      "What can an army do under a nuclear bomb? Somebody has tried it. And this is real. September, nineteen fifty-four. The Soviet Union wants to know if soldiers can attack, right after an atomic explosion. So it takes forty-five thousand of its own."),
    N("n31", "At 9:33 in the morning, a plane drops a real bomb. It explodes three hundred and fifty metres above a field in Russia. It is almost three times as strong as the one on Hiroshima.",
      "At nine thirty-three in the morning, a plane drops a real bomb. It explodes three hundred and fifty metres above a field in Russia. It is almost three times as strong as the one on Hiroshima."),
    N("n32", "One soldier remembers a flash that hurt his eyes. Another one remembers a black wall of smoke and dust. And then, the order comes. Forward."),
    N("n33", "Afterwards, one pilot remembers, they took a shower, and ate watermelon. And the soldiers had to sign a paper. Not one word, for twenty-five years."),
    N("n34", "So this is all that an army has learned about nuclear bombs. Do not be there.", gap=0.6),

    CH("ch8", 8, "THE LITTLE SONG", "30 JUNE 2036 · 02:20"),
    N("n35", "Brussels needs almost four hours to believe a boy with a dog. Then a satellite sees it, too. In Crimea, a missile is standing up. And Hanna's brigade is asleep, in a field near Chișinău.",
      "Brussels needs almost four hours to believe a boy with a dog. Then a satellite sees it, too. In Crimea, a missile is standing up. And Hanna's brigade is asleep, in a field near Kishinau."),
    N("n36", "Four thousand people, and not one bunker. Then somebody says: I know a hole. It is Nelu. He brings ice cream there, every summer.",
      "Four thousand people, and not one bunker. Then somebody says: I know a hole. It is Neloo. He brings ice cream there, every summer."),
    N("n37", "And this hole is real. Mileștii Mici. An old limestone mine, with the biggest wine collection in the world. Two hundred kilometres of tunnels, up to eighty-five metres deep. People drive in with their cars. And the streets have names, like Cabernet.",
      "And this hole is real. Mileshti Meech. An old limestone mine, with the biggest wine collection in the world. Two hundred kilometres of tunnels, up to eighty-five metres deep. People drive in with their cars. And the streets have names, like Cabernay."),
    N("n38", "It is four kilometres away. But how do you lead four thousand people through the dark, in eleven languages, without any light? Nelu does the only thing that he can. He turns on the music.",
      "It is four kilometres away. But how do you guide four thousand people through the dark, in eleven languages, without any light? Neloo does the only thing that he can. He turns on the music."),
    ST("ne1", "NE", "Follow the music!", "Veniți după muzică!", "NELU · 02:30", "md", "RO", 0.6),
    N("n39", "They run. Finns, Greeks, Germans, Romanians. Nobody understands the words. Everybody understands the song.", gap=0.6),

    CH("ch9", 9, "03:12", "30 JUNE 2036"),
    N("n40", "Three in the morning. Three thousand people are in the tunnel, running down Cabernet Street. But the last company is still in the field. Somebody has to stay at the radar. And Hanna stays with them.",
      "Three in the morning. Three thousand people are in the tunnel, running down Cabernay Street. But the last company is still in the field. Somebody has to stay at the radar. And Hanna stays with them."),
    N("n41", "Nelu looks at his truck. It has room for eleven. And he turns around.",
      "Neloo looks at his truck. It has room for eleven. And he turns around."),
    N("n42", "At the door, they can hear the song. It gets smaller. And smaller. Then, very slowly, it gets bigger again."),
    N("n43", "At eleven minutes past three, the song stops.", gap=1.3),
    N("n44", "Three twelve.", gap=4.2),
    N("n45", "Three hundred kilometres away, Mihai is sitting in his crane, in the port of Constanța. In the north, the night turns white. He does not have to ask. He has seen this before.",
      "Three hundred kilometres away, Mihai is sitting in his crane, in the port of Constanta. In the north, the night turns white. He does not have to ask. He has seen this before."),
    TV("tv1a", "RI", "Europe has blown up our stolen bomb.", "Европа взорвала нашу украденную бомбу.", 1, "МОСКВА ЛАЙВ", "RU", "ЕВРОПА ВЗОРВАЛА НАШУ БОМБУ"),
    TV("tv1b", "RO", "The same hour as in 2031.", "Aceeași oră ca în două mii treizeci și unu.", 1, "ȘTIRI LIVE", "RO", "ACEEAȘI ORĂ CA ÎN 2031"),
    TV("tv1c", "DE", "Who will answer now?", "Wer antwortet jetzt?", 1, "TAG 24", "DE", "WER ANTWORTET JETZT?"),
    TV("tv1d", "EN1", "A nuclear bomb has exploded in Moldova.", "A nuclear bomb has exploded in Moldova.", 1, "WORLD NOW", "EN", "NUCLEAR EXPLOSION IN MOLDOVA", 0.4),
    N("n46", "That is what the general says on television. On the phone, he says something else."),
    ST("ru2", "RU2", "Six hours. Leave Moldova. I have ten more.", "Шесть часов. Уходите из Молдавии. У меня есть ещё десять.", "THE GENERAL · ON THE PHONE", "ru", "RU", 0.6),

    CH("ch10", 10, "SIX HOURS", "30 JUNE 2036 · 04:00"),
    N("n47", "At four, they open the door of the cellar. Everything outside is grey. The field is not there any more. And then, very slowly, and out of tune, they hear a song."),
    N("n48", "The truck is lying in a ditch. Under it, there are Nelu, and eleven soldiers. All of them are alive. The twelfth is missing. Hanna gave her place to the cook.",
      "The truck is lying in a ditch. Under it, there are Neloo, and eleven soldiers. All of them are alive. The twelfth is missing. Hanna gave her place to the cook.", gap=0.7),
    N("n49", "Three thousand one hundred and twenty-nine people have lived, because of a song. Eight hundred and seventy-one have not."),
    N("n50", "Five years ago, it was the same hour, and the same sea. Then, an American president had six hours, and he decided for Europe. Now, there are three keys in Luxembourg. And nobody else to call."),
    N("n51", "Rūta looks at the clock. In 2031, a general asked a question that nobody could answer. If we fire, do they fire again? Now, it is her question.",
      "Roota looks at the clock. In twenty thirty-one, a general asked a question that nobody could answer. If we fire, do they fire again? Now, it is her question."),
    N("n52", "And in Constanța, every ship wants to leave. Nobody looks at the papers any more. At five in the morning, Mihai puts one last truck on the last ship. It is white. With an ice cream on the side.",
      "And in Constanta, every ship wants to leave. Nobody looks at the papers any more. At five in the morning, Mihai puts one last truck on the last ship. It is white. With an ice cream on the side.", gap=1.0),
    N("n53", "Who needs ice cream in a war, he thinks. But the ship is already gone.", gap=0.7),
    N("n54", "So, what should Europe do? Comment one number. One: one bomb, on one Russian base. Two: everything, but not the bomb. Three: leave Moldova.", gap=0.6),
    N("end", "Next: episode 18. The European Answer.", "Next: episode eighteen. The European Answer.", 1.6),
]
