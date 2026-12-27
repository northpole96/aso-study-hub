# English Mock 17 (27 Dec 2026). User: "make a english mock, no previous rules to follow or skills, see syllabus see pyq,
# only goal is the questions with the highest probability of getting asked, do thorough multidimensional analysis".
# TAGS: all 400 past questions (2015, 2018, 2021, 2025) tagged by the exact rule they test. `--analyse` prints the study:
#   back-test: copying the last paper misplaces 42 to 56 questions in 100; the average of all papers kept inside the
#   syllabus misplaces 37 for 2025. 85 (2021) and 83 (2025) of 100 questions used a rule already asked in an older paper.
# So the counts are the four-paper average with mild recency (1, 1, 2, 2.5), and most questions are recurring rules.
# First option is the right one; build() places the answers. Rearrangement parts are written in the RIGHT order.
# Run from the ASO folder: python3 src/tools/eng_mock17_questions.py   (--analyse, --dump)
import random, json, re, sys
from collections import Counter

def tags(s):
    d = {}
    for tok in s.split():
        k, v = tok.split("=")
        for part in k.split(","):
            a, b = (part.split("-") + [None])[:2]
            for i in range(int(a), int(b or a) + 1): d[i] = v
    return d
TAGS = {}
TAGS[2015] = tags("""1=pos.verbkind 2=pos.verbkind 3=pos.object 4=pos.participle 5=pos.infinitive
6=tense.itstime 7=tense.timeclause 8=tense.nowprogress 9=tense.since 10=tense.pastperfect 11=tense.unreal 12=tense.cond3 13=tense.timeclause 14=tense.unreal 15=tense.cond2
16-18,21,22,24=prep.verb 19,20=prep.adj 23=prep.fixed 25=prep.place
26,28=adv.sentence 27=adv.focus 29=adv.degree 30=adv.manner 31=sva.pronoun 32=sva.quantity 33=sva.manya 34=sva.aswellas 35=sva.collective
36=err.pronoun 37,39=err.wordchoice 38,40=err.prep 41=err.voice 42,44=err.connector 43=err.tense 45=err.inversion 46-50=link.connector
51,54=art.a_an 52,55=art.the 53=art.det 56-60=pos.determiner 61-65=prep.phrasal 66-75=vocab.oneword 76-85=ant.word 86-92=comp.q 93-96=idiom.x 97-100=vocab.form""")
TAGS[2018] = tags("""1,2,21,26,30,35,56,59,71,80=interp.x 3,14,34,76=tense.perfcont 4=interp.whowhom 5,28=prep.adj 6=link.connector 7=pos.word 8,50=voice.x 9,65,66,84,85,33=vocab.meaning
10=err.degree 11=verb.modal 12,17,53,89=transf.x 13,31,82,95=vocab.form 15,61=tense.presperfect 16,38,51,92=art.det 18=err.tense 19,40,41,79,83=vocab.collocation 20,32=vocab.form 22=adv.position 23,24,57,58,64,90=idiom.x
25,55=prep.phrasal 27=adv.degree 29=adv.hardly 36,44,45=verb.pattern 37=prep.time 39=prep.place 42=vocab.form 43,75,100=narr.x 46=punct.x 47=para.parts 48,78,86=prep.multi 49,60,72=qform.x 52=sva.neither
54,74=tense.unreal 62=prep.place 63,73=tense.past 67-70=comp.q 77=punct.x 81=tense.future 87=prep.match 88=tense.futperfect 91=sva.neither 93=tense.cond1 94=art.a_an 96=syn.word 97=vocab.context 98=err.pattern 99=tense.pastperfect""")
TAGS[2021] = tags("""1,30,33=voice.x 2,29=verb.modal 3=qform.x 4,41-43=syn.word 5=prep.fixed 6,23,35,76,87,82=verb.pattern 7=prep.multi 8=vocab.meaning 9=prep.match 10,17-22=pos.word 11=tense.perfcont 12=err.connector 13=err.tense 14=err.position 15=err.modal 16=err.degree
24=sva.each 25,38=prep.place 26=link.connector 27=punct.x 28=tense.future 31,84=sva.simple 32=tense.pastperfect 34=prep.phrasal 36,37,40=err.prep 39=err.pattern 44-47=ant.word 48,49=vocab.context 50=ant.word 51,52=syn.word 53,54,56,61=prep.adj 55=prep.fixed 57-59=prep.verb 60,62=prep.time
63,65,68=art.the 64,67,69,72=art.a_an 66,70,71=art.zero 73=tense.pastperfect 74=tense.presperfect 75=tense.nowprogress 77-81=para.parts 83=sva.and 85=sva.manya 86=sva.aswellas 88=sva.singularform 89=sva.collective 90=sva.few 91=sva.quantity 92=sva.gerund 93-97=comp.q 98-100=analogy.x""")
TAGS[2025] = tags("""1,38=tense.unreal 2,3,5,7,15-17,26,28-30,43,45-47,50,51,58,59=vocab.context 36,34=vocab.context 4=adv.degree 6,48=verb.pattern 8,11,21,40=adv.inversion 9=sva.aswellas 10,27=tense.pastperfect 12,19,41,44,49,56=adv.manner 32,61=adv.degree 13=tense.cond3 14,42,64=prep.verb 18,54,60=prep.phrasal
20=sva.numberof 22,33,52=link.connector 23=tense.presperfect 24=art.the 25=tense.cond1 31,57=art.a_an 35=sva.collective 37=tense.habit 39=sva.neither 53=sva.collective 55=sva.each 62=sva.pair 63=tense.past
65,67,68,69=err.sva 66,70=err.tense 71-84=para.parts 85-90=para.paragraph 91-100=comp.q""")
YEARS = [2015, 2018, 2021, 2025]

