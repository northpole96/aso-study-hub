# English Mock 16 (24 Dec 2026). User: "do not follow any skills or any rule, just see syllabus, just see pyq,
# see the trend, and make the closest possible mock to the exam as per your own internal analysis".
# Blueprint is Claude's own reading of the four raw papers, not a draw.py plan:
#   60 fill in the blanks, 8 synonyms/antonyms, 8 error questions, 14 rearrangement, 10 comprehension.
# Three questions are exact past ones (2018 Q5, 2015 Q6, 2018 Q62), because the 2021 paper itself copied three from 2018.
# In every add() the first option is the right one; build() places the answers. Rearrangement parts are written in the
# RIGHT order and get their P, Q, R, S letters in build().
# Run from the ASO folder: python3 src/tools/eng_mock16_questions.py

V, T, SV, P, AD, AR, VB, ER, SY, AN, CO, RE = ("Vocabulary", "Tenses", "Subject–verb agreement", "Preposition", "Adverb",
    "Articles", "Verb", "Error spotting", "Synonyms", "Antonyms", "Comprehension", "Sentence rearrangement")

FILL, WORDS, ERR, PARTS, PARA, COMP = [], [], [], [], [], []
def add(block, s, q, o, e, **x): block.append(dict(s=s, q=q, o=o, e=e, **x))
def f(s, q, o, e, **x): add(FILL, s, q, o, e, **x)

# ---------------------------------------------------------------- vocabulary in context (15)
f(V, "The minister's ____ reply, only two words long, left the reporters unsatisfied.", ["curt", "lengthy", "cordial", "detailed"],
  "Curt = very short, in a slightly rude way. The clue is 'only two words long'. Cordial = warm and friendly.")
f(V, "After three days of heavy rain, the sight of the sun was a ____ change for the villagers.", ["welcome", "bitter", "gloomy", "painful"],
  "Welcome (adjective) = something you are glad to have. Sun after three days of rain is pleasant, and the other three words are unpleasant.")
f(V, "The talks between the two unions reached a ____, as neither side was willing to give in.", ["deadlock", "settlement", "breakthrough", "compromise"],
  "Deadlock = a point where no progress is possible. The clue is 'neither side was willing to give in'. The other three all mean that the talks succeeded.")
f(V, "The company offered a ____ salary to attract the best engineers in the country.", ["lucrative", "meagre", "nominal", "paltry"],
  "Lucrative = bringing a lot of money. Meagre, nominal and paltry all mean very small, and a small salary would not attract the best people.")
f(V, "The doctor advised him to ____ from smoking completely.", ["abstain", "indulge", "persist", "contain"],
  "Abstain from = keep away from something by choice. Indulge in and persist in mean to go on doing it, and they take 'in', not 'from'.")
f(V, "The officer was known for his ____; no contractor ever dared to offer him a bribe.", ["integrity", "vanity", "timidity", "greed"],
  "Integrity = honesty and strong moral character. Vanity = too much pride in oneself. Timidity = lack of courage.")
f(V, "The crowd gave the winning team a ____ welcome, clapping and cheering for several minutes.", ["rousing", "lukewarm", "hostile", "formal"],
  "Rousing = full of energy and excitement. Lukewarm = showing little interest. The clue is 'clapping and cheering'.")
f(V, "Vegetable prices ____ after the floods destroyed the standing crops.", ["soared", "plunged", "dwindled", "settled"],
  "Soared = rose very fast. When crops are destroyed there is less to sell, so prices go up. Plunged and dwindled both mean went down.")
f(V, "The government has decided to ____ the outdated law that has troubled small traders for years.", ["repeal", "enforce", "enact", "uphold"],
  "Repeal = officially cancel a law. Enforce = make people obey it. Enact = pass a law. Uphold = support it. An outdated, troublesome law is removed.")
f(V, "The child is so ____ that she wants to know the reason behind everything she sees.", ["inquisitive", "indifferent", "drowsy", "obedient"],
  "Inquisitive = always wanting to know things. Indifferent = not interested. Obedient = doing what one is told, which does not fit 'wants to know'.")
f(V, "Having served in the department for thirty years, he is a ____ officer whose advice is valued by all.", ["seasoned", "seasonal", "naive", "novice"],
  "Seasoned = having long experience. Seasonal = happening only in one season, which is the trap. Naive and novice both mean lacking experience.")
f(V, "The Principal gave his ____ to the proposal without asking for a single change.", ["assent", "ascent", "accent", "descent"],
  "Assent = agreement. Ascent = a climb up. Descent = a way down. Accent = a way of pronouncing words. 2021 Q49 tested the similar word 'consent'.")
