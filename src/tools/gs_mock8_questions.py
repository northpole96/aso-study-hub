# GS Mock 08 (15 Dec 2026). Drawn with: python3 .claude/skills/aso-mock/scripts/draw.py ga --n 100 --seed 804790
# Exact past questions: 2025 Q45 (firsts), 2021 Q23 (Charter Act 1813), 2025 Q84 (edge species), 2018 Q63 (Kyoto gases).
# The drawn repeat 2025 Q69 was swapped for 2018 Q63 (same family): GS Mock 07 had already repeated 2025 Q69.
# News: ga/guides/ca-jan-nov-2026.md (items without a Check line) and, for the BRO and Naval Commanders' slots, web reports.
# Slots 50, 82, 84 and 89 were drawn as news and became static next angles.
S12 = ["Only 1", "Only 2", "Both 1 and 2", "Neither 1 nor 2"]
S3 = ["Only 1 and 2", "Only 2 and 3", "Only 1 and 3", "1, 2 and 3"]
def M(a, b, c, d):
    return "a-%d, b-%d, c-%d, d-%d" % (a, b, c, d)

META = dict(
    paper="ga",
    title="ASO GS Mock 08",
    hub_title="GS Mock 08",
    masthead="GS Mock 08",
    heading="General Studies Paper I · Mock 08",
    tagline="100 questions drawn by probability<br>from the <b>2018, 2021 and 2025</b> papers.",
    key="aso-gs-mock-2027-8",
    code="GS08",
    out="ga/mocks/gs-mock-8.html",
    minutes=90,
    seed=20261215,
    order="mixed",
    date="15 Dec 2026",
    draw="python3 .claude/skills/aso-mock/scripts/draw.py ga --n 100 --seed 804790",
    intro=[
        "This is a full General Awareness paper of 100 questions in 90 minutes, with +1 for a right answer and −0.25 for a wrong one. The plan was drawn by probability from the 2018, 2021 and 2025 papers (2018 counts half) and the official syllabus, so Polity, Modern History, Defence and Environment come up most. Each question is the next angle of a family the examiner has already used, and the angles are new compared with the earlier GS mocks.",
        "Four questions are exact past questions (2025 Q45, 2021 Q23, 2025 Q84 and 2018 Q63). About a quarter is news, mostly from 2026, and most of it is tied to a fact that stays true. Every explanation says why the answer is right, which past question it grew from, and the neighbouring facts that may come next.",
    ],
)

Q = []
def add(s, q, o, e, k="one", n=False, c=False, a=None, **x):
    d = dict(s=s, q=q, o=o, e=e, k=k, n=n, c=c, a=a); d.update(x); Q.append(d)

GN, HIS, POL, WG, IG, OD, GOV, ECO, DEF, SCI, ENV, INS = ("General News", "Modern History", "Polity", "World Geography",
    "India Geography", "Odisha", "Governance", "Economy", "Defence", "Science & Tech", "Environment", "Institutions")

# ---------------------------------------------------------------- (a)(b) General News (12)
add(GN, "India was placed 157th of 180 countries in the World Press Freedom Index released in April 2026. Which organisation publishes this index?",
    ["Reporters Without Borders", "Amnesty International", "Freedom House", "Transparency International"],
    "Why: The World Press Freedom Index is published by Reporters Without Borders (RSF), which is based in Paris. In 2026 Norway was first for the tenth year running and Eritrea was last. Trap: Transparency International brings out the Corruption Perceptions Index, and Freedom House brings out 'Freedom in the World'. Grew from: 2018 Q8 (India's rank in the Global Peace Index) and 2021 Q18 (World Giving Index). Family: Global Peace Index, Institute for Economics and Peace; Global Gender Gap, World Economic Forum; World Press Freedom Day is 3 May.",
    n=True)

add(GN, "Warli, a tribal art that uses simple white figures on mud walls, belongs mainly to which State?",
    ["Maharashtra", "Bihar", "Telangana", "Rajasthan"],
    "Why: Warli painting is the art of the Warli tribe of Palghar and Thane districts in Maharashtra. It uses circles, triangles and squares drawn in white rice paste. Grew from: 2021 Q6 (State and folk dance match). Family: Madhubani is from Bihar, Cheriyal scrolls from Telangana, Phad from Rajasthan, Pattachitra and Saura from Odisha, and Gond from Madhya Pradesh.")

add(GN, "The Hornbill Festival, held in the first days of December every year, is celebrated in which State?",
    ["Nagaland", "Mizoram", "Manipur", "Meghalaya"],
    "Why: The Hornbill Festival is held from 1 December at Kisama heritage village near Kohima. It brings the Naga tribes together and is called the 'Festival of Festivals'. It is named after the hornbill bird. Grew from: 2021 Q6 (dances of the North-East). Family: Chapchar Kut, Mizoram; Wangala, Meghalaya; Lai Haraoba and Sangai Festival, Manipur; Losar, Ladakh and Arunachal Pradesh.")

add(GN, "Anu Garg, an IAS officer of the 1991 batch, took charge on 31 December 2025 as the first woman to hold which post in Odisha?",
    ["Chief Secretary", "Director General of Police", "Advocate General", "State Election Commissioner"],
    "Why: Anu Garg became the 47th Chief Secretary of Odisha and the first woman in the post. She took over from Manoj Ahuja. Earlier she was the first woman Development Commissioner of the State. The Chief Secretary is the top civil servant of a State and heads its Secretariat, where an ASO works. Grew from: 2018 Q53 (a 'first in India' question). Family: Nandini Satpathy was the first woman Chief Minister of Odisha; Surama Padhy is the Speaker of the Odisha Assembly.",
    n=True)

add(GN, "Who holds the office of Comptroller and Auditor General of India in 2026?",
    ["K. Sanjay Murthy", "Girish Chandra Murmu", "Ajay Kumar", "Rajiv Mehrishi"],
    "Why: K. Sanjay Murthy has been the 15th Comptroller and Auditor General (CAG) since 21 November 2024. He took over from Girish Chandra Murmu, who had followed Rajiv Mehrishi. Trap: Ajay Kumar is the Chairman of the UPSC. Grew from: 2021 Q40 (who appoints the CAG). Family: the CAG is provided for in Article 148, is appointed by the President, and serves six years or until the age of 65. The reports go to the President, who lays them before Parliament.",
    n=True)

add(GN, "In June 2026 Narendra Modi became the first Indian Prime Minister to visit Slovakia. What is the capital of Slovakia?",
    ["Bratislava", "Ljubljana", "Prague", "Budapest"],
    "Why: Bratislava is the capital of Slovakia and lies on the river Danube. The visit was on 14–16 June 2026, before the G7 summit in France. Trap: Ljubljana is the capital of Slovenia, a name often mixed up with Slovakia. Grew from: 2021 Q17 (facts about a country in the news). Family: Slovakia was formed on 1 January 1993 when Czechoslovakia split into the Czech Republic (capital Prague) and Slovakia. Slovakia uses the euro. Budapest is the capital of Hungary.",
    n=True)

add(GN, "Who was the first Chief Election Commissioner to be appointed under the new law of 2023 on the appointment of Election Commissioners?",
    ["Gyanesh Kumar", "Rajiv Kumar", "Vivek Joshi", "Sukhbir Singh Sandhu"],
    "Why: Gyanesh Kumar became Chief Election Commissioner (CEC) on 19 February 2025. He was chosen by the panel set up by the CEC and Other Election Commissioners Act, 2023: the Prime Minister, a Union Minister and the Leader of the Opposition in the Lok Sabha. He took over from Rajiv Kumar. Sukhbir Singh Sandhu and Vivek Joshi are the two Election Commissioners. Grew from: the syllabus line on current national events. Family: Article 324 gives the Election Commission its powers; the first CEC was Sukumar Sen; the CEC is removed in the same way as a Supreme Court judge.",
    n=True)

add(GN, "The Pradhan Mantri Ujjwala Yojana, which gives free cooking-gas connections to poor women, completed ten years on 1 May 2026. From which place was it launched in 2016?",
    ["Ballia, Uttar Pradesh", "Panipat, Haryana", "Jhunjhunu, Rajasthan", "Mahoba, Uttar Pradesh"],
    "Why: The Prime Minister launched Ujjwala at Ballia in Uttar Pradesh on 1 May 2016. Trap: Ujjwala 2.0 was launched from Mahoba, also in Uttar Pradesh, in August 2021. Beti Bachao, Beti Padhao began at Panipat in January 2015, and POSHAN Abhiyaan at Jhunjhunu in March 2018. Grew from: 2025 Q3 (the district where a campaign was launched). Family: Ujjwala is run by the Ministry of Petroleum and Natural Gas; MGNREGA was launched at Anantapur in 2006.",
    n=True)

add(GN, "What was the theme of National Science Day 2026 (28 February)?",
    ["Women in Science: Catalysing Viksit Bharat", "Indigenous Technologies for Viksit Bharat", "Global Science for Global Wellbeing", "Integrated Approach in Science and Technology"],
    "Why: The 2026 theme was 'Women in Science: Catalysing Viksit Bharat'. The wrong options are the themes of 2024, 2023 and 2022. The day marks C. V. Raman's discovery of the Raman Effect on 28 February 1928, for which he won the Nobel Prize in Physics in 1930. Grew from: 2025 Q99 (theme of National Voters' Day 2025) and 2018 Q4 (Statistics Day theme). Family: the 2025 theme was about empowering Indian youth for global leadership in science; National Space Day is 23 August.",
    n=True)

add(GN, "Which was the first State of India to be declared a fully organic State?",
    ["Sikkim", "Kerala", "Uttarakhand", "Himachal Pradesh"],
    "Why: Sikkim was declared India's first fully organic State in January 2016, after it stopped the use of chemical fertilisers and pesticides on its farm land. In 2018 it won the FAO's Future Policy Gold Award for this. Grew from: 2018 Q53 (the first open-defecation-free State, which was also Sikkim). Family: Kerala was the first fully literate State (1991); Himachal Pradesh was declared the first smoke-free State; India's first Geological Park was approved at Lamheta in Madhya Pradesh (asked in 2021 Q5).")