V, T, SV, P, AD, AR, VB, LK, ER, SY, AN, CO, RE = ("Vocabulary", "Tenses", "Subject–verb agreement", "Preposition", "Adverb",
    "Articles", "Verb", "Connectors & inversion", "Error spotting", "Synonyms", "Antonyms", "Comprehension", "Sentence rearrangement")
NI = "No improvement"
FILL, WORDS, ERR, PARTS, PARA, COMP = [], [], [], [], [], []
# r = rule code in TAGS (the page prints where it was asked); n = a note instead, when the rule is new or the question is an exact past one
def f(s, r, q, o, e, n=""): FILL.append(dict(s=s, r=r, q=q, o=o, e=e, n=n))

# ---------------------------------------------------------------- vocabulary (15)
f(V, "vocab.context", "When asked about the missing files, the clerk gave an ____ answer and quickly changed the subject.", ["evasive", "honest", "elaborate", "accurate"],
  "Evasive = avoiding a direct answer. The clue is 'quickly changed the subject'. Elaborate = full of detail.")
f(V, "vocab.context", "His ____ explanation left the students more confused than before.", ["vague", "lucid", "precise", "simple"],
  "Vague = not clear. The clue is 'more confused'. Lucid, precise and simple explanations all help people to understand.")
f(V, "vocab.context", "Despite repeated failures, the young scientist remained ____ and finally completed her experiment.", ["resolute", "disheartened", "hesitant", "hopeless"],
  "Resolute = firm and determined. 'Despite' tells you that the failures did not weaken her. The other three show loss of courage.")
f(V, "vocab.context", "The ____ of drinking water forced the villagers to walk five kilometres every day.", ["scarcity", "abundance", "purity", "supply"],
  "Scarcity = shortage. People walk far for water only when there is too little of it nearby. Abundance is the opposite: more than enough.")
f(V, "vocab.context", "The old couple were so ____ that no traveller ever left their house without a meal.", ["hospitable", "hostile", "suspicious", "miserly"],
  "Hospitable = friendly and generous to guests. Hostile = unfriendly. Miserly = unwilling to spend or give.")
f(V, "vocab.context", "The report was so ____ that the officer did not need to ask for any further details.", ["comprehensive", "sketchy", "brief", "incomplete"],
  "Comprehensive = covering everything. A sketchy, brief or incomplete report would make the officer ask for more.")
f(V, "vocab.context", "The two accounts of the accident were so ____ that the police could not decide whom to believe.", ["contradictory", "identical", "similar", "consistent"],
  "Contradictory = saying opposite things. If the two accounts agreed (identical, similar, consistent), there would be no doubt.")
f(V, "vocab.context", "The parents expressed their deep ____ to the doctors who had saved their son's life.", ["gratitude", "resentment", "contempt", "anxiety"],
  "Gratitude = thankfulness. Resentment = anger at unfair treatment. Contempt = no respect at all.")
f(V, "vocab.context", "The evidence against the accused was so ____ that the court set him free.", ["flimsy", "convincing", "solid", "overwhelming"],
  "Flimsy = weak and easy to reject. With convincing, solid or overwhelming (very strong) evidence, the court would have punished him.")
f(V, "vocab.context", "The new manager is so ____ that he never listens to the advice of his juniors.", ["arrogant", "humble", "considerate", "modest"],
  "Arrogant = too proud, thinking oneself better than others. Humble and modest are its opposites. Considerate = careful about others' feelings.")
f(V, "vocab.context", "The bamboo bridge is only a ____ arrangement; a concrete one will be built next year.", ["temporary", "permanent", "lasting", "perfect"],
  "Temporary = for a short time. The clue is that a concrete bridge will replace it next year.")
f(V, "vocab.context", "The new flyover is expected to ____ the traffic problem, which had become unbearable in the city.", ["alleviate", "aggravate", "intensify", "prolong"],
  "Alleviate = make a problem less severe. Aggravate and intensify = make it worse, and aggravate is the trap because it looks similar. Prolong = make it last longer.")
f(V, "vocab.context", "The Collector ____ the villagers that relief would reach them by evening.", ["assured", "ensured", "insured", "secured"],
  "Assure a person = promise, to remove doubt. Ensure a thing = make certain that it happens (no person after it). Insure = cover by insurance.",
  "2021 Q49 (consent / consensus) tested look-alike words in the same way.")
f(V, "vocab.collocation", "The leaders of the two countries will ____ talks in New Delhi next week.", ["hold", "do", "make", "say"],
  "Fixed pair: hold talks, hold a meeting, hold an election. We do not say 'do talks' or 'make talks'.")
f(V, "vocab.form", "The jury praised the young artist for the ____ of her work.", ["originality", "original", "originally", "originate"],
  "After 'the' and before 'of' we need a noun, and originality is the noun. Original is an adjective, originally is an adverb, originate is a verb.")

# ---------------------------------------------------------------- tenses and conditionals (10)
f(T, "tense.pastperfect", "The thieves ____ with the cash before the police arrived.", ["had escaped", "have escaped", "escape", "will escape"],
  "Two past actions: the escape came first, so it takes the past perfect (had + past participle). The later one (arrived) stays in the simple past.")
f(T, "tense.pastperfect", "I recognised him at once because I ____ him before.", ["had met", "have met", "meet", "will meet"],
  "The meeting happened before 'recognised', which is already past, so it goes one step further back: had met.")
f(T, "tense.unreal", "My little sister wishes she ____ fly like a bird.", ["could", "can", "will", "may"],
  "'Wish' takes a past form for something that is not real now: could, not can. In the same way: I wish I knew, I wish I were.")
