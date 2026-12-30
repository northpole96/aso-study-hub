# -*- coding: utf-8 -*-
# Odisha Police SI 2026, Paper I (English + Odia, 100 Q, 90 min), held 26 Dec 2026 by the OUSSSC. Real paper, cleaned.
# Source: Adda247 scans of booklets A, B, C, D. All four hold the same 100 questions with the same option order; only the
# starting point is rotated (B: Eng 36-50,1-35, Odia 56-100,51-55; C: Eng 41-50,1-40, Odia 61-100,51-60; D: Eng 26-50,1-25,
# Odia 91-100,51-90). User, 30 Dec 2026: "if its all same just make one set". Set A order is used.
# No official key existed on 30 Dec 2026, so the key is ours. When the OUSSSC key comes out, check every "a" here, then
# drop the CHECK flags (c=True) on Q59, Q94, Q98. Changing only "a", "e" or "c" keeps saved attempts valid.
# Cleaned: spacing and stray punctuation; two misprints put right (Q15 D "fir" -> "fire", Q96 D "iii" pair).
# <u>..</u> in a question = the underlined words of the paper (stored as offsets, so reports stay clean).
# Run from the ASO folder: python3 src/tools/si_2026_questions.py   ->  pyq/si-2026-paper-1.html
import os, re, sys

EC, EV, EA, ET, EP, ES, EE, ER = ("English · Comprehension", "English · Vocabulary", "English · Agreement", "English · Tenses",
    "English · Articles & prepositions", "English · Voice & speech", "English · Error spotting", "English · Rearrangement")
OP, OT, OW, OG = "Odia · Passage", "Odia · Translation", "Odia · Words & idioms", "Odia · Grammar"

P1 = """Weakness leads to slavery. Weakness leads to all kinds of misery, physical and mental. Weakness is death. There are hundreds of thousands of microbes surrounding us, but they cannot harm us unless we become weak, until the body is ready and predisposed to receive them. There may be a million microbes of misery, floating about us. Never mind! They dare not approach us, they have no power to get a hold on us, until the mind is weakened. This is the great fact: strength is life, weakness is death. Strength is felicity, life eternal, immortal; weakness is constant strain and misery: weakness is death. There are men who are never attracted by anything. They can never love, they are hard-hearted and apathetic; they escape most of the miseries of life. But the wall never feels misery, the wall never loves, is never hurt; but it is the wall, after all. Surely it is better to be attached and caught, than to be a wall. Therefore the man who never loves, who is hard and stony, escaping most of the miseries of life, escapes also its joys. We do not want that."""
P2 = """In the town of Vladimir lived a young merchant named Ivan Dmitrich Aksionov. He had two shops and a house of his own. Aksionov was a handsome, fair-haired, curly-headed fellow, full of fun, and very fond of singing. When quite a young man he had been given to drink, and was riotous when he had had too much; but after he married he gave up drinking, except now and then. One summer Aksionov was going to the Nizhny Fair, and as he bade good-bye to his family, his wife said to him, "Ivan Dmitrich, do not start to-day; I have had a bad dream about you." Aksionov laughed, and said, "You are afraid that when I get to the fair I shall go on a spree." His wife replied: "I do not know what I am afraid of; all I know is that I had a bad dream. I dreamt you returned from the town, and when you took off your cap I saw that your hair was quite grey." Aksionov laughed. "That's a lucky sign," said he. "See if I don't sell out all my goods, and bring you some presents from the fair." So he said good-bye to his family, and drove away."""
P3 = """The stumps, however, were not always available, and could not give much smoke either. So we began to steal coppers from the servant's pocket money in order to purchase Indian cigarettes. But the question was where to keep them. We could not of course smoke in the presence of elders. We managed somehow for a few weeks on these stolen coppers. In the meantime we heard that the stalks of a certain plant were porous and could be smoked like cigarettes. We got them and began this kind of smoking. But we were far from being satisfied with such things as these. Our want of independence began to smart. It was unbearable that we should be unable to do anything without the elders' permission. At last, in sheer disgust, we decided to commit suicide! But how were we to do it? From where were we to get the poison? We heard that Dhatura seeds were an effective poison. Off we went to the jungle in search of these seeds, and got them."""
O1 = """ଜୀବନ କେତେଗୁଡିଏ କର୍ମର ସମଷ୍ଟି ମାତ୍ର । କର୍ମପରମ୍ପରା ଛଡା ଜୀବନରେ ଆଉ କିଛି ନାହିଁ, ବୋଲାଯାଇପାରେ । ବସିବା, ଶୋଇବା, ଚାଲିବା, ପଢିବା, ଖାଇବା, ହସିବା, କହିବା, ଶୁଣିବା, ଏପରି କି ଚିନ୍ତା କରିବା ମଧ୍ୟ ଗୋଟିଏ ଗୋଟିଏ କ୍ରିୟା । ଏହି ସମସ୍ତ କ୍ରିୟାପ୍ରବାହ ମଧ୍ୟରେ ଜୀବନ ଚାଲିଅଛି । କିନ୍ତୁ କ୍ରିୟା ତ ବାହାରରେ ଦେଖାଯାଏ । ଏହାର ମୂଳ କେଉଁଠାରେ ? ଟିକିଏ ଆଲୋଚନା କର, ବୁଝିବ ପ୍ରତ୍ୟେକ କ୍ରିୟାର ମୂଳରେ ଗୋଟିଏ ଇଚ୍ଛା ଅଛି । ପ୍ରଥମରେ ଗୋଟିଏ ଇଚ୍ଛା ହୁଏ; ପରେ କ୍ରିୟା ସେହି ଅନୁସାରେ ଦେଖାଦିଏ । ବରଂ ଏପରି କୁହାଯାଇପାରେ ଯେ, ଇଚ୍ଛାଟି ଦୃଢ ଓ ବଳଶାଳୀ ହେଲେ ତୁମ୍ଭେ ବାଧ୍ୟ ହୋଇ କାର୍ଯ୍ୟ କର । ଆହୁରି ଟିକିଏ ଭଲ କରି କହିଲେ କୁହାଯିବ, ଇଚ୍ଛାଟି ଦୃଢ ହେଲେ ତାହା ନିଜେ ନିଜେ କାର୍ଯ୍ୟରେ ପରିଣତ ହୋଇଯାଏ । ସେହି ଇଚ୍ଛାଟି କାର୍ଯ୍ୟରୂପେ ଦେଖାଦିଏ । ଇଚ୍ଛାକୁ କାର୍ଯ୍ୟର ମାନସବୀଜ ବୋଲି କୁହାଯାଇପାରେ । ଚାଲିବାର ଆବଶ୍ୟକ, ତୁମ୍ଭେ ପ୍ରଥମେ ମନରେ ଏ କଥା ଭାବି ଗୋଡ ଉଠାଇ ପକାଇବାର ଇଚ୍ଛା କର । ଗୋଡ କେତେ ବେଳେ ଅପରିଜ୍ଞାତଭାବରେ, ଯେପରି କି ନିଜେ ଉଠି ପଡିଗଲା । ଇଚ୍ଛା ହିଁ ଜାଣ ସମସ୍ତ କ୍ରିୟାର ମୂଳ । ଇଚ୍ଛା ବିନା କ୍ରିୟା ଅସମ୍ଭବ ।"""
O2 = """ଏକଦା ହସ୍ତ, ପଦ ପ୍ରଭୃତି ଅବୟବମାନେ ମିଳିତ ହୋଇ ବିଚାରିଲେ ଆମ୍ଭେମାନେ ସର୍ବଦା ପରିଶ୍ରମ କରୁଅଛୁ; କିନ୍ତୁ ଉଦର କଦାପି ପରିଶ୍ରମ କରେ ନାହିଁ । ସେ ସବୁବେଳେ ନିଶ୍ଚିନ୍ତ ରହିଅଛି; ସେ ସର୍ବଦା ଆଳସ୍ୟରେ କାଳହରଣ କରିବ, ଆମ୍ଭେମାନେ କାହିଁକି ତାହାର ପରିଚର୍ଯ୍ୟା କରିବା ? ଅତଏବ, ଆସ ପ୍ରତିଜ୍ଞା କରିବା ଯେ, ଆଜିଠାରୁ ଆମ୍ଭେମାନେ ଆଉ ଉଦରକୁ ସାହାଯ୍ୟ କରିବା ନାହିଁ ।
ଏହି ପରାମର୍ଶ କରି ସେମାନେ ଆଉ ପରିଶ୍ରମ କଲେ ନାହିଁ । ପାଦ ଆଉ ଚଳିଲା ନାହିଁ, ହାତ ତୁଣ୍ଡକୁ ଆହାର ଦେଲା ନାହିଁ, ତୁଣ୍ଡ ଆଉ ଆହାର ଗ୍ରହଣ କଲା ନାହିଁ, ଦନ୍ତ ଆଉ ଭକ୍ଷ୍ୟ ବସ୍ତୁ ଚର୍ବଣ କଲା ନାହିଁ । ଉଦରକୁ ହଇରାଣ କରିବା ପାଇଁ ଏହିପରି ଦୁଇ ଚାରିଦିନ କରିବାରୁ ଶରୀର ଶୁଷ୍କ ହୋଇ ଆସିଲା; ଅବୟବମାନେ ଏପରି ନିସ୍ତେଜ ହୋଇପଡ଼ିଲେ ଯେ, ଆଉ ସେମାନଙ୍କର ହଲଚଲ ହେବାର ଶକ୍ତି ରହିଲା ନାହିଁ । ସେମାନେ ବୁଝିପାରିଲେ ଯେ, ଉଦର ପରିଶ୍ରମ ନ କଲେହେଁ ତାହା ଆହାର ଗ୍ରହଣ କରି ସମସ୍ତଙ୍କୁ ବଳ ଦିଏ । ଅତଏବ, ତାହା ପାଇଁ ପରିଶ୍ରମ ନ କଲେ ସମସ୍ତେ ଦୁର୍ବଳ ଓ ନିସ୍ତେଜ ହୋଇ ପଡ଼ିବେ ।
ଏହି କଥାରୁ ଏହି ଉପଦେଶ ମିଳୁଅଛି ଯେ, ଗୃହରେ, ବିଦ୍ୟାଳୟରେ, କର୍ମକ୍ଷେତ୍ରରେ ଓ ସମାଜ ମଧ୍ୟରେ ଯେଉଁମାନେ ଏକତ୍ର ଥାଆନ୍ତି, ସେମାନେ ନିଜ ନିଜ କର୍ମ ନ କଲେ କାହାରି କୁଶଳ ଓ ମଙ୍ଗଳ ହେବ ନାହିଁ ।
କର ପରସ୍ପର ସେବା ତେଜି ହିଂସା ଦ୍ୱେଷ,
ସୁମତି ଦିଅନ୍ତୁ ସର୍ବେ ପ୍ରଭୁ ପରମେଶ ।"""
O3 = """କୁରୁ ଓ ପାଣ୍ଡବମାନଙ୍କର ଗୁରୁ ଦ୍ରୋଣ ଏକଦା ଶିଷ୍ୟମାନଙ୍କୁ ପରୀକ୍ଷା କରିବା ନିମିତ୍ତ କୌଣସି ତରୁଶାଖାରେ ଗୋଟିଏ କୃତ୍ରିମ ପକ୍ଷୀ ସ୍ଥାପନ କରି କୁରୁ ଓ ପାଣ୍ଡବମାନଙ୍କୁ ଆହ୍ୱାନ କରି କହିଲେ, “ବୃକ୍ଷ ଉପରିସ୍ଥ ଉକ୍ତ ପକ୍ଷୀର ଗୋଟିଏ ଚକ୍ଷୁକୁ ବାଣଦ୍ୱାରା ବିଦ୍ଧ କରିବାକୁ ହେବ । ତୁମେମାନେ କ'ଣ ଦେଖୁଅଛ ?”
ଯୁଧିଷ୍ଠିର କହିଲେ, “ମୁଁ ବୃକ୍ଷ ଶାଖାପ୍ରଶାଖା ଏବଂ ପକ୍ଷୀ ଦେଖୁଅଛି ।” ଏହିପରି ସମସ୍ତେ ଏକପ୍ରକାର ଉତ୍ତର ଦେଲେ; କିନ୍ତୁ ଅର୍ଜୁନ କହିଲେ, “ମୁଁ ଗୋଟିଏ ରକ୍ତବର୍ଣ୍ଣ ଚକ୍ଷୁ ଛଡ଼ା ଆଉ କିଛି ଦେଖୁନାହିଁ ।” ଦ୍ରୋଣ ଅର୍ଜୁନଙ୍କର ବାକ୍ୟ ଶୁଣି ଅତ୍ୟନ୍ତ ସନ୍ତୁଷ୍ଟ ହୋଇ କହିଲେ, “ତୁମେ ସେହି ଚକ୍ଷୁକୁ ଲକ୍ଷ୍ୟକରି ବାଣ ବିନ୍ଧ ।” ଅର୍ଜୁନ ଗୁରୁଦେବଙ୍କ ଆଜ୍ଞାନୁସାରେ ଶରଦ୍ୱାରା ଲକ୍ଷ୍ୟ ଭେଦ କଲେ ।
ପୃଥିବୀରେ ଯେତେପ୍ରକାର କଳକାରଖାନା, ବାଷ୍ପୀୟ ଶକଟ, ବାଷ୍ପୀୟ ପୋତ, ତଡ଼ିତ୍ ଚାଳିତ ଶକଟ, ତଡ଼ିତ୍ ଆଲୋକ, ତଡ଼ିତ୍ ସଂବାଦ, ତଡ଼ିତ୍ ବ୍ୟଜନ, ଉଜ୍ଜ୍ୱଳ ଗ୍ୟାସ୍, ଆଲୋକ ପ୍ରଭୃତି ଆଶ୍ଚର୍ଯ୍ୟଜନକ ବ୍ୟାପାର ଦେଖୁଅଛ ବା ଶୁଣୁଅଛ, ତତ ସମୁଦାୟ ଅଧ୍ୟବସାୟ ଓ ଏକାଗ୍ରତାର ଫଳ ।"""

