# Voice + Agreement 50 (25 Dec 2026). User: "list 50 question with moderate to difficult that combines both the things active
# passive verb detection as well as sva", "do not make anything obvious like one singular and 3 plural verb", then "make it a
# 50 question english mock". So every question offers two singular and two plural verbs, and two active and two passive ones:
# has / have / was / were (or is / are / has / have). Neither number nor voice alone gives the answer.
# Written by hand, no draw.py plan. The order is the order the user first saw in the chat; Q2 and Q39 were reworded
# because Mocks 02, 03 and 10 had almost the same sentences.
# Build: python3 .claude/skills/aso-mock/scripts/build.py src/tools/eng_voice_agreement1_questions.py

META = dict(
    paper="english",
    title="ASO Voice + Agreement 50",
    hub_title="Voice + Agreement 50 · has, have, was, were",
    masthead="Voice + Agreement",
    heading="Paper III (a) · English · Active or passive, singular or plural",
    tagline="50 blanks that test <b>two things at once</b>:<br>active or passive, and singular or plural.",
    key="aso-english-voice-agreement-1",
    code="VSV1",
    link_title="Voice + Agreement · has, have, was, were · 50",
    out="english/practice/voice-agreement-50.html",
    minutes=30,
    seed=20261225,
    order="given",
    date="25 Dec 2026",
    topic="sva",
    intro=[
        "Every blank here asks two questions. First, does the subject do the work (active: has, have) or receive it (passive: is, "
        "are, was, were)? Second, is the subject singular or plural? Each question gives two singular and two plural verbs, so "
        "number alone or voice alone will never give you the answer.",
        "The quick check: ask who did the verb. If the subject did it, choose has or have. If someone else did it, choose is, are, "
        "was or were. Two exceptions: before “been” use has or have, and before a verb ending in -ing use is, are, was or were.",
    ],
    weights_note="All 50 questions are new and written for this set. Each explanation gives the voice first and then the number.",
    footer="OPSC ASO 2027 · Voice + Agreement 50 · built 25 Dec 2026. All questions are new, written for the agreement topic of the official syllabus.",
)

SV = "Subject–verb agreement"
PAST = ["has", "have", "was", "were"]
PRES = ["is", "are", "has", "have"]
Q = []
def add(right, q, voice, number, opts=PAST):
    """right = the answer; voice and number = the two halves of the explanation."""
    o = [right] + [x for x in opts if x != right]
    Q.append(dict(s=SV, q=q, o=o, e="Voice: %s Number: %s" % (voice, number)))

add("was", "The quality of the mangoes sent by the traders ____ praised by every buyer.",
    "the quality did not praise anyone. The buyers praised it, so this is passive.",
    "the subject is “quality”, not “mangoes” or “traders”, so it is singular.")
add("has", "The inspector, together with two constables, ____ searched the warehouse.",
    "the inspector did the searching, and the object “the warehouse” follows. Active.",
    "“together with” does not add to the subject. The subject is “the inspector”, singular.")
add("have", "He is one of those officers who ____ never taken a bribe.",
    "the officers do the taking, and the object “a bribe” follows. Active.",
    "“who” stands for “those officers”, so the verb is plural.")
add("were", "Under the old bridge ____ discovered several ancient idols.",
    "the idols did not discover anything. They were found by someone, so this is passive.",
    "the sentence is turned round. The subject is “several ancient idols”, not “bridge”, so it is plural.")
add("has", "The number of accidents on these roads ____ fallen sharply.",
    "“fall” never takes an object, so it has no passive. Use has or have.",
    "“the number of” means one figure, so it is singular. (“A number of” means many and is plural.)")
add("have", "Neither the minister nor his secretaries ____ replied to the letter.",
    "they would do the replying themselves. Active.",
    "with “neither ... nor”, the verb follows the nearer noun. That is “secretaries”, plural.")
add("was", "Two-thirds of the work ____ completed ahead of schedule.",
    "work cannot complete itself. Someone completed it, so this is passive.",
    "a fraction follows the noun after “of”. “Work” cannot be counted, so it is singular.")
add("were", "The scissors you borrowed ____ found under the sofa.",
    "the scissors did not find anything. Someone found them. Passive.",
    "“scissors” alone is always plural.")
