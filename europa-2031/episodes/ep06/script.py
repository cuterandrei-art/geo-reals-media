# EUROPA 2031 · Episode 6 · WHO PAYS? EUROPE'S HAMILTON MOMENT (Season 2 opener)
# Fictional simulation, told live in present tense. Continues from E5 (armistice, 15 April 2031; Constanța Declaration, 19 April).
# Narrator: Chatterbox Turbo (MIT), timbre taken from the pilot's synthetic voice. Others: Kokoro / Piper.
VOICES = {
    "N":     ("chatterbox", "narr", None, 1.0),
    "EN1":   ("kokoro", "af_bella", "en-us", 1.08),    # WORLD NOW anchor
    "EN2":   ("kokoro", "bm_george", "en-gb", 1.05),   # GLOBAL ONE anchor
    "FR":    ("kokoro", "ff_siwis", "fr-fr", 1.05),    # EUROPA 24 / Élysée
    "IT":    ("kokoro", "im_nicola", "it", 1.05),
    "NL":    ("piper", "nl_NL-pim-medium", None, 0.95),
    "RO":    ("piper", "ro_RO-mihai-medium", None, 0.95),
    "PL":    ("piper", "pl_PL-gosia-medium", None, 0.95),
    "DE":    ("piper", "de_DE-thorsten-medium", None, 0.95),
    "RADIO": ("kokoro", "am_michael", "en-us", 1.08),
}

ROOM = ("Session suspended. Delegations, please remain in the building.",
        "Session suspended. Delegations, please remain in the building.")


def N(i, sub, spoken=None, gap=0.3):
    return (i, "N", "narr", sub, spoken or sub, None, {}, gap)


def CH(i, num, title, when):
    return (i, None, "chapter", f"CHAPTER {num} · {title}", None, None, dict(num=num, title=title, when=when), 2.6)


def ST(i, role, sub, orig, who, flag, lang, gap=0.3):
    return (i, role, "statement", sub, orig, orig if lang != "EN" else None, dict(who=who, flag=flag, lang=lang), gap)


def TV(i, role, sub, orig, grid, ch, lang, head, gap=0.1):
    return (i, role, "tv", sub, orig, orig if lang != "EN" else None, dict(grid=grid, ch=ch, lang=lang, head=head), gap)


