# English Mock 13 · full Paper III (English) on the 2021 layout, written with the aso-mock skill (5 Dec 2026).
# User: "100 question english mock, all kinds of questions, no repetition, an exam-like mock".
# Plan: python3 .claude/skills/aso-mock/scripts/draw.py english --n 100 --seed 1305 (families and counts).
# Exact repeats: 2025 Q7, 2025 Q59 (swapped for Q58, already used in Mock 08), 2021 Q51.
# First option is the right one unless a is given (then the options stay in the printed order).

META = dict(
    paper="english",
    title="ASO English Mock 13",
    hub_title="English Mock 13",
    masthead="English Mock 13",
    heading="English Paper III · Mock 13",
    tagline="100 questions on the <b>2021 layout</b>,<br>every kind of question, no old question repeated.",
    key="aso-english-mock-2027-13",
    code="M13",
    out="ASO-English-Mock-Test-2027-13.html",
    minutes=45,
    seed=20261205,
    order="given",
    date="5 Dec 2026",
    draw="python3 .claude/skills/aso-mock/scripts/draw.py english --n 100 --seed 1305",
    intro=[
        "This full English paper (45 minutes) follows the 2021 booklet: a mixed grammar opener of twenty, six parts of speech, "
        "eight pick-the-correct-sentence and spot-the-error questions, six mixed questions, sixteen vocabulary questions, "
        "ten prepositions, ten articles, five tenses, four rearrangements, ten agreement questions and one reading passage.",
        "Every kind of question in the syllabus is here, and none of them is a copy of a question in English Mocks 01 to 12. "
        "Three are exact past questions (2025 Q7, 2025 Q59 and 2021 Q51). The passage is about the Rath Yatra of Puri.",
    ],
)

Q = []
def add(s, q, o, e, k="one", n=False, c=False, a=None, **x):
    d = dict(s=s, q=q, o=o, e=e, k=k, n=n, c=c, a=a); d.update(x); Q.append(d)

V, T, SV, P, AD, AR, VB, ER, SY, AN, CO, RE, PS = ("Vocabulary", "Tenses", "Subject–verb agreement", "Preposition", "Adverb",
    "Articles", "Verb", "Error spotting", "Synonyms", "Antonyms", "Comprehension", "Sentence rearrangement", "Parts of speech")
NA = "No article"
NI = "No improvement"
IMP = "Choose how the part in brackets can be improved. If no change is needed, choose 'No improvement'.\n"
PASV = "Choose the correct passive form: "

# ================================================================ Block 1 · mixed grammar opener (20)
add(VB, PASV + "The workers will complete the bridge before the monsoon sets in.",
    ["The bridge will be completed by the workers before the monsoon sets in.",
     "The bridge will complete by the workers before the monsoon sets in.",
     "The bridge is completed by the workers before the monsoon sets in.",
     "The bridge would have completed by the workers before the monsoon sets in."],
    "A future active (will complete) becomes 'will be + past participle': will be completed. The object (the bridge) moves to the front. "
    "Family: voice (passive of tenses).")
add(AD, "The tea was ____ hot for the child to drink, so her mother let it cool for a while.",
    ["too", "very", "so", "much"],
    "'Too … to' means 'more than is allowed or good': too hot to drink. 'Very hot to drink' and 'so hot to drink' do not fit the pattern. "
    "Family: adverbs of degree (too, very, so, enough).")
add(T, "Had the doctor reached the village a little earlier, the injured farmer ____ saved.",
    ["would have been", "would be", "will be", "was"],
    "'Had + past participle' opens a third-type (impossible past) if-sentence. The result part needs 'would have + past participle': would have been saved. "
    "Family: conditionals (type 3 with inversion).")
add(P, "The team will carry ____ a survey of the damaged houses next week and send its report to the Collector.",
    ["out", "off", "up", "down"],
    "'Carry out' means to do or complete a task (carry out a survey, an order, a plan). 'Carry on' means to continue. Family: phrasal verbs.")
add(VB, "When I was a boy, I ____ swim across this river in ten minutes, but now I cannot do it even once.",
    ["could", "can", "may", "shall"],
    "'Could' is the past form of 'can' and shows past ability: could swim. 'Can' belongs to the present. Family: modals (ability).")
