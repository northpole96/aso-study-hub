# English Mock 15 · full Paper III (English) on the 2021 layout, level HARD, written with the aso-mock skill (19 Dec 2026).
# User: "full english mock level hard".
# Plan: python3 .claude/skills/aso-mock/scripts/draw.py english --n 100 --seed 69296 (families and counts).
# Exact repeats: 2021 Q44, 2021 Q63, 2025 Q15 (swapped for the drawn 2025 Q58, which an older mock had used).
# First option is the right one unless a is given (then the options stay in the printed order).

META = dict(
    paper="english",
    title="ASO English Mock 15",
    hub_title="English Mock 15 · hard",
    masthead="English Mock 15",
    heading="English Paper III · Mock 15",
    tagline="100 questions on the <b>2021 layout</b>,<br>level <b>hard</b>: close options, finer rules.",
    key="aso-english-mock-2027-15",
    code="M15",
    out="english/mocks/mock-15.html",
    minutes=45,
    seed=20261219,
    order="given",
    date="19 Dec 2026",
    draw="python3 .claude/skills/aso-mock/scripts/draw.py english --n 100 --seed 69296",
    intro=[
        "This full English paper (45 minutes) follows the 2021 booklet: a mixed grammar opener of twenty, six parts of speech, "
        "eight pick-the-correct-sentence and spot-the-error questions, six mixed questions, sixteen vocabulary questions, "
        "ten prepositions, ten articles, five tenses, four rearrangements, ten agreement questions and one reading passage.",
        "It is harder than the usual mock: the wrong options are close, and many questions test an exception to a rule. "
        "Three are exact past questions (2021 Q44, 2021 Q63 and 2025 Q15); the rest are new and do not copy English Mocks 01 to 14. "
        "The passage is about tarakasi, the silver filigree of Cuttack.",
    ],
)

Q = []
def add(s, q, o, e, k="one", n=False, c=False, a=None, **x):
    d = dict(s=s, q=q, o=o, e=e, k=k, n=n, c=c, a=a); d.update(x); Q.append(d)

V, T, SV, P, AD, AR, VB, ER, SY, AN, CO, RE, PS = ("Vocabulary", "Tenses", "Subject–verb agreement", "Preposition", "Adverb",
    "Articles", "Verb", "Error spotting", "Synonyms", "Antonyms", "Comprehension", "Sentence rearrangement", "Parts of speech")
NA = "No article"
NI = "No improvement"
IMP = "Choose how the part in brackets can be improved:\n"

# ================================================================ Block 1 · mixed grammar opener (20)
add(VB, "The wooden planks of the old jetty have begun to rot, and the whole structure badly needs ____ before the rains.",
    ["repairing", "to repair", "repaired", "repair it"],
    "When a thing needs something done to it, 'need' takes an -ing form with a passive meaning: needs repairing = needs to be repaired. "
    "'Needs to repair' would mean that the jetty itself must repair something. Family: gerund or infinitive (need, want, require + -ing).")
add(AD, "The boy's kite flew ____ above the temple, and the judges praised his skill ____.",
    ["high, highly", "highly, high", "high, high", "highly, highly"],
    "'High' is the adverb of height (flew high). 'Highly' means 'very much' or 'with great approval' (praised highly). "
    "Family: two adverbs from one adjective (high / highly, late / lately, near / nearly).")
add(ER, IMP + "The Collector ordered that the main gate of the dam (was closed) to visitors until the water level fell.",
    ["be closed", "is closed", "would be closed", NI],
    "After verbs of order, demand or advice (order, insist, recommend, demand + that), the that-clause takes the bare verb: that the gate be closed. "
    "'Should be closed' is also right, but it is not among the options. Family: sentence improvement (subjunctive).", a=0)
add(P, "The village elders finally prevailed ____ the two brothers to divide the land without going to court.",
    ["upon", "over", "with", "in"],
    "'Prevail upon someone to do something' means to persuade them. 'Prevail over' means to defeat, so it cannot be followed by 'to divide'. "
    "Family: verb + preposition.")
add(VB, "After the enquiry, the careless clerk was made ____ every missing entry in the register by hand.",
    ["to rewrite", "rewrite", "rewriting", "to rewriting"],
    "In the active voice 'make' takes a bare verb (they made him rewrite), but in the passive the 'to' comes back: he was made to rewrite. "
    "Family: infinitive with and without 'to'.")
add(T, "You may go out to play only after you ____ all the sums that your teacher gave you.",
    ["have finished", "will have finished", "had finished", "would finish"],
    "In a time clause about the future (after, when, until), 'will' is not used. The present perfect stresses that the work must be complete first: after you have finished. "
    "Family: present perfect (time clauses).")
add(ER, IMP + "Since he moved to Pune two years ago, my nephew has neither (called nor wrote) to his grandparents.",
    ["called nor written", "called or written", "call nor write", NI],
    "'Has' governs both verbs, so both must be past participles: has neither called nor written. 'Wrote' is the simple past form. "
    "Family: sentence improvement (one helping verb, two main verbs).", a=0)
