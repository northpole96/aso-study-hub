# English Mock 14 · full Paper III (English) on the 2021 layout, written with the aso-mock skill (14 Dec 2026).
# User: "make a 100 question english mock".
# Plan: python3 .claude/skills/aso-mock/scripts/draw.py english --n 100 --seed 472180 (families and counts).
# Exact repeats: 2025 Q47, 2021 Q33, 2021 Q14 (swapped for the drawn 2021 Q13, which Mock 09 had used).
# First option is the right one unless a is given (then the options stay in the printed order).

META = dict(
    paper="english",
    title="ASO English Mock 14",
    hub_title="English Mock 14",
    masthead="English Mock 14",
    heading="English Paper III · Mock 14",
    tagline="100 questions on the <b>2021 layout</b>,<br>every kind of question in the syllabus.",
    key="aso-english-mock-2027-14",
    code="M14",
    out="english/mocks/mock-14.html",
    minutes=45,
    seed=20261214,
    order="given",
    date="14 Dec 2026",
    draw="python3 .claude/skills/aso-mock/scripts/draw.py english --n 100 --seed 472180",
    intro=[
        "This full English paper (45 minutes) follows the 2021 booklet: a mixed grammar opener of twenty, six parts of speech, "
        "eight pick-the-correct-sentence and spot-the-error questions, six mixed questions, sixteen vocabulary questions, "
        "ten prepositions, ten articles, five tenses, four rearrangements, ten agreement questions and one reading passage.",
        "Three are exact past questions (2021 Q14, 2021 Q33 and 2025 Q47); the rest are new and do not copy English Mocks 01 to 13. "
        "The passage is about the Hirakud Dam.",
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
add(VB, PASV + "The police were questioning the bus driver at the spot when the reporters arrived.",
    ["The bus driver was being questioned by the police at the spot when the reporters arrived.",
     "The bus driver was questioned by the police at the spot when the reporters arrived.",
     "The bus driver had been questioning by the police at the spot when the reporters arrived.",
     "The bus driver was being question by the police at the spot when the reporters arrived."],
    "The past continuous active (were questioning) becomes 'was/were + being + past participle': was being questioned. "
    "Family: voice (passive of each tense; grew from 2021 Q30 and Q33).")
add(AD, "Though he tried ____, he could not lift the heavy sack of rice onto the cart by himself.",
    ["hard", "hardly", "harder", "hardness"],
    "'Hard' is both adjective and adverb: tried hard = with great effort. 'Hardly' is a different word that means 'almost not'. "
    "Family: adjective or adverb (hard / hardly; grew from 2025 Q49 'spoke ____').")
add(T, "Please wait at the gate; I will give you the keys as soon as I ____ back from the bank.",
    ["come", "will come", "came", "would come"],
    "After time words such as 'as soon as', 'when', 'before' and 'until', a future idea takes the simple present, not 'will': as soon as I come. "
    "Family: simple present (future time clauses).")
add(P, "The fire brigade reached the godown within ten minutes and quickly put ____ the fire before it spread.",
    ["out", "off", "up", "down"],
    "'Put out' means to stop a fire or a light from burning. 'Put off' is to postpone; 'put up' is to give someone a place to stay. "
    "Family: phrasal verbs (2021 Q34 'turned out').")
add(VB, "You ____ have cooked so much rice; only three guests came to dinner and most of it was left over.",
    ["need not", "must not", "could not", "should"],
    "'Need not have + past participle' means the action was done but was not necessary. 'Must not' is a ban; 'could not' is inability. "
    "Family: modals (need, must, could).")
add(ER, "Choose how the sentence can be improved: They (only work when) they have no money.",
    ["When they have no money, they only work", "they only work", "work only when", NI],
    "Exact past question (2021 Q14). 'Only' goes right next to the words it limits: they work only when they have no money. "
    "(2021 Q13, the drawn repeat, was already used in Mock 09, so its twin from the same block is used.)",
    src="2021 Q14", a=2)
add(AD, "Such ____ the force of the cyclone that hundreds of coconut trees along the coast were uprooted.",
    ["was", "is", "were", "had"],
    "'Such was …' puts the verb before the subject (the force) for emphasis: Such was the force that … The subject 'the force' is singular and the story is past, so 'was'. "
    "Family: inversion (2025 openers 'No sooner', 'So + adverb').")
add(VB, "The heavy rain last week prevented the farmers ____ their paddy before it was spoiled in the fields.",
    ["from harvesting", "to harvest", "harvesting", "for harvesting"],
    "'Prevent' (also stop, keep, discourage) takes 'someone from + -ing': prevented the farmers from harvesting. "
    "Family: gerund and infinitive (2025 Q6, Q34, Q48).")
add(ER, IMP + "My elder brother (has returned) from Delhi yesterday after his training at the institute.",
    ["returned", "had returned", "has been returning", NI],
    "A stated finished past time (yesterday) cannot go with the present perfect. Use the simple past: returned. "
    "Family: sentence improvement (tense with a past time word; 2021 Q13).", a=0)
add(P, "The boy was so absorbed ____ his storybook that he did not hear his mother calling him for dinner.",
    ["in", "with", "on", "by"],
    "'Absorbed in' means fully busy with something. The adjective fixes the preposition. Family: adjective + preposition (2018 Q23, 2021 Q57).")
add(T, "It is high time the municipality ____ the drains of the old town before the monsoon floods the streets again.",
    ["cleaned", "cleans", "will clean", "has cleaned"],
    "'It is high time' (and 'it is time') is followed by the simple past, though the meaning is present or future: it is high time they cleaned. "
    "Family: unreal past (wish, if only, high time).")
add(VB, "Change into passive: Everyone understands English. English ____ by everyone.",
    ["is understood", "has been understood", "was understood", "had understood"],
    "Exact past question (2021 Q33). 'Understands' is simple present, so the passive is 'is + past participle': is understood.",
    src="2021 Q33")
add(ER, IMP + "Though Ravi is younger, he is (more stronger) than his elder brother.",
    ["stronger", "most strong", "much more strong", NI],
    "'Stronger' is already a comparative; adding 'more' makes a double comparative. Correct: stronger than. "
    "Family: sentence improvement (degrees of comparison).", a=0)
add(P, "My cousin turned ____ a well-paid job in Mumbai because he wanted to stay with his old parents in Balasore.",
    ["down", "off", "out", "over"],
    "'Turn down' means to refuse an offer. 'Turn off' is to switch off; 'turn out' is to prove to be (2021 Q34). Family: phrasal verbs.")
add(VB, "The lights in his room are on and his scooter is outside, so he ____ be at home now.",
    ["must", "ought", "need", "dare"],
    "'Must' also shows a strong guess from clear signs (deduction): he must be at home. Family: modals (must for certainty).")
add(AD, "Little ____ that his son had already left for Delhi without telling anyone.",
    ["did the old man know", "the old man knew", "the old man did know", "knew the old man"],
    "'Little' used as a negative word at the front of a sentence brings inversion: Little did the old man know (= he did not know at all). "
    "Family: inversion (2025 'Rarely does').")
add(ER, IMP + "My aunt (has been living) in Cuttack since 2010 and knows every lane of the old city.",
    ["is living", "lives", "had lived", NI],
    "'Since 2010' shows an action that began in the past and is still going on: the present perfect continuous (has been living) is right. "
    "Family: sentence improvement (the 'no change' answer; every paper has a few).", a=3)
add(VB, "When the shopkeeper showed him the video, the boy confessed to ____ the money from the drawer.",
    ["taking", "take", "have taken", "took"],
    "In 'confess to', 'to' is a preposition, so the -ing form follows: confessed to taking (like 'look forward to', 'object to'). "
    "Family: gerund after 'to' (prepositional to).")
add(P, "In addition ____ his monthly salary, the officer gets a house and a vehicle from the department.",
    ["to", "of", "with", "for"],
    "'In addition to' means 'as well as' and is a fixed group preposition, like 'in spite of' and 'on account of'. "
    "Family: phrase prepositions (2018 Q24, 2021 Q60 'according to').")
add(ER, IMP + "Neither the bride's father (or) her uncle came to receive the guests at the station.",
    ["nor", "and", "but", NI],
    "'Neither' always pairs with 'nor' (and 'either' with 'or'): neither her father nor her uncle. Family: sentence improvement (paired conjunctions).", a=0)

# ================================================================ Block 2 · parts of speech (6)
POS = "Choose the correct part of speech for the word in bracket: "
add(PS, POS + "The morning train to Puri arrived (late) because of the thick fog.", ["Adverb", "Adjective", "Noun", "Verb"],
    "'Late' tells when the train arrived, so it modifies the verb: adverb. In 'the late train' it would be an adjective. "
    "Family: one word, two parts of speech (fast, early, late, hard).")
add(PS, POS + "Please (book) two tickets for the evening show at the town hall.", ["Verb", "Noun", "Adjective", "Adverb"],
    "'Book' is usually a noun, but here it is an order to do something (reserve), so it is a verb. Family: noun used as a verb.")
add(PS, POS + "The water in the village pond was (still) and clear in the early morning.", ["Adjective", "Adverb", "Noun", "Verb"],
    "After 'was', 'still' means 'not moving' and describes the water, so it is an adjective. In 'He is still asleep' it is an adverb. "
    "Family: one word, two parts of speech.")
add(PS, POS + "(To climb) the hill in the noon heat is very tiring for old pilgrims.", ["Infinitive", "Gerund", "Participle", "Adverb"],
    "'To + verb' (to climb) is an infinitive. Here it works as the subject of 'is'. 'Climbing the hill is tiring' would be a gerund. "
    "Family: infinitive, gerund, participle (2021 'eat to live').")
add(PS, POS + "(Those) mangoes in the basket came from our own garden in Koraput.", ["Adjective", "Pronoun", "Adverb", "Conjunction"],
    "'Those' stands before the noun 'mangoes' and points to them, so it is a (demonstrative) adjective. In 'Those are mine' it stands alone and is a pronoun. "
    "Family: one word, different parts of speech.")
add(PS, POS + "My little brother repaired the broken toy (himself) without anyone's help.", ["Pronoun", "Adverb", "Noun", "Adjective"],
    "'Himself' is a (reflexive or emphatic) pronoun: it stands for 'my little brother'. Words ending in -self and -selves are pronouns. Family: pronouns.")

# ================================================================ Block 3 · pick the correct sentence, spot the error (8)
PICK = "Choose the grammatically correct sentence:"
add(ER, PICK,
    ["He did not attend the meeting, nor did he send a letter.", "He did not attend the meeting, nor he sent a letter.",
     "He did not attend the meeting, nor he did send a letter.", "He did not attend the meeting, nor sent he a letter."],
    "After 'nor' the helping verb comes before the subject, as in a question: nor did he send. Family: inversion after neither / nor.")
add(ER, PICK,
    ["My sister likes reading, writing and painting.", "My sister likes reading, writing and to paint.",
     "My sister likes to read, writing and painting.", "My sister likes reading, to write and paint."],
    "Items joined in a list must have the same form (parallel structure): reading, writing and painting. Family: parallelism.")
add(ER, PICK,
    ["My grandfather used to live in Koraput when he was young.", "My grandfather was used to live in Koraput when he was young.",
     "My grandfather use to live in Koraput when he was young.", "My grandfather used to living in Koraput when he was young."],
    "'Used to + base verb' tells of a past habit or state: used to live. 'Was used to' means 'was accustomed to' and needs an -ing form. "
    "Family: used to / be used to.")
add(ER, PICK,
    ["The rope is long enough to reach the bottom of the well.", "The rope is enough long to reach the bottom of the well.",
     "The rope is enough long for reaching the bottom of the well.", "The rope is too long enough to reach the bottom of the well."],
    "'Enough' comes after an adjective (old enough) but before a noun (enough money). Family: word order of 'enough'.")
add(ER, PICK,
    ["The dog wagged its tail when it saw its master.", "The dog wagged it's tail when it saw it's master.",
     "The dog wagged its' tail when it saw its master.", "The dog wagged it's tail when it saw its' master."],
    "'Its' (no apostrophe) means 'belonging to it'. 'It's' means 'it is' or 'it has'; 'its'' is never correct. Family: confused words.")
add(ER, PICK,
    ["We enjoyed ourselves at the village fair.", "We enjoyed at the village fair.",
     "We enjoyed us at the village fair.", "We were enjoyed at the village fair."],
    "'Enjoy' needs an object. When there is none, use a reflexive pronoun: we enjoyed ourselves. Family: verbs that need an object (enjoy, avail, absent).")
SEG = "Identify the incorrect segment in the sentence below:\n"
add(ER, SEG + "[My uncle] [has gone] [to Delhi twice] [in the last one year].",
    ["My uncle", "has gone", "to Delhi twice", "in the last one year"],
    "'Has gone' means he went and is still there, so it cannot be repeated 'twice'. For a visit that is over we say 'has been to Delhi twice'. "
    "Family: spot the error (been and gone).", a=1)
add(ER, SEG + "[If you will study] [regularly from today,] [you will surely] [pass the test].",
    ["If you will study", "regularly from today,", "you will surely", "pass the test"],
    "In a first-type conditional the if-part takes the simple present, not 'will': If you study regularly, you will pass. "
    "Family: spot the error (conditionals; 2025 error spotting).", a=0)

# ================================================================ Block 4 · mixed tenses, agreement, adverbs (6)
add(T, "My uncle ____ his first job in the railways in 1985 and retired from the same office last year.",
    ["got", "has got", "had been getting", "has been getting"],
    "A finished action at a stated past time (in 1985) takes the simple past: got. The present perfect cannot go with a past date. Family: simple past.")
add(SV, "Many a farmer in western Odisha ____ now using drip irrigation to save water in the dry months.",
    ["is", "are", "were", "have been"],
    "'Many a' is followed by a singular noun and a singular verb: Many a farmer is. Family: many a (2021 agreement block).")
add(AD, "Not once ____ late for school in the ten years she studied there.",
    ["was she", "she was", "she has", "did she was"],
    "'Not once' is a negative opener, so the verb comes before the subject: Not once was she late. Family: inversion (2025 openers).")
add(T, "My brother ____ in the college hostel this month while our house in the village is being repaired.",
    ["is staying", "stays", "has stayed", "stay"],
    "An arrangement for a short, limited time (this month, while …) takes the present continuous: is staying. Family: present continuous (temporary actions).")
add(SV, "The students ____ each received a certificate from the Collector for their work in the flood camp.",
    ["have", "has", "is", "was"],
    "When 'each' comes after a plural subject (The students each …), the verb stays plural: The students have each received. "
    "Only 'Each of the students' or 'Each student' takes a singular verb. Family: each, every.")
add(AD, "He was very tired after the long journey; ____, he finished the report before he went to bed.",
    ["nevertheless", "therefore", "because", "moreover"],
    "The second idea goes against what we expect (tired, yet he worked), so we need a word of contrast: nevertheless. "
    "'Therefore' shows result; 'moreover' adds. Family: connectors (2025 Q37, Q49).")

# ================================================================ Block 5 · vocabulary (16): synonyms 6, antonyms 5, word in a sentence 5
SW = "Choose the word nearest in meaning to: "
add(SY, SW + "AMIABLE", ["Friendly", "Angry", "Clever", "Lazy"],
    "Amiable means pleasant and friendly. Family: synonyms of single words (2021 Q41–45).")
add(SY, SW + "COURTEOUS", ["Polite", "Brave", "Curious", "Rude"],
    "Courteous means polite and respectful. 'Rude' is its opposite. Family: synonyms of single words.")
SS = "Choose the word nearest in meaning to the word in capitals in the sentence:\n"
add(SY, SS + "After his long illness, the old man was too FRAIL to walk to the market alone.", ["weak", "proud", "busy", "careless"],
    "Frail means weak and easily hurt, usually from age or illness. The clue is 'long illness'. Family: synonyms in a sentence.")
add(SY, SS + "The villagers were APPREHENSIVE about the new factory, fearing it would poison the river.",
    ["worried", "proud", "careless", "angry"],
    "Apprehensive means worried or afraid that something bad will happen. The clue is 'fearing it would poison the river'. Family: synonyms in a sentence.")
add(SY, SS + "The heavy rain did not DETER the devotees from walking to the hill temple.", ["discourage", "help", "invite", "remind"],
    "To deter is to discourage or stop someone from doing something. Family: synonyms in a sentence.")
add(SY, SS + "The judge was respected in the whole district for his INTEGRITY.", ["honesty", "wealth", "strength", "speed"],
    "Integrity means honesty and strong moral principles. Family: synonyms in a sentence.")
AW = "Choose the word opposite in meaning to: "
add(AN, AW + "ADMIRE", ["Despise", "Praise", "Respect", "Notice"],
    "To admire is to look at someone with respect and liking; to despise is to hate and look down on. 'Praise' and 'respect' are near synonyms, the usual traps. "
    "Family: antonyms (2021 Q46–50).")
add(AN, AW + "CONCEAL", ["Reveal", "Hide", "Cover", "Keep"],
    "Conceal means to hide; reveal means to show or make known. Family: antonyms.")
add(AN, AW + "INNOCENT", ["Guilty", "Simple", "Honest", "Young"],
    "Innocent means not guilty of a crime; guilty is the opposite. 'Simple' and 'honest' are near words. Family: antonyms.")
add(AN, AW + "CONDEMN", ["Praise", "Blame", "Punish", "Forget"],
    "To condemn is to say strongly that something is wrong; to praise is to speak well of it. 'Blame' is a near synonym, the usual trap. Family: antonyms.")
add(AN, AW + "LIBERATE", ["Imprison", "Free", "Release", "Rescue"],
    "To liberate is to set free; to imprison is to put in prison. The other three are synonyms. Family: antonyms.")
FB = "Fill in the blank with the most suitable word:\n"
add(V, FB + "Despite the harsh weather, the team remained ____ in their effort to complete the project.",
    ["optimistic", "fearful", "indifferent", "pessimistic"],
    "Exact past question (2025 Q47). 'Despite the harsh weather' points to a hopeful attitude: optimistic.", src="2025 Q47")
add(V, FB + "The shopkeeper was so ____ that he refused to lend even ten rupees to his own brother in need.",
    ["miserly", "generous", "humble", "careless"],
    "A miserly person hates spending or giving money. The clue: refused even ten rupees to his brother. Family: word in context (2025, 21 questions).")
add(V, FB + "After two months without a drop of rain, the ____ fields cracked under the burning sun.",
    ["parched", "flooded", "fertile", "fresh"],
    "Parched means very dry because of heat and no water. The clue: without a drop of rain. Family: word in context.")
add(V, FB + "Though he had lost the final by a single point, he was ____ and congratulated the winner with a smile.",
    ["gracious", "bitter", "jealous", "rude"],
    "Gracious means kind and polite, even in defeat. 'Though he had lost' signals a good reaction we might not expect. Family: word in context.")
add(V, FB + "Everyone laughed at the child's ____ answer, which was both clever and funny.",
    ["witty", "dull", "rude", "silent"],
    "A witty answer is clever and amusing. The clue is 'both clever and funny'. Family: word in context (2025, 21 questions).")

# ================================================================ Block 6 · prepositions (10)
FP = "Fill in the blank with the correct preposition:\n"
add(P, FP + "The new scheme aims ____ giving every village in the district safe drinking water by next year.",
    ["at", "to", "for", "on"],
    "'Aim at + -ing' means to try to achieve. Family: verb + preposition (2021 Q53–62).")
add(P, FP + "The new Collector called ____ the Governor at Raj Bhavan soon after taking charge.",
    ["on", "at", "in", "for"],
    "'Call on' a person means to visit them for a short time. 'Call at' is used for a place (call at the office). Family: verb + preposition.")
add(P, FP + "The frightened deer jumped ____ the river and swam to the other bank.",
    ["into", "in", "at", "on"],
    "'Into' shows movement from outside to inside; 'in' shows position. Jumped into the river; swam in the river. Family: prepositions of place and movement.")
add(P, FP + "The examiner was pleased ____ the boy ____ his neat handwriting.",
    ["with, for", "on, for", "with, of", "at, with"],
    "We are pleased with a person, and the reason is given with 'for': pleased with the boy for his handwriting. "
    "Family: two blanks in one sentence.")
add(P, FP + "Having lived in Titlagarh for twenty years, he is quite accustomed ____ the hot summers there.",
    ["to", "with", "by", "for"],
    "'Accustomed to' means used to. Like 'be used to', it is followed by a noun or an -ing form. Family: adjective + preposition.")
add(P, FP + "After the accident, the driver was charged ____ careless driving.",
    ["with", "by", "of", "on"],
    "'Charge someone with an offence' is the fixed pattern. ('Accuse someone of' takes 'of'.) Family: verb + preposition.")
add(P, FP + "The bus driver had to slow ____ because cattle were sitting on the road.",
    ["down", "in", "off", "out"],
    "'Slow down' means to reduce speed. Family: phrasal verbs.")
add(P, FP + "The library in our town stays open ____ 9 a.m. ____ 8 p.m. on all working days.",
    ["from, to", "since, to", "at, till", "between, to"],
    "A stretch of time with a start and an end takes 'from … to' (or 'from … till'). 'Since' needs a perfect tense; 'between' goes with 'and'. "
    "Family: two blanks in one sentence (2018 Q20, 2021 'in his honour').")
add(P, FP + "The poor boy was deprived ____ a good education because his father died when he was young.",
    ["of", "from", "by", "with"],
    "'Deprive someone of something' is the fixed pattern. Family: verb + preposition.")
add(P, FP + "Having come from the city, the new officer was ignorant ____ the customs of the tribal villages.",
    ["of", "with", "in", "from"],
    "'Ignorant of' (not knowing about) is the fixed pattern. Family: adjective + preposition (2018 Q23, 2021 Q57).")

# ================================================================ Block 7 · articles (10)
FA = "Fill in the blank with the correct article. Choose 'No article' if none is needed:\n"
add(AR, FA + "It is ____ honour to welcome the Governor to our small village school.",
    ["an", "a", "the", NA],
    "'Honour' begins with a silent h, so its first sound is a vowel sound: an honour (like an hour, an honest man). Family: a or an by sound (2021 Q63–72).")
add(AR, FA + "____ Konark Sun Temple was built in the thirteenth century.",
    ["The", "A", "An", NA],
    "Names of famous buildings and monuments take 'the': the Konark Sun Temple, the Taj Mahal, the Red Fort. Family: the (names).")
add(AR, FA + "My uncle travels to Cuttack by ____ train every day for his work.",
    [NA, "a", "the", "an"],
    "'By' + a means of transport takes no article: by train, by bus, by air. Family: zero article.")
add(AR, FA + "As soon as the train started, I sent my mother ____ SMS to say that I was on my way.",
    ["an", "a", "the", NA],
    "'SMS' is read 'es-em-es'; it begins with a vowel sound, so it takes 'an'. Family: a or an by sound (abbreviations).")
add(AR, FA + "____ man who repaired our roof yesterday did a very good job.",
    ["The", "A", "An", NA],
    "A particular man, made clear by 'who repaired our roof yesterday', takes 'the'. Family: the (specific).")
add(AR, FA + "We usually have ____ lunch at one o'clock in our office canteen.",
    [NA, "a", "the", "an"],
    "The names of meals (breakfast, lunch, dinner) take no article in general use. Family: zero article.")
add(AR, FA + "A group of ____ European tourists visited the Sun Temple at Konark.",
    [NA, "the", "a", "an"],
    "With a plural noun (tourists) 'a' or 'an' cannot be used, and these are not particular tourists, so no article is needed. "
    "(With one tourist it would be 'a European', as 'European' begins with /yu/.) Family: articles with plural nouns.")
add(AR, FA + "She was ____ first woman from her village to become a doctor.",
    ["the", "a", "an", NA],
    "Ordinal numbers (first, second, last) take 'the': the first woman. Family: the (ordinals and superlatives).")
DET = "Fill in the blank with the correct word:\n"
add(AR, DET + "Very ____ students in our village school can afford a laptop, so the teacher still gives notes on paper.",
    ["few", "a few", "little", "much"],
    "'Few' (without 'a') means hardly any, a negative idea; the 'so' clause shows that most cannot, and 'very a few' is not English. 'Little' and 'much' go with uncountable nouns. "
    "Family: determiners (few, a few, little, a little).")
add(AR, FA + "He gave me ____ apple and ____ banana from his lunch box.",
    ["an, a", "a, an", "an, an", "the, an"],
    "An apple (vowel sound), a banana (consonant sound). Family: several articles in one sentence.")

# ================================================================ Block 8 · tenses (5)
FT = "Fill in the blank with the correct form of the verb:\n"
add(T, FT + "I ____ in Bhubaneswar for six years now, and I still enjoy its wide roads and old temples.",
    ["have lived", "lived", "am living", "had lived"],
    "An action that began in the past and goes on till now ('for six years now') takes the present perfect: have lived. "
    "'I am living here for six years' is a common mistake. Family: present perfect.")
add(T, FT + "When I reached the hall, the chief guest ____ his speech, so I heard only the vote of thanks.",
    ["had finished", "has finished", "finished", "was finishing"],
    "Of two past actions, the earlier one (the speech ended before I came) takes the past perfect: had finished. Family: past perfect.")
add(T, FT + "I wish I ____ the bus this morning; then I would not have been late for the interview.",
    ["had not missed", "did not miss", "have not missed", "would not miss"],
    "A wish about the past takes the past perfect: I wish I had not missed. Family: wish (2018 Q43, 2025 Q22).")
add(T, FT + "By next June, my father ____ in this bank for thirty years.",
    ["will have been working", "has been working", "is working", "had been working"],
    "An action that will have gone on for a length of time up to a future point (by next June) takes the future perfect continuous. "
    "Family: perfect continuous.")
add(T, FT + "Yesterday our teacher ____ us the story of the Kalinga war and the change in Ashoka.",
    ["told", "has told", "tells", "had been telling"],
    "'Yesterday' is a finished past time, so the simple past is used: told. Family: simple past.")

# ================================================================ Block 9 · rearrangement (4): small letters, no full stops
RS = "Rearrange the following parts to make a meaningful sentence:\n"
def rs(parts, right, wrong, e):
    t = RS + "\n".join("%s: %s" % (l, p) for l, p in zip("PQRS", parts))
    add(RE, t, [right] + wrong, e)
rs(["carried", "the old woman", "to the weekly market", "a basket of fresh vegetables"],
   "QPSR", ["QSPR", "PQSR", "SPQR"],
   "the old woman (Q) carried (P) a basket of fresh vegetables (S) to the weekly market (R). Subject, verb, object, then the place. "
   "Family: sentence parts (2025, fourteen questions).")
rs(["as soon as the bell rang", "ran out of", "the children", "their classrooms"],
   "PRQS", ["RQPS", "PQRS", "QRSP"],
   "as soon as the bell rang (P) the children (R) ran out of (Q) their classrooms (S). A time clause can open the sentence; the subject comes right after it. "
   "Family: sentence parts.")
rs(["because he had not", "the officer refused", "signed the form", "to accept the application"],
   "QSPR", ["QRPS", "SPRQ", "RQSP"],
   "the officer refused (Q) to accept the application (S) because he had not (P) signed the form (R). Family: sentence parts.")
RP = "Rearrange the following sentences to make a meaningful paragraph:\n"
add(RE, RP + "\n".join("%s: %s" % (l, p) for l, p in zip("PQRS", [
    "she picked it up and took it to the police station",
    "while walking home from school, Meena found a purse on the road",
    "a few days later, its owner came to her house to thank her",
    "it had some money and an identity card in it"])),
    ["QSPR", "SQPR", "QSRP", "PQSR"],
    "Meena finds the purse (Q), we learn what is in it (S), she hands it in (P), and later the owner thanks her (R). Family: paragraph order (2025 Q85–90).")

# ================================================================ Block 10 · subject–verb agreement (10)
FV = "Fill in the blank with the correct verb:\n"
add(SV, FV + "Each of the three bridges on this road ____ built by the same company.",
    ["was", "were", "have been", "are"],
    "'Each of' + plural noun takes a singular verb: Each of the bridges was. Family: each, every (2021 Q83–92).")
add(SV, FV + "None of the food ____ wasted after the wedding feast, as the leftovers went to the orphanage.",
    ["was", "were", "are", "have been"],
    "With an uncountable noun (food), 'none of' takes a singular verb: none of the food was. Family: none of.")
add(SV, FV + "The headmistress, as well as her students, ____ planting trees along the school wall today.",
    ["is", "are", "were", "have been"],
    "'As well as' does not join two subjects; the verb agrees with the first one, 'the headmistress': is. Family: as well as, along with.")
add(SV, FV + "The police ____ checking every bus that leaves the town tonight.",
    ["are", "is", "was", "has been"],
    "'Police' (like cattle, people) is always plural, though it has no -s: the police are. Family: nouns that are always plural.")
add(SV, FV + "A new pair of spectacles ____ been ordered for my grandfather.",
    ["has", "have", "are", "were"],
    "With 'a pair of', the verb agrees with 'pair', which is singular: a pair of spectacles has. Family: a pair of.")
add(SV, FV + "Neither my sisters nor my mother ____ fond of sweets.",
    ["is", "are", "were", "have been"],
    "With 'neither … nor', the verb agrees with the nearer subject, 'my mother': is. Family: either … or, neither … nor (2021).")
add(SV, FV + "The army ____ been called in to help with the flood relief in the coastal districts.",
    ["has", "have", "are", "were"],
    "A collective noun acting as one body takes a singular verb: the army has. Family: collective nouns.")
add(SV, FV + "Most of the passengers on the night train ____ asleep when it reached Balasore.",
    ["were", "was", "is", "has been"],
    "With 'most of', 'some of' and 'a lot of', the verb agrees with the noun after 'of'. 'Passengers' is plural, so 'were'. Family: few, some, most of.")
add(SV, FV + "The United States ____ a very large country with fifty states.",
    ["is", "are", "were", "have been"],
    "The name of one country is singular, though it looks plural: the United States is. Family: plural-looking nouns.")
add(SV, FV + "Nobody among the forty passengers ____ hurt when the bus slid off the wet road.",
    ["was", "were", "are", "have been"],
    "'Nobody', 'everyone', 'someone' and 'everybody' are singular, even when they mean many people: nobody was. Family: each, every, everyone.")

# ================================================================ Block 11 · comprehension (5)
P1 = (
"The Mahanadi is the largest river of Odisha. For hundreds of years it brought both life and fear to the people of the plains. In the rainy "
"season its water often rose suddenly and flooded the villages of the delta, washing away crops, cattle and houses. After a series of terrible "
"floods in the 1930s and 1940s, engineers began to plan a great dam across the river near Sambalpur.\n\n"
"The work on the Hirakud Dam began in 1948, and the dam was opened by Prime Minister Jawaharlal Nehru in 1957. It is built of earth, concrete and "
"stone. The main dam is nearly five kilometres long, and with the earthen walls on both sides it stretches "
"for more than twenty-five kilometres. Behind it lies a huge lake, one of the largest man-made lakes in Asia.\n\n"
"The dam was built for three main purposes. First, it holds back the flood water and lets it out slowly. Second, its canals carry water to "
"thousands of hectares of farmland, so farmers in western Odisha can grow two crops a year instead of one. Third, the falling water turns "
"machines that produce electricity.\n\n"
"However, the dam also had a cost. More than two hundred villages were drowned under the lake, and thousands of families had to leave the land "
"of their forefathers. Many of them waited for years to receive fair help. Today the lake is also a winter home for many migratory birds, and "
"visitors come to see the view from the tower on the dam."
)
PRE = "Read the passage on the Hirakud Dam and answer the question.\n"
add(CO, PRE + "Why did engineers begin to plan the dam, according to the passage?",
    ["Because terrible floods had destroyed crops and houses", "Because the river had dried up", "Because tourists wanted a lake",
     "Because Sambalpur needed a new road"],
    "Paragraph 1: after 'a series of terrible floods', engineers began to plan the dam. A detail question, as in the 2025 passages.",
    p=P1, g="p1")
add(CO, PRE + "How has the dam helped the farmers of western Odisha?",
    ["They can grow two crops a year instead of one", "They no longer need to plough", "They have moved to the city",
     "They sell electricity to the government"],
    "Paragraph 3: the canals let farmers 'grow two crops a year instead of one'. A detail question.",
    p=P1, g="p1")
add(CO, PRE + "What can we infer about the families whose villages went under the lake?",
    ["They paid a heavy price for the dam", "They were happy to move to new towns", "They were given land at once",
     "They did not live near the river"],
    "Paragraph 4 calls this 'a cost' and says many waited years for fair help. So they paid a heavy price. An inference question.",
    p=P1, g="p1")
add(CO, PRE + "The word 'forefathers' in the last paragraph means:",
    ["ancestors", "neighbours", "landlords", "children"],
    "Forefathers are the people of one's family who lived long ago: ancestors. A word-meaning question, as in 2025.",
    p=P1, g="p1")
add(CO, PRE + "Which is the most suitable title for the passage?",
    ["Hirakud: A Dam of Gains and Losses", "The Birds of Odisha", "The Life of Jawaharlal Nehru", "How Electricity Is Made"],
    "The passage tells both what the dam gave (flood control, water, power) and what it cost (drowned villages). A title question.",
    p=P1, g="p1")