add(ER, IMP + "The villagers (discussed about) the new road for hours before they took a decision.",
    ["discussed", "discussed on", "discussed over", "were discussing about"],
    "'Discuss' takes its object directly: discussed the new road. The extra 'about' is a common mistake. Family: sentence improvement (verbs that take no preposition).")
add(AD, "Chilika is larger than ____ lagoon in India.",
    ["any other", "any", "all other", "the other"],
    "When one thing is compared with the rest of its own group, use 'than any other + singular noun'. 'Any' alone would count Chilika against itself. "
    "Family: degrees of comparison.")
add(VB, "I regret ____ you that the interview has been postponed because the Chairman is unwell.",
    ["to inform", "informing", "inform", "to informing"],
    "'Regret to + verb' is used when we announce bad news now (I regret to inform you). 'Regret + -ing' means we feel sorry about something we did before. "
    "Family: gerund and infinitive (change of meaning).")
add(ER, IMP + "She has no time to waste, and it is no use (to cry) over what has already happened.",
    ["crying", "cry", "to crying", "cried"],
    "'It is no use / no good' is followed by a gerund: it is no use crying. Family: sentence improvement (gerund).")
add(T, "The tourists ____ the Sun Temple at this moment, so the guide cannot take your call just now.",
    ["are visiting", "visit", "visited", "have visited"],
    "'At this moment' shows an action going on now, so we use the present continuous: are visiting. Family: present continuous.")
add(P, "____ his poor health, the Principal could not attend the annual function of the college.",
    ["Owing to", "Owing", "Because", "Although"],
    "'Owing to' is a phrase preposition meaning 'because of' and is followed by a noun. 'Because' needs a clause and 'although' shows contrast. "
    "Family: phrase prepositions at the start of a sentence.")
add(ER, IMP + "My cousin told me (that where I was going) when he saw me at the station.",
    ["where I was going", "that where was I going", "where was I going", "that where I am going"],
    "An indirect question joins with the question word alone, with no 'that', and keeps the statement order: where I was going. "
    "Family: sentence improvement (word order and connectors).")
add(VB, PASV + "Switch off the lights before you leave the room.",
    ["Let the lights be switched off before you leave the room.", "The lights are switched off before you leave the room.",
     "Let the lights switched off before you leave the room.", "The lights should switch off before you leave the room."],
    "The passive of a command is made with 'Let + object + be + past participle': Let the lights be switched off. Family: voice (imperative sentences).")
add(AD, "As the evening came, the sky grew ____ and the birds flew back to their nests.",
    ["dark", "darkly", "darkness", "darkest"],
    "'Grow' here is a linking verb (it means 'become'), so it takes an adjective: grew dark. An adverb (darkly) would describe an action, not a state. "
    "Family: adjective or adverb after a verb.")
add(P, "The students protested ____ the sudden rise in hostel fees and sat outside the Principal's room.",
    ["against", "on", "at", "for"],
    "'Protest against' something is the fixed form. Family: verb + preposition.")
add(VB, PASV + "The Chairman has called an urgent meeting of the board for Monday morning.",
    ["An urgent meeting of the board has been called by the Chairman for Monday morning.",
     "An urgent meeting of the board is called by the Chairman for Monday morning.",
     "An urgent meeting of the board had been called by the Chairman for Monday morning.",
     "An urgent meeting of the board has called by the Chairman for Monday morning."],
    "The present perfect active (has called) becomes 'has been + past participle': has been called. Family: voice (perfect tenses).")
add(ER, IMP + "The old man (whose car) was stolen last night went to the police station this morning.",
    ["who's car", "whom car", "who car", NI],
    "'Whose' shows ownership, and the sentence already has it: whose car. 'Who's' means 'who is' or 'who has'. So no change is needed. "
    "Family: sentence improvement (confused words; every paper has a few 'no change' answers).", a=3)
add(VB, PASV + "The principal gave the prize to Seema at the annual function.",
    ["The prize was given to Seema by the principal at the annual function.",
     "The prize was gave to Seema by the principal at the annual function.",
     "Seema was given to the prize by the principal at the annual function.",
     "The prize is given to Seema by the principal at the annual function."],
    "The simple past active (gave) becomes 'was + past participle': was given. Keep the 'to Seema' part with the prize. Family: voice (two objects).")
add(P, "____ going by bus, the family decided to walk to the temple, as it was only a short distance away.",
    ["Instead of", "Instead", "In place", "In lieu to"],
    "'Instead of' is followed by a noun or an -ing word: instead of going. 'Instead' stands alone (Instead, we walked). Family: phrase prepositions.")