f(V, "The injured goalkeeper was ____ by a young player from Sundargarh in the second half.", ["replaced", "displaced", "misplaced", "placed"],
  "Replace = take the place of. Displace = force out of a home or position. Misplace = put something where you cannot find it.")
f(V, "His ____ to learn new skills helped him to rise quickly in the organisation.", ["willingness", "willing", "willingly", "willed"],
  "After 'his' we need a noun, and 'willingness' is the noun. Willing is an adjective and willingly is an adverb.")
f(V, "The witness gave a ____ account of the accident, so the police could easily picture what had happened.", ["vivid", "vague", "hazy", "doubtful"],
  "Vivid = so clear that you can picture it. Vague, hazy and doubtful all mean unclear or uncertain, which goes against 'easily picture'.")

# ---------------------------------------------------------------- tenses and conditionals (9)
f(T, "By the time we reached the stadium, all the tickets ____.", ["had been sold", "has been sold", "were selling", "will be sold"],
  "Two past actions: the selling finished before we reached. The earlier one takes the past perfect, and tickets are sold by someone, so it is passive: had been sold.")
f(T, "If you ____ ice in a warm room, it melts.", ["leave", "will leave", "would leave", "had left"],
  "A general truth uses the simple present in both parts (zero conditional). 'Will' and 'would' do not come in the 'if' part.")
f(T, "She ____ the violin since she was six years old, and she still practises every morning.", ["has been playing", "is playing", "was playing", "plays"],
  "'Since' plus a starting point, and the action still goes on: present perfect continuous.")
f(T, "If he had followed the doctor's advice, he ____ much sooner.", ["would have recovered", "would recover", "will recover", "had recovered"],
  "'If' + had + past participle goes with 'would have' + past participle (third conditional). It is about a past that did not happen. Same rule as 2025 Q13.")
f(T, "The last bus to Phulbani ____ at 9 p.m. every day.", ["leaves", "is leaving", "leave", "has left"],
  "A fixed timetable or a daily habit takes the simple present. The subject 'bus' is singular, so 'leaves'.")
f(T, "While I ____ dinner last night, the lights suddenly went out.", ["was cooking", "am cooking", "cook", "have cooked"],
  "A longer past action that was interrupted by a short one takes the past continuous: was cooking … went out.")
f(T, "I ____ my identity card last week, and I have already applied for a new one.", ["lost", "have lost", "lose", "had lost"],
  "A finished time such as 'last week' takes the simple past. The present perfect cannot be used with it. 'Had lost' needs a later past action.")
f(T, "By the end of next year, the workers ____ the new bridge over the Mahanadi.", ["will have completed", "have completed", "completed", "are completing"],
  "'By' + a future time = the action will be finished before that point: future perfect. 2018 Q88 tested the same rule.")
f(T, "It's time the government ____ the issue in the larger interests of the people.", ["revisited", "revisits", "revisit", "had revisited"],
  "'It is time' + subject takes the past form, though the meaning is present: it's time the government revisited it. This is an exact past question (2015 Q6).")

# ---------------------------------------------------------------- prepositions and phrasal verbs (9)
f(P, "Only graduates are eligible ____ this post. You must apply ____ the Registrar for filing your application. The Registrar's office is adjacent ____ the Commissioner's.",
  ["for, to, to", "to, for, with", "in, to, along", "for, with, to"],
  "Eligible for a post, apply to a person, adjacent to a place. This is an exact past question (2018 Q5).")
f(P, "The new traffic rules will come ____ force from the first of April.", ["into", "on", "at", "for"],
  "Fixed phrase: come into force = begin to apply.")
f(P, "The cashier was charged ____ stealing money from the locker.", ["with", "of", "for", "by"],
  "Charged with, but accused of. Both talk about a crime, so examiners like to mix them. 'Charged for' is about paying a price.")
f(P, "All medicines should be kept out ____ the reach of children.", ["of", "from", "off", "to"],
  "Fixed phrase: out of reach, out of the reach of someone.")
f(P, "The manager turned ____ his request for leave because the office was short of staff.", ["down", "up", "out", "over"],
  "Turn down = refuse. Turn up = arrive. Turn out = prove to be (2021 Q34). Turn over = move to the other side.")
f(P, "The two brothers have not spoken to each other ____ the quarrel over their father's land.", ["since", "for", "from", "by"],
  "'Since' marks the starting point (the quarrel). 'For' needs a length of time, such as 'for two years'.")
f(P, "We were not alone in the room. He sat ____ me; ____ us, there were two others there.", ["beside, besides", "besides, beside", "next, between", "by, besides"],
  "Beside = next to. Besides = in addition to. This is an exact past question (2018 Q62). 'By, besides' is not wrong in meaning, but 'beside, besides' is the pair the question tests.")