add(AD, "At no time during the long enquiry ____ that he had signed the false bills.",
    ["did the cashier admit", "the cashier admitted", "the cashier did admit", "admitted the cashier"],
    "'At no time' is a negative opener, so the helping verb comes before the subject: At no time did the cashier admit. "
    "Family: inversion (2025 Q8, Q11, Q21).")
add(VB, "The man you saw in the market yesterday ____ Mr Das; he has been in a hospital in Chennai since last week.",
    ["cannot have been", "must have been", "may have been", "should not have been"],
    "'Cannot have + past participle' shows that we are sure something in the past was impossible. He was in Chennai, so it was not him. "
    "'Must have been' is the opposite: a sure yes. Family: modals of deduction.")
add(P, "The fire took their house, their cattle and their savings, and the family was left bereft ____ all hope.",
    ["of", "from", "with", "by"],
    "'Bereft of' means without something that one had before. It takes 'of', like 'devoid of' and 'deprived of'. Family: adjective + preposition.")
add(ER, IMP + "The only witness (told that) he had seen a white car outside the bank at midnight.",
    ["said that", "said me that", "told to that", NI],
    "'Tell' needs a person after it (told the police that). With no person named, use 'say': said that. 'Said me' is wrong; it must be 'said to me'. "
    "Family: sentence improvement (say or tell).", a=0)
add(VB, "She joined the office as a typist in 1998, and twenty years later she went on ____ its first woman Director.",
    ["to become", "becoming", "become", "to becoming"],
    "'Go on to do' means to do something next, as a later step. 'Go on doing' means to continue the same thing. Here it is a new step: went on to become. "
    "Family: gerund or infinitive (meaning changes: stop, remember, try, go on).")
add(AD, "When the night guard passed the room at two in the morning, the worried father was still ____ awake.",
    ["wide", "widely", "wider", "width"],
    "In the fixed phrases 'wide awake' and 'wide open', 'wide' is the adverb and means 'fully'. 'Widely' means 'in many places' (widely known). "
    "Family: adverbs without -ly.")
add(P, "The ink had faded so badly that even the old postmaster could not make ____ the name on the envelope.",
    ["out", "up", "off", "over"],
    "'Make out' means to see, read or understand with difficulty. 'Make up' is to invent or to become friends again; 'make off' is to run away. Family: phrasal verbs.")
add(ER, IMP + "It is I who (is) to blame for the mistake in the voters' list, not my assistant.",
    ["am", "are", "were", NI],
    "The verb after 'who' agrees with the word that 'who' stands for. Here 'who' stands for 'I': It is I who am to blame. "
    "Family: sentence improvement (agreement after who).", a=0)
add(VB, "The experienced accountant resented ____ like a beginner by an officer who had joined only a month earlier.",
    ["being treated", "to be treated", "treating", "to treat"],
    "'Resent' takes an -ing form. The accountant did not treat anyone; he was treated, so the passive gerund is needed: being treated. "
    "Family: gerund (active and passive).")
add(T, "By the time the new airport opens in 2030, the government ____ more than two thousand crore rupees on it.",
    ["will have spent", "has spent", "will be spending", "would have spent"],
    "'By the time' + a future point asks for an action that will be complete by then: future perfect, will have spent. "
    "Note that the time clause itself stays in the present (opens). Family: future perfect.")
add(P, "The officer explained that the new pension rule does not pertain ____ those who joined service before 2005.",
    ["to", "for", "with", "on"],
    "'Pertain to' means to relate or apply to. Family: verb + preposition (like 'refer to', 'belong to').")
add(ER, IMP + "Had it not been for the alert lifeguard, the two boys (would have drowned) in the strong current.",
    ["would drown", "had drowned", "will have drowned", NI],
    "'Had it not been for …' is the third conditional without 'if': an unreal past. The main clause needs 'would have + past participle', so the sentence is already right. "
    "Family: sentence improvement (the 'no change' answer).", a=3)
add(VB, "The lock was jammed with rust, but after pulling at it for ten minutes we ____ open the gate at last.",
    ["were able to", "could", "might", "would"],
    "For success on one particular occasion in the past, use 'was / were able to' (or 'managed to'). "
    "'Could' tells of a general ability in the past (he could swim at five). Family: modals (could / was able to).")

# ================================================================ Block 2 · parts of speech (6)
POS = "Choose the correct part of speech for the word in bracket: "
add(PS, POS + "The tourist bus stopped just (outside) the temple gate.", ["Preposition", "Adverb", "Adjective", "Noun"],
    "'Outside' has an object here (the temple gate), so it is a preposition. In 'Please wait outside' it has no object and is an adverb. "
    "Family: one word, two parts of speech.")