add(ER, IMP + "The shopkeeper (accused me for) stealing a pen, though I had only picked it up from the floor.",
    ["accused me of", "accused me from", "accused me with", "accused me about"],
    "'Accuse someone of' (a fault or crime) is the fixed form. Family: sentence improvement (verb + preposition).")
# ================================================================ Block 2 · parts of speech (6)
POS = "Choose the correct part of speech for the word in bracket: "
add(PS, POS + "The (hard) ground cracked in the summer heat and no seed could be sown.", ["Adjective", "Adverb", "Noun", "Verb"],
    "'Hard' describes the noun 'ground', so it is an adjective. In 'He works hard' the same word is an adverb. Family: one word, two parts of speech.")
add(PS, POS + "(After) the rain, the air in the village was cool and fresh.", ["Preposition", "Conjunction", "Adverb", "Adjective"],
    "'After' is followed by a noun phrase (the rain), so it is a preposition. In 'After the rain stopped, we left' it joins two clauses and is a conjunction. "
    "Family: one word, different parts of speech.")
add(PS, POS + "I know the man (who) lives in the house at the corner of the street.", ["Pronoun", "Conjunction", "Adjective", "Adverb"],
    "'Who' stands for 'the man' and is the subject of 'lives', so it is a relative pronoun. As a question word (Who is he?) it is an interrogative pronoun. Family: pronouns.")
add(PS, POS + "The (rising) price of onions worried every housewife in the market.", ["Participle", "Gerund", "Infinitive", "Noun"],
    "'Rising' describes the noun 'price', so it works as an adjective: it is a participle. A gerund would work as a noun (Rising early is healthy). "
    "Family: gerund, participle, infinitive.")
add(PS, POS + "(Both) the brothers of my friend have joined the army and live far from home.", ["Adjective", "Pronoun", "Conjunction", "Adverb"],
    "'Both' stands before the noun 'brothers' and tells which ones, so it is an adjective here. In 'Both of them came' it is a pronoun. Family: one word, different parts of speech.")
add(PS, POS + "The teacher knew (that) the boy was honest and gave him another chance.", ["Conjunction", "Pronoun", "Adjective", "Adverb"],
    "'That' joins the clause 'the boy was honest' to the verb 'knew', so it is a conjunction. In 'That book is mine' it is an adjective; in 'I like that' it is a pronoun. "
    "Family: one word, different parts of speech.")

# ================================================================ Block 3 · pick the correct sentence, spot the error (8)
PICK = "Choose the grammatically correct sentence:"
add(ER, PICK,
    ["This is the best novel that I have ever read.", "This is the best novel which I have ever read.",
     "This is the best novel what I have ever read.", "This is the best novel who I have ever read."],
    "After a superlative (the best, the first, the only, all) we use 'that' as the relative word, not 'which'. Family: relative pronouns.")
add(ER, PICK,
    ["He has scarcely any friends in the new town.", "He has not scarcely any friends in the new town.",
     "He hasn't scarcely no friends in the new town.", "He has scarcely no friends in the new town."],
    "'Scarcely', 'hardly' and 'barely' are already negative words. Do not add 'not' or 'no' with them: scarcely any. Family: double negatives.")
add(ER, PICK,
    ["It was such a hot day that we stayed indoors till the evening.", "It was so a hot day that we stayed indoors till the evening.",
     "It was such hot day that we stayed indoors till the evening.", "It was so hot a day as we stayed indoors till the evening."],
    "'Such a + adjective + noun' (such a hot day) goes with 'that' for a result. 'So' goes before the adjective alone (so hot a day, so hot). "
    "Family: so and such.")
add(ER, PICK,
    ["She is not only intelligent but also hardworking.", "She is not only intelligent but hardworking.",
     "She is not only intelligent and also hardworking.", "She not only is intelligent but also hardworking."],
    "'Not only' must be matched with 'but also', and the two parts must have the same form (adjective + adjective): not only intelligent but also hardworking. "
    "Family: correlatives and parallel structure.")
add(ER, PICK,
    ["The more you read, the more you learn.", "More you read, more you learn.",
     "The more you read, more you learn.", "The more you read, the most you learn."],
    "The pattern is 'the + comparative, the + comparative'. Both halves need 'the'. Family: comparatives in pairs.")