Q = []
def A(s, key, q, o, e, p=None, k="one", c=False):
    """o = the four printed options split by ' | ' (or a list); key = the letter of the right one."""
    q = q.strip(); u = []
    while "<u>" in q:
        a = q.index("<u>"); q = q[:a] + q[a + 3:]; b = q.index("</u>"); q = q[:b] + q[b + 4:]; u.append([a, b])
    d = dict(s=s, q=q, o=[x.strip() for x in (o.split(" | ") if isinstance(o, str) else o)], a="ABCD".index(key), e=e, k=k, c=c)
    if p: d["p"] = p
    if u: d["u"] = u
    Q.append(d)

# ---------------- ENGLISH ----------------
A(EC, "B", "According to the passage, when can microbes harm us?", "Only when we feel joyful | Only when the body grows weak | Whenever we step outdoors | They cannot harm humans",
  "The passage says microbes “cannot harm us unless we become weak”. So they harm us only when the body grows weak.", P1)
A(EC, "C", "What does the author equate with 'life' and 'death' respectively?", "Wealth is life, poverty is death | Love is life, attachment is death | Strength is life, weakness is death | Silence is life, speech is death",
  "The line is in the passage word for word: “strength is life, weakness is death”.", P1)
A(EC, "C", "Why does the author say 'Surely it is better to be attached and caught, than to be a wall'?", "Attachment always brings lasting happiness | Hard-hearted people are unable to work | An unfeeling person avoids pain but misses joy | Stone walls are easily damaged by microbes",
  "The wall stands for a person who feels nothing. Such a person escapes misery, but “escapes also its joys”. That is why feeling is better, even if it brings pain. Option A goes too far: the author never says attachment always brings happiness.", P1)
A(EC, "D", "What is the parallel between physical microbes and 'microbes of misery'?", "Both primarily affect people in old age | Both types of microbes are visible under a lens | Both can be avoided by living in complete isolation | Misery grips a weak mind as germs grip a weak body",
  "Germs harm us only when the body is weak. Misery gets a hold on us only when “the mind is weakened”. The two work in the same way.", P1)
A(EC, "B", "In the passage, the word 'apathetic' is closest in meaning to:", "anxious and fearful | indifferent and unfeeling | enthusiastic and energetic | generous and kind",
  "Apathetic = having no feeling or interest. The word next to it in the passage, “hard-hearted”, gives the clue.", P1)
A(EC, "D", "What did Aksionov's wife dream about him?", "He forgot to buy gifts at the fair | He lost both of his shops in a fire | He became a famous town singer | He returned from town with grey hair",
  "She dreamt that he came back from the town, took off his cap, and his hair “was quite grey”.", P2)
A(EC, "B", "How did Aksionov's behavior change after his marriage?", "He refused to travel to distant fairs | He gave up heavy drinking except rarely | He sold his home and moved to Nizhny | He stopped singing and grew very solemn",
  "“After he married he gave up drinking, except now and then.” Now and then = rarely, once in a while.", P2)
A(EC, "A", "How did Aksionov react to his wife's warning not to start his journey that day?", "He laughed and called it a lucky sign | He grew angry and scolded his wife | He delayed his journey for a week | He sold his wares in Vladimir instead",
  "Aksionov laughed and said, “That's a lucky sign.” Then he drove away the same day.", P2)
A(EC, "B", "What does the wife's remark 'I do not know what I am afraid of; all I know is that I had a bad dream' suggest?", "She thought grey hair foretold great wealth | She felt an unexplained dread of coming trouble | She wanted to accompany him to Nizhny Fair | She suspected Aksionov of hiding his savings",
  "She is afraid but cannot say of what. That is an unexplained dread (dread = strong fear of something that may happen).", P2)
A(EC, "D", "In the sentence 'he had been given to drink, and was riotous when he had had too much', the word 'riotous' means:", "kind and polite | sleepy and dull | quiet and shy | noisy and unruly",
  "Riotous = noisy, wild and out of control. It comes from “riot”.", P2)
A(EC, "A", "Why did the boys steal coppers from the servant's pocket money?", "To buy Indian cigarettes | To pay for school books | To buy Dhatura seeds | To give to the elders",
  "They stole coppers (small copper coins) “in order to purchase Indian cigarettes”. The Dhatura seeds came later, from the jungle, and were not bought.", P3)
A(EC, "C", "What substitute did the boys use when stolen coppers and cigarette stumps were not enough?", "Burnt charcoal from the stove | Wild berries from the forest | Porous stalks of a wild plant | Dry leaves rolled in newspaper",
  "They heard that the stalks of a certain plant “were porous and could be smoked like cigarettes”, and they used those.", P3)
A(EC, "A", "What drove the boys to think of committing suicide?", "Disgust at having no freedom from elders | Punishment from their school teacher | Illness from smoking dry plant stalks | Fear that the servant would expose them",
  "They could do nothing “without the elders' permission”, and “in sheer disgust” they thought of it. The reason is the lack of freedom.", P3)
A(EC, "C", "In the sentence 'Our want of independence began to smart', the word 'smart' is used to mean:", "disappear quickly | appear neat and well-dressed | cause sharp mental distress or sting | become clever and resourceful",
  "Here “smart” is a verb: to hurt or sting. “Want of” means lack of. So the lack of freedom began to hurt.", P3)
A(EC, "C", "What does the word 'porous' mean in 'the stalks of a certain plant were porous'?", "Extremely toxic to touch with bare hands | Too hard and woody to snap in half | Full of tiny holes letting air pass through | Sweetly fragrant when lit with fire",
  "Porous = having tiny holes (pores), so air, water or smoke can pass. That is why the stalks could be smoked.", P3)
A(EV, "A", "Choose the word that best completes the sentence:\nThe volunteers worked together to ______ food packets to the flood-affected families.", "distribute | conceal | sprinkle | shower",
  "Distribute = give out to many people. The pattern is “distribute something to somebody”. Conceal means hide; we sprinkle water or salt, and shower takes “on” (shower gifts on someone).")
A(EV, "C", "Fill in the blank:\nThe new software update is ______ with older operating systems, so users will not need to upgrade their hardware.", "oblivious | irrelevant | compatible | hostile",
  "Compatible with = able to work together with. The second half (no need to upgrade) proves it. The others take other prepositions: oblivious of/to, irrelevant to, hostile to.")
A(EV, "D", "Select the word that fits best:\nRather than making a hasty decision, the judge took a ______ approach and examined every piece of evidence.", "impetuous | belligerent | flippant | circumspect",
  "“Rather than hasty” asks for the opposite of hasty. Circumspect = careful, looking at every side first. Impetuous = hasty, belligerent = ready to fight, flippant = not serious.")
A(EV, "B", "Choose the word most similar in meaning (synonym) to CAUTIOUS.", "reckless | careful | generous | eager",
  "Cautious = careful. Reckless (careless about danger) is its opposite.")
A(EV, "B", "Choose the word most nearly opposite in meaning (antonym) to AUGMENT.", "bolster | diminish | amplify | expand",
  "Augment = make bigger, add to. Its opposite is diminish = make smaller. Bolster, amplify and expand all go in the same direction as augment.")
A(EV, "A", "Choose the word most similar in meaning (synonym) to CANDID.", "frank | reserved | ambiguous | deceptive",
  "Candid = frank, honest and open in speech. Reserved = keeping feelings to oneself; ambiguous = having two meanings; deceptive = misleading.")
A(EV, "A", "Select the one-word substitute for: A place where historical documents and records are preserved.", "Archives | Observatory | Apiary | Sanctuary",
  "Archives = the place for old records. Observatory = for watching stars or weather, apiary = for keeping bees, sanctuary = for protecting animals or people.")