add(PS, POS + "My grandmother has seen many (ups) and downs in her long life.", ["Noun", "Adverb", "Preposition", "Adjective"],
    "'Up' is usually an adverb or a preposition. Here it has a plural -s and follows 'many', so it is a noun. Look at the work a word does, not at its usual label. "
    "Family: one word, many parts of speech.")
add(PS, POS + "Do not try to (elbow) your way to the front of the ration queue.", ["Verb", "Noun", "Adverb", "Adjective"],
    "An elbow is a part of the arm (noun), but 'to elbow one's way' means to push, so here it is a verb. The 'to' before it is the clue. Family: noun used as a verb.")
add(PS, POS + "We rested under the banyan tree for a (while) and then climbed the last hill.", ["Noun", "Conjunction", "Adverb", "Preposition"],
    "'While' is mostly a conjunction (while I was reading). After the article 'a' it means 'a short time' and is a noun. Family: one word, two parts of speech.")
add(PS, POS + "The police found the missing boy (hiding) behind the sacks of grain.", ["Participle", "Gerund", "Infinitive", "Conjunction"],
    "'Hiding' describes the boy, so it works like an adjective: present participle. A gerund does the work of a noun, as in 'Hiding is useless'. "
    "Family: participle, gerund, infinitive (2021 'drowning man').")
add(PS, POS + "The patient's fever is (no) lower today than it was last night.", ["Adverb", "Adjective", "Pronoun", "Conjunction"],
    "'No' here modifies the comparative adjective 'lower', and a word that modifies an adjective is an adverb. In 'no fever' it goes with a noun and is an adjective. "
    "Family: one word, two parts of speech.")

# ================================================================ Block 3 · pick the correct sentence, spot the error (8)
PICK = "Choose the grammatically correct sentence:"
add(ER, PICK,
    ["He is too honest a man to take a bribe.", "He is a too honest man to take a bribe.",
     "He is too honest man to take a bribe.", "He is too an honest man to take a bribe."],
    "With too, so, as and how, the order is adverb + adjective + a/an + noun: too honest a man, so big a house. Family: word order with 'too'.")
add(ER, PICK,
    ["The file has lain on his desk since Monday.", "The file has laid on his desk since Monday.",
     "The file has lied on his desk since Monday.", "The file has lay on his desk since Monday."],
    "Lie (rest) – lay – lain. Lay (put something down) – laid – laid. Lie (tell an untruth) – lied – lied. A file rests on a desk: has lain. "
    "Family: confusing verbs (lie / lay).")
add(ER, PICK,
    ["Give the medal to whoever reaches the top first.", "Give the medal to whomever reaches the top first.",
     "Give the medal to whom reaches the top first.", "Give the medal to whoever reach the top first."],
    "The pronoun takes its form from its own clause. Here it is the subject of 'reaches', so it is 'whoever', even though 'to' stands before it. "
    "Family: pronoun case (who / whom).")
add(ER, PICK,
    ["He not only plays the tabla but also teaches it.", "He not only plays the tabla but also he teaches it.",
     "He plays not only the tabla but also teaches it.", "Not only he plays the tabla but also teaches it."],
    "The same kind of word must follow 'not only' and 'but also': plays … teaches (verb and verb). In the third sentence 'not only' is before a noun and 'but also' before a verb; "
    "the fourth needs inversion (Not only does he play). Family: paired conjunctions.")
add(ER, PICK,
    ["No other river in Odisha is as long as the Mahanadi.", "No other river in Odisha is as long than the Mahanadi.",
     "No any river in Odisha is as long as the Mahanadi.", "No other rivers in Odisha is so longer as the Mahanadi."],
    "'No other + singular noun' goes with 'as / so … as' (positive degree) or 'longer than' (comparative). The two patterns cannot be mixed. "
    "Family: degrees of comparison.")
add(ER, PICK,
    ["A cousin of mine works in the Secretariat.", "A cousin of me works in the Secretariat.",
     "A cousin of my works in the Secretariat.", "A my cousin works in the Secretariat."],
    "The double possessive is 'a / some / this + noun + of + mine, yours, his, hers, ours, theirs'. 'A' and 'my' cannot stand together before a noun. Family: possessives.")
SEG = "Identify the incorrect segment in the sentence below:\n"
add(ER, SEG + "[Not knowing] [to swim,] [the boy held on] [to the upturned boat.]",
    ["Not knowing", "to swim,", "the boy held on", "to the upturned boat."],
    "'Know' cannot take an infinitive directly. A question word must come between them: not knowing how to swim. "
    "Family: spot the error (know how to, learn how to).", a=1)
add(ER, SEG + "[Of all the villages] [hit by the flood,] [the one on the small island] [were the last to get help.]",
    ["Of all the villages", "hit by the flood,", "the one on the small island", "were the last to get help."],
    "The subject is 'the one' (one village), not 'all the villages'. A singular subject needs 'was the last to get help'. "
    "Family: spot the error (agreement; 2025 Q65–70).", a=3)

