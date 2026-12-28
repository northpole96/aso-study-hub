# Wish + Had 50 (28 Dec 2026). User: "make a english mock 50 questions that should reinforce wish+had and its suurounding
# questions", then "not just wish simillar other type also". So: the whole unreal-past group plus the real past perfect.
# Written by hand, no draw.py plan. Composition (50): wish 11, if only 4, as if / as though 5, high time 4, would rather /
# had better 5, if-sentences 9, Had / Were / Should in front + but for 5, real past perfect 5, should have / need not have 2.
# Almost every blank offers both the past simple and had + V3, so the time clue decides. Some answers do not step back at all.
# Exact past questions: 2015 Q6, Q11, Q12 and 2025 Q38.
# Left out on purpose: 2015 Q14 (If only I (know) what she wanted!), because "had known" also fits; 2015 Q10, same reason.
# The file is written family by family; order() mixes it so that no two neighbours are from one family.
# Build: python3 .claude/skills/aso-mock/scripts/build.py src/tools/eng_wish_had1_questions.py
import random

META = dict(
    paper="english",
    title="ASO Wish + Had 50",
    hub_title="Wish + Had 50 · wish, if only, as if, high time, if",
    masthead="Wish + Had",
    heading="Paper III (a) · English · Wish and its family",
    tagline="50 questions on <b>one idea</b>:<br>when a thing is not real, the verb steps back.",
    key="aso-english-wish-had-1",
    code="WSH1",
    link_title="Wish + Had · wish, as if, high time, if · 50",
    out="english/practice/wish-had-50.html",
    minutes=30,
    seed=20261228,
    order="given",
    date="28 Dec 2026",
    topic="ten",
    intro=[
        "Wish, if only, as if, high time, would rather and the if-sentences look like many rules, but they share one idea. When "
        "something is not real, the verb steps one place back. Not real now: use the past simple (I wish I knew). Not real in "
        "the past: use had + the third form (I wish I had known).",
        "So look for the time clue first: now, today, every day, or yesterday, last month, when I was young. Do not mark “had” "
        "by habit. Some questions here are about real things, and there the verb does not step back at all. Each explanation "
        "gives the clue first and then the rule.",
    ],
    bpnote={"Tenses": "wish, if only, as if, high time, if, had",
            "Verb": "would rather, had better, should have",
            "Error spotting": "the same rules, in four parts"},
    weights_note="These rules came in all four papers: 2015 (Q6, Q10, Q11, Q12, Q14, Q15, Q45), 2018 (Q36, Q54, Q74, Q93, Q99), 2021 (Q11, Q13, Q73) "
                 "and 2025 (Q1, Q13, Q25, Q27, Q38, Q66). Four questions here are exact past questions; 46 are new.",
    footer="OPSC ASO 2027 · Wish + Had 50 · built 28 Dec 2026 for the tenses, verb and error correction topics of the official syllabus.",
)

T, VB, ER = "Tenses", "Verb", "Error spotting"
NI = "No improvement"
RAW = []
def add(fam, s, q, o, e, **x):
    d = dict(fam=fam, s=s, q=q, o=o, e=e); d.update(x); RAW.append(d)
def seg(fam, parts, a, e):
    add(fam, ER, "Identify the incorrect segment:\n" + " ".join("[%s]" % p for p in parts), parts, e, a=a)
def imp(fam, s, q, o, e, a):
    add(fam, s, "Choose how the part in brackets can be improved:\n" + q, o + [NI], e, a=a)
BR = "Choose the right form of the verb in brackets:\n"

# ------------------------------------------------------------------ 1. wish (11)
add("wish", T, "My flat is on the fifth floor and the building has no lift. I wish I ____ on the ground floor.",
    ["lived", "had lived", "live", "have lived"],
    "Clue: “is” and “has no lift” speak of now. A wish about now takes the past simple: I wish I lived. The past form does not "
    "mean past time; it only shows that the thing is not real. Asked: 2018 Q54 (Mahesh wishes that he lived with his parents).")