A(EV, "C", "Select the one-word substitute for: A person who is indifferent to pleasure or pain and endures hardship without complaint.", "Altruist | Novice | Stoic | Hedonist",
  "Stoic = one who bears pain and pleasure alike. Altruist = works for others' good, novice = a beginner, hedonist = lives for pleasure.")
A(EV, "A", "What does the idiom 'once in a blue moon' mean?", "Very rarely | At the end of the month | Every full moon | Without any warning",
  "A “blue moon” is the second full moon in one month, which is rare. So the idiom means very rarely.")
A(EV, "D", "Choose the correct meaning of 'sit on the fence':", "To leave a meeting early | To guard a property carefully | To take an unnecessary risk | To remain neutral and avoid taking a side",
  "A person on a fence is on neither side of it. So: to stay neutral and not take a side.")
A(EV, "B", "What does the phrase 'read between the lines' mean?", "To proofread a document for spelling, grammar and stylistic errors | To understand an implied meaning that is not explicitly stated | To ignore irrelevant content in a manuscript that has not gone to printing while reading | To memorize a speech word for word so that it appears extempore",
  "To find the hidden meaning that the writer hints at but does not say openly.")
A(EA, "C", "Choose the grammatically correct sentence:", "Each of the players have been given a medal. | Each of the player was given a medal. | Each of the players was given a medal. | Each of the players were given a medal.",
  "“Each of” takes a plural noun (players) and a singular verb (was). Only C has both.")
A(ET, "A", "Select the correct sentence:", "It is high time we started preparing for the audit. | It is high time we will start preparing for the audit. | It is high time to starting preparing for the audit. | It is high time we start preparing for the audit.",
  "It is time / high time + subject + past tense: “It is high time we started.” The past form here speaks about now.")
A(EP, "A", "Fill in the blank:\n______ Nile is the longest river in Africa.", "The | No article | An | A",
  "Names of rivers take “the”: the Nile, the Ganga, the Mahanadi.")
A(EP, "B", "Choose the correct determiner:\nWe have ______ time left before the submission deadline, so let us finalize the draft quickly.", "many | little | several | a few",
  "Time cannot be counted here, so many, several and a few are out. Little = almost no, which fits “quickly”.")
A(EP, "B", "Fill in the blank:\nThe seminar will be held ______ Friday morning.", "at | on | in | by",
  "We say “in the morning”, but when the day is named we use “on”: on Friday morning.")
A(EP, "A", "Choose the correct preposition:\nHe was acquitted ______ all charges due to lack of evidence.", "of | for | with | from",
  "Acquit takes “of”: acquitted of a charge (= declared not guilty). In the same way: accused of, convicted of.")
A(EP, "D", "Select the correct preposition:\nHer argument is not consistent ______ the data presented in the report.", "to | over | from | with",
  "Consistent with = in agreement with.")
A(ET, "C", "Fill in the blank:\nListen! Someone ______ at the front door.", "has knocked | knocked | is knocking | knocks",
  "“Listen!” and “Look!” point to something going on right now, so use the present continuous: is knocking.")
A(ET, "C", "Choose the correct verb form:\nI ______ this novel since Monday and have nearly finished it.", "read | am reading | have been reading | was reading",
  "“Since Monday” + still going on = present perfect continuous: have been reading.")
A(ET, "B", "Complete the sentence:\nHad they informed us in advance, we ______ alternative arrangements.", "would make | would have made | made | will make",
  "“Had they informed” = “If they had informed” (third conditional). The other half takes would have + third form: would have made.")
A(EA, "C", "Choose the correct verb:\nThe quality of these mangoes ______ exceptional.", "have been | are | is | were",
  "The subject is “quality” (singular), not “mangoes”. So: The quality … is.")
A(EA, "D", "Select the right verb:\nEither the directors or the secretary ______ responsible for signing the minutes.", "have been | were | are | is",
  "With either … or, the verb follows the nearer subject. The nearer one is “the secretary” (singular), so: is.")
A(EA, "C", "Choose the correct verb form:\nTen kilometers ______ a long distance to walk in the afternoon heat.", "were | have been | is | are",
  "A distance, a sum of money or a length of time taken as one amount is singular: Ten kilometers is a long distance.")
A(ES, "D", "Convert into passive voice:\nA local architect designed the community library.", "The community library has been designed by a local architect. | The community library was being designed by a local architect. | The community library is designed by a local architect. | The community library was designed by a local architect.",
  "“Designed” is simple past, so the passive is was/were + third form: was designed.")
A(ES, "B", "Convert into active voice:\nThe results will have been announced by the Commission before noon.", "The Commission has announced the results before noon. | The Commission will have announced the results before noon. | The Commission would have announced the results before noon. | The Commission will announce the results before noon.",
  "“Will have been announced” is the passive of the future perfect. The active form is will have + third form: will have announced.")
A(ES, "D", "Convert into indirect speech:\nMaya said to her brother, 'I will help you with your project tomorrow.'", "Maya told her brother that she would help you with his project the following day. | Maya told her brother that she will help him with his project tomorrow. | Maya said to her brother that I would help you with your project the next day. | Maya told her brother that she would help him with his project the next day.",
  "said to → told, I → she, you → him, your → his, will → would, tomorrow → the next day. Option A keeps “you”, so it is wrong.")
A(ES, "D", "Convert into indirect speech:\nThe coach exclaimed, 'What a remarkable comeback our team has made!'", "The coach exclaimed that what a remarkable comeback our team made. | The coach told that their team has made a remarkable comeback. | The coach asked what a remarkable comeback their team had made. | The coach exclaimed with admiration that their team had made a remarkable comeback.",
  "An exclamation becomes a plain statement: exclaimed with admiration that …. Has made → had made, our → their. “Told” needs a person after it, so B is wrong too.")
A(EA, "A", "Choose the best replacement for the underlined part:\nShe is one of the few engineers who <u>understands</u> this legacy system.", "understand | is understanding | understanding | has understood",
  "“Who” stands for “engineers” (plural): a few engineers understand it, and she is one of them. So the verb is plural: understand.")
A(EA, "D", "Choose the grammatically correct sentence:", "Neither of the two proposals are accepted by the board. | Neither of the two proposals have been accepted by the board. | Neither of the two proposals were accepted by the board. | Neither of the two proposals was accepted by the board.",
  "“Neither of” + plural noun takes a singular verb in exam grammar: Neither … was accepted.")
A(EE, "A", "Identify the segment with an error:\n(A) Please discuss about / (B) the budget / (C) during tomorrow's meeting. / (D) No error", "Please discuss about | the budget | during tomorrow's meeting. | No error",
  "Discuss takes its object directly, with no “about”: Please discuss the budget.")
A(EE, "B", "Identify the segment with an error:\n(A) Himachal Pradesh's / (B) sceneries attract / (C) thousands of tourists. / (D) No error", "Himachal Pradesh's | sceneries attract | thousands of tourists. | No error",
  "Scenery is an uncountable noun, so it has no plural. Correct: Himachal Pradesh's scenery attracts thousands of tourists.")
A(EE, "B", "Identify the segment with an error:\n(A) From a first-year intern, / (B) seldom we have seen / (C) such dedication. / (D) No error", "From a first-year intern, | seldom we have seen | such dedication. | No error",
  "When a negative word like seldom, never or hardly comes before the subject, the helping verb jumps in front: seldom have we seen.")
A(ER, "D", "Rearrange the parts (P, Q, R, S) to form a coherent sentence:\n(P) regular physical exercise\n(Q) improves both\n(R) mental clarity and\n(S) cardiovascular health.", "P-R-Q-S | Q-P-R-S | S-Q-P-R | P-Q-R-S",
  "Subject first (P), then the verb (Q). “Both” needs a pair joined by “and”: mental clarity and (R) cardiovascular health (S).")
A(ER, "A", "Rearrange the sentences (P, Q, R, S) into a logical paragraph:\n(P) Consequently, many consumers check labels carefully before buying packaged foods.\n(Q) Processed foods often contain high levels of hidden sodium and sugar.\n(R) Public health campaigns have helped raise awareness about these ingredients.\n(S) Excess intake of such additives is linked to chronic health issues.", "Q-S-R-P | P-Q-S-R | S-Q-R-P | Q-R-S-P",
  "Q names sodium and sugar, so it opens. S follows with “such additives” and their harm. R says campaigns spread awareness, and P gives the result with “Consequently”.")

# ---------------- ODIA ----------------
C4 = "୧ – i, ୨ – ii, ୩ – iii, ୪ – iv | ୧ – ii, ୨ – i, ୩ – iv, ୪ – iii | ୧ – iii, ୨ – ii, ୩ – i, ୪ – iv | ୧ – iv, ୨ – ii, ୩ – iii, ୪ – i"
TR = "ନିମ୍ନରେ ବର୍ଣ୍ଣିତ ସଠିକ ଅନୁବାଦଟିକୁ ଚୟନ କର ;\n\n"
A(OG, "B", "ମହିଷାସୁର ଦେବୀ ଦୁର୍ଗାଙ୍କଦ୍ୱାରା ହତ ହୋଇଥିଲା । ବାଚ୍ୟ ନିରୂପଣ କର ।", "କର୍ତ୍ତୃବାଚ୍ୟ | କର୍ମବାଚ୍ୟ | ଭାବବାଚ୍ୟ | କର୍ମକର୍ତ୍ତୃବାଚ୍ୟ",
  "କର୍ତ୍ତା ସହ ‘ଦ୍ୱାରା’ ଅଛି ଏବଂ କର୍ମ (ମହିଷାସୁର) ବାକ୍ୟରେ ମୁଖ୍ୟ ହୋଇଛି । ତେଣୁ ଏହା କର୍ମବାଚ୍ୟ । କର୍ତ୍ତୃବାଚ୍ୟ: ଦେବୀ ଦୁର୍ଗା ମହିଷାସୁରକୁ ହତ କରିଥିଲେ ।")
A(OG, "C", "“ପଙ୍କଜ” ଶବ୍ଦଟି କେଉଁ ଶବ୍ଦ ଶ୍ରେଣୀ ଭୁକ୍ତ ;", "ରୂଢ | ଯୌଗିକ | ଯୋଗରୂଢ | ଅନ୍ୟାନ୍ୟ",
  "ପଙ୍କ + ଜ = ଯାହା ପଙ୍କରୁ ଜାତ । କିନ୍ତୁ ପଙ୍କରୁ ଜାତ ସବୁ ଜିନିଷକୁ ନୁହେଁ, କେବଳ ପଦ୍ମକୁ ପଙ୍କଜ କୁହାଯାଏ । ଏପରି ଶବ୍ଦ ଯୋଗରୂଢ ।")