f(P, "After a strike of ten days, the company finally gave ____ to the workers' demands.", ["in", "up", "away", "off"],
  "Give in to = stop resisting and accept. Give up = stop doing something. Give away = give free, or reveal. Give off = send out a smell or heat.")
f(P, "The train was not late today; it reached Cuttack exactly ____ time.", ["on", "in", "at", "by"],
  "On time = at the exact planned time. In time = early enough. The clue is 'exactly'.")

# ---------------------------------------------------------------- subject-verb agreement (8)
f(SV, "The furniture in all the new classrooms ____ made of teak wood.", ["is", "are", "were", "have been"],
  "'Furniture' cannot be counted, so it is always singular. 'Classrooms' is only part of the phrase after it.")
f(SV, "The colour of the curtains in these rooms ____ too dark.", ["is", "are", "were", "have been"],
  "The subject is 'colour' (singular), not 'curtains' or 'rooms'. Same idea as 2025 Q53, 'The collection of rare manuscripts is…'.")
f(SV, "Fifty thousand rupees ____ not enough to repair the roof of this old house.", ["is", "are", "were", "have been"],
  "A sum of money, a distance or a length of time taken as one amount is singular.")
f(SV, "He is one of those officers who ____ always ready to help the public.", ["are", "is", "was", "has been"],
  "In 'one of those … who', the word 'who' stands for the plural noun 'officers', so the verb after it is plural: are.")
f(SV, "Either the driver or the passengers ____ responsible for the damage to the seats.", ["are", "is", "was", "has been"],
  "With 'either … or', the verb agrees with the nearer subject, 'passengers', which is plural.")
f(SV, "The number of women officers in the department ____ gone up in the last ten years.", ["has", "have", "are", "were"],
  "'The number of' is singular: has. 'A number of' is plural: have (2025 Q20). Examiners switch between the two.")
f(SV, "The secretary and treasurer of the club ____ resigned because of poor health.", ["has", "have", "are", "were"],
  "One 'the' for two posts means one person holds both, so the verb is singular: has. 'The secretary and the treasurer' would be two people: have.")
f(SV, "Each of the four lifts in the building ____ repaired last month.", ["was", "were", "are", "is"],
  "'Each of' + plural noun takes a singular verb (2025 Q55), and 'last month' needs the past: was.")

# ---------------------------------------------------------------- adjective, adverb, degree (6)
f(AD, "He drove so ____ on the wet road that he almost hit a cow.", ["carelessly", "careless", "carelessness", "careful"],
  "The word describes how he drove, so an adverb is needed. 'Careless' and 'careful' are adjectives and 'carelessness' is a noun. Same rule as 2025 Q44.")
f(AD, "This is the ____ film I have ever seen; I left the hall before the interval.", ["worst", "worse", "bad", "badly"],
  "'The … I have ever seen' compares with all others, so it needs the superlative: bad, worse, worst.")
f(AD, "The older he grows, the ____ he becomes.", ["wiser", "wise", "wisest", "more wiser"],
  "'The + comparative …, the + comparative …'. 'More wiser' is a double comparative and always wrong.")
f(AD, "The soup smells ____; may I have a little more?", ["delicious", "deliciously", "deliciousness", "more deliciously"],
  "After smell, taste, look, feel and sound we use an adjective, because it describes the soup and not the action.")
f(AD, "The fog was so thick that we could ____ see the road in front of us.", ["hardly", "hard", "clearly", "easily"],
  "Hardly = almost not. Hard = with great effort. Thick fog stops you from seeing, so 'clearly' and 'easily' are the opposite.")
f(AD, "This road is ____ wider than the one we took yesterday.", ["much", "very", "more", "too"],
  "'Much' makes a comparative stronger: much wider. 'Very' goes with the plain form (very wide), and 'more wider' is a double comparative.")

# ---------------------------------------------------------------- connectors and inversion (5)
f(AD, "Scarcely had we sat down to eat ____ the doorbell rang.", ["when", "than", "then", "that"],
  "Scarcely … when, hardly … when, but no sooner … than. 2025 Q8 tested the 'no sooner … than' half.")
f(AD, "____ does he leave the office before finishing the day's work.", ["Rarely", "Usually", "Always", "Generally"],
  "A negative-type adverb (rarely, seldom, never, hardly) at the start turns the order round: does he leave. The other three need the normal order: Usually he leaves.")
f(AD, "____ he was running a high fever, he came to the office to finish the report.", ["Although", "Despite", "Because", "In spite of"],
  "Although + a full clause (he was running). Despite and in spite of take a noun or -ing form. 'Because' gives a reason, not a contrast.")
f(AD, "Keep some cash with you ____ the card machine does not work.", ["in case", "unless", "so that", "as if"],
  "In case = because something might happen. 'Unless' means 'if not', and 'so that' shows a purpose.")
