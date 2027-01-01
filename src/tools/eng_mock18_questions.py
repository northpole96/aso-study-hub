# English Mock 18 · full Paper III (English) on the 2021 layout, at 2021/2025 level or a notch above (1 Jan 2027).
# User: "fresh english mock, difficulty same or slightly up with the 2021 and 25 pyq, do not duplicate questions, should feel like an exam not another pyq".
# Plan: python3 .claude/skills/aso-mock/scripts/draw.py english --n 100 --seed 765314 (families and counts).
# NO exact past questions: the three drawn repeats (2021 Q30, Q16, Q14) were replaced by new questions of the same family.
# First option is the right one unless a is given (then the options stay in the printed order).

META = dict(
    paper="english",
    title="ASO English Mock 18",
    hub_title="English Mock 18",
    masthead="English Mock 18",
    heading="English Paper III · Mock 18",
    tagline="100 new questions on the <b>2021 layout</b>,<br>at the level of the <b>2021 and 2025</b> papers.",
    key="aso-english-mock-2027-18",
    code="M18",
    out="english/mocks/mock-18.html",
    minutes=45,
    seed=20270101,
    order="given",
    date="1 Jan 2027",
    draw="python3 .claude/skills/aso-mock/scripts/draw.py english --n 100 --seed 765314",
    intro=[
        "This full English paper (45 minutes) follows the 2021 booklet: a mixed grammar opener of twenty, six parts of speech, "
        "eight pick-the-correct-sentence and spot-the-error questions, six mixed questions, sixteen vocabulary questions, "
        "ten prepositions, ten articles, five tenses, four rearrangements, ten agreement questions and one reading passage.",
        "Every question is newly written. There is no exact past question and no question from an older mock; only the rules are the ones the examiner likes. "
        "The level is that of the 2021 and 2025 papers, with a few harder ones. The passage is about thengapalli, the way some Odisha villages guard their forests.",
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
ART = ["a", "an", "the", NA]

# ================================================================ Block 1 · mixed grammar opener (20)
add(VB, "Change into passive voice: The municipality is widening the road in front of our school.\nThe road in front of our school ____ by the municipality.",
    ["is being widened", "is widened", "has been widened", "was being widened"],
    "'Is widening' is the present continuous. Its passive is is/are + being + past participle: is being widened. 'Is widened' is the passive of 'widens'. "
    "Family: active to passive (keep the same tense).")
add(AD, "Of all the clerks in the section, Bimal talks the ____, yet he clears the most files.",
    ["least", "less", "lesser", "little"],
    "'Of all' and 'the' ask for the superlative. Little – less – least: talks the least. It is set against 'the most'. Family: degrees of comparison (irregular forms).")
add(ER, IMP + "(Having missed the last bus), the hotel gave us a room for the night.",
    ["As we had missed the last bus", "Missing the last bus", "Having been missed the last bus", NI],
    "An opening -ing phrase must describe the subject that follows. Here the subject is 'the hotel', but the hotel did not miss the bus; we did. "
    "So give the opening its own subject: As we had missed the last bus. Family: dangling participle.", a=0)
add(P, "Every new section officer must be conversant ____ the rules of noting and drafting before handling court cases.",
    ["with", "in", "of", "about"],
    "'Conversant with' means having good knowledge of something. Compare: expert in, aware of, familiar with. Family: adjective + preposition.")
add(VB, "On seeing the tax officers at the door, the shopkeeper pretended ____ the account book.",
    ["to have lost", "having lost", "losing", "to losing"],
    "'Pretend' takes 'to + verb'. The loss would have happened earlier, so the perfect infinitive is used: to have lost. "
    "Family: gerund or infinitive (pretend, refuse, agree, decide + to).")
add(T, "Please don't ring me at nine tonight; my brothers and I ____ the cricket final then.",
    ["will be watching", "will have watched", "have watched", "were watching"],
    "An action in progress at a fixed time in the future takes the future continuous: will be watching. 'Will have watched' means the match would be over by nine. "
    "Family: future tenses.")
add(ER, IMP + "My elder brother is one of those men who (never admits his mistakes) in front of others.",
    ["never admit their mistakes", "never admit his mistakes", "never admits their mistakes", NI],
    "'Who' stands for 'those men', which is plural. So both the verb and the pronoun are plural: who never admit their mistakes. "
    "Family: agreement after 'one of those … who'.", a=0)
add(AD, "The jackfruit curry smelt so ____ that even the guests who had eaten asked for a plate.",
    ["good", "goodly", "goodness", "well"],
    "After verbs of the senses (smell, taste, look, feel, sound) use an adjective, because it describes the subject: the curry smelt good. 'Well' is the adverb. "
    "Family: adjective or adverb after linking verbs.")
add(VB, "You ____ have carried the gas cylinder up yourself; the delivery boy was coming up the stairs anyway.",
    ["needn't", "mustn't", "couldn't", "can't"],
    "'Needn't have + past participle' = you did it, but it was not necessary. 'Couldn't have' and 'can't have' say that the act was impossible. Family: modals.")
add(P, "The boy's story about a lost ticket was clever, but the old ticket examiner ____ it at once.",
    ["saw through", "looked after", "got over", "stood by"],
    "'See through' something means not to be fooled by it. 'Look after' = take care of; 'get over' = recover from; 'stand by' = support. Family: phrasal verbs.")
add(VB, "Change into passive voice: They should have informed the parents earlier.\nThe parents ____ earlier.",
    ["should have been informed", "should be informed", "should have informed", "should had been informed"],
    "The passive of 'should have + past participle' is 'should have been + past participle'. 'Should be informed' is the passive of 'should inform'. "
    "Family: passive with modals.")
add(ER, IMP + "The hostel rules (forbid students to cook) in their rooms, but many do so at night.",
    ["forbid students cook", "forbid students to cooking", "forbid that students to cook", NI],
    "'Forbid' takes a person + 'to' + verb: forbid students to cook. The sentence is already right. "
    "Compare 'prevent / prohibit / stop … from cooking'. Family: sentence improvement (the 'no change' answer).", a=3)
add(P, "The doctors attributed the fall in malaria cases ____ the regular spraying of drains and ponds.",
    ["to", "with", "for", "from"],
    "'Attribute A to B' means to say that B is the cause of A. Also: owe to, ascribe to. Family: verb + preposition.")
add(T, "If you ____ the map carefully before we set out, we would not be lost in this forest now.",
    ["had studied", "have studied", "would have studied", "study"],
    "The condition is in the past (before we set out) and the result is in the present (now). This is a mixed conditional: if + had + past participle, would + verb. "
    "'Would' never goes into the if-clause. Family: conditionals.")
add(VB, "The night clerk was caught ____ the attendance register after everyone had gone home.",
    ["altering", "to alter", "alter", "altered"],
    "'Catch someone doing something' takes the -ing form, and so does its passive: was caught altering. Compare 'was seen going', 'was found sleeping'. "
    "Family: -ing form after catch, see, find.")
add(AD, "The second paper was ____ easier than the first, and most candidates came out an hour early.",
    ["far", "very", "too", "more"],
    "A comparative (easier) is made stronger by far, much, a lot or even, never by 'very' or 'too'. 'More easier' is a double comparative. "
    "Family: adverbs of degree.")
add(ER, IMP + "The coach wanted to know (that why had we come) late to the morning practice.",
    ["why we had come", "why had we come", "that why we had come", NI],
    "An indirect question keeps the order of a statement: subject + verb (why we had come). 'That' is not used before a question word. "
    "Family: word order in indirect questions.", a=0)
add(P, "The engineer finished the bridge in record time, but ____ his own health.",
    ["at the cost of", "in the course of", "by means of", "with reference to"],
    "'At the cost of' = by losing or harming something. 'In the course of' = during; 'by means of' = with the help of; 'with reference to' = about. Family: phrase prepositions.")
add(VB, "The nurse had great difficulty ____ the frightened child to open his mouth.",
    ["persuading", "persuade", "to persuading", "persuaded"],
    "'Have difficulty / trouble / a problem' is followed by the -ing form, with or without 'in': difficulty (in) persuading. Family: gerund after fixed phrases.")
add(ER, IMP + "At chess, the younger sister is (as good, if not better than), her brother.",
    ["as good as, if not better than", "so good, if not better than", "as good, if not better as", NI],
    "Two comparisons are joined here and each must be complete: as good as + better than. Test it by removing the middle part: 'she is as good as her brother'. "
    "Family: comparison errors (2021 tested this area too).", a=0)

# ================================================================ Block 2 · parts of speech (6)
POS = "Choose the correct part of speech for the word in bracket: "
add(PS, POS + "The (lonely) old man talks to his parrot all day.", ["Adjective", "Adverb", "Noun", "Verb"],
    "'Lonely' ends in -ly but it describes the noun 'man', so it is an adjective. Others of this kind: friendly, costly, lively, cowardly. Family: -ly adjectives.")
add(PS, POS + "You may take my seat, (for) I am getting down at the next stop.", ["Conjunction", "Preposition", "Adverb", "Adjective"],
    "Here 'for' means 'because' and joins two clauses, so it is a conjunction. With only a noun after it (notorious for corruption), it is a preposition. "
    "Family: one word, two parts of speech.")
add(PS, POS + "A retired judge will (head) the committee on school fees.", ["Verb", "Noun", "Adjective", "Adverb"],
    "'Head' is usually a noun, but after 'will' it is the main verb and means 'lead'. Look at the work the word does. Family: noun used as a verb.")
add(PS, POS + "(Few) of the letters in the bag had a proper address.", ["Pronoun", "Adjective", "Adverb", "Conjunction"],
    "'Few' stands alone as the subject, with no noun right after it, so it is a pronoun. In 'few letters' it goes with a noun and is an adjective. "
    "Family: one word, two parts of speech.")
add(PS, POS + "The police recovered the (stolen) idols from a godown near the port.", ["Participle", "Gerund", "Infinitive", "Complement"],
    "'Stolen' comes from the verb 'steal' and describes the noun 'idols', so it is a (past) participle. A gerund always ends in -ing and works as a noun. "
    "Family: participle, gerund, infinitive.")
add(PS, POS + "The children ran (round) the temple tank three times.", ["Preposition", "Adverb", "Adjective", "Noun"],
    "'Round' has an object here (the temple tank), so it is a preposition. In 'a round table' it is an adjective; in 'turn round' an adverb. "
    "Family: one word, many parts of speech.")

# ================================================================ Block 3 · pick the correct sentence, spot the error (8)
PICK = "Choose the grammatically correct sentence:"
add(ER, PICK,
    ["Grandfather let the children play in the orchard.", "Grandfather let the children to play in the orchard.",
     "Grandfather let the children playing in the orchard.", "Grandfather allowed the children play in the orchard."],
    "'Let' takes the bare verb (let them play), but 'allow' takes 'to' (allowed them to play). Family: infinitive with and without 'to'.")
add(ER, PICK,
    ["The letter reminded me of my promise.", "The letter reminded me my promise.",
     "The letter reminded to me my promise.", "The letter reminded me for my promise."],
    "Remind + person + of + thing. In the same way: inform him of the date, warn him of the danger, accuse him of theft. Family: verb pattern (2021 'inform them of this').")
add(ER, PICK,
    ["The new road is twice as wide as the old one.", "The new road is twice as wide than the old one.",
     "The new road is twice so wide as the old one.", "The new road is as twice wide as the old one."],
    "The pattern is twice / three times + as + adjective + as. 'As' is never paired with 'than', and 'twice' comes before the first 'as'. Family: comparison.")
add(ER, "Which of the following sentences is NOT correct?",
    ["One of my friend works in Dubai.", "Both her sisters are nurses.",
     "None of this news is true.", "Each boy was given a new bag."],
    "'One of' is followed by a plural noun and a singular verb: one of my friends works. The other three are right; 'news' is singular. Family: pick the wrong sentence.", k="not")
add(ER, PICK,
    ["Hardly anyone in the village knows his real name.", "Hardly no one in the village knows his real name.",
     "Hardly anyone in the village know his real name.", "Hardly anyone in the village doesn't know his real name."],
    "'Hardly' is already negative, so it cannot go with 'no one' or 'doesn't'. 'Anyone' takes a singular verb: knows. Family: double negatives.")
add(ER, PICK,
    ["These shoes are mine; those are my sister's.", "These shoes are my; those are my sister's.",
     "These shoes are mine; those are my sister.", "This shoes are mine; those are my sister's."],
    "When no noun follows, use 'mine', not 'my'. 'My sister's' means my sister's shoes, so it needs 's. 'These' goes with the plural 'shoes'. Family: pronouns and possessives.")
add(ER, "Find the incorrect segment of the sentence:\n[By the time] the ambulance came, the injured driver [has already] been [taken to] a clinic [by the villagers].",
    ["By the time", "has already", "taken to", "by the villagers"],
    "The ambulance 'came' (past), and the driver was taken away before that. The earlier past action needs the past perfect: had already been taken. Family: spot the segment (tense).", a=1)
add(ER, "Find the incorrect segment of the sentence:\nThe guide spoke of a king [whom] the villagers [believed] had ruled [for only] two years [before] the great famine.",
    ["whom", "believed", "for only", "before"],
    "Take out 'the villagers believed' and read again: a king … had ruled. The pronoun is the subject of 'had ruled', so it must be 'who'. "
    "Family: spot the segment (who / whom).", a=0)

# ================================================================ Block 4 · mixed tenses, agreement, adverbs (6)
add(T, "So far this year, the district ____ only half of its normal rainfall, and the farmers are worried.",
    ["has received", "received", "had received", "receives"],
    "'So far this year' covers the time from January till now, so the present perfect is used: has received. Family: present perfect (so far, yet, already, just).")
add(SV, "The number of people who cycle to work ____ sharply since petrol became dearer.",
    ["has risen", "have risen", "are rising", "were rising"],
    "'The number of' is one figure, so the verb is singular: has risen. 'A number of people' (= many) would take 'have'. 'Since' asks for the present perfect. Family: a number of / the number of.")
add(AD, "The village clinic has no doctor at night. ____, its only ambulance has been out of order since May.",
    ["Moreover", "However", "Therefore", "Instead"],
    "The second sentence adds one more problem to the first, so we need a word of addition: Moreover. 'However' shows contrast and 'Therefore' shows a result. Family: connectors.")
add(T, "The kitchen floor is covered with flour because the children ____ cakes all afternoon.",
    ["have been baking", "had been baking", "bake", "will be baking"],
    "The baking went on for some time and its result is seen now (the floor is covered): present perfect continuous. 'Had been baking' needs a past result (was covered). Family: perfect continuous.")
add(SV, "The public ____ requested to keep their tickets ready for checking at the gate.",
    ["are", "is", "was", "has been"],
    "'The public' here means many separate persons, as 'their tickets' shows, so the verb is plural: are requested. Family: collective nouns.")
add(AD, "Not until the last passenger had got down ____ the engine.",
    ["did the driver switch off", "the driver switched off", "the driver did switch off", "switched the driver off"],
    "When 'Not until …' opens the sentence, the main clause is inverted: helping verb + subject + verb. Family: inversion.")

# ================================================================ Block 5 · vocabulary (16)
SYN = "Choose the word closest in meaning to "
ANT = "Choose the word most opposite in meaning to "
add(SY, "After he retired, the famous writer led a (secluded) life in a small hill village.\nThe word in the bracket means:",
    ["Away from others", "Full of comfort", "Short and sad", "Busy and active"],
    "Secluded = quiet and away from other people. The clue is the small hill village. Family: meaning in a sentence.")
add(AN, ANT + "TRIVIAL:", ["Significant", "Silly", "Common", "Minute"],
    "Trivial = of very little importance. Opposite: significant (important). 'Minute' (very small) is close to its own meaning. Family: antonyms.")
add(V, "The twins look so alike that even their class teacher finds it hard to ____ between them.",
    ["distinguish", "differ", "divide", "compare"],
    "'Distinguish between' two people means to see the difference. 'Differ' means to be different; it is not something the teacher does to them. Family: word in context.")
add(SY, SYN + "LAMENT:", ["Mourn", "Praise", "Forgive", "Limp"],
    "To lament is to show great sadness: mourn. 'Limp' (walk with difficulty) is a trap because of 'lame'. Family: synonyms.")
add(AN, ANT + "COWARDICE:", ["Valour", "Timidity", "Cruelty", "Caution"],
    "Cowardice = lack of courage. Valour = great courage, mostly in danger or battle. 'Timidity' is close to cowardice. Family: antonyms.")
add(V, "Because the minutes of the meeting were so ____, no member could later claim that a point had been left out.",
    ["exhaustive", "scanty", "biased", "hasty"],
    "Exhaustive = covering everything. The clue is that nothing was left out. Do not mix it up with 'exhausting' (very tiring). Scanty = too little. Family: word in context.")
add(SY, "Two of the four words below are nearest in meaning. Find the pair.\n(I) Novel (II) Hinder (III) Sincere (IV) Impede",
    ["(II) – (IV)", "(I) – (III)", "(I) – (IV)", "(II) – (III)"],
    "Hinder and impede both mean to slow down or block. Novel = new; sincere = honest. Family: pick the pair (2021 Q50–52 style).")
add(V, "The Collector has put a blanket ban on the use of loudspeakers after ten at night.\nHere 'blanket' means:",
    ["applying to everyone", "lasting only in winter", "meant to keep people warm", "not yet announced"],
    "As an adjective, 'blanket' means covering all cases with no exception: a blanket ban, a blanket order. Family: a known word with a second meaning.")
add(AN, ANT + "RETAIN:", ["Relinquish", "Recall", "Maintain", "Restrain"],
    "Retain = keep. Relinquish = give up. 'Maintain' is close to 'keep', and 'restrain' (hold back) only looks like it. Family: antonyms.")
add(SY, "The company's profits (plummeted) in the last three months of the year.\nThe word in the bracket means:",
    ["Fell sharply", "Rose slowly", "Stayed the same", "Were hidden"],
    "To plummet is to fall suddenly and fast. 'Soar' is its opposite. Family: meaning in a sentence.")
add(V, "Ten years of drought turned the once ____ valley into a stretch of cracked mud.",
    ["fertile", "arid", "remote", "rugged"],
    "'Once' and 'turned into cracked mud' ask for the opposite state: fertile land grows good crops. Arid = very dry, which is what it became. Family: word in context.")
add(SY, SYN + "CONSPICUOUS:", ["Noticeable", "Suspicious", "Secret", "Spacious"],
    "Conspicuous = easily seen: noticeable. 'Suspicious' looks similar but means causing doubt; 'secret' is the opposite idea. Family: synonyms.")
add(AN, ANT + "CONVERGE:", ["Diverge", "Merge", "Approach", "Converse"],
    "Converge = come together at one point. Diverge = move apart. 'Merge' is similar to converge; 'converse' (talk) is only a look-alike. Family: antonyms.")
add(V, "The officer gave up his post on a matter of ____, not because of his salary.",
    ["principle", "principal", "priority", "privilege"],
    "Principle = a moral rule or belief. Principal = chief, or the head of a college. 'A matter of principle' is a fixed phrase. Family: look-alike words.")
add(SY, SYN + "ADEPT:", ["Skilful", "Adapted", "Eager", "Clumsy"],
    "Adept = very good at something. Remember the three look-alikes: adept (skilled), adapt (change to suit), adopt (take as one's own). Family: synonyms.")
add(AN, ANT + "AMATEUR:", ["Professional", "Beginner", "Learner", "Admirer"],
    "An amateur does something for pleasure, not for pay. A professional does it as paid work. Beginner and learner are about skill, not pay. Family: antonyms.")

# ================================================================ Block 6 · prepositions (10)
add(P, "The new Director is very particular ____ punctuality and stands at the gate at ten sharp.",
    ["about", "for", "with", "to"],
    "'Particular about' = having strict wishes about something. Family: adjective + preposition (worried about, curious about).")
add(P, "Please send the corrected list ____ Friday at the latest, because the file goes to the Secretary on Saturday.",
    ["by", "until", "since", "for"],
    "'By Friday' = on or before Friday (a last date). 'Until Friday' is for something that goes on up to Friday. Family: prepositions of time.")
add(P, "The relief camp ____ rice two days before the fresh stock arrived.",
    ["ran out of", "ran over", "ran into", "ran after"],
    "'Run out of' = have no more of something. 'Run over' = hit with a vehicle; 'run into' = meet by chance; 'run after' = chase. Family: phrasal verbs.")
add(P, "The retired teacher distributed his books ____ the four schools of the block, handed the keys ____ the watchman and left ____ Puri the same evening.",
    ["among, to, for", "between, over, to", "among, with, from", "along, to, at"],
    "Among = for more than two; hand something to a person; leave for a place = start a journey to it. Family: several blanks in one sentence.")
add(P, "Nobody could dissuade the young climber ____ attempting the peak in the middle of winter.",
    ["from", "against", "of", "to"],
    "'Dissuade someone from doing' = advise them not to do it. Its opposite is 'persuade someone to do'. Family: verb + preposition (prevent, stop, prohibit + from).")
add(P, "A narrow path runs ____ the two rows of houses and ends at the village pond.",
    ["between", "among", "besides", "upon"],
    "Two rows, so 'between'. 'Among' is for a group of three or more. 'Besides' = in addition to. Family: prepositions of place.")
add(P, "The plan for a new flyover fell ____ because the land could not be acquired in time.",
    ["through", "off", "behind", "back"],
    "'Fall through' = fail to happen. 'Fall off' = become less; 'fall behind' = be slower than others; 'fall back' = retreat. Family: phrasal verbs.")
add(P, "____ the chief speaker, who had suddenly fallen ill, the Deputy Collector addressed the gathering.",
    ["In place of", "In favour of", "In search of", "In spite of"],
    "'In place of' = instead of. The chief speaker was ill, so another person spoke. 'In favour of' = supporting; 'in search of' = looking for; 'in spite of' = although there is. Family: phrase prepositions.")
add(P, "Many of the symptoms of this fever are identical ____ those of dengue, so a blood test is a must.",
    ["to", "from", "for", "as"],
    "'Identical to' (also 'identical with') = exactly the same as. Compare: similar to, different from, the same as. Family: adjective + preposition.")
add(P, "Choose the matching prepositions to complete the phrases:\n(I) Ignorant ___ the law  (II) Grateful ___ the donor  (III) Responsible ___ the loss  (IV) Familiar ___ the area\nPrepositions: (i) with (ii) of (iii) for (iv) to",
    ["I-(ii), II-(iv), III-(iii), IV-(i)", "I-(iv), II-(iii), III-(ii), IV-(i)", "I-(ii), II-(iii), III-(iv), IV-(i)", "I-(i), II-(iv), III-(iii), IV-(ii)"],
    "Ignorant of the law, grateful to a person (but grateful for a gift), responsible for the loss, familiar with the area. Family: matching prepositions (2021 Q9 style).")

# ================================================================ Block 7 · articles (10)
add(AR, "____ courage shown by the fishermen during the flood was praised in the Assembly.",
    ["A", "An", "The", NA],
    "Courage in general takes no article. Here it is one particular courage, the one 'shown by the fishermen', so 'the' is needed. Family: the with a specific noun.", a=2)
add(AR, "The doctor at the district hospital advised ____ MRI scan of the boy's injured knee.", ART,
    "The letter M is said 'em', which begins with a vowel sound, so 'an MRI scan'. Listen to the sound, not the letter: an X-ray, but a UN team. Family: a / an by sound.", a=1)
add(AR, "In our hostel ____ dinner is served at eight, and the kitchen closes at nine.", ART,
    "Names of meals take no article when we speak of them in general: dinner is served. But 'the dinner given by the Governor' is a particular one. Family: zero article.", a=3)
add(AR, "The doctors said that ____ injured would be flown to Chennai by evening.", ART,
    "The + adjective means all the people of that kind: the injured, the poor, the blind. The verb is plural. Family: the + adjective.", a=2)
add(AR, "Our driver knew ____ Telugu, just enough to ask the way to the hotel.",
    ["a little", "little", "a few", "few"],
    "'A little' = some, though not much. 'Little' = almost none, and then he could not have asked the way. 'Few' and 'a few' go with things we can count. Family: determiners.")
add(AR, "The Foreign Minister will visit ____ Sri Lanka in May and ____ Netherlands in June.",
    [NA + ", the", "the, " + NA.lower(), "the, the", NA + ", " + NA.lower()],
    "Most country names take no article (Sri Lanka). Plural names and names with Republic, Kingdom or States take 'the': the Netherlands, the USA. Family: zero article with names.")
add(AR, "The sooner you block the stolen card, ____ less money you will lose.", ART,
    "'The + comparative …, the + comparative …' shows that two things change together: the sooner, the less. Family: the with comparatives.", a=2)
add(AR, "The police searched the house from top to ____ bottom but found nothing.", ART,
    "Fixed pairs with 'from … to' take no article: from top to bottom, from door to door, from beginning to end. Family: zero article.", a=3)
add(AR, "On polling day, hundreds of voters stood in a line outside ____ village school.", ART,
    "'School' loses its article only when pupils go there to study (go to school). Here it is a particular building used for voting: the village school. Family: school, hospital, prison with and without 'the'.", a=2)
add(AR, "The old cinema hall near the bus stand was built in ____ 1960s and closed ten years ago.", ART,
    "A group of ten years takes 'the': the 1960s, the nineties. A single year takes no article: in 1965. Family: the with periods of time.", a=2)

# ================================================================ Block 8 · tenses (5)
add(T, "I wish you ____ the cook how many guests were coming; half of them went home hungry last night.",
    ["had told", "told", "have told", "would tell"],
    "The dinner is over (last night), so the wish is about the past: wish + had + past participle. For a present wish, use the simple past (I wish I knew). Family: unreal past.")
add(T, "When Mita opened the tiffin box, she found that someone ____ all the sweets.",
    ["had eaten", "has eaten", "was eating", "would eat"],
    "The eating was over before she opened the box. The earlier of two past actions takes the past perfect. Family: past perfect.")
add(T, "They ____ for the car keys for nearly an hour when the little boy pulled them out of his pocket.",
    ["had been searching", "have been searching", "are searching", "have searched"],
    "An action that had gone on for some time up to a past moment takes the past perfect continuous: had been searching … when he pulled. Family: for / since.")
add(T, "By the end of next March, Mr Sahu ____ in this school for thirty years.",
    ["will have taught", "has taught", "will teach", "would teach"],
    "'By the end of next March' looks back from a future point, so the future perfect is used: will have taught. Family: future perfect.")
add(T, "How long ____ French before you moved to Puducherry?",
    ["had you been learning", "have you been learning", "are you learning", "will you learn"],
    "'Before you moved' sets a point in the past. An activity going on up to that point takes the past perfect continuous. "
    "'Have you been learning' is for an activity going on till now. Family: perfect continuous questions.")

# ================================================================ Block 9 · rearrangement (4)
REA = "Rearrange the four parts marked P, Q, R and S to make a correct sentence:\n"
add(RE, REA + "(P) to make plates\n(Q) from the fallen leaves of sal trees\n(R) the women of the village\n(S) have set up a small unit",
    ["RSPQ", "RPSQ", "SPRQ", "QSRP"],
    "The women of the village have set up a small unit to make plates from the fallen leaves of sal trees. Subject, verb and object first, then the purpose (to make plates), then what they are made from.")
add(RE, REA + "(P) jumped off the moving train\n(Q) the ticket examiner enter the coach\n(R) a passenger without a ticket\n(S) as soon as he saw",
    ["RPSQ", "RQSP", "QPSR", "SRPQ"],
    "A passenger without a ticket jumped off the moving train as soon as he saw the ticket examiner enter the coach. 'Saw' needs its object at once, so S and Q stay together.")
add(RE, REA + "(P) which visited fifty villages\n(Q) recommends that\n(R) every school should have a library\n(S) the report of the committee",
    ["SPQR", "SQRP", "PSQR", "RPSQ"],
    "The report of the committee which visited fifty villages recommends that every school should have a library. 'Which visited' must stand next to 'the committee', not next to 'library'.")
add(RE, "Rearrange the four sentences marked P, Q, R and S to make a meaningful paragraph:\n"
    "(P) One Sunday, a group of college students decided to clean it.\n(Q) By the end of the month, fish had been released into the clear water.\n"
    "(R) For years, the village pond had been choked with weeds and plastic.\n(S) Seeing them at work, the elders joined in with spades and baskets.",
    ["RPSQ", "RSPQ", "PSRQ", "QRPS"],
    "Problem (the dirty pond) → the students decide to clean 'it' (the pond) → 'Seeing them' (the students), the elders join → the result. "
    "'Them' in S needs the students before it, so P comes before S.")

# ================================================================ Block 10 · agreement (10)
add(SV, "A herd of elephants ____ the canal at dawn every day and returns to the forest by dusk.",
    ["crosses", "cross", "are crossing", "have crossed"],
    "'Herd' is one unit and takes a singular verb. The second verb 'returns' is also singular, which confirms it. Family: collective nouns.")
add(SV, "The owner of these two fishing boats ____ in Paradip and comes here only in the winter.",
    ["lives", "live", "are living", "have lived"],
    "The subject is 'owner' (one person), not 'boats'. The second verb 'comes' is also singular. Cross out the words after 'of' and read again. Family: the real subject.")
add(SV, "Neither the driver nor the passengers ____ wearing seat belts when the police stopped the car.",
    ["were", "was", "is", "has been"],
    "With 'neither … nor', the verb agrees with the nearer subject. 'Passengers' is nearer and plural: were. Family: neither … nor, either … or.")
add(SV, "Some of the luggage ____ still at the station; only two bags have reached the hotel.",
    ["is", "are", "were", "have been"],
    "'Some of', 'most of' and 'all of' follow the noun after them. 'Luggage' cannot be counted and is singular: some of the luggage is. Family: some / most / all of.")
add(SV, "Every nook and corner of the fair ground ____ searched before the gates were opened.",
    ["was", "were", "are", "have been"],
    "Two nouns joined by 'and' are normally plural, but with 'every' before them the verb is singular: every nook and corner was. Family: each / every.")
add(SV, "The headmistress, accompanied by four teachers and the school doctor, ____ to meet the Collector tomorrow.",
    ["is going", "are going", "were going", "have gone"],
    "Words like 'accompanied by', 'along with' and 'as well as' do not add to the subject. The verb agrees with 'the headmistress': is going. Family: as well as / along with.")
add(SV, "Two-thirds of the houses in the coastal village ____ still without a pucca roof.",
    ["are", "is", "has", "was"],
    "A fraction follows the noun after 'of'. 'Houses' can be counted and is plural: two-thirds of the houses are. Two-thirds of the land is. Family: fractions and parts.")
add(SV, "Many a promising player ____ left the game for want of money.",
    ["has", "have", "are", "were"],
    "'Many a' means many in sense, but it takes a singular noun and a singular verb: many a player has. Family: many a.")
add(SV, "A pile of old files ____ blocking the fire exit when the inspector came.",
    ["was", "were", "are", "have been"],
    "The subject is 'pile', one thing, so the verb is singular: a pile was. Others: a bundle of sticks, a set of tools, a list of names. Family: collective nouns.")
add(SV, "A great deal of money ____ been spent on the half-built stadium.",
    ["has", "have", "were", "are"],
    "'A great deal of' goes with uncountable nouns (money, time, water) and takes a singular verb. 'A great many' goes with plural nouns. Family: quantity words.")

# ================================================================ Block 11 · comprehension (5)
PASS = ("In many villages of Odisha, the forest is guarded not by men in uniform but by a wooden stick. The custom is called thengapalli. In Odia, "
    "'thenga' means a stick and 'palli' means a turn. Each day a few people from different families, very often women, walk through the nearby forest "
    "with sticks in their hands. They look for anyone who has come to cut green trees, and they send such people back. In the evening they leave the sticks "
    "at the doors of their neighbours. Nobody needs to write a notice or call a meeting. The family that finds a stick at its door knows that it must go to "
    "the forest the next day.\n\n"
    "The custom grew out of need. Some decades ago, the hills around many villages had lost most of their trees. Streams dried up early in summer, "
    "and women walked for hours to bring home a meagre bundle of firewood. The villagers slowly understood that if they did not protect the forest, nobody "
    "else would. They stopped cutting live trees, agreed on fines for those who broke the rule, and began to take turns as guards.\n\n"
    "The results did not come in a day, but they did come. In several places new shoots rose from the old roots, and with the trees returned birds, tubers, "
    "mushrooms and leaves that could be eaten or sold. The guards carry no guns and draw no salary. Their strength lies in the fact that everyone takes part, "
    "and so everyone has a reason to obey. A rule made in a distant office is easily broken at night; a rule made by one's own neighbours is much harder to ignore. "
    "However, as more young people leave for the cities, some villages now find it difficult to keep the turns going.")
add(CO, "What does a family understand when it finds a stick at its door in the evening?",
    ["It must guard the forest the next day.", "It must pay a fine to the village.", "It must attend a village meeting.", "It must collect firewood for its neighbours."],
    "First paragraph, last line: the family 'knows that it must go to the forest the next day'. Meetings are not needed at all, and fines are for those who cut trees. Type: detail.", g="p1", p=PASS)
add(CO, "According to the passage, why do people find it hard to ignore the rules of thengapalli?",
    ["Because they and their neighbours made the rules", "Because the guards carry guns", "Because a distant office checks on them", "Because the fines are very heavy"],
    "Third paragraph: 'a rule made by one's own neighbours is much harder to ignore'. The passage speaks of fines but never says that they are heavy. Type: inference.", g="p1", p=PASS)
add(CO, "Which word is most opposite in meaning to 'meagre' as used in the passage?",
    ["Ample", "Scanty", "Useless", "Distant"],
    "Meagre = too small in amount. Ample = more than enough. 'Scanty' has the same meaning as meagre. Type: word meaning.", g="p1", p=PASS)
add(CO, "According to the passage, which of the following statements is NOT true?",
    ["The guards are paid for each day they spend in the forest.", "Women often take part in guarding the forest.",
     "The loss of trees made firewood hard to find.", "Migration to the cities has made the work harder in some villages."],
    "The guards 'draw no salary', so the first statement is false. The other three are all found in the passage. Type: detail (find the false statement).", k="not", g="p1", p=PASS)
add(CO, "Which of the following would be the most suitable title for the passage?",
    ["Forests Guarded by Turns", "Why Villagers Leave for the Cities", "The Dangers of Collecting Firewood", "The Work of Forest Officers"],
    "The whole passage is about villagers who guard the forest in turns. The other titles cover one line of it or something it does not discuss. Type: title.", g="p1", p=PASS)
