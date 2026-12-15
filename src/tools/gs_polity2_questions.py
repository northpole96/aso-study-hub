# GS Polity Mock 02: 30 questions on syllabus topic (d) Constitution (15 Dec 2026), first given as a quiz in the chat.
# Not a random draw: one question for every S and A family of the polity map (amendments 3; Preamble, Fundamental Rights and
# President 2 each), plus Emergency and the Supreme Court's strength. Order as written.
# First option is right unless a is given.

S12 = ["Only 1", "Only 2", "Both 1 and 2", "Neither 1 nor 2"]
S3 = ["Only 1 and 2", "Only 2 and 3", "Only 1 and 3", "1, 2 and 3"]

META = dict(
    paper="ga",
    title="ASO GS Polity Mock 02",
    hub_title="Polity 30 · GS Mock 02",
    link_title="Polity 30 mock",
    masthead="GS Polity 02",
    heading="General Studies Paper I · Polity Mock 02",
    tagline="30 questions on<br><b>the Constitution</b><br>from the likeliest topics.",
    key="aso-gs-polity-2",
    code="POL4",
    out="ga/mocks/polity-2.html",
    minutes=27,
    seed=20261215,
    order="given",
    topic="pol",
    date="15 Dec 2026",
    draw="Not drawn at random: every top family of the polity map once, the strongest ones two or three times.",
    intro=[
        "This is a 30-question mock on syllabus topic (d), the Indian Constitution. It covers every main polity topic of the 2018, 2021 and 2025 papers at least once. Amendments come three times, and the Preamble, the Fundamental Rights and the President twice each, because the examiner returns to them most. The Emergency and the strength of the Supreme Court have not been asked yet, but they are in the syllabus.",
        "Each question takes a topic the examiner has already used and asks it from a new side. Two questions are tied to the news of 2026. Every explanation says why the answer is right and which past question it grew from.",
    ],
    weights_note="One question for every main polity topic of the 2018, 2021 and 2025 papers, with more for the topics asked most often. The answer key is ours; OPSC has not published one.",
)

Q = []
def add(s, q, o, e, k="one", n=False, c=False, a=None, **x):
    d = dict(s=s, q=q, o=o, e=e, k=k, n=n, c=c, a=a); d.update(x); Q.append(d)

# 1
add("Polity", "Which one of the following shows the correct order of the words in the Preamble?",
    ["Sovereign, Socialist, Secular, Democratic, Republic", "Sovereign, Secular, Socialist, Democratic, Republic", "Sovereign, Democratic, Socialist, Secular, Republic", "Socialist, Sovereign, Secular, Democratic, Republic"],
    "Why: The order is Sovereign, Socialist, Secular, Democratic, Republic. The original read 'Sovereign Democratic Republic'. The 42nd Amendment (1976) put Socialist and Secular in the middle and also added 'integrity'. Grew from: Preamble: 2018 Q34, 2025 Q32, 2025 Q35.")

# 2
add("Polity", "Which one of the following pairs of Article and subject is NOT correctly matched?",
    ["Article 22 – Protection in respect of conviction for offences", "Article 17 – Abolition of untouchability", "Article 18 – Abolition of titles", "Article 19 – Six freedoms of citizens"],
    "Why: Protection in respect of conviction is Article 20: no punishment twice for one offence, no forced self-witness, no back-dated criminal law. Article 22 protects a person against arrest and detention. Grew from: Fundamental Rights: 2021 Q33, 2025 Q82.", k="not")

# 3
add("Polity", "Arrange the following constitutional changes from the earliest to the latest:\n1. Right to education for children aged 6 to 14\n2. Anti-defection law\n3. Voting age lowered to 18\n4. Constitutional status to Municipalities",
    ["2, 3, 4, 1", "3, 2, 4, 1", "2, 4, 3, 1", "2, 3, 1, 4"],
    "Why: Anti-defection is the 52nd (1985), voting age the 61st (1988), Municipalities the 74th (1992) and right to education the 86th (2002). The Amendment number gives you the order even if you forget the years. Grew from: Amendments: 2018 Q40, 2018 Q75, 2021 Q37, 2025 Q91.", k="order")

# 4
add("Polity", "Disputes about the election of the President or the Vice-President of India are decided by the:",
    ["Supreme Court", "Election Commission of India", "Parliament in a joint sitting", "Delhi High Court"],
    "Why: Article 71 gives this to the Supreme Court, and its decision is final. The Election Commission only conducts the election. Compare: an MP's election is challenged in a High Court. Grew from: President and Vice-President: 2018 Q36, 2021 Q36.")