add(ER, PICK,
    ["She wore a beautiful red silk saree to the wedding.", "She wore a silk red beautiful saree to the wedding.",
     "She wore a red beautiful silk saree to the wedding.", "She wore a silk beautiful red saree to the wedding."],
    "Adjectives follow an order: opinion (beautiful), colour (red), material (silk), then the noun. Family: order of adjectives.")
SEG = "Identify the incorrect segment in the sentence below:\n"
add(ER, SEG + "[It was] [an unique] [experience for] [all of us].",
    ["It was", "an unique", "experience for", "all of us"],
    "'Unique' begins with the sound /yu/, a consonant sound, so it takes 'a': a unique experience. The rule goes by sound, not by spelling. "
    "Family: spot the error (a / an).", a=1)
add(ER, SEG + "[You must] [return the book] [until] [next Friday].",
    ["You must", "return the book", "until", "next Friday"],
    "'By' gives a last date (return it by Friday); 'until' shows how long something goes on (wait until Friday). Family: spot the error (by and until).", a=2)

# ================================================================ Block 4 · mixed tenses, agreement, adverbs (6)
add(SV, "The captain, together with two of his players, ____ called to the office of the club secretary.",
    ["was", "were", "have been", "are"],
    "'Together with' does not make the subject plural. The verb agrees with the first subject, 'the captain': was. Family: as well as, along with, together with.")
add(AD, "He ignored the doctor's advice about food and rest. ____, his illness grew worse within a week.",
    ["Hence", "Nevertheless", "Otherwise", "Likewise"],
    "The second sentence is the result of the first, so the connector of result is 'hence' (or 'therefore'). 'Nevertheless' shows contrast, 'otherwise' means 'if not', and 'likewise' means 'in the same way'. "
    "Family: adverbs as connectors.")
add(T, "Sachin Tendulkar ____ his first Test century at Manchester in 1990, when he was only seventeen years old.",
    ["scored", "has scored", "had scored", "scores"],
    "A fixed year in the past (1990) needs the simple past: scored. The present perfect cannot go with a finished time. Family: simple past.")
add(AD, "The boys listened ____ as the old fisherman told them the story of the great storm.",
    ["attentively", "attentive", "attention", "attend"],
    "The word tells how the boys listened, so we need an adverb: attentively. Family: adjective or adverb after a verb.")
add(SV, "The number of seats in the examination hall ____ limited to two hundred, so late applicants cannot be taken.",
    ["is", "are", "were being", "have been"],
    "'The number of' is singular (it names the count), so the verb is singular: is. 'A number of' would mean 'many' and take a plural verb. Family: the number of / a number of.")
add(T, "The Chief Minister ____ the cyclone shelter at Kendrapara yesterday evening and spoke to the waiting families.",
    ["visited", "has visited", "visits", "had visited"],
    "'Yesterday evening' is a finished time, so the verb is in the simple past: visited. Family: simple past.")
# ================================================================ Block 5 · vocabulary (16): synonyms 6, antonyms 5, words in a sentence 5
add(SY, "Choose the word closest in meaning to the word in bracket: The village gave (staunch) support to the school, and never missed a single meeting.",
    ["loyal and firm", "weak and slow", "secret", "costly"],
    "Staunch means strongly loyal and firm. The clue is 'never missed a single meeting'. Family: meaning of the bracketed word (2021).")
add(SY, "Choose the word closest in meaning to the word in bracket: The minister made a (fervent) appeal to the crowd, and many people wept as he spoke.",
    ["passionate", "cold", "short", "false"],
    "Fervent means full of strong feeling. The clue is that 'many people wept'. Family: meaning of the bracketed word.")
add(SY, "Choose the word closest in meaning to the word in bracket: The monk lived an (austere) life, with no furniture and only one simple meal a day.",
    ["simple and strict", "happy and busy", "rich and proud", "long and lonely"],
    "Austere means plain and strict, without comfort or show. The clue is 'no furniture and only one simple meal a day'. Family: meaning of the bracketed word.")
add(SY, "Choose the word most similar in meaning to CONCUR:", ["Agree", "Argue", "Cancel", "Observe"],
    "Concur means to agree with someone or something. Family: synonyms (2021 Q43–45).")
add(SY, "Choose the word most similar in meaning to SPORADIC:", ["Occasional", "Constant", "Violent", "Famous"],
    "Sporadic means happening now and then, not regularly: occasional. 'Constant' is the opposite. Family: synonyms.")
