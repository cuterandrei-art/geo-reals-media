# EUROPA 2031 · Episode 8 · THE FRENCH ELECTION
# Fictional simulation, told live in present tense. Continues from E7 (20 February 2032: Poland starts its own programme).
# Narrator: Chatterbox Turbo (MIT), timbre taken from the pilot's synthetic voice. Others: Kokoro / Piper.
VOICES = {
    "N":     ("chatterbox", "narr", None, 1.0),
    "EN1":   ("kokoro", "af_bella", "en-us", 1.08),    # WORLD NOW anchor
    "EN2":   ("kokoro", "bm_george", "en-gb", 1.05),   # GLOBAL ONE anchor
    "CL":    ("kokoro", "ff_siwis", "fr-fr", 1.0),     # Claire, the challenger (fictional)
    "PR":    ("piper", "fr_FR-tom-medium", None, 0.97),# the outgoing president (fictional)
    "FRT":   ("piper", "fr_FR-upmc-medium", None, 1.0),   # EUROPA 24 anchor
    "FRP":   ("piper", "fr_FR-upmc-medium#1", None, 1.0), # newsroom
    "LT":    ("piper", "lt_LT-ingute-medium", None, 1.0),
    "RO":    ("piper", "ro_RO-mihai-medium", None, 0.95),
    "PL":    ("piper", "pl_PL-gosia-medium", None, 0.95),
    "DE":    ("piper", "de_DE-thorsten-medium", None, 0.95),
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
    RA("open", "FRP", "Do not read that number on air. It is too close.", "Ne donnez pas ce chiffre à l'antenne. C'est trop serré.",
       "ELECTION DESK · PARIS", "FR", 0.4),
    N("c0a", "May 2nd, 2032. Two minutes to eight in the evening. Every newsroom in Paris has the result. Nobody dares to say it.",
      "May second, twenty thirty-two. Two minutes to eight in the evening. Every newsroom in Paris has the result. Nobody dares to say it."),
    N("c0b", "France is choosing a president. Tonight, it also decides if Europe becomes one power, or stays in pieces."),
    N("c0d", "This is a simulation. None of it has happened. Yet.", gap=0.4),
    ("title", None, "card", "EUROPA 2031", None, None, dict(kind="title"), 3.2),

    CH("ch1", 1, "THE MAN WHO FIRED", "29 FEBRUARY 2032 · PARIS"),
    N("n1", "Rewind nine weeks. The president of France is the most popular man in the country."),
    N("n2", "In February, Russia gave him seventy-two hours. He fired one nuclear weapon over an empty sea, and Moscow stepped back."),
    N("n3", "Now he wants five more years. His posters have a single word: Protected."),
    ST("pr1", "PR", "France stood alone. France won alone. France will stay alone.",
       "La France était seule. La France a gagné seule. La France restera seule.", "THE PRESIDENT · RALLY", "fr", "FR"),
    N("n4", "Alone means outside the new European federation: eighteen countries, one budget, one army, and not a single nuclear weapon."),
    N("n5", "And that is the problem. Poland has stopped waiting. On February 20th, it gave notice that it is leaving the treaty against nuclear weapons. The notice takes three months.",
      "And that is the problem. Poland has stopped waiting. On February twentieth, it gave notice that it is leaving the treaty against nuclear weapons. The notice takes three months."),
    N("n6", "On May 20th, Poland will be free to build a bomb. Unless something changes first.",
      "On May twentieth, Poland will be free to build a bomb. Unless something changes first.", 0.5),

    CH("ch2", 2, "THE DOCTOR", "2 MARCH 2032 · BREST"),
    N("n7", "In Brest, the harbour is open again. The mines are gone. The anger is not."),
    N("n8", "Claire is forty-six, a navy doctor. On the night of the ultimatum, she moved two hundred patients into an underground car park, and waited for a missile."),
    N("n9", "A local reporter asks her how it felt. Her answer lasts nine seconds."),
    ST("cl1", "CL", "For seventy-two hours, we were alone. Who chose that for us?",
       "Pendant soixante-douze heures, nous étions seuls. Qui a choisi ça pour nous ?", "CLAIRE · NAVY DOCTOR", "fr", "FR"),
    N("n10", "In three days, sixty million people watch it. Strangers stop her in the street, and tell her to run."),
    N("n10b", "The president never mentions her. Nobody in his team even knows her name."),
    N("n11", "This rule is real. To run for president, you need five hundred signatures from elected officials, in at least thirty different departments."),
    N("n12", "She has one week, no party and no money. Village mayors cross France at night to sign, on the bonnet of a car. She gets five hundred and eleven.", gap=0.5),

    CH("ch3", 3, "THE OLD NO", "29 MAY 2005 · A REAL MAP"),
    N("n13", "France has voted on Europe before. This part is real."),
    N("n14", "On May 29th, 2005, the country was asked to approve a constitution for Europe. Almost fifty-five percent said no.",
      "On May twenty-ninth, two thousand five, the country was asked to approve a constitution for Europe. Almost fifty-five percent said no."),
    N("n15", "Look at the map. Paris, Lyon, Strasbourg and most of Brittany said yes. Nearly everywhere else, it was no."),
    N("n16", "To elect a president, the rules are simple, and hard. Two rounds. Only the top two reach the second, two weeks later. The winner needs more than half of the votes."),
    N("n17", "The closest race ever was in 1974. The difference was four hundred and twenty-four thousand votes.",
      "The closest race ever was in nineteen seventy-four. The difference was four hundred and twenty-four thousand votes."),
    N("n18", "Remember that number.", gap=0.5),

    CH("ch4", 4, "THE FIRST ROUND", "18 APRIL 2032 · 20:00"),
    N("n19", "Now back to the simulation. April 18th. Eleven candidates, one Sunday.",
      "Now back to the simulation. April eighteenth. Eleven candidates, one Sunday."),
    N("n20", "At eight in the evening, the president is first, with thirty-six percent. He leads in almost every department."),
    N("n21", "For forty minutes, nobody knows who is second. Then Brittany is counted."),
    N("n22", "Claire: twenty-three percent. She is through, by ninety thousand votes."),
    TV("tv1a", "FRT", "Earthquake: an unknown doctor reaches the second round.", "Séisme : une inconnue est au second tour.", 1,
       "EUROPA 24", "FR", "UNE INCONNUE AU SECOND TOUR"),
    TV("tv1b", "EN2", "A navy doctor against the man who used the bomb.", "A navy doctor against the man who used the bomb.", 1,
       "GLOBAL ONE", "EN", "DOCTOR VS PRESIDENT"),
    TV("tv1c", "DE", "Berlin is hoping. Quietly.", "Berlin hofft. Aber leise.", 1,
       "BERLIN DIREKT", "DE", "BERLIN HOFFT", 0.4),
    N("n23", "She is thirteen points behind, with two weeks left. She needs a reason for millions of people to change their mind. She finds it in Warsaw.", gap=0.5),

    CH("ch5", 5, "THE OTHER CLOCK", "21 APRIL 2032 · WARSAW"),
    N("n24", "Three days later, she is in Poland, in front of people who no longer believe in France."),
    N("n25", "Her offer is short. If she wins, France asks to join the federation. French nuclear jets come back to Poland. And this time, they stay."),
    N("n26", "The button remains in French hands. But an attack on any member would touch the vital interests of France."),
    ST("pl1", "PL", "If France joins, we stop the clock. If not, we build.",
       "Jeśli Francja dołączy, zatrzymamy zegar. Jeśli nie, budujemy.", "POLISH GOVERNMENT", "pl", "PL"),
    N("n27", "So this election now has two clocks. The French vote: May 2nd. The Polish bomb: May 20th.",
      "So this election now has two clocks. The French vote: May second. The Polish bomb: May twentieth."),
    N("n28", "In Paris, the posters change overnight. They ask one question. Do we die for Warsaw?"),
    N("n29", "It is an old question. In May 1939, a French newspaper asked: die for Danzig? Four months later, the war came anyway. That is real too.",
      "It is an old question. In May nineteen thirty-nine, a French newspaper asked: die for Danzig? Four months later, the war came anyway. That is real too."),
    N("n30", "The polls start to move. Fifty-six to forty-four. Fifty-four to forty-six. Fifty-two to forty-eight.", gap=0.5),

    CH("ch6", 6, "THE QUESTION", "28 APRIL 2032 · THE DEBATE"),
    N("n31", "One studio, two chairs, nineteen million viewers."),
    N("n32", "For two hours, they talk about prices, farms and pensions. Then the moderator puts down her cards."),
    N("n33", "A missile is flying to Warsaw, she says. Do you fire?", gap=0.5),
    ST("pr2", "PR", "The French bomb protects the French. Nobody else.",
       "La bombe française protège les Français. Personne d'autre.", "THE PRESIDENT", "fr", "FR"),
    N("n34", "Half of the country nods. Then it is her turn."),
    ST("cl2", "CL", "Moscow is asking the same question tonight. I want it to be afraid of the answer.",
       "Moscou se pose la même question ce soir. Je veux qu'elle ait peur de la réponse.", "CLAIRE", "fr", "FR", 0.6),
    N("n35", "The studio goes silent. That is how nuclear deterrence works. It is not the bomb. It is the doubt in the enemy's head."),
    N("n36", "The next morning, for the first time, the polls say fifty-fifty.", gap=0.5),
    N("n36b", "In Lyon, somebody has written three words under his poster. Protected from what?", gap=0.5),

    CH("ch7", 7, "THE VOICE", "30 APRIL 2032 · 23:36"),
    N("n37", "Friday night. In twenty-four minutes, the campaign ends. After midnight, both candidates must stay silent until the vote is over."),
    N("n38", "At 23:36, a recording appears online. It is Claire's voice. She promises to hand France's nuclear codes to Brussels.",
      "At eleven thirty-six, a recording appears online. It is Claire's voice. She promises to hand France's nuclear codes to Brussels."),
    N("n39", "She never said it. An A.I. made it. But she has twenty-four minutes to answer, and then nearly two days of silence."),
    N("n40", "This has a real precedent. In May 2017, two days before a French presidential vote, more than twenty thousand campaign emails were dumped online. The campaign said fakes were mixed in.",
      "This has a real precedent. In May twenty seventeen, two days before a French presidential vote, more than twenty thousand campaign emails were dumped online. The campaign said fakes were mixed in."),
    N("n41", "In 2025, France officially accused a unit of Russian military intelligence of trying to destabilise that election.",
      "In twenty twenty-five, France officially accused a unit of Russian military intelligence of trying to destabilize that election."),
    N("n42", "By Saturday noon, the fake voice has thirty million views. In France, the campaigns cannot reply. In Vilnius, somebody can."),
    N("n42b", "In Brest, her friends put a note in shop windows: this is not her voice. The police take it down. Silence is the law, for everyone."),
    N("n43", "Rūta worked in the control room when Lithuania went dark. She films herself at her kitchen table.",
      "Roota worked in the control room when Lithuania went dark. She films herself at her kitchen table."),
    ST("lt1", "LT", "In the war, fake voices told us to give up. Do not listen to this one.",
       "Per karą netikri balsai liepė mums pasiduoti. Neklausykite šito.", "RŪTA · VILNIUS", "lt", "LT"),
    N("n44", "By Sunday morning, more people have seen Rūta than the fake.", "By Sunday morning, more people have seen Roota than the fake.", 0.5),

    CH("ch8", 8, "SUNDAY", "2 MAY 2032 · 08:00"),
    N("n45", "The overseas territories have already voted, on Saturday. At eight in the morning, the mainland opens its doors."),
    N("n46", "At ten past nine, the emails arrive. Bombs, they say, in four hundred polling stations."),
    N("n47", "There are no bombs. This trick is real as well. In November 2024, fake bomb threats hit polling places in several American states. Many came from Russian email addresses.",
      "There are no bombs. This trick is real as well. In November twenty twenty-four, fake bomb threats hit polling places in several American states. Many came from Russian email addresses."),
    N("n48", "The police empty the schools. In Lille, an old teacher picks up a table, carries it into the playground, and puts the ballot box on it."),
    N("n49", "Within an hour, half of France is voting outside, in the rain."),
    N("n49b", "In Strasbourg, strangers hold umbrellas over the ballot papers."),
    N("n50", "By five in the afternoon, the turnout is the highest in half a century. At eight, the last doors close.", gap=0.5),

    CH("ch9", 9, "TOO CLOSE TO CALL", "2 MAY 2032 · 20:00"),
    N("n51", "This is where we started. Every election night, at eight o'clock, a face appears on the screen. Tonight, the screen stays empty."),
    TV("tv2a", "FRT", "We cannot name a winner.", "Nous ne pouvons pas annoncer de vainqueur.", 2,
       "EUROPA 24", "FR", "TROP SERRÉ"),
    TV("tv2b", "EN1", "France is split in half. We cannot call this election.", "France is split in half. We cannot call this election.", 2,
       "WORLD NOW", "EN", "FRANCE: TOO CLOSE TO CALL"),
    TV("tv2c", "RO", "France, broken in two. Bucharest is watching.", "Franța, ruptă în două. Bucureștiul așteaptă.", 2,
       "ȘTIRI LIVE", "RO", "FRANȚA, RUPTĂ ÎN DOUĂ"),
    TV("tv2d", "PL", "Warsaw is waiting for France.", "Warszawa czeka na Francję.", 2,
       "POLSKA INFO", "PL", "WARSZAWA CZEKA", 0.4),
    N("n52", "So France counts, department by department. Amber for the president. Blue for Claire. Our simulation starts from the real map of 2005.",
      "So France counts, department by department. Amber for the president. Blue for Claire. Our simulation starts from the real map of two thousand five."),
    N("n53", "The countryside is first. The centre, the hills, the small towns of the south. By ten, he is well ahead."),
    N("n54", "Then the cities. Nantes. Strasbourg. Toulouse. Lyon. The gap melts."),
    N("n55", "At twenty to midnight, only two names are missing. Finistère, Claire's home. And Paris.",
      "At twenty to midnight, only two names are missing. Finistair, Claire's home. And Paris."),
    N("n56", "Finistère: sixty-two percent for Claire. It is not enough.", "Finistair: sixty-two percent for Claire. It is not enough.", 0.5),
    N("n57", "At 23:52, Paris.", "At eight minutes to midnight, Paris.", 1.0),
    N("n58", "Fifty point four, to forty-nine point six.", gap=0.4),
    N("n59", "The difference: two hundred and eighty thousand votes. Closer than 1974. The closest ever.",
      "The difference: two hundred and eighty thousand votes. Closer than nineteen seventy-four. The closest ever."),
    N("n60", "Claire wins only thirty-five departments out of ninety-six. And the country."),
    ST("cl3", "CL", "France is ready.", "La France est prête.", "CLAIRE · PRESIDENT-ELECT", "fr", "FR", 0.6),

    CH("ch10", 10, "THE CODES", "14 MAY 2032 · ÉLYSÉE PALACE"),
    N("n61", "In Paris, people sing until morning. In half of the country, nobody does."),
    N("n62", "On May 14th, the old president receives the new one. He gives her the nuclear codes. That moment is a real French tradition.",
      "On May fourteenth, the old president receives the new one. He gives her the nuclear codes. That moment is a real French tradition."),
    N("n63", "Then he says one sentence, off the record. From now on, you will sleep badly."),
    N("n64", "In Warsaw, the clock stops, six days before the end. Stopped. Not cancelled."),
    N("n64b", "Polish engineers are sent home. They are told to keep their notes."),
    N("n65", "In Constanța, Mihai hears it on the radio in the port, and counts. Eighteen founders. Nineteen, if France keeps its word.",
      "In Constanta, Mihai hears it on the radio in the port, and counts. Eighteen founders. Nineteen, if France keeps its word."),
    N("n66", "But no president can sign this alone. Since 1992, France has changed its constitution six times for Europe. This time, the people must decide. Everywhere, on the same night.",
      "But no president can sign this alone. Since nineteen ninety-two, France has changed its constitution six times for Europe. This time, the people must decide. Everywhere, on the same night."),
    N("n67", "In Moscow, somebody starts to prepare twenty-seven fake voices."),
    N("n68", "If you were French, how would you vote? Comment one number. One: join Europe. Two: France alone. Three: stay at home.", gap=0.6),
    N("end", "Next: episode 9. The night of the referendums.", "Next: episode nine. The night of the referendums.", 1.6),
]