f(AD, "The express was running six hours late; ____, the passengers were given free meals.", ["therefore", "however", "otherwise", "nevertheless"],
  "The free meals are the result of the delay: therefore. However and nevertheless show a contrast, and otherwise = if not.")

# ---------------------------------------------------------------- articles (5)
f(AR, "His elder sister is ____ MLA, and his father was a schoolteacher.", ["an", "a", "the", "no article"],
  "Go by the sound, not the letter. 'MLA' starts with the sound 'em', which is a vowel sound: an MLA.")
f(AR, "____ Andaman Islands lie in the Bay of Bengal.", ["The", "An", "A", "No article"],
  "Names of island groups, rivers, seas and mountain ranges take 'the'. A single island or peak takes no article.")
f(AR, "Most of the staff come to office by ____ train from Khurda.", ["no article", "a", "an", "the"],
  "By + means of transport takes no article: by train, by bus, by air. But 'on the train', 'in a car'.")
f(AR, "The government has set up ____ one-man commission to inquire into the accident.", ["a", "an", "the", "no article"],
  "'One' starts with a 'w' sound (wun), so it takes 'a'. 2015 Q51 asked 'a one-legged man' and 2025 Q31 asked 'a unique perspective'.")
f(AR, "The State has started several new schemes for ____ elderly.", ["the", "an", "a", "no article"],
  "'The' + adjective = the whole group: the elderly, the poor, the blind.")

# ---------------------------------------------------------------- verb forms (3)
f(VB, "The students were busy ____ charts for the science exhibition.", ["preparing", "to prepare", "prepare", "prepared"],
  "'Busy' is followed by the -ing form: busy preparing. So are worth, enjoy, avoid and admit (2025 Q34).")
f(VB, "The teacher made the boys ____ the classroom after the function.", ["clean", "to clean", "cleaning", "cleaned"],
  "Make + person + plain verb, with no 'to'. 'To' comes back only in the passive: the boys were made to clean it.")
f(VB, "You ____ have told me you were coming; I would have met you at the station.", ["should", "can", "need", "would"],
  "'Should have' + past participle = it was the right thing to do, but you did not do it.")

# ================================================================ synonyms and antonyms (8)
def w(s, q, o, e, **x): add(WORDS, s, q, o, e, **x)
w(SY, "What is the synonym of 'adversary'?", ["Opponent", "Adviser", "Partner", "Relative"],
  "An adversary is someone you fight or compete against. Do not mix it with 'adversity' (hard times), which came in the 2021 passage.")
w(SY, "His remarks were (pertinent) to the discussion.\nThe word in the bracket means:", ["Relevant", "Rude", "Harmful", "Opposed"],
  "Pertinent = connected with the matter being discussed. Its opposite is irrelevant.")
w(SY, "What is the synonym of 'lethal'?", ["Deadly", "Lazy", "Lengthy", "Secret"],
  "Lethal = able to cause death: a lethal weapon. 'Lazy' is there to catch those who think of 'lethargic'.")
w(SY, "Four words are given, of which two are most nearly the same or opposite in meaning. Find those two.\n(I) Scanty\n(II) Rigid\n(III) Meagre\n(IV) Cheerful",
  ["(I)–(III)", "(II)–(IV)", "(I)–(II)", "(III)–(IV)"],
  "Scanty and meagre both mean 'very small in amount', so they are the same in meaning. Rigid = stiff.")
w(AN, "Choose the word most opposite in meaning to BARREN:", ["Fertile", "Deserted", "Dry", "Rocky"],
  "Barren land grows nothing, and fertile land grows a lot. Dry, deserted and rocky are close to 'barren', not opposite to it.")
w(AN, "Choose the word most opposite in meaning to HUMILITY:", ["Arrogance", "Modesty", "Courage", "Patience"],
  "Humility = not thinking too highly of yourself. Arrogance = thinking you are better than others. Modesty is a synonym.")
w(AN, "Choose the word most opposite in meaning to DISCLOSE:", ["Conceal", "Announce", "Expose", "Discover"],
  "Disclose = make known. Conceal = hide. Announce and expose are close to 'disclose'.")
w(AN, "Four words are given, of which two are most nearly the same or opposite in meaning. Find those two.\n(I) Obstinate\n(II) Affluent\n(III) Cordial\n(IV) Destitute",
  ["(II)–(IV)", "(I)–(III)", "(I)–(IV)", "(II)–(III)"],
  "Affluent = rich, and destitute = very poor, so they are opposites. Obstinate = stubborn, cordial = friendly.")