add("wish", T, "The train was full, and we had to stand all the way to Puri. I wish we ____ our seats in advance.",
    ["had booked", "booked", "have booked", "would book"],
    "Clue: “was full” and “had to stand” show that the journey is over. A wish about a finished past takes had + third form: "
    "I wish we had booked. Asked: 2018 Q74 (I wish I had taken an umbrella).")
add("wish", T, "It is very hot in the reading room today. The students wish the fans ____ working.",
    ["were", "are", "had been", "will be"],
    "Clue: “is” and “today” mean now. A wish about now steps back one place: are becomes were. “Had been” would be right only "
    "for a past day: Yesterday it was hot; they wish the fans had been working.")
add("wish", T, "My only pen stopped working in the middle of yesterday's paper. I wish I ____ a second pen with me.",
    ["had had", "had", "have had", "would have"],
    "Clue: “yesterday's paper” is over, so we need had + third form. The third form of have is had, so it becomes had had. "
    "“I wish I had a second pen” is a wish about now. In 2025 Q1 “had had” was not among the options, so “had” was the best "
    "choice there. When both are printed, check the time.")
add("wish", T, "When the results came out, Rakesh wished he ____ his answer sheet once more before handing it in.",
    ["had checked", "checked", "has checked", "would check"],
    "Clue: the checking should have been done before the results came. The wish looks back, so had + third form: wished he had "
    "checked. “Wished” itself does not decide the form. Ask only whether the wish looks back or not.")
add("wish", T, BR + "Nobody at the village fair understood English, and the foreign tourist wished she (speak) Odia.",
    ["spoke", "had spoken", "speaks", "has spoken"],
    "Clue: she needed Odia at that same moment, not earlier. After “wished”, a wish about the same time takes the past simple: "
    "wished she spoke. Use had + third form only when the wish looks back to an earlier time.")
add("wish", T, "Our neighbour plays loud music every night. I wish he ____ the volume down.",
    ["would turn", "will turn", "turns", "had turned"],
    "Clue: “every night” is a habit that annoys us now, and we want another person to change it. That is wish + would. “Will” "
    "never follows wish.")
add("wish", T, "I wish I ____ come to your sister's wedding last week, but I was on duty in Koraput.",
    ["could have", "could", "can", "would"],
    "Clue: “last week” is past. Wish + could speaks of now or the future (I wish I could come tomorrow). For the past it becomes "
    "could have + third form: I wish I could have come.")
add("wish", T, "We ____ that you will be able to stay with us during the Raja festival.",
    ["hope", "wish", "want", "like"],
    "Clue: “will be able to” is a real, possible future. Hope takes will. Wish never takes will, because it speaks of things that "
    "are not real. Want and like do not take a that-clause (we want you to stay).")
seg("wish", ["Looking back now,", "most of the old players", "wish they would have trained", "much harder in their youth."], 2,
    "It should be “wish they had trained”. The clue is “in their youth”, a finished past. “Would have” never follows wish. It "
    "belongs to the result part of an if-sentence: If they had trained, they would have won.")
add("wish", T, "“I wish I had taken the morning train,” said Meera. What does Meera mean?",
    ["She did not take the morning train, and she is sorry about it.",
     "She took the morning train, and she is happy about it.",
     "She wants to take the morning train tomorrow.",
     "She used to take the morning train every day."],
    "Wish + had + third form always says the opposite of what happened. “I wish I had taken” means “I did not take it, and I am "
    "sorry”. In the same way, “I wish I had not gone” means “I went, and I am sorry”.")

# ------------------------------------------------------------------ 2. if only (4)
add("only", T, "Every morning I walk two kilometres to catch the city bus. If only it ____ near my house!",
    ["stopped", "had stopped", "stops", "has stopped"],
    "Clue: “every morning I walk” is about now. “If only” is a stronger “I wish” and follows the same rule: past simple for now. "
    "Asked: 2015 Q14 (If only I knew what she wanted!).")
add("only", T, "If only the driver ____ the red signal, four lives would have been saved that night.",
    ["had noticed", "noticed", "would notice", "has noticed"],
    "Clue: “that night” and “would have been saved” show a finished past. If only + had + third form: If only the driver had "
    "noticed.")