# 5
add("Polity", "Under which Article of the Constitution can Parliament create or abolish a State Legislative Council?",
    ["Article 169", "Article 168", "Article 170", "Article 171"],
    "Why: Article 169. The State Assembly must first pass a resolution by a special majority; then Parliament makes a simple law. Article 168 says what a State Legislature consists of, 170 is about Assemblies and 171 about the composition of Councils. Grew from: Legislative Council: 2021 Q35, 2025 Q33.")

# 6
add("Polity", "A member of a State Public Service Commission addresses his or her resignation to the:",
    ["Governor", "President", "Chairman of the UPSC", "Chief Minister"],
    "Why: The Governor appoints the members of a State Commission, so they resign to the Governor. The trap is removal: only the President can remove them. Grew from: Public Service Commissions: 2021 Q38, 2025 Q56.")

# 7
add("Polity", "The Chairperson of a State Human Rights Commission is appointed by the:",
    ["Governor", "President", "Chief Justice of the High Court", "Chairperson of the NHRC"],
    "Why: The Governor appoints, on the advice of a committee led by the Chief Minister. But only the President can remove the Chairperson, the same trap as in a State Public Service Commission. Grew from: NHRC: 2018 Q65, 2021 Q51, 2025 Q87.")

# 8
add("Polity", "Consider the following statements about the rights under Article 21:\n1. The right to privacy is an absolute right with no limits.\n2. Article 21 protects foreigners in India as well as citizens.\n3. Article 21 cannot be suspended even during a National Emergency.\nWhich of the statements given above are correct?",
    S3,
    "Why: Privacy is a Fundamental Right (Puttaswamy, 2017) but it is not absolute; a fair law with a proper aim can limit it. Article 21 says 'no person', so foreigners are covered. The 44th Amendment protects Articles 20 and 21 during an Emergency. Grew from: Article 21 rulings: 2018 Q16, 2025 Q6.", k="stmt", a=1)

# 9
add("Polity", "The words Liberty, Equality and Fraternity in the Preamble were inspired by the Constitution of:",
    ["France", "USA", "Ireland", "Canada"],
    "Why: These ideals come from the French Revolution, and so does the idea of a Republic. Justice (social, economic and political) is linked to the Russian Revolution of 1917. Grew from: Borrowed features: 2021 Q31, 2025 Q17.")

# 10
add("Polity", "Which one of the following is NOT a Gandhian principle among the Directive Principles?",
    ["Equal pay for equal work for men and women", "Organisation of village panchayats", "Promotion of cottage industries", "Prohibition of the slaughter of cows"],
    "Why: Equal pay, Article 39(d), is put in the socialist group. Gandhian ones are village panchayats (40), cottage industries (43), weaker sections (46), no intoxicating drinks (47) and cow protection (48). Grew from: Directive Principles: 2025 Q78, 2025 Q98.", k="not")

# 11
add("Polity", "'Services under the Union and the States' are dealt with in which Part of the Constitution?",
    ["Part XIV", "Part XII", "Part XV", "Part XVI"],
    "Why: Part XIV covers Articles 308 to 323: civil services, All India Services (312) and Public Service Commissions (315 to 323). Part XV is Elections, Part XII is Finance, and Part XVI has special provisions for certain classes. Grew from: All India Services: 2021 Q45.")

# 12
add("Polity", "Which one of the following subjects is in the Concurrent List?",
    ["Forests", "Police", "Public health and sanitation", "Agriculture"],
    "Why: Forests moved from the State List to the Concurrent List by the 42nd Amendment (1976), with education, weights and measures, protection of wild animals and birds, and administration of justice. The other three options are State subjects. Grew from: Union, State and Concurrent Lists: 2018 Q39, 2021 Q50.")

# 13
add("Polity", "Elections to the Lok Sabha and the State Assemblies on the basis of adult suffrage are provided for in which Article?",
    ["Article 326", "Article 324", "Article 325", "Article 329"],
    "Why: Article 326 gives every citizen of 18 or more the vote. Voting is therefore a constitutional right, not a Fundamental Right. Article 324 is the Election Commission, 325 is one common electoral roll, and 329 bars courts from stopping an election midway. Grew from: Nature of rights: 2021 Q34.")

