# EUROPA 2031 · Episode 18 · THE EUROPEAN ANSWER
# Fictional simulation, told live in present tense. Season 4, third episode. Continues from E17 (30 June 2036, 03:12: a small Russian nuclear bomb over a European brigade in Moldova; the answer is due at 09:12).
# Narrator: Chatterbox Turbo (MIT), timbre taken from the pilot's synthetic voice. Others: Kokoro / Piper.
# Semyon, the commander, Femke, Jānis, Lena, Rūta, Mihai, Nelu, the minister and the general of 2036 are invented; nobody here is a real person.
VOICES = {
    "N":     ("chatterbox", "narr", None, 1.0),
    "EN1":   ("kokoro", "af_bella", "en-us", 1.08),    # WORLD NOW anchor
    "US":    ("kokoro", "am_michael", "en-us", 1.0),   # Washington (fictional)
    "MD":    ("piper", "ro_RO-mihai-medium", None, 0.95),   # the minister of Moldova (fictional; pitched up in make_voice.py)
    "NE":    ("piper", "ro_RO-mihai-medium", None, 0.92),   # Nelu, 63 (fictional; pitched down in make_voice.py)
    "RO":    ("piper", "ro_RO-mihai-medium", None, 1.0),    # Mihai / Romanian television
    "FR":    ("piper", "fr_FR-tom-medium", None, 0.95),     # Brussels (fictional)
    "CN":    ("piper", "zh_CN-huayan-medium", None, 0.95),  # Beijing (fictional; pitched down in make_voice.py)
    "SE":    ("piper", "ru_RU-ruslan-medium", None, 1.0),   # Semyon, 58, weatherman (fictional)
    "KM":    ("piper", "ru_RU-dmitri-medium", None, 0.95),  # the commander of the base (fictional)
    "RI":    ("piper", "ru_RU-irina-medium", None, 1.10),   # television, Moscow (fictional)
    "NL":    ("piper", "nl_BE-nathalie-medium", None, 1.05),  # Femke, 51, port of Rotterdam (fictional)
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
    ST("open", "SE", "Bears! Three little ones! With their mother!", "Медвежата! Трое! С мамой!", "SEMYON · ON THE LOUDSPEAKER", "ru", "RU", 0.5),
    N("c0a", "June 30th, 2036. A Russian military base, near the North Pole. A hundred and forty-eight soldiers jump on their snowmobiles. They want to see three little bears.",
      "June thirtieth, twenty thirty-six. A Russian military base, near the North Pole. A hundred and forty-eight soldiers jump on their snowmobiles. They want to see three little bears."),
    N("c0b", "There is only one problem. There are no bears. In forty minutes, a European nuclear bomb will fall on this base. And the man with the microphone is the only one who knows it."),
    N("c0d", "This is a simulation. None of it has happened. Yet.", gap=0.4),
    ("title", None, "card", "EUROPA 2031", None, None, dict(kind="title"), 3.2),

    CH("ch1", 1, "TEN AGAINST TEN", "30 JUNE 2036 · 05:30"),
    N("n1", "Three hours earlier. The general in Moscow has exploded a nuclear bomb over Moldova. He says that he has ten more. Europe has to leave Moldova before 9:12.",
      "Three hours earlier. The general in Moscow has exploded a nuclear bomb over Moldova. He says that he has ten more. Europe has to leave Moldova before nine twelve."),
    N("n2", "Twenty-one countries vote. Should Europe answer with a bomb? Ten say yes. Ten say no. And one country is still silent. Moldova.", gap=0.4),
    N("n3", "Its minister is on the screen. There is ash on his jacket. Tonight, eight hundred and seventy-one people have died in his country. Everybody thinks that they know what he will say."),
    ST("md1", "MD", "Yes. One bomb. But nobody dies. Not one.", "Da. O bombă. Dar nu moare nimeni. Niciun om.", "THE MINISTER OF MOLDOVA · 05:41", "md", "RO", 0.6),
    N("n4", "A nuclear bomb that kills nobody? One officer starts to laugh. Then he sees that nobody else is laughing. So they open the map, and they look for the loneliest military base in Russia."),
    N("n5", "And it is real. Franz Josef Land. A thousand kilometres from the North Pole. A base for a hundred and fifty soldiers, painted white, blue and red. Big bombers can land there. And there is no town, no village, and not one tree.",
      "And it is real. Franz Yosef Land. A thousand kilometres from the North Pole. A base for a hundred and fifty soldiers, painted white, blue and red. Big bombers can land there. And there is no town, no village, and not one tree.", gap=0.5),

    CH("ch2", 2, "THE COOK AND THE BEAR", "1944 · REAL HISTORY"),
    N("n6", "This part is real, too. The same island, in the Second World War. Germany builds a secret weather station there. About ten men live in it. Its code name is Treasure Hunter."),
    N("n7", "In May 1944, they shoot a polar bear. The cook is very happy. He makes steak tartare. That is raw meat. Everybody eats it. Only one man says no. He is a vegetarian.",
      "In May nineteen forty-four, they shoot a polar bear. The cook is very happy. He makes steak tartar. That is raw meat. Everybody eats it. Only one man says no. He is a vegetarian."),
    N("n8", "There are worms in the meat. A few weeks later, everybody is very ill. Only the vegetarian is fine. In July, a big plane comes to save them, and it breaks its wheels on the island. They repair it, and it takes everybody home."),
    N("n9", "So this island has seen it before. A whole military base, empty. Because of one bear. Remember that.", gap=0.5),

    CH("ch3", 3, "ONE MOVE A DAY", "30 JUNE 2036 · 07:00"),
    N("n10", "Back to the simulation. Rūta holds the third key. And she says: before I turn it, somebody has to call them. The officers do not like it. You never call the enemy first. But without her key, there is no bomb.",
      "Back to the simulation. Roota holds the third key. And she says: before I turn it, somebody has to call them. The officers do not like it. You never call the enemy first. But without her key, there is no bomb."),
    N("n11", "And who knows somebody on an island near the North Pole? Jānis does, of course. He is twenty-two, and he listens to everything. For one year, he has been playing chess with that base. By radio. One move a day.",
      "And who knows somebody on an island near the North Pole? Yahnis does, of course. He is twenty-two, and he listens to everything. For one year, he has been playing chess with that base. By radio. One move a day."),
    N("n12", "He does not know the man's name. It is Semyon. He is fifty-eight, and he tells the soldiers what the weather will be. The answer is always: cold."),
    N("n13", "This morning, Jānis does not send a move. He sends one sentence. You have two hours. Take everybody, and go.",
      "This morning, Yahnis does not send a move. He sends one sentence. You have two hours. Take everybody, and go.", gap=0.5),
    ST("se1", "SE", "Is this a joke?", "Это шутка?", "SEMYON · 07:04", "ru", "RU", 0.4),
    N("n14", "Semyon believes him. A man who thinks for a whole day about one move does not make jokes. He runs to the commander. The commander calls Moscow. And Moscow says no."),
    ST("km1", "KM", "Nobody leaves the base. Europe will never do it.", "Базу никто не покидает. Европа никогда этого не сделает.", "THE COMMANDER · ORDER FROM MOSCOW", "ru", "RU", 0.6),

    CH("ch4", 4, "THE SAME WORD", "30 JUNE 2036 · 08:00"),
    N("n15", "At eight, two phones ring in Brussels. At the same time. One is Washington. The other one is Beijing. They have not agreed about anything for years. This morning, they say the same word. Stop."),
    ST("cn1", "CN", "The first bomb is a crime. The second bomb is a war.", "第一颗炸弹是罪行。第二颗炸弹是战争。", "BEIJING · 08:01", "cn", "ZH", 0.3),
    ST("us1", "US", "If you fire, you are alone.", "If you fire, you are alone.", "WASHINGTON · 08:02", "us", "EN", 0.4),
    ST("fr1", "FR", "We have been alone since Saturday.", "Nous sommes seuls depuis samedi.", "BRUSSELS · 08:02", "fed", "FR", 0.6),

    CH("ch5", 5, "THE GAME", "JUNE 1983 · REAL HISTORY"),
    N("n16", "Can a small nuclear bomb stay small? There was a game about that. And it is real. June 1983, in Washington. The Cold War. Hundreds of people play a secret war game. Its name is Proud Prophet.",
      "Can a small nuclear bomb stay small? There was a game about that. And it is real. June, nineteen eighty-three, in Washington. The Cold War. Hundreds of people play a secret war game. Its name is Proud Prophet."),
    N("n17", "In the game, the West is losing. So it fires a few very small nuclear shells. It is only a message. It means: please stop, before this gets worse."),
    N("n18", "But the other team does not read it like a message. It reads it like an attack. It fires back. Then the next bomb is bigger. And the next one. Nobody finds the moment to stop."),
    N("n19", "At the end of the game, half a billion people are dead. On paper. The report stays secret for twenty-nine years. Rūta has read it. Twice.",
      "At the end of the game, half a billion people are dead. On paper. The report stays secret for twenty-nine years. Roota has read it. Twice.", gap=0.6),

    CH("ch6", 6, "THREE LITTLE BEARS", "30 JUNE 2036 · 08:30"),
    N("n20", "Half past eight. How do you empty a base, if nobody is allowed to leave? Semyon looks out of the window. White. For three hundred days a year, nothing happens here."),
    N("n21", "And then he remembers that old story, about the bear. He takes the microphone. He has never told a lie on the radio. Not even about the weather."),
    ST("se2", "SE", "Bears! Three little ones! With their mother! At the old station!", "Медвежата! Трое! С мамой! У старой станции!", "SEMYON · 08:32", "ru", "RU", 0.4),
    N("n22", "The old German station is eight kilometres away. In four minutes, the base is empty. One soldier brings a camera. One brings a sausage. The cook forgets the soup."),
    N("n23", "In Luxembourg, they see it from space. Small dots, on white snow. Lena counts them. A hundred and forty-eight. But a hundred and fifty people live there."),
    N("n24", "One is the commander. He has an order, so he sits at his desk. The other one is Semyon. He does not talk about the bomb any more. He says: your soldiers are out there, alone, with a bear. Is that also an order?", gap=0.4),
    N("n25", "At eight fifty, Lena sees a door. And two more dots. A hundred and fifty.", gap=0.5),
    N("n26", "She turns her key. The judge turns his. And Rūta looks at the clock. If she does nothing, the general has won. If she turns it, the game begins. Eight fifty-two. She turns it.",
      "She turns her key. The judge turns his. And Roota looks at the clock. If she does nothing, the general has won. If she turns it, the game begins. Eight fifty-two. She turns it.", gap=2.9),

    CH("ch7", 7, "09:12", "30 JUNE 2036 · FRANZ JOSEF LAND"),
    N("n27", "A hundred and fifty people are standing in the snow, next to an old German station. They look left. They look right. There are no bears."),
    ST("km2", "KM", "Semyon. Where are the bears?", "Семён. Где медведи?", "THE COMMANDER · 09:10", "ru", "RU", 0.4),
    N("n28", "Semyon looks at his watch. He has nothing left to say. And then, one soldier whispers: there."),
    N("n29", "On the ice, there is a mother. And behind her, one, two, three little bears.", gap=0.5),
    N("n30", "All of them turn around, to look. A hundred and fifty people, with their backs to the base.", gap=1.0),
    N("n31", "Nine twelve.", gap=4.0),
    N("n32", "Nobody dies. Not one. The base is gone, and so is the runway. The bears are running over the ice. And a hundred and fifty people understand who called them this morning. And who did not."),
    N("n33", "In Latvia, Jānis sits in front of his radio. One hour. Two hours. Nothing. Then, very far away, somebody sends a chess move.",
      "In Latvia, Yahnis sits in front of his radio. One hour. Two hours. Nothing. Then, very far away, somebody sends a chess move."),
    ST("se3", "SE", "Knight to f6. Your move.", "Конь эф шесть. Твой ход.", "SEMYON · 11:47", "ru", "RU", 0.7),

    CH("ch8", 8, "NINE QUIET DAYS", "30 JUNE – 9 JULY 2036"),
    N("n34", "And the general? He does not fire. Not that day, and not the next day. How can he tell his army that Europe is a monster? A hundred and fifty of his soldiers have a video. It has bears in it."),
    N("n35", "On the fourth day, he says that he wants to talk. In Paris, people sit in the sun again. Maybe the game has a different ending. Only Rūta still sleeps next to the phone.",
      "On the fourth day, he says that he wants to talk. In Paris, people sit in the sun again. Maybe the game has a different ending. Only Roota still sleeps next to the phone."),
    N("n36", "Nine days after the bomb, Mihai is having breakfast in Constanța. Nelu is on television, the man with the ice cream truck. He gets a medal. And somebody asks him about his second truck.",
      "Nine days after the bomb, Mihai is having breakfast in Constanta. Neloo is on television, the man with the ice cream truck. He gets a medal. And somebody asks him about his second truck.", gap=0.4),
    ST("ne1", "NE", "What second truck? I only have this one.", "Care a doua mașină? Eu am numai una.", "NELU · 9 JULY 2036", "md", "RO", 0.6),
    N("n37", "Mihai stops eating. Nine days ago, he put a white truck on the last ship. With an ice cream on the side. He thought that it was Nelu's.",
      "Mihai stops eating. Nine days ago, he put a white truck on the last ship. With an ice cream on the side. He thought that it was Neloo's."),
    N("n38", "So he looks for the ship. It has sailed around half of Europe. And it came in this morning, at six.", gap=0.7),

    CH("ch9", 9, "A LETTER ABOUT A BOAT", "2 AUGUST 1939 · REAL HISTORY"),
    N("n39", "There is a letter about this. And it is real. August 2nd, 1939. A small house near the sea, not far from New York. A man on holiday writes to the American president. His name is Albert Einstein.",
      "There is a letter about this. And it is real. August second, nineteen thirty-nine. A small house near the sea, not far from New York. A man on holiday writes to the American president. His name is Albert Einstein."),
    N("n40", "He writes about a new kind of bomb. Nobody has ever built one. He thinks that it could be too heavy for a plane. So he imagines something else."),
    N("n41", "One bomb, he writes, carried by boat and exploded in a port, might very well destroy the whole port."),
    N("n42", "So that was the first idea. Before the planes, and before the missiles. A boat, and a port.", gap=0.6),

    CH("ch10", 10, "THE SCALE", "9 JULY 2036 · 07:10 · ROTTERDAM"),
    N("n43", "Rotterdam. The biggest port in Europe. The Netherlands is not in the federation, and it is not in this war. Nobody here is afraid. Then a man from Constanța calls, and he talks about ice cream.",
      "Rotterdam. The biggest port in Europe. The Netherlands is not in the federation, and it is not in this war. Nobody here is afraid. Then a man from Constanta calls, and he talks about ice cream."),
    N("n44", "Femke picks up the phone. She is fifty-one, and she runs the morning shift. She finds the truck in six minutes. The police open the back door. Vanilla, chocolate and cherry.",
      "Femka picks up the phone. She is fifty-one, and she runs the morning shift. She finds the truck in six minutes. The police open the back door. Vanilla, chocolate and cherry."),
    N("n45", "Everybody laughs. One policeman takes a cherry. Femke calls Mihai back. It is only ice cream. But Mihai has been loading ships for forty years. He has one question.",
      "Everybody laughs. One policeman takes a cherry. Femka calls Mihai back. It is only ice cream. But Mihai has been loading ships for forty years. He has one question."),
    ST("ro1", "RO", "How heavy is it?", "Cât cântărește?", "MIHAI · ON THE PHONE", "ro", "RO", 0.5),
    N("n46", "They push the truck onto the scale. The papers say: two thousand kilos. The scale says: two thousand, four hundred and ten.", gap=0.6),
    N("n47", "Behind the ice cream, there is a wall. And behind the wall, something is humming.", gap=0.5),
    ST("nl1", "NL", "Everybody out! Now!", "Iedereen weg! Nu!", "FEMKE · 07:31", "nl", "NL", 0.4),
    N("n48", "All the sirens of the port go on. People run, and drive, and jump on boats. Femke does not put the phone down. She counts the people who leave, out loud. Mihai counts with her.",
      "All the sirens of the port go on. People run, and drive, and jump on boats. Femka does not put the phone down. She counts the people who leave, out loud. Mihai counts with her."),
    N("n49", "At two thousand and six, he is counting alone.", gap=3.6),
    TV("tv1a", "EN1", "A nuclear bomb has destroyed the port of Rotterdam.", "A nuclear bomb has destroyed the port of Rotterdam.", 1, "WORLD NOW", "EN", "NUCLEAR EXPLOSION IN ROTTERDAM"),
    TV("tv1b", "RI", "It was not us.", "Это были не мы.", 1, "МОСКВА ЛАЙВ", "RU", "ЭТО БЫЛИ НЕ МЫ"),
    TV("tv1c", "DE", "Nobody says: it was us.", "Niemand sagt: Wir waren es.", 1, "TAG 24", "DE", "NIEMAND WAR ES"),
    TV("tv1d", "RO", "The truck came from Constanța.", "Camionul a plecat din Constanța.", 1, "ȘTIRI LIVE", "RO", "CAMIONUL A PLECAT DIN CONSTANȚA", 0.4),
    N("n50", "The bomb was next to the sea. The city is almost forty kilometres away, and that saves it. But the port is gone. And four thousand people with it."),
    N("n51", "The general says that it was not him. For the first time, maybe he is telling the truth. And nobody else says a word."),
    N("n52", "But there is one more thing. The Netherlands said no to the federation. It never said no to NATO. And an attack on one is an attack on all. In Washington, a phone is ringing.", gap=0.7),
    N("n53", "So, what should America do? Comment one number. One: fight. Two: talk. Three: do not pick up the phone.", gap=0.6),
    N("end", "Next: episode 19. The Ladder.", "Next: episode nineteen. The Ladder.", 1.6),
]
