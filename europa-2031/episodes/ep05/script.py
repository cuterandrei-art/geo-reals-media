# EUROPA 2031 · Episode 5 · THE ISTANBUL ARMISTICE
# Fictional simulation, told live in present tense. Continues from E4 (18 March 2031, 09:00: six days of interceptors left).
# Narrator: Chatterbox Turbo (MIT), timbre taken from the pilot's synthetic voice. Others: Kokoro / Piper.
VOICES = {
    "N":     ("chatterbox", "narr", None, 1.0),
    "EN1":   ("kokoro", "af_bella", "en-us", 1.08),    # WORLD NOW anchor
    "EN2":   ("kokoro", "bm_george", "en-gb", 1.05),   # GLOBAL ONE anchor / NATO
    "FR":    ("kokoro", "ff_siwis", "fr-fr", 1.05),    # EUROPA 24 / Élysée
    "RO":    ("piper", "ro_RO-mihai-medium", None, 0.95),
    "RU1":   ("piper", "ru_RU-denis-medium", None, 0.95),
    "PL":    ("piper", "pl_PL-gosia-medium", None, 0.95),
    "TR":    ("piper", "tr_TR-dfki-medium", None, 0.95),
    "RADIO": ("kokoro", "am_michael", "en-us", 1.08),
    "US":    ("kokoro", "am_onyx", "en-us", 1.0),
}

HALL = ("The delegations are in the hall. The signing ceremony is beginning.",
        "Delegasyonlar salonda. İmza töreni başlıyor.",
        "Delegasyonlar salonda. İmza töreni başlıyor.")


def N(i, sub, spoken=None, gap=0.3):
    return (i, "N", "narr", sub, spoken or sub, None, {}, gap)


def CH(i, num, title, when):
    return (i, None, "chapter", f"CHAPTER {num} · {title}", None, None, dict(num=num, title=title, when=when), 2.6)


def ST(i, role, sub, orig, who, flag, lang, gap=0.3):
    return (i, role, "statement", sub, orig, orig if lang != "EN" else None, dict(who=who, flag=flag, lang=lang), gap)


def TV(i, role, sub, orig, grid, ch, lang, head, gap=0.1):
    return (i, role, "tv", sub, orig, orig if lang != "EN" else None, dict(grid=grid, ch=ch, lang=lang, head=head), gap)