# ================================================================ Block 4 · mixed tenses, agreement, adverbs (6)
add(T, "Her eyes were red and swollen, and it was plain that she ____ for a long time before we came in.",
    ["had been crying", "has been crying", "was crying", "would be crying"],
    "An action that went on up to a past moment ('before we came in') and left a sign (red eyes) takes the past perfect continuous: had been crying. "
    "'Has been' belongs to the present. Family: perfect continuous.")
add(SV, "Repairing the broken roofs of the two primary schools ____ taken much longer than the contractor had promised.",
    ["has", "have", "are", "were"],
    "The subject is the gerund 'Repairing', not 'roofs' or 'schools'. One gerund is singular: Repairing … has taken. Family: gerund as subject (2021 Q92).")
add(AD, "He is not at all lazy; ____, he is the hardest worker in the whole section.",
    ["on the contrary", "on the other hand", "for instance", "as a result"],
    "'On the contrary' rejects the idea just mentioned (lazy) and gives the true one. 'On the other hand' adds a second, different side that is also true. "
    "Family: connectors (2025 Q22, Q33, Q52).")
add(T, "I can see from your face that you ____ with what the Chairman is saying.",
    ["disagree", "are disagreeing", "have been disagreeing", "were disagreeing"],
    "Verbs of thinking and feeling (agree, know, believe, like, want) are state verbs. They take the simple present even for this moment: you disagree. "
    "Family: simple present (state verbs).")
add(SV, "Reading aloud and learning by heart ____ two different skills, the old pandit always told his pupils.",
    ["are", "is", "was", "has been"],
    "One gerund is singular, but two gerunds that name two separate things make a plural subject; 'two different skills' confirms it: are. "
    "Family: gerund as subject.")
add(AD, "Of all the maps of the old town that have been printed so far, this is ____ the best.",
    ["by far", "very", "too", "more"],
    "'By far' (or 'much') makes a superlative stronger: by far the best. 'Very' would have to come after 'the' (the very best). Family: intensifiers.")

# ================================================================ Block 5 · vocabulary (16): synonyms 6, antonyms 5, word in a sentence 5
SW = "Choose the word nearest in meaning to: "
add(SY, SW + "PENURY", ["Destitution", "Punishment", "Repentance", "Thrift"],
    "Penury means extreme poverty; destitution means the same. 'Punishment' is the trap (penalty), and 'repentance' is penitence. "
    "Family: synonyms of single words (2021 Q43–52).")
add(SY, SW + "PLACATE", ["Appease", "Displace", "Applaud", "Provoke"],
    "To placate is to make an angry person calm, often by giving something; to appease means the same. 'Provoke' is the opposite. Family: synonyms of single words.")
add(SY, "Which two of the following words are nearest in meaning to each other?\n(I) Lenient  (II) Lethal  (III) Futile  (IV) Fatal",
    ["(I) and (III)", "(II) and (III)", "(II) and (IV)", "(I) and (IV)"],
    "Lethal and fatal both mean 'causing death'. Lenient means not strict; futile means useless. Family: pick the pair of synonyms (2021 Q50–52).", a=2)
SS = "Choose the word nearest in meaning to the word in capitals in the sentence:\n"
add(SY, SS + "She did not say a word against the plan, and the officer took her silence as TACIT approval.",
    ["implied", "grudging", "written", "hasty"],
    "Tacit means understood without being said. The clue is 'her silence'. 'Grudging' (unwilling) may be true of some approvals, but the sentence does not say so. "
    "Family: synonyms in a sentence.")
add(SY, SS + "The engineer was REPRIMANDED for leaving the pump house unlocked, but he kept his job.",
    ["rebuked", "dismissed", "transferred", "rewarded"],
    "To reprimand is to scold officially; rebuke means the same. 'He kept his job' rules out 'dismissed'. Family: synonyms in a sentence.")
add(SY, SS + "The old trader was so GULLIBLE that he gave his savings to a stranger who promised to double them in a week.",
    ["credulous", "greedy", "stubborn", "ruthless"],
    "Gullible means easily deceived; credulous means too ready to believe. 'Greedy' may tempt you because of the money, but it is not the meaning of the word. "
    "Family: synonyms in a sentence.")
AW = "Choose the word opposite in meaning to: "
add(AN, AW + "EXODUS", ["Influx", "Departure", "Excess", "Retreat"],
    "An exodus is the going out of many people at once; an influx is the coming in of many. 'Departure' is a near synonym. Family: antonyms (2021 Q44–47).")
add(AN, AW + "EXONERATE", ["Incriminate", "Acquit", "Exhaust", "Excuse"],
    "To exonerate is to clear a person of blame; to incriminate is to make a person look guilty. 'Acquit' and 'excuse' are near synonyms. Family: antonyms.")