# ================================================================ error spotting (5) and improvement (3)
# a = fixed answer position (segments stay in sentence order)
def seg(q, o, a, e): add(ERR, ER, "Identify the incorrect segment in the sentence:\n" + q, o, e, a=a)
seg("The manager [who joined] last month, [along with] his two assistants, [have gone] to Delhi [to attend] a meeting.",
    ["who joined", "along with", "have gone", "to attend"], 2,
    "The subject is 'the manager'. 'Along with his two assistants' does not make it plural, so it should be 'has gone'.")
seg("[Unless] you [do not] apply [before] the last date, your form [will not be] accepted.",
    ["Unless", "do not", "before", "will not be"], 1,
    "'Unless' already means 'if … not', so 'do not' makes a double negative. Right: Unless you apply before the last date…")
seg("He [is working] in this office [since] 2012 and [has never] taken [a single] day's leave.",
    ["is working", "since", "has never", "a single"], 0,
    "With 'since 2012' the action began in the past and still goes on, so it should be 'has been working'.")
seg("The shortage [of] trained staff [in] the district [was] one of the main [reason] for the delay.",
    ["of", "in", "was", "reason"], 3,
    "'One of the' is always followed by a plural noun: one of the main reasons.")
seg("Neither the teachers [nor] the headmaster [were] present [when] the inspector [arrived].",
    ["nor", "were", "when", "arrived"], 1,
    "With 'neither … nor' the verb agrees with the nearer subject, 'the headmaster', so it should be 'was'. Same rule as 2025 Q65.")
def imp(q, o, e): add(ERR, ER, "Choose how the part in brackets can be improved:\n" + q, o, e)
NI = "No improvement"
imp("The climate of Koraput is (cooler than Balangir).",
    ["cooler than that of Balangir", "cooler than those of Balangir", "more cooler than Balangir", NI],
    "Compare like with like: climate with climate, not climate with a town. 'That of' stands for 'the climate of'. 'Those' is plural, and 'more cooler' is a double comparative.")
imp("The policeman asked me (where was I going) at that hour.",
    ["where I was going", "where I am going", "where did I go", NI],
    "In an indirect question the order is subject + verb: where I was going. The reporting verb 'asked' is past, so 'am' is wrong.")
imp("The workers (have been waiting) for their wages since morning.",
    [NI, "are waiting", "were waiting", "had waited"],
    "'Since morning' and still waiting: the present perfect continuous is already right. Do not change a correct sentence; 2021 Q15 also had 'No correction required' as its answer.")

# ================================================================ rearrangement: parts in RIGHT order, display order d, wrong orders x
# c = the correct sequence of the parts; d = order in which they are printed as P, Q, R, S (index into c)
def part(c, d, wrong, e=""): PARTS.append(dict(c=c, d=d, w=wrong, e=e))
part(["the old man", "planted a mango tree", "behind his house", "last summer"], [2, 0, 3, 1], ["0321", "1203", "1032"],
     "Start with the doer and his action, then the place, then the time.")
part(["nobody in the village", "knew the answer", "to the question", "asked by the teacher"], [1, 3, 0, 2], ["0321", "1032", "2013"],
     "'Answer' needs 'to', and 'asked by the teacher' tells which question.")
part(["the success of the project", "depends largely on", "the cooperation", "of the local people"], [3, 1, 2, 0], ["0231", "2013", "1230"],
     "'Depends on' must be followed by a noun (the cooperation), and 'of the local people' completes it.")
part(["she was awarded", "a gold medal", "for her performance", "in the state championship"], [0, 2, 3, 1], ["1230", "1032", "3102"],
     "Awarded what? A gold medal. For what? Her performance. Where? In the state championship.")
part(["having lost his way", "in the forest", "the traveller", "climbed a tall tree"], [3, 0, 2, 1], ["3012", "0321", "1302"],
     "'Having lost his way' opens the sentence, and the person who lost it must come right after that phrase.")
part(["the question paper", "that we got this year", "was so lengthy", "that few students could finish it"], [2, 3, 1, 0], ["0213", "0321", "1032"],
     "'That we got this year' tells which paper. 'So lengthy' must be followed by its 'that' clause.")
part(["the Howrah Bridge, which stands", "over the Hooghly river in Kolkata,", "was opened to the public", "in the year 1943"],
     [1, 0, 3, 2], ["0321", "1023", "2301"],
     "'Which stands' needs a place after it, and 'was opened' needs its date. This is the 2021 style (the Taj Mahal and the Gateway of India).")
part(["regular exercise not only", "keeps the body fit", "but also helps", "to reduce mental stress"], [2, 0, 1, 3], ["0231", "1023", "2310"],
     "'Not only' and 'but also' work as a pair, and each is followed by a verb: keeps, helps.")
part(["many young people", "are moving to the cities", "in search of", "better job opportunities"], [3, 2, 0, 1], ["0213", "0321", "2013"],
     "'In search of' needs a noun after it: better job opportunities.")