add(GN, "Tata Electronics is building India's first large commercial chip fabrication plant at Dholera in Gujarat. Which company is its technology partner?",
    ["PSMC of Taiwan", "Intel of the USA", "Samsung of South Korea", "Micron of the USA"],
    "Why: The partner is Powerchip Semiconductor Manufacturing Corporation (PSMC) of Taiwan. The plant is planned to make 28 nm chips, up to 50,000 wafers a month. Trap: Micron has its own packaging and testing unit at Sanand, also in Gujarat, but that plant does not make the chips themselves. Grew from: 2021 Q7 (CBSE and its partner company for Data Science). Family: the India Semiconductor Mission began in 2021 under the Ministry of Electronics and IT; its second phase (ISM 2.0) was approved in July 2026.",
    n=True)

add(GN, "Which one of the following pairs (operation – what it was) is NOT correctly matched?",
    ["Operation Sagar Bandhu – India's cyclone relief to Bangladesh", "Operation Epic Fury – strikes by the United States on Iran", "Operation Ghazab lil-Haq – Pakistan's strikes on Afghanistan", "Operation Sindhu – bringing Indians home from Iran and Israel"],
    "Why: Operation Sagar Bandhu was India's relief to Sri Lanka, not Bangladesh, after Cyclone Ditwah in November 2025. The others are right: Epic Fury was the US operation against Iran that began on 28 February 2026, Ghazab lil-Haq was declared by Pakistan on 27 February 2026, and Sindhu brought Indians home in June 2025. Grew from: 2021 Q4 (a NOT question on Operation Sajag) and 2025 Q11 (Operation Zindagi). Family: Operation Brahma, Myanmar earthquake 2025; Dost, Türkiye earthquake 2023; Kaveri, Sudan 2023.",
    k="not", n=True)

# ---------------------------------------------------------------- (c) Modern History (14)
add(HIS, "Which one of the following is NOT correct?",
    ["First Law Member of the Governor-General's Council was Lord Amherst", "First Governor-General of Fort William was Warren Hastings", "First Chief Justice of the Supreme Court in British India was Elijah Impey", "First Viceroy as well as the Governor-General of India was Lord Canning"],
    "Why: The first Law Member was T. B. Macaulay, who joined the Council in 1834 under the Charter Act of 1833. Lord Amherst was Governor-General from 1823 to 1828. The other three are right: Warren Hastings became the first Governor-General of Fort William in Bengal under the Regulating Act of 1773, Elijah Impey led the Supreme Court at Calcutta from 1774, and Canning was the Governor-General who became the first Viceroy in 1858. Family: first Governor-General of India, William Bentinck; last Viceroy, Mountbatten; first Indian Governor-General, C. Rajagopalachari.",
    k="not", src="2025 Q45")

add(HIS, "Consider the following statements about sessions of the Indian National Congress:\n1. C. R. Das presided over the Gaya session of 1922.\n2. Rajendra Prasad was elected to preside over the Tripuri session of 1939.\n3. Maulana Abul Kalam Azad presided over the Ramgarh session of 1940.\nWhich of the statements given above are correct?",
    S3, "Why: Statement 2 is wrong. Subhas Chandra Bose was elected for Tripuri in 1939, beating Pattabhi Sitaramayya. He resigned soon after, and only then did Rajendra Prasad take over as President. At Gaya, C. R. Das wanted Congress to enter the Councils; he lost the vote and formed the Swaraj Party with Motilal Nehru in 1923. Grew from: 2025 Q31 (statements on the Karachi session) and 2018 Q88 (Gandhi's session at Belgaum). Family: Azad remained President from 1940 to 1946; Meerut 1946, J. B. Kripalani.",
    k="stmt", a=2)

add(HIS, "Which historian said that the Revolt of 1857 was 'neither first, nor national, nor a war of independence'?",
    ["R. C. Majumdar", "S. N. Sen", "V. D. Savarkar", "Ashok Mehta"],
    "Why: R. C. Majumdar held that the rising was not planned as one national movement, because each leader fought for his own reasons. Trap: V. D. Savarkar said the opposite and called it the 'First War of Indian Independence'. S. N. Sen wrote the official history 'Eighteen Fifty-Seven' (1957) and said that what began as a fight for religion ended as a war of independence. Ashok Mehta wrote '1857: The Great Rebellion'. Grew from: 2025 Q75 and 2018 Q29 (the Revolt of 1857). Family: Disraeli called it a 'national revolt'; British writers called it a 'sepoy mutiny'.")

add(HIS, "Which Viceroy of India was killed by a convict at Port Blair in 1872?",
    ["Lord Mayo", "Lord Northbrook", "Lord Lawrence", "Lord Elgin"],
    "Why: Lord Mayo was stabbed by Sher Ali Afridi, a prisoner, on 8 February 1872 while visiting the Andaman penal settlement. He is the only Viceroy to be murdered in office. Grew from: 2018 Q86 and 2025 Q10 (a Viceroy and the event of his time). Family: Mayo began financial decentralisation in 1870, the first (partial) census was taken in 1872, and Mayo College was set up at Ajmer for princes. Northbrook followed him; the Kuka movement and the trial of the Gaekwad of Baroda fall in this period.")

add(HIS, "Clause 43, of the Charter Act of 1813 of the British Parliament concerned:",
    ["Education in India", "Law and Order situation in India", "Foreign policy and trade relations in India", "Initiation of Indian Renaissance"],
    "Why: Clause 43 asked the Company to set apart at least one lakh rupees a year for the revival of literature and the promotion of science among the people of India. It was the first time the Company accepted any duty for education. The same Act ended the Company's monopoly of trade with India, except in tea and trade with China, and let missionaries come in. Family: Macaulay's Minute 1835; Wood's Despatch 1854; Hunter Commission 1882; Raleigh Commission 1902; Sadler Commission 1917; Hartog Committee 1929.",
    src="2021 Q23")

add(HIS, "Under the Permanent Settlement of 1793, what share of the rent collected did the zamindar have to pay to the Company?",
    ["Ten-elevenths", "One-half", "Two-thirds", "One-sixth"],
    "Why: The zamindar paid ten-elevenths of the rent to the Company and kept one-eleventh. The amount was fixed for ever, so if he could not pay by sunset on the due date his land was sold (the 'Sunset Law'). Grew from: 2025 Q88 (where the Ryotwari system was used). Family: Permanent Settlement, Cornwallis, in Bengal, Bihar and Orissa; Ryotwari, Munro and Reed, in Madras and Bombay, where the farmer paid directly; Mahalwari, Holt Mackenzie, in the North-West, where the village paid together.")

add(HIS, "Match List I (organisation) with List II (leader who founded it):\nList I:\na. Bombay Mill-Hands' Association\nb. Madras Labour Union\nc. Congress Socialist Party\nd. Radical Democratic Party\nList II:\n1. B. P. Wadia\n2. M. N. Roy\n3. N. M. Lokhande\n4. Jayaprakash Narayan",
    [M(3, 1, 4, 2), M(3, 1, 2, 4), M(1, 3, 4, 2), M(3, 4, 1, 2)],
    "Why: N. M. Lokhande, a follower of Jyotirao Phule, formed the Bombay Mill-Hands' Association in the late 19th century. B. P. Wadia formed the Madras Labour Union in 1918, often called India's first modern trade union. Jayaprakash Narayan, with Acharya Narendra Dev, formed the Congress Socialist Party in 1934. M. N. Roy formed the Radical Democratic Party in 1940. Grew from: 2025 Q58 (party and person match) and 2018 Q67 (Ahmedabad Textile Labour Association). Family: AITUC 1920, first president Lala Lajpat Rai; All India Kisan Sabha 1936, Swami Sahajanand.",
    k="match")

add(HIS, "Match List I (newspaper) with List II (person linked with it):\nList I:\na. Swadesamitran\nb. Hindoo Patriot\nc. Rast Goftar\nd. Sudharak\nList II:\n1. Dadabhai Naoroji\n2. G. Subramania Iyer\n3. Gopal Ganesh Agarkar\n4. Harish Chandra Mukherjee",
    [M(2, 4, 1, 3), M(4, 2, 1, 3), M(2, 4, 3, 1), M(1, 4, 2, 3)],
    "Why: G. Subramania Iyer started the Tamil paper Swadesamitran in 1882. Harish Chandra Mukherjee edited the Hindoo Patriot and wrote for the indigo farmers. Dadabhai Naoroji started Rast Goftar ('Truth Teller') in Gujarati in 1851. Gopal Ganesh Agarkar, a social reformer and once Tilak's partner, started Sudharak. Grew from: 2021 Q28 and 2025 Q64 (who wrote or founded what). Family: Kesari and Mahratta, Tilak; Comrade, Mohammad Ali; Al-Hilal, Azad; Som Prakash, Dwarkanath Vidyabhushan.",
    k="match")

add(HIS, "Which Act first separated the law-making work of the Governor-General's Council from its executive work?",
    ["Charter Act, 1853", "Charter Act, 1833", "Government of India Act, 1858", "Indian Councils Act, 1861"],
    "Why: The Charter Act of 1853 added six new members, called Legislative Councillors, so that the Council worked like a small parliament when it made laws. It was also the last of the Charter Acts and brought open competition for the civil services. Trap: the 1833 Act had added only a Law Member. The 1861 Act brought Indians into law-making. Grew from: 2025 Q38 and Q76 (what each Act brought). Family: 1773, Supreme Court at Calcutta; 1784, Board of Control; 1892, indirect election; 1909, separate electorates.")