add(AN, "Give the antonym of MILITARY:", ["Civil", "Militant", "Civility", "Coup"],
    "Exact past question (2021 Q44). 'Civil' means of ordinary citizens, not of the armed forces (civil and military officers). 'Civility' means politeness, a trap.",
    src="2021 Q44")
add(AN, AW + "INDIGENOUS", ["Foreign", "Native", "Wealthy", "Local"],
    "Indigenous means belonging naturally to a place; foreign is the opposite. 'Wealthy' is the trap for those who read it as 'indigent' (very poor). Family: antonyms.")
add(AN, AW + "DORMANT", ["Active", "Latent", "Silent", "Distant"],
    "Dormant means asleep or not active now (a dormant volcano). 'Latent' (present but hidden) is a near synonym. Family: antonyms.")
FB = "Fill in the blank with the most suitable word:\n"
add(V, FB + "The ____ findings of the research were welcomed by the academic community.",
    ["insightful", "mundane", "superficial", "abstract"],
    "Exact past question (2025 Q15). Scholars welcome findings that show deep understanding: insightful. Mundane means ordinary; superficial means shallow.",
    src="2025 Q15")
add(V, FB + "It was a ____ use of a very small budget: every rupee went where it was needed most.",
    ["judicious", "judicial", "prejudicial", "injudicious"],
    "Judicious means wise and careful. Judicial means of judges and courts; prejudicial means harmful; injudicious is the opposite of judicious. "
    "Family: word in context (look-alike words).")
add(V, FB + "The ____ old moneylender could tell at a glance which borrower would pay in time and which would never pay at all.",
    ["shrewd", "naive", "stingy", "amiable"],
    "Shrewd means quick to judge people and situations well. Naive is the opposite; stingy means unwilling to spend. Family: word in context (2025, 21 questions).")
add(V, "The officer TOOK EXCEPTION TO the remark about his staff.\nIn this sentence, the words in capitals mean:",
    ["objected strongly to", "left out on purpose", "quietly agreed with", "made a joke about"],
    "To take exception to something is to object to it or be offended by it. It is not the same as 'make an exception' (leave someone out of a rule). "
    "Family: meaning in a sentence (2018 Q65, Q96).")
add(V, FB + "The old land records were kept in so ____ a manner that it took the clerk a week to find a single file.",
    ["haphazard", "methodical", "lavish", "timely"],
    "Haphazard means without any order or plan. The clue is that one file took a week to find. Methodical is the opposite. Family: word in context.")

# ================================================================ Block 6 · prepositions (10)
FP = "Fill in the blank with the correct preposition:\n"
add(P, FP + "The two partners fell ____ over the profits, and they have not spoken to each other since.",
    ["out", "off", "through", "back"],
    "'Fall out (with someone)' means to quarrel. 'Fall off' is to become less; 'fall through' is to fail (a plan); 'fall back' is to move back. Family: phrasal verbs.")
add(P, FP + "It is incumbent ____ every officer who handles public money to keep a record of each payment.",
    ["on", "for", "to", "with"],
    "'Incumbent on (or upon) someone' means that it is their duty. Family: adjective + preposition.")
add(P, "Choose the set of prepositions that fills the blanks in order:\nThe doctor was convinced ____ the boy's honesty, sympathised ____ his mother and operated ____ him free of charge.",
    ["of, with, on", "of, for, on", "with, with, to", "about, to, on"],
    "Convinced of a fact; sympathise with a person; operate on a patient. Family: several blanks in one sentence (2018 Q78, 2021 Q7).")
add(P, FP + "Any appeal against this order must reach the Commissioner ____ thirty days of the date on the notice.",
    ["within", "by", "since", "until"],
    "'Within' + a length of time means before that time is over. 'By' needs a point of time (by 30 June), not a length. Family: prepositions of time.")
add(P, FP + "The cooperative gave each weaver a small loan to tide ____ the three lean months of the monsoon.",
    ["over", "across", "up", "off"],
    "'Tide over' means to help someone get through a difficult time. Family: phrasal verbs.")
add(P, FP + "No amount of money can atone ____ the harm that the factory has done to the river.",
    ["for", "to", "with", "of"],
    "'Atone for' means to make up for a wrong. Family: verb + preposition.")
add(P, "Choose the set of prepositions that fills the blanks in order:\n____ the age of ten he was apprenticed ____ a potter, and ____ the time he was twenty he was making pots ____ great skill.",
    ["At, to, by, with", "In, with, by, by", "At, for, in, with", "On, to, till, with"],
    "At the age of; apprenticed to a master; by the time (= not later than); with great skill (manner). Family: several blanks in one sentence.")
add(P, FP + "The hill town of Koraput stands nearly nine hundred metres ____ sea level, so its nights are cool.",
    ["above", "over", "on", "up"],
    "Height is measured 'above' or 'below' a fixed level: above sea level, below zero. 'Over' is not used in this sense. Family: prepositions of place.")