# (id, role, kind, english subtitle, spoken text, original-language line or None, meta, gap after)
LINES = [
    ("open", "TR", "radio", *HALL, dict(title="DOLMABAHÇE PALACE · ISTANBUL", lang="TR"), 0.4),
    N("c0a", "April 15th, 2031. Day 41. In a palace on the Bosphorus, two delegations sign a ceasefire, and neither side looks at the other.",
      "April fifteenth, twenty thirty-one. Day forty-one. In a palace on the Bosphorus, two delegations sign a ceasefire, and neither side looks at the other."),
    N("c0b", "Two nuclear weapons have been used in this war. Tonight, the guns go quiet anyway."),
    N("c0c", "How did Europe get from six days of missiles left to this table?"),
    N("c0d", "This is a simulation. None of it has happened. Yet.", gap=0.4),
    ("title", None, "card", "EUROPA 2031", None, None, dict(kind="title"), 3.2),

    CH("ch1", 1, "THE AIRLIFT", "DAY 13 · 18 MARCH 2031 · 14:00"),
    N("n1", "Rewind four weeks. Day 13. Europe has six days of interceptors left, and Moscow's offer is still on the table.",
      "Rewind four weeks. Day thirteen. Europe has six days of interceptors left, and Moscow's offer is still on the table."),
    N("n2", "Europe does not sign. Instead, its governments send Washington one request: missiles. As many as you can spare."),
    N("n2b", "In some capitals, ministers still want to sign Moscow's offer. Warsaw and the Baltic states say they will walk out of the room if anyone does."),
    N("n3", "After the memo, many expect a no. The answer is yes. With a condition.", gap=0.3),
    ST("us1", "US", "We will resupply our allies. And there will be no separate deals.",
       "We will resupply our allies. And there will be no separate deals.", "WHITE HOUSE", "us", "EN"),
    N("n4", "That night, the first American cargo planes land at Ramstein in Germany and at Rzeszów in Poland. Patriot interceptors, by the pallet.",
      "That night, the first American cargo planes land at Ramstein in Germany and at Zheshoof in Poland. Patriot interceptors, by the pallet."),
    N("n4b", "The airlift runs for nine days, around the clock. A cargo plane lands every forty minutes."),
    N("n5", "Six days becomes six weeks. But everyone in Brussels now knows how short the rope really is."),

    N("n5b", "In Washington, the official who wrote the memo resigns. Nobody explains why.", gap=0.5),
    CH("ch2", 2, "THE CALL", "DAY 15 · 20 MARCH · ANKARA"),
    N("n6", "On day 15, the phone that matters rings in Ankara.", "On day fifteen, the phone that matters rings in Ankara."),
    N("n7", "Turkey has done this before. In July 2022, it hosted the deal that let Ukrainian grain sail through the Black Sea in wartime. Russia walked out of that deal a year later.",
      "Turkey has done this before. In July twenty twenty-two, it hosted the deal that let Ukrainian grain sail through the Black Sea in wartime. Russia walked out of that deal a year later."),
    N("n8", "In May 2025, Istanbul hosted the first direct talks between Russia and Ukraine in three years. They agreed to swap a thousand prisoners each.",
      "In May twenty twenty-five, Istanbul hosted the first direct talks between Russia and Ukraine in three years. They agreed to swap a thousand prisoners each."),
    N("n9", "Turkey talks to everyone. And since day 9, it has held the keys to the straits.",
      "Turkey talks to everyone. And since day nine, it has held the keys to the straits."),
    N("n9b", "Ankara has its own reasons too. Its economy lives on Black Sea trade. Every day of war in that sea costs Turkey money.", gap=0.3),
    N("n9c", "Ankara calls Moscow, Washington and Brussels in the same afternoon. By evening, all three have said: maybe.", gap=0.3),
    ST("tr1", "TR", "Turkey is ready to host both sides. A war like this has no winners.",
       "Türkiye her iki tarafı da ağırlamaya hazırdır. Böyle bir savaşın kazananı yoktur.", "TURKISH PRESIDENCY", "tr", "TR", 0.5),

    CH("ch3", 3, "THE PRICE", "DAY 18 · 23 MARCH · ANKARA · BRUSSELS"),
    N("n10", "Mediation is not free. Ankara sends its list. One page."),
    N("n11", "One: a new trade deal with the European Union. Two: visa-free travel for Turkish citizens. Three: back into the F-35 programme.",
      "One: a new trade deal with the European Union. Two: visa-free travel for Turkish citizens. Three: back into the F thirty-five programme."),
    N("n12", "That last one is real history. In July 2019, Washington removed Turkey from the F-35 programme, after Ankara bought Russian S-400 air defences.",
      "That last one is real history. In July twenty nineteen, Washington removed Turkey from the F thirty-five programme, after Ankara bought Russian S four hundred air defences."),
    N("n13", "Some capitals call the list blackmail. Others call it the price of peace. Both are right."),
    N("n13b", "Greece and Cyprus are furious. Any deal for Turkey, they warn, will need their signatures too."),
    N("n14", "On day 20, Brussels and Washington say yes. To the talks. Not yet to the list.",
      "On day twenty, Brussels and Washington say yes. To the talks. Not yet to the list.", 0.5),

    CH("ch4", 4, "THE LONG WEEKS", "DAYS 20–35 · MARCH–APRIL"),
    N("n15", "The war does not stop for talks. It slows down."),
    N("n16", "In the north, the Suwałki corridor holds. Lena's brigade digs in along eight kilometres of mud, and is shelled every night.",
      "In the north, the Suvalki corridor holds. Lena's brigade digs in along eight kilometres of mud, and is shelled every night."),
    N("n16b", "Twice, the Russians try to close the corridor again. Twice, they are pushed back. Lena's brigade loses a third of its tanks."),
    N("n17", "In Vilnius, Rūta's team brings the grid back town by town. New transformers arrive from Finland by ship. The capital has light again on day 24.",
      "In Vilnius, Roota's team brings the grid back town by town. New transformers arrive from Finland by ship. The capital has light again on day twenty-four."),
    N("n17b", "Rūta sleeps in the control room for eleven nights. On the twelfth, she walks home and finds her street lit.", "Roota sleeps in the control room for eleven nights. On the twelfth, she walks home and finds her street lit."),
    N("n18", "In the south, Odesa is under siege, but it does not fall. Constanța gets its power back on day 22, and Mihai goes back to the port.",
      "In the south, Odesa is under siege, but it does not fall. Constanta gets its power back on day twenty-two, and Mihai goes back to the port."),
    N("n19", "Every week, the death toll climbs a little more slowly. And every week, Moscow's offer sounds a little more like a demand."),
    N("n19b", "European leaders meet four times in three weeks. Each time, a few governments ask to sign Moscow's old offer. Each time, the others say no.", gap=0.35),
    TV("tv1a", "EN2", "Ceasefire talks are set to open in Istanbul.", "Ceasefire talks are set to open in Istanbul.", 1,
       "GLOBAL ONE", "EN", "CEASEFIRE TALKS IN ISTANBUL"),
    TV("tv1b", "RO", "Constanța has power again after thirteen days.",
       "Constanța are din nou curent, după treisprezece zile.", 1, "ȘTIRI LIVE", "RO", "CONSTANȚA ARE DIN NOU CURENT"),
    TV("tv1c", "PL", "The corridor has held for twenty days.", "Korytarz trzyma się od dwudziestu dni.", 1,
       "POLSKA INFO", "PL", "KORYTARZ TRZYMA SIĘ"),
    TV("tv1d", "FR", "Istanbul: the talks of the last chance.", "Istanbul : les négociations de la dernière chance.", 1,
       "EUROPA 24", "FR", "ISTANBUL : DERNIÈRE CHANCE", 0.5),

    CH("ch5", 5, "THE TABLE", "DAY 36 · 10 APRIL · DOLMABAHÇE"),
    N("n20", "On day 36, the delegations arrive at Dolmabahçe Palace, on the shore of the Bosphorus. In real life, Russians and Ukrainians sat in this palace in 2025.",
      "On day thirty-six, the delegations arrive at Dolmabahche Palace, on the shore of the Bosphorus. In real life, Russians and Ukrainians sat in this palace in twenty twenty-five."),
    N("n21", "On one side, Russia. On the other, not Europe alone, and not America alone. NATO, together. That was Warsaw's condition, and it held."),
    N("n21b", "The Russian delegation arrives with a map. On it, the Suwałki corridor is coloured red.", "The Russian delegation arrives with a map. On it, the Suvalki corridor is coloured red."),
    N("n22", "Turkish diplomats walk between two rooms. The two delegations never sit at the same table."),
    N("n22b", "Notes pass between the rooms on paper. Phones are not allowed in the palace. Nobody trusts anyone's networks."),
    N("n23", "On day 38, the talks almost collapse. A Russian drone hits a hospital in Odesa. The NATO delegation packs its bags.",
      "On day thirty-eight, the talks almost collapse. A Russian drone hits a hospital in Odesa. The NATO delegation packs its bags."),
    N("n24", "Ankara stops them at the door. Twelve more hours. Just twelve.", gap=0.5),

    CH("ch6", 6, "THE TERMS", "DAY 40 · 14 APRIL"),
    N("n25", "What comes out of those twelve hours is an armistice. Not a peace. The difference matters."),
    N("n26", "Real history: the fighting in Korea stopped in July 1953 with an armistice. There has never been a peace treaty. On paper, that war has never ended.",
      "Real history: the fighting in Korea stopped in July nineteen fifty-three with an armistice. There has never been a peace treaty. On paper, that war has never ended."),
    N("n27", "The terms. Every army stays where it stands. The Suwałki corridor stays open, watched by neutral observers.",
      "The terms. Every army stays where it stands. The Suvalki corridor stays open, watched by neutral observers."),
    N("n28", "The Bosphorus opens again for merchant ships. Warships of the warring sides stay out of the Black Sea for one year."),
    N("n28b", "Moscow wanted Odesa. It does not get it. NATO wanted Russian troops out of Moldova. It does not get that either."),
    N("n29", "Prisoners are exchanged, all for all. And there is no word, anywhere, about the two nuclear weapons."),

    N("n29b", "Nobody signs a peace. Everybody signs a pause.", gap=0.5),
    CH("ch7", 7, "DAY 41", "15 APRIL 2031 · 12:00 · ISTANBUL"),
    N("n30", "Day 41. Noon in Istanbul. The signatures take four minutes.", "Day forty-one. Noon in Istanbul. The signatures take four minutes."),
    N("n31", "The guns must fall silent at midnight. For twelve hours, both sides fire as if they want to empty their stores."),
    N("n31b", "Two hundred and eleven soldiers die in those last twelve hours."),
    N("n32", "At 11:59 p.m., in the corridor, Lena counts the last explosions. At midnight, there is nothing. Then, birds.",
      "At eleven fifty-nine p.m., in the corridor, Lena counts the last explosions. At midnight, there is nothing. Then, birds."),
    N("n33", "In Constanța, Mihai hears the ships' horns in the port. Every ship, at once.",
      "In Constanta, Mihai hears the ships' horns in the port. Every ship, at once.", 0.3),
    N("n33b", "In Vilnius, Rūta switches off the control-room alarm that has been on for six weeks.", "In Vilnius, Roota switches off the control-room alarm that has been on for six weeks.", 0.3),
    ST("ru1", "RU1", "Russia has achieved its security goals.", "Россия достигла своих целей в области безопасности.",
       "RUSSIAN FOREIGN MINISTRY", "ru", "RU"),
    ST("nato1", "EN2", "The Alliance held. Every ally is still free.", "The Alliance held. Every ally is still free.",
       "NATO SECRETARY GENERAL", "nato", "EN", 0.5),

    CH("ch8", 8, "THE BILL", "DAY 41 · THE COUNT"),
    N("n34", "Now the bill."),
    N("n35", "Forty-one days. About thirty-eight thousand dead, soldiers and civilians. More than three million people driven from their homes."),
    N("n36", "Two nuclear weapons used: one over the Black Sea, one above Lithuania. Two cities that spent about two weeks in the dark."),
    N("n37", "The cost: about four hundred billion euros, and rising. Somebody will have to pay it. That fight comes next."),

    N("n37b", "In Brussels, economists start a second bill: what it will cost never to be this unprepared again. That number is bigger."),
    N("n37c", "And there is a cost no table shows. For six weeks, Europe learned that it could not defend itself alone.", gap=0.5),
    CH("ch9", 9, "THE DECLARATION", "DAY 45 · 19 APRIL · CONSTANȚA"),
    N("n38", "Four days later, nine leaders meet in Constanța, in a port that still smells of smoke.",
      "Four days later, nine leaders meet in Constanta, in a port that still smells of smoke."),
    N("n39", "Romania, Poland, Lithuania, Latvia, Estonia, Finland, Sweden, Denmark and Germany."),
    N("n39b", "Together, more than one hundred and sixty million people, and some of the fastest-growing armies in Europe."),
    N("n40", "They sign one page: the Constanța Declaration. Its first line is short.",
      "They sign one page: the Constanta Declaration. Its first line is short.", 0.3),
    ST("ro1", "RO", "Europe will never again leave its defence in someone else's hands.",
       "Europa nu își va mai lăsa niciodată apărarea în mâinile altcuiva.", "CONSTANȚA DECLARATION · ARTICLE 1", "eu", "RO"),
    N("n41", "France is not there. Its sovereigntist president sends one sentence instead.", gap=0.25),
    ST("fr1", "FR", "France defends France.", "La France défend la France.", "ÉLYSÉE PALACE", "fr", "FR"),
    N("n42", "Mihai watches the ceremony from the breakwater, where a ship burned on the first night of the war."),

    N("n42b", "Behind him, cranes are already lifting the burned hull out of the water.", gap=0.5),
    CH("ch10", 10, "THE TABOO", "DAY 45 · 19 APRIL 2031"),
    N("n43", "And one question hangs over all of it."),
    N("n44", "For eighty-six years, nobody used a nuclear weapon in war. In this one, Russia used two. And the war ended with signatures in a palace."),
    N("n44b", "From Asia to the Middle East, governments with the bomb, and some without it, draw their own lessons."),
    N("n45", "No one was punished. Every capital in the world has noticed."),
    N("n45b", "And in Europe, a new question begins. If America hesitated once, whose finger will be on the button next time?"),
    N("n45c", "If two nuclear weapons can be used without a price, what stops the third?", gap=0.5),
    N("n46", "Was the armistice right? Comment one number. One: yes, peace first. Two: no, Russia got away with it. Three: Europe now needs its own bomb.",
      gap=0.6),
    N("end", "Next: episode 6. Europe's Hamilton moment. Who pays for the war?", gap=1.6),
]