add(HIS, "Who was the first Indian to be appointed Governor of a province in British India?",
    ["Lord S. P. Sinha", "Sir Tej Bahadur Sapru", "Sir C. Sankaran Nair", "C. Rajagopalachari"],
    "Why: Satyendra Prasanna Sinha became Governor of Bihar and Orissa in 1920, so this 'first' belongs partly to Odisha's history. He was also the first Indian in the Viceroy's Executive Council (1909, as Law Member) and the first Indian in the British House of Lords. Trap: C. Rajagopalachari was the first Indian Governor-General, in 1948. Grew from: 2025 Q45 (a set of 'firsts'). Family: first Indian in the ICS, Satyendranath Tagore (1863); first Indian in the House of Commons, Dadabhai Naoroji (1892).")

add(HIS, "The post of High Commissioner for India in London was created by the:",
    ["Government of India Act, 1919", "Indian Councils Act, 1909", "Government of India Act, 1935", "Government of India Act, 1858"],
    "Why: The Act of 1919 (the Montagu–Chelmsford Reforms) created the High Commissioner in London and gave him some of the work done until then by the Secretary of State for India. The same Act brought dyarchy to the provinces, two Houses at the Centre, and direct elections. It also provided for a Public Service Commission. Grew from: 2025 Q38 (what the 1935 Act aimed at) and 2018 Q28. Family: 1858 created the Secretary of State; 1935 brought provincial autonomy, the Federal Court and dyarchy at the Centre.")

add(HIS, "Which of his papers did Raja Rammohan Roy stop bringing out in 1823 as a protest against the new press licensing rules?",
    ["Mirat-ul-Akhbar", "Samachar Darpan", "Bengal Gazette", "Rast Goftar"],
    "Why: Mirat-ul-Akhbar ('Mirror of News') was Rammohan Roy's Persian weekly, begun in 1822. The acting Governor-General John Adam made a licence compulsory in 1823, and Roy closed the paper rather than ask for one. Trap: Samachar Darpan was the Bengali paper of the Serampore missionaries, and the Bengal Gazette was Hicky's paper of 1780. Grew from: 2025 Q30 (the press law of 1799). Family: Metcalfe removed the licence rules in 1835; Lytton's Vernacular Press Act came in 1878 and Ripon repealed it in 1882.")

add(HIS, "The Interim Government headed by Jawaharlal Nehru was formed in September 1946. Who was the Viceroy at that time?",
    ["Lord Wavell", "Lord Linlithgow", "Lord Mountbatten", "Lord Willingdon"],
    "Why: The Interim Government took office on 2 September 1946, when Lord Wavell was Viceroy (1943–47). Nehru was Vice-President of the Executive Council. The Muslim League joined in October, and Liaquat Ali Khan got Finance. Trap: Mountbatten came only in March 1947. Grew from: 2018 Q86 and 2025 Q10 (an event and its Viceroy). Family: under Wavell came the Simla Conference (1945), the INA trials, the naval mutiny and the Cabinet Mission (1946); under Linlithgow, the August Offer, the Cripps Mission and Quit India.")

add(HIS, "Consider the following statements about Gopabandhu Das:\n1. He founded the Utkal Sammilani in 1903.\n2. He started the open-air Satyabadi school at Sakhigopal.\n3. He started the paper 'The Samaja' in 1919.\nWhich of the statements given above are correct?",
    S3, "Why: Statement 1 is wrong. The Utkal Sammilani (Utkal Union Conference) of 1903 was the work of Madhusudan Das, called Utkal Gourav. Gopabandhu Das, called Utkalmani, began the Satyabadi Bana Vidyalaya in 1909 and The Samaja in 1919. He led the Non-Cooperation Movement in Odisha. Grew from: 2025 Q96 (statements about Lala Lajpat Rai). Family: the 'Pancha Sakha' of Satyabadi were Gopabandhu Das, Nilakantha Das, Godabarish Mishra, Harihar Das and Krupasindhu Mishra.",
    k="stmt", a=1)

# ---------------------------------------------------------------- (d) Polity (15)
add(POL, "Which one of the following statements about the National Human Rights Commission is NOT correct?",
    ["It can inquire into a violation even if ten years have passed since it took place.", "While inquiring into a complaint it has the powers of a civil court.", "It sends its annual report to the Central Government, which lays it before Parliament.", "It can visit a jail to study the living conditions of the prisoners."],
    "Why: The Commission cannot inquire into a matter after one year from the date of the violation (Section 36 of the Protection of Human Rights Act, 1993). The other three are among its real powers and duties. Grew from: 2025 Q87, 2021 Q51 and 2018 Q65; this body was asked in all three papers. Family: its advice does not bind the government; the first Chairperson was Justice Ranganath Mishra; since 2019 the term is three years or until the age of 70; members of a State Commission are appointed by the Governor but removed only by the President.",
    k="not")

add(POL, "Which among the following laws was NOT enacted by the Parliament of India?",
    ["Public Safety Act, 1978", "National Security Act, 1980", "Unlawful Activities (Prevention) Act, 1967", "Terrorist and Disruptive Activities (Prevention) Act, 1987"],
    "Why: The Public Safety Act of 1978 was passed by the legislature of Jammu and Kashmir. It lets the government hold a person without trial. The other three were passed by Parliament. Grew from: 2018 Q77 (MCOCA is a law of Maharashtra, not of Parliament). Family: UAPA is the main anti-terror law today; TADA lapsed in 1995; POTA of 2002 was repealed in 2004; GujCTOC is the similar law of Gujarat. Article 22 gives protection against arrest and detention.",
    k="not")

add(POL, "In 1969, when the offices of both the President and the Vice-President were vacant, who acted as the President of India?",
    ["Justice M. Hidayatullah", "V. V. Giri", "G. S. Dhillon", "B. D. Jatti"],
    "Why: President Zakir Husain died in May 1969 and Vice-President V. V. Giri became acting President. In July Giri resigned to contest the election, so the Chief Justice of India, M. Hidayatullah, acted as President for about a month. Trap: B. D. Jatti acted as President in 1977, after Fakhruddin Ali Ahmed died, but he was the Vice-President then. Grew from: 2018 Q66 and Q36 (President and Vice-President). Family: a vacancy in the President's office must be filled within six months (Article 62); the order is Vice-President, Chief Justice, then the senior-most Supreme Court judge.")

add(POL, "Which Ministry of the Union Government is the cadre-controlling authority of the Indian Police Service?",
    ["Ministry of Home Affairs", "Ministry of Personnel, Public Grievances and Pensions", "Ministry of Defence", "Ministry of Law and Justice"],
    "Why: The IPS is managed by the Ministry of Home Affairs. Trap: the Ministry of Personnel controls the IAS, through its Department of Personnel and Training. The third All India Service, the Indian Forest Service, is under the Ministry of Environment, Forest and Climate Change. Grew from: 2021 Q45 (how an All India Service is created). Family: All India Services Act, 1951; Article 312; Sardar Patel is called the father of the All India Services; the Centre recruits and trains, and the officers serve under the States.")

add(POL, "After the 44th Amendment of 1978, the right to property in India is a:",
    ["constitutional right under Article 300A", "Fundamental Right under Article 31", "Directive Principle under Article 39", "Fundamental Right under Article 19(1)(f)"],
    "Why: The 44th Amendment removed Articles 19(1)(f) and 31 from Part III and put the right in Article 300A: no person shall be deprived of his property save by authority of law. So it is a constitutional right but no longer a Fundamental Right, and a person goes to the High Court under Article 226, not straight to the Supreme Court under Article 32. Grew from: 2021 Q34 (voting is a constitutional right) and 2021 Q39 (44th Amendment). Family: right to vote, Article 326; right to education, Article 21A (a Fundamental Right since the 86th Amendment).")

add(POL, "Consider the following statements about the Seventh Schedule of the Constitution:\n1. Police and public order are subjects of the State List.\n2. Forests are a subject of the Concurrent List.\n3. Subjects not named in any list are left to the States.\nWhich of the statements given above are correct?",
    S3, "Why: Statement 3 is wrong. Subjects not named in any list are called residuary subjects, and Article 248 gives them to Parliament. This idea came from Canada; in the USA and Australia they go to the States. Forests were moved to the Concurrent List by the 42nd Amendment in 1976. Grew from: 2018 Q39 (a subject moved to the Concurrent List) and 2021 Q50 (economic planning). Family: the five subjects moved in 1976 are education, forests, weights and measures, protection of wild animals and birds, and administration of justice.",
    k="stmt", a=0)

add(POL, "Reservation of up to 10% in jobs and education for economically weaker sections was made possible by which Amendment?",
    ["103rd Amendment, 2019", "102nd Amendment, 2018", "104th Amendment, 2020", "106th Amendment, 2023"],
    "Why: The 103rd Amendment added Articles 15(6) and 16(6) for the economically weaker sections (EWS). The Supreme Court upheld it in November 2022 in the Janhit Abhiyan case. The others: the 102nd gave constitutional status to the National Commission for Backward Classes, the 104th extended the reserved seats for SCs and STs in the legislatures to 2030, and the 106th reserves one-third of the seats for women. Grew from: 2021 Q37 and 2025 Q91 (what an Amendment did). Family: 101st, GST; 105th, the States' power to list backward classes.")

add(POL, "The salaries and expenses of the Union Public Service Commission are charged on the:",
    ["Consolidated Fund of India", "Contingency Fund of India", "Public Account of India", "Prime Minister's Relief Fund"],
    "Why: Article 322 charges these expenses on the Consolidated Fund of India. 'Charged' means that Parliament can discuss the amount but does not vote on it, so the Commission stays independent. For the OPSC the money is charged on the Consolidated Fund of Odisha. Grew from: 2021 Q38 and 2025 Q56 (Public Service Commissions). Family: Articles 315 to 323; members are appointed by the President (UPSC) or the Governor (State); also charged are the salaries of the President, Supreme Court judges and the CAG.")