add(SY, "Choose the pair of words that are similar in meaning:\n(I) Gregarious (II) Quixotic (III) Sociable (IV) Discernible",
    ["(I)–(III)", "(III)–(IV)", "(II)–(IV)", "(I)–(II)"],
    "Exact past question (2021 Q51). Gregarious means fond of company, the same as sociable. Quixotic means idealistic and unrealistic.", src="2021 Q51", a=0)
add(AN, "Choose the word opposite in meaning to TEMPORARY:", ["Permanent", "Sudden", "Useful", "Common"],
    "Temporary means lasting for a short time; permanent means lasting for ever. Family: antonyms (2021 Q46–50).")
add(AN, "Choose the word opposite in meaning to SCATTER:", ["Gather", "Spread", "Break", "Throw"],
    "Scatter means to throw or send in many directions; gather means to bring together. 'Spread' is a near word. Family: antonyms.")
add(AN, "Choose the word opposite in meaning to SHALLOW:", ["Deep", "Narrow", "Calm", "Clear"],
    "Shallow means not deep; deep is the opposite. Family: antonyms.")
add(AN, "Choose the word opposite in meaning to MINORITY:", ["Majority", "Authority", "Seniority", "Community"],
    "Minority is the smaller number; majority is the larger number. The other three end in the same -ity sound and are traps. Family: antonyms.")
add(AN, "Choose the word opposite in meaning to EXTERNAL:", ["Internal", "Distant", "Open", "Visible"],
    "External means on the outside; internal means on the inside. Family: antonyms.")
add(V, "We meet ____, in June and in December, to review the progress of the work.",
    ["biannually", "annually", "weekly", "monthly"],
    "Exact past question (2025 Q7). 'Biannually' means twice a year. 'Annually' means once a year.", src="2025 Q7")
add(V, "The novel is known for its ____ style, which contrasts sharply with the author's earlier complex work.",
    ["simple", "happy", "intricate", "shallow"],
    "Exact past question (2025 Q59). The word 'contrasts' with 'complex', so the style must be simple.", src="2025 Q59")
add(V, "The old woman's ____ kindness touched everyone; she gave food and shelter to strangers and never asked anything in return.",
    ["selfless", "selfish", "careless", "greedy"],
    "Selfless means thinking of others before oneself. The clue is 'never asked anything in return'. 'Selfish' is the opposite. Family: the right word for the blank (2025).")
add(V, "In the sentence 'The squirrel began to hoard nuts for the winter', the word 'hoard' means:",
    ["store up secretly", "throw away", "eat quickly", "share with others"],
    "Hoard means to collect and keep a large store of something for later use. Family: meaning of a word in a sentence (2018).")
add(V, "In the sentence 'The driver had to pay a fine for crossing the signal', the word 'fine' means:",
    ["a penalty in money", "very thin", "of good quality", "pleasant"],
    "A word can have many meanings; the sentence decides. Here 'pay a fine' means a penalty. Family: words with many meanings.")

# ================================================================ Block 6 · prepositions (10)
add(P, "The boy is so addicted ____ mobile games that his marks have fallen in every subject this year.",
    ["to", "with", "for", "of"],
    "'Addicted to' is the fixed form, and 'to' here is a preposition (addicted to playing). Family: adjective + preposition.")
add(P, "Her answers in court were not consistent ____ the facts of the case.",
    ["with", "to", "from", "by"],
    "'Consistent with' means agreeing with. Family: adjective + preposition.")
add(P, "He is not fit ____ such a heavy job, and the doctor has asked him to avoid lifting weights.",
    ["for", "to", "at", "with"],
    "'Fit for' (a job or a purpose) is the fixed form. Family: adjective + preposition.")
add(P, "She is jealous ____ her neighbour's success and never speaks well of her.",
    ["of", "at", "with", "on"],
    "'Jealous of' someone or something is the fixed form (like 'envious of'). Family: adjective + preposition.")
add(P, "The fair is held ____ the banks of the river ____ April, and visitors ____ all over the state come ____ it.",
    ["on – in – from – to", "at – on – from – for", "in – at – of – to", "on – on – by – for"],
    "On the banks (a place along the river); in April (a month); visitors from all over the state; come to the fair. Family: several blanks in one passage (2018 and 2021).")