A(OW, "A", "“ପଟି ମାରିବା”, ଏଥିରେ କ୍ରିୟାର ରୂଢି ପ୍ରୟୋଗ ଦୃଷ୍ଟେ ଅର୍ଥ ଚୟନ କର ;", "ଠକିବା | କାନ୍ଥରେ ପଟି ଲଗାଇବା | ଦେହରେ ପଟି ଲଗାଇବା | ଅନ୍ୟାନ୍ୟ",
  "ରୂଢି ଅର୍ଥରେ ‘ପଟି ମାରିବା’ = ଠକିବା । B ଓ C କେବଳ ଶବ୍ଦର ସାଧାରଣ ଅର୍ଥ, ରୂଢି ଅର୍ଥ ନୁହେଁ ।")
A(OW, "B", "ସ୍ତମ୍ଭ “କ” ରେ ଦର୍ଶିତ ଯୁଗ୍ମ ଶବ୍ଦର ଖାଲି ଥିବା ଅଂଶଟିକୁ ସ୍ତମ୍ଭ “ଖ” ରୁ ନିରୂପଣ କରି ନିମ୍ନ ବିକଳ୍ପ ମଧ୍ୟରୁ ସଠିକ ବିକଳ୍ପ ଚୟନ କର ;\n\nସ୍ତମ୍ଭ “କ”\n୧. ଭାଟ____\n୨. ଶାଗ____\n୩. କଡା____\n୪. କରଜ____\n\nସ୍ତମ୍ଭ “ଖ”\n(i) ମୁଗ\n(ii) ଭିକାରୀ\n(iii) ବାରଜ\n(iv) କ୍ରାନ୍ତି", C4,
  "ଯୁଗ୍ମ ଶବ୍ଦଗୁଡ଼ିକ: ଭାଟଭିକାରୀ, ଶାଗମୁଗ, କଡାକ୍ରାନ୍ତି, କରଜବାରଜ । ତେଣୁ ୧ – ii, ୨ – i, ୩ – iv, ୪ – iii ।", k="match")
A(OW, "C", "ସ୍ତମ୍ଭ “କ” ରେ ଦର୍ଶିତ ବାକ୍ୟରେ ଖାଲି ଥିବା ଅଂଶଟିକୁ ସ୍ତମ୍ଭ “ଖ” ରୁ ଯଥାର୍ଥ ଦ୍ୱିରୁକ୍ତ ଶବ୍ଦ ନିରୂପଣ କରି ନିମ୍ନ ବିକଳ୍ପ ମଧ୍ୟରୁ ସଠିକ ବିକଳ୍ପ ଚୟନ କର ;\n\nସ୍ତମ୍ଭ “କ”\n୧. ଅଙ୍ଗନବାଡ଼ିକର୍ମୀମାନେ ______ ଶିଶୁମାନଙ୍କ ଯତ୍ନ ସମ୍ପର୍କୀୟ ବିଷୟ ଜଣାଇଥାଆନ୍ତି ।\n୨. ______ ବୈଜ୍ଞାନିକ ଆଇନଷ୍ଟାଇନଙ୍କର ଖ୍ୟାତି ଅଛି ।\n୩. ଦେହଟା ______ ଲାଗୁଛି ।\n୪. ସେ ବୈଠକକୁ ______ ଡେରି ହୋଇଗଲା ।\n\nସ୍ତମ୍ଭ “ଖ”\n(i) ଜର ଜର\n(ii) ଆସୁ ଆସୁ\n(iii) ଘରେ ଘରେ\n(iv) ଦେଶେ ଦେଶେ",
  "୧ – i, ୨ – ii, ୩ – iii, ୪ – iv | ୧ – ii, ୨ – i, ୩ – iv, ୪ – iii | ୧ – iii, ୨ – iv, ୩ – i, ୪ – ii | ୧ – iv, ୨ – ii, ୩ – iii, ୪ – i",
  "କର୍ମୀମାନେ ଘରେ ଘରେ ଜଣାନ୍ତି, ବୈଜ୍ଞାନିକଙ୍କ ଖ୍ୟାତି ଦେଶେ ଦେଶେ, ଦେହ ଜର ଜର ଲାଗେ, ବୈଠକକୁ ଆସୁ ଆସୁ ଡେରି ହୁଏ । ତେଣୁ iii, iv, i, ii ।", k="match")
A(OW, "C", "ନିମ୍ନ ଦର୍ଶିତ କେଉଁ ଶବ୍ଦ ସଠିକ ଅର୍ଥ ସହ ବର୍ଣ୍ଣିତ ;\n\n(i) ଯବ – ଦ୍ରୁତ\n(ii) ଜବ – ଯବ ଧାନ\n(iii) ସିତ – ଶୁକ୍ଳ ବର୍ଣ୍ଣ\n(iv) ଶିତ – ଶୈତ୍ୟ ଯୁକ୍ତ", "(i) | (ii) | (iii) | (iv)",
  "ସିତ = ଶୁକ୍ଳ (ଧଳା) । ବାକି ଗୁଡ଼ିକର ଅର୍ଥ ଓଲଟା: ଯବ = ଏକ ଶସ୍ୟ, ଜବ = ବେଗ, ଶିତ = ତୀକ୍ଷ୍ଣ (ମୁନିଆ), ଶୀତ = ଥଣ୍ଡା ।")
A(OW, "A", "କେଉଁ ଶବ୍ଦଟି ନିମ୍ନରେ ଶୁଦ୍ଧ ଭାବେ ବର୍ଣ୍ଣିତ ;", "ନୀରୋଗ | ନିରୋଗୀ | ସବିନୟ ପୂର୍ବକ | ନିରପରାଧୀ",
  "ନିଃ + ରୋଗ = ନୀରୋଗ (ଶୁଦ୍ଧ) । ଅନ୍ୟଗୁଡ଼ିକର ଶୁଦ୍ଧ ରୂପ: ନୀରୋଗ, ସବିନୟ କିମ୍ବା ବିନୟପୂର୍ବକ, ନିରପରାଧ ।")
A(OW, "C", "କେକୀ, ଶିଖୀ, କଳାପ - ନିମ୍ନରେ ବର୍ଣ୍ଣିତ କେଉଁ ଶବ୍ଦର ପ୍ରତିଶବ୍ଦ ଅଟେ ।", "କୋଇଲି | କାକ | ମୟୂର | ଶୁଆ",
  "କେକୀ ଓ ଶିଖୀ = ମୟୂର । କେକା = ମୟୂରର ଡାକ, କଳାପ = ମୟୂରର ପୁଚ୍ଛ, କଳାପୀ = ମୟୂର ।")
A(OW, "C", "ହାଣ୍ଡି ଚିନ୍ତା ଗଣ୍ଡି ଖାଏ, ଲୁଣ ଖାଏ । ବାକ୍ୟଟିକୁ ସଜାଇ ଲେଖ ।", "ଚିନ୍ତା ଗଣ୍ଡି ଖାଏ, ଲୁଣ ହାଣ୍ଡି ଖାଏ । | ଲୁଣ ହାଣ୍ଡି ଖାଏ, ଚିନ୍ତା ଗଣ୍ଡି ଖାଏ । | ଚିନ୍ତା ଖାଏ ଗଣ୍ଡି, ଲୁଣ ଖାଏ ହାଣ୍ଡି । | ଲୁଣ ହାଣ୍ଡି, ଚିନ୍ତା ଗଣ୍ଡି ଖାଏ ।",
  "ଏହା ଏକ ପ୍ରବାଦ: ଲୁଣ ଯେପରି ମାଟି ହାଣ୍ଡିକୁ ନଷ୍ଟ କରେ, ଚିନ୍ତା ସେପରି ଦେହକୁ ନଷ୍ଟ କରେ । CHECK: this wording of the proverb could not be confirmed in a book or an official key.", c=True)
A(OW, "C", "“ଅଭିଜ୍ଞ” ଶବ୍ଦଟିର ବିପରୀତାର୍ଥବୋଧକ ଶବ୍ଦଟି ଚୟନ କର ;", "ବିଜ୍ଞ | ଅପାଠୁଆ | ଅନଭିଜ୍ଞ | ପ୍ରଜ୍ଞ",
  "ଅଭିଜ୍ଞ = ଯାହାର ଅନୁଭୂତି ଓ ଜ୍ଞାନ ଅଛି । ବିପରୀତ: ଅନଭିଜ୍ଞ (ଅନ୍ + ଅଭିଜ୍ଞ) । ବିଜ୍ଞ ଓ ପ୍ରଜ୍ଞ ପ୍ରାୟ ସମାନ ଅର୍ଥର ଶବ୍ଦ ।")
A(OW, "A", "ସ୍ତମ୍ଭ “କ” ଓ ସ୍ତମ୍ଭ “ଖ” ରେ ବର୍ଣ୍ଣିତ ଅର୍ଥଗତ ସାମ୍ୟ ଥିବା ଶବ୍ଦାବଳୀକୁ ପଠନ କରି ନିମ୍ନ ବିକଳ୍ପ ମଧ୍ୟରୁ ସଠିକ ବିକଳ୍ପ ଚୟନ କର ;\n\nସ୍ତମ୍ଭ “କ”\n୧. ଥିବା ଜିନିଷକୁ ଲୋକଲୋଚନକୁ ଆଣିବା\n୨. ନୂଆ କରି ବାହାର କରିବା\n୩. ଯାହାର ମୂଲ୍ୟ କଳନା କରାଯାଇପାରେନା\n୪. ମହଙ୍ଗା\n\nସ୍ତମ୍ଭ “ଖ”\n(i) ଉଦ୍ଭାବନ\n(ii) ଆବିଷ୍କାର\n(iii) ଦୁର୍ମୂଲ୍ୟ\n(iv) ଅମୂଲ୍ୟ",
  "୧ – ii, ୨ – i, ୩ – iv, ୪ – iii | ୧ – i, ୨ – ii, ୩ – iii, ୪ – iv | ୧ – iii, ୨ – iv, ୩ – i, ୪ – ii | ୧ – iv, ୨ – ii, ୩ – iii, ୪ – i",
  "ଆବିଷ୍କାର = ଆଗରୁ ଥିବା ଜିନିଷ ଖୋଜି ବାହାର କରିବା (discovery) । ଉଦ୍ଭାବନ = ନୂଆ ଜିନିଷ ତିଆରି କରିବା (invention) । ଅମୂଲ୍ୟ = ଯାହାର ମୂଲ୍ୟ କଳନା ହୁଏନା । ଦୁର୍ମୂଲ୍ୟ = ମହଙ୍ଗା ।", k="match")