add(POL, "In the Kihoto Hollohan case (1992), the Supreme Court held that the Speaker's decision on a defection case is:",
    ["open to judicial review", "final and beyond any court", "valid only if the House approves it", "valid only if the President signs it"],
    "Why: The Court upheld the Tenth Schedule but said that the Speaker works like a tribunal while deciding a defection case, so High Courts and the Supreme Court can review the decision. The Schedule had tried to keep the courts out. Grew from: the syllabus line on the Constitution, and 2025 Q91 (the 91st Amendment, which also tightened the anti-defection law). Family: the Tenth Schedule came with the 52nd Amendment of 1985; the 91st Amendment of 2003 removed the exception for a 'split'; merger by two-thirds of the members is still allowed.")

add(POL, "Article 312 speaks of an All India Judicial Service. It says that such a service shall not include any post lower than that of a:",
    ["District Judge", "Munsif", "Civil Judge (Junior Division)", "High Court Judge"],
    "Why: The 42nd Amendment of 1976 added the All India Judicial Service to Article 312, with the rule that it cannot include a post below that of a District Judge. The service has not been set up so far. It would need a resolution of the Rajya Sabha backed by two-thirds of the members present and voting, and then a law by Parliament. Grew from: 2021 Q45 (how a new All India Service is created). Family: the present three are the IAS, the IPS and the Indian Forest Service (1966); Article 311 protects civil servants from unfair dismissal.")

add(POL, "Consider the following statements about the Directive Principles of State Policy:\n1. Article 43B, on promoting co-operative societies, was added by the 97th Amendment.\n2. A citizen can go to court if the State does not carry out a Directive Principle.\nWhich of the statements given above is/are correct?",
    S12, "Why: Statement 2 is wrong. Article 37 says that the Directive Principles cannot be enforced by any court, though they are 'fundamental in the governance of the country'. Statement 1 is right: the 97th Amendment (2011) also made forming co-operative societies a part of Article 19(1)(c). Grew from: 2025 Q78 (Article 51, foreign policy) and 2025 Q98 (a principle added in 1976). Family: added in 1976: Articles 39A (free legal aid), 43A (workers in management) and 48A (environment); added in 1978: Article 38(2), on reducing inequalities.",
    k="stmt", a=0)

add(POL, "India borrowed features from the constitutions of the following countries. Arrange these constitutions in the order in which they came into force, earliest first:\n1. Constitution of Ireland\n2. Constitution of the USA\n3. Constitution of Australia\n4. Constitution of Canada",
    ["2, 4, 3, 1", "4, 2, 3, 1", "2, 3, 4, 1", "2, 4, 1, 3"],
    "Why: The Constitution of the USA came into force in 1789, that of Canada in 1867 (British North America Act), that of Australia in 1901 and that of Ireland in 1937. Grew from: 2025 Q17 (nomination to the Rajya Sabha, from Ireland) and 2021 Q31 (single citizenship, from Britain). Family: from the USA, Fundamental Rights and judicial review; from Canada, a strong Centre and residuary powers; from Australia, the Concurrent List and the joint sitting; from Ireland, the Directive Principles and the method of electing the President.",
    k="order")

add(POL, "The words 'procedure established by law' in Article 21 were taken from the Constitution of:",
    ["Japan", "the USA", "Germany", "France"],
    "Why: The phrase came from the Constitution of Japan. Trap: the American phrase is 'due process of law', which lets the courts also ask whether the law itself is fair. B. N. Rau, the Constitutional Adviser, was told of the trouble with 'due process' by Justice Felix Frankfurter of the US Supreme Court. Grew from: 2021 Q31 and 2025 Q17 (the source of a feature). Family: Germany, suspension of rights in an Emergency; France, republic and liberty, equality, fraternity; USSR, Fundamental Duties; South Africa, amendment procedure.")

add(POL, "Which one of the following pairs (old law – law that replaced it) is NOT correctly matched?",
    ["Indian Evidence Act, 1872 – Bharatiya Nagarik Suraksha Sanhita, 2023", "Indian Penal Code, 1860 – Bharatiya Nyaya Sanhita, 2023", "Aircraft Act, 1934 – Bharatiya Vayuyan Adhiniyam, 2024", "Income-tax Act, 1961 – Income-tax Act, 2025"],
    "Why: The Indian Evidence Act was replaced by the Bharatiya Sakshya Adhiniyam, 2023. The Bharatiya Nagarik Suraksha Sanhita (BNSS) replaced the Code of Criminal Procedure, 1973. All three new criminal laws came into force on 1 July 2024, and the new Income-tax Act on 1 April 2026. Grew from: 2018 Q77 (which law was not made by Parliament). Family: 'Nyaya' means justice (offences and punishments), 'Nagarik Suraksha' means protection of citizens (procedure), and 'Sakshya' means evidence.",
    k="not")

add(POL, "Which Article lets Parliament make a law even on a State List subject in order to carry out an international treaty?",
    ["Article 253", "Article 249", "Article 250", "Article 252"],
    "Why: Article 253 lets Parliament make any law for the whole or a part of India to carry out a treaty, agreement or decision of an international conference. The Environment (Protection) Act, 1986 was made in this way after the Stockholm Conference of 1972. The others are also ways to enter the State List: Article 249, a resolution of the Rajya Sabha; Article 250, during a National Emergency; Article 252, at the request of two or more States. Grew from: 2018 Q39 and 2021 Q50 (the three lists). Family: Article 254 settles a clash between a Central and a State law.")

# ---------------------------------------------------------------- (e) World Geography (8)
add(WG, "Which type of climate gets most of its rain in winter and has a dry summer?",
    ["Mediterranean climate", "Tropical monsoon climate", "Equatorial climate", "Savanna climate"],
    "Why: In summer the Mediterranean lands lie under dry air from the subtropical high-pressure belt. In winter the belts shift towards the equator and the westerlies bring rain from the sea. In Köppen's scheme it is Csa or Csb. Grew from: 2021 Q69 (Köppen's symbols). Family: it is found on the western side of continents at about 30° to 45° latitude: around the Mediterranean Sea, in California, central Chile, the Cape region of South Africa and south-west Australia; it is famous for grapes, olives and oranges.")

add(WG, "Which one of the following is a tropical grassland, and not a temperate one?",
    ["Llanos", "Prairies", "Pampas", "Veld"],
    "Why: The Llanos of Venezuela and Colombia lie in the tropics and are a kind of savanna. The Prairies (North America), the Pampas (Argentina and Uruguay) and the Veld (South Africa) are temperate grasslands. Grew from: 2025 Q53 (what savannas are) and 2021 Q63 (a wrongly matched grassland). Family: tropical: Savanna (Africa), Campos (Brazil), Llanos; temperate: Steppes (Eurasia), Downs (Australia), Canterbury (New Zealand), Puszta (Hungary). Tropical grass is tall and coarse; temperate grass is short and nutritious.")

add(WG, "The Tonga Trench, the second deepest ocean trench in the world, lies in the:",
    ["South Pacific Ocean", "North Atlantic Ocean", "Indian Ocean", "Southern Ocean"],
    "Why: The Tonga Trench, about 10,800 m deep at the Horizon Deep, lies near the island country of Tonga in the South Pacific. Only the Challenger Deep of the Mariana Trench, in the western Pacific, is deeper. Trenches form where one plate sinks below another. Grew from: 2025 Q70 (the deepest part of the ocean) and 2018 Q80 (Ninety East Ridge). Family: Atlantic, Puerto Rico Trench; Indian Ocean, Java (Sunda) Trench; Arctic, Molloy Deep.")

add(WG, "The average salinity of sea water is about:",
    ["35 grams of salt per kilogram of water", "15 grams of salt per kilogram of water", "55 grams of salt per kilogram of water", "350 grams of salt per kilogram of water"],
    "Why: Sea water has on average about 35 parts of salt in every thousand parts, written 35‰. Most of it is sodium chloride, the common salt. Trap: about 340 grams per kilogram is the figure for the Dead Sea, which is a lake. Grew from: 2021 Q70 and 2018 Q80 (facts about the oceans). Family: salinity is highest near the tropics, where evaporation is strong and rain is low, and lower at the equator because of heavy rain; the Red Sea has about 40‰ and the Baltic Sea is very low; a line joining places of equal salinity is an isohaline.")

add(WG, "Lake Volta, one of the largest man-made lakes in the world by area, is in which country?",
    ["Ghana", "Nigeria", "Zambia", "Egypt"],
    "Why: Lake Volta was formed behind the Akosombo Dam on the Volta river in Ghana in the 1960s. Traps: Lake Kariba lies between Zambia and Zimbabwe, and Lake Nasser, behind the Aswan High Dam, is in Egypt and Sudan. Grew from: 2018 Q84 (the largest tropical lake, which is Victoria). Family: largest lake, the Caspian Sea; deepest, Baikal; largest freshwater lake by area, Superior; highest navigable, Titicaca; longest freshwater, Tanganyika; saltiest large lake often asked, the Dead Sea.")

add(WG, "Anak Krakatau, the volcano whose eruption in September 2026 closed Jakarta's airports, stands in which strait?",
    ["Sunda Strait", "Strait of Malacca", "Lombok Strait", "Makassar Strait"],
    "Why: Anak Krakatau ('child of Krakatoa') rises from the Sunda Strait, between the islands of Java and Sumatra in Indonesia. The eruption of 6 September 2026 grounded more than 1,500 flights. Grew from: 2025 Q43 (Mount Lewotobi Laki-laki, also in Indonesia). Family: the old Krakatoa blew up in 1883; in December 2018 a collapse of Anak Krakatau caused a tsunami; the Strait of Malacca lies between Sumatra and the Malay Peninsula, Lombok between Bali and Lombok, and Makassar between Borneo and Sulawesi.",
    n=True)

add(WG, "The Mercalli scale, used in the study of earthquakes, measures the:",
    ["intensity of shaking and damage at a place", "energy released at the focus", "depth of the focus", "speed of the earthquake waves"],
    "Why: The Mercalli scale runs from I to XII and describes what people feel and how much damage is done, so the value changes from place to place. Trap: the Richter scale measures magnitude, which is linked to the energy released, and gives one number for the whole earthquake. Grew from: 2018 Q43 (a wrong statement about earthquakes). Family: focus, the point inside the Earth where the quake starts; epicentre, the point on the surface straight above it; a seismograph records the waves; P waves arrive first, then S waves, then surface waves.")