def para(c, d, wrong, e): PARA.append(dict(c=c, d=d, w=wrong, e=e))
para(["The district library was losing its readers every year.", "So, the new librarian added computers and a children's corner.",
      "Within months, young people began to visit it in large numbers.", "Encouraged by this success, other districts are planning similar changes."],
     [2, 0, 3, 1], ["0213", "2013", "0132"],
     "Problem, then 'So' (the action), then the result, then 'this success', which points back to the result.")
para(["Much of the plastic we throw away reaches the sea through rivers.", "There, sunlight and waves break it into tiny pieces called microplastics.",
      "Fish swallow these pieces, mistaking them for food.", "In this way, the plastic finally returns to our own plates."],
     [3, 1, 0, 2], ["0213", "1203", "2310"],
     "'There' points to the sea, 'these pieces' points to the microplastics, and 'In this way' closes the paragraph.")
para(["Electric scooters are becoming popular in Indian cities.", "They make no smoke and cost very little to run.",
      "However, many buyers worry about the shortage of charging stations.", "To remove this worry, companies are now setting up stations at petrol pumps."],
     [1, 2, 3, 0], ["0213", "0231", "1032"],
     "'They' needs 'electric scooters' before it, 'However' brings the problem, and 'this worry' points back to that problem.")
para(["A fire broke out in the kitchen of a hotel late last night.", "The staff noticed the smoke and informed the fire station at once.",
      "Two fire engines reached the spot within ten minutes.", "Their quick arrival saved the lives of all the guests."],
     [0, 2, 1, 3], ["0213", "1023", "2301"],
     "This is time order: fire, call, arrival, rescue. 'Their quick arrival' must follow the fire engines.")
para(["A vaccine contains a weak or harmless part of a germ.", "When it enters the body, the immune system treats it as an enemy.",
      "The body then produces antibodies to fight it.", "These antibodies protect the person if the real germ attacks later."],
     [2, 3, 0, 1], ["0213", "2301", "1203"],
     "'It' needs 'a vaccine' before it, 'then' follows the enemy step, and 'These antibodies' follows the sentence that first names them.")

# ================================================================ comprehension (2 x 5)
P1 = ("Digital payments have transformed the way Indians handle money. With a mobile phone and a bank account, even a roadside tea seller can now receive money within "
      "seconds, without needing small change or a card machine. Such payments leave a record, which helps small traders obtain loans from banks that once turned them away. "
      "They also reduce the cost of printing and transporting currency. However, the shift has brought new dangers. Fraudsters trick people into sharing their PINs, and "
      "those who are elderly or unfamiliar with smartphones are the easiest targets. Poor network coverage in remote villages further limits the benefits. Experts therefore "
      "argue that technology alone is not enough; it must be accompanied by awareness, stronger security and better connectivity if the gains are to reach every citizen.")
P2 = ("Women's self-help groups have quietly changed the economy of Odisha's villages. The State launched Mission Shakti in 2001 to bring rural women together in small groups "
      "that save money and lend it to their own members. What began as a savings programme has since become a source of regular income. Groups now run canteens, buy paddy from "
      "farmers on behalf of the government, stitch school uniforms and collect electricity bills. Banks, which once doubted their ability to repay, have found them to be "
      "dependable borrowers. The change is not only financial. Women who rarely spoke at public meetings now take part in village decisions with confidence. However, many groups "
      "still depend heavily on government orders and lack the skills to sell their products in a wider market. Unless this gap is filled, observers warn, the income of these groups will remain uncertain.")
def c(p, q, o, e): add(COMP, CO, q, o, e, p=p)
c(P1, "According to the passage, how do digital payments help small traders to obtain loans?",
  ["They leave a record of the money received", "They remove the need for a bank account", "They reduce the rate of interest", "They provide free card machines"],
  "'Such payments leave a record, which helps small traders obtain loans.' The passage says a bank account is needed, so the second option is wrong.")
c(P1, "Who are described as the easiest targets of fraudsters?",
  ["Old people and those new to smartphones", "Roadside tea sellers", "Bank employees in remote villages", "Traders who take large loans"],
  "'Those who are elderly or unfamiliar with smartphones are the easiest targets.' The tea seller is only an example of a user.")
c(P1, "The phrase 'turned them away' in the passage means:",
  ["refused them", "cheated them", "guided them", "sent them abroad"],
  "Banks once refused to give loans to small traders. To turn someone away = to refuse to let in or to help.")
c(P1, "What limits the benefits of digital payments in remote villages?",
  ["Poor network coverage", "The high cost of printing currency", "A shortage of small change", "The absence of traders"],
  "'Poor network coverage in remote villages further limits the benefits.' Printing cost and small change are problems of cash, not of digital payments.")