f(T, "tense.unreal", "He talks as if he ____ the owner of the company, though he is only a clerk.", ["were", "is", "has been", "will be"],
  "'As if' for something untrue takes 'were' with every subject, as in 'if I were you'. He is a clerk, so he is not the owner.")
f(T, "tense.cond3", "If you ____ me about your problem earlier, I would have helped you.", ["had told", "told", "would tell", "have told"],
  "'Would have helped' in one part needs 'had + past participle' in the 'if' part (third conditional). 'Would' never comes in the 'if' part here.")
f(T, "tense.timeclause", "I shall send the file to you as soon as the Secretary ____ it.", ["signs", "will sign", "signed", "would sign"],
  "After when, till, until, before and as soon as, a future action takes the simple present, not 'will'.")
f(T, "tense.presperfect", "The price of onions ____ twice since last month.", ["has risen", "rose", "had risen", "rises"],
  "'Since' plus a starting point, with a result up to now: present perfect. Rise, rose, risen.")
f(T, "tense.perfcont", "My grandmother ____ this medicine for ten years, and she still takes it every night.", ["has been taking", "is taking", "was taking", "takes"],
  "'For ten years' and still going on: present perfect continuous. 'Is taking' cannot show how long.")
f(T, "tense.past", "The Supreme Court ____ its verdict in that case in 2019.", ["delivered", "has delivered", "had delivered", "delivers"],
  "A finished past date (in 2019) takes the simple past. The present perfect never goes with a finished date.")
f(T, "tense.nowprogress", "The Chief Minister ____ the flood-hit villages at the moment.", ["is visiting", "visits", "visited", "was visiting"],
  "'At the moment' = right now, so use the present continuous.")

# ---------------------------------------------------------------- prepositions and phrasal verbs (12)
f(P, "prep.match", "Choose the matching prepositions to complete the phrases:\n(I) Capable ___ hard work\n(II) Addicted ___ drugs\n(III) Familiar ___ the rules\n(IV) Rely ___ his word\n(V) Refrain ___ smoking\nPrepositions: (i) on (ii) of (iii) from (iv) to (v) with",
  ["I-ii, II-iv, III-v, IV-i, V-iii", "I-iv, II-ii, III-v, IV-iii, V-i", "I-ii, II-v, III-iv, IV-i, V-iii", "I-v, II-iv, III-ii, IV-iii, V-i"],
  "Capable of, addicted to, familiar with, rely on, refrain from. Start with the one you are surest of and cut the options.")
f(P, "prep.multi", "He congratulated me ____ my success, but he was jealous ____ my promotion and never spoke ____ it again.",
  ["on, of, about", "for, with, on", "on, with, for", "at, from, about"],
  "Congratulate someone on something, jealous of something, speak about something.")
f(P, "prep.phrasal", "The company ____ his application because he had no experience.", ["turned down", "turned up", "turned into", "turned over"],
  "Turn down = refuse. Turn up = arrive. Turn into = become. Turn over = move to the other side.")
f(P, "prep.phrasal", "Cholera ____ in the area soon after the flood.", ["broke out", "broke down", "broke into", "broke off"],
  "Break out = begin suddenly (disease, fire, war). Break down = stop working. Break into = enter by force. Break off = end suddenly.")
f(P, "prep.phrasal", "The engineers ____ a safety test before the bridge was opened to the public.", ["carried out", "carried on", "carried away", "carried off"],
  "Carry out = do or complete a task. Carry on = continue, and it does not fit a test done once before the opening.")
f(P, "prep.verb", "The rebels finally surrendered ____ the police last night.", ["to", "with", "for", "at"],
  "Surrender to, yield to, concede to, submit to: all take 'to' for the side that wins.")
f(P, "prep.verb", "The new traffic rules have resulted ____ a sharp fall in road accidents.", ["in", "from", "to", "with"],
  "Result in = cause. Result from = be caused by. The rules caused the fall, so 'in'.")
f(P, "prep.adj", "Odisha is rich ____ minerals such as iron ore and bauxite.", ["in", "of", "by", "from"],
  "Rich in, poor in, deficient in: all three take 'in'.")
f(P, "err.prep", "My grandfather prefers reading the newspaper ____ watching television.", ["to", "than", "from", "for"],
  "Prefer one thing to another, never 'than'. Senior, junior, superior and inferior take 'to' in the same way.", "2021 Q36 (senior to me) tested the same trap: 'to', not 'than'.")
f(P, "prep.place", "The train passed ____ a long tunnel before it reached the station.", ["through", "across", "along", "over"],
  "Through = in at one end and out at the other. Across = from one side to the other of something open, like a road or a river.")
f(P, "prep.time", "He waited at the station ____ midnight, but nobody came.", ["until", "by", "since", "in"],
  "Until = up to that point, for an action that goes on (waiting). By midnight = not later than midnight, for an action that is done once.")
f(P, "prep.fixed", "The scheme was started with a view ____ helping small farmers.", ["to", "for", "of", "in"],
  "Fixed phrase: with a view to + -ing = with the aim of.")

# ---------------------------------------------------------------- subject-verb agreement (8)
f(SV, "sva.aswellas", "The teacher rather than the students ____ to be congratulated.", ["is", "are", "were", "have"],
  "With rather than, as well as, along with and together with, the verb follows the first subject: the teacher is.", "This is an exact past question (2015 Q34). 2021 Q86 and 2025 Q9 tested the same rule.")
