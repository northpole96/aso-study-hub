# Weak Spots 50 (31 Dec 2026). Built from the 10 questions lost in English Mock 17 and the slips in the drills after it.
# Written by hand, no draw.py plan. Vocabulary by clue 15, preposition 17, articles 8, tenses 5, word pairs 5.
# The 10 lost questions come back reworded ("Redo" in the explanation); the rest are same-rule twins.
# Line format: stem | right | wrong | wrong | wrong | why   ("//" = new line). A pair line ends with the key letter.
# Build: python3 .claude/skills/aso-mock/scripts/build.py src/tools/eng_weakspots17_questions.py
META = dict(
    paper="english",
    title="ASO Weak Spots 50",
    hub_title="Weak Spots 50 · traps from Mock 17",
    masthead="Weak Spots 50",
    heading="Paper III (a) · English · Weak spots from Mock 17",
    tagline="50 questions on the <b>five traps</b><br>that cost marks in Mock 17.",
    key="aso-english-weak-spots-17",
    code="WS17",
    link_title="Weak Spots 50 · traps from Mock 17 · 50",
    out="english/practice/weak-spots-50.html",
    minutes=30,
    seed=171231,
    order="mixed",
    group="Topic sets",
    date="31 Dec 2026",
    intro=[
        "Mock 17 lost ten questions, and they fall into a few traps: missing the clue in the sentence, choosing the wrong one of two "
        "prepositions, the sound rule for a and an, and will after words such as when and until. All ten come back here in new words, with twins of the same rule.",
        "For vocabulary, find the clue and decide whether the blank is good or bad before you read the options. "
        "For prepositions, look at the subject and at what comes after the blank.",
    ],
    bpnote={"Vocabulary": "find the clue first", "Preposition": "one word, two prepositions", "Articles": "sound, only, fixed phrases",
            "Tenses": "when, until, as soon as", "Synonyms": "same or opposite pair"},
    weights_note="The share of each topic follows the marks lost in English Mock 17, not the weight of the topic in the exam. No past question is copied.",
    footer="OPSC ASO 2027 · Weak Spots 50 · built 31 Dec 2026 from the wrong answers in English Mock 17.",
)
S = {}
S["Vocabulary"] = """
The climber failed to reach the summit three times, yet she stayed ____ and succeeded on the fourth attempt.|determined|discouraged|careless|doubtful|Redo. "Yet" and "succeeded" show that the failures did not stop her, so the blank is a good quality.
The rescued fishermen could not find words to express their ____ to the coast guard.|gratitude|grievance|hostility|indifference|Redo. They were rescued, so the feeling is thanks. A grievance is a complaint.
The two witnesses gave such ____ statements that the court could not rely on either of them.|conflicting|consistent|matching|convincing|Redo. The court could rely on neither, so the statements did not agree. Conflicting is close to contradictory.
The officer was quite ____ to the suffering of the flood victims and did not visit the camp even once.|indifferent|sensitive|sympathetic|attentive|Indifferent means not caring. The clue is that he never visited.
Though his companions left the movement one by one, the old leader remained ____ in his support for it.|steadfast|wavering|lukewarm|indifferent|"Though" sets up a contrast: others left, he stayed firm. Indifferent would mean he did not care.
His explanation was so ____ that nobody in the room could understand what he meant.|obscure|lucid|simple|precise|Nobody understood, so it was unclear. Lucid is the opposite: very clear.
The auditor was so ____ that not even a missing comma in the accounts escaped her notice.|meticulous|negligent|hasty|casual|Noticing a missing comma shows great care. Meticulous means very careful about details.
Far from being ____, the minister listened patiently to every villager's complaint.|arrogant|humble|courteous|considerate|"Far from being" turns the meaning round. He behaved well, so the blank must be a bad quality.
The repair was only ____, and the road broke up again after the first rain.|temporary|permanent|lasting|thorough|The road broke up again, so the repair lasted a short time.
Unlike his extravagant brother, Ramesh is ____ and saves half of his salary.|thrifty|wasteful|lavish|careless|"Unlike" asks for the opposite of extravagant. Thrifty means careful with money.
The evidence was so ____ that the court had no choice but to convict him.|conclusive|flimsy|doubtful|scanty|"No choice" means the proof settled the matter. Flimsy and scanty mean weak and too little.
The drought made food ____, and prices rose sharply within a month.|scarce|abundant|plentiful|cheap|A drought cuts supply, and prices rise when food is hard to get.
The Secretary was ____ to approve the plan because its cost worried him, and he kept the file pending for weeks.|reluctant|eager|willing|keen|Worry and delay both point to unwillingness.
Nobody could ____ the expert's claim, because every fact in it was supported by records.|refute|support|confirm|accept|Refute means to prove wrong. "Nobody could" with strong records needs the negative verb.
Hardly a ____ man, he gave away most of his wealth to schools and hospitals.|selfish|generous|kind|charitable|"Hardly" means "not really". He gave his wealth away, so he was not selfish.
"""
S["Preposition"] = """
The staff worked ____ ten at night to finish the census forms, and then went home.|until|since|for|in|Redo. Ten is the point where the work ended, so until. Since marks a starting point.
It has been raining heavily ____ Monday morning.|since|for|from|until|"Has been raining" with a starting point takes since.
The bridge has been closed to traffic ____ three months.|for|since|from|until|Three months is a length of time, so for. Since needs a starting point.
Please submit the report ____ Friday; no report will be accepted after that day.|by|until|since|within|By marks a deadline for a single action. Until is for something that goes on up to that point.
Careless driving often results ____ serious accidents.|in|from|to|by|Redo. The effect comes after the blank, so result in.
The explosion in the factory resulted ____ a faulty valve.|from|in|to|for|The cause comes after the blank, so result from.
The new Collector is already familiar ____ the problems of the district.|with|to|about|for|A person who knows something is familiar with it.
This tune is familiar ____ almost everyone in the village.|to|with|by|of|The tune is the thing known, so it is familiar to people.
On the question of transfers, the two officers never agreed ____ each other.|with|to|for|by|Agree with a person, but agree to a proposal.
The Board has agreed ____ our proposal for a new hostel.|to|for|by|of|Agree to a proposal means to accept it.
The new rules differ ____ the old ones in two respects.|from|with|to|of|Differ from means to be unlike. Differ with a person means to disagree.
The principal entrusted the office keys ____ the head clerk.|to|with|for|by|Entrust a thing to a person. Here the thing comes first.
The Chief Secretary entrusted her ____ the task of preparing the draft.|with|to|for|by|Entrust a person with a task. Here the person comes first.
The old farmer refused to part ____ his land at any price.|with|from|of|to|Part with a thing means to give it up. Part from a person means to leave them.
The poet compared the child's smile ____ the morning sun.|to|by|for|from|Compare to means to say that one thing is like another of a different kind.
Choose the matching prepositions:// (I) Incapable ___ telling a lie// (II) Accustomed ___ hard work// (III) Acquainted ___ the facts// (IV) Depend ___ his support// (V) Abstain ___ alcohol//Prepositions: (i) on (ii) from (iii) with (iv) to (v) of|I-v, II-iv, III-iii, IV-i, V-ii|I-v, II-iii, III-iv, IV-i, V-ii|I-iv, II-v, III-iii, IV-i, V-ii|I-v, II-iv, III-i, IV-iii, V-ii|Redo. Incapable of, accustomed to, acquainted with, depend on, abstain from. Fix the surest pair first, then remove options.
Choose the matching prepositions:// (I) Addicted ___ gambling// (II) Refrain ___ shouting// (III) Rely ___ a friend// (IV) Fond ___ sweets// (V) Comply ___ the order//Prepositions: (i) with (ii) of (iii) to (iv) from (v) on|I-iii, II-iv, III-v, IV-ii, V-i|I-i, II-iv, III-v, IV-ii, V-iii|I-iii, II-ii, III-v, IV-iv, V-i|I-iii, II-iv, III-i, IV-ii, V-v|Addicted to, refrain from, rely on, fond of, comply with. "Addicted with" is the trap.
"""
S["Articles"] = """
He was ____ only member who voted against the bill.|the|a|an|no article|Redo. "Only" pointing to one particular person takes the.
Rohan has no brothers or sisters; he is ____ only child.|an|the|a|no article|"An only child" is a fixed phrase for a child without brothers or sisters.
What ____ useful suggestion you have given!|a|an|the|no article|Redo. Useful starts with a "yoo" sound, so a. A single countable noun after "What" needs a or an.
She is ____ MLA, and her husband is ____ university professor.|an, a|a, an|an, an|a, a|Go by sound: "em-el-ay" starts with a vowel sound, "yoo-niversity" does not.
He is ____ European by birth and ____ heir to a large estate.|a, an|an, a|an, an|a, a|European starts with a "yoo" sound. The h in heir is silent.
The children usually go to ____ bed at nine.|no article|a|an|the|Go to bed, meaning to sleep, takes no article.
____ blind and ____ deaf are given extra time in the examination.|The, the|A, a|The, a|A, the|The + adjective means the whole group: the blind, the deaf.
He works in ____ one-room office and earns ____ hourly wage.|a, an|an, a|an, an|a, a|One starts with a "w" sound. The h in hourly is silent.
"""
S["Tenses"] = """
I will inform you as soon as the results ____.|are declared|will be declared|were declared|would be declared|Redo. After "as soon as", the present tense is used for the future.
Unless the rain ____ soon, the crops will be ruined.|comes|will come|came|would come|Unless means "if not". The if-part takes the present, and will stays in the main part.
Everything will be ready by the time the Governor ____ tomorrow.|arrives|will arrive|arrived|would arrive|"By the time" works like when and until: present tense for the future.
Do not leave the room before the invigilator ____ your answer sheet.|collects|will collect|collected|would collect|After "before", the present tense is used for the future.
I wonder when she ____ us the money next month.|will return|returned|had returned|has returned|Here "when" starts an indirect question (I wonder when...), not a time clause, so will is right.
"""
PAIRS = """
(I) Sluggish (II) Bold (III) Truthful (IV) Energetic|(I)–(II)|(II)–(III)|(I)–(IV)|(III)–(IV)|C|Redo. Sluggish (slow, without energy) and energetic are opposites. Lethargy is the noun for the same slow state.
(I) Diligent (II) Greedy (III) Hardworking (IV) Weary|(I)–(III)|(I)–(II)|(II)–(IV)|(III)–(IV)|A|Diligent and hardworking mean the same.
(I) Ancient (II) Barren (III) Noisy (IV) Fertile|(I)–(II)|(II)–(IV)|(I)–(III)|(III)–(IV)|B|Barren land grows nothing; fertile land grows crops well. They are opposites.
(I) Humble (II) Vivid (III) Brief (IV) Concise|(I)–(II)|(II)–(III)|(I)–(IV)|(III)–(IV)|D|Brief and concise both mean short in words.
(I) Hostile (II) Friendly (III) Punctual (IV) Fragile|(II)–(III)|(I)–(II)|(I)–(IV)|(III)–(IV)|B|Hostile and friendly are opposites.
"""
Q = []
for lab in S:
    for ln in S[lab].strip().split("\n"):
        q, a, b, c, d, why = ln.split("|")
        Q.append(dict(s=lab, q=q.replace("// ", "\n").replace("//", "\n"), o=[a, b, c, d], e=why, k="match" if "matching" in q else "one"))
for ln in PAIRS.strip().split("\n"):
    q, a, b, c, d, key, why = ln.split("|")
    Q.append(dict(s="Synonyms", q="Find the two words that are most nearly the same or opposite in meaning:\n" + q, o=[a, b, c, d], a="ABCD".index(key), e=why))
