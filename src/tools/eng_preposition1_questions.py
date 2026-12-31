# Preposition 100 (31 Dec 2026). User asked for 100 fixed-preposition / preposition questions most likely to come in the exam.
# Written by hand from the 2018, 2021 and 2025 papers, no draw.py plan. Composition (100): verb + preposition 26,
# adjective or noun + preposition 22, time and place 12, prepositional phrases 8, phrasal verbs 12, multi-blank and match 12, errors 8.
# Options stay in the written order, because the same paper was first given in the chat. No exact past questions.
# Line format: stem | A | B | C | D | key | why   ("//" = new line in the stem)
# Build: python3 .claude/skills/aso-mock/scripts/build.py src/tools/eng_preposition1_questions.py
VE, AN, TP, PH, PV, MB, ER = ("Verb + preposition", "Adjective or noun + preposition", "Time and place prepositions",
                              "Prepositional phrases", "Phrasal verbs", "Multi-blank and match", "Error spotting")
META = dict(
    paper="english",
    title="ASO Preposition 100",
    hub_title="Preposition 100 · fixed prepositions, phrasal verbs",
    masthead="Preposition 100",
    heading="Paper III (a) · English · Prepositions",
    tagline="100 questions on <b>one topic</b>:<br>the small word that must follow the big one.",
    key="aso-english-preposition-1",
    code="PRP1",
    link_title="Preposition 100 · fixed prepositions · 100",
    out="english/practice/preposition-100.html",
    minutes=45,
    seed=20261231,
    order="given",
    group="Topic sets",
    topic="prep",
    date="31 Dec 2026",
    extra_labels=[VE, AN, TP, PH, PV, MB],
    intro=[
        "Prepositions came in every ASO English paper: 9 questions in 2018, 14 in 2021 and 6 in 2025. Most of them test one thing. "
        "A certain verb, adjective or noun takes a certain preposition, and you either know the pair or you do not.",
        "This paper goes section by section: verbs first, then adjectives and nouns, time and place, set phrases, phrasal verbs, "
        "several blanks at once, and error spotting at the end. Read the word before the blank first, then the word after it.",
    ],
    bpnote={VE: "depend on, acquit of", AN: "senior to, deficient in", TP: "by, since, on, among", PH: "in spite of, in lieu of",
            PV: "call off, put out", MB: "three blanks, matching", ER: "the extra or wrong preposition"},
    weights_note="The share of each section follows how often its type was asked in the 2018, 2021 and 2025 papers. All 100 questions are new; none is copied from a past paper.",
    footer="OPSC ASO 2027 · Preposition 100 · built 31 Dec 2026 for the preposition and error correction topics of the official syllabus.",
)
S = {}
S[VE] = """
The success of the new scheme depends largely ____ the cooperation of the field staff.|in|on|at|with|B|Depend takes on. Same group: rely on, insist on, focus on.
The flood victims were deprived ____ even basic facilities for nearly a week.|from|with|of|by|C|Deprive somebody of something. Same pattern: rob of, cure of, relieve of.
Despite repeated warnings, the contractor persisted ____ using substandard material.|in|on|at|for|A|Persist in doing something. Compare: insist on.
The judge acquitted the clerk ____ all charges of corruption.|from|for|with|of|D|Acquit somebody of a charge. "Acquitted from" is the usual trap.
The Collector congratulated the team ____ completing the survey before the deadline.|for|at|on|with|C|Congratulate somebody on something. "For" is the usual trap.
The doctor advised him to abstain ____ smoking.|from|of|against|off|A|Abstain from, like refrain from: both mean to keep away.
The report attributes the delay ____ poor planning.|for|to|with|on|B|Attribute a result to its cause.
The new officer found it hard to cope ____ the heavy workload in the first month.|up|against|to|with|D|Cope with. There is no "cope up with".
The minister insisted ____ seeing the original file before signing the order.|for|on|to|in|B|Insist on + the -ing form. Compare: persist in.
The old man had been weak for months and finally died ____ pneumonia.|by|with|of|for|C|Die of a disease.
The head clerk prides himself ____ his punctuality.|on|at|of|for|A|Pride oneself on, but be proud of and take pride in.
The villagers accused the agent ____ cheating them.|for|with|about|of|D|Accuse of, but charge with.
The police charged the driver ____ rash and negligent driving.|for|of|with|on|C|Charge with, but accuse of.
All candidates must comply ____ the instructions printed on the admit card.|with|to|by|for|A|Comply with, but adhere to and abide by.
Nothing could deter her ____ pursuing higher studies.|to|from|against|of|B|Deter from + the -ing form, like prevent from and prohibit from.
The speaker dwelt ____ the importance of clean water for almost an hour.|in|at|for|on|D|Dwell on a subject = speak about it at length.
The company has invested heavily ____ solar energy.|on|for|in|at|C|Invest in, but spend on.
My grandfather prefers walking ____ cycling.|than|against|from|to|D|Prefer one thing to another, never "than".
The two sisters differ ____ each other in their choice of books.|from|to|than|against|A|Differ from, like different from.
The tribunal did not approve ____ the manner in which the inquiry was held.|for|of|with|at|B|Approve of = think it is good.
The boy apologised ____ the teacher for coming late.|with|from|to|at|C|Apologise to a person for a fault.
She confided the secret ____ her elder sister.|in|with|on|to|D|Confide in a person, but confide a secret to a person. The object "the secret" decides it.
Fresh graduates often aspire ____ senior posts without realising the work involved.|to|at|on|with|A|Aspire to something.
The guide warned the tourists ____ swimming near the river mouth.|for|against|to|with|B|Warn somebody against doing something.
This old photograph reminds me ____ my school days in Cuttack.|with|to|of|for|C|Remind somebody of something past.
During cross-examination, the witness deviated ____ his original statement.|to|of|with|from|D|Deviate from = move away from.
"""
S[AN] = """
The new recruit is still not accustomed ____ working night shifts.|with|to|for|in|B|Accustomed to + the -ing form, like used to.
Mr Das is senior ____ me by three years in service, though we are of the same age.|than|from|over|to|D|Senior, junior, superior, inferior and prior take to, never "than".
He was jealous ____ his cousin's quick promotion.|with|at|of|for|C|Jealous of, like envious of.
The manager was angry ____ the peon for leaving the office unlocked.|with|over|on|upon|A|Angry with a person, angry at a thing.
The coastal districts of Odisha are prone ____ cyclones.|for|to|with|at|B|Prone to = likely to suffer from.
The soil in this block is deficient ____ zinc.|of|with|from|in|D|Deficient in, like rich in and lacking in.
The accused pleaded not guilty ____ the charge of forgery.|for|of|to|with|C|Plead guilty or not guilty to a charge, but be found guilty of a crime.
The court found the treasurer guilty ____ misusing public funds.|of|with|for|to|A|Guilty of a crime. With plead, it is guilty to a charge.
There is no alternative ____ hard work if you want to clear this examination.|for|to|of|than|B|Alternative to something.
The section officer is well versed ____ the service rules.|with|in|at|on|B|Well versed in, like proficient in.
The retired teacher has a great passion ____ classical music.|for|to|at|in|A|Passion for, like fondness for and taste for.
There has been a sharp rise ____ the price of vegetables since last month.|of|at|in|for|C|A rise in the price. "Of" gives the amount: a rise of ten rupees.
The desert region is almost devoid ____ vegetation.|from|with|in|of|D|Devoid of = completely without.
I am not yet acquainted ____ the new leave rules.|to|of|about|with|D|Acquainted with, like familiar with.
The board is fully satisfied ____ the progress of the work.|with|for|to|in|A|Satisfied with, like pleased with and content with.
The mother remained blind ____ her son's faults.|at|of|to|in|C|Blind to = refusing to notice.
The rival candidate is popular ____ the young voters of the area.|in|to|with|for|C|Popular with people, popular for a quality.
Nobody could give a satisfactory reason ____ the clerk's long absence.|of|to|about|for|D|Reason for, but cause of.
A good administrator is not indifferent ____ public criticism.|to|for|from|at|A|Indifferent to = not caring about.
I was quite surprised ____ his rude reply.|on|at|of|from|B|Surprised at, like shocked at and amazed at.
After months of practice, the team was confident ____ winning the final.|for|at|of|to|C|Confident of + the -ing form, like sure of.
The retired judge is an authority ____ labour law.|at|of|for|on|D|An authority on a subject = an expert.
"""
S[TP] = """
The office will remain closed ____ Friday morning because of the by-election.|in|at|on|by|C|In the morning, but on Friday morning: a named day takes on.
Applications must reach the Commission ____ 30 November; those received later will be rejected.|by|until|since|within|A|By = not later than. Until is for an action that continues.
She has been working in the Secretariat ____ 2019.|for|from|in|since|D|Since + starting point, for + length of time, with the perfect tense.
Hurry up! The train will leave ____ ten minutes.|by|since|in|at|C|In ten minutes = after ten minutes from now.
The relief material was distributed ____ the four hundred families in the shelter.|between|among|along|through|B|Among for a large group, between for two.
The delegates arrived ____ Bhubaneswar late at night.|to|in|on|into|B|Arrive in a city, arrive at a smaller place. Never "arrive to".
The boy slipped on the wet edge and fell ____ the well.|onto|at|over|into|D|Into shows movement from outside to inside.
____ being a good singer, she is also a trained Odissi dancer.|Beside|Besides|Except|Despite|B|Besides = in addition to. Beside = next to.
The forest guards walked ____ the dense forest for two hours and came out on the other side.|through|between|along|among|A|Through = in at one side and out at the other.
The helicopter hovered ____ the flooded village, looking for survivors.|on|over|upon|up|B|Over = above, without touching.
____ the night of the cyclone, nearly ten thousand people were moved to shelters.|In|At|On|For|C|At night, but on the night of a particular day or event.
My uncle lives ____ 27, Station Road, Cuttack.|in|on|by|at|D|At + house number. In + city, on + road name.
"""
S[PH] = """
____ the heavy rain, the parade was held on time.|In spite|Despite of|In spite of|Despite from|C|In spite of has "of"; despite stands alone.
The meeting was postponed ____ the sudden illness of the chairman.|instead of|on account of|in place of|in favour of|B|On account of = because of.
____ the rules, no employee may hold two posts at the same time.|In accordance with|According with|In accordance to|According for|A|In accordance with, but according to.
The Under Secretary signed the letter ____ the Governor.|in behalf to|with regard to|by means of|on behalf of|D|On behalf of = for, as the representative of.
____ fire, break the glass and press the red button.|In case of|In the case for|In spite of|In course of|A|In case of = if there is.
He was granted a day's leave ____ the Sunday he had spent on election duty.|in charge of|in lieu of|in front of|by dint of|B|In lieu of = in place of.
She cleared the examination ____ sheer hard work.|in the event of|for want of|by dint of|in search of|C|By dint of = by means of (great effort).
The project was abandoned ____ funds.|by way of|in terms of|in addition to|for want of|D|For want of = because of the lack of.
"""
S[PV] = """
The match had to be ____ because of continuous rain.|called off|called on|called up|called for|A|Call off = cancel. Call for = demand, call on = visit.
The government has set up a committee to look ____ the causes of the accident.|after|upon|into|up|C|Look into = investigate. Look after = take care of.
On his doctor's advice, the captain decided to ____ smoking.|give in|give out|give away|give up|D|Give up = stop. Give in = surrender.
The old man could not make ____ what the notice said, as the print was faint.|up|out|off|over|B|Make out = manage to read or understand. Make up = invent.
The plane ____ an hour late because of dense fog.|took up|took after|took off|took over|C|Take off = leave the ground.
We cannot put ____ such indiscipline in this office any longer.|up with|up for|out with|off with|A|Put up with = tolerate.
Three prisoners broke ____ of the jail at midnight.|down|out|into|up|B|Break out of = escape from. Break into = enter by force.
She takes ____ her mother; both have the same calm nature.|over|to|off|after|D|Take after = resemble a parent. Take to = begin to like.
Firefighters took three hours to ____ the blaze at the market.|put off|put on|put out|put up|C|Put out = extinguish. Put off = postpone.
The teacher asked the class to ____ the difficult words in a dictionary.|look up|look into|look after|look over|A|Look up = search for in a dictionary or list.
The proposal was ____ by the board because it was too costly.|turned up|turned out|turned on|turned down|D|Turn down = reject. Turn up = appear.
After months of drought, the village has run ____ drinking water.|out from|out of|over to|away with|B|Run out of = have none left.
"""
S[MB] = """
She was born ____ Puri ____ a cold morning ____ January.|at, in, on|in, on, in|in, in, of|at, on, at|B|In a town, on a particular morning, in a month.
The Collector thanked the volunteers ____ their help and presented them ____ certificates.|for, with|on, by|for, to|of, with|A|Thank for; present somebody with something (but present something to somebody).
He is entitled ____ a pension, but he has not yet applied ____ it ____ the department.|for, to, in|to, to, for|to, for, to|for, for, with|C|Entitled to; apply for a thing, apply to an authority.
The boy is good ____ mathematics but weak ____ English.|in, for|for, in|with, at|at, in|D|Good at and weak in.
I agree ____ you ____ this point, but I cannot agree ____ your proposal.|to, in, with|with, to, on|to, on, with|with, on, to|D|Agree with a person, on a point, to a proposal.
The dispute ____ the two States ____ the sharing of river water was referred ____ a tribunal.|among, for, with|between, over, to|among, on, to|between, of, for|B|Between two, a dispute over something, refer to a body.
He was admitted ____ hospital ____ Monday and operated ____ the next day.|to, on, upon|in, in, on|at, on, for|to, at, on|A|Admitted to, on Monday, operate on or upon a patient.
Write your answers ____ ink, not ____ a pencil.|with, in|by, with|in, with|in, by|C|In ink (the material), with a pencil (the tool).
The snake was killed ____ the gardener ____ a stick.|with, by|by, with|from, by|by, from|B|By the doer, with the instrument.
Match the words with their prepositions.//Words: (I) Capable (II) Inferior (III) Refrain (IV) Rely (V) Sympathise//Prepositions: (i) from (ii) with (iii) of (iv) on (v) to|I-iii, II-i, III-v, IV-iv, V-ii|I-v, II-iii, III-i, IV-ii, V-iv|I-iii, II-v, III-iv, IV-i, V-ii|I-iii, II-v, III-i, IV-iv, V-ii|D|Capable of, inferior to, refrain from, rely on, sympathise with. The style is the matching question of 2018 and 2021.
Match the words with their prepositions.//Words: (I) Adhere (II) Rich (III) Famous (IV) Beware (V) Comment//Prepositions: (i) for (ii) on (iii) to (iv) of (v) in|I-iii, II-v, III-i, IV-iv, V-ii|I-iii, II-iv, III-i, IV-v, V-ii|I-ii, II-v, III-i, IV-iv, V-iii|I-iii, II-v, III-iv, IV-i, V-ii|A|Adhere to, rich in, famous for, beware of, comment on.
____ his retirement ____ 2020, he settled ____ his village and devoted himself ____ teaching poor children, many ____ whom had never been ____ a school.|On, at, in, for, of, to|After, on, to, to, from, in|After, in, in, to, of, to|Since, in, at, with, of, to|C|After an event, in a year, settle in, devote oneself to + the -ing form, many of whom, been to a place.
"""
S[ER] = """
Identify the incorrect segment.|The committee discussed|about the new road|for nearly two hours|without reaching a decision|B|Discuss takes no preposition: "discussed the new road".
Identify the incorrect segment.|She has been living|in this colony|since the last ten years|with her parents|C|Ten years is a length of time: "for the last ten years".
Choose the correct sentence.|He is married to a doctor.|He is married with a doctor.|He married with a doctor.|He has married to a doctor.|A|Be married to a person, or marry a person with no preposition.
Improve the bracketed part: The visitors (entered into the hall) soon after the gates were opened.|entered to the hall|entered in the hall|entered at the hall|entered the hall|D|Enter a place takes no preposition. Enter into is for an agreement.
We sat down at the canteen and ordered ____ two cups of tea.|for|no preposition needed|with|of|B|The verb order takes no preposition. The noun does: place an order for tea.
Identify the incorrect segment.|Hardly any student|was able to attend|to the farewell function|held last Sunday|C|Attend a function takes no preposition. Attend to = deal with.
Choose the correct sentence.|He is junior than me in service.|This pen is superior than that one.|I prefer tea than coffee.|This cloth is inferior to that one.|D|Junior, superior, inferior and prefer all take to, never "than".
Improve the bracketed part: He is looking forward (to meet) his old classmates at the reunion.|to meeting|for meeting|in meeting|No improvement|A|In look forward to, "to" is a preposition, so the -ing form follows.
"""
Q = []
for lab in (VE, AN, TP, PH, PV, MB, ER):
    for ln in S[lab].strip().split("\n"):
        q, a, b, c, d, key, why = ln.split("|")
        kind = "match" if q.startswith("Match") else "one"
        ab = "ABCD".index(key)
        Q.append(dict(s=lab, q=q.replace("//", "\n"), o=[a, b, c, d], a=ab, e=why, k=kind))