f(SV, "sva.neither", "None of us ____ to change the schedule unless some of you ____ it inconvenient for some reason.", ["wants, find", "want, finds", "wanted, find", "want, found"],
  "In formal English 'none of us' takes a singular verb (wants), and 'some of you' is plural (find).", "This is an exact past question (2018 Q91). 2018 Q52 and 2025 Q39 and Q65 are the same family.")
f(SV, "sva.neither", "Not only the children but also their mother ____ ill since Monday.", ["has been", "have been", "were", "are"],
  "With not only … but also, neither … nor and either … or, the verb follows the nearer subject: their mother has been.", "The nearer-subject rule was asked in 2025 Q65 (neither … nor). 'Not only … but also' is the likely next form.")
f(SV, "sva.numberof", "The number of women in the police force ____ still very small.", ["is", "are", "were", "have"],
  "'The number of' is one figure, so it is singular. 'A number of' = many, so it is plural.")
f(SV, "sva.quantity", "More than half of the students ____ absent yesterday because of the rain.", ["were", "was", "is", "has been"],
  "With half, most, some or a fraction, look at the noun after 'of'. Students is plural, so 'were'. Half of the milk was …")
f(SV, "sva.each", "Every one of these old letters ____ a story of its own.", ["tells", "tell", "are telling", "have told"],
  "Every one of, each of and one of take a singular verb, although the noun after 'of' is plural.")
f(SV, "sva.singularform", "Twenty years ____ a long time to wait for justice.", ["is", "are", "were", "have been"],
  "A length of time, a distance or a sum of money is taken as one amount, so it is singular.", "2021 Q88 (measles is) tested the same idea: plural in look, singular in number. Time, distance and money are the likely next form.")
f(SV, "sva.collective", "The use of mobile phones ____ been banned in the examination hall.", ["has", "have", "are", "were"],
  "Find the real subject: 'the use', singular. 'Phones' only stands near the verb to mislead you.")

# ---------------------------------------------------------------- adverbs and degree (6)
f(AD, "adv.inversion", "Scarcely had the doctor left the ward ____ the patient fainted again.", ["when", "than", "then", "that"],
  "Scarcely … when, hardly … when, but no sooner … than.")
f(AD, "adv.inversion", "Never before ____ our district seen such heavy rain in December.", ["has", "have", "did", "is"],
  "When never, seldom, hardly or little opens the sentence, the helping verb comes before the subject. 'Seen' needs has or have, and 'our district' is singular.")
f(AD, "adv.manner", "The auditor checked the accounts ____ and found a small mistake.", ["carefully", "careful", "careless", "care"],
  "An adverb tells how he checked. Careful and careless are adjectives, and care is a noun.")
f(AD, "adv.manner", "These mangoes taste so ____ that I have bought two more kilos.", ["sweet", "sweetly", "sweetness", "sweeten"],
  "After taste, smell, look, feel, sound and seem, use an adjective, because it describes the mangoes and not the action.")
f(AD, "adv.degree", "Of the two brothers, Rohan is the ____.", ["taller", "tallest", "tall", "most tall"],
  "For two people or things use the comparative: the taller of the two. The superlative is for three or more.")
f(AD, "adv.hardly", "He has worked ____ all his life, so he deserves this award.", ["hard", "hardly", "harden", "hardness"],
  "Hard is both adjective and adverb: work hard. Hardly = almost not, which gives the opposite meaning.")

# ---------------------------------------------------------------- articles and determiners (6)
f(AR, "art.a_an", "Only ____ cynic would argue with ____ statement that most people learn their native language with ____ fair degree of success.",
  ["a, the, a", "the, the, a", "a, the, the", "the, a, a"],
  "A cynic = any cynic. The statement = the one explained by 'that …'. A fair degree = fixed phrase.", "This is an exact past question (2018 Q94).")
f(AR, "art.a_an", "My cousin is ____ M.Sc. student at Utkal University.", ["an", "a", "the", "no article"],
  "Go by the sound, not the letter. M is said as 'em', which starts with a vowel sound. In the same way: an MLA, an MP, an SI, but a UPSC officer.")
f(AR, "art.a_an", "The Collector made ____ useful suggestion at the meeting.", ["a", "an", "the", "no article"],
  "Useful starts with a 'yoo' sound, which is a consonant sound: a useful suggestion, a university, a European.")
f(AR, "art.the", "She is ____ only doctor in the whole village.", ["the", "an", "a", "no article"],
  "When 'only' means there is just one, use 'the': the only doctor, the first, the last, the best. 'An' is the trap, because 'only' starts with a vowel sound.")
f(AR, "art.zero", "The cashier was sent to ____ prison for stealing government money.", ["no article", "a", "an", "the"],
  "Prison, hospital, school, college, court and bed take no article when used for their main purpose. He went there as a prisoner. A visitor goes to the prison.")
f(AR, "art.det", "There is only ____ milk left in the jug, so please buy a packet.", ["a little", "a few", "few", "many"],
  "Milk is uncountable, so 'a little'. Few, a few and many go with things you can count.")

# ---------------------------------------------------------------- verb forms (4)
f(VB, "verb.pattern", "The teacher did not let us ____ our phones in the class.", ["use", "to use", "using", "used"],
  "Let and make + person + base form, without 'to'. Allow takes 'to': did not allow us to use.", "Asked as 2018 Q53 (let their students leave) and 2015 Q5 (made him go).")
f(VB, "verb.pattern", "She is not used to ____ in such a cold place.", ["living", "live", "lived", "have lived"],
  "Be used to = be accustomed to, and it takes -ing. Do not mix it with 'used to live' (a past habit).")
f(VB, "verb.modal", "The sky is perfectly clear today, so you ____ carry an umbrella.", ["needn't", "mustn't", "can't", "couldn't"],
  "Needn't = it is not necessary. Mustn't = it is forbidden, and nobody forbids an umbrella.", "2015 Q2 asked about 'need' as a modal; 2021 Q2 (mustn't walk on grass) and Q29 (shouldn't go out without an umbrella) are the same family.")