add(P, FP + "Having given his word before the whole village, the headman could not go back ____ it.",
    ["on", "from", "to", "with"],
    "'Go back on one's word' means to break a promise. 'Go back to' is to return to a place. Family: phrasal verbs with two particles.")
add(P, FP + "Even after ten years, the widow could not reconcile herself ____ the loss of her only son.",
    ["to", "with", "for", "over"],
    "'Reconcile oneself to' means to accept something unpleasant. 'Reconcile with' is used for a person with whom one has quarrelled. Family: verb + preposition.")

# ================================================================ Block 7 · articles (10)
FA = "Fill in the blank with the correct article. Choose 'No article' if none is needed:\n"
add(AR, FA + "The guard ran after the pickpocket and caught him by ____ collar near the ticket window.",
    ["the", "a", "an", NA],
    "After 'catch / hold / take / pull someone by', the part of the body or dress takes 'the': by the collar, by the hand. Family: the (fixed patterns).")
add(AR, FA + "For a boy from a small hill village, a month at sea with the navy was ____ once-in-a-lifetime chance.",
    ["a", "an", "the", NA],
    "'Once' begins with the sound /w/, a consonant sound, so it takes 'a', though its first letter is a vowel. The same rule gives 'a one-way street'. "
    "Family: a or an by sound.")
add(AR, FA + "Some of the birds that winter in Odisha fly all the way from ____ Lake Baikal in Russia.",
    [NA, "the", "a", "an"],
    "Names of single lakes take no article: Lake Baikal, Lake Victoria. (Rivers, seas and mountain ranges do take 'the'.) Family: zero article (names of places).")
add(AR, "Fill in the blank:\nThey usually spend their holidays in ____ mountains.",
    ["the", "no article", "a", "an"],
    "Exact past question (2021 Q63). 'The mountains', 'the seaside', 'the hills' are used for a general kind of place, so 'the' is needed.",
    src="2021 Q63")
add(AR, FA + "The painter left out ____ 'U' and ____ 'M' when he wrote the word 'museum' on the board.",
    ["a, an", "an, a", "a, a", "an, an"],
    "Go by the sound of the letter's name. 'U' is said 'yoo' (consonant sound): a 'U'. 'M' is said 'em' (vowel sound): an 'M'. Family: a or an by sound (letters).")
add(AR, FA + "In the village shop, ribbon is sold by ____ metre and rice by weight.",
    ["the", "a", "an", NA],
    "With 'by' + a unit of measure, use 'the': by the metre, by the dozen, by the hour. (But 'by weight' takes no article.) Family: the (units).")
add(AR, FA + "What kind of ____ animal leaves such deep marks in the mud?",
    [NA, "an", "a", "the"],
    "After 'kind of', 'sort of' and 'type of', a singular noun takes no article: what kind of animal. Family: zero article.")
add(AR, FA + "She wore ____ heirloom necklace to ____ union meeting in Sambalpur.",
    ["an, a", "a, an", "an, an", "a, a"],
    "The 'h' in 'heirloom' is silent, so the word begins with a vowel sound: an heirloom. 'Union' begins with the sound /yu/: a union meeting. Family: a or an by sound.")
add(AR, FA + "The two old friends walked arm in ____ arm along the beach at Gopalpur.",
    [NA, "the", "an", "a"],
    "Paired phrases with a repeated noun take no article: arm in arm, hand in hand, face to face, day by day. Family: zero article (fixed phrases).")
add(AR, FA + "The new health centre is within ____ walking distance of all five villages.",
    [NA, "a", "the", "an"],
    "'Within walking distance (of)' is a fixed phrase with no article, like 'within reach' and 'within sight'. Family: zero article (fixed phrases).")

# ================================================================ Block 8 · tenses (5)
FT = "Fill in the blank with the correct form of the verb:\n"
add(T, FT + "Half the streets are dug up because the city corporation ____ new water pipes since August.",
    ["has been laying", "has been lying", "is laying", "had been laying"],
    "'Since August' with a result we see now takes the present perfect continuous. The verb is 'lay' (put down), so its -ing form is 'laying'; 'lying' comes from 'lie'. "
    "Family: perfect continuous.")
add(T, FT + "The fire surprised nobody, for the electrician ____ the owner about the old wiring twice that year.",
    ["had warned", "has warned", "warns", "would warn"],
    "The warning came before the fire, and both are past, so the earlier action takes the past perfect: had warned. Family: past perfect.")
add(T, "Choose the correct word for the blank:\n____ you need any help while I am away, please call my brother.",
    ["Should", "Would", "Might", "Had"],
    "'Should you need' is the formal form of 'If you need'. The word 'if' is dropped and 'should' comes first. Only should, were and had can open a conditional this way, and 'had' needs a past participle. "
    "Family: conditionals (2025 Q13 'Had she known').")