# 14
add("Polity", "The reports of the CAG on the accounts of a State are submitted to the:",
    ["Governor of the State", "President of India", "Speaker of the State Assembly", "Chief Minister"],
    "Why: Article 151: reports on the Union go to the President, who lays them before Parliament. Reports on a State go to the Governor, who lays them before the State Legislature. Grew from: CAG: 2021 Q40.")

# 15
add("Polity", "Who was the Chairman of the First Finance Commission of India (1951)?",
    ["K. C. Neogy", "K. Santhanam", "N. K. Singh", "Y. V. Reddy"],
    "Why: K. C. Neogy headed the first, K. Santhanam the second, Y. V. Reddy the 14th and N. K. Singh the 15th. Arvind Panagariya heads the 16th, which covers 2026–31 and kept the States' share at 41%. Grew from: Finance Commission: 2021 Q43.")

# 16
add("Polity", "Consider the following statements about the advice given by the Council of Ministers to the President:\n1. The 42nd Amendment made this advice binding on the President.\n2. The 44th Amendment lets the President send it back once for reconsideration.\n3. The courts can inquire into what advice was given.\nWhich of the statements given above are correct?",
    S3,
    "Why: Article 74(2) says no court can inquire into the advice, so statement 3 is wrong. After the President sends the advice back once, he or she must accept what comes again. Grew from: Prime Minister and Council of Ministers: 2025 Q18.", k="stmt", a=0)

# 17
add("Polity", "If a question arises whether a Bill is a Money Bill or not, whose decision is final?",
    ["Speaker of the Lok Sabha", "President of India", "Chairman of the Rajya Sabha", "Union Finance Minister"],
    "Why: Article 110(3) makes the Speaker's decision final. A Money Bill starts only in the Lok Sabha, with the President's recommendation. The Rajya Sabha has just 14 days and can only suggest changes. Grew from: Money Bill: 2025 Q19.")

# 18
add("Polity", "Which one of the following statements about the Election Commission of India is NOT correct?",
    ["The Constitution fixes the number of Election Commissioners at two.", "The Chief Election Commissioner is removed like a Supreme Court judge.", "If the members differ, the matter is decided by majority.", "The President appoints the Chief Election Commissioner."],
    "Why: Article 324(2) leaves the number of other Election Commissioners to the President. The Commission has had three members since 1993. An Election Commissioner can be removed only on the recommendation of the Chief Election Commissioner. Grew from: Election Commission: 2025 Q34.", k="not")

# 19
add("Polity", "How many seats does Odisha have in the Rajya Sabha?",
    ["10", "7", "11", "21"],
    "Why: Odisha has 10 seats in the Rajya Sabha (Fourth Schedule), 21 in the Lok Sabha and 147 in its Assembly. The other options are close: Andhra Pradesh has 11 Rajya Sabha seats and Telangana 7. Grew from: Rajya Sabha: 2025 Q59; Fourth Schedule: 2025 Q77.")

# 20
add("Polity", "Match List I (Schedule) with List II (Subject):\na. Third Schedule\nb. Fifth Schedule\nc. Tenth Schedule\nd. Twelfth Schedule\n\n1. Municipalities   2. Oaths and affirmations\n3. Anti-defection   4. Scheduled Areas and Tribes",
    ["a-2, b-4, c-3, d-1", "a-4, b-2, c-3, d-1", "a-2, b-4, c-1, d-3", "a-2, b-3, c-4, d-1"],
    "Why: Third: oaths. Fifth: Scheduled Areas. Tenth: anti-defection. Twelfth: Municipalities, 18 subjects. In 2025 the wrong pair was 'Second Schedule – oaths'; the Second is really about salaries and allowances. Grew from: Schedules: 2025 Q77.", k="match")

# 21
add("Polity", "An election petition challenging the election of a Member of Parliament is first heard by the:",
    ["High Court", "Supreme Court", "Election Commission of India", "District Court"],
    "Why: Under the Representation of the People Act, 1951, the High Court tries election petitions, and an appeal goes to the Supreme Court. Only the President's and Vice-President's elections go straight to the Supreme Court. Grew from: Elections: 2025 Q83.")

# 22
add("Polity", "Consider the following statements about the Governor of a State:\n1. Under Article 200, he can reserve a Bill for the consideration of the President.\n2. He can pardon a death sentence.\nWhich of the statements given above is/are correct?",
    S12,
    "Why: Article 200 lets the Governor give assent, withhold it, return the Bill, or reserve it for the President. Only the President can pardon a death sentence (Article 72). The Governor's power is under Article 161 and is smaller. Grew from: Governor: 2025 Q89.", k="stmt", a=0)