LINES = [
    ("open", "RADIO", "radio", *ROOM, None, dict(title="EUROPEAN COUNCIL · BRUSSELS", lang="EN"), 0.4),
    N("c0a", "December 4th, 2031. Two in the morning. In a Brussels meeting room, the German chancellor says a word nobody has said out loud in seventy years.",
      "December fourth, twenty thirty-one. Two in the morning. In a Brussels meeting room, the German chancellor says a word nobody has said out loud in seventy years."),
    N("c0b", "Federation. And then three more words: without France, if necessary."),
    N("c0d", "This is a simulation. None of it has happened. Yet.", gap=0.4),
    ("title", None, "card", "EUROPA 2031", None, None, dict(kind="title"), 3.2),

    CH("ch1", 1, "THE BILL", "MAY 2031 · BRUSSELS"),
    N("n1", "Season two. Rewind seven months. The guns are quiet, and the bills arrive."),
    N("n2", "The war cost Europe about four hundred billion euros. Rebuilding Constanța, the Lithuanian grid, the railways and the power stations will cost even more."),
    N("n3", "And then there is the bigger bill. The one the Constanța Declaration promised: an army, an air defence and a weapons industry Europe can run on its own."),
    N("n4", "The European Commission puts a number on it. One point two trillion euros over ten years."),
    N("n4b", "Some countries spent three percent of their economy on defence before the war. Others barely one. Everyone remembers who was ready, and who was not."),
    N("n5", "Nobody in the room has that money. So the real question is not how much. It is who pays.", gap=0.5),

    N("n5b", "In Potsdam, Lena writes down what Europe lacked in those forty days: air-defence missiles, shells, satellites, transport planes. The list is four pages long. Every line has a price."),
    CH("ch2", 2, "1790", "NEW YORK · A LESSON FROM HISTORY"),
    N("n6", "There is a famous answer to that question, and it is American."),
    N("n7", "In 1790, the new United States was drowning in war debt. Every state owed money from the war of independence. Some could pay. Some could not.",
      "In seventeen ninety, the new United States was drowning in war debt. Every state owed money from the war of independence. Some could pay. Some could not."),
    N("n8", "Alexander Hamilton, the first Treasury secretary, made the federal government take over all of those debts. One debt, one country."),
    N("n8b", "The states that had already paid were furious. Why pay for the others? Hamilton got his deal by giving Virginia something it wanted: the new capital would be built on the Potomac."),
    N("n9", "Historians call it the moment a union of states became a nation. In Europe, they call it the Hamilton moment."),
    N("n10", "Europe has tried it once. In 2020, during the pandemic, the EU agreed to borrow seven hundred and fifty billion euros together, for the first time on that scale. It was called NextGenerationEU.",
      "Europe has tried it once. In twenty twenty, during the pandemic, the EU agreed to borrow seven hundred and fifty billion euros together, for the first time on that scale. It was called Next Generation E U."),
    N("n11", "Germany's finance minister called it a Hamilton moment. Critics said it was a one-off. They were right. Until now.", gap=0.5),

    CH("ch3", 3, "WHAT WAS ALREADY THERE", "REAL STEPS · 2025"),
    N("n12", "Europe did not start from zero. In 2025, it took three real steps."),
    N("n13", "In March 2025, Germany changed its own constitution, so defence spending above one percent of its economy no longer counts against its strict limit on debt.",
      "In March twenty twenty-five, Germany changed its own constitution, so defence spending above one percent of its economy no longer counts against its strict limit on debt."),
    N("n14", "In May 2025, the EU created SAFE: one hundred and fifty billion euros in loans for countries buying weapons together.",
      "In May twenty twenty-five, the E U created SAFE: one hundred and fifty billion euros in loans for countries buying weapons together."),
    N("n15", "And in June 2025, at a summit in The Hague, NATO members promised to spend five percent of their economies on defence and security by 2035.",
      "And in June twenty twenty-five, at a summit in The Hague, NATO members promised to spend five percent of their economies on defence and security by twenty thirty-five."),
    N("n16", "But all of that is still twenty-seven budgets, twenty-seven armies and twenty-seven parliaments. The EU's own budget is only about one percent of the bloc's economy.",
      gap=0.5),

    N("n16b", "Experts have said the same for years: Europe spends a lot on defence in total, but it buys too many different weapons, in small numbers, from too many factories."),
    CH("ch4", 4, "THE PROPOSAL", "SEPTEMBER 2031 · BRUSSELS"),
    N("n17", "In September, the Commission puts the Hamilton idea on the table."),
    N("n18", "A permanent European defence bond. Europe borrows together, every year, for one common defence budget."),
    N("n19", "To pay the interest, Europe gets its own taxes for the first time: on carbon at the border, on the biggest digital companies, on financial transactions."),
    N("n20", "In return, the money buys European weapons, for a European command. Not twenty-seven shopping lists. One.", gap=0.3),
    N("n20b", "The first year alone: one hundred billion euros."),
    N("n20c", "In Brussels, the plan is called the European Defence Union. In the corridors, people call it something shorter: the army budget."),
    ST("pl1", "PL", "Poland supports the common bond. Our border is Europe's border.",
       "Polska popiera wspólne obligacje. Nasza granica jest granicą Europy.", "POLISH GOVERNMENT", "pl", "PL"),
    ST("ro1", "RO", "Romania was hit first. Europe must pay together for Europe's defence.",
       "România a fost lovită prima. Europa trebuie să plătească împreună pentru apărarea Europei.", "ROMANIAN GOVERNMENT", "ro", "RO", 0.5),

    CH("ch5", 5, "THE MAP", "OCTOBER 2031 · 27 VOTES"),
    N("n21", "Now the simulation. Twenty-seven governments. A new treaty like this needs every one of them to say yes."),
    N("n22", "The east says yes, fast. Poland, Romania, the Baltic states, Finland. They were on the front line, and they still are."),
    N("n23", "The south says yes, for a different reason. Italy, Spain, Greece and Portugal carry heavy debts. Borrowing together is cheaper for them."),
    N("n24", "Germany, for the first time in its history, says yes too. After the war, Berlin decides that paying for Europe is cheaper than defending Germany alone."),
    N("n25", "That makes twenty in favour. Seven left.", gap=0.3),
    N("n25b", "In Berlin, the finance ministry runs the worst case: if every other country stopped paying, Germany would carry a quarter of the debt. The chancellor signs anyway."),
    TV("tv1a", "EN2", "Twenty countries back a common European defence bond.", "Twenty countries back a common European defence bond.", 1,
       "GLOBAL ONE", "EN", "20 OF 27 BACK DEFENCE BOND"),
    TV("tv1b", "DE", "Berlin says yes to common debt. A historic turn.", "Berlin sagt Ja zu gemeinsamen Schulden. Eine historische Wende.", 1,
       "BERLIN DIREKT", "DE", "BERLIN SAGT JA"),
    TV("tv1c", "IT", "Italy: the common bond will lower our interest rates.", "Italia: il bond comune abbasserà i nostri tassi.", 1,
       "EUROPA 24", "IT", "BOND COMUNE: SÌ DELL'ITALIA"),
    TV("tv1d", "PL", "Warsaw: the money must go to the eastern border.", "Warszawa: pieniądze muszą trafić na wschodnią granicę.", 1,
       "POLSKA INFO", "PL", "PIENIĄDZE NA WSCHODNIĄ GRANICĘ", 0.5),

    CH("ch6", 6, "THE FRUGALS", "NOVEMBER 2031 · THE HAGUE · VIENNA"),
    N("n26", "The seven are not all the same."),
    N("n27", "The Netherlands, Austria, Denmark and Ireland have kept their debts low for decades. Why, they ask, should their taxpayers guarantee everyone else's borrowing?"),
    N("n28", "Austria and Ireland add a second reason. They are militarily neutral, and a common army budget looks too much like an alliance they never joined.", gap=0.3),
    ST("nl1", "NL", "We will pay our share. We will not sign a blank cheque.",
       "We betalen ons deel. We tekenen geen blanco cheque.", "DUTCH GOVERNMENT", "nl", "NL"),
    N("n29", "Hungary and Slovakia say no for their own reasons. Their governments want cheap Russian gas back, and they say so openly."),

    N("n29b", "Seven no votes. One would be enough to block everything.", gap=0.5),
    CH("ch7", 7, "PARIS", "NOVEMBER 2031 · ÉLYSÉE PALACE"),
    N("n30", "And then there is France, the country Europe cannot do without."),
    N("n31", "France has the only nuclear weapons in the European Union, the strongest army, and a seat on the UN Security Council."),
    N("n32", "Its sovereigntist president, elected in 2027, sees the plan differently. A European budget means a European command. And a European command, one day, means asking who holds France's nuclear button.",
      "Its sovereigntist president, elected in twenty twenty-seven, sees the plan differently. A European budget means a European command. And a European command, one day, means asking who holds France's nuclear button."),
    N("n32b", "Many French voters agree with him. Since de Gaulle, France has kept its bomb under French command alone. In 1966, it even left NATO's integrated military command. It only returned in 2009.",
      "Many French voters agree with him. Since de Gaulle, France has kept its bomb under French command alone. In nineteen sixty-six, it even left NATO's integrated military command. It only returned in two thousand nine."),
    N("n33", "On November 20th, he goes on television.", "On November twentieth, he goes on television.", 0.3),
    ST("fr1", "FR", "France will pay for Europe. France will never be commanded by Europe.",
       "La France paiera pour l'Europe. La France ne sera jamais commandée par l'Europe.", "ÉLYSÉE PALACE", "fr", "FR"),
    N("n34", "Without France, the treaty cannot pass. Paris has a veto, and it has just used it.", gap=0.5),

    CH("ch8", 8, "THE MARKETS", "NOVEMBER 2031 · FRANKFURT"),
    N("n35", "The markets answer in hours."),
    N("n36", "Investors had already bet on a European bond. Now they sell. Italy's borrowing costs jump. The euro falls four percent in a week."),
    N("n36b", "Rating agencies warn that without a common bond, three countries could lose their top credit grade."),
    N("n37", "In Constanța, Mihai watches the rebuilding of his port stop halfway. The money was supposed to come from Brussels. Now nobody knows when.",
      "In Constanta, Mihai watches the rebuilding of his port stop halfway. The money was supposed to come from Brussels. Now nobody knows when."),
    N("n38", "In Vilnius, Rūta's new transformers are paid for with a loan, at twice the rate Germany pays. War made the east poorer. Debt is making it pay more.",
      "In Vilnius, Roota's new transformers are paid for with a loan, at twice the rate Germany pays. War made the east poorer. Debt is making it pay more.", 0.5),

    N("n38b", "In Rome, the government asks the European Central Bank for help. The bank says it can calm the markets. It cannot pay for an army."),
    CH("ch9", 9, "THE NIGHT", "3–4 DECEMBER 2031 · EUROPEAN COUNCIL"),
    N("n39", "On December 3rd, the leaders meet in Brussels for what is supposed to be a two-hour summit.",
      "On December third, the leaders meet in Brussels for what is supposed to be a two-hour summit."),
    N("n40", "It lasts twenty hours. France will not move. The frugals offer half. The east says half is not a defence."),
    N("n40b", "Outside, farmers' tractors block the streets around the building. They are protesting the new carbon tax at the border. The police let them stay."),
    N("n40c", "Three times, the summit almost ends. Three times, the Romanian president asks for one more hour."),
    N("n41", "At two in the morning, the German chancellor stands up. He reminds the room of something real."),
    N("n42", "In December 2011, when Britain blocked a new treaty on budget rules, the others simply signed it outside the EU, among themselves. It became the Fiscal Compact. It worked.",
      "In December twenty eleven, when Britain blocked a new treaty on budget rules, the others simply signed it outside the E U, among themselves. It became the Fiscal Compact. It worked.", 0.3),
    ST("de1", "DE", "Whoever wants to go further together should do it now. With France, if possible. Without France, if necessary.",
       "Wer gemeinsam weitergehen will, soll es jetzt tun. Mit Frankreich, wenn möglich. Ohne Frankreich, wenn nötig.",
       "GERMAN CHANCELLERY", "de", "DE", 0.5),

    CH("ch10", 10, "WITHOUT FRANCE?", "4 DECEMBER 2031 · 02:00"),
    N("n43", "It is no longer a budget. It is a federation: a common debt, a common army, a common government for defence. For those who want it."),
    N("n44", "Poland says yes in minutes. Romania, the Baltic states, Finland and Italy follow before dawn."),
    N("n45", "The French delegation leaves the room without a word."),
    N("n45b", "In Paris, the evening news calls it a betrayal. In Warsaw, they call it the night Europe grew up.", gap=0.5),
    N("n45c", "By sunrise, the list of those ready to go ahead has eighteen names. The federation has its founders, and a hole in the middle, where France should be."),
    N("n46", "Can Europe become a federation without France? Comment one number. One: yes, go now. Two: no, wait for Paris. Three: no federation at all.",
      gap=0.6),
    N("end", "Next: episode 7. Who holds the button?", gap=1.6),
]