add("only", T, "The guard at the secretariat gate will let you in ____ you show him your identity card.",
    ["only if", "if only", "as if", "even though"],
    "“Only if” gives a condition: this is the one way to get in. “If only” makes a wish (If only I had my card!). The clue is "
    "“will let you in”, a real result, so this is a condition and not a wish.")
seg("only", ["If only", "I did not lend him", "my notebook", "just before last month's test!"], 1,
    "It should be “I had not lent him”. The clue is “last month's test”, which is over. If only + past simple would speak of now.")

# ------------------------------------------------------------------ 3. as if / as though (5)
add("asif", T, BR + "She ran as if she (have) wings.",
    ["had", "has", "was having", "is having"],
    "Nobody has wings, so this is not real. The wings and the running belong to the same time, so the past simple is enough: as if "
    "she had wings. Here “had” means owned. It is not the helping verb of had + third form.", src="2015 Q11")
add("asif", T, "His face is pale and his hands are shaking. He looks as if he ____ a ghost.",
    ["had seen", "saw", "sees", "would see"],
    "He looks like this now, but the seeing came before. When the unreal thing is earlier than the main verb, as if takes had + "
    "third form: as if he had seen. Same time: as if he were a ghost.")
imp("asif", T, "The river has already touched the danger mark. It looks as if the village (is going to) be flooded tonight.",
    ["was going to", "had been going to", "would have"],
    "No improvement. “As if” does not always step back. The high river makes the flood a real chance, so the normal present "
    "is right. Step back only when the thing is not true: He talks as if he were a king.", a=3)
add("asif", T, "The new manager is only thirty, but his juniors treat him as though he ____ a very old man.",
    ["were", "is", "has been", "had been"],
    "Clue: “is only thirty” shows that he is not old. Not real now, so step back once: is becomes were. As though and as if follow "
    "the same rule, and were is used with he, she and it.")
add("asif", T, "We had a bitter quarrel on Sunday, but on Monday he greeted me as though nothing ____ between us.",
    ["had happened", "happened", "has happened", "would happen"],
    "The greeting was on Monday and the quarrel was on Sunday, so the unreal thing is earlier than the main verb. Use had + third "
    "form: as though nothing had happened.")

# ------------------------------------------------------------------ 4. it is (high) time (4)
add("time", T, BR + "It's time the government (revisit) the issue in the larger interests of the people.",
    ["revisited", "revisits", "revisit", "had revisited"],
    "It is time + subject + past simple. It means the work should be done now and is already late. Use the past simple only, never "
    "had + third form. “It is high time” and “it is about time” follow the same rule.", src="2015 Q6")
add("time", T, "It is time for the children ____ to bed, because they have school tomorrow.",
    ["to go", "went", "going", "had gone"],
    "Look at the word after “time”. It is time + for + person takes to + verb: time for the children to go. Without “for” it takes "
    "the past simple: It is time the children went to bed.")
seg("time", ["The two brothers", "have quarrelled for ten years,", "and it is high time", "they settle the matter."], 3,
    "It should be “they settled the matter”. High time + subject takes the past simple, though the meaning is now.")
add("time", T, "The examination is only three weeks away. It is about time you ____ your revision seriously.",
    ["took", "take", "will take", "had taken"],
    "“It is about time” is the same as “it is high time”: the past simple follows, though the meaning is now. “Take” is the trap, "
    "because the sentence feels like the present. “Had taken” is never used after “it is time”.")

# ------------------------------------------------------------------ 5. would rather / had better (5)
imp("rather", VB, "Please do not telephone me at the office. I would rather you (will send) me a message.",
    ["sent", "send", "had sent"],
    "Would rather + another person takes the past simple for now or the future: I would rather you sent. “Had sent” would be about "
    "something already over.", a=0)
add("rather", VB, "The proud old man would rather ____ hungry than ask his sons for money.",
    ["go", "to go", "going", "went"],
    "The old man speaks of his own action, and no second person comes after “rather”. So use the plain verb without to: would rather "
    "go … than ask. The second verb (ask) is plain too. Asked: 2018 Q36.")
add("rather", VB, "You told everyone my secret at the party last night. I would rather you ____ it to yourself.",
    ["had kept", "kept", "keep", "would keep"],
    "Clue: “told” and “last night” show that it is over. Would rather + another person + had + third form gives a regret about the "
    "past. It means the same as “I wish you had kept it to yourself”.")