# 23
add("Polity", "The State Finance Commission, which reviews the finances of Panchayats, is constituted every five years by the:",
    ["Governor", "President", "State Legislature", "State Election Commission"],
    "Why: Article 243-I (73rd Amendment) gives this to the Governor, and the same body reviews Municipalities under Article 243-Y. The Union Finance Commission under Article 280 is set up by the President. Grew from: Local government: 2018 Q40.")

# 24
add("Polity", "The 106th Constitution Amendment Act (2023) reserves one-third of the seats for women. Which of the following does it NOT cover?",
    ["Rajya Sabha", "Lok Sabha", "State Legislative Assemblies", "Legislative Assembly of Delhi"],
    "Why: The Act covers only directly elected Houses: the Lok Sabha, State Assemblies and the Delhi Assembly. The Rajya Sabha and Legislative Councils are left out. The seats are to be reserved after a census and delimitation. Grew from: Amendments: 2018 Q75, 2021 Q37, 2021 Q39, 2025 Q91.", k="not")

# 25
add("Polity", "Which Article empowers Parliament to restrict or modify the Fundamental Rights of members of the Armed Forces?",
    ["Article 33", "Article 32", "Article 34", "Article 35"],
    "Why: Article 33 covers the armed forces, police and intelligence services. Article 34 is about martial law. Article 32 is the right to move the Supreme Court, and Article 35 lets only Parliament make certain laws on rights. Grew from: Fundamental Rights: 2021 Q32.")

# 26
add("Polity", "Reducing the period of a sentence without changing its character is called:",
    ["Remission", "Commutation", "Reprieve", "Respite"],
    "Why: Remission: five years become two, same kind of jail. Commutation changes the kind, such as death to life imprisonment. Reprieve is a temporary stay. Respite is a lighter sentence for a special reason, such as pregnancy. All are in Article 72. Grew from: President's powers: 2018 Q66.")

# 27
add("Polity", "Who described the Preamble as the 'soul of the Constitution'?",
    ["Thakurdas Bhargava", "Ernest Barker", "N. A. Palkhivala", "K. M. Munshi"],
    "Why: Pandit Thakurdas Bhargava called it the soul and the key of the Constitution. Barker: key-note. Palkhivala: identity card. Munshi: political horoscope. Do not mix this with Ambedkar's 'heart and soul', which is Article 32. Grew from: Preamble quotes: 2025 Q35.")

# 28
add("Polity", "The Constitution (131st Amendment) Bill, 2026, on the size of the Lok Sabha, was defeated in April 2026 although more members voted for it than against it. Why?",
    ["It did not get two-thirds of the members present and voting.", "It was not passed by the Rajya Sabha first.", "It was not ratified by half of the States.", "It was not recommended by the Election Commission."],
    "Why: Article 368 needs a majority of the total membership and two-thirds of those present and voting. The vote was 298 to 230, and 352 votes were needed. A Constitution Amendment Bill can start in either House. Grew from: amendments are asked in every paper (2018 Q75, 2021 Q37, 2021 Q39, 2025 Q91); the vote is 2026 news.", n=True)

# 29
add("Polity", "By which Amendment were the words 'internal disturbance' replaced by 'armed rebellion' as a ground for National Emergency?",
    ["44th Amendment", "42nd Amendment", "38th Amendment", "52nd Amendment"],
    "Why: The 44th Amendment (1978) corrected the misuse of 1975. It also needs the Cabinet's advice in writing and approval by Parliament within one month. The present grounds under Article 352 are war, external aggression and armed rebellion. Grew from: 2021 Q39 asked about the 44th Amendment. The Emergency itself has not been asked yet, but it is in the syllabus.")

# 30
add("Polity", "After the Supreme Court (Number of Judges) Amendment Act, 2026, what is the maximum strength of the Supreme Court, including the Chief Justice of India?",
    ["38", "34", "37", "33"],
    "Why: The other judges went up from 33 to 37, so the total with the Chief Justice is 38. Read the words 'including the Chief Justice' with care. Article 124 lets Parliament fix this number by an ordinary law. Grew from: the judiciary has not been asked yet, but it is in the syllabus and this law is 2026 news.", n=True)