A(OW, "C", "ସ୍ତମ୍ଭ “କ” ଓ ସ୍ତମ୍ଭ “ଖ” ରେ ବର୍ଣ୍ଣିତ ରୂଢି ସହ ଉପଯୁକ୍ତ ବିବେଚିତ ଅର୍ଥ ଚୟନ କରି ନିମ୍ନ ବିକଳ୍ପ ମଧ୍ୟରୁ ସଠିକ ବିକଳ୍ପ ଉଲ୍ଲେଖ କର ;\n\nସ୍ତମ୍ଭ “କ”\n୧. ବାଟ ଭାଙ୍ଗିବା\n୨. ବାଟ କାଟିବା\n୩. ଓଟ ମୁହଁରେ ଜିରା\n୪. କୁହୁଡି ପହଁରିବା\n\nସ୍ତମ୍ଭ “ଖ”\n(i) ଅଧିକ ଚାହୁଁଥିବା ବ୍ୟକ୍ତିକୁ ଖୁବ୍ କମ୍ ଦେବା\n(ii) ବୃଥା ପ୍ରୟାସ କରିବା\n(iii) ଉପେକ୍ଷା କରିବା\n(iv) ନିଜ ସୁବିଧା ଦେଖିବା",
  "୧ – ii, ୨ – i, ୩ – iv, ୪ – iii | ୧ – i, ୨ – ii, ୩ – iii, ୪ – iv | ୧ – iii, ୨ – iv, ୩ – i, ୪ – ii | ୧ – iv, ୨ – ii, ୩ – iii, ୪ – i",
  "ଓଟ ମୁହଁରେ ଜିରା = ଅଧିକ ଚାହୁଁଥିବା ଲୋକକୁ ଖୁବ୍ କମ୍ ଦେବା (୩ – i) । କୁହୁଡି ପହଁରିବା = ବୃଥା ପ୍ରୟାସ (୪ – ii) । ଏହି ଦୁଇଟି କେବଳ C ରେ ଏକାଠି ଅଛି ।", k="match")
A(OW, "D", "ହଲିଲା ପାଣିରେ ______ ।", "ହାତ ନ ଦେବା | ହାତ ଦେବା | ଗୋଡ ଦେବା | ଗୋଡ ନ ଦେବା",
  "‘ହଲିଲା ପାଣିରେ ଗୋଡ ନ ଦେବା’ = ଯେଉଁଠି ବିପଦର ଆଶଙ୍କା ଅଛି, ସେଠାକୁ ନ ଯିବା ।")
A(OG, "B", "ନିମ୍ନରେ ଦର୍ଶିତ ବାକ୍ୟ ମଧ୍ୟରୁ “ପରୋକ୍ଷ ଉକ୍ତି”ଟି ଚିହ୍ନଟ କର ;\n\n(i) ଶିକ୍ଷକ ଛାତ୍ରକୁ କହିଲେ, “ତୁମେ ଦୀର୍ଘାୟୁ ହୁଅ” ।\n(ii) ଫୁଲଟି କେଡେ ସୁନ୍ଦର ବୋଲି ପିଲାଟି କହିଲା ।\n(iii) ରାମ ବାବୁ ପୁଅକୁ କହିଲେ, “ଏବେ ବଜାରକୁ ଯାଇ ପରିବା ଆଣ” ।\n(iv) ମା ପୁଅକୁ କହିଲେ, “ଶୀଘ୍ର ଶୋଇ ପଡ” ।", "(i) | (ii) | (iii) | (iv)",
  "ପରୋକ୍ଷ ଉକ୍ତିରେ ଉଦ୍ଧୃତି ଚିହ୍ନ ନ ଥାଏ, ‘ବୋଲି’ ଥାଏ । (ii) ସେହିପରି । ଅନ୍ୟ ତିନୋଟିରେ ବକ୍ତାଙ୍କ ନିଜ କଥା ଉଦ୍ଧୃତି ଚିହ୍ନ ଭିତରେ ଅଛି, ତେଣୁ ପ୍ରତ୍ୟକ୍ଷ ଉକ୍ତି ।")
A(OG, "C", "ନିମ୍ନ ଲିଖିତ ବାକ୍ୟର ପ୍ରକାର ଉଲ୍ଲେଖ କର ;\nଅଶୋକ ଯେତେବେଳେ ରାସ୍ତାରେ ଯାଉଥିଲା, ସେ ତାର ବନ୍ଧୁ ପ୍ରକାଶକୁ ଦେଖିଲା ।", "ସରଳ ବାକ୍ୟ | ଯୌଗିକ ବାକ୍ୟ | ଜଟିଳ ବାକ୍ୟ | ଭାବ ସୂଚକ ବାକ୍ୟ",
  "‘ଯେତେବେଳେ …’ ଅଂଶଟି ଅପ୍ରଧାନ ଏବଂ ‘ସେ … ଦେଖିଲା’ ପ୍ରଧାନ ଖଣ୍ଡବାକ୍ୟ । ଏପରି ବାକ୍ୟ ଜଟିଳ ବାକ୍ୟ ।")
A(OT, "A", TR + "Our mind is fixed to spread and improve elementary education.", "ପ୍ରାଥମିକ ଶିକ୍ଷାର ପ୍ରସାର ଓ ଉନ୍ନତି ନିମନ୍ତେ ଆମ୍ଭେମାନେ ମନ ସ୍ଥିର କରିଅଛୁ । | ପ୍ରାଥମିକ ଶିକ୍ଷାର ଉନ୍ନତି ନିମନ୍ତେ ଆମ୍ଭେମାନେ ମନ ସ୍ଥିର କରିଅଛୁ । | ଉଚ୍ଚ ଶିକ୍ଷାର ଉନ୍ନତି ଓ ପ୍ରସାର ନିମନ୍ତେ ଆମ୍ଭେମାନେ ମନ ସ୍ଥିର କରିଅଛୁ । | ଉଚ୍ଚ ଶିକ୍ଷାର ପ୍ରସାର ଓ ଉନ୍ନତି ନିମନ୍ତେ ଆମ୍ଭେମାନେ ମନ ସ୍ଥିର କରିଅଛୁ ।",
  "elementary = ପ୍ରାଥମିକ, spread = ପ୍ରସାର, improve = ଉନ୍ନତି । B ରେ ‘ପ୍ରସାର’ ନାହିଁ; C ଓ D ରେ ‘ଉଚ୍ଚ ଶିକ୍ଷା’ ଅଛି ।")
A(OT, "C", TR + "We are convinced of the necessity of breaking down illiteracy in the country.", "ରାଜ୍ୟର ନିରକ୍ଷରତା ଦୂର କରିବାର ଆବଶ୍ୟକତା ଆମ୍ଭେମାନେ ଉତ୍ତମରୂପେ ହୃଦୟଙ୍ଗମ କରୁଅଛୁ । | ନିରକ୍ଷରତା ଦୂର କରିବାର ଆବଶ୍ୟକତା ଆମ୍ଭେମାନେ ହୃଦୟଙ୍ଗମ କରୁଅଛୁ । | ଦେଶର ନିରକ୍ଷରତା ଦୂର କରିବାର ଆବଶ୍ୟକତା ଆମ୍ଭେମାନେ ହୃଦୟଙ୍ଗମ କରୁଅଛୁ । | ଆମ୍ଭେମାନେ ନିରକ୍ଷରତା ଦୂର କରିବାର ଉପଯୋଗିତା ହୃଦୟଙ୍ଗମ କରୁଅଛୁ ।",
  "in the country = ଦେଶର, necessity = ଆବଶ୍ୟକତା । A ରେ ‘ରାଜ୍ୟର’ ଅଛି; B ଓ D ରେ ‘ଦେଶର’ ନାହିଁ ।")
A(OT, "B", TR + "From the lowest worm that crawls under our feet to the noblest and greatest saints, all have this infinite power, infinite purity, and infinite everything.", "ଆମ ଗୋଡ ତଳେ ବୁଲୁଥିବା କ୍ଷୁଦ୍ର କୀଟଠାରୁ ଆରମ୍ଭ କରି ମହାନ ସନ୍ଥମାନଙ୍କ ପର୍ଯ୍ୟନ୍ତ, ସମସ୍ତଙ୍କ ପାଖରେ ଏହି ଅସୀମ ଶକ୍ତି, ଅସୀମ ପବିତ୍ରତା ଏବଂ ଅସୀମ ସବୁକିଛି ରହିଛି । | ଆମ ପାଦତଳେ ବୁଲୁଥିବା ସବୁଠାରୁ କ୍ଷୁଦ୍ର କୀଟଠାରୁ ଆରମ୍ଭ କରି ସବୁଠାରୁ ମହାନ ଓ ଶ୍ରେଷ୍ଠ ସନ୍ଥମାନଙ୍କ ପର୍ଯ୍ୟନ୍ତ, ସମସ୍ତଙ୍କ ପାଖରେ ଏହି ଅସୀମ ଶକ୍ତି, ଅସୀମ ପବିତ୍ରତା ଏବଂ ଅସୀମ ସବୁକିଛି ରହିଛି । | ଆମ ପାଦତଳେ ବୁଲୁଥିବା କୀଟ, ମହାନ ଓ ଶ୍ରେଷ୍ଠ ସନ୍ଥମାନଙ୍କ ପର୍ଯ୍ୟନ୍ତ, ସମସ୍ତଙ୍କ ପାଖରେ ଶକ୍ତି, ପବିତ୍ରତା ଏବଂ ସବୁକିଛି ରହିଥାଏ । | ଆମ ପାଦତଳେ ବୁଲୁଥିବା କୀଟ ତଥା ମହାନ ଓ ଶ୍ରେଷ୍ଠ ସନ୍ଥମାନଙ୍କ ପର୍ଯ୍ୟନ୍ତ, ସମସ୍ତଙ୍କ ପାଖରେ ଅସୀମ ଶକ୍ତି ରହିଛି ।",
  "lowest, noblest, greatest: ତିନୋଟି ଯାକ superlative, ତେଣୁ ‘ସବୁଠାରୁ’ ଦରକାର । ତାହା କେବଳ B ରେ ଅଛି, ଏବଂ infinite ତିନିଥର ‘ଅସୀମ’ ହୋଇଛି ।")
A(OT, "A", TR + "The main aims of the administration of justice are two-fold: the search for truth and the attempt to make people abide by the rules of law.", "ନ୍ୟାୟ ପ୍ରଶାସନର ମୁଖ୍ୟ ଲକ୍ଷ୍ୟ ହେଉଛି ଦୁଇପ୍ରକାର: ସତ୍ୟର ଅନ୍ୱେଷଣ ଏବଂ ଲୋକମାନଙ୍କୁ ଆଇନର ନିୟମ ପାଳନ କରିବା ପାଇଁ ପ୍ରୟାସ । | ନ୍ୟାୟ ପ୍ରଶାସନର ଲକ୍ଷ୍ୟ ହେଉଛି ଦୁଇପ୍ରକାର: ସତ୍ୟ ଖୋଜିବା ଏବଂ ଲୋକମାନଙ୍କୁ ଆଇନର ନିୟମ ପାଳନ କରିବା ପାଇଁ ପ୍ରବର୍ତ୍ତାଇବା । | ନ୍ୟାୟ ପ୍ରଶାସନର ଲକ୍ଷ୍ୟ: ସତ୍ୟର ଅନୁସନ୍ଧାନ ଏବଂ ଲୋକମାନଙ୍କୁ ନିୟମ ପାଳନ କରିବା ପାଇଁ ବୁଝାଇବା । | ପ୍ରଶାସନର ମୁଖ୍ୟ ଲକ୍ଷ୍ୟ ଦୁଇପ୍ରକାର: ସତ୍ୟର ଅନ୍ୱେଷଣ ତଥା ଲୋକମାନଙ୍କୁ ନିୟମ ପାଳନ କରିବା ପାଇଁ ଚେଷ୍ଟିତ କରାଇବା ।",
  "main aims = ମୁଖ୍ୟ ଲକ୍ଷ୍ୟ, administration of justice = ନ୍ୟାୟ ପ୍ରଶାସନ, attempt = ପ୍ରୟାସ, rules of law = ଆଇନର ନିୟମ । B ଓ C ରେ ‘ମୁଖ୍ୟ’ ନାହିଁ; D ରେ ‘ନ୍ୟାୟ’ ଓ ‘ଆଇନର’ ନାହିଁ ।")