add("rather", VB, "Choose the correct sentence:",
    ["You had better not drive in this thick fog.", "You had better not to drive in this thick fog.",
     "You had not better drive in this thick fog.", "You have better not drive in this thick fog."],
    "Had better + plain verb, with no to. “Not” comes after “better”: had better not drive. It is always had, never have, though "
    "the advice is for now.")
add("rather", VB, "Most passengers would prefer ____ by train rather than drive on that broken road.",
    ["to travel", "travel", "travelled", "had travelled"],
    "Would prefer takes to + verb: would prefer to travel. Would rather takes the plain verb: would rather travel. The two mean the "
    "same, but the patterns are different.")

# ------------------------------------------------------------------ 6. if-sentences (9)
add("if", T, BR + "If they (report) in time, they would have succeeded.",
    ["had reported", "reported", "would report", "report"],
    "Clue: “would have succeeded”. Would have + third form in the result needs had + third form in the if part. They did not report "
    "in time, and it is too late now.", src="2015 Q12")
add("if", T, "If I ____ you, I would have seized that opportunity immediately.",
    ["were", "am", "was", "have been"],
    "“If I were you” is a fixed phrase, and it stays the same even when the result part is about the past. “Was” is the trap: after "
    "an unreal if, use were with every person.", src="2025 Q38")
add("if", T, "The shopkeeper will change the shirt if you ____ him the bill.",
    ["show", "will show", "showed", "had shown"],
    "Clue: “will change” is a real result. A real condition takes the present simple, and will never comes in the if part. Nothing is "
    "unreal here, so the verb does not step back. Asked: 2025 Q25.")
add("if", T, "If our village had a good hospital, people ____ to travel to Cuttack for every small illness.",
    ["would not need", "would not have needed", "will not need", "do not need"],
    "Look closely at “had”. No third form follows it, so it is the past simple of have (owned) and the sentence is about now. Past "
    "simple goes with would + verb. “Would not have needed” goes with “had had a good hospital”.")
add("if", T, "If my grandfather had not sold that land in 1990, we ____ a rich family today.",
    ["would be", "would have been", "will be", "had been"],
    "The two parts have two different times. The selling was in 1990 (had not sold), but the result is “today”, so it takes would + "
    "verb: we would be. This is a mixed if-sentence, and “today” is the clue.")
add("if", T, "She is careless by nature. If she ____ a careful person, she would not have signed that paper without reading it.",
    ["were", "is", "has been", "would be"],
    "Her nature is a fact of now, so its unreal form is were: If she were a careful person. Only the signing is in the past, so the "
    "result part has would not have signed. This is the other kind of mixed if-sentence.")
add("if", T, "Suppose you ____ a bag full of money on the road, what would you do?",
    ["found", "find", "had found", "will find"],
    "Suppose works like if. The clue is “would you do”: would + verb goes with the past simple. If the result were “what will you "
    "do”, the answer would be find. Never write “suppose if” together (2015 Q45).")
add("if", T, "The bank will not release the loan unless he ____ all the original papers.",
    ["submits", "does not submit", "will submit", "submitted"],
    "Unless already means “if not”, so a second “not” is wrong. Like if, it takes the present simple for the future, so “will "
    "submit” is wrong too.")
seg("if", ["If you would have told me", "about the bus strike,", "I would have cancelled", "my journey."], 0,
    "It should be “If you had told me”. “Would have” belongs only to the result part. The if part takes had + third form. In 2025 "
    "Q66 the error was in the other half: “I will have bought” in place of “would have bought”.")

# ------------------------------------------------------------------ 7. had / were / should in front, but for (5)
add("inv", T, "____ the pilot not kept calm, the aeroplane would have crashed into the hill.",
    ["Had", "If", "Were", "Should"],
    "“Kept” is a third form and the result has “would have crashed”, so the helper is had. When if is dropped, had comes to the "
    "front: Had the pilot not kept = If the pilot had not kept. Asked: 2025 Q13 (Had she known).")
add("inv", T, "Were I the headmaster of this school, I ____ a library period to every class.",
    ["would give", "will give", "would have given", "gave"],
    "Were I = If I were. It is unreal now, so the result takes would + verb. “Would have given” goes with “Had I been the "
    "headmaster”.")