add("have", "It is I who ____ made this mistake.",
    "I did the making, and the object “this mistake” follows. Active.",
    "“who” stands for “I”, and we say “I have”. So the answer is have, even for one person.")
add("has", "The scenery of these hills ____ attracted painters for centuries.",
    "the scenery does the attracting, and the object “painters” follows. Active.",
    "“scenery” cannot be counted and is always singular. “Hills” is not the subject.")
add("was", "Not only the students but also the principal ____ invited to the function.",
    "they received the invitation. Passive.",
    "with “not only ... but also”, the verb follows the nearer noun. That is “the principal”, singular.")
add("have", "Ten years ____ passed since we last met.",
    "“pass” (time going by) has no object here and no passive. Active.",
    "the years went by one after another, so it is plural. It is singular only when seen as one block: “Ten years is a long time.”")
add("has", "The poet and philosopher ____ been honoured by the state.",
    "the meaning is passive, but “been” comes after the blank, so only has or have can fit.",
    "there is one “the”, so one person is both poet and philosopher. Singular.")
add("were", "The students each ____ given a separate question paper.",
    "the students received the papers. “Give” has two objects, so an object can follow even in the passive.",
    "when “each” comes after a plural subject, the verb stays plural. (“Each of the students was” is singular.)")
add("has", "Something terrible ____ happened to the passengers of the missing boats.",
    "“happen” never takes an object, so it has no passive. Use has or have.",
    "“something” is singular. “Passengers” and “boats” are not the subject.")
add("was", "Fifty thousand rupees ____ stolen from the cashier's drawer.",
    "the money did not steal. Someone stole it. Passive.",
    "a sum of money is taken as one amount, so it is singular.")
add("have", "The wages of the labourers ____ risen this year.",
    "“rise” never takes an object, so it has no passive. Use has or have.",
    "“wages” (pay) is plural.")
add("are", "Two-thirds of the villages ____ supplied with drinking water by the new scheme.",
    "the villages receive the water. The scheme supplies it, so this is passive.",
    "a fraction follows the noun after “of”. “Villages” can be counted and is plural.", PRES)
add("was", "Each of the proposals submitted by the engineers ____ rejected by the board.",
    "the board did the rejecting. The proposals received it. Passive.",
    "“each of” is always singular, whatever plural noun follows.")
add("has", "The ship, with all its passengers, ____ vanished without a trace.",
    "“vanish” never takes an object, so it has no passive. Use has or have.",
    "“with all its passengers” does not add to the subject. The subject is “the ship”, singular.")
add("have", "The team ____ taken their seats in the bus.",
    "the team did the taking, and the object “their seats” follows. Active.",
    "“their” shows that the players are seen one by one, so “team” is plural here. With “its”, it would be singular.")
add("were", "A number of trees ____ uprooted by the cyclone.",
    "the cyclone did the uprooting. Passive.",
    "“a number of” means many, so it is plural.")
add("was", "The captain, and not the other players, ____ blamed for the defeat.",
    "the captain received the blame. Passive.",
    "“and not the other players” is left out of the subject. The verb follows “the captain”, singular.")
add("has", "This is the only one of his novels that ____ won a prize.",
    "the novel did the winning, and the object “a prize” follows. Active.",
    "with “the only one of”, “that” stands for the single novel, so it is singular. (“One of the novels that” takes a plural verb.)")
add("have", "Most of the letters sent last month ____ not reached their owners.",
    "the letters do the reaching, and the object “their owners” follows. Active.",
    "“most of” follows the noun after it. “Letters” is plural. The word “sent” only describes the letters.")
add("was", "More than one candidate ____ disqualified for copying.",
    "someone else disqualified them. Passive.",
    "“more than one” + a singular noun takes a singular verb, although the meaning is plural.")
add("are", "The poor of this district ____ given free rice every month.",
    "the poor receive the rice. An object can follow “given” even in the passive.",
    "“the poor” means poor people, so it is plural.", PRES)
add("has", "The news of the two accidents ____ shaken the whole village.",
    "the news did the shaking, and the object “the whole village” follows. Active.",
    "“news” ends in -s but is singular. “Accidents” is not the subject.")
add("have", "The cattle ____ strayed into the paddy fields.",
    "“stray” takes no object, so it has no passive. Use has or have.",
    "“cattle” has no -s but is always plural.")
