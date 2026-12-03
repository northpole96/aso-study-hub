# English Mock 12 · full Paper III (English) on the 2021 layout, written with the aso-mock skill (3 Dec 2026).
# User: "make a set of odia and english mock full". Level: moderate (the house default).
# Plan: python3 .claude/skills/aso-mock/scripts/draw.py english --n 100 --seed 31201 (families, counts and the exact repeats).
# Exact repeats: 2025 Q25, 2021 Q71, 2021 Q17 (word for word).
# First option is the right one unless a is given (then the options stay in the printed order).

META = dict(
    paper="english",
    title="ASO English Mock 12",
    hub_title="English Mock 12",
    masthead="English Mock 12",
    heading="English Paper III · Mock 12",
    tagline="100 questions on the <b>2021 layout</b>,<br>moderate level, drawn by probability.",
    key="aso-english-mock-2027-12",
    code="M12",
    out="ASO-English-Mock-Test-2027-12.html",
    minutes=45,
    seed=20261203,
    order="given",
    date="3 Dec 2026",
    draw="python3 .claude/skills/aso-mock/scripts/draw.py english --n 100 --seed 31201",
    intro=[
        "This full English paper (45 minutes) follows the 2021 booklet: a mixed grammar opener of twenty, six parts of speech, "
        "eight pick-the-correct-sentence and spot-the-error questions, six mixed questions, sixteen vocabulary questions, "
        "ten prepositions, ten articles, five tenses, four rearrangements, ten agreement questions and one reading passage.",
        "The level is moderate: one rule in each question, a known trap in half of them. Three are exact past questions "
        "(2025 Q25, 2021 Q71 and 2021 Q17). The passage is about the Chhau dance of Mayurbhanj.",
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
add(VB, PASV + "The teacher is explaining the lesson to the students.",
    ["The lesson is being explained to the students by the teacher.", "The lesson is explained to the students by the teacher.",
     "The lesson has been explained to the students by the teacher.", "The lesson was being explained to the students by the teacher."],
    "A present continuous active (is explaining) becomes 'is being + past participle' in the passive: is being explained. "
    "Plain 'is explained' loses the 'going on now' sense. Family: voice (2025 passive questions).")
add(VB, PASV + "Why did the committee reject my application?",
    ["Why was my application rejected by the committee?", "Why is my application rejected by the committee?",
     "Why my application was rejected by the committee?", "Why was rejected my application by the committee?"],
    "A 'Why' question keeps its question order in the passive: Why + was + object + past participle + by the doer. The tense stays simple past. Family: voice.")
add(VB, PASV + "They will hold the meeting in the town hall.",
    ["The meeting will be held in the town hall.", "The meeting will held in the town hall.",
     "The meeting would be held in the town hall.", "The meeting will be holding in the town hall."],
    "Future simple passive = will be + past participle: will be held. 'Will held' misses 'be'. 'Would' changes the tense. Family: voice.")
add(VB, "You ____ smoke at the petrol pump; it is strictly against the rules and can cause a fire.",
    ["must not", "need not", "would not", "did not"],
    "A strong ban is 'must not'. 'Need not' means it is not necessary (permission), which is the opposite idea. "
    "Family: modals (prohibition and need).")
add(VB, "The old man gave up ____ after the doctor warned him about his lungs, and now he walks every morning.",
    ["smoking", "to smoke", "smoke", "smoked"],
    "'Give up' (stop) is followed by a gerund: gave up smoking. Others like it: avoid, enjoy, finish, practise, mind, keep. Family: gerund and infinitive (2025).")
add(VB, "The doctor advised him ____ sweets for a month because his sugar level was high.",
    ["to avoid", "avoid", "avoiding", "for avoiding"],
    "'Advise someone + to-infinitive': advised him to avoid. 'Advised him avoid' drops the 'to'; 'avoiding' would need 'against' (advised against eating). "
    "Family: gerund and infinitive.")
add(T, "By the time the police reached the spot, the thief ____ through the back door.",
    ["had escaped", "has escaped", "would escape", "is escaping"],
    "Two past actions, and the escape came first, so the earlier one takes the past perfect: had escaped. "
    "Family: past perfect (2025 Q10, Q27).")
add(T, "If only I ____ the answer, I could help you with this question.",
    ["knew", "know", "will know", "have known"],
    "'If only' for a present wish that is not true takes the simple past: If only I knew (but I do not). "
    "The 'could help' in the main part confirms the unreal present. Family: wish and unreal past (2018, 2025).")
add(AD, "The road was blocked by a fallen tree; ____, we reached the station on time by taking the lane behind the school.",
    ["nevertheless", "therefore", "moreover", "besides"],
    "The second part goes against what we expect from the first (a blocked road, yet on time), so the connector of contrast is 'nevertheless'. "
    "'Therefore' gives a result, and 'moreover' and 'besides' add a point. Family: adverbs as connectors.")
add(AD, "This year's flood was ____ worse than last year's, and many more villages went under water.",
    ["much", "very", "more", "most"],
    "A comparative (worse) is strengthened with 'much', 'far' or 'a lot', not 'very' (very good, but much better). "
    "'More worse' is a double comparative. Family: adverbs of degree (2025).")
add(AD, "The nurse spoke ____ to the frightened child and slowly took her out of the dark room.",
    ["gently", "gentle", "gentleness", "more gentle"],
    "'Spoke' is an action, so it needs an adverb to say how: gently. 'Gentle' is an adjective and would describe a noun. Family: adjective or adverb.")
add(P, "The farmers have decided to rely ____ the new canal rather than on the rains.",
    ["on", "at", "with", "to"],
    "'Rely on' is a fixed pair (like depend on, count on). The second 'on' in the sentence also helps. Family: fixed verb + preposition (2025).")
add(P, "Our team is superior ____ theirs in every department, so we expect an easy win.",
    ["to", "than", "from", "over"],
    "Words ending in -or that come from Latin (superior, inferior, senior, junior, prior) take 'to', never 'than'. Family: fixed adjective + preposition (2021).")
add(P, "The sports meet was put off ____ the heavy rain that lasted the whole week.",
    ["on account of", "in spite of", "instead of", "in place of"],
    "Rain is the reason, so 'on account of' (because of). 'In spite of' means 'although there was rain', which the sentence does not say. Family: phrase prepositions.")
add(P, "He was born ____ the 14th of April, 1990, in a small village near Balasore.",
    ["on", "in", "at", "by"],
    "A particular date takes 'on' (on the 14th of April), a month or year alone takes 'in' (in April, in 1990). Family: prepositions of time (2021).")
add(ER, IMP + "The price of vegetables (have gone) up since the festival, and the poor are hit the hardest.",
    ["has gone", "have been gone", "are going", NI],
    "The subject is 'the price' (singular), not 'vegetables': has gone. The plural noun after 'of' misleads. Family: sentence improvement (2021 Q12–16).")
add(ER, IMP + "I have been working in this bank (since five years) and I like it.",
    ["for five years", "from five years", "before five years", NI],
    "'Since' goes with a starting point (since 2019), 'for' goes with a length of time (for five years). Family: sentence improvement and since/for.")
add(ER, IMP + "My cousin is (more taller) than I am, though she is two years younger.",
    ["taller", "more tall", "the taller", NI],
    "'Taller' is already a comparative (-er); 'more' must not be added. Family: sentence improvement (double comparative).")
add(ER, IMP + "The manager insisted (to pay) the bill himself, although we had offered to share it.",
    ["on paying", "for paying", "paying", NI],
    "'Insist' takes 'on' and then a gerund: insisted on paying. 'Insisted to pay' is a common error. Family: sentence improvement.")
add(ER, IMP + "The committee (has decided) to meet again on Friday to settle the matter.",
    ["were decided", "has been decide", "is decided", NI],
    "A committee acting as one body takes a singular verb: has decided. The sentence is already right, so no change is needed. "
    "Every paper has a few 'no change' answers.", a=3)

# ================================================================ Block 2 · parts of speech (6)
POS = "Choose the correct part of speech for the word in bracket: "
add(PS, POS + "He ran (fast) to catch the last bus.", ["Adverb", "Adjective", "Noun", "Preposition"],
    "'Fast' tells how he ran, so it is an adverb here. In 'a fast train' the same word is an adjective. Family: parts of speech (2021 Q17–22).")
add(PS, POS + "The (early) bird catches the worm.", ["Adjective", "Adverb", "Noun", "Verb"],
    "'Early' describes the noun 'bird', so it is an adjective. In 'He came early' it would be an adverb. Family: words that are both adjective and adverb.")
add(PS, POS + "(Walking) is a good exercise for old people.", ["Gerund", "Participle", "Infinitive", "Adjective"],
    "An -ing word that works as a noun (here the subject) is a gerund. A participle works as an adjective or part of a verb. Family: gerund, participle, infinitive.")
add(PS, POS + "I shall finish this work (before) you return from the market.", ["Conjunction", "Preposition", "Adverb", "Adjective"],
    "Here 'before' is followed by a clause (you return), so it is a conjunction. With a noun (before noon) it is a preposition; alone (I have seen it before) it is an adverb. Family: one word, different parts of speech.")
add(PS, POS + "Everyone (but) Ravi was present at the meeting.", ["Preposition", "Conjunction", "Adverb", "Adjective"],
    "Here 'but' means 'except' and is followed by a noun, so it is a preposition. In 'He tried but failed', it joins two verbs and is a conjunction. Family: one word, different parts of speech.")
add(PS, "Choose the correct part of speech for the words in bracket: She (as well as) her sister is engaged.",
    ["Conjunction", "Preposition", "Adjective", "Adverb"],
    "Exact past question (2021 Q17). 'As well as' joins two nouns of equal rank, like 'and', so it is a conjunction.", src="2021 Q17")

# ================================================================ Block 3 · pick the correct sentence, spot the error (8)
PICK = "Choose the grammatically correct sentence:"
add(ER, PICK,
    ["I congratulate you on your success.", "I congratulate you for your success.", "I congratulate to you on your success.", "I congratulate you by your success."],
    "'Congratulate' takes the person directly (no 'to') and then 'on' the achievement: congratulate you on your success. Family: fixed verb + preposition in a sentence (2021 pick-correct).")
add(ER, PICK,
    ["The teacher gave us some advice about the exam.", "The teacher gave us some advices about the exam.",
     "The teacher gave us an advice about the exam.", "The teacher gave us many advice about the exam."],
    "'Advice' is uncountable: no 'an', no plural, and 'some' (not 'many'). A piece of advice is the way to count it. Family: uncountable nouns.")
add(ER, PICK,
    ["He asked me whether I had seen the film.", "He asked me that whether I had seen the film.", "He asked me whether had I seen the film.", "He asked me whether did I see the film."],
    "After 'whether' the order is that of a statement (subject first): whether I had seen. The question order (had I, did I) is wrong here. Family: sentence order.")
add(ER, PICK,
    ["This is the more beautiful of the two temples.", "This is the most beautiful of the two temples.", "This is the beautifullest of the two temples.", "This is more beautiful of the two temples."],
    "Between two things use the comparative with 'the': the more beautiful of the two. The superlative (most) is for three or more. Family: degrees of comparison.")
add(ER, PICK,
    ["I would rather walk than wait for the bus.", "I would rather walk than to wait for the bus.", "I would rather to walk than wait for the bus.", "I would rather walking than wait for the bus."],
    "'Would rather' is followed by the bare verb on both sides: would rather walk than wait. No 'to' and no -ing. Family: bare infinitive after modals.")
add(ER, PICK,
    ["She is married to a doctor.", "She is married with a doctor.", "She is married by a doctor.", "She is married a doctor."],
    "'Married to' someone is the fixed form (also: engaged to, related to). 'Marry' alone takes no preposition: She married a doctor. Family: fixed verb + preposition in a sentence.")
SEG = "Identify the incorrect segment in the sentence below:\n"
add(ER, SEG + "I [have seen] this film [last year] with [my cousins] at [the new theatre].",
    ["have seen", "last year", "my cousins", "the new theatre"],
    "A definite past time (last year) needs the simple past: I saw this film last year. The present perfect cannot go with a finished time word. Family: spot the error (tense).", a=0)
add(ER, SEG + "[Though] the road was bad, [but] we reached [the village] [before dark].",
    ["Though", "but", "the village", "before dark"],
    "'Though … but' is a double link. Use either 'Though the road was bad, we reached…' or 'The road was bad, but we reached…'. Family: spot the error (connectors).", a=1)

# ================================================================ Block 4 · mixed tenses, agreement, adverbs (6)
add(T, "If it rains tomorrow, I ____ my umbrella.",
    ["will bring", "brings", "was bringing", "be bringing"],
    "Exact past question (2025 Q25). First conditional: if + present, will + verb.", src="2025 Q25")
add(T, "The Sun ____ in the east and sets in the west.",
    ["rises", "rose", "is rising", "has risen"],
    "A fact that is always true takes the simple present: rises. Family: simple present for general truths.")
add(SV, "Every one of the houses near the river ____ damaged in the flood last August.",
    ["was", "were", "are", "have been"],
    "'Every one' is singular, and 'of the houses' does not change that. Last August is past, so: was. Family: each and every (2018, 2025).")
add(SV, "Physics ____ taught in the second period, and the students like it very much.",
    ["is", "are", "were", "have been"],
    "Names of subjects that end in -s (physics, mathematics, economics, politics) are singular. Family: singular subjects with a plural look.")
add(AD, "Hurry up ____ you will miss the train, and then you will have to wait four hours.",
    ["or", "and", "but", "so"],
    "A command followed by a bad result takes 'or' (otherwise): Hurry up, or you will miss it. 'And' would be right for a good result (Work hard and you will pass). Family: connectors.")
add(AD, "Under no circumstances ____ the gate of the school be left open after the evening bell.",
    ["should", "should not", "is", "does"],
    "A sentence that starts with 'Under no circumstances' has a negative already, so the helping verb comes before the subject without another 'not'. "
    "Here the subject 'the gate' follows 'should'. Family: inversion after a negative opener (2025).")

# ================================================================ Block 5 · vocabulary (16): synonyms 6, antonyms 5, words in a sentence 5
add(SY, "Choose the word most similar in meaning to OBSOLETE:", ["Outdated", "Rough", "Hidden", "Fragile"],
    "Obsolete means no longer in use because something newer has taken its place: outdated. Family: synonyms (2021 Q43–45).")
add(SY, "Choose the word most similar in meaning to PERPLEXED:", ["Puzzled", "Pleased", "Punished", "Prepared"],
    "Perplexed means confused, not knowing what to do or think: puzzled. The other three are sound traps that start with 'P'. Family: synonyms.")
add(SY, "Choose the word most similar in meaning to BENEVOLENT:", ["Kind", "Brave", "Proud", "Wise"],
    "Benevolent (bene = good, volent = wishing) means kind and wishing well to others. Family: synonyms.")
add(SY, "Choose the word closest in meaning to the word in bracket: The minister gave an (evasive) reply to the reporters and moved on to the next question.",
    ["indirect, avoiding the point", "clear and brief", "angry and loud", "long and detailed"],
    "Evasive means avoiding a direct answer. The clue is that he 'moved on'. Family: meaning of the bracketed word (2021 Q41–42).")
add(SY, "Choose the word closest in meaning to the word in bracket: The old man's (taciturn) nature kept him from saying much at family gatherings.",
    ["speaking very little", "very proud", "quick to anger", "fond of jokes"],
    "Taciturn means saying little by habit. The clue is 'kept him from saying much'. Family: meaning of the bracketed word.")
add(SY, "Choose the word closest in meaning to the word in bracket: The shopkeeper was (adamant) that he would not lower the price even for a regular customer.",
    ["unwilling to change his mind", "sad", "afraid", "very glad"],
    "Adamant means firm and not ready to change one's mind. The clue is 'would not lower the price'. Family: meaning of the bracketed word.")
add(AN, "Choose the word opposite in meaning to FEEBLE:", ["Strong", "Slow", "Sick", "Weary"],
    "Feeble means weak, without strength; strong is the opposite. Family: antonyms (2021 Q46–50).")
add(AN, "Choose the word opposite in meaning to DILIGENT:", ["Lazy", "Clever", "Weak", "Quiet"],
    "Diligent means hard-working and careful; lazy is the opposite. Family: antonyms.")
add(AN, "Choose the word opposite in meaning to VICE:", ["Virtue", "Crime", "Sin", "Fault"],
    "Vice is a bad habit or evil; virtue is a good quality. The other three are close to vice, not opposite. Family: antonyms (2021).")
add(AN, "Choose the word opposite in meaning to GLOOMY:", ["Cheerful", "Dark", "Quiet", "Heavy"],
    "Gloomy means sad or dark in mood; cheerful is the opposite. Family: antonyms.")
add(AN, "Choose the word opposite in meaning to HASTY:", ["Cautious", "Quick", "Rare", "Clever"],
    "Hasty means done too quickly, without thought; cautious means careful. 'Quick' is a near word. Family: antonyms.")
add(V, "The chairman's ____ speech bored the audience; it went on for two hours without a single new idea.",
    ["tedious", "lucid", "concise", "brisk"],
    "Two hours and no new idea show the speech was long and dull: tedious. Lucid means clear and concise means short, both opposite to what the sentence says. "
    "Family: the clue word sits in the sentence (2025 Q50–59).")
add(V, "Unlike her ____ sister, who never lost heart, Rina gave up at the first failure.",
    ["tenacious", "timid", "careless", "fickle"],
    "'Unlike' sets two sisters against each other. Rina gave up, so the other sister held on: tenacious (holding firmly to a goal). Family: contrast clue (2025).")
add(V, "The cashier was so ____ that he returned the extra ten rupees the customer had paid by mistake.",
    ["scrupulous", "reckless", "stubborn", "greedy"],
    "Returning extra money shows he was very careful about what is right: scrupulous. Family: context word.")
add(V, "After the long march in the hot sun, the travellers were ____ and fell asleep as soon as they sat down.",
    ["exhausted", "exhilarated", "elated", "vigilant"],
    "Falling asleep at once shows great tiredness: exhausted. 'Exhilarated' and 'elated' mean very happy and 'vigilant' means watchful. Family: context word (2025).")
add(V, "Choose the meaning of the word in bracket: The judge showed great (leniency) towards the boy, who was a first-time offender.",
    ["mercy", "anger", "delay", "interest"],
    "Leniency means being gentle in punishing; the clue is 'first-time offender'. Family: word meaning (2018 Q65, Q84).")
# ================================================================ Block 6 · prepositions (10)
add(P, "The jury found him guilty ____ murder after a trial of three weeks.", ["of", "for", "with", "in"],
    "'Guilty of' a crime; 'accused of' also takes 'of'. Family: fixed adjective + preposition.")
add(P, "The teacher was angry ____ the boys ____ their carelessness in the laboratory.",
    ["with – at", "at – with", "to – for", "on – at"],
    "'Angry with' a person, 'angry at' (or about) a thing. Family: multi-blank prepositions (2021).")
add(P, "The minister is accustomed ____ addressing large crowds, so he did not feel nervous.", ["to", "with", "for", "at"],
    "'Accustomed to' + gerund (the 'to' is a preposition). Family: fixed adjective + preposition.")
add(P, "He took ____ the family business after his father's death and soon made it bigger.", ["over", "off", "away", "out"],
    "'Take over' means to begin to control or run something. 'Take off' is to remove or rise (a plane). Family: phrasal verbs (2021).")
add(P, "She was blamed ____ the failure of the project, though the fault was not hers.", ["for", "of", "on", "with"],
    "'Blame someone for something'; 'blame something on someone'. Here a person is blamed, so 'for'. Family: fixed verb + preposition.")
add(P, "The train from Puri will arrive ____ ten minutes, so please be ready on the platform.", ["in", "on", "at", "by"],
    "'In ten minutes' means ten minutes from now. 'By' would give a deadline (by 5 p.m.). Family: prepositions of time.")
add(P, "The orphan boy was brought ____ by his uncle and sent to the village school.", ["up", "out", "in", "off"],
    "'Bring up' means to raise a child. 'Bring out' is to publish. Family: phrasal verbs.")
add(P, "He has been living in Bhubaneswar ____ 2012 and has never visited his village.", ["since", "for", "from", "by"],
    "'Since' goes with a fixed starting point (2012). 'For' needs a length (for ten years). Family: since/for (2021).")
add(P, "He is very keen ____ learning the Odia language and reads a page of the newspaper every day.", ["on", "for", "at", "of"],
    "'Keen on' (also 'keen to'). Family: fixed adjective + preposition.")
add(P, "The old lady is suffering ____ high blood pressure and must take her medicine on time.", ["from", "of", "with", "by"],
    "'Suffer from' an illness. Family: fixed verb + preposition.")

# ================================================================ Block 7 · articles (10)
add(AR, "I haven't seen him in ____ five years.", [NA, "the", "a", "an"],
    "Exact past question (2021 Q71). 'In five years' has no article before the number.", src="2021 Q71")
add(AR, "____ Ganga is the holiest river for Hindus, and millions bathe in it every year.", ["The", "A", "An", NA],
    "Names of rivers take 'the': the Ganga, the Mahanadi. Family: the with proper names (2021).")
add(AR, "My uncle is ____ electrician in the railway workshop at Khurda.", ["an", "a", "the", NA],
    "'Electrician' starts with a vowel sound, so 'an'. Family: a or an by sound.")
add(AR, "We stayed at ____ home all day because of the heavy rain and the flooded road.", [NA, "the", "a", "an"],
    "'At home', 'at work', 'by bus', 'at night' are fixed phrases without an article. Family: zero article.")
add(AR, "There is ____ milk in the pot; you can make a cup of tea for one person.", ["a little", "little", "a few", "few"],
    "'A little' means some, enough for a use. 'Little' means almost none, and 'few' or 'a few' go only with countable nouns. Family: determiners.")
add(AR, "The government has promised to build free houses for ____ poor in the coastal villages.", ["the", "a", "an", NA],
    "'The' + adjective names a whole group of people: the poor, the rich, the old. Family: the with a group.")
add(AR, "My sister wants to become ____ doctor and serve the poor in the hill villages.", ["a", "an", "the", NA],
    "'Doctor' starts with a consonant sound, and a job is mentioned for the first time: a doctor. Family: a or an.")
add(AR, "He has climbed ____ Mount Kanchenjunga twice, and now he plans to go to Everest.", [NA, "the", "a", "an"],
    "A single mountain (Mount Kanchenjunga) takes no article; a range takes 'the' (the Himalayas, the Alps). Family: zero article with names.")
add(AR, "What ____ beautiful flower this is! I have never seen one like it.", ["a", "an", "the", NA],
    "In an exclamation, 'what' is followed by 'a' with a singular countable noun: What a beautiful flower. Family: a or an.")
add(AR, "He is ____ only son of a poor farmer, and the whole village is proud of him.", ["the", "a", "an", NA],
    "'Only' means one of its kind, which makes it definite: the only son. Family: the with 'only', 'first', 'same'.")

# ================================================================ Block 8 · tenses (5)
add(T, "If I ____ the lottery, I would build a free school in my village.",
    ["won", "win", "will win", "had won"],
    "Type 2 (unreal present): if + simple past, would + verb. Family: conditionals (2018 Q93, 2025 Q13, Q38).")
add(T, "If the doctor had arrived earlier, the patient ____.",
    ["would have survived", "would survive", "will survive", "had survived"],
    "Type 3 (unreal past): if + past perfect, would have + past participle. Family: conditionals.")
add(T, "He wishes he ____ more careful with money when he was young; now he has nothing saved.",
    ["had been", "was", "would be", "has been"],
    "A wish about the past takes the past perfect: wishes he had been. 'When he was young' shows a past regret. Family: wish and unreal past.")
add(T, "She is tired because she ____ in the kitchen since six o'clock this morning.",
    ["has been working", "is working", "was working", "worked"],
    "'Since' with an action that began in the past and is still going on takes the present perfect continuous: has been working. Family: perfect continuous (2018 Q3, 2025 Q23).")
add(T, "Please be quiet; the baby ____ and I do not want to wake her.",
    ["is sleeping", "sleeps", "has slept", "slept"],
    "An action in progress at the moment of speaking takes the present continuous: is sleeping. Family: present continuous.")

# ================================================================ Block 9 · rearrangement (4): small letters, no full stops
RS = "Rearrange the following parts to make a meaningful sentence:\n"
def rs(parts, right, wrong, e):
    t = RS + "\n".join("%s: %s" % (l, p) for l, p in zip("PQRS", parts))
    add(RE, t, [right] + wrong, e)
rs(["to the old people in the village", "the young volunteers", "carried water and food", "after the cyclone"],
   "QRPS", ["QPRS", "RQPS", "QRSP"],
   "the young volunteers (Q) carried water and food (R) to the old people in the village (P) after the cyclone (S). "
   "The subject comes first, then the verb with its object, then who it was for, and the time last. Family: sentence parts (2025).")
rs(["that the river had changed its course", "the old fisherman told us", "many years ago", "and the fish had moved away"],
   "QPRS", ["QRPS", "QPSR", "PQRS"],
   "the old fisherman told us (Q) that the river had changed its course (P) many years ago (R) and the fish had moved away (S). "
   "'Told us' needs 'that…' right after it, and 'and' joins the second event last. Family: sentence parts.")
rs(["to be careful with the electric wires", "the notice board", "warned the villagers", "near the pump house"],
   "QSRP", ["QRSP", "SQRP", "QSPR"],
   "the notice board (Q) near the pump house (S) warned the villagers (R) to be careful with the electric wires (P). "
   "'Near the pump house' describes the notice board, so it follows it; 'warned' takes its object and then 'to be careful…'. Family: sentence parts.")
RP = "Rearrange the following sentences to make a meaningful paragraph:\n"
add(RE, RP + "\n".join("%s: %s" % (l, p) for l, p in zip("PQRS", [
    "within minutes the whole street had joined the chain of buckets",
    "a thin line of smoke rose from the thatched roof of the old shop",
    "the shopkeeper's cry brought the nearest neighbours running",
    "by the time the fire engine arrived, the fire was out"])),
    ["QRPS", "QPRS", "RQPS", "QRSP"],
    "Smoke first (Q), the cry that follows it (R), then the whole street joins (P), and the fire engine arrives last (S). "
    "Each sentence grows from the one before; the end shows the result. Family: paragraph rearrangement (2025).")

# ================================================================ Block 10 · subject-verb agreement (10)
add(SV, "Swimming in the river during the rains ____ dangerous, so the elders do not allow the children to go.", ["is", "are", "were", "have been"],
    "A gerund phrase as the subject is singular (swimming is). The plural 'rains' sits inside the phrase. Family: gerund as subject.")
add(SV, "Three years ____ a long time to wait for a promotion, said the angry clerk.", ["is", "are", "were", "have been"],
    "A length of time, a sum or a distance is one amount and takes a singular verb. Family: singular subjects.")
add(SV, "Each of the two clerks ____ a separate table and a separate register.", ["has", "have", "are having", "were having"],
    "'Each' is singular. The 'of the two clerks' does not make it plural. Family: each and every.")
add(SV, "A large number of tourists ____ visited Konark last winter to see the dance festival.", ["have", "has", "is", "was"],
    "'A number of' means 'many' and takes a plural verb; 'The number of' means the total and takes a singular verb. Family: number of (2025).")
add(SV, "Many a house ____ washed away in the super cyclone of 1999.", ["was", "were", "are", "have been"],
    "'Many a' is followed by a singular noun and a singular verb: Many a house was. The meaning is plural but the grammar is singular. Family: many a.")
add(SV, "The cattle ____ grazing in the field behind the temple when the storm began.", ["were", "was", "is", "has been"],
    "'Cattle' is always plural (like people and police), so it never takes 'is' or 'was'. Family: plural nouns with no -s.")
add(SV, "The police ____ looking for the missing child since last night.", ["have been", "has been", "is", "was"],
    "'Police' is plural and 'since last night' needs the present perfect continuous: have been looking. Family: collective nouns used as plural.")
add(SV, "Rice and fish ____ the staple food of the people of coastal Odisha.", ["are", "is", "was", "has been"],
    "Two different things joined by 'and' take a plural verb. (It is singular only if both names mean one thing, like 'bread and butter'.) Family: subjects joined by 'and'.")
add(SV, "Either Rani or her brothers ____ coming to receive you at the station.", ["are", "is", "has been", "was"],
    "With 'either … or' the verb agrees with the nearer subject, 'her brothers', which is plural. Family: either/or and neither/nor (2018, 2025).")
add(SV, "Half of the cake ____ already been eaten before the guests arrived.", ["has", "have", "were", "are"],
    "With 'half of', the verb agrees with the noun after 'of': cake is singular, so 'has'. (Half of the apples have…). Family: fractions and quantities.")
# ================================================================ Block 11 · comprehension (5)
P1 = (
"Chhau is a dance of the hills that is part war drill and part story. It is performed in three forms: in Mayurbhanj in Odisha, in Seraikela "
"in Jharkhand and in Purulia in West Bengal. The Mayurbhanj form is the only one in which the dancers do not wear masks. Their faces must show "
"feeling, and the dance depends on strong, quick steps and high leaps.\n\n"
"The roots of Chhau lie in the village drills of old soldiers and in the folk dances of the tribes. The dancers learn the movements of fighting, "
"such as the steps of attack and defence, and also copy the walk of a bird or the work of a farmer. The stories come from the Ramayana, the "
"Mahabharata and the Puranas, though a dance may also show a simple scene from daily life.\n\n"
"The best-known performance is held every year at Baripada, the town of Mayurbhanj, during the spring festival of Chaitra Parba in April. For "
"several nights the whole town gathers in an open ground. There is no stage, and the drums beat through the night, with the high sound of a reed "
"pipe called the mahuri.\n\n"
"In 2010 UNESCO added Chhau to its list of the intangible cultural heritage of humanity. Training schools at Baripada now teach young dancers, "
"so that the art, once passed on only from father to son, reaches many more young people."
)
PRE = "Read the passage on Chhau and answer the question.\n"
add(CO, PRE + "Which form of Chhau is danced without masks?",
    ["The Mayurbhanj form", "The Seraikela form", "The Purulia form", "None of the three forms"],
    "Paragraph 1: 'The Mayurbhanj form is the only one in which the dancers do not wear masks.' A detail question, as in the 2025 passages.",
    p=P1, g="p1")
add(CO, PRE + "According to the passage, the roots of Chhau lie in:",
    ["the village drills of old soldiers and the folk dances of tribes", "the rituals of the Jagannath temple at Puri",
     "the court dances of kings", "the games played in schools"],
    "Paragraph 2 opens with the roots: village drills of old soldiers and the folk dances of the tribes. A detail question.",
    p=P1, g="p1")
add(CO, PRE + "Where is the best-known performance of Chhau held every year?",
    ["At Baripada, during Chaitra Parba", "At Seraikela, during the winter", "At Purulia, during the rains", "At Puri, during the Rath Yatra"],
    "Paragraph 3: the best-known performance is at Baripada in the spring festival of Chaitra Parba, in April. A detail question.",
    p=P1, g="p1")
add(CO, PRE + "Why must the Mayurbhanj dancers show feeling on their faces?",
    ["Because they do not wear masks", "Because there is no music", "Because the dance has no steps", "Because the stage is very small"],
    "Paragraph 1 says the dancers wear no masks and then adds 'Their faces must show feeling'. The link between the two sentences is the inference. "
    "An inference question, as in 2025.", p=P1, g="p1")
add(CO, PRE + "The best title for the passage is:",
    ["Chhau: The Dance of the Hills", "The Festivals of Baripada", "Masks of Eastern India", "A History of the Wars of Odisha"],
    "The whole passage is about the Chhau dance, its forms, roots and performance. The other titles name a side detail. A title question, as in 2021.",
    p=P1, g="p1")
