# EUROPA 2031 · Episode 9 · THE NIGHT OF THE REFERENDUMS
# Fictional simulation, told live in present tense. Continues from E8 (May 2032: Claire wins; 27 fake voices are being prepared).
# Narrator: Chatterbox Turbo (MIT), timbre taken from the pilot's synthetic voice. Others: Kokoro / Piper.
VOICES = {
    "N":     ("chatterbox", "narr", None, 1.0),
    "EN1":   ("kokoro", "af_bella", "en-us", 1.08),    # WORLD NOW anchor
    "CL":    ("kokoro", "ff_siwis", "fr-fr", 1.0),     # Claire, president of France (fictional)
    "LT":    ("piper", "lt_LT-ingute-medium", None, 1.0),
    "RO":    ("piper", "ro_RO-mihai-medium", None, 0.95),
    "PL":    ("piper", "pl_PL-gosia-medium", None, 0.95),
    "DE":    ("piper", "de_DE-thorsten-medium", None, 0.95),
    "IT":    ("piper", "it_IT-paola-medium", None, 1.0),
    "NL":    ("piper", "nl_NL-mls-medium#0", None, 1.0),
    "HU1":   ("piper", "hu_HU-imre-medium", None, 1.0),    # polling station, Budapest
    "HU2":   ("piper", "hu_HU-anna-medium", None, 1.0),    # Eszter, the last voter (fictional)
    "HU3":   ("piper", "hu_HU-berta-medium", None, 1.0),   # Hungarian anchor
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
    RA("open", "HU1", "People are still in line. We cannot close.", "Még állnak a sorban. Nem zárhatunk be.",
       "POLLING STATION · BUDAPEST", "HU", 0.4),
    N("c0a", "March 27th, 2033. Nineteen minutes to midnight. Twenty-six countries have answered. One has not.",
      "March twenty-seventh, twenty thirty-three. Nineteen minutes to midnight. Twenty-six countries have answered. One has not."),
    N("c0b", "Europe needs twenty yes votes to become one country. It has nineteen. The last one depends on a queue, outside a school in Budapest."),
    N("c0d", "This is a simulation. None of it has happened. Yet.", gap=0.4),
    ("title", None, "card", "EUROPA 2031", None, None, dict(kind="title"), 3.2),

    CH("ch1", 1, "THE PRISON ISLAND", "JUNE 1941 · REAL HISTORY"),
    N("n1", "The idea is ninety-two years old, and it starts in a prison. This part is real."),
    N("n2", "June 1941. Nazi Germany holds most of the continent. On Ventotene, a small Italian island, Mussolini keeps his enemies locked away.",
      "June, nineteen forty-one. Nazi Germany holds most of the continent. On Vento-tennay, a small Italian island, Mussolini keeps his enemies locked away."),
    N("n3", "Two of them, Altiero Spinelli and Ernesto Rossi, write a plan for the day after the war. Not twenty small countries. One free, united Europe."),
    N("n4", "They write it on cigarette papers, and hide it in a tin box with a false bottom."),
    N("n5", "Ursula Hirschmann is married to another prisoner. She can travel. She smuggles the text to the mainland.",
      "Ursula Hirshman is married to another prisoner. She can travel. She smuggles the text to the mainland."),
    N("n6", "In 1989, Italy even held a vote on it: should Europe's parliament write a constitution? Eighty-eight percent said yes. And then, nothing.",
      "In nineteen eighty-nine, Italy even held a vote on it: should Europe's parliament write a constitution? Eighty-eight percent said yes. And then, nothing.", 0.5),

    CH("ch2", 2, "NINETY NIGHTS", "SEPTEMBER 2032 · VENTOTENE"),
    N("n7", "Back to the simulation. Two hundred delegates take the ferry to the same island. They have ninety nights to write a constitution."),
    N("n8", "The first pages are easy. One army. One budget. One president, elected by everybody on the same day."),
    N("n8b", "Only the first sentence takes a whole week. We, the peoples of Europe, have seen the dark."),
    N("n9", "Page nine is harder. The French bomb stays French, for now. But an attack on one is an attack on all, and this time, it is the law."),
    N("n10", "Then they reach Article 40, and the island stops sleeping. If a country joins, can it ever leave?",
      "Then they reach Article forty, and the island stops sleeping. If a country joins, can it ever leave?"),
    ST("pl1", "PL", "If there is no door, we will not come in.", "Jeśli nie będzie drzwi, nie wejdziemy.", "POLISH DELEGATE", "pl", "PL"),
    ST("de1", "DE", "A house with an open door is not a fortress.", "Ein Haus mit offener Tür ist keine Festung.", "GERMAN DELEGATE", "de", "DE"),
    N("n11", "They argue for eleven nights. The door stays. One more vote, two years of waiting, and a country is out."),
    N("n12", "Remember Article 40. It will come back.", "Remember Article forty. It will come back.", 0.5),

    CH("ch3", 3, "THE RULE OF TWENTY", "JANUARY 2033 · BRUSSELS"),
    N("n13", "A constitution is only paper, until people say yes. And people have said no before."),
    N("n14", "Denmark, 1992. Fifty point seven percent against the Maastricht Treaty. France and the Netherlands, 2005. Both against a European constitution. All real.",
      "Denmark, nineteen ninety-two. Fifty point seven percent against the Maastricht Treaty. France and the Netherlands, two thousand five. Both against a European constitution. All real."),
    N("n15", "So the new rule is simple, and brutal. One day. Twenty-seven referendums. Twenty countries must say yes."),
    N("n16", "With twenty, a new state is born. With nineteen, nothing is born at all."),
    N("n17", "A country that votes no stays in the European Union. It just stays outside the new state."),
    N("n17b", "Every government is betting something. In Paris, Claire promises to resign if she loses."),
    N("n18", "In Moscow, they do the same maths. They do not need to win everywhere. They need eight countries to fail.",
      "In Moscow, they do the same math. They do not need to win everywhere. They need eight countries to fail.", 0.5),

    CH("ch4", 4, "TWENTY-SEVEN VOICES", "24 MARCH 2033 · 06:00"),
    N("n19", "Three days before the vote. Six in the morning. Phones ring all over Europe."),
    N("n20", "In every country, it is a voice that people trust. A nurse. A football commentator. A hero of the war. An A.I. made all of them."),
    N("n21", "It has happened before. In Slovakia, in 2023, two days before an election, a fake recording spread online. It sounded like a party leader, planning to rig the vote.",
      "It has happened before. In Slovakia, in twenty twenty-three, two days before an election, a fake recording spread online. It sounded like a party leader, planning to rig the vote."),
    N("n22", "In Romania, the voice belongs to Mihai."),
    RA("fk1", "RO", "This is Mihai, from the port. Stay at home on Sunday. They will take your sons.",
       "Sunt Mihai, din port. Duminică stați acasă. Vă vor lua băieții.", "UNKNOWN NUMBER · 06:00", "RO", 0.4),
    N("n23", "Everybody knows that voice. It is the man who called for help on the radio, the night Constanța went dark.",
      "Everybody knows that voice. It is the man who called for help on the radio, the night Constanta went dark."),
    N("n24", "By noon, forty million phones have played one of the twenty-seven messages."),
    N("n24b", "The police take the recordings down. New ones appear eleven minutes later."),
    N("n25", "But listen carefully. Not one of these voices says: vote no. They all say: stay at home."),
    N("n26", "Why? Keep that question. The answer is in Budapest.", gap=0.5),

    CH("ch5", 5, "THE REAL MIHAI", "25 MARCH 2033 · CONSTANȚA"),
    N("n27", "The real Mihai is on a crane, forty metres above the port, when a colleague asks him why he is so afraid."),
    N("n28", "He could record an answer. But who believes one more recording?"),
    N("n29", "So he climbs down, walks to the main square, and stands there. If you want to know who is real, come and shake his hand."),
    ST("ro1", "RO", "I am not a recording. Shake my hand. On Sunday, I vote.", "Nu sunt o înregistrare. Dați mâna cu mine. Duminică, eu votez.",
       "MIHAI · CONSTANȚA", "ro", "RO"),
    N("n30", "By evening, nine thousand people have waited in line to do it."),
    N("n31", "In Vilnius, Rūta does the same. In Naples, a football commentator stands outside the stadium until his hand is swollen.",
      "In Vilnius, Roota does the same. In Naples, a football commentator stands outside the stadium until his hand is swollen."),
    N("n32", "A machine can copy a voice. It cannot stand in the rain.", gap=0.5),

    CH("ch6", 6, "SUNDAY", "27 MARCH 2033 · 07:00"),
    N("n33", "Sunday morning. For the first time, a whole continent votes on the same question."),
    N("n34", "In Potsdam, Lena goes to vote in uniform, with her grandmother, who is ninety-four."),
    N("n35", "The last nationwide referendum in Germany was in 1938, under Hitler. My mother told me about it, the old woman says. Only one answer was allowed.",
      "The last nationwide referendum in Germany was in nineteen thirty-eight, under Hitler. My mother told me about it, the old woman says. Only one answer was allowed."),
    N("n36", "In Paris, Claire waits in line like everybody else. If France says no, she is finished, after ten months."),
    N("n36b", "In Tallinn, it is snowing. In Nicosia, people vote in T-shirts. One question, in twenty-four languages.",
      "In Tallinn, it is snowing. In Nicosia, people vote in tee shirts. One question, in twenty-four languages."),
    N("n37", "At three in the afternoon, the numbers look good. In twenty-six countries.", gap=0.5),

    CH("ch7", 7, "ELEVEN O'CLOCK", "27 MARCH 2033 · 23:00"),
    N("n38", "As in every European election, nobody may publish a result before eleven at night, when Italy closes its doors. Then, everybody speaks at once."),
    TV("tv1a", "LT", "Lithuania: seventy-eight percent yes.", "Lietuva: septyniasdešimt aštuoni procentai už.", 1,
       "BALTIC 1", "LT", "LIETUVA SAKO TAIP"),
    TV("tv1b", "RO", "Romania says yes: seventy-one percent.", "România spune da: șaptezeci și unu la sută.", 1,
       "ȘTIRI LIVE", "RO", "ROMÂNIA SPUNE DA"),
    TV("tv1c", "IT", "Italy says yes. Ninety-two years after Ventotene.", "L'Italia dice sì. Novantadue anni dopo Ventotene.", 1,
       "ITALIA ORA", "IT", "L'ITALIA DICE SÌ"),
    TV("tv1d", "DE", "Germany says yes: fifty-eight percent.", "Deutschland sagt Ja: achtundfünfzig Prozent.", 1,
       "BERLIN DIREKT", "DE", "DEUTSCHLAND SAGT JA", 0.4),
    N("n39", "The front line votes like a front line. The Baltic states, Finland, Poland, Romania. Yes."),
    N("n40", "The south follows. Italy, Spain, Portugal, Greece. Then Germany, Belgium, Sweden. Eighteen countries say yes."),
    N("n41", "And then, France."),
    N("n42", "Fifty-one point three percent. Yes. Nineteen."),
    ST("cl1", "CL", "We are no longer alone.", "Nous ne sommes plus seuls.", "CLAIRE · PARIS", "fr", "FR", 0.5),

    CH("ch8", 8, "SEVEN TIMES NO", "27 MARCH 2033 · 23:20"),
    N("n43", "But the map has holes."),
    N("n44", "Denmark says no. Fifty point seven percent. Exactly the same number as in 1992.",
      "Denmark says no. Fifty point seven percent. Exactly the same number as in nineteen ninety-two."),
    N("n45", "The Netherlands says no. Austria, Ireland and Malta say no: they are neutral, and want to stay neutral."),
    N("n46", "Czechia says no. Slovakia says no."),
    ST("nl1", "NL", "We stay good neighbours. We are not moving in together.", "We blijven goede buren. We gaan niet samenwonen.",
       "DUTCH GOVERNMENT", "nl", "NL"),
    N("n47", "That makes seven. The rule allows seven. It does not allow eight."),
    N("n47b", "In The Hague and in Prague, people celebrate too. Not everybody wants to move into a bigger house."),
    N("n48", "Nineteen yes. Seven no. One country is silent.", gap=0.5),

    CH("ch9", 9, "THE LINE", "27 MARCH 2033 · BUDAPEST"),
    N("n49", "Hungary has a rule that the rest of Europe forgot. A referendum counts only if more than half of all voters cast a valid ballot."),
    N("n50", "In 2016, ninety-eight percent gave the same answer in a Hungarian referendum. It did not count. Too few people came. That is real.",
      "In twenty sixteen, ninety-eight percent gave the same answer in a Hungarian referendum. It did not count. Too few people came. That is real."),
    N("n51", "Now you know why the voices never said: vote no. In Hungary, staying at home is enough to kill a country."),
    N("n52", "And all day long, it works. At three in the afternoon, twenty-nine percent. By five o'clock, thirty-six percent."),
    N("n53", "Then people see the number on their phones. And they come out. All of them, at the same time."),
    N("n53b", "In Debrecen, the taxi drivers stop charging. In one village, a tractor brings the grandmothers."),
    N("n54", "The doors close at seven. But Hungarian law says that everybody already in line can still vote. In 2018, the last voter in one Budapest street voted just before half past ten. Real, too.",
      "The doors close at seven. But Hungarian law says that everybody already in line can still vote. In twenty eighteen, the last voter in one Budapest street voted just before half past ten. Real, too."),
    N("n55", "Tonight, the line is two kilometres long. The neighbours bring tea, soup and blankets. Nobody goes home."),
    N("n55b", "One man has been standing there for five hours. I came to vote no, he says, and I am staying. He does not know it, but he is helping yes to win."),
    N("n56", "The last person is Eszter, a bicycle courier. She arrived at two minutes to seven.",
      "The last person is Ester, a bicycle courier. She arrived at two minutes to seven."),
    ST("hu1", "HU2", "All day I carry other people's things. This one is mine.", "Egész nap mások csomagjait viszem. Ez az enyém.",
       "ESZTER · LAST IN LINE", "hu", "HU", 0.5),

    CH("ch10", 10, "FIFTY POINT THREE", "28 MARCH 2033 · 00:19"),
    N("n57", "At nineteen minutes past midnight, Eszter drops her paper into the box, and the doors close.",
      "At nineteen minutes past midnight, Ester drops her paper into the box, and the doors close."),
    N("n58", "Sixty-three percent voted yes. But nobody looks at that number. They look at the other one. How many people came?"),
    N("n59", "Forty-nine point one. Forty-nine point eight.", gap=1.0),
    N("n60", "Fifty point three.", gap=0.6),
    N("n61", "Twenty."),
    TV("tv2a", "HU3", "It counts! Hungary is in.", "Érvényes! Magyarország benne van.", 2,
       "BUDAPEST MA", "HU", "ÉRVÉNYES!"),
    TV("tv2b", "EN1", "Europe has just become a country.", "Europe has just become a country.", 2,
       "WORLD NOW", "EN", "EUROPE BECOMES A COUNTRY"),
    TV("tv2c", "PL", "Twenty countries. One state.", "Dwadzieścia krajów. Jedno państwo.", 2,
       "POLSKA INFO", "PL", "JEDNO PAŃSTWO"),
    TV("tv2d", "RO", "Tonight, a federation was born.", "În noaptea asta s-a născut o federație.", 2,
       "ȘTIRI LIVE", "RO", "S-A NĂSCUT FEDERAȚIA", 0.4),
    N("n62", "In Constanța, every ship in the port sounds its horn. Mihai cannot hear his own voice, and for once, he does not mind.",
      "In Constanta, every ship in the port sounds its horn. Mihai cannot hear his own voice, and for once, he does not mind."),
    N("n62b", "In Vilnius, Rūta switches on every light in her house, and leaves them on.",
      "In Vilnius, Roota switches on every light in her house, and leaves them on."),
    N("n63", "On Ventotene, somebody leaves a light on in the old prison.", "On Vento-tennay, somebody leaves a light on in the old prison."),
    N("n64", "The new state will be born on May 9th. Nearly four hundred million people. One army. One border with Russia.",
      "The new state will be born on May ninth. Nearly four hundred million people. One army. One border with Russia."),
    N("n65", "And in Russia, that same night, a train without a number begins to roll west."),
    N("n66", "Twenty in, seven out. What would your country do? Write its name, and one number. One: in. Two: out. Three: nobody would vote at all.", gap=0.6),
    N("end", "Next: episode 10. The birth of a superpower.", "Next: episode ten. The birth of a superpower.", 1.6),
]