c(P1, "Which of the following best expresses the main idea of the passage?",
  ["Digital payments are useful, but they need awareness, security and connectivity to help everyone.", "Digital payments should be stopped until all kinds of online fraud come to an end.",
   "Digital payments have solved all the problems of small traders.", "Cash is cheaper and safer than digital payments."],
  "The passage gives benefits, then dangers, then what is still needed. The other three are too one-sided or are not said at all.")
c(P2, "What was the original purpose of the groups formed under Mission Shakti?",
  ["To save money and lend it to their members", "To buy paddy from farmers", "To run canteens in the towns", "To collect electricity bills"],
  "The groups were formed to 'save money and lend it to their own members'. Paddy, canteens and bills are work they took up later ('Groups now…').")
c(P2, "Which of the following is NOT mentioned in the passage as an activity of the groups?",
  ["Repairing village roads", "Stitching school uniforms", "Running canteens", "Buying paddy from farmers"],
  "Uniforms, canteens and paddy are all named. Road repair is not. For a NOT question, tick off what you find and choose what is left.")
c(P2, "Which of the following is opposite in meaning to the word 'dependable' as used in the passage?",
  ["Unreliable", "Trustworthy", "Independent", "Expensive"],
  "Dependable = can be trusted (here, to repay). Its opposite is unreliable. 'Independent' only looks related. 2021 Q94 asked for an opposite in the same way.")
c(P2, "According to the passage, what change has taken place in women other than financial change?",
  ["They now take part in village decisions.", "They have moved to the towns in large numbers.", "They no longer attend public meetings.", "They have started their own banks."],
  "'Women who rarely spoke at public meetings now take part in village decisions with confidence.'")
c(P2, "Why may the income of many groups remain uncertain?",
  ["They lack the skills to sell in a wider market.", "Banks have refused to lend to them.", "Farmers do not sell paddy to them.", "Their members do not save regularly."],
  "They 'depend heavily on government orders and lack the skills to sell their products in a wider market'. Banks, in fact, now find them dependable.")

# ================================================================ build
import random, json, re, itertools, sys, os
FILL_DIR = "Fill in the blank"
def build():
    R = random.Random(2412)
    # order of the 60 blanks: mixed like the 2025 booklet, never two neighbours with the same topic
    best = None
    while best is None:
        order = FILL[:]; R.shuffle(order)
        for _ in range(4000):
            bad = [i for i in range(1, 60) if order[i]["s"] == order[i-1]["s"]]
            if not bad: best = order; break
            i = R.choice(bad); j = R.randrange(60); order[i], order[j] = order[j], order[i]
    rows = [dict(x, d=FILL_DIR) for x in best]
    rows += [dict(x, d="Word meaning") for x in WORDS]
    rows += [dict(x, d="Incorrect segment" if "a" in x else "Improve the sentence") for x in ERR]
    for blk, name, head in ((PARTS, "Sentence parts", "Rearrange the four parts marked P, Q, R and S to make a correct sentence:"),
                            (PARA, "Paragraph", "Rearrange the sentences marked P, Q, R and S to make a meaningful paragraph:")):
        for x in blk:
            let = {idx: "PQRS"[k] for k, idx in enumerate(x["d"])}
            code = lambda seq: "".join(let[int(i)] for i in seq)
            q = head + "".join("\n(%s) %s" % ("PQRS"[k], x["c"][i]) for k, i in enumerate(x["d"]))
            full = " ".join(x["c"]); full = full[0].upper() + full[1:]
            if name == "Sentence parts": full += "."
            rows.append(dict(s=RE, d=name, q=q, o=[code("0123")] + [code(i) for i in x["w"]],
                             e="%s: %s %s" % (code("0123"), full, x["e"]), wr=[" ".join(x["c"][int(i)] for i in s) for s in x["w"]]))
    rows += [dict(x, d="Comprehension") for x in COMP]
    assert len(rows) == 100, len(rows)
    # answer positions: fixed ones stay; the rest are dealt to reach 25 each, with no run of four
    fixed = {i: x["a"] for i, x in enumerate(rows) if "a" in x}
    for i, x in enumerate(rows):                       # 'No improvement' always sits at (D), as in the 2021 booklet
        if NI in x["o"]: fixed.setdefault(i, 3 if x["o"][0] == NI else None)
    free = [i for i in range(100) if fixed.get(i) is None]
    pool = [k for k in range(4) for _ in range(25 - sum(1 for v in fixed.values() if v == k))]
    ni = [i for i in free if NI in rows[i]["o"]]
    while True:
        R.shuffle(pool); key = {**{i: v for i, v in fixed.items() if v is not None}, **dict(zip(free, pool))}
        ks = [key[i] for i in range(100)]
        if any(key[i] == 3 for i in ni): continue
        if any(len(set(ks[i:i+4])) == 1 for i in range(97)): continue
        break
    out = []
    for i, x in enumerate(rows):
        if "a" in x: o = x["o"]
        else:
            rest = x["o"][1:]
            low = [str(r).lower() for r in x["o"]]
            if NI in rest: rest = [r for r in rest if r != NI]; R.shuffle(rest); rest.append(NI)
            elif "no article" in low:                  # printed order of the papers: a, an, the, no article
                o = sorted(x["o"], key=lambda t: ["a", "an", "the", "no article"].index(t.lower()))
                out.append(dict(s=x["s"], d=x["d"], q=x["q"], o=o, a=o.index(x["o"][0]), e=x["e"])); continue
            else: R.shuffle(rest)
            o = rest[:]; o.insert(ks[i], x["o"][0])
        y = dict(s=x["s"], d=x["d"], q=x["q"], o=o, a=x["a"] if "a" in x else o.index(x["o"][0]), e=x["e"])
        if x.get("p"): y["p"] = x["p"]
        out.append(y)
    return out, rows