add(WG, "Which one of the following pairs (feature – type of plate boundary) is NOT correctly matched?",
    ["East African Rift Valley – converging plates", "San Andreas Fault – plates sliding past each other", "Himalayas – converging plates", "Andes – converging plates"],
    "Why: At the East African Rift the plates are moving apart (a diverging boundary), and one day a new sea may open there. The San Andreas Fault in California is a transform boundary, where the Pacific and North American plates slide past each other. The Himalayas rose when the Indian and Eurasian plates met, and the Andes where the Nazca plate sinks below the South American plate. Grew from: 2021 Q61 (plates and their boundary types). Family: the Mid-Atlantic Ridge is diverging; Japan and the Aleutians are converging.",
    k="not")

# ---------------------------------------------------------------- (f) India Geography (4)
add(IG, "Match List I (border post) with List II (State):\nList I:\na. Attari\nb. Raxaul\nc. Petrapole\nd. Moreh\nList II:\n1. Bihar\n2. Manipur\n3. West Bengal\n4. Punjab",
    [M(4, 1, 3, 2), M(4, 3, 1, 2), M(1, 4, 3, 2), M(4, 1, 2, 3)],
    "Why: Attari in Punjab faces Wagah in Pakistan. Raxaul in Bihar faces Birgunj in Nepal. Petrapole in West Bengal faces Benapole in Bangladesh and is the busiest land port of India. Moreh in Manipur faces Tamu in Myanmar. Grew from: 2025 Q67 (States on the international boundaries). Family: land ports are run by the Land Ports Authority of India, under the Ministry of Home Affairs; Jogbani is also on the Nepal border, Dawki and Agartala on the Bangladesh border; India's longest land border is with Bangladesh.",
    k="match")

add(IG, "Which channel separates the Andaman Islands from the Nicobar Islands?",
    ["Ten Degree Channel", "Nine Degree Channel", "Eight Degree Channel", "Duncan Passage"],
    "Why: The Ten Degree Channel lies along latitude 10° N, between Little Andaman and Car Nicobar. Traps: the Nine Degree Channel separates Minicoy from the rest of Lakshadweep, the Eight Degree Channel lies between Minicoy and the Maldives, and the Duncan Passage is between South Andaman and Little Andaman. Grew from: 2018 Q46 and Q72 (the coastline of India). Family: Indira Point on Great Nicobar is the southernmost point of India; Saddle Peak, in North Andaman, is the highest point of the islands.")

add(IG, "'Sholas' are patches of evergreen forest found between grasslands mainly in the:",
    ["high hills of the Western Ghats", "delta of the Ganga", "foothills of the eastern Himalaya", "Aravalli hills"],
    "Why: Sholas are stunted evergreen forests in the sheltered valleys of the high Western Ghats, such as the Nilgiri, Anamalai and Palani hills, usually above about 1,500 m. The open slopes around them are grassland, where the Nilgiri tahr lives. Grew from: 2021 Q73 (the forest type that covers the most area in India, which is tropical deciduous). Family: sundari and mangroves, Ganga delta and Bhitarkanika; deodar and chir pine, Himalaya; khejri and babul, dry north-west; sal, Odisha and Chhattisgarh.")

add(IG, "'Karewas', the lake deposits on which saffron is grown, are found in:",
    ["the Kashmir Valley", "the Brahmaputra Valley", "the Narmada Valley", "the Spiti Valley"],
    "Why: Karewas are flat-topped beds of clay, silt and sand left by an old lake that once filled the Kashmir Valley between the Pir Panjal and the Great Himalaya. The soil around Pampore, on a karewa, grows saffron. Grew from: 2018 Q47 and Q73 and 2021 Q71 (rocks and relief of India). Family: duns are valleys between the Lesser Himalaya and the Shiwaliks; bhabar is the pebbly belt at the foot of the Shiwaliks; terai is the wet belt below it; bhangar is old alluvium and khadar is new alluvium.")

# ---------------------------------------------------------------- (f) Odisha (4)
add(OD, "Kamala Pujari, a tribal farmer of Koraput who received the Padma Shri in 2019, is known for:",
    ["saving local varieties of paddy seeds", "reviving the Dongria Kondh shawl", "protecting olive ridley turtles", "running a school for tribal girls"],
    "Why: Kamala Pujari of Patraput village in Koraput district collected and shared local paddy seeds for decades and spoke for organic farming. She died in July 2024. Grew from: 2018 Q5 (the 'Tribal Queen' from Odisha). Family: Koraput's old farming system is listed by the FAO as a Globally Important Agricultural Heritage System; Raimati Ghiuria, also of Koraput, is called the 'Queen of Millets'; the Dongria Kondh live in the Niyamgiri hills.")

add(OD, "Arrange the following peaks and hills of Odisha by height, highest first:\n1. Mahendragiri\n2. Kapilas\n3. Deomali\n4. Malayagiri",
    ["3, 1, 4, 2", "3, 4, 1, 2", "1, 3, 4, 2", "3, 1, 2, 4"],
    "Why: Deomali in Koraput is the highest at about 1,672 m. Mahendragiri in Gajapati is about 1,501 m, Malayagiri in Angul (Pallahara) about 1,187 m, and Kapilas in Dhenkanal, known for its Shiva temple, is under 700 m. Grew from: 2025 Q60 (hill ranges of Odisha from north to south). Family: Meghasani in Similipal, Mayurbhanj, about 1,165 m; Gandhamardan of Bargarh and Balangir is known for medicinal plants and bauxite; Niyamgiri lies in Rayagada and Kalahandi.",
    k="order")

add(OD, "Arrange the following dam projects of Odisha from north to south:\n1. Upper Indravati\n2. Rengali\n3. Balimela\n4. Hirakud",
    ["4, 2, 1, 3", "2, 4, 3, 1", "4, 1, 2, 3", "1, 4, 2, 3"],
    "Why: Hirakud (Mahanadi, Sambalpur) lies at about 21.5° N and Rengali (Brahmani, Angul) at about 21.3° N, just a little further south. Upper Indravati (Kalahandi and Nabarangpur) is at about 19.3° N, and Balimela (Sileru, Malkangiri) at about 18.2° N is the southernmost. Grew from: 2025 Q94 (Hirakud and its irrigation) and 2021 Q76 (the rivers in order). Family: Balimela is a joint project with Andhra Pradesh; Machkund is on the same river; Salandi dam is at Hadgarh, Keonjhar; Hirakud was opened in 1957.",
    k="order")

add(OD, "In March 2026 Odisha again ranked first among the major States in the Fiscal Health Index. Who publishes this index?",
    ["NITI Aayog", "Reserve Bank of India", "Finance Commission", "Comptroller and Auditor General of India"],
    "Why: NITI Aayog published the second Fiscal Health Index on 11 March 2026, using data of 2023-24. Odisha was first of 18 major States with a score of 73.1, then Goa and Jharkhand; Punjab was last. Trap: the index uses CAG figures, but the CAG does not publish it. Grew from: 2025 Q25 (Odisha in the news). Family: the index looks at the quality of spending, the raising of revenue, fiscal prudence, the debt burden and whether the debt can be carried; Odisha also topped the first edition in January 2025.",
    n=True)

# ---------------------------------------------------------------- (g) Governance (5)
add(GOV, "The Committee on Public Undertakings, through which Parliament keeps a check on government companies, was created in 1964 on the recommendation of the:",
    ["Krishna Menon Committee", "Santhanam Committee", "Gorwala Committee", "Ashok Mehta Committee"],
    "Why: The committee has 22 members, 15 from the Lok Sabha and 7 from the Rajya Sabha, and a Minister cannot be a member. It studies the reports and accounts of public sector companies. Trap: the Santhanam Committee, of the same years, dealt with corruption and led to the Central Vigilance Commission. Grew from: 2018 Q49 and 2021 Q44 (tools of control over administration). Family: the three financial committees are Public Accounts (1921), Estimates (1950) and Public Undertakings (1964).")

add(GOV, "The setting up of a Lokpal at the Centre and Lokayuktas in the States was first recommended in 1966 by the:",
    ["First Administrative Reforms Commission", "Santhanam Committee", "Sarkaria Commission", "Second Administrative Reforms Commission"],
    "Why: The First Administrative Reforms Commission (ARC), then led by Morarji Desai, proposed the Lokpal and Lokayukta in its first report, 'Problems of Redress of Citizens' Grievances'. The Lokpal law came only in 2013. Grew from: 2021 Q41 (which Commission wrote 'Right to Information: Master Key to Good Governance', the Second ARC). Family: Odisha was the first State to pass a Lokayukta law (1970), and Maharashtra was the first to set one up (1971); the first Lokpal was Justice Pinaki Chandra Ghose (2019).")

add(GOV, "Who was the first Chairman of the Public Service Commission that was set up in India in October 1926?",
    ["Sir Ross Barker", "Lord Lee of Fareham", "Lord Islington", "Sir Charles Aitchison"],
    "Why: The Commission was provided for in the Government of India Act, 1919, and set up on 1 October 1926 after the Lee Commission of 1924 pressed for it. Sir Ross Barker, of the British Home Civil Service, was its first Chairman. Trap: Lee, Islington and Aitchison each headed a commission on the services, not the Public Service Commission. Grew from: 2025 Q95 (the Lee Commission). Family: it became the Federal Public Service Commission in 1937 and the UPSC in 1950; H. K. Kripalani was the first Indian Chairman.")

add(GOV, "What is the title of the Tenth Report of the Second Administrative Reforms Commission, which deals with the civil services?",
    ["Refurbishing of Personnel Administration", "Ethics in Governance", "Promoting e-Governance", "Local Governance"],
    "Why: The Tenth Report, 'Refurbishing of Personnel Administration – Scaling New Heights' (2008), is about the recruitment, training and review of civil servants. The others are also reports of the same Commission: 'Ethics in Governance' is the Fourth, 'Local Governance' the Sixth and 'Promoting e-Governance' the Eleventh. Grew from: 2021 Q41 (the First Report, on the Right to Information). Family: the Second ARC (2005–09) gave 15 reports; Veerappa Moily was its chairman; the Twelfth Report is 'Citizen Centric Administration'.")