add("inv", T, "____ you lose your admit card before the examination, report to the centre superintendent at once.",
    ["Should", "Had", "Were", "Would"],
    "Should you lose = If you should lose, that is, if by chance you lose. It is a real future chance, so an order (report) follows. "
    "After had we need a third form (Had you lost), and after were we need to (Were you to lose).")
add("inv", T, "But for his wife's savings, the tailor ____ his shop during the lockdown of 2020.",
    ["would have lost", "would lose", "had lost", "will have lost"],
    "But for = if there had not been. The lockdown of 2020 is past, so the result takes would have + third form. He did not lose the "
    "shop, so “had lost” would give the wrong fact.")
add("inv", T, "____ for his helmet, the young rider would have died on the spot.",
    ["Had it not been", "Had not it been", "If it has not been", "Unless it had not been"],
    "Had it not been for = If it had not been for = But for. Only “had” moves to the front, and “not” stays after the subject: Had it "
    "not been. “Unless … not” is a double negative.")

# ------------------------------------------------------------------ 8. real past perfect (5)
add("real", T, "We missed the first goal, because the hockey match ____ when we reached the stadium.",
    ["had begun", "began", "has begun", "begins"],
    "Clue: they missed the first goal, so the match began before they reached. The earlier of two past actions takes had + third "
    "form. This “had” is about a real past, not a wish. Asked: 2018 Q99 (the ceremony had already begun).")
imp("real", T, "It was the first time that the old farmer (has seen) an aeroplane from so close.",
    ["had seen", "saw", "was seeing"],
    "It is the first time + has seen; it was the first time + had seen. The clue is “was”: when is becomes was, has becomes had.", a=0)
add("real", T, "I ____ to finish the work by Sunday, but guests arrived and I could not.",
    ["had hoped", "have hoped", "hope", "was hoped"],
    "Had hoped (also had planned, had wanted, had intended) shows a hope that did not come true. The clue is “could not”.")
add("real", T, "Last night he locked the front door, switched off the lights and ____ straight to bed.",
    ["went", "had gone", "has gone", "was going"],
    "The actions are told in the order in which they happened, so all of them take the past simple. Use had only when you go back to "
    "an earlier action: He went to bed after he had locked the door.")
add("real", T, "Priya ____ in the queue for almost two hours when the clerk closed the counter.",
    ["had been standing", "has been standing", "is standing", "would be standing"],
    "Clue: “for almost two hours” before another past action (closed). An action that was still going on up to a past point takes had "
    "been + -ing. “Has been standing” is for an action going on up to now. Asked as a rule: 2021 Q11.")

# ------------------------------------------------------------------ 9. should have / need not have (2)
add("modal", VB, "The last date is over. You ____ the form last week, but you kept putting it off.",
    ["should have filled in", "should fill in", "must have filled in", "had filled in"],
    "Should have + third form blames someone for a thing not done: you did not fill it in. It means the same as “I wish you had filled "
    "in the form last week”. “Must have filled in” is a guess that you did it.")
add("modal", VB, "The meeting had already been cancelled, so you ____ all the way from Rourkela.",
    ["need not have come", "need not come", "must not have come", "could not have come"],
    "You came, but it was not necessary: need not have + third form. “Need not come” is about now or the future: The meeting is "
    "cancelled, so you need not come.")


def order(rows, seed):
    """Mix the families, so that no two neighbours are from one family."""
    rng = random.Random(seed)
    for _ in range(5000):
        pool = rows[:]; rng.shuffle(pool); out = []
        while pool:
            left = {}
            for r in pool: left[r["fam"]] = left.get(r["fam"], 0) + 1
            c = [r for r in pool if not out or r["fam"] != out[-1]["fam"]]
            if not c: break
            top = max(left[r["fam"]] for r in c)
            c = [r for r in c if left[r["fam"]] >= top - 2]
            r = rng.choice(c); pool.remove(r); out.append(r)
        if not pool and out[0]["q"].startswith("My flat"): return out
    raise SystemExit("no order found")

Q = order(RAW, META["seed"])