def page(Q):
    src = open("english/mocks/mock-15.html", encoding="utf-8").read()     # same test engine as the other mocks
    def sub(pat, rep, n=1, flags=re.S):
        nonlocal src
        src, k = re.subn(pat, lambda m: rep, src, flags=flags); assert k >= n, pat
    sub(r"var Q = \[.*?\];\n", "var Q = " + json.dumps(Q, ensure_ascii=False).replace("</", "<\\/") + ";\n")
    sub(r"aso-english-mock-2027-15", "aso-english-mock-2027-16")
    sub(r"MOCK 15", "MOCK 16"); sub(r"Mock 15", "Mock 16"); sub("built 19 Dec 2026", "built 24 Dec 2026")
    sub(r'<p class="tag">100 questions.*?</p>', '<p class="tag">100 questions, as close to the<br><b>January 2027 paper</b> as we can get.</p>')
    sub(r'<p class="lead dropcap">.*?</p>', '<p class="lead dropcap">This paper is built on the shape of the newest OPSC English paper (2025), where almost two-thirds of the '
        'questions were fill in the blanks. The syllabus also names synonyms, antonyms, articles and prepositions, which 2025 cut down and 2021 asked in large numbers, so '
        'part of them is back here.</p>')
    sub(r'<p class="lead" style="margin-top:14px">.*?</p>', '<p class="lead" style="margin-top:14px">The level is the real one: mostly short, easy to moderate sentences with a few traps. '
        'Three questions come from the 2015 and 2018 papers, because the 2021 paper also copied three old ones. The topic of a question stays hidden during the test, as in the hall.</p>')
    sub("45 minutes", "60 minutes"); sub("45 min", "60 min"); sub(r'id="t-clock">45:00', 'id="t-clock">60:00'); sub(r"DUR=45\*60", "DUR=60*60")
    sub(r'<div><b>Tags</b>.*?</div>\n', '<div><b>Time</b><span>The real Paper III gives 2 hours for 200 questions (English and Odia), so English gets one hour.</span></div>\n')
    bp = [("Fill in the blanks", 60), ("Synonyms and antonyms", 8), ("Error spotting and improvement", 8), ("Rearrange sentence parts", 9), ("Rearrange a paragraph", 5), ("Comprehension, two passages", 10)]
    sub(r'<ol class="bp">.*?</ol>', '<ol class="bp">' + "".join('<li><span class="n">%02d</span><span>%s</span><span class="dots"></span><span class="c"></span></li>' % (n, t) for t, n in bp) + "</ol>")
    sub(r'<p class="src" style="margin-top:14px">Topic counts.*?</p>', '<p class="src" style="margin-top:14px">The 60 blanks: vocabulary 15, tenses 9, prepositions 9, agreement 8, adverbs and degree 6, linking words 5, articles 5, verb forms 3.</p>')
    sub(r"from the official syllabus and the 2018, 2021 and 2025 papers\.[^<]*", "from the official syllabus and the 2015, 2018, 2021 and 2025 papers.")
    # hide the topic while the question is open: show the printed direction instead
    sub(re.escape("""'</span><span class="tag">'+esc(q.s)+'</span>'+(kind?"""), """'</span><span class="tag">'+esc(locked?q.s:q.d)+'</span>'+(kind?""")
    sub(r'<button class="btn sm" data-f="n"[^\n]*\n', "")
    open("english/mocks/mock-16.html", "w", encoding="utf-8").write(src)

if __name__ == "__main__":
    Q, rows = build()
    if "--dump" in sys.argv: print(json.dumps(dict(Q=Q, rows=rows), ensure_ascii=False)); sys.exit()
    page(Q)
    from collections import Counter
    print(Counter(q["s"] for q in Q), Counter("ABCD"[q["a"]] for q in Q))