add(GOV, "The National Academy of Direct Taxes, which trains officers of the Indian Revenue Service (Income Tax), is located at:",
    ["Nagpur", "Faridabad", "Shimla", "Vadodara"],
    "Why: The National Academy of Direct Taxes (NADT) is at Nagpur in Maharashtra. Traps: the academy for customs and indirect taxes (NACIN) has been linked with Faridabad and now has a big campus at Palasamudram in Andhra Pradesh; audit officers train at Shimla; railway officers at Vadodara. Grew from: 2025 Q15 (NIRDPR, Hyderabad) and Q37 (police academy). Family: LBSNAA, Mussoorie; SVPNPA, Hyderabad; Indira Gandhi National Forest Academy, Dehradun; IIPA, New Delhi (1954).")

# ---------------------------------------------------------------- (g) Economy (7)
add(ECO, "Which one of the following statements about the Reserve Bank of India is NOT correct?",
    ["It issues one-rupee notes.", "It is the banker to the Government.", "It is the keeper of the country's foreign exchange reserves.", "It is the lender of last resort to banks."],
    "Why: The one-rupee note and all coins are issued by the Government of India, through the Ministry of Finance, and the note is signed by the Finance Secretary. The RBI issues all the other notes, which carry the Governor's signature and a promise to pay; it also puts the one-rupee notes and coins into use for the Government. Grew from: 2025 Q68 (which is NOT a function of the RBI). Family: RBI set up 1 April 1935, nationalised 1 January 1949; Governor, Sanjay Malhotra; stock markets are regulated by SEBI.",
    k="not")

add(ECO, "Match List I (term of the Union Budget 2026-27) with List II (what it is about):\nList I:\na. Orange economy\nb. Biopharma SHAKTI\nc. Bharat-VISTAAR\nd. SHE-Marts\nList II:\n1. Medicines made from living cells\n2. Artificial intelligence help for farmers\n3. Films, animation, gaming and other creative work\n4. Community shops run by women",
    [M(3, 1, 2, 4), M(3, 2, 1, 4), M(4, 1, 2, 3), M(1, 3, 2, 4)],
    "Why: The 'orange economy' means the creative industries. Biopharma SHAKTI (Rs 10,000 crore over five years) is meant to make India a hub for biologics, which are medicines made from living cells, and their near-copies, biosimilars. Bharat-VISTAAR is an AI tool in many languages for farmers. SHE-Marts are shops run by women's groups. Grew from: 2021 Q1 (the Budget term 'Virtual Digital Assets'). Family: the Budget is presented under Article 112 as the 'Annual Financial Statement'; the fiscal deficit target for 2026-27 is 4.3% of GDP.",
    k="match", n=True)

add(ECO, "The 'Bombay Plan' of 1944 for India's economic development was prepared by:",
    ["a group of leading industrialists", "the Indian National Congress", "the Reserve Bank of India", "the Communist Party of India"],
    "Why: Eight industrialists and experts, among them J. R. D. Tata, G. D. Birla, Purshotamdas Thakurdas and Lala Shri Ram, wrote it. It wanted to double per capita income in 15 years and, surprisingly, asked for a strong role for the State. Grew from: 2018 Q51, 2021 Q49 and 2025 Q40 (planning, asked in all three papers). Family: M. Visvesvaraya's 'Planned Economy for India' (1934); the People's Plan, M. N. Roy; the Gandhian Plan (1944), S. N. Agarwal; the Sarvodaya Plan (1950), Jayaprakash Narayan.")

add(ECO, "The GDP deflator of a country is found by dividing its:",
    ["nominal GDP by its real GDP", "real GDP by its population", "nominal GDP by its population", "GDP by its money supply"],
    "Why: GDP deflator = (nominal GDP ÷ real GDP) × 100. Nominal GDP uses the prices of the same year, and real GDP uses base-year prices, so the ratio shows how much prices have risen. Trap: GDP divided by population is per capita GDP. Grew from: 2018 Q52 (the best measure of growth) and 2025 Q21 (the biggest sector of GDP). Family: the deflator covers all goods and services made in the country, while the Consumer Price Index covers only a fixed basket; India's new GDP base year is 2022-23.")

add(ECO, "Which of the following collections of the Centre is NOT a part of the 'divisible pool' that is shared with the States?",
    ["Cess and surcharge", "Income tax", "Corporation tax", "Central GST"],
    "Why: Article 270 keeps cesses and surcharges out of the pool that the Centre shares with the States, so the States often complain when these grow. A cess is for a fixed purpose, such as health and education; a surcharge is a tax on a tax. The 16th Finance Commission kept the States' share of the pool at 41%. Grew from: 2025 Q62 (GST). Family: the Finance Commission is set up under Article 280 every five years; the GST Council is under Article 279A; income tax and corporation tax are direct taxes, GST is indirect.",
    k="one")

add(ECO, "Which of the following is a capital expenditure of the Central Government?",
    ["Loans given to the States", "Interest paid on past loans", "Pensions of retired employees", "Food subsidy"],
    "Why: Capital expenditure creates an asset or reduces a debt. A loan given to a State is an asset of the Centre, because the money has to come back. Interest, pensions and subsidies create nothing that lasts, so they are revenue expenditure. Trap: paying back a loan is capital expenditure, but paying the interest on it is revenue expenditure. Grew from: 2021 Q1 (terms used in the Budget). Family: capital receipts: borrowing, recovery of loans and disinvestment; revenue receipts: taxes, dividends, interest and fees; fiscal deficit = total spending minus all receipts except borrowing.")

add(ECO, "Who was the chairman of the National Planning Committee that the Indian National Congress set up in 1938?",
    ["Jawaharlal Nehru", "Subhas Chandra Bose", "M. Visvesvaraya", "G. D. Birla"],
    "Why: Subhas Chandra Bose, the Congress President in 1938, set up the Committee, but Jawaharlal Nehru was its chairman; that is the trap. K. T. Shah was its general secretary. It was the first attempt by the national movement to plan the economy. Grew from: 2018 Q51, 2021 Q47 and Q49, and 2025 Q40 (planning). Family: Planning Commission, 15 March 1950, with Nehru as chairman; First Plan 1951–56, Harrod–Domar model; Second Plan, Mahalanobis model; NITI Aayog, 1 January 2015.")

# ---------------------------------------------------------------- (h) Defence (11)
add(DEF, "Which of the following countries is NOT a member of the 'Five Eyes' intelligence-sharing group?",
    ["France", "Canada", "New Zealand", "Australia"],
    "Why: The Five Eyes are the USA, the United Kingdom, Canada, Australia and New Zealand. The group grew out of the UKUSA Agreement of 1946. France is not in it. Grew from: 2021 Q83 (the members of the QUAD). Family: QUAD, India, USA, Japan and Australia; AUKUS (2021), Australia, the UK and the USA; NATO, 32 members since Sweden joined in March 2024; ANZUS, Australia, New Zealand and the USA.",
    k="not")

add(DEF, "Which military exercise, held with Seychelles in March 2026, had contingents from all three Indian services for the first time?",
    ["LAMITIYE", "EKUVERIN", "MITRA SHAKTI", "CINBAX"],
    "Why: The 11th edition of LAMITIYE ('friendship' in Creole) was held at the Seychelles Defence Academy from 9 to 20 March 2026. India sent soldiers of the Assam Regiment, the ship INS Trikand and a C-130 aircraft. It has been held every two years since 2001. Traps: EKUVERIN is with the Maldives, MITRA SHAKTI with Sri Lanka and CINBAX with Cambodia. Grew from: 2025 Q55 and Q90 (an exercise and its partner). Family: Nomadic Elephant, Mongolia; Dharma Guardian, Japan; Yudh Abhyas, USA; Cyclone, Egypt.",
    n=True)

add(DEF, "An Air Vice Marshal of the Indian Air Force is equal in rank to which officer of the Army?",
    ["Major General", "Brigadier", "Lieutenant General", "Colonel"],
    "Why: Both are two-star ranks, and the naval equal is Rear Admiral. The word 'Vice' is a trap: a Vice Admiral of the Navy is a three-star officer, equal to a Lieutenant General and an Air Marshal. Grew from: 2021 Q90 (Squadron Leader equals Major). Family: Group Captain = Colonel = Captain (Navy); Air Commodore = Brigadier = Commodore; Air Marshal = Lieutenant General = Vice Admiral; Air Chief Marshal = General = Admiral.")

add(DEF, "The Sungal Tunnel, built by the Border Roads Organisation and opened to traffic in August 2026, is on the road between:",
    ["Jammu and Poonch", "Manali and Leh", "Tezpur and Tawang", "Srinagar and Leh"],
    "Why: The Sungal Tunnel is about 2.79 km long and lies on National Highway 144A, the Akhnoor–Poonch road in Jammu and Kashmir, close to the Line of Control. It was built under the BRO's Project Sampark; the breakthrough came in May 2024. Grew from: 2021 Q89 (Sela Tunnel, Arunachal Pradesh). Family: Manali–Leh road, Atal Tunnel and Shinku La; Tezpur–Tawang road, Sela and Nechiphu tunnels; Srinagar–Leh road, Z-Morh (Sonamarg) and Zojila tunnels.",
    n=True)

add(DEF, "Consider the following statements about Exercise Pitch Black 2026:\n1. It was hosted by the Royal Australian Air Force.\n2. Indian Rafale aircraft took part in it for the first time.\n3. It is held once in two years.\nWhich of the statements given above are correct?",
    S3, "Why: All three are right. The exercise ran from 20 July to 7 August 2026. The Indian Air Force flew from RAAF Base Darwin with four Rafales, two C-17 transport aircraft and an IL-78 refuelling aircraft. Air forces of more than 20 countries joined. Grew from: 2025 Q73 (statements on Exercise Desert Flag-10). Family: Red Flag, USA; Desert Flag, UAE; Garuda, France; Tarang Shakti, hosted by India (2024 and 2026); Veer Guardian, with Japan; Udara Shakti, with Malaysia.",
    k="stmt", n=True, a=3)