add(T, FT + "The main water pipe ____ last night, and by morning the whole ground floor was under water.",
    ["burst", "bursted", "has burst", "bursts"],
    "'Last night' asks for the simple past. 'Burst' does not change: burst – burst – burst (like cut, cost, put, spread). 'Bursted' is not a word. Family: simple past.")
add(T, FT + "Quick, there ____ our bus! Run, or we shall have to walk home.",
    ["goes", "is going", "has gone", "was going"],
    "Exclamations that begin with 'here' or 'there' take the simple present, even for an action going on now: There goes the bus! Here comes the train! "
    "Family: simple present (special uses).")

# ================================================================ Block 9 · rearrangement (4): small letters, no full stops
RS = "Rearrange the following parts to make a meaningful sentence:\n"
def rs(parts, right, wrong, e):
    t = RS + "\n".join("%s: %s" % (l, p) for l, p in zip("PQRS", parts))
    add(RE, t, [right] + wrong, e)
rs(["that he had once sworn never to enter", "the retired judge", "found himself invited", "to the very house"],
   "QRSP", ["QPRS", "RQSP", "SQPR"],
   "the retired judge (Q) found himself invited (R) to the very house (S) that he had once sworn never to enter (P). 'That' must follow 'house', the thing he would not enter. "
   "Family: sentence parts (2025 Q71–84).")
rs(["but that nobody had thought", "what surprised the inspector", "was not that the lock was broken", "of calling the police"],
   "QRPS", ["QPSR", "RQPS", "QRSP"],
   "what surprised the inspector (Q) was not that the lock was broken (R) but that nobody had thought (P) of calling the police (S). 'Not that … but that' is a pair, and 'thought' needs 'of'. "
   "Family: sentence parts.")
rs(["so quietly did", "that even the dog", "the thieves enter the house", "did not wake up"],
   "PRQS", ["RPQS", "PQSR", "QSPR"],
   "so quietly did (P) the thieves enter the house (R) that even the dog (Q) did not wake up (S). 'So + adverb' at the front brings 'did' before the subject (2025 Q21). "
   "Family: sentence parts.")
RP = "Rearrange the following sentences to make a meaningful paragraph:\n"
add(RE, RP + "\n".join("%s: %s" % (l, p) for l, p in zip("PQRS", [
    "the second, however, came back within a week with a polite note asking him to cut it by half",
    "he did so that very night, and it appeared in the next issue",
    "when he was nineteen, Manoj sent two short stories to a magazine in Cuttack",
    "the first was never heard of again"])),
    ["RSPQ", "RPSQ", "RSQP", "SPRQ"],
    "Manoj sends two stories (R); one is lost (S); 'the second, however' is set against the first (P); 'he did so' means he cut it by half (Q). "
    "Family: paragraph order (2025 Q85–90).")

# ================================================================ Block 10 · subject–verb agreement (10)
FV = "Fill in the blank with the correct verb:\n"
add(SV, FV + "The sound of drums and conches from the three temples ____ the whole lane before sunrise.",
    ["wakes", "wake", "have woken", "are waking"],
    "The subject is 'the sound', which is singular. The plural nouns after 'of' and 'from' do not change the verb: the sound wakes. Family: the true subject (2021 Q83–92).")
add(SV, FV + "The contractor, no less than the engineers, ____ answerable for the collapse of the bridge.",
    ["is", "are", "were", "have been"],
    "'No less than' works like 'as well as': the verb agrees with the first subject, 'the contractor': is. Family: as well as, along with, no less than.")
add(SV, FV + "Every second house in the two lanes ____ a solar panel on its roof.",
    ["has", "have", "are having", "were having"],
    "'Every second house' is many houses in meaning, but 'every' keeps the noun and the verb singular; 'its roof' shows the same: has. Family: each, every.")
add(SV, "Choose the pair of verbs that fills the blanks in order:\nA number of posts ____ still vacant, though the number of candidates ____ larger than ever.",
    ["are, is", "is, are", "are, are", "is, is"],
    "'A number of' means many and takes a plural verb; 'the number of' is one figure and takes a singular verb. Family: a number of / the number of (2025 Q20).")
add(SV, FV + "Nobody except the two watchmen ____ allowed inside the strong room after six o'clock.",
    ["is", "are", "were", "have been"],
    "Leave out the phrase 'except the two watchmen'. The subject is 'nobody', which is singular: is allowed. Family: subject + except / besides / with.")
add(SV, FV + "The crew of the fishing boat ____ quarrelling among themselves about the night watch when the storm struck.",
    ["were", "was", "is", "has been"],
    "A collective noun is singular when it acts as one body. 'Among themselves' shows that the members are thought of one by one, so the verb is plural: were. Family: collective nouns.")
add(SV, FV + "Many a cup and saucer ____ broken when the old kitchen shelf came down.",
    ["was", "were", "are", "have been"],
    "'Many a' takes a singular verb even when two nouns follow it: many a cup and saucer was broken. Family: many a (2021 Q85).")