f(VB, "voice.x", "The stolen jewellery ____ by the police yesterday.", ["was recovered", "has been recovered", "recovered", "is recovered"],
  "The jewellery did not act; the police did, so the verb is passive. 'Yesterday' needs the simple past: was recovered.")

# ---------------------------------------------------------------- linking words (3)
f(LK, "link.connector", "____ his old age, the farmer still works in the field all day.", ["Despite", "Although", "Because", "However"],
  "Despite is followed by a noun (his old age). Although is followed by a clause: although he is old.")
f(LK, "link.connector", "The main road was under water. ____, all the schools were closed for two days.", ["Consequently", "However", "Moreover", "Otherwise"],
  "Consequently = as a result. However shows a contrast, moreover adds a point, and otherwise means 'if not'.")
f(LK, "link.connector", "You cannot enter the examination hall ____ you show your admit card.", ["unless", "if", "because", "whereas"],
  "Unless = if … not: you cannot enter if you do not show your card.")

# ================================================================ synonyms and antonyms (6)
def w(s, r, q, o, e, n=""): WORDS.append(dict(s=s, r=r, q=q, o=o, e=e, n=n))
w(SY, "syn.word", "What is the synonym of REMORSE?", ["Regret", "Pride", "Anger", "Relief"],
  "Remorse = deep regret for something wrong that you did.", "Remorse was the answer to 2025 Q45. A word the examiner likes can return as a direct question.")
w(SY, "syn.word", "The minister's visit has been (deferred) till next month. The word in bracket means:", ["Postponed", "Cancelled", "Confirmed", "Shortened"],
  "Defer = move to a later time. Cancelled is the trap: the visit will still take place, only later.")
w(SY, "syn.word", "Find the two words that are most nearly the same or opposite in meaning:\n(I) Lethargy (II) Courage (III) Sluggishness (IV) Honesty", ["(I)–(III)", "(II)–(IV)", "(I)–(II)", "(III)–(IV)"],
  "Lethargy = sluggishness: lack of energy. Courage and honesty are both good qualities, but they do not mean the same.")
w(AN, "ant.word", "Choose the word most opposite in meaning to DISCORD:", ["Harmony", "Conflict", "Noise", "Anger"],
  "Discord = disagreement, lack of peace between people. Harmony is its opposite. Conflict is a synonym.")
w(AN, "ant.word", "Choose the word most opposite in meaning to MEDIOCRE:", ["Outstanding", "Ordinary", "Average", "Medium"],
  "Mediocre = only average, not very good. Outstanding = much better than others.", "Mediocre was the answer to 2025 Q46. A word the examiner likes can return as a direct question.")
w(AN, "ant.word", "Choose the word most opposite in meaning to APATHY:", ["Enthusiasm", "Indifference", "Laziness", "Sorrow"],
  "Apathy = lack of interest or concern. It was in the 2018 passage and in the options of 2025 Q45. Indifference is its synonym.")

# ================================================================ error spotting (6) and improvement (2)
def seg(r, q, o, a, e, n=""): ERR.append(dict(s=ER, r=r, q="Identify the incorrect segment in the sentence:\n" + q, o=o, e=e, n=n, a=a))
seg("err.sva", "He told [me] that there [was] many reasons [for] his [sudden] decision.", ["me", "was", "for", "sudden"], 1,
    "In 'there is / there are' the real subject comes after the verb. 'Many reasons' is plural, so 'there were'.")
seg("err.tense", "You [will] certainly [get] a good rank [in] the examination if you [will work] hard.", ["will", "get", "in", "will work"], 3,
    "In a first conditional, 'will' stays in the main part only: if you work hard, you will get a good rank.")
seg("err.tense", "Yesterday the Chief Minister [has inaugurated] the new hospital [in the presence of] [a large] crowd [in] Sambalpur.", ["has inaugurated", "in the presence of", "a large", "in"], 0,
    "'Yesterday' is a finished time, so the simple past: inaugurated.")
seg("err.prep", "The officer called [his staff] on Monday [and] [discussed about] the plan [in detail].", ["his staff", "and", "discussed about", "in detail"], 2,
    "Discuss takes no preposition: discuss the plan. The same goes for enter, reach, resemble, marry and order.")
seg("err.sva", "[Neither] of the two roads [leading] to the village [are] safe for heavy vehicles [during] the rains.", ["Neither", "leading", "are", "during"], 2,
    "'Neither of' takes a singular verb: neither of the two roads is safe. 'Roads' only stands in between.")
seg("err.inversion", "No sooner [did] the bell [ring] [when] the children [ran] out of the class.", ["did", "ring", "when", "ran"], 2,
    "No sooner … than. 'When' goes with hardly and scarcely.")
def imp(r, q, o, e, n=""): ERR.append(dict(s=ER, r=r, q="Choose how the part in brackets can be improved:\n" + q, o=o, e=e, n=n))
imp("err.connector", "He is (too weak that he cannot) walk without help.", ["so weak that he cannot", "very weak that he cannot", "so weak that he can", NI],
    "So … that he cannot, or too … to: too weak to walk. The two patterns must not be mixed.")
imp("err.degree", "Rohan is (taller than any boy) in his class.", ["taller than any other boy", "tallest than any other boy", "more taller than any boy", NI],
    "Rohan is one of the boys in his class, so 'any other' keeps him from being compared with himself.")

