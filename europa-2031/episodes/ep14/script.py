# EUROPA 2031 · Episode 14 · THE FIRST EXIT
# Fictional simulation, told live in present tense. Season 3, fourth episode. Continues from E13 (January 2036: seven of the twenty-one members voted against the nuclear answer).
# Narrator: Chatterbox Turbo (MIT), timbre taken from the pilot's synthetic voice. Others: Kokoro / Piper.
# Eszter (bicycle courier, Budapest) comes back from E9, Lena from E10–E13. The Hungarian government of 2036, its prime minister and all events after 2026 are invented.
VOICES = {
    "N":     ("chatterbox", "narr", None, 1.0),
    "EN1":   ("kokoro", "af_bella", "en-us", 1.08),    # WORLD NOW anchor
    "HU1":   ("piper", "hu_HU-imre-medium", None, 0.95),   # prime minister (fictional)
    "HU2":   ("piper", "hu_HU-anna-medium", None, 1.0),    # Eszter (fictional)
    "HU3":   ("piper", "hu_HU-berta-medium", None, 1.0),   # Hungarian anchor (fictional)
    "GM":    ("piper", "hu_HU-berta-medium", None, 0.86),  # grandmother, 87 (fictional; pitched down in make_voice.py)
    "LE":    ("piper", "de_DE-kerstin-low", None, 0.95),   # Lena (fictional)
    "RO":    ("piper", "ro_RO-mihai-medium", None, 1.0),
    "PL":    ("piper", "pl_PL-gosia-medium", None, 1.0),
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
    RA("open", "HU3", "It is over. We are leaving.", "Vége. Kilépünk.", "BUDAPEST MA · 23:41", "HU", 0.4),
    N("c0a", "June 15th, 2036. Just before midnight. Hungary is leaving Europe, by three thousand four hundred and twelve votes.",
      "June fifteenth, twenty thirty-six. Just before midnight. Hungary is leaving Europe, by three thousand, four hundred and twelve votes."),
    N("c0b", "On a dark staircase in Budapest, a bicycle courier opens an envelope. She has carried thousands of them since April. And she has just understood what was inside."),
    N("c0d", "This is a simulation. None of it has happened. Yet.", gap=0.4),
    ("title", None, "card", "EUROPA 2031", None, None, dict(kind="title"), 3.2),

    CH("ch1", 1, "ONE OF THE SEVEN", "28 JANUARY 2036 · BUDAPEST"),
    N("n1", "Five months earlier. Europe has just answered a nuclear torpedo with a nuclear bomb. Twenty-one countries voted. Seven said no. Hungary was one of them."),
    N("n2", "In Budapest, every school gets iodine pills. Eszter delivers four hundred boxes in one day. You may remember her. Three years ago, she was the last person in the line, and her vote helped to make Europe a country.",
      "In Budapest, every school gets iodine pills. Ester delivers four hundred boxes in one day. You may remember her. Three years ago, she was the last person in the line, and her vote helped to make Europe a country."),
    N("n3", "The prime minister of Hungary never shouts. He goes on television, and puts one pill on the table."),
    ST("hu1", "HU1", "This is not our war.", "Ez nem a mi háborúnk.", "PRIME MINISTER · BUDAPEST", "hu", "HU"),
    N("n4", "Then he opens the constitution of Europe, at Article 40. One more vote, two years of waiting, and a country is out. The vote will be on June 15th.",
      "Then he opens the constitution of Europe, at Article forty. One more vote, two years of waiting, and a country is out. The vote will be on June fifteenth."),
    N("n5", "It is the first time that anybody tries this door. So nobody knows if it really opens.", gap=0.5),

    CH("ch2", 2, "A LETTER TO THE KING", "1933 – 1935 · REAL HISTORY"),
    N("n6", "This part is real. April 8th, 1933. Western Australia votes about leaving Australia. It is not even close. Two out of three say: we go.",
      "This part is real. April eighth, nineteen thirty-three. Western Australia votes about leaving Australia. It is not even close. Two out of three say: we go."),
    N("n7", "So they send a petition to London, to the king and to the parliament. And with it, a book of almost five hundred pages."),
    N("n8", "London thinks about it for months. And in 1935, it gives a very British answer. By law, we could do it. But we will not, unless the whole of Australia asks us.",
      "London thinks about it for months. And in nineteen thirty-five, it gives a very British answer. By law, we could do it. But we will not, unless the whole of Australia asks us."),
    N("n9", "Western Australia is still in Australia. So keep this in mind. Winning a vote is the easy part. Somebody still has to open the door.", gap=0.5),

    CH("ch3", 3, "FOUR BOMBS", "FEBRUARY 2036 · AN AIR BASE IN HUNGARY"),
    N("n10", "Back to the simulation. There is something that the people who wrote the constitution forgot. Four of Europe's nuclear bombs are in Hungary. In a bunker, at an air base, one hour from Budapest."),
    N("n11", "If Hungary leaves, whose are they? The federation says: ours. Budapest says: they are in our ground."),
    N("n12", "This has happened before, and it is real. When the Soviet Union fell apart, Ukraine had about nineteen hundred strategic warheads. The third largest arsenal in the world."),
    N("n13", "In December 1994, Ukraine gave them up. In return, America, Britain and Russia signed a promise to respect its borders. The last train with warheads reached Russia in June 1996.",
      "In December, nineteen ninety-four, Ukraine gave them up. In return, America, Britain and Russia signed a promise to respect its borders. The last train with warheads reached Russia in June, nineteen ninety-six."),
    N("n14", "You know what happened to that promise. And do you know where they signed it? In Budapest."),
    N("n15", "So the prime minister does not say that he wants the bombs. He only says that he has counted them.", gap=0.5),

    CH("ch4", 4, "FORTY ENVELOPES", "APRIL 2036 · BUDAPEST"),
    N("n16", "In April, Eszter gets a new customer. He pays double, and he only writes messages. She never sees his face.",
      "In April, Ester gets a new customer. He pays double, and he only writes messages. She never sees his face."),
    N("n17", "Every evening, there are forty envelopes. White, closed, and all with the same weight. Concert tickets, he writes. She does not ask. She has rent to pay."),
    N("n18", "People open the door, and take the envelope. Some of them do not look at her. Once, she asks a boy if he likes the band. Which band, he says."),
    N("n19", "At home, her grandmother is going to vote for leaving. Her vote is not for sale. She is eighty-seven. She was seven, when the Soviet tanks came into her street. That was 1956, and that was real.",
      "At home, her grandmother is going to vote for leaving. Her vote is not for sale. She is eighty-seven. She was seven, when the Soviet tanks came into her street. That was nineteen fifty-six, and that was real."),
    ST("gm1", "GM", "When elephants fight, I want to be small.", "Ha az elefántok verekszenek, én kicsi akarok lenni.", "GRANDMOTHER · 87", "hu", "HU"),
    N("n20", "Eszter is going to vote for staying. They argue about it every evening. And then, they wash the dishes together.",
      "Ester is going to vote for staying. They argue about it every evening. And then, they wash the dishes together.", 0.5),

    CH("ch5", 5, "WHERE DO I GET MY MONEY?", "20 OCTOBER 2024 · REAL EVENTS"),
    N("n21", "How do you buy a vote? This is real, too. October 2024. Moldova votes about its road to the European Union.",
      "How do you buy a vote? This is real, too. October, twenty twenty-four. Moldova votes about its road to the European Union."),
    N("n22", "The police say that thirty-nine million dollars came from a Russian bank in two months, for about one hundred and thirty-eight thousand people. On an app. Or in cash, brought by a courier."),
    N("n23", "At one polling station, a BBC producer hears a woman who has just voted. She is asking where she will get her money."),
    N("n24", "That night, no is ahead for hours. Then the votes from abroad come in, and yes wins. Fifty point three five percent. A difference of about eleven thousand votes."),
    N("n25", "Moscow denies everything, and asks for proof. In March 2026, a court in Moldova gives a woman a fine of almost two thousand euros. For buying one vote.",
      "Moscow denies everything, and asks for proof. In March, twenty twenty-six, a court in Moldova gives a woman a fine of almost two thousand euros. For buying one vote."),
    N("n26", "Now imagine the same night, in another country. And this time, it goes the other way.", gap=0.5),

    CH("ch6", 6, "DO NOT STOP", "11 JUNE 2036 · 01:40"),
    N("n27", "Back to the simulation. Four days before the vote. In the middle of the night, twelve trucks leave the air base. Europe is taking its bombs home."),
    N("n28", "In the first truck sits Major Lena Vogt. Her order has three words. Do not stop."),
    N("n29", "It is a secret. For eleven minutes. Then every phone in Hungary gets the same message, with a map. They are stealing our bombs."),
    N("n30", "At the bridge over the Danube, there are nine thousand people. In pyjamas, with candles and dogs. And the trucks stop."),
    N("n31", "In the first row, with her bicycle, stands Eszter. She wants the bombs to go. She is only angry that nobody told her.",
      "In the first row, with her bicycle, stands Ester. She wants the bombs to go. She is only angry that nobody told her."),
    ST("es1", "HU2", "What is in the truck?", "Mi van a kocsiban?", "ESZTER · 02:31", "hu", "HU", 0.5),
    N("n32", "Lena is not allowed to answer. For forty minutes, nothing moves. A baby is crying. A young soldier has his finger on his rifle, and the whole world is watching, live."),
    N("n33", "Then Lena does something that is not in the order. She climbs down, and opens the first truck.", gap=0.9),
    ST("le1", "LE", "Nothing. They are all empty.", "Nichts. Sie sind alle leer.", "MAJOR LENA VOGT · 03:11", "de", "DE", 0.5),
    N("n34", "The bombs left on Monday, in the van of a bakery. So they lied to us, says Eszter. It is quiet on the bridge. And by breakfast, leave has gained four points.",
      "The bombs left on Monday, in the van of a bakery. So they lied to us, says Ester. It is quiet on the bridge. And by breakfast, leave has gained four points.", 0.5),

    CH("ch7", 7, "WHAT IS A CLEAR MAJORITY?", "30 OCTOBER 1995 · REAL HISTORY"),
    N("n35", "One last true story. October 30th, 1995. Quebec votes about leaving Canada. More than ninety-three percent of the voters come.",
      "One last true story. October thirtieth, nineteen ninety-five. Quebec votes about leaving Canada. More than ninety-three percent of the voters come."),
    N("n36", "First, yes is ahead. Then no. Then yes again. In the end, Canada stays together, by fifty-four thousand votes. Out of four point seven million."),
    N("n37", "But eighty-six thousand ballots were rejected. In one district, more than one in ten. An inquiry finds mistakes, but no big plot. Some people still do not believe it."),
    N("n38", "Later, Canada makes a law. If you want to break up a country, you need a clear question, and a clear majority. How much is clear? The law does not say."),
    N("n39", "And in October 2026, Alberta votes too. Start to leave Canada, or stay? Seventy-five percent say: stay. That is clear.",
      "And in October, twenty twenty-six, Alberta votes too. Start to leave Canada, or stay? Seventy-five percent say: stay. That is clear.", 0.5),

    CH("ch8", 8, "THE LAST VILLAGE", "15 JUNE 2036 · BUDAPEST"),
    N("n40", "Back to the simulation. Sunday, June 15th. Thirty-four degrees. Almost eighty percent of Hungary comes to vote.",
      "Back to the simulation. Sunday, June fifteenth. Thirty-four degrees. Almost eighty percent of Hungary comes to vote."),
    N("n41", "Eszter brings her grandmother on the cargo bike. One votes to leave. The other one votes to stay. Then they share an ice cream.",
      "Ester brings her grandmother on the cargo bike. One votes to leave. The other one votes to stay. Then they share an ice cream."),
    N("n42", "Nine in the evening. Leave has fifty-three percent. At ten, fifty-two. Then the big cities come in. At eleven, it is fifty, and fifty."),
    N("n43", "At eleven forty-one, the last village. Leave wins. Fifty point zero three percent. Three thousand four hundred and twelve votes.",
      "At eleven forty-one, the last village. Leave wins. Fifty point zero three percent. Three thousand, four hundred and twelve votes."),
    TV("tv1a", "HU3", "We are leaving.", "Kilépünk.", 1, "BUDAPEST MA", "HU", "KILÉPÜNK"),
    TV("tv1b", "PL", "The first country is leaving.", "Odchodzi pierwszy kraj.", 1, "POLSKA INFO", "PL", "ODCHODZI PIERWSZY KRAJ"),
    TV("tv1c", "RO", "Hungary leaves the federation.", "Ungaria iese din federație.", 1, "ȘTIRI LIVE", "RO", "UNGARIA IESE DIN FEDERAȚIE"),
    TV("tv1d", "EN1", "Who is next?", "Who is next?", 1, "WORLD NOW", "EN", "WHO IS NEXT?", 0.4),
    N("n44", "On one side of the river, people dance. On the other side, they sit down on the ground. And Eszter goes home.",
      "On one side of the river, people dance. On the other side, they sit down on the ground. And Ester goes home.", 0.5),

    CH("ch9", 9, "CONCERT TICKETS", "15 JUNE 2036 · 23:58"),
    N("n45", "There is one envelope left in her bag. In May, a door stayed closed. She sits down on the stairs. And for the first time, she opens one."),
    N("n46", "It is not a ticket. It is one hundred thousand forints, and a small card. On the card, there is one word. Leave."),
    N("n47", "She counts. Forty envelopes a night, for ten weeks. Two thousand eight hundred. And she is not the only courier in Hungary."),
    N("n48", "If she talks, she takes the vote away from her own grandmother. If she is silent, a stolen vote takes her country out of Europe. She thinks that this is her choice."),
    N("n49", "It is not. At midnight, every newspaper in Europe gets the same photographs. Eszter, at a door. Eszter, at another door. Thousands of them. Every envelope, every face.",
      "It is not. At midnight, every newspaper in Europe gets the same photographs. Ester, at a door. Ester, at another door. Thousands of them. Every envelope, every face."),
    N("n50", "They were sent by the man who paid her. He wanted to be found. Moscow never needed Hungary to leave. It did not buy the result. It bought the doubt. And doubt is much cheaper."),
    ST("ru1", "RU2", "It was not us. Count again.", "Это не мы. Пересчитайте.", "MOSCOW · 00:30", "ru", "RU", 0.5),

    CH("ch10", 10, "TWO SIDES OF A RIVER", "22 JUNE 2036 · BUDAPEST"),
    N("n51", "One week later. In Luxembourg, the federal court stops the exit. In Budapest, the prime minister reads the letter, and folds it into a paper boat. We have voted, he says. We are out."),
    N("n52", "Now one country has two truths. In Buda, on the hill, they wave the flag of Europe. In Pest, in front of the parliament, the flag of Hungary. Two hundred thousand people on each side. And one bridge."),
    N("n53", "Eszter stands in the middle. For one side, she is a thief. For the other side, she is a witness. Both of them shout her name. Then, very slowly, her grandmother walks onto the bridge.",
      "Ester stands in the middle. For one side, she is a thief. For the other side, she is a witness. Both of them shout her name. Then, very slowly, her grandmother walks onto the bridge."),
    ST("gm2", "GM", "I voted for free. Come home and eat.", "Én ingyen szavaztam. Gyere haza enni.", "GRANDMOTHER · 87", "hu", "HU", 0.7),
    N("n54", "And that same night, Moscow stops writing. No messages. No statements. The evening news does not start. On every channel in Russia, there is a ballet. White swans.", gap=0.6),
    N("n55", "Older Russians put down their forks. They have seen this before, and that was real. In 1982. In 1984. In 1985. Each time, the man in the Kremlin was dead.",
      "Older Russians put down their forks. They have seen this before, and that was real. In nineteen eighty-two. In nineteen eighty-four. In nineteen eighty-five. Each time, the man in the Kremlin was dead.", 0.6),
    N("n56", "So, is Hungary out? Comment one number. One: yes, a vote is a vote. Two: no, it was bought. Three: vote again.", gap=0.6),
    N("end", "Next: episode 15. The Kremlin Clock.", "Next: episode fifteen. The Kremlin Clock.", 1.6),
]