A(OT, "D", TR + "This constant reflection prepares the mind for the reception of real knowledge from within.", "ମନକୁ ଭିତରୁ ଜ୍ଞାନ ଗ୍ରହଣ କରିବା ପାଇଁ ଏହି ନିରନ୍ତର ଚିନ୍ତନ ପ୍ରସ୍ତୁତ କରେ । | ଅନ୍ତରରୁ ପ୍ରକୃତ ଜ୍ଞାନ ଗ୍ରହଣ କରିବା ପାଇଁ ଏହି ଚିନ୍ତନ ମନକୁ ପ୍ରସ୍ତୁତ କରେ । | ଚିନ୍ତନ ମନକୁ ପ୍ରକୃତ ଜ୍ଞାନ ଗ୍ରହଣ କରିବା ପାଇଁ ପ୍ରସ୍ତୁତ କରେ । | ଏହି ନିରନ୍ତର ଚିନ୍ତନ ମନକୁ ଭିତରୁ ପ୍ରକୃତ ଜ୍ଞାନ ଗ୍ରହଣ କରିବା ପାଇଁ ପ୍ରସ୍ତୁତ କରେ ।",
  "constant = ନିରନ୍ତର, real = ପ୍ରକୃତ, from within = ଭିତରୁ । A ରେ ‘ପ୍ରକୃତ’ ନାହିଁ, B ରେ ‘ନିରନ୍ତର’ ନାହିଁ, C ରେ ‘ନିରନ୍ତର’ ଓ ‘ଭିତରୁ’ ନାହିଁ ।")
A(OP, "A", "ଜୀବନର ମୁଖ୍ୟ ଆଧାର ଭାବେ କାହାକୁ ବିବେଚନା କରାଯାଇଅଛି ?", "କର୍ମ | ଇଚ୍ଛା | ଧର୍ମ | କ୍ରୀଡା",
  "ପ୍ରଥମ ଧାଡ଼ି: ‘ଜୀବନ କେତେଗୁଡିଏ କର୍ମର ସମଷ୍ଟି ମାତ୍ର ।’ ଇଚ୍ଛା କ୍ରିୟାର ମୂଳ, କିନ୍ତୁ ଜୀବନର ଆଧାର କର୍ମ ।", O1)
A(OP, "D", "ପ୍ରତ୍ୟେକ କ୍ରିୟାର ସୃଷ୍ଟି କେଉଁଠାରୁ ହୋଇଥାଏ ?", "ଭାବନା | ଆବଶ୍ୟକତା | ବାଧ୍ୟତା | ଇଚ୍ଛା",
  "ପରିଚ୍ଛେଦରେ ଅଛି: ‘ପ୍ରତ୍ୟେକ କ୍ରିୟାର ମୂଳରେ ଗୋଟିଏ ଇଚ୍ଛା ଅଛି ।’", O1)
A(OP, "C", "କାହିଁକି ବାଧ୍ୟ ହୋଇ କାର୍ଯ୍ୟ କରିବାକୁ ପଡିଥାଏ ?", "ପ୍ରକୃତି ବଶତଃ | ଆବଶ୍ୟକତା | ଦୃଢ ଇଚ୍ଛା | ଅନିଚ୍ଛାକୃତ",
  "ପରିଚ୍ଛେଦରେ ଅଛି: ‘ଇଚ୍ଛାଟି ଦୃଢ ଓ ବଳଶାଳୀ ହେଲେ ତୁମ୍ଭେ ବାଧ୍ୟ ହୋଇ କାର୍ଯ୍ୟ କର ।’", O1)
A(OP, "B", "କାହାକୁ କାର୍ଯ୍ୟର ମାନସ ବୀଜ କୁହାଯାଇପାରେ ?", "ଅଭ୍ୟାସ | ଇଚ୍ଛା | ପ୍ରକୃତି ବଶତଃ | ଆବଶ୍ୟକତା",
  "ପରିଚ୍ଛେଦରେ ଅଛି: ‘ଇଚ୍ଛାକୁ କାର୍ଯ୍ୟର ମାନସବୀଜ ବୋଲି କୁହାଯାଇପାରେ ।’", O1)
A(OP, "A", "କ୍ରିୟା ପ୍ରବାହ କେଉଁ ଧାରାରେ ସମ୍ପାଦିତ ହୋଇଥାଏ ?", "ଆବଶ୍ୟକତା – ମନର ଭାବନା – ଇଚ୍ଛା – କ୍ରିୟା ସମ୍ପାଦନ | କ୍ରିୟା ସମ୍ପାଦନ – ଇଚ୍ଛା – ମନର ଭାବନା – ଆବଶ୍ୟକତା | ମନର ଭାବନା – କ୍ରିୟା ସମ୍ପାଦନ – ଇଚ୍ଛା – ଆବଶ୍ୟକତା | ଇଚ୍ଛା – କ୍ରିୟା ସମ୍ପାଦନ – ମନର ଭାବନା – ଆବଶ୍ୟକତା",
  "ଚାଲିବାର ଉଦାହରଣ ଦେଖ: ଚାଲିବାର ଆବଶ୍ୟକ, ମନରେ ଭାବିବା, ଗୋଡ ଉଠାଇବାର ଇଚ୍ଛା, ତାପରେ ଗୋଡ ଉଠିଲା ।", O1)
A(OP, "B", "ଅବୟବମାନେ କାହା ଉପରେ ଅସନ୍ତୁଷ୍ଟ ଥିଲେ ?", "ହୃଦୟ | ଉଦର | ମସ୍ତିଷ୍କ | ଫୁସଫୁସ",
  "ସେମାନେ ଭାବିଲେ ଯେ ଉଦର (ପେଟ) କଦାପି ପରିଶ୍ରମ କରେ ନାହିଁ ।", O2)
A(OP, "B", "ଅବୟବମାନେ କାହିଁକି ଉଦରକୁ ସାହାଯ୍ୟ ନ କରିବାକୁ ସ୍ଥିର କଲେ ?", "ଉଦର ଅଧିକ ଖାଉଥିଲା | ଉଦର କାମ କରୁନଥିଲା | ଉଦର ସେମାନଙ୍କୁ ହଇରାଣ କରୁଥିଲା | ଉଦର ସେମାନଙ୍କ କଥା ଶୁଣୁନଥିଲା",
  "ସେମାନଙ୍କ ମତରେ ଉଦର ‘ସର୍ବଦା ଆଳସ୍ୟରେ କାଳହରଣ’ କରୁଥିଲା, କାମ କରୁ ନ ଥିଲା ।", O2)
A(OP, "B", "ଅବୟବମାନେ ଉଦରକୁ ସାହାଯ୍ୟ କରିବା ବନ୍ଦ କରିବା ପରେ କ'ଣ ହେଲା ?", "ଶରୀର ଶକ୍ତିଶାଳୀ ହେଲା | ଶରୀର ଶୁଷ୍କ ଓ ଦୁର୍ବଳ ହୋଇଗଲା | ଉଦର ଅଧିକ ଶକ୍ତିଶାଳୀ ହେଲା | ଅବୟବମାନେ ଖୁସି ହେଲେ",
  "ଦୁଇ ଚାରିଦିନରେ ‘ଶରୀର ଶୁଷ୍କ ହୋଇ ଆସିଲା’ ଏବଂ ଅବୟବମାନେ ନିସ୍ତେଜ ହୋଇପଡ଼ିଲେ ।", O2)
A(OP, "C", "ଉଦର ଅନ୍ୟ ଅବୟବମାନଙ୍କୁ କିପରି ସାହାଯ୍ୟ କରେ ?", "ସେମାନଙ୍କୁ ବିଶ୍ରାମ ଦିଏ | ସେମାନଙ୍କୁ ଖାଦ୍ୟ ଦିଏ | ଆହାର ଗ୍ରହଣ କରି ସମସ୍ତଙ୍କୁ ବଳ ଦିଏ | ସେମାନଙ୍କୁ କାମ କରିବାକୁ ବାରଣ କରେ",
  "ପରିଚ୍ଛେଦର ନିଜ କଥା: ଉଦର ‘ଆହାର ଗ୍ରହଣ କରି ସମସ୍ତଙ୍କୁ ବଳ ଦିଏ’ ।", O2)
A(OP, "B", "ଏହି ଗଦ୍ୟାଂଶରୁ ଆମେ କ'ଣ ଶିକ୍ଷା ପାଉ ?", "ସର୍ବଦା ନିଜ କଥା ଚିନ୍ତା କରିବା ଉଚିତ | ପରସ୍ପର ସହଯୋଗ ଓ ନିଜ ନିଜ କର୍ତ୍ତବ୍ୟ ପାଳନ କରିବା ଉଚିତ | ଅନ୍ୟମାନଙ୍କୁ ଅବହେଳା କରିବା ଉଚିତ | କେବଳ ନିଜ ପରିଶ୍ରମ ଉପରେ ନିର୍ଭର କରିବା ଉଚିତ",
  "ଶେଷ ଅଂଶର ଉପଦେଶ: ସମସ୍ତେ ନିଜ ନିଜ କର୍ମ କଲେ ଏବଂ ପରସ୍ପରର ସେବା କଲେ ମଙ୍ଗଳ ହୁଏ ।", O2)
A(OP, "B", "କୁରୁ ଓ ପାଣ୍ଡବମାନଙ୍କର ଗୁରୁ କିଏ ଥିଲେ ?", "କୃପାଚାର୍ଯ୍ୟ | ଦ୍ରୋଣାଚାର୍ଯ୍ୟ | ପର୍ଶୁରାମ | ବଶିଷ୍ଠ",
  "ପ୍ରଥମ ଧାଡ଼ି: ‘କୁରୁ ଓ ପାଣ୍ଡବମାନଙ୍କର ଗୁରୁ ଦ୍ରୋଣ’ ।", O3)