# ================================================================ rearrangement (8 parts + 4 paragraphs)
# c = the correct sequence; d = order in which the parts are printed as P, Q, R, S (index into c); x = three wrong sequences
def part(c, d, x, e): PARTS.append(dict(c=c, d=d, w=x, e=e, r="para.parts", n=""))
part(["the old bridge", "was repaired", "at the request", "of the villagers"], [2, 0, 3, 1], ["0213", "0321", "2103"],
     "'At the request' must be followed by 'of the villagers', which tells whose request it was.")
part(["hardly anyone", "in the audience", "understood the point", "that the speaker made"], [2, 3, 0, 1], ["2013", "0321", "1320"],
     "'In the audience' tells who, and 'that the speaker made' must stand next to 'the point'.")
part(["she has been working", "in this bank", "since she completed", "her studies"], [3, 0, 2, 1], ["2013", "0321", "3012"],
     "'Completed' needs an object, so 'her studies' must come right after it.")
part(["the villagers", "were forced to leave", "their homes", "because of the flood"], [2, 1, 3, 0], ["2103", "0321", "3102"],
     "Who? What happened? What did they leave? Why? Homes cannot be forced to leave the villagers.")
part(["I was surprised", "to find the door open", "when I returned", "from the market"], [3, 2, 0, 1], ["0321", "1302", "2103"],
     "Surprised to find something. 'Returned' must be followed by 'from the market'.")
part(["the new law", "not only protects tenants", "but also gives", "house owners certain rights"], [2, 3, 1, 0], ["0231", "2013", "3120"],
     "'Not only' comes before 'but also', and each is followed by a verb: protects, gives.")
part(["the Supreme Court", "directed the States", "to provide clean toilets", "in all government schools"], [1, 2, 0, 3], ["0231", "1302", "2103"],
     "Direct someone to do something. 'In all government schools' tells where the toilets should be.")
part(["the Indian Railways,", "which runs thousands of trains a day,", "is one of the largest", "railway networks in the world"], [3, 0, 1, 2], ["0231", "1023", "2301"],
     "'Which runs …' must stand right after the Railways, and 'one of the largest' needs a plural noun: networks. This is the 2021 style.")
def para(c, d, x, e): PARA.append(dict(c=c, d=d, w=x, e=e, r="para.paragraph", n=""))
para(["Many villages in the district had no regular supply of electricity.", "Last year, the government set up small solar plants in these villages.",
      "As a result, children can now study after sunset.", "Shopkeepers, too, keep their shops open till late in the evening."],
     [2, 0, 3, 1], ["0213", "1023", "3012"],
     "Problem, action, result, second result. 'These villages' points back to the first sentence, and 'too' adds to the children's gain.")
para(["Farmers in this region depend on groundwater to irrigate their fields.", "Every year, they dig deeper wells to draw more of it.",
      "As a result, the water table has fallen sharply.", "To reverse this trend, the government is encouraging them to store rainwater."],
     [3, 1, 0, 2], ["0213", "1203", "2301"],
     "'They' and 'it' need the first sentence before them. The fall is the result of the digging, and 'this trend' points to the fall.")
para(["Online shopping has become popular even in small towns.", "Buyers can compare prices and order goods from home.",
      "However, many of them complain of damaged or fake products.", "To protect such buyers, the government has made the rules stricter."],
     [1, 3, 2, 0], ["0213", "2013", "1320"],
     "'Many of them' means the buyers, 'However' brings the problem, and 'such buyers' are those who complained.")
para(["Bees move from flower to flower in search of nectar.", "While doing so, they carry pollen from one plant to another.",
      "This process, called pollination, helps plants to produce fruits and seeds.", "Without it, many of our food crops would fail."],
     [0, 3, 1, 2], ["0213", "2301", "1203"],
     "'Doing so' = moving from flower to flower. 'This process' = carrying pollen. 'It' = pollination.")

# ================================================================ comprehension (2 x 5)
P1 = ("Social media has changed the way people receive news. Earlier, readers waited for the morning newspaper; today, reports, pictures and videos reach their phones within "
      "minutes of an event. This speed has clear advantages. Warnings about storms and floods spread quickly, and ordinary citizens can report problems that large newspapers "
      "overlook. However, the same speed makes it easy for false stories to travel. A rumour is often shared thousands of times before anyone checks whether it is true, and a "
      "later correction rarely reaches the same audience. Some platforms also show users only the opinions they already agree with, which narrows their understanding of an issue. "
      "Overall, social media is a powerful source of information, but its users must learn to verify what they read before they pass it on.")
P2 = ("The Bhitarkanika mangroves in Odisha's Kendrapara district show how nature and people depend on each other. These forests stand in salt water near the place where the "
      "Brahmani and Baitarani rivers meet the sea. Their thick, tangled roots hold the soil together and weaken the force of storm waves, so the villages behind them suffer less "
      "damage during cyclones. The mangroves also shelter young fish, on which local families depend for their living. In 1975, when fewer than a hundred saltwater crocodiles were "
      "left here, the State began a programme to save them; the count of 2026 was above 1,800. However, this success has created a new problem. Crocodiles now stray into village "
      "creeks and ponds and sometimes attack people and cattle. Conservationists therefore argue that the forest can be saved only if the villagers living beside it are made "
      "partners in its protection.")
def c(p, q, o, e): COMP.append(dict(s=CO, r="comp.q", q=q, o=o, e=e, p=p, n=""))
c(P1, "Which advantage of social media is mentioned in the passage?",
  ["Warnings about storms and floods spread quickly.", "News reports are always checked before they are shared.", "Newspapers can now be printed at a lower cost.", "Readers get the opinions of every side on an issue."],
  "Stated in the fourth sentence. The passage says that rumours are shared before anyone checks them and that some platforms show only one side, so two of the other options are false. It says nothing about printing costs.")