add(SV, FV + "A black and a white cow ____ grazing near the school gate when the bell rang.",
    ["were", "was", "is", "has been"],
    "The article is repeated (a black and a white cow), so there are two cows: were. 'A black and white cow' would be one cow with two colours: was. Family: two subjects joined by 'and'.")
add(SV, FV + "The majority of the voters in this ward ____ women who work in the cashew factory.",
    ["are", "is", "was", "has been"],
    "With 'the majority of', 'most of' and 'some of', the verb agrees with the noun after 'of'. 'Voters' is plural: are. Family: few, some, most, the majority of.")
add(SV, FV + "Neither the Collector's first letter nor his two reminders ____ answered by the company.",
    ["were", "was", "is", "has been"],
    "With 'neither … nor', the verb agrees with the nearer subject, 'his two reminders', which is plural: were. Family: neither … nor (2025 Q39).")

# ================================================================ Block 11 · comprehension (5)
P1 = (
"In the narrow lanes of old Cuttack, silver is not cast but drawn. A craftsman melts a small bar of the metal and pulls it through a row of holes, each finer "
"than the last, until it becomes a wire almost as thin as a hair. He twists two such wires together, flattens them, and bends them with tweezers into "
"leaves, petals and creepers. The pieces are laid inside a stronger frame, dusted with solder and held for a few moments in a flame. If the heat is a little too "
"low, the parts fall apart; if it is a little too high, a week's work melts into a grey lump. This is tarakasi, the silver filigree for which the city has long been known.\n\n"
"Visitors who admire a finished brooch seldom ask who made it. The answer is rarely one person. One man draws the wire, another shapes it, a third joins the parts "
"and a fourth polishes them. The buyer, however, usually knows only the name of the shop.\n\n"
"The craft received a Geographical Indication tag in 2024, which means that only work made in the Cuttack area may be sold under that name. Many hoped that this would end the "
"artisans' troubles. A tag, however, can stop a cheat only if somebody checks. Machine-made pieces from other places still reach the market, and most buyers cannot tell "
"the difference until the price is mentioned. Then they usually choose the cheaper one.\n\n"
"The deeper worry lies elsewhere. A learner needs years to become a good craftsman, and during that time he earns less than a delivery boy. Few fathers in "
"the lanes now press their sons to sit beside them. Some workshops have begun to pay learners from the first month, to train young women, and to sell directly to buyers through the "
"internet. These are small steps, but they rest on a sensible idea: a craft survives not because people praise it, but because those who practise it can live by it."
)
PRE = "Read the passage on the silver filigree of Cuttack and answer the question.\n"
add(CO, PRE + "Which of the following statements is true according to the passage?",
    ["One finished piece usually passes through several hands.", "The wire is made by pouring melted silver into a mould.",
     "A learner earns well while he is being trained.", "Most buyers can spot a machine-made piece at a glance."],
    "Paragraph 2: one man draws, another shapes, a third joins and a fourth polishes. The others go against the text: silver is 'not cast but drawn', a learner earns less than a delivery boy, "
    "and most buyers cannot tell the difference. A detail question.", p=P1, g="p1")
add(CO, PRE + "Why, according to the passage, has the Geographical Indication tag not ended the artisans' troubles?",
    ["The rule helps only when someone enforces it", "The tag was given to machine-made pieces as well", "The tag has made real pieces too cheap", "The artisans refused to use the new name"],
    "Paragraph 3: 'A tag can stop a cheat only if somebody checks.' So a rule without checking is weak. A detail question in new words, as in 2025 Q96–100.",
    p=P1, g="p1")
add(CO, PRE + "The author's attitude towards the new steps taken by some workshops is best described as:",
    ["cautiously hopeful", "openly scornful", "fully satisfied", "completely indifferent"],
    "The steps are 'small' (caution), but they rest on 'a sensible idea' (approval). So the author is hopeful with care. 'Fully satisfied' is too strong. An inference question.",
    p=P1, g="p1")
add(CO, PRE + "In 'Few fathers in the lanes now press their sons to sit beside them', the word 'press' means:",
    ["urge", "squeeze", "punish", "forbid"],
    "To press someone to do something is to urge them strongly. 'Squeeze' is the everyday meaning of 'press' and is the trap. A word-meaning question.",
    p=P1, g="p1")
add(CO, PRE + "Which is the most suitable title for the passage?",
    ["Tarakasi: A Craft That Needs More Than Praise", "How Silver Wire Is Drawn and Joined", "The Famous Jewellery Shops of Cuttack", "Why Machines Make Better Jewellery"],
    "The title must cover the whole passage: the skill, the troubles and the last line, that a craft lives only if its makers can live by it. 'How Silver Wire Is Drawn' covers only paragraph 1. A title question.",
    p=P1, g="p1")