A(OP, "C", "ଦ୍ରୋଣାଚାର୍ଯ୍ୟ ଶିଷ୍ୟମାନଙ୍କୁ କେଉଁ ଉଦ୍ଦେଶ୍ୟରେ ପରୀକ୍ଷା କରିଥିଲେ ?", "ସେମାନଙ୍କର ଶକ୍ତି ପରୀକ୍ଷା କରିବାକୁ | ସେମାନଙ୍କର ଧନୁର୍ବିଦ୍ୟା ପରୀକ୍ଷା କରିବାକୁ | ସେମାନଙ୍କର ଏକାଗ୍ରତା ପରୀକ୍ଷା କରିବାକୁ | ସେମାନଙ୍କର ସାହସ ପରୀକ୍ଷା କରିବାକୁ",
  "ଦ୍ରୋଣ ପଚାରିଲେ ‘କ'ଣ ଦେଖୁଅଛ ?’, ତୀର ମାରିବାକୁ ଆଗ କହିଲେ ନାହିଁ । ଶେଷ ଧାଡ଼ି ମଧ୍ୟ ‘ଅଧ୍ୟବସାୟ ଓ ଏକାଗ୍ରତାର ଫଳ’ କହେ । ତେଣୁ ପରୀକ୍ଷା ଏକାଗ୍ରତାର, କେବଳ ଧନୁର୍ବିଦ୍ୟାର ନୁହେଁ ।", O3)
A(OP, "D", "ଦ୍ରୋଣାଚାର୍ଯ୍ୟ କାହାର ଉତ୍ତର ଶୁଣି ଅତ୍ୟନ୍ତ ସନ୍ତୁଷ୍ଟ ହୋଇଥିଲେ ?", "ଯୁଧିଷ୍ଠିର | ଭୀମ | ଦୁର୍ଯ୍ୟୋଧନ | ଅର୍ଜୁନ",
  "ଅର୍ଜୁନ କହିଲେ ଯେ ସେ କେବଳ ପକ୍ଷୀର ରକ୍ତବର୍ଣ୍ଣ ଚକ୍ଷୁ ଦେଖୁଛନ୍ତି । ଏଥିରେ ଦ୍ରୋଣ ସନ୍ତୁଷ୍ଟ ହେଲେ ।", O3)
A(OP, "C", "ଅର୍ଜୁନଙ୍କ ସଫଳତାର ମୁଖ୍ୟ କାରଣ କ'ଣ ଥିଲା ?", "ଅଧିକ ଶାରୀରିକ ଶକ୍ତି | ଅଧିକ ଅଭିଜ୍ଞତା | ଏକାଗ୍ରତା | ଭାଗ୍ୟ",
  "ସେ ଚକ୍ଷୁ ଛଡ଼ା ଆଉ କିଛି ଦେଖୁ ନ ଥିଲେ । ମନକୁ ଗୋଟିଏ ଲକ୍ଷ୍ୟରେ ରଖିବା ହିଁ ଏକାଗ୍ରତା ।", O3)
A(OP, "B", "ଏହି ଗଦ୍ୟାଂଶର ମୁଖ୍ୟ ଶିକ୍ଷା କ'ଣ ?", "ଶାରୀରିକ ଶକ୍ତି ହିଁ ସଫଳତାର ମୂଳ | ଏକାଗ୍ରତା ସଫଳତାର ମୁଖ୍ୟ ଆଧାର | ଭାଗ୍ୟ ଉପରେ ନିର୍ଭର କରିବା ଉଚିତ | ଅନ୍ୟମାନଙ୍କୁ ଅନୁସରଣ କରିବା ଉଚିତ",
  "ଅର୍ଜୁନଙ୍କ ସଫଳତା ଓ ବିଜ୍ଞାନର ଆଶ୍ଚର୍ଯ୍ୟ, ଦୁଇଟି ଯାକ ‘ଅଧ୍ୟବସାୟ ଓ ଏକାଗ୍ରତାର ଫଳ’ ।", O3)
A(OW, "A", "“ଘୃତ ମିଶ୍ରିତ ଅନ୍ନ” କୁ ଏକ ପଦରେ ପ୍ରକାଶ କର ;", "ଘୃତାନ୍ନ | ଘୃତନ୍ନ | ଘୃତୟନ | ଘୃତ୍ୟନ୍ନ",
  "ଘୃତ + ଅନ୍ନ = ଘୃତାନ୍ନ (ଅ + ଅ = ଆ) । ଏହା ମଧ୍ୟପଦଲୋପୀ କର୍ମଧାରୟ ସମାସ: ‘ମିଶ୍ରିତ’ ପଦ ଲୋପ ପାଇଛି ।")
A(OW, "D", "“ଦେଖରେ ନଳିନି ନଳିନୀ ନଳିନୀରେ ପୂରିତ ।\nଭ୍ରମନ୍ତି ଭ୍ରମରେ ଭ୍ରମରେ ଭ୍ରମରେ ଏ ଶୋଭିତ ।।”\n\nଉପରୋକ୍ତ ପଂକ୍ତିରେ ବ୍ୟବହୃତ “ଭ୍ରମରେ” ଶବ୍ଦର ଅର୍ଥ ନିମ୍ନ ଦର୍ଶିତ କେଉଁ ବିକଳ୍ପକୁ ବୁଝାଏ ନାହିଁ ;", "ଭଅଁରମାନେ | ଭୁଲରେ | ଭଉଁରିରେ | ଗୁଞ୍ଜନ",
  "ଗୋଟିଏ ଶବ୍ଦ ଭିନ୍ନ ଅର୍ଥରେ ବାରମ୍ବାର ଆସିଛି (ଯମକ ଅଳଙ୍କାର): ଭ୍ରମରେ = ଭଅଁରମାନେ, ଭୁଲରେ, ଭଉଁରିରେ । ‘ଗୁଞ୍ଜନ’ (ଭଅଁରର ଶବ୍ଦ) ଏହାର ଅର୍ଥ ନୁହେଁ ।", k="not")
A(OG, "B", "ଦଶରଥ ଅଯୋଧ୍ୟାର ରାଜା ଥିଲେ । <u>ତାଙ୍କର</u> ଚାରି ପୁତ୍ର ଥିଲେ । ଏଠାରେ ବ୍ୟବହୃତ “<u>ତାଙ୍କର</u>” ଶବ୍ଦଟି କେଉଁ ପ୍ରକାରର ପଦ ;", "ବିଶେଷ୍ୟ | ସର୍ବନାମ | ବିଶେଷଣ | ଅବ୍ୟୟ",
  "‘ତାଙ୍କର’ ପଦଟି ‘ଦଶରଥ’ (ବିଶେଷ୍ୟ) ବଦଳରେ ବସିଛି । ବିଶେଷ୍ୟ ବଦଳରେ ବସୁଥିବା ପଦ ସର୍ବନାମ ।")
A(OG, "A", "“କ୍ରୂର” ଶବ୍ଦର ସ୍ତ୍ରୀ ଲିଙ୍ଗ ;", "କ୍ରୂରା | କ୍ରୂରୀ | କ୍ରୂରି | ଅକ୍ରୂର",
  "ଅ-କାରାନ୍ତ ବିଶେଷଣରେ ‘ଆ’ ପ୍ରତ୍ୟୟ ଯୋଗ ହୁଏ: କ୍ରୂର – କ୍ରୂରା, ଯେପରି ସରଳ – ସରଳା । ଅକ୍ରୂର = ଯେ କ୍ରୂର ନୁହେଁ ।")
A(OG, "C", "ଗଙ୍ଗା ନଦୀ <u>ହିମାଳୟରୁ</u> ନିର୍ଗତ ହୋଇଅଛି । “<u>ହିମାଳୟରୁ</u>” କେଉଁ କାରକ ।", "ସମ୍ପ୍ରଦାନ | ଅଧିକରଣ | ଅପାଦାନ | କର୍ତ୍ତା",
  "ଯେଉଁଠାରୁ କିଛି ବାହାରେ ବା ଅଲଗା ହୁଏ, ତାହା ଅପାଦାନ କାରକ । ଏଥିରେ ପଞ୍ଚମୀ ବିଭକ୍ତିର ଚିହ୍ନ ‘ରୁ’ ଲାଗେ ।")
A(OG, "A", "ମିଶ୍ରେ ଆସନ୍ତୁ । ଏଥିରେ କେଉଁ ବିଭକ୍ତି ବ୍ୟବହୃତ ;", "ପ୍ରଥମା | ଦ୍ୱିତୀୟା | ତୃତୀୟା | ଚତୁର୍ଥୀ",
  "କାହାକୁ ଡାକିବା ବେଳେ (ସମ୍ବୋଧନରେ) ପ୍ରଥମା ବିଭକ୍ତି ହୁଏ । ବୋର୍ଡର ନବମ ଶ୍ରେଣୀ ବ୍ୟାକରଣରେ ସମାନ ଉଦାହରଣ ଅଛି: ‘ପ୍ରଧାନେ ବସନ୍ତୁ’ ।")
A(OG, "D", "ସୀତା ପତିଙ୍କ ସହିତ ବନକୁ ଗମନ କଲେ । ଏଠାରେ “<u>ସହିତ</u>” କି ପଦ ;", "ବିଶେଷ୍ୟ | ବିଶେଷଣ | ସର୍ବନାମ | ଅବ୍ୟୟ",
  "‘ସହିତ’ର ରୂପ ଲିଙ୍ଗ, ବଚନ ବା ବିଭକ୍ତିରେ ବଦଳେ ନାହିଁ । ଏପରି ପଦ ଅବ୍ୟୟ ।")
A(OG, "A", "“ପରାକ୍ରମ” ଶବ୍ଦରେ ଉପସର୍ଗଟି କେଉଁ ଅର୍ଥରେ ବ୍ୟବହୃତ ;", "ପ୍ରାଧାନ୍ୟ | ତିରସ୍କାର | ବିପରୀତ | ଶେଷ",
  "ପରା + କ୍ରମ = ପରାକ୍ରମ (ଶକ୍ତି) । ଏଠାରେ ‘ପରା’ ପ୍ରାଧାନ୍ୟ ବୁଝାଏ । ‘ପରାଜୟ’ରେ ଏହା ବିପରୀତ ଅର୍ଥ ଦିଏ ।")
A(OG, "B", "ଶିଶୁଟି ଶୋଇଅଛି । ଏଠାରେ “ଶୋଇଅଛି” କି ପ୍ରକାର କ୍ରିୟା ।", "ସକର୍ମକ | ଅକର୍ମକ | ଅସମାପିକା | ସମାପିକା",
  "‘କ'ଣ ଶୋଇଅଛି ?’ ପଚାରିଲେ ଉତ୍ତର ମିଳେ ନାହିଁ, ଅର୍ଥାତ୍ କର୍ମ ନାହିଁ । ତେଣୁ ଅକର୍ମକ । CHECK: the verb also ends the sentence, so D (ସମାପିକା) is true as well. Sleep is the usual textbook example of an intransitive verb, so B is the likely key.", c=True)