c(P1, "Why does a correction often fail to undo the harm done by a rumour?",
  ["It rarely reaches the same audience.", "It is usually false as well.", "It is written by ordinary citizens.", "It is published only in newspapers."],
  "The passage: 'a later correction rarely reaches the same audience'.")
c(P1, "How do some platforms limit their users' understanding of an issue?",
  ["By showing only opinions the users already agree with", "By charging money for news reports", "By removing pictures and videos", "By delaying the news of an event"],
  "The passage says such platforms show 'only the opinions they already agree with, which narrows their understanding'.")
c(P1, "Which of the following is opposite in meaning to the word 'overlook' as used in the passage?",
  ["Notice", "Ignore", "Neglect", "Forget"],
  "Overlook = fail to notice. The opposite is notice. Ignore and neglect are near synonyms. 2021 Q94 asked an opposite from the passage in the same way.")
c(P1, "Which of the following would be the most appropriate title for the passage?",
  ["Social Media and News: Benefits and Dangers", "The Death of the Morning Newspaper", "How to Report a Flood", "Why Social Media Must Be Banned"],
  "A title must cover the whole passage: the advantages and the dangers. The others take one small point, or say something the writer never says.")
c(P2, "How do the mangroves protect the villages behind them during cyclones?",
  ["Their roots weaken the force of storm waves.", "Their leaves stop the rain.", "They turn salt water into fresh water.", "They change the course of the rivers."],
  "The passage: their roots 'hold the soil together and weaken the force of storm waves'.")
c(P2, "According to the passage, which of the following statements is NOT true?",
  ["The number of crocodiles has fallen since 1975.", "Young fish find shelter in the mangroves.", "Crocodiles sometimes enter village ponds.", "The forests stand in salt water."],
  "The number rose from fewer than a hundred in 1975 to above 1,800 in 2026. The other three are stated in the passage.")
c(P2, "What new problem has the success of the crocodile programme created?",
  ["Crocodiles attack people and cattle in the villages.", "Crocodiles have eaten all the young fish.", "Fishing families have left the district.", "The mangrove roots have become weak."],
  "The passage: crocodiles 'stray into village creeks and ponds and sometimes attack people and cattle'.")
c(P2, "The word 'stray', as used in the passage, means:",
  ["wander", "hide", "breed", "gather"],
  "Stray = move away from the proper place, wander. The crocodiles leave the forest and enter creeks and ponds near the villages.")
c(P2, "According to conservationists, the forest can be saved only if:",
  ["the villagers are made partners in its protection", "the villagers are moved to another district", "fishing is stopped completely", "the crocodiles are sent to other States"],
  "This is the last sentence of the passage.")

FILL_DIR = "Fill in the blank"
PLAIN = ("vocab.context", "syn.word", "ant.word", "para.parts", "para.paragraph", "comp.q")   # whole question types: a list of numbers would say nothing
def asked(r):
    """Where the rule was asked: newest paper first, three question numbers per year."""
    out = []
    for y in reversed(YEARS):
        n = [i for i in sorted(TAGS[y]) if TAGS[y][i] == r]
        if n: out.append("%d %s%s" % (y, ", ".join("Q%d" % i for i in n[:3]), " and %d more" % (len(n) - 3) if len(n) > 3 else ""))
    return "; ".join(out)

def build():
    R = random.Random(271226)
    N = len(FILL); order = FILL[:]
    # order of the blanks: mixed like the 2025 booklet, never two neighbours with the same topic
    R.shuffle(order)
    while True:
        bad = [i for i in range(1, N) if order[i]["s"] == order[i-1]["s"]]
        if not bad and order[0]["r"] != "prep.match": break
        i = R.choice(bad or [0]); j = R.randrange(N); order[i], order[j] = order[j], order[i]
    rows = [dict(x, d=FILL_DIR) for x in order] + [dict(x, d="Word meaning") for x in WORDS]
    rows += [dict(x, d="Incorrect segment" if "a" in x else "Improve the sentence") for x in ERR]
    for blk, name, head in ((PARTS, "Sentence parts", "Rearrange the four parts marked P, Q, R and S to make a correct sentence:"),
                            (PARA, "Paragraph", "Rearrange the sentences marked P, Q, R and S to make a meaningful paragraph:")):
        for x in blk:
            assert sorted(x["d"]) == [0, 1, 2, 3] and len({"0123", *x["w"]}) == 4 and all(sorted(s) == list("0123") for s in x["w"]), x
            let = {idx: "PQRS"[k] for k, idx in enumerate(x["d"])}
            code = lambda seq: "".join(let[int(i)] for i in seq)
            q = head + "".join("\n(%s) %s" % ("PQRS"[k], x["c"][i]) for k, i in enumerate(x["d"]))
            full = " ".join(x["c"]); full = full[0].upper() + full[1:] + ("." if name == "Sentence parts" else "")
            rows.append(dict(s=RE, r=x["r"], n="", d=name, q=q, o=[code("0123")] + [code(i) for i in x["w"]], e="%s: %s %s" % (code("0123"), full, x["e"]),
                             wr=[" ".join(x["c"][int(i)] for i in s) for s in x["w"]]))
    rows += [dict(x, d="Comprehension") for x in COMP]
    assert len(rows) == 100, len(rows)
    ART = ["a", "an", "the", "no article"]
    def pinned(x):                                     # options that keep a printed order
        if "a" in x: return x["o"]
        if sorted(t.lower() for t in x["o"]) == sorted(ART): return sorted(x["o"], key=lambda t: ART.index(t.lower()))
    fixed = {i: pinned(x).index(x["o"][0]) if "a" not in x else x["a"] for i, x in enumerate(rows) if pinned(x)}
    free = [i for i in range(100) if i not in fixed]; have = Counter(fixed.values())
    pool = [k for k in range(4) for _ in range(25 - have[k])]
    while True:
        R.shuffle(pool); key = {**fixed, **dict(zip(free, pool))}; ks = [key[i] for i in range(100)]
        if any(ks[i] == 3 for i in free if NI in rows[i]["o"]): continue
        if any(len(set(ks[i:i+4])) == 1 for i in range(97)): continue
        break
    out = []
    for i, x in enumerate(rows):
        o = pinned(x)
        if not o:
            o = x["o"][1:]; R.shuffle(o)
            if NI in o: o.remove(NI); o.append(NI)
            o.insert(ks[i], x["o"][0])
        why = x["n"] or ("" if x["r"] in PLAIN else "Same family in past papers: %s." % asked(x["r"]))
        y = dict(s=x["s"], d=x["d"], q=x["q"], o=list(o), a=ks[i], e=(x["e"] + " " + why).strip())
        assert "a" in x or y["o"][y["a"]] == x["o"][0]
        if x.get("p"): y["p"] = x["p"]
        out.append(y)
    return out, rows