add("was", "Neither the members nor the chairman ____ informed of the decision.",
    "they would receive the information. Passive.",
    "with “neither ... nor”, the verb follows the nearer noun. That is “the chairman”, singular.")
add("were", "The criteria fixed by the board ____ criticised by the candidates.",
    "the candidates did the criticising. Passive.",
    "“criteria” is the plural of “criterion”.")
add("has", "The furniture ordered for the new offices ____ arrived.",
    "“arrive” never takes an object, so it has no passive. Use has or have.",
    "“furniture” cannot be counted and is always singular.")
add("have", "More candidates than one ____ lodged complaints against the examiner.",
    "the candidates did the lodging, and the object “complaints” follows. Active.",
    "here the subject is “more candidates”, so it is plural. Compare “more than one candidate has”.")
add("was", "A pair of scissors ____ found in the tailor's bag.",
    "someone found it. Passive.",
    "the subject is “a pair”, so it is singular. “Scissors” alone would be plural.")
add("have", "Either the driver or the passengers ____ given the police a wrong address.",
    "they gave the address to the police. The subject is the giver, so this is active. Compare “was given”, where the subject receives.",
    "with “either ... or”, the verb follows the nearer noun. That is “the passengers”, plural.")
add("was", "That the accounts were false ____ proved by the auditor.",
    "the auditor did the proving. Passive.",
    "the subject is the whole clause “that the accounts were false”. A clause is one idea, so it is singular.")
add("are", "The new machines ____ being tested by the engineers.",
    "the engineers do the testing, so this is passive. “Being” comes after is or are, never after has or have.",
    "“machines” is plural.", PRES)
add("has", "The cost of repairs to the roads and bridges ____ exceeded the estimate.",
    "the cost did the exceeding, and the object “the estimate” follows. Active.",
    "the subject is “the cost”, singular. “Repairs”, “roads” and “bridges” are not the subject.")
add("have", "The singer and the dancer ____ been chosen for the state award.",
    "the meaning is passive, but “been” comes after the blank, so only has or have can fit.",
    "“the” comes twice, so there are two people. Plural.")
add("was", "No clerk and no officer ____ promoted during the strike.",
    "a clerk does not promote himself. Passive.",
    "two singular nouns joined by “and”, each with “no” before it, take a singular verb.")
add("were", "The gentry of the town ____ invited to the dinner.",
    "they received the invitation. Passive.",
    "“gentry” (people of high social class) has no -s but is plural.")
add("has", "Physics ____ always fascinated my younger sisters.",
    "physics does the fascinating, and the object “my younger sisters” follows. Active.",
    "“physics” is the name of one subject. It ends in -s but is singular.")
add("have", "There ____ arisen several doubts about the evidence.",
    "“arise” never takes an object, so it has no passive. Use has or have.",
    "after “there”, the verb follows the real subject, “several doubts”, plural.")
add("was", "One of the bridges built during the British period ____ washed away by the flood.",
    "the flood did the washing away. Passive.",
    "“one of” + a plural noun takes a singular verb, because the subject is “one”.")
add("Were", "____ any of the stolen jewels recovered by the police?",
    "the police did the recovering. Passive.",
    "in a question the verb comes first. The subject is “any of the stolen jewels”, plural.", ["Has", "Have", "Was", "Were"])
add("has", "The minister's speech, as well as his remarks to reporters, ____ angered the farmers.",
    "the speech did the angering, and the object “the farmers” follows. Active.",
    "“as well as” does not add to the subject. The subject is “speech”, singular.")
add("have", "The majority of the voters ____ rejected the proposal.",
    "the voters did the rejecting, and the object “the proposal” follows. Active.",
    "“the majority of” + a plural noun takes a plural verb.")
add("was", "Most of the furniture in the offices ____ damaged by the rain.",
    "the rain did the damage. Passive.",
    "“most of” follows the noun after it. “Furniture” cannot be counted, so it is singular.")
add("have", "A number of old customs ____ disappeared from our villages.",
    "“disappear” never takes an object, so it has no passive. Use has or have.",
    "“a number of” means many, so it is plural.")
add("is", "The equipment used by the doctors ____ being sterilised.",
    "someone cleans the equipment, so this is passive. “Being” comes after is or are, never after has or have.",
    "“equipment” cannot be counted and is always singular. “Doctors” is not the subject.", PRES)