add(P, "After years of hard work, she succeeded ____ winning the first prize at the state level.",
    ["in", "at", "on", "for"],
    "'Succeed in' (doing something) is the fixed form. Family: verb + preposition.")
add(P, "Please wait ____ me at the gate; I shall be back in ten minutes with the tickets.",
    ["for", "to", "on", "at"],
    "'Wait for' means to stay until someone comes. 'Wait on' means to serve (a waiter waits on a guest). Family: verb + preposition.")
add(P, "The old man complained ____ the noise to the police, but nobody listened to him.",
    ["about", "at", "to", "for"],
    "'Complain about' something (and 'to' someone). Family: verb + preposition.")
add(P, "The passengers got ____ the bus at the next stop and walked the rest of the way to the temple.",
    ["off", "out", "from", "away"],
    "'Get off' a bus, train or plane; 'get out of' a car. 'Out' here would need 'of'. Family: phrasal verbs.")
add(P, "She was born ____ a rainy night in July, and her grandmother still tells the story.",
    ["on", "in", "at", "by"],
    "A particular day or part of a day takes 'on': on a rainy night, on Monday morning. 'In the night' is general. Family: prepositions of time.")

# ================================================================ Block 7 · articles (10)
AA = ["a", "an", "the", NA]
add(AR, "The boy was proud to wear ____ uniform for the first time in the Republic Day parade at the district headquarters.",
    ["a", "an", "the", NA],
    "'Uniform' begins with the sound /yu/, a consonant sound, so we say 'a uniform'. The rule goes by sound, not spelling (an umbrella, an hour). Family: a / an by sound.")
add(AR, "The old man is ____ heir to a large property, and his cousins are not happy about it.",
    ["an", "a", "the", NA],
    "The 'h' in 'heir' is silent, so the word begins with a vowel sound: an heir. Family: a / an by sound.")
add(AR, "The coach praised the young player as ____ honourable sportsman who never argued with the referee.",
    ["an", "a", "the", NA],
    "The 'h' in 'honourable' is silent, so the word begins with a vowel sound: an honourable sportsman. Family: a / an by sound.")
add(AR, "She teaches ____ Odia to the foreign students who have come to live in Bhubaneswar for a year.",
    [NA, "the", "a", "an"],
    "Names of languages take no article: teaches Odia. ('The Odia language' takes 'the' because 'language' is named.) Family: no article.")
add(AR, "The doctor told her to stay in ____ bed for a week and not to go out for any work.",
    [NA, "a", "the", "an"],
    "Some fixed phrases take no article: in bed, at school, in hospital, by bus. Family: no article.")
add(AR, "Koraput is one of ____ coldest places in Odisha, and it is crowded with visitors in winter.",
    ["the", "a", "an", NA],
    "A superlative (coldest) takes 'the'. Family: the with superlatives.")
add(AR, "____ Eastern Ghats run along the coast of Odisha and join the hills of Andhra Pradesh in the south.",
    ["The", "A", "An", NA],
    "Names of mountain ranges take 'the': the Eastern Ghats, the Himalayas, the Alps. Family: the with proper names.")
add(AR, "Both of us bought ____ same pen from the same shop on the same day.",
    ["the", "a", "an", NA],
    "'Same' is always used with 'the': the same. Family: the (fixed uses).")
add(AR, "My brother has joined ____ army and will be posted in a border area after his training.",
    ["the", "an", "a", NA],
    "The services take 'the': the army, the navy, the air force. Family: the (fixed uses).")
add(AR, "He works as ____ engineer in ____ Public Works Department, and his wife is ____ university teacher.",
    ["an – the – a", "a – the – an", "an – a – the", "the – the – a"],
    "An engineer (vowel sound); the Public Works Department (one particular department); a university teacher ('university' begins with /yu/). "
    "Family: several articles in one sentence.")

# ================================================================ Block 8 · tenses (5)
add(T, "My train ____ Bhubaneswar at 6.15 every morning, so I must reach the station by six.",
    ["leaves", "is leaving", "left", "has left"],
    "A fixed timetable or a regular action takes the simple present: leaves. Family: simple present.")
add(T, "The workers ____ on the new bridge since January, but it is still not ready for use.",
    ["have been working", "worked", "are working", "were working"],
    "'Since January' shows an action that began in the past and is still going on, so we use the present perfect continuous: have been working. "
    "Family: perfect continuous.")