def analyse():
    F = {y: Counter(v.split(".")[0] for v in TAGS[y].values()) for y in YEARS}
    INS = "vocab prep tense para comp sva err adv art verb ant syn link".split()
    fams = sorted({x for y in YEARS for x in F[y]}, key=lambda x: (x not in INS, -sum(F[y][x] for y in YEARS)))
    tot = {x: sum(a * F[y][x] for a, y in zip((1, 1, 2, 2.5), YEARS)) for x in INS}; S = sum(tot.values())
    print("family       2015 2018 2021 2025  forecast"); [print("%-12s" % x, *("%4d" % F[y][x] for y in YEARS), "  %5.1f" % (100 * tot[x] / S) if x in INS else "   not in syllabus") for x in fams]
    miss = lambda p, y: sum(abs(p.get(x, 0) - F[y][x]) for x in fams) / 2
    for k in (1, 2, 3):
        p = {x: sum(F[y][x] for y in YEARS[:k]) for x in INS}; s = sum(p.values())
        print(YEARS[k], "misplaced per 100: copy last paper %.0f, average inside syllabus %.0f" % (miss(F[YEARS[k-1]], YEARS[k]), miss({x: 100 * v / s for x, v in p.items()}, YEARS[k])))
    seen = set()
    for y in YEARS:
        if seen: print(y, "used a rule asked before:", sum(r in seen for r in TAGS[y].values()))
        seen |= set(TAGS[y].values())

def page(Q):
    src = open("english/mocks/mock-16.html", encoding="utf-8").read()     # same test engine as the other mocks
    def sub(pat, rep):
        nonlocal src
        src, k = re.subn(pat, lambda m: rep, src, flags=re.S); assert k, pat
    sub(r"var Q = \[.*?\];\n", "var Q = " + json.dumps(Q, ensure_ascii=False).replace("</", "<\\/") + ";\n")
    sub("aso-english-mock-2027-16", "aso-english-mock-2027-17"); sub("MOCK 16", "MOCK 17"); sub("Mock 16", "Mock 17"); sub("built 24 Dec 2026", "built 27 Dec 2026")
    sub(r'<p class="tag">100 questions.*?</p>', '<p class="tag">100 questions, chosen only by<br><b>how likely they are to come</b>.</p>')
    sub(r'<p class="lead dropcap">.*?</p>', '<p class="lead dropcap">All 400 English questions of 2015, 2018, 2021 and 2025 were sorted by the exact rule they test. OPSC changes the shape of the paper every time, '
        'but the rules stay: by our sorting, about 84 of every 100 questions in the last two papers tested a rule that an older paper had already asked. This mock is built on those rules.</p>')
    sub(r'<p class="lead" style="margin-top:14px">.*?</p>', '<p class="lead" style="margin-top:14px">The number of questions per topic is the average of all four papers, with more weight on 2021 and 2025, kept to the official syllabus list (the one voice question counts under Verb). '
        'Three questions are exact past ones. For most grammar questions, the explanation shows where the same family was asked before.</p>')
    bp = [("Fill in the blanks", 64), ("Synonyms and antonyms", 6), ("Error spotting and improvement", 8), ("Rearrange sentence parts", 8), ("Rearrange a paragraph", 4), ("Comprehension, two passages", 10)]
    sub(r'<ol class="bp">.*?</ol>', '<ol class="bp">' + "".join('<li><span class="n">%02d</span><span>%s</span><span class="dots"></span><span class="c"></span></li>' % (n, t) for t, n in bp) + "</ol>")
    sub(r'<p class="src" style="margin-top:14px">The 60 blanks.*?</p>', '<p class="src" style="margin-top:14px">The 64 blanks: vocabulary 15, prepositions 12, tenses 10, agreement 8, adverbs and degree 6, articles 6, verb forms 4, linking words 3.</p>')
    sub('"Preposition", "Adverb", "Articles", "Verb"', '"Preposition", "Adverb", "Connectors & inversion", "Articles", "Verb"')   # result table rows
    open("english/mocks/mock-17.html", "w", encoding="utf-8").write(src)

if __name__ == "__main__":
    if "--analyse" in sys.argv: analyse(); sys.exit()
    Q, rows = build()
    if "--dump" in sys.argv: print(json.dumps(dict(Q=Q, rows=rows), ensure_ascii=False)); sys.exit()
    page(Q); print(Counter(q["s"] for q in Q), Counter("ABCD"[q["a"]] for q in Q))