add(DEF, "Both editions of the Naval Commanders' Conference of 2026, in April and in September–October, were held at:",
    ["New Delhi", "Karwar", "Visakhapatnam", "Kochi"],
    "Why: Both were held at Nausena Bhawan, the new naval headquarters building in New Delhi: 14–17 April and 29 September–1 October 2026. Defence Minister Rajnath Singh spoke at the second one and praised Operation Urja Suraksha. Grew from: 2018 Q3 (the city of the first Air Force Commanders' Conference of 2018). Family: such conferences are held twice a year by each service; the 16th Combined Commanders' Conference, where the Prime Minister meets all three services, was at Kolkata in September 2025; Karwar, Visakhapatnam and Kochi are all big naval bases.",
    n=True)

add(DEF, "ICGS Samudra Pratap, built by Goa Shipyard and commissioned in January 2026, is the first Indian-designed ship of which kind?",
    ["Pollution control vessel", "Survey vessel", "Submarine rescue vessel", "Missile corvette"],
    "Why: Samudra Pratap is a ship of the Indian Coast Guard that will clean up oil spills at sea. It is the first pollution control vessel designed and built in India, and its home port is Kochi. 'ICGS' means Indian Coast Guard Ship, which also rules out a missile corvette. Grew from: 2021 Q85 and 2018 Q56 (where a platform came from and what it is). Family: the Coast Guard was set up in 1977 and works under the Ministry of Defence; its drill against oil spills is NATPOLREX; INS Sandhayak is a survey vessel and INS Nistar a diving support vessel.",
    n=True)

add(DEF, "The Shyok Tunnel, dedicated to the nation by the Defence Minister in December 2025, is in:",
    ["Ladakh", "Sikkim", "Arunachal Pradesh", "Himachal Pradesh"],
    "Why: The Shyok Tunnel is a 920-metre tunnel on the Darbuk–Shyok–Daulat Beg Oldie road in eastern Ladakh. From there, on 7 December 2025, Rajnath Singh dedicated 125 projects of the Border Roads Organisation (BRO), the largest number at one time. The tunnel keeps the road open through snow and landslides. Grew from: 2021 Q89 (Sela Tunnel). Family: the BRO was formed on 7 May 1960 and is under the Ministry of Defence; Sela and Nechiphu tunnels, Arunachal Pradesh; Atal Tunnel, Himachal Pradesh; Daulat Beg Oldie has one of the highest airstrips in the world.",
    n=True)

add(DEF, "Which of the following countries did NOT take part in the anti-submarine exercise Sea Dragon 2026, held at Guam in March 2026?",
    ["South Korea", "India", "Japan", "New Zealand"],
    "Why: Five countries took part in 2026: the USA, India, Japan, Australia and New Zealand. South Korea had taken part earlier but not this time. India sent a P-8I aircraft, which hunts submarines. Grew from: 2025 Q7, the same question about Sea Dragon 2025, where the answer was France. Family: Sea Dragon is led by the US Navy from Andersen Air Force Base in Guam, a US island in the western Pacific; Malabar is held by India, the USA, Japan and Australia; RIMPAC is held off Hawaii.",
    k="not", n=True)

add(DEF, "The NASM-MR, which DRDO flight-tested for the first time in June 2026, is meant to hit:",
    ["enemy warships", "enemy aircraft", "enemy tanks", "enemy satellites"],
    "Why: NASM-MR stands for Naval Anti-Ship Missile–Medium Range. Its first test was made from a launcher on land, in the same campaign in which DRDO showed its multi-layered ballistic missile defence with the AD-1 and AD-2 interceptors. Grew from: 2025 Q36 (what kind of missile Pralay is). Family: NASM-SR, the short-range one, was first tested from a Sea King helicopter in 2022; Astra hits aircraft from the air; Nag and Helina hit tanks; BrahMos can hit ships and land targets; Pralay is surface-to-surface.",
    n=True)

add(DEF, "The road over Mig La in Ladakh, completed by the Border Roads Organisation in October 2025, became the highest motorable road in the world. Which pass held the record before it?",
    ["Umling La", "Khardung La", "Chang La", "Tanglang La"],
    "Why: Mig La is at about 19,400 feet. The BRO's own road over Umling La, at 19,024 feet, held the record before that. Trap: Khardung La was famous as the highest for many years, but Umling La had already overtaken it. Both roads were built under Project Himank, the BRO's project in Ladakh. Grew from: 2021 Q89 (a BRO project and its place). Family: BRO projects: Himank, Ladakh; Beacon, Kashmir; Vartak, Arunachal Pradesh; Swastik, Sikkim; Dantak, Bhutan.",
    n=True)

# ---------------------------------------------------------------- (i) Science & Tech (2)
add(SCI, "Match List I (disease) with List II (what causes it):\nList I:\na. Amoebic dysentery\nb. Ringworm\nc. Leprosy\nd. Chickenpox\nList II:\n1. Virus\n2. Protozoan\n3. Fungus\n4. Bacterium",
    [M(2, 3, 4, 1), M(2, 4, 3, 1), M(3, 2, 4, 1), M(2, 3, 1, 4)],
    "Why: Amoebic dysentery is caused by the one-celled Entamoeba. Ringworm, in spite of its name, is caused by a fungus and not by a worm. Leprosy (Hansen's disease) is caused by the bacterium Mycobacterium leprae, and chickenpox by the varicella-zoster virus. Grew from: 2025 Q24 (what kind of disease mumps is). Family: viral: measles, polio, rabies, dengue; bacterial: cholera, typhoid, tuberculosis, tetanus; protozoan: malaria, kala-azar; fungal: athlete's foot.",
    k="match")

add(SCI, "'Matsya 6000', being developed under India's Deep Ocean Mission, is a:",
    ["manned submersible for deep-sea study", "long-range deep-sea fishing vessel", "satellite that finds rich fishing zones", "robot that cleans oil from the sea bed"],
    "Why: Matsya 6000 is the submersible of the Samudrayaan project. It is being made by the National Institute of Ocean Technology (NIOT), Chennai, to take three people to a depth of 6,000 metres to study minerals and deep-sea life. Grew from: 2021 Q8 (a wrong statement about the Deep Ocean Mission). Family: the Mission was approved in 2021 and is run by the Ministry of Earth Sciences; polymetallic nodules hold manganese, nickel, cobalt and copper; 'Samudra Manthan' (2026) is a different scheme, for offshore oil and gas.")

# ---------------------------------------------------------------- (i) Environment (10)
add(ENV, "What is edge species?",
    ["The species which occur abundantly in the ecotone", "Species on the verge of extinction", "Rare species", "Endemic species"],
    "Why: An ecotone is the zone where two communities meet, such as the line between a forest and a grassland, or a mangrove between sea and land. Such a zone often has more kinds and more numbers of living things; this is the edge effect. Species that live mostly or most abundantly there are edge species. Trap: 'on the edge of extinction' sounds right but is an endangered species. Family: endemic, found in one region only; keystone, with a large effect for its numbers; flagship, used to win public support; umbrella, whose protection also protects others.",
    src="2025 Q84")

add(ENV, "By 2030, the National Green Hydrogen Mission aims to give India the capacity to make how much green hydrogen a year?",
    ["5 million tonnes", "50 million tonnes", "1 million tonnes", "25 million tonnes"],
    "Why: The Mission, approved in January 2023, aims at a capacity of at least 5 million metric tonnes a year by 2030, with about 125 GW of new renewable power. Green hydrogen is made by splitting water with electricity from renewable sources. Grew from: 2021 Q98 (the largest solar park). Family: the Mission is under the Ministry of New and Renewable Energy; grey hydrogen is made from natural gas, and blue hydrogen is the same with the carbon captured; India aims at 500 GW of non-fossil power capacity by 2030 and net zero by 2070.")

add(ENV, "Which one of the following pairs (year – theme of Earth Day) is NOT correctly matched?",
    ["2022 – Restore Our Earth", "2023 – Invest in Our Planet", "2024 – Planet vs. Plastics", "2025 – Our Power, Our Planet"],
    "Why: 'Restore Our Earth' was the theme of 2021. In 2022 the theme was 'Invest in Our Planet', and it was used again in 2023. 'Our Power, Our Planet' was also used twice, in 2025 and 2026. Grew from: 2018 Q61, 2021 Q10 and 2025 Q2; the Earth Day theme was asked in all three papers, and 2025 asked for the year before. Family: 2018, End Plastic Pollution; 2020, Climate Action; Earth Day is 22 April and began in 1970; World Environment Day is 5 June.",
    k="not")

add(ENV, "The number and variety of species within a single habitat or community is called:",
    ["Alpha diversity", "Beta diversity", "Gamma diversity", "Genetic diversity"],
    "Why: Alpha diversity is the diversity inside one place, such as one pond or one patch of forest. Beta diversity is the change in species from one habitat to the next, and gamma diversity is the total over a large region. R. H. Whittaker gave these three terms. Grew from: 2021 Q97 (gamma diversity). Family: the three levels of biodiversity are genetic, species and ecosystem; the word 'biodiversity' was made popular by E. O. Wilson; Norman Myers gave the idea of hotspots.")

add(ENV, "Sacred groves, small forests that villagers protect for religious reasons, are an example of:",
    ["in-situ conservation", "ex-situ conservation", "social forestry", "shifting cultivation"],
    "Why: In-situ conservation means protecting plants and animals in their own natural place. In a sacred grove nobody may cut a tree or hunt, so old species live on there. Odisha's groves are called 'jahera' among many tribes; Meghalaya's are 'Law Kyntang', and Rajasthan's are 'Orans'. Grew from: 2021 Q94 and Q97 (hotspots and diversity). Family: in-situ: national parks, sanctuaries, biosphere reserves; ex-situ: zoos, botanical gardens, seed banks and cryopreservation, where the species is kept outside its home.")