add(T, "Before the guests arrived, the cook ____ all the sweets and kept them in the cool room.",
    ["had prepared", "has prepared", "prepared", "was preparing"],
    "Two past actions: the cooking came first, so the earlier one takes the past perfect: had prepared. Family: past perfect.")
add(T, "If the rain stops by evening, we ____ the temple at Lingaraj and then return home.",
    ["will visit", "would visit", "visited", "have visited"],
    "A real possibility in the future: If + present simple, will + verb. Family: conditionals (type 1).")
add(T, "At ten o'clock tomorrow morning, the Chief Minister ____ the new bridge, so the road will be closed for traffic.",
    ["will be inaugurating", "will inaugurate", "has inaugurated", "inaugurates"],
    "An action that will be in progress at a named future time takes the future continuous: will be inaugurating. Family: future continuous.")
# ================================================================ Block 9 · rearrangement (4): small letters, no full stops
RS = "Rearrange the following parts to make a meaningful sentence:\n"
def rs(parts, right, wrong, e):
    t = RS + "\n".join("%s: %s" % (l, p) for l, p in zip("PQRS", parts))
    add(RE, t, [right] + wrong, e)
rs(["their broken boats", "the fishermen of Puri", "repaired", "before the festival"],
   "QRPS", ["QPRS", "RQPS", "SQPR"],
   "the fishermen of Puri (Q) repaired (R) their broken boats (P) before the festival (S). "
   "Subject first, then the verb, then its object, and the time last. Family: sentence parts (2025).")
rs(["that the library would remain closed", "the librarian told the readers", "for the next three days", "because of the repair work"],
   "QPRS", ["QRPS", "PQRS", "QSPR"],
   "the librarian told the readers (Q) that the library would remain closed (P) for the next three days (R) because of the repair work (S). "
   "'Told the readers' needs 'that…' right after it; the reason comes last. Family: sentence parts.")
rs(["who had served the school for forty years", "the old watchman", "was the first to greet us", "at the gate"],
   "QPRS", ["QRPS", "QPSR", "PQRS"],
   "the old watchman (Q) who had served the school for forty years (P) was the first to greet us (R) at the gate (S). "
   "'Who…' describes the watchman, so it sits next to him; then the verb part and the place. Family: sentence parts.")
RP = "Rearrange the following sentences to make a meaningful paragraph:\n"
add(RE, RP + "\n".join("%s: %s" % (l, p) for l, p in zip("PQRS", [
    "the driver switched off the engine and asked us to stay quiet",
    "the bus stopped suddenly in the middle of the forest road",
    "everyone looked out to see what had happened",
    "a herd of elephants was crossing slowly in front of it"])),
    ["QRSP", "PQRS", "RQSP", "SQRP"],
    "The bus stops (Q), everyone looks out (R), the reason is seen: the herd of elephants (S), and the driver acts (P). "
    "'It' in S points back to the bus in Q, and 'what had happened' in R is answered by S. Family: paragraph rearrangement (2025).")

# ================================================================ Block 10 · subject-verb agreement (10)
add(SV, "Each of the ten pillars of the old hall ____ carved with a lotus and a pair of birds.",
    ["is", "are", "were", "have been"],
    "'Each' is singular, and the plural noun after 'of' does not change that: Each … is. Family: each, every.")
add(SV, "The teacher and the student ____ walking together in the garden when the bell rang.",
    ["were", "was", "is", "has been"],
    "Two different persons joined by 'and' make a plural subject: were walking. Family: two subjects joined by 'and'.")
add(SV, "Either of the two roads ____ you to the beach, so you need not worry about taking the wrong turn.",
    ["leads", "lead", "are leading", "have led"],
    "'Either' (one or the other of two) is singular: Either of the two roads leads. The plural noun after 'of' does not change the verb. Family: each, either, neither.")
add(SV, "The rest of the money ____ spent on books and school uniforms for the poor children of the village.",
    ["was", "were", "have been", "are"],
    "'Money' is uncountable and singular, so 'the rest of the money' takes a singular verb: was spent. With a plural noun (the rest of the boys) it is plural. "
    "Family: some, most, the rest of.")
add(SV, "Gulliver's Travels ____ a famous novel, and children all over the world still enjoy it.",
    ["is", "are", "were", "have been"],
    "The title of a single book is singular even if it looks plural: Gulliver's Travels is. Family: plural-looking singular nouns.")