A(OG, "B", "ବ୍ୟାଘ୍ରମାନେ ବନରେ ବାସ କରନ୍ତି । ଏହି ବାକ୍ୟରେ କ୍ରିୟାର ପୁରୁଷ ଓ ବଚନ ;", "ଦ୍ୱିତୀୟ ପୁରୁଷ ଏକ ବଚନ | ତୃତୀୟ ପୁରୁଷ ବହୁ ବଚନ | ତୃତୀୟ ପୁରୁଷ ଏକ ବଚନ | ଦ୍ୱିତୀୟ ପୁରୁଷ ବହୁ ବଚନ",
  "କର୍ତ୍ତା ‘ବ୍ୟାଘ୍ରମାନେ’ ତୃତୀୟ ପୁରୁଷ, ବହୁ ବଚନ । କ୍ରିୟା ‘କରନ୍ତି’ ସେହି ଅନୁସାରେ ।")
A(OG, "D", "ସ୍ତମ୍ଭ “କ” ଏବଂ ସ୍ତମ୍ଭ “ଖ” ରେ ଦର୍ଶିତ ବର୍ଣ୍ଣନାକୁ ସଠିକ ଭାବେ ସଂଯୋଗ ପୂର୍ବକ ନିମ୍ନ ବିକଳ୍ପ ମଧ୍ୟରୁ ସଠିକ ବିକଳ୍ପ ଚୟନ କର ;\n\nସ୍ତମ୍ଭ “କ”\n୧. ଘର <u>ଆଗରେ</u> ଗୋଟିଏ ଗଛ ଅଛି ।\n୨. <u>ଆଗ</u> କାମ ଆଗେ କର ।\n୩. ତୁମେ <u>ଆଗ</u> ଖାଇ ଦିଅ ।\n୪. <u>ଆଗ</u> ଠାକୁର ପୂଜା ସାର, ପରେ ଅନ୍ୟ କାମ କରିବ ।\n\nସ୍ତମ୍ଭ “ଖ”\n(i) ଅବ୍ୟୟ\n(ii) ବିଶେଷ୍ୟର ବିଶେଷଣ\n(iii) କ୍ରିୟା ବିଶେଷଣ\n(iv) ବିଶେଷ୍ୟ",
  "୧ – i, ୨ – ii, ୩ – iii, ୪ – iv | ୧ – ii, ୨ – i, ୩ – iii, ୪ – iv | ୧ – iii, ୨ – ii, ୩ – i, ୪ – iv | ୧ – iv, ୨ – ii, ୩ – iii, ୪ – i",
  "୧. ଆଗ + ରେ: ବିଭକ୍ତି ଲାଗିଛି, ତେଣୁ ବିଶେଷ୍ୟ । ୨. ‘କାମ’ (ବିଶେଷ୍ୟ)ର ବିଶେଷଣ । ୩. ‘ଖାଇ ଦିଅ’ କ୍ରିୟାର ବିଶେଷଣ । ୪. ଦୁଇଟି ବାକ୍ୟକୁ ଯୋଡ଼ୁଥିବା ଅବ୍ୟୟ (ଆଗ … ପରେ) ।", k="match")
A(OG, "B", "କେଉଁ ଶବ୍ଦଦ୍ୱୟର ସନ୍ଧିଦ୍ୱାରା “ନଭଶ୍ଚର” ଶବ୍ଦ ଗଠିତ ହୋଇଥାଏ ।", "ନଭ + ଚର | ନଭଃ + ଚର | ନଭଃ + ଶର | ନଭ + ଶର",
  "ବିସର୍ଗ ପରେ ଚ ବା ଛ ଥିଲେ ବିସର୍ଗ ସ୍ଥାନରେ ଶ୍ ହୁଏ: ନଭଃ + ଚର = ନଭଶ୍ଚର । ଯେପରି ନିଃ + ଚୟ = ନିଶ୍ଚୟ ।")
A(OW, "B", "“ତ୍ୟାଗ କରିବାର ଇଚ୍ଛା” କୁ ଏକ ପଦରେ ପ୍ରକାଶ କର ;", "ଚିକୀର୍ଷା | ତିତିକ୍ଷା | ବୁଭୁକ୍ଷା | ତ୍ୟାଜ୍ୟ",
  "ଅନ୍ୟଗୁଡ଼ିକ ନୁହେଁ: ଚିକୀର୍ଷା = କରିବାର ଇଚ୍ଛା, ବୁଭୁକ୍ଷା = ଭୋଜନର ଇଚ୍ଛା, ତ୍ୟାଜ୍ୟ = ତ୍ୟାଗର ଯୋଗ୍ୟ । ତେଣୁ ତିତିକ୍ଷା ବାକି ରହିଲା । CHECK: strictly, ତିତିକ୍ଷା means patience or endurance; the exact word for “wish to give up” is not among the options.", c=True)
A(OG, "B", "______ + ______ = ନୟନ", "ନେ + ଏନ | ନେ + ଅନ | ନି + ଅନ | ନୀ + ଅନ",
  "ଏ ପରେ ସ୍ୱରବର୍ଣ୍ଣ ଥିଲେ ଏ ସ୍ଥାନରେ ‘ଅୟ୍’ ହୁଏ: ନେ + ଅନ = ନ୍ + ଅୟ୍ + ଅନ = ନୟନ । ସେପରି ଶେ + ଅନ = ଶୟନ ।")
A(OG, "C", "“ଗନ୍ତବ୍ୟ”, ଏହି ବିଶେଷଣ ପଦଟିକୁ ବିଶେଷ୍ୟ ପଦରେ ପରିବର୍ତ୍ତନ କର ;", "ଗତ | ଗମ୍ୟ | ଗମନ | ଗମନୀୟ",
  "ଗମନ = ଯିବା କାର୍ଯ୍ୟ, ଏହା କ୍ରିୟାବାଚକ ବିଶେଷ୍ୟ । ଗତ, ଗମ୍ୟ, ଗମନୀୟ ସବୁ ବିଶେଷଣ ।")

META = dict(paper="english", title="SI 2026 · Paper I", masthead="SI 2026 Paper I", key="si-2026-paper1", out="pyq/si-2026-paper-1.html",
    minutes=90, seed=1, order="given", date="30 Dec 2026", heading="SI PYQ · Odisha Police Sub-Inspector · English + Odia",
    tagline="The real Odisha Police SI paper<br>of <b>26 December 2026</b>:<br>50 English + 50 Odia questions.",
    intro=["This is Paper I of the Odisha Police Sub-Inspector exam, held on 26 December 2026 by the Odisha Uniformed Services Staff Selection Commission. It has 50 English and 50 Odia questions, in the order of booklet Set A. Sets B, C and D have the same 100 questions, only starting from a different place, so this one page covers all four.",
           "The Commission has not given out its answer key yet. The answers here are ours. Three of them could go another way: questions 59, 94 and 98 carry a Check tag, and the reason says what the doubt is."],
    extra_labels=[EC, EV, EA, ET, EP, ES, EE, ER, OG, OP, OW, OT],
    bpnote={EC: "3 passages", EV: "synonyms, idioms, one word", EA: "subject and verb", OG: "karaka, bibhakti, sandhi", OP: "3 passages", OW: "proverbs, opposites, meanings", OT: "English to Odia"},
    weights_note="Counts are of the real paper. The wording is the printed one; only spacing and two clear misprints (Q15 and Q96) were put right.",
    footer="SI PYQ · Odisha Police Sub-Inspector exam, Paper I, 26 December 2026 · page made on 30 December 2026. No official key was out on that day.")

def build(META=META, Q=Q):
    """Build an SI PYQ page (Paper II's file uses this too)."""
    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    sys.path.insert(0, os.path.join(root, ".claude/skills/aso-mock/scripts"))
    import build as B, json
    B.load_qfile = lambda path: (META, Q)
    B.build("")
    out = os.path.join(root, META["out"]); t = open(out, encoding="utf-8").read()
    def rep(old, new, n=1):
        nonlocal t
        if t.count(old) != n: raise SystemExit("template changed: %r found %d times" % (old[:60], t.count(old)))
        t = t.replace(old, new)
    # add the fields build.py does not know: u = underlined words, d = the plain tag shown before answering
    i = t.index("var Q = "); j = t.index("];\n(function(){", i)
    qs = json.loads(t[i + 8:j + 1])
    for a, b in zip(qs, Q):
        assert a["q"] == b["q"] and a["o"] == b["o"]
        a["d"] = b.get("d") or a["s"].split(" · ")[0]
        if "u" in b: a["u"] = b["u"]
    t = t[:i] + "var Q = " + json.dumps(qs, ensure_ascii=False).replace("</", "<\\/") + t[j + 1:]
    rep("<span>OPSC ASO 2027 · SI PYQ", "<span>SI PYQ")
    rep("../../assets/", "../assets/", t.count("../../assets/"))
    odia = any(re.search("[\u0b00-\u0b7f]", q["q"]) for q in Q)
    if odia:
        rep("family=EB+Garamond:", "family=Noto+Sans+Oriya:wght@400;600&family=EB+Garamond:")
        rep('--f-serif:"EB Garamond",', '--f-serif:"EB Garamond","Noto Sans Oriya","Kohinoor Odia","Odia Sangam MN",')
    rep("</style>", ".qtext u,.rvq .qtext u{text-decoration:underline;text-underline-offset:.22em;text-decoration-thickness:1.5px;text-decoration-color:var(--blue)}\n</style>")
    rep('  function esc(s){', '  /* question text with the words the paper underlines */\n'
        '  function ut(q){ var h="",p=0; (q.u||[]).forEach(function(r){ h+=esc(q.q.slice(p,r[0]))+"<u>"+esc(q.q.slice(r[0],r[1]))+"</u>"; p=r[1]; }); return h+esc(q.q.slice(p)); }\n  function esc(s){')
    rep('$("q-text").textContent=q.q;', '$("q-text").innerHTML=ut(q);')
    rep("""'<div class="qtext">'+esc(q.q)+'</div>'""", """'<div class="qtext">'+ut(q)+'</div>'""")
    # the topic name and the Check tag would give the answer away, so they show only after answering
    rep("""'</span><span class="tag">'+esc(q.s)+'</span>'+(kind?""", """'</span><span class="tag">'+esc(locked?q.s:q.d)+'</span>'+(kind?""")
    rep("""(q.c?'<span class="tag chk">Check</span>':'');\n    $("q-text")""", """(q.c&&locked?'<span class="tag chk">Check</span>':'');\n    $("q-text")""")
    rep('<button class="btn sm" data-f="n" aria-pressed="false">2026 news</button>\n', "")
    if odia: rep("a plain-English reason show as soon", "a short reason (Odia questions in Odia) show as soon")
    k = t.index("<div><b>Tags</b>"); m = t.index("</div>", k) + 6
    t = t[:k] + '<div><b>Tag</b><span><span class="tag chk">Check</span> the answer is in doubt; it shows after you answer</span></div>' + t[m:]
    left = re.findall(r"2026 news|GS Mock|ASO GS|OPSC ASO", t)
    if left: raise SystemExit("old text left: %s" % left)
    open(out, "w", encoding="utf-8").write(t); print("finished", META["out"], len(t))

if __name__ == "__main__":
    assert len(Q) == 100
    build()