add(ENV, "Which is not mentioned as a greenhouse gas in the Kyoto Protocol to the UN Framework Convention on Climate Change?",
    ["Carbon monoxide", "Carbon dioxide", "Methane", "Nitrous oxide"],
    "Why: The Kyoto Protocol named six greenhouse gases: carbon dioxide, methane, nitrous oxide, hydrofluorocarbons (HFCs), perfluorocarbons (PFCs) and sulphur hexafluoride. Nitrogen trifluoride was added in 2012 by the Doha Amendment. Carbon monoxide is a poisonous air pollutant, but it is not on the list. Family: the Protocol was adopted on 11 December 1997 (asked in 2025 Q69) and came into force on 16 February 2005; the Montreal Protocol deals with gases that harm the ozone layer; the Paris Agreement came in 2015.",
    k="one", src="2018 Q63")

add(ENV, "In the India State of Forest Report, land is called 'very dense forest' when its tree canopy density is at least:",
    ["70%", "40%", "50%", "90%"],
    "Why: Canopy density is the share of the ground covered by the tops of the trees. At 70% and above the land is very dense forest, from 40% to below 70% it is moderately dense forest, and from 10% to below 40% it is open forest. Below 10% it is scrub, which is not counted as forest cover. Grew from: 2025 Q92 and 2018 Q48 (forest share of the States). Family: the report is made by the Forest Survey of India, Dehradun, every two years since 1987; the National Forest Policy of 1988 aims at one-third of the land under forest and tree cover.")

add(ENV, "India's National Air Quality Index sorts the quality of air into how many categories, from 'Good' to 'Severe'?",
    ["Six", "Four", "Eight", "Ten"],
    "Why: The six are Good (0–50), Satisfactory (51–100), Moderate (101–200), Poor (201–300), Very Poor (301–400) and Severe (401–500). Trap: eight is the number of pollutants measured, not of categories. Grew from: 2021 Q96 (how often air is checked) and 2025 Q26 (the pollution index of the CPCB). Family: the index was launched in 2014-15 by the Environment Ministry and the Central Pollution Control Board; its slogan is 'One Number, One Colour, One Description'; the Air Act is of 1981 and the Water Act of 1974.")

add(ENV, "Which wetland was announced as India's 100th Ramsar site on World Environment Day, 5 June 2026?",
    ["Surha Tal, Uttar Pradesh", "Sukhna Lake, Chandigarh", "Ansupa Lake, Odisha", "Loktak Lake, Manipur"],
    "Why: Surha Tal, also called the Jai Prakash Narayan Bird Sanctuary, is an oxbow lake of the Ganga. Trap: Sukhna Lake joined the list later, in October 2026. Ansupa (2021) and Loktak (1990) were already on it. Grew from: 2018 Q70 (what Manas is known for) and 2021 Q92 (a new national park). Family: the Ramsar Convention was signed in Iran in 1971 and India joined in 1982; the first Indian sites were Chilika and Keoladeo (1981); Tamil Nadu has the most sites; Odisha has six.",
    n=True)

add(ENV, "Consider the following statements:\n1. The Rotterdam Convention deals with trade in endangered animals and plants.\n2. The Vienna Convention of 1985 deals with the protection of the ozone layer.\nWhich of the statements given above is/are correct?",
    S12, "Why: Statement 1 is wrong. Trade in endangered species is the subject of CITES (Washington, 1973). The Rotterdam Convention (1998) is about trade in dangerous chemicals and pesticides: a country must give its 'prior informed consent' before they are sent to it. Statement 2 is right; the Montreal Protocol of 1987 was made under the Vienna Convention. Grew from: 2021 Q16 (Minamata Convention, mercury). Family: Basel, hazardous waste; Stockholm, persistent organic pollutants; Cartagena, living modified organisms; Nagoya, sharing of genetic resources.",
    k="stmt", a=1)

# ---------------------------------------------------------------- (j) Institutions (8)
add(INS, "How many times has India served as a non-permanent member of the UN Security Council, counting the term of 2021–22?",
    ["Eight", "Five", "Six", "Ten"],
    "Why: India's eight terms were 1950–51, 1967–68, 1972–73, 1977–78, 1984–85, 1991–92, 2011–12 and 2021–22. India wants a permanent seat, together with Japan, Germany and Brazil, a group called the G4. Grew from: 2021 Q57 and Q58 and 2018 Q99 (the Security Council was asked twice in one paper). Family: the Council has 15 members, 5 permanent and 10 elected for two years by the General Assembly with a two-thirds majority; the presidency changes every month in alphabetical order.")

add(INS, "Where is the headquarters of the UN Tourism agency, earlier known as the World Tourism Organization (UNWTO)?",
    ["Madrid", "Geneva", "Paris", "Vienna"],
    "Why: UN Tourism, the new name used since January 2024, has its headquarters at Madrid in Spain. Its day is World Tourism Day, 27 September. Grew from: 2021 Q55 (headquarters of NATO, Brussels) and 2025 Q8 (SpaceX). Family: Geneva: WHO, ILO, WTO, WMO and WIPO; Paris: UNESCO; Vienna: IAEA, OPEC and UNIDO; Rome: FAO and WFP; London: IMO and Amnesty International; Montreal: ICAO; Berne: UPU.")

add(INS, "The five principles of Panchsheel were first formally set out in an agreement of April 1954 between India and China on:",
    ["trade and contact with the Tibet region", "the McMahon Line", "sharing the waters of the Brahmaputra", "the status of Aksai Chin"],
    "Why: Panchsheel was in the opening part of the Agreement on Trade and Intercourse between the Tibet Region of China and India, signed on 29 April 1954. The five are respect for each other's territory, non-aggression, non-interference, equality, and peaceful co-existence. Grew from: 2021 Q30 (what Panchsheel repeats: the UN Charter). Family: Nehru and Zhou Enlai stood behind it; the Bandung Conference (1955) took the ideas further; the Non-Aligned Movement's first summit was at Belgrade in 1961.")

add(INS, "Which country joined SAARC in 2007 as its eighth member?",
    ["Afghanistan", "Myanmar", "Maldives", "Bhutan"],
    "Why: Afghanistan joined at the 14th SAARC summit in New Delhi in April 2007. The seven founding members of 1985 were India, Pakistan, Bangladesh, Sri Lanka, Nepal, Bhutan and the Maldives. Myanmar is only an observer, though it is a member of BIMSTEC. Grew from: 2021 Q13 (which country is not a member of SAARC). Family: SAARC was founded at Dhaka on 8 December 1985 and its Secretariat is at Kathmandu; the last summit was the 18th, at Kathmandu in 2014; BIMSTEC has its Secretariat at Dhaka.")

add(INS, "In May 2026 the WHO declared an Ebola outbreak in the DR Congo and Uganda a 'Public Health Emergency of International Concern'. Under which rules is such an emergency declared?",
    ["International Health Regulations, 2005", "Alma-Ata Declaration, 1978", "Geneva Conventions, 1949", "Codex Alimentarius"],
    "Why: The International Health Regulations (2005) bind all WHO members to report dangerous outbreaks, and they let the Director-General declare such an emergency on the advice of an expert committee. The outbreak of 2026 was of the rare Bundibugyo kind of Ebola. Traps: Alma-Ata was about primary health care ('Health for All'), the Geneva Conventions are about war, and the Codex is about food standards. Grew from: 2025 Q5 (the WMO) and 2018 Q97 (UN agencies). Family: the WHO was set up on 7 April 1948 at Geneva; the USA left it in January 2026.",
    n=True)

add(INS, "In 2026 the Indian Navy for the first time led a task force (CTF 154) of the Combined Maritime Forces. Where is the headquarters of the Combined Maritime Forces?",
    ["Manama, Bahrain", "Doha, Qatar", "Muscat, Oman", "Djibouti"],
    "Why: The Combined Maritime Forces, a US-led partnership of more than 40 navies, works from Manama, where the US Fifth Fleet is also based. India led Combined Task Force 154, which trains the partner navies, from February to October 2026. Grew from: 2021 Q55 (headquarters of NATO). Family: CTF 150, maritime security; CTF 151, against piracy; CTF 152, the Gulf; CTF 153, the Red Sea; the Indian Ocean Naval Symposium (IONS) was started by India in 2008.",
    n=True)

add(INS, "Which city hosted the third India–Nordic Summit in May 2026?",
    ["Oslo", "Stockholm", "Copenhagen", "Helsinki"],
    "Why: The third summit was held on 19 May 2026 at Oslo, the capital of Norway. It was the first visit to Norway by an Indian Prime Minister since Indira Gandhi in 1983. The first summit was at Stockholm in 2018 and the second at Copenhagen in 2022; Finland is to host the fourth. Grew from: 2021 Q53 and Q56 and 2025 Q44 (who hosted a summit). Family: the five Nordic countries are Denmark, Finland, Iceland, Norway and Sweden; the trade pact with EFTA, which includes Norway and Iceland, came into force on 1 October 2025.",
    n=True)

add(INS, "Which one of the following pairs (report – publisher) is NOT correctly matched?",
    ["Global Risks Report – World Bank", "Global Financial Stability Report – International Monetary Fund", "State of World Population – UNFPA", "Global Wage Report – International Labour Organization"],
    "Why: The Global Risks Report is published by the World Economic Forum (WEF) every January, just before its Davos meeting. The other three pairs are right. The IMF brings out the Global Financial Stability Report twice a year, along with the World Economic Outlook and the Fiscal Monitor. Grew from: 2021 Q15 ('South Asia Economic Focus' is by the World Bank). Family: World Bank: Global Economic Prospects and the World Development Report; UNCTAD: World Investment Report; UNDP: Human Development Report; WEF: Global Gender Gap Report.",
    k="not")