add(SV, "Two-thirds of the village ____ under water after the flood, and the families moved to the school building.",
    ["was", "were", "have been", "are"],
    "With a fraction, the verb follows the noun after 'of': village (singular) takes 'was'. With 'two-thirds of the villagers' it would be 'were'. Family: fractions and portions.")
add(SV, "Every man, woman and child in the coastal villages ____ affected by the cyclone last year.",
    ["was", "were", "have been", "are"],
    "'Every' makes each noun singular, even when several are joined by 'and': Every man, woman and child was. Family: each, every.")
add(SV, "A team of doctors and nurses ____ visiting the flood camp tomorrow morning to treat the sick.",
    ["is", "are", "were", "have been"],
    "'A team' is one group, so the verb is singular: A team … is visiting. The words after 'of' do not decide the verb. Family: collective nouns.")
add(SV, "Law and order ____ the first duty of any government, and without it no work can go on.",
    ["is", "are", "were", "have been"],
    "Two words that name one idea, joined by 'and', take a singular verb: Law and order is. Family: two subjects, one idea.")
add(SV, "Many a ship ____ been lost in this stormy sea, and the old sailors still fear it.",
    ["has", "have", "were", "are"],
    "'Many a' is followed by a singular noun and a singular verb: Many a ship has been lost. Family: many a.")

# ================================================================ Block 11 · comprehension (5)
P1 = (
"The Rath Yatra of Puri is one of the oldest and biggest festivals of Odisha. It is held every year in the month of Ashadha, which falls in "
"June or July. On this day Lord Jagannath, his elder brother Balabhadra and his sister Subhadra leave the main temple and travel in three huge "
"chariots to the Gundicha temple, which stands about three kilometres away.\n\n"
"The chariots are not kept from year to year. Each year the carpenters of Puri build three new ones from special wood, and the work begins "
"weeks before the festival. The chariots are towering structures, and each one is painted in its own colours. Thousands of devotees take hold of "
"thick ropes and pull them slowly along the wide Grand Road. Many believe that a person who touches the ropes earns great merit.\n\n"
"Just before the journey begins, a rare ritual takes place. The Gajapati king of Puri, who is called the first servant of the Lord, sweeps the "
"floor of each chariot with a broom that has a golden handle. This act, called Chhera Pahanra, shows that in front of God even a king does "
"humble work and that everyone is equal.\n\n"
"The three gods stay at the Gundicha temple for nine days and then return to the main temple in a second procession. The English word "
"'juggernaut', which means a huge force that nothing can stop, is said to come from the name Jagannath, because early visitors were amazed by "
"the size of the chariots."
)
PRE = "Read the passage on the Rath Yatra and answer the question.\n"
add(CO, PRE + "How far is the Gundicha temple from the main temple, according to the passage?",
    ["About three kilometres", "About thirty kilometres", "About three hundred metres", "About thirteen kilometres"],
    "Paragraph 1: the Gundicha temple 'stands about three kilometres away'. A detail question, as in the 2025 passages.",
    p=P1, g="p1")
add(CO, PRE + "What does the sweeping of the chariots by the Gajapati king show?",
    ["That everyone is equal in front of God", "That the king owns the chariots", "That the chariots are old and dirty", "That the festival has ended"],
    "Paragraph 3 says the act 'shows that in front of God even a king does humble work and that everyone is equal'. An inference question, as in 2025.",
    p=P1, g="p1")
add(CO, PRE + "The word 'towering' in paragraph 2 is closest in meaning to:",
    ["very tall", "very old", "very costly", "very slow"],
    "The chariots are huge, and the passage later says visitors were amazed by their size. 'Towering' means very tall. A word-meaning question, as in 2025.",
    p=P1, g="p1")
add(CO, PRE + "The word 'humble' in paragraph 3 means:",
    ["not proud, simple", "very difficult", "secret", "well paid"],
    "A king doing the work of a sweeper shows he is not proud. 'Humble' means modest and simple, the opposite of proud. A word-meaning question.",
    p=P1, g="p1")
add(CO, PRE + "For how many days do the three gods stay at the Gundicha temple?",
    ["Nine days", "Three days", "Seven days", "Twenty-one days"],
    "Paragraph 4: 'The three gods stay at the Gundicha temple for nine days.' A detail question.",
    p=P1, g="p1")
