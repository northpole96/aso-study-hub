# GS Mock 13: exam-level paper (user, 1 Jan 2027), made to the GS Mock 12 standard: 28 easy / 50 medium / 22 hard.
# Planned by hand. LEVEL holds one tag per question: (difficulty E/M/H, 1 if its small topic was asked in 2015-2025).
# Two exact past questions (src). News facts from the news bank, the doubtful ones checked on the web on 1 Jan 2027.
# First option is right unless a is given.

S12 = ["Only 1", "Only 2", "Both 1 and 2", "Neither 1 nor 2"]
def M(a, b, c, d):
    return "a-%d, b-%d, c-%d, d-%d" % (a, b, c, d)

META = dict(
    paper="ga",
    title="ASO GS Mock 13",
    hub_title="GS Mock 13 · level of the 2021 and 2025 papers",
    masthead="GS Mock 13",
    heading="General Awareness Paper I · Exam level",
    tagline="100 new questions with the <b>pattern and difficulty</b><br>of the <b>2021 and 2025</b> papers.",
    key="aso-gs-mock-2027-13",
    code="GS13",
    out="ga/mocks/gs-mock-13.html",
    minutes=90,
    seed=20270413,
    order="mixed",
    date="1 Jan 2027",
    intro=[
        "This mock has the same level as GS Mock 12 and the real papers: 28 easy, 50 medium and 22 hard questions.",
        "More than half of the questions are on small topics that OPSC has asked before, such as writs, the Sarkaria Commission, ocean currents and world days, but from a new side. The rest are new. Two questions are exact past questions, because the real paper also repeats one or two.",
    ],
    weights_note="Subject counts and question types are the average of the 2021 and 2025 papers: 10 statement questions, 6 match-the-lists, 2 arrange-in-order, 14 “which is not correct” and 68 plain questions.",
)

Q, LEVEL = [], []
def add(d, old, s, q, o, e, k="one", n=False, c=False, a=None, **x):
    r = dict(s=s, q=q, o=o, e=e, k=k, n=n, c=c, a=a); r.update(x); Q.append(r); LEVEL.append((d, old))

GN, HI, PO, GO, EC, IN = "General News", "Modern History", "Polity", "Governance", "Economy", "Institutions"
DE, WG, IG, OD, EN, SC = "Defence", "World Geography", "India Geography", "Odisha", "Environment", "Science & Tech"

# ------------------------------------------------------------------ Polity (16)
add("M", 0, PO, "What is the quorum needed to hold a sitting of either House of Parliament?",
    ["One-tenth of the total members", "One-fourth of the total members", "One-third of the total members", "One-half of the total members"],
    "Quorum is the smallest number of members who must be present. Article 100 fixes it at one-tenth of the total members of the House. If it is not there, the presiding officer adjourns the House or stops the sitting for some time.")
add("H", 1, PO, "The value of an MLA's vote in the election of the President is at present worked out from the population figures of which Census?",
    ["1971", "1951", "1991", "2011"],
    "The 42nd Amendment froze the figures at the 1971 Census, and the 84th Amendment kept the freeze until the figures of the first Census after 2026 are published. 2011 is the trap, because it is the last Census held. Article 55, which deals with this election, was asked in 2021.")
add("E", 1, PO, "Which writ is issued to free a person who has been kept in unlawful detention?",
    ["Habeas Corpus", "Mandamus", "Certiorari", "Quo Warranto"],
    "Habeas Corpus means 'to have the body'. The court orders that the detained person be brought before it. Mandamus (asked in 2018) orders a public authority to do its duty, Certiorari cancels the order of a lower court, and Quo Warranto asks by what authority a person holds a public office.")
add("E", 1, PO, "Who among the following is NOT appointed by the President of India?",
    ["Speaker of the Lok Sabha", "Comptroller and Auditor General", "Attorney General", "Chairman of the UPSC"],
    "The members of the Lok Sabha elect the Speaker from among themselves (Article 93). The President appoints the CAG (Article 148, asked in 2021), the Attorney General (Article 76) and the Chairman and members of the UPSC (Article 316).", k="not")
add("M", 1, PO, "Which Constitutional Amendment ended the privy purses and special privileges of the former rulers of princely States?",
    ["26th Amendment", "24th Amendment", "31st Amendment", "44th Amendment"],
    "A privy purse was a yearly payment to the former rulers. The 26th Amendment (1971) ended it, in the time of Indira Gandhi. The 24th (1971) said that Parliament can amend any part of the Constitution, including Fundamental Rights, and the 44th (1978) removed the right to property from the Fundamental Rights.")
add("M", 0, PO, "Match the Parts of the Constitution with their subjects:\na. Part IX\nb. Part IX-A\nc. Part XVIII\nd. Part XX\n1. Amendment of the Constitution\n2. Municipalities\n3. Emergency provisions\n4. Panchayats",
    [M(4, 2, 3, 1), M(2, 4, 3, 1), M(4, 2, 1, 3), M(3, 4, 2, 1)],
    "Part IX (Panchayats) came with the 73rd Amendment and Part IX-A (Municipalities) with the 74th. Part XVIII has the Emergency Articles 352 to 360. Part XX has only one Article, 368. Learn also Part III (Fundamental Rights), Part IV (Directive Principles) and Part IV-A (Fundamental Duties).", k="match")
add("E", 0, PO, "Who administers the oath of office to the President of India?",
    ["The Chief Justice of India", "The Vice-President", "The Speaker of the Lok Sabha", "The outgoing President"],
    "Article 60 gives this duty to the Chief Justice of India, and if the Chief Justice is absent, to the seniormost judge of the Supreme Court. The President then gives the oath to the Vice-President and the ministers. The Governor takes the oath before the Chief Justice of the High Court.")
add("M", 1, PO, "Which one of the following Directive Principles is NOT based on Gandhian ideas?",
    ["Uniform Civil Code", "Organisation of village panchayats", "Promotion of cottage industries", "Prohibition of intoxicating drinks"],
    "The Uniform Civil Code (Article 44) is counted among the liberal principles. The Gandhian ones are village panchayats (Article 40), cottage industries (43), help to weaker sections (46), prohibition of liquor (47) and protection of cows (48). A Directive Principle question came in 2025.", k="not")
add("H", 0, PO, "Who was the first Comptroller and Auditor General of independent India?",
    ["V. Narahari Rao", "A. K. Chanda", "Sukumar Sen", "H. J. Kania"],
    "V. Narahari Rao held the post from 1948 to 1954, and A. K. Chanda came after him. Sukumar Sen was the first Chief Election Commissioner and H. J. Kania the first Chief Justice of India. OPSC asked the first Speaker in 2018 and the first NHRC Chairperson in 2021.")
add("M", 0, PO, "To whom does the Speaker of the Lok Sabha send the letter of resignation?",
    ["The Deputy Speaker", "The President", "The Prime Minister", "The Secretary-General of the Lok Sabha"],
    "Under Article 94, the Speaker resigns to the Deputy Speaker, and the Deputy Speaker resigns to the Speaker. The President is the trap. The Vice-President resigns to the President, and the President resigns to the Vice-President.")
add("M", 0, PO, "Consider the following statements about a No-Confidence Motion:\n1. It can be moved in either House of Parliament.\n2. It must state the reasons for which it is moved.\nWhich of the above statements is/are correct?",
    S12, "Both are wrong. The motion can be moved only in the Lok Sabha, because the Council of Ministers is responsible to that House (Article 75). No reason has to be given. At least 50 members must support it before it is admitted. A censure motion is different: it must give reasons.", k="stmt", a=3)
add("H", 0, PO, "Under which Article can the Supreme Court review its own judgment?",
    ["Article 137", "Article 129", "Article 131", "Article 143"],
    "Article 137 gives the power of review. Article 129 makes the Supreme Court a court of record, Article 131 gives its original jurisdiction (for example, disputes between the Centre and a State), and under Article 143 the President can ask for its opinion.")
add("E", 1, PO, "What is an advance grant made by the Parliament pending regular passage of the budget called?",
    ["Vote on Account", "Appropriation Bill", "Vote on Credit", "Supplementary Grant"],
    "A Vote on Account (Article 116) lets the government spend for a short time until the full budget is passed. An Appropriation Bill allows money to be taken from the Consolidated Fund. A Supplementary Grant is asked for when the money already given is not enough.", src="2018 Q37")
add("M", 1, PO, "Consider the following statements about the Sarkaria Commission:\n1. It was set up in 2007.\n2. It recommended a permanent Inter-State Council.\nWhich of the above statements is/are correct?",
    S12, "Only the second is correct. The Sarkaria Commission on Centre-State relations was set up in 1983. The one of 2007 is the Punchhi Commission, on the same subject. The Inter-State Council (Article 263) was formed in 1990. OPSC asked about the Sarkaria Commission and Governors in 2025.", k="stmt", a=1)
add("M", 0, PO, "Who was the Constitutional Adviser to the Constituent Assembly of India?",
    ["B. N. Rau", "K. M. Munshi", "Alladi Krishnaswami Ayyar", "Gopalaswami Ayyangar"],
    "Sir B. N. Rau made the first draft of the Constitution and travelled to other countries to study theirs. He was not a member of the Assembly. The other three were members of the Drafting Committee, headed by Dr. B. R. Ambedkar.")
add("H", 1, PO, "The 'Paris Principles', accepted by the UN General Assembly in 1993, are the standards for",
    ["national human rights institutions", "climate change agreements", "the protection of refugees", "the treatment of prisoners of war"],
    "They say that a human rights body must be independent and have enough power and money. The NHRC of India, set up in October 1993, is measured by them. The Paris Agreement of 2015 is about climate, and this is the trap. The Geneva Conventions deal with prisoners of war. The NHRC came in 2018 and 2021.")

# ------------------------------------------------------------------ Modern History (12)
add("E", 1, HI, "Mahatma Gandhi gave the call 'Do or Die' at the start of which movement?",
    ["Quit India Movement", "Non-Cooperation Movement", "Civil Disobedience Movement", "Individual Satyagraha"],
    "He gave it on 8 August 1942 at Gowalia Tank, Bombay. The next morning the main leaders were arrested. Non-Cooperation began in 1920, Civil Disobedience with the Dandi March in 1930 (asked in 2018), and Individual Satyagraha in 1940 with Vinoba Bhave.")
add("M", 1, HI, "At which annual session, held in December 1920, did the Congress confirm the programme of Non-Cooperation?",
    ["Nagpur", "Calcutta", "Amritsar", "Gaya"],
    "The plan was first accepted at a special session at Calcutta in September 1920, and the annual session at Nagpur confirmed it in December. Calcutta is the trap. Amritsar was in 1919 and Gaya in 1922. Congress sessions came in 2015, 2018 and 2025.")
add("M", 1, HI, "How much money did the Charter Act of 1813 set apart every year for education in India?",
    ["One lakh rupees", "Ten thousand rupees", "Ten lakh rupees", "One crore rupees"],
    "It was the first time that the Company took any duty for education. Clause 43 of this Act, which has this rule, was asked in 2021. The fight over how to use the money, English or Indian learning, ended with Macaulay's Minute of 1835.")
add("M", 1, HI, "The Hunter Commission of 1882 gave most attention to which kind of education?",
    ["Primary education", "University education", "Technical education", "Teaching of medicine"],
    "It was set up in the time of Lord Ripon and asked that local bodies look after primary schools. Universities were the work of the Raleigh Commission (1902) and the Sadler Commission (1917). Another Hunter Committee, of 1919, looked into the Jallianwala Bagh massacre. The order of these bodies was asked in 2025.")
add("H", 1, HI, "The first issue of the weekly paper 'Ghadar', in November 1913, was brought out in which language?",
    ["Urdu", "Punjabi", "Hindi", "English"],
    "It came out from San Francisco on 1 November 1913 in Urdu, and the Punjabi (Gurmukhi) edition followed soon after. Most readers were Punjabis, so Punjabi is the trap. The headquarters of the Ghadar Party was asked in 2018. Ghadar means revolt.")
add("H", 0, HI, "Who was elected president of the All India Khilafat Conference held at Delhi in November 1919?",
    ["Mahatma Gandhi", "Maulana Mohammad Ali", "Hakim Ajmal Khan", "M. A. Ansari"],
    "The Khilafat Movement wanted to protect the Sultan of Turkey, the Caliph of the Muslims, after the First World War. Gandhi saw in it a chance for Hindu-Muslim unity. The brothers Mohammad Ali and Shaukat Ali were its best-known leaders, but they were in jail at that time.")
add("M", 1, HI, "Which Sultan of Kashmir, known for his religious tolerance, is called the 'Akbar of Kashmir'?",
    ["Zain-ul-Abidin", "Sikandar Shah Miri", "Shah Mir", "Yusuf Shah Chak"],
    "Zain-ul-Abidin (15th century) is also called Budshah, the Great King. He called back the Hindus who had left and had Sanskrit works translated. His father was Sikandar, called 'but shikan' (breaker of idols), asked in 2021. Shah Mir started the line.")
add("M", 1, HI, "Mahatma Gandhi first wrote his book 'Hind Swaraj' (1909) in which language?",
    ["Gujarati", "English", "Hindi", "Marathi"],
    "He wrote it on a ship while going from England to South Africa. The English version, by Gandhi himself, came in 1910. The book attacks modern machine civilisation. The pair of Gandhi and 'Hind Swaraj' was asked in 2021.")
add("M", 1, HI, "The Treaty of Salbai (1782) brought to an end the",
    ["First Anglo-Maratha War", "Second Anglo-Maratha War", "First Anglo-Mysore War", "Second Anglo-Mysore War"],
    "It gave about twenty years of peace between the British and the Marathas. The Treaty of Bassein (1802), asked in 2018, led to the Second Anglo-Maratha War. The First Anglo-Mysore War ended with the Treaty of Madras (1769) and the Second with the Treaty of Mangalore (1784).")
add("M", 1, HI, "Which one of the following did NOT take place during the tenure of Lord Curzon?",
    ["Shifting of the capital to Delhi", "Indian Universities Act", "Partition of Bengal", "Ancient Monuments Preservation Act"],
    "The shift of the capital from Calcutta to Delhi was announced at the Delhi Durbar of 1911, when Lord Hardinge II was Viceroy. The other three are of Curzon's time (1899-1905): both Acts in 1904 and the Partition of Bengal in 1905. A wrong pair of Act and Viceroy was asked in 2025.", k="not")
add("M", 1, HI, "Arrange the following events in the correct order of time:\ni. Founding of the Home Rule Leagues\nii. Founding of the Muslim League\niii. Split of the Congress at Surat\niv. Cancellation of the Partition of Bengal",
    ["ii, iii, iv, i", "iii, ii, iv, i", "ii, iv, iii, i", "iii, iv, i, ii"],
    "Muslim League (Dacca, 1906), Surat split (1907), end of the Partition of Bengal (1911), Home Rule Leagues of Tilak and Annie Besant (1916). Order-of-events questions came in 2015 and 2018.", k="order")
add("E", 0, HI, "Who among the following is known as 'Frontier Gandhi'?",
    ["Khan Abdul Ghaffar Khan", "Maulana Abul Kalam Azad", "C. Rajagopalachari", "Vinoba Bhave"],
    "He worked in the North-West Frontier Province and built the group of non-violent volunteers called Khudai Khidmatgar, or Red Shirts. He got the Bharat Ratna in 1987, the first person who was not an Indian citizen to get it.")

# ------------------------------------------------------------------ Defence (12)
add("M", 0, DE, "'Aravalli', for which HAL and Safran of France signed the final contract in August 2026, is the name of",
    ["a helicopter engine", "a stealth frigate", "an air defence missile", "a light tank"],
    "The engine is meant for the 13-tonne Indian Multi-Role Helicopter, which is planned to take the place of the Mi-17. Safran is a French company that also makes the engine of the Rafale.", n=True)
add("E", 1, DE, "Who took over as the Chief of the Army Staff on 30 June 2026?",
    ["General Dhiraj Seth", "General Upendra Dwivedi", "General Manoj Pande", "General N. S. Raja Subramani"],
    "He followed General Upendra Dwivedi and had been the Vice Chief. General N. S. Raja Subramani became the Chief of Defence Staff on 31 May 2026. A service chief was asked in 2021.", n=True)
add("E", 1, DE, "'Iron Dome' is the air defence system of which country?",
    ["Israel", "United States", "Russia", "Türkiye"],
    "Iron Dome shoots down short-range rockets. 'Golden Dome', asked in 2025, is the plan of the United States. The S-400, asked in 2021, is Russian, and Türkiye calls its own plan 'Steel Dome'.")
add("M", 1, DE, "A Vice Admiral of the Indian Navy is equal in rank to which officer of the Indian Army?",
    ["Lieutenant General", "Major General", "Brigadier", "General"],
    "The ladder is: Commodore = Brigadier, Rear Admiral = Major General, Vice Admiral = Lieutenant General, Admiral = General. In the Air Force the same rank is Air Marshal. OPSC asked the rank of Squadron Leader in 2021.")
add("H", 0, DE, "'Vayam Rakshamah' (We Protect) is the motto of the",
    ["Indian Coast Guard", "National Security Guard", "Indian Navy", "Border Security Force"],
    "The Coast Guard was formed in 1977 and works under the Ministry of Defence. The motto of the Navy is 'Sham No Varunah', of the NSG 'Sarvatra Sarvottam Suraksha', and of the BSF 'Duty unto Death'.")
add("H", 0, DE, "The motto of the Indian Air Force, 'Nabhah Sparsham Deeptam', is taken from the",
    ["Bhagavad Gita", "Rig Veda", "Mundaka Upanishad", "Ramayana"],
    "It means 'Touch the sky with glory' and comes from the eleventh chapter of the Gita. 'Satyameva Jayate', on the national emblem, is from the Mundaka Upanishad. The Navy's motto 'Sham No Varunah' is from the Vedas.")
add("M", 0, DE, "From which base did the Indian Navy's P-8I aircraft take part in RIMPAC 2026, the world's largest naval exercise?",
    ["Pearl Harbor, Hawaii", "Guam", "Yokosuka, Japan", "Darwin, Australia"],
    "RIMPAC means Rim of the Pacific. The United States Navy holds it every two years around Hawaii. In 2026 it was the 30th edition, with about 30 nations. The P-8I is an aircraft that hunts submarines.", n=True)
add("H", 0, DE, "Which one of the following Commands of the Indian Air Force is NOT correctly matched with its headquarters?",
    ["Central Air Command - Nagpur", "Training Command - Bengaluru", "Eastern Air Command - Shillong", "South Western Air Command - Gandhinagar"],
    "Central Air Command is at Prayagraj. Nagpur has the Maintenance Command. The other two are Western Air Command at New Delhi and Southern Air Command at Thiruvananthapuram. The Air Force has seven commands in all.", k="not")
add("E", 1, DE, "Consider the following statements about Arjun:\n1. It is a main battle tank of the Indian Army.\n2. It was developed by DRDO.\nWhich of the above statements is/are correct?",
    S12, "Both are correct. Arjun was India's first indigenous battle tank (asked in 2018) and is named after the hero of the Mahabharata. It is made at Avadi near Chennai. The T-90 Bhishma is of Russian design, and Zorawar is a new light tank for the mountains.", k="stmt", a=2)
add("M", 1, DE, "Match the missiles with their types:\na. Nag\nb. Astra\nc. Akash\nd. Prithvi\n1. Air-to-air\n2. Anti-tank\n3. Surface-to-surface\n4. Surface-to-air",
    [M(2, 1, 4, 3), M(2, 4, 1, 3), M(4, 1, 2, 3), M(1, 2, 4, 3)],
    "Nag destroys tanks, Astra is fired from one aircraft at another, Akash is fired from the ground at aircraft, and Prithvi is a ballistic missile that goes from land to land. The type of the Pralay missile (surface-to-surface) was the trap in 2025.", k="match")
add("E", 0, DE, "Which force guards most of the airports and the Delhi Metro in India?",
    ["Central Industrial Security Force", "Central Reserve Police Force", "Border Security Force", "Sashastra Seema Bal"],
    "The CISF was set up in 1969 to guard public sector factories, and now it also guards airports, metros and the Taj Mahal. The BSF guards the borders with Pakistan and Bangladesh, and the SSB those with Nepal and Bhutan. All of them work under the Home Ministry.")
add("M", 1, DE, "Which one of the following joint exercises is NOT held between India and the United States?",
    ["Ajeya Warrior", "Yudh Abhyas", "Vajra Prahar", "Cope India"],
    "Ajeya Warrior is the army exercise with the United Kingdom. With the United States, India holds Yudh Abhyas (armies), Vajra Prahar (special forces) and Cope India (air forces). OPSC asked the country of an exercise in 2021 and twice in 2025.", k="not")

# ------------------------------------------------------------------ Environment (12)
add("E", 0, EN, "CITES is an international agreement that controls",
    ["trade in endangered wild animals and plants", "the movement of hazardous wastes", "the use of mercury", "gases that harm the ozone layer"],
    "CITES was signed at Washington in 1973. The movement of hazardous wastes comes under the Basel Convention, mercury under the Minamata Convention (asked in 2021), and the ozone layer under the Montreal Protocol.")
add("M", 1, EN, "COP17 of the UN Convention to Combat Desertification was held in August 2026 in which country?",
    ["Mongolia", "Saudi Arabia", "Armenia", "Türkiye"],
    "It was held at Ulaanbaatar. Do not mix up the 2026 meetings: the COP17 on biological diversity was at Yerevan in Armenia, and COP31 on climate at Antalya in Türkiye. COP16 on desertification was at Riyadh in Saudi Arabia in 2024.", n=True)
add("E", 0, EN, "The increase in the amount of a poison such as DDT at each higher level of a food chain is called",
    ["biomagnification", "eutrophication", "biodegradation", "bioremediation"],
    "Living bodies cannot break down DDT, so it collects in fat and the top animals, such as eagles, get the largest dose. Eutrophication is the heavy growth of algae in a lake. Bioremediation is the use of microbes to clean pollution.")
add("M", 1, EN, "Plants that can grow in salty soil or salt water, such as mangroves, are called",
    ["halophytes", "xerophytes", "hydrophytes", "mesophytes"],
    "Halophytes can keep salt out or throw it off through their leaves. Xerophytes, such as the cactus, grow in dry places, hydrophytes, such as the lotus, in water, and mesophytes in places with a normal supply of water. The name of a kind of plant (hemiparasite) was asked in 2021.")
add("M", 1, EN, "Match the plants with the way they live:\na. Orchid on a tree\nb. Mistletoe\nc. Cuscuta (dodder)\nd. Lichen\n1. Full parasite\n2. Epiphyte\n3. Mutualism\n4. Hemiparasite",
    [M(2, 4, 1, 3), M(4, 2, 1, 3), M(2, 1, 4, 3), M(3, 4, 1, 2)],
    "An epiphyte only sits on a tree and takes no food from it. Mistletoe makes its own food but takes water from the host, so it is a hemiparasite (asked in 2021). Cuscuta has almost no green colour and takes everything. A lichen is a fungus and an alga that help each other.", k="match")
add("E", 0, EN, "The Chipko Movement is best known for",
    ["hugging trees to save them", "stopping a big dam", "cleaning the river Ganga", "protecting the tiger"],
    "It began in 1973 in the hills of Chamoli, now in Uttarakhand. Chandi Prasad Bhatt, Sunderlal Bahuguna and Gaura Devi are its main names. A similar movement in Karnataka is called Appiko. The best-known movement against a dam is the Narmada Bachao Andolan.")
add("E", 1, EN, "On which date is World Wetlands Day observed every year?",
    ["2 February", "22 March", "22 April", "5 June"],
    "The Ramsar Convention on wetlands was signed on 2 February 1971 at Ramsar in Iran. 22 March is World Water Day (asked in 2025), 22 April is Earth Day (asked in 2018, 2021 and 2025) and 5 June is World Environment Day.")
add("E", 0, EN, "Which one of the following is NOT a fossil fuel?",
    ["Biogas", "Coal", "Petroleum", "Natural gas"],
    "Fossil fuels were formed from dead plants and animals over millions of years. Biogas is made in a few weeks from cow dung and plant waste, so it can be made again and again. It is mainly methane. Burning fossil fuels is the main source of extra carbon dioxide in the air.", k="not")
add("H", 0, EN, "Glaw Lake, named in August 2026 as India's 101st Ramsar site, is in which State?",
    ["Arunachal Pradesh", "Sikkim", "Meghalaya", "Nagaland"],
    "It is the first Ramsar site of Arunachal Pradesh and lies inside the Kamlang Tiger Reserve. The Mishmi people hold it sacred. Chilika was the first Ramsar site of India, with Keoladeo, in 1981.", n=True)
add("M", 0, EN, "Consider the following statements:\n1. Project Elephant was started in 1992.\n2. The elephant is the National Heritage Animal of India.\nWhich of the above statements is/are correct?",
    S12, "Both are correct. The elephant got the title in 2010, while the tiger is the National Animal. Project Tiger is older, from 1973. In 2018 OPSC asked what Manas Sanctuary in Assam is known for.", k="stmt", a=2)
add("H", 1, EN, "The Pavagada Solar Park, one of the largest in India, is in which State?",
    ["Karnataka", "Rajasthan", "Gujarat", "Andhra Pradesh"],
    "Pavagada is in the dry Tumakuru district of Karnataka, where farmers gave their land on lease. Bhadla, asked in 2021, is in Rajasthan, and this is the trap.")
add("H", 1, EN, "The 'Baiji', a river dolphin declared functionally extinct after a search in 2006, lived in which river?",
    ["Yangtze", "Mekong", "Irrawaddy", "Amazon"],
    "The Baiji lived only in the Yangtze of China. Ships, dams and fishing nets finished it. 'Functionally extinct' means that too few are left for the species to go on. India's own river dolphin, of the Ganga, is the National Aquatic Animal. The first mammal lost to climate change was asked in 2025.")

# ------------------------------------------------------------------ General News (9)
add("E", 0, GN, "Which country won the men's FIFA World Cup in 2026?",
    ["Spain", "Argentina", "France", "Brazil"],
    "Spain beat Argentina 1-0 after extra time on 19 July 2026. It was the first World Cup with 48 teams, held in the USA, Canada and Mexico. Kylian Mbappé of France won the Golden Boot for the most goals.", n=True)
add("H", 1, GN, "Tommy Koh, one of the winners of the Ramon Magsaysay Award of 2026, belongs to which country?",
    ["Singapore", "Malaysia", "Philippines", "Indonesia"],
    "The other winners were Runa Khan of Bangladesh and Bo Kyi of Myanmar. The award is given at Manila in the Philippines and is often called Asia's Nobel Prize. The Indian winners of 2018 were asked that year.", n=True)
add("M", 1, GN, "Anant Nag, chosen for the Dadasaheb Phalke Award for 2024, is an actor known mainly for films in which language?",
    ["Kannada", "Malayalam", "Tamil", "Telugu"],
    "The Phalke Award is the highest film award of India. Mohanlal of Malayalam cinema received it for 2023. The awardee for 2017, Vinod Khanna, was asked in 2018.", n=True)
add("H", 0, GN, "In 2026 the UN General Assembly supported the 'Equal Earth' map in place of the Mercator map. Which continent's true size was the main reason?",
    ["Africa", "South America", "Asia", "Australia"],
    "Togo led the proposal. The Mercator map, made in 1569 for sailors, makes lands near the poles look too big. Greenland looks as large as Africa on it, though Africa is about 14 times larger. The Equal Earth map keeps true areas.", n=True)
add("M", 1, GN, "'Triumph of the Indian Republic', released in August 2026, is the autobiography of",
    ["Ram Nath Kovind", "Pratibha Patil", "M. Venkaiah Naidu", "Hamid Ansari"],
    "Ram Nath Kovind was the 14th President of India (2017-2022). Pratibha Patil was the 12th, and the other two were Vice-Presidents. The writers of new books were asked in 2018.", n=True)
add("M", 1, GN, "Péter Magyar, who became Prime Minister after the election of April 2026, belongs to which country?",
    ["Hungary", "Poland", "Austria", "Romania"],
    "His Tisza party ended the 16-year rule of Viktor Orbán. The capital of Hungary is Budapest. In 2018 OPSC asked the new Prime Minister of Italy.", n=True)
add("M", 0, GN, "Which three countries signed a joint defence agreement at Mecca in August 2026?",
    ["Saudi Arabia, Türkiye and Pakistan", "Saudi Arabia, Egypt and Jordan", "Saudi Arabia, Qatar and the UAE", "Saudi Arabia, Iran and Iraq"],
    "It was signed on 7 August 2026. It says that an armed attack on one will be seen as an attack on all three, like Article 5 of NATO. Saudi Arabia and Pakistan had already signed a defence agreement between the two of them in September 2025.", n=True)
add("E", 1, GN, "Which one of the following pairs of day and date is NOT correct?",
    ["Constitution Day - 26 January", "Hindi Diwas - 14 September", "National Sports Day - 29 August", "National Unity Day - 31 October"],
    "Constitution Day is 26 November, because the Constitution was adopted on that day in 1949. 26 January is Republic Day. National Sports Day is the birthday of Major Dhyan Chand and National Unity Day that of Sardar Patel. World Hindi Day (10 January) was asked in 2018.", k="not")
add("E", 1, GN, "Match the sports events of 2026 with the places where they were held:\na. Asian Games\nb. Commonwealth Games\nc. Youth Olympic Games\nd. Final of the men's T20 World Cup\n1. Glasgow\n2. Ahmedabad\n3. Aichi-Nagoya\n4. Dakar",
    [M(3, 1, 4, 2), M(1, 3, 4, 2), M(3, 4, 1, 2), M(4, 1, 2, 3)],
    "Aichi-Nagoya is in Japan, Glasgow in Scotland and Dakar in Senegal, the first place in Africa to hold an Olympic event. India won the T20 final at Ahmedabad, which will also host the Commonwealth Games of 2030.", k="match", n=True)

# ------------------------------------------------------------------ Institutions (8)
add("H", 1, IN, "The number of non-permanent members of the UN Security Council was raised from six to ten with effect from",
    ["1965", "1955", "1971", "1991"],
    "The UN Charter was changed for this, so the Council grew from 11 to 15 members. It has not grown since then, though India, Japan, Germany and Brazil (the G4) ask for more permanent seats. The non-permanent members were asked in 2021 and the permanent ones in 2018.")
add("M", 1, IN, "Consider the following statements about the Shanghai Cooperation Organisation (SCO):\n1. Its secretariat is at Beijing.\n2. India was one of its founding members.\nWhich of the above statements is/are correct?",
    S12, "Only the first is correct. The SCO was founded in 2001 by China, Russia, Kazakhstan, Kyrgyzstan, Tajikistan and Uzbekistan. India and Pakistan became full members in 2017. The name has Shanghai, but the secretariat is at Beijing. An SCO summit was asked in 2021.", k="stmt", a=0)
add("M", 1, IN, "Match the organisations with the cities of their headquarters:\na. BIMSTEC\nb. ASEAN\nc. SAARC\nd. OPEC\n1. Vienna\n2. Dhaka\n3. Jakarta\n4. Kathmandu",
    [M(2, 3, 4, 1), M(4, 3, 2, 1), M(2, 4, 3, 1), M(3, 2, 4, 1)],
    "BIMSTEC works from Dhaka, ASEAN from Jakarta, SAARC from Kathmandu and OPEC, the group of oil-selling countries, from Vienna. Dhaka and Kathmandu are easy to mix up. OPSC asked headquarters in 2015 and 2021.", k="match")
add("E", 0, IN, "The World Trade Organization (WTO) has its headquarters at",
    ["Geneva", "New York", "Washington, D.C.", "Paris"],
    "The WTO began on 1 January 1995 in place of GATT. Geneva also has the WHO, ILO, WMO and WIPO. The World Bank and the IMF are at Washington, D.C., and UNESCO is at Paris (asked in 2015).")
add("H", 1, IN, "Which one of the following currencies is NOT in the basket of the Special Drawing Rights (SDR) of the IMF?",
    ["Swiss franc", "Chinese renminbi", "Japanese yen", "British pound"],
    "The basket has five currencies: the US dollar, euro, Chinese renminbi, Japanese yen and British pound. The renminbi was added in 2016. The SDR is a reserve asset made by the IMF, and the link between the two was asked in 2015.", k="not")
add("M", 1, IN, "The treaty that created NATO was signed in 1949 at",
    ["Washington, D.C.", "Brussels", "Paris", "London"],
    "The North Atlantic Treaty was signed on 4 April 1949 by 12 countries. Brussels is the present headquarters (asked in 2021), and this is the trap. NATO has had 32 members since Sweden joined in 2024.")
add("M", 0, IN, "Consider the following statements about the International Labour Organization (ILO):\n1. It was set up in 1919.\n2. Governments, employers and workers all take part in it.\nWhich of the above statements is/are correct?",
    S12, "Both are correct. The ILO came from the Treaty of Versailles after the First World War, so it is older than the United Nations. It is the only UN agency with these three sides. It won the Nobel Peace Prize in 1969.", k="stmt", a=2)
add("E", 0, IN, "Which one of the following is NOT a member of the G7, whose 2026 summit was held in France?",
    ["Australia", "Canada", "Italy", "Japan"],
    "The G7 has Canada, France, Germany, Italy, Japan, the United Kingdom and the United States. The European Union also takes part. Russia was a member from 1998 to 2014, when the group was called the G8. The 2026 summit was at Évian-les-Bains.", k="not", n=True)

# ------------------------------------------------------------------ World Geography (8)
add("M", 1, WG, "Which one of the following volcanoes does NOT lie on the Pacific 'Ring of Fire'?",
    ["Mount Etna", "Mount Fuji", "Mount St. Helens", "Mount Pinatubo"],
    "Etna is on the island of Sicily in Italy, in the Mediterranean. Fuji is in Japan, St. Helens in the USA and Pinatubo in the Philippines, all around the Pacific Ocean. A volcano of Indonesia was asked in 2025.", k="not")
add("H", 1, WG, "Which one of the following pairs of mountain and type is NOT correct?",
    ["Vosges - Fold mountain", "Appalachians - Old fold mountain", "Andes - Young fold mountain", "Mauna Loa - Volcanic mountain"],
    "The Vosges in France is a block mountain. It was lifted up when the land beside it sank and formed the Rhine rift valley. The Black Forest on the other side is also a block mountain. Types of mountains were asked in a match question in 2021.", k="not")
add("E", 0, WG, "The International Date Line follows roughly which line of longitude?",
    ["180°", "0°", "90° East", "82½° East"],
    "It runs through the Pacific Ocean and bends at some places so that one country does not get two dates. 0° is the Prime Meridian at Greenwich, and 82½° East gives Indian Standard Time (asked in 2018).")
add("M", 1, WG, "Which one of the following is NOT a cold ocean current?",
    ["Agulhas Current", "California Current", "Canary Current", "Peru Current"],
    "The Agulhas is a warm current along the south-east coast of Africa. Cold currents flow along the west coasts of continents: California (North America), Canary (north-west Africa), Peru or Humboldt (South America) and Benguela (south-west Africa). A current was asked in 2021.", k="not")
add("M", 1, WG, "The San Andreas Fault in California lies between the North American Plate and the",
    ["Pacific Plate", "Nazca Plate", "Cocos Plate", "Juan de Fuca Plate"],
    "The two plates slide past each other, so it is a transform boundary. Land is neither made nor destroyed, but big earthquakes come, such as that of San Francisco in 1906. The Nazca Plate goes under South America. Pairs of plates were asked in 2021.")
add("M", 1, WG, "The Nile forms which type of delta?",
    ["Arcuate (fan-shaped)", "Bird-foot", "Cuspate (tooth-shaped)", "Estuarine"],
    "An arcuate delta has a curved outer edge like a fan. The Mississippi has the bird-foot type (asked in 2021), the Tiber in Italy is the usual example of the cuspate type, and the Narmada forms an estuary. The word delta comes from the shape of the Nile's, like the Greek letter Δ.")
add("E", 0, WG, "Consider the following statements about tides:\n1. Spring tides come on full moon and new moon days.\n2. Neap tides are higher than spring tides.\nWhich of the above statements is/are correct?",
    S12, "Only the first is correct. On full moon and new moon days the Sun, Moon and Earth are in one line, so the pull is strongest. Neap tides are weak tides. They come in the first and last quarter, when the Sun and the Moon pull at right angles.", k="stmt", a=0)
add("M", 1, WG, "In which month is the Earth nearest to the Sun?",
    ["January", "March", "July", "September"],
    "This position is called perihelion and comes around 3 January. The farthest position, aphelion, is around 4 July (asked in 2015). It shows that seasons do not depend on distance. They come from the tilt of the Earth's axis.")

# ------------------------------------------------------------------ Economy (6)
add("E", 0, EC, "Which organisation runs the Unified Payments Interface (UPI)?",
    ["National Payments Corporation of India", "Securities and Exchange Board of India", "State Bank of India", "NITI Aayog"],
    "The NPCI was set up in 2008 with the support of the RBI and banks. It also runs RuPay, IMPS and FASTag payments. UPI was started in 2016. NEFT and RTGS (asked in 2018) are run by the RBI itself.")
add("M", 1, EC, "The Human Development Index was the idea of which economist of Pakistan, who worked on it with Amartya Sen?",
    ["Mahbub ul Haq", "Muhammad Yunus", "Jagdish Bhagwati", "Simon Kuznets"],
    "The first Human Development Report came from the UNDP in 1990 (UNDP was asked in 2015). The index has three parts: health, education and income. Kuznets gave the modern idea of national income.")
add("M", 0, EC, "Consider the following statements about the Monetary Policy Committee:\n1. The Finance Minister is its Chairperson.\n2. Three of its six members are appointed by the Central Government from outside the RBI.\nWhich of the above statements is/are correct?",
    S12, "Only the second is correct. The Governor of the RBI is the Chairperson and has a second vote if the votes are equal. The committee was set up in 2016 and decides the repo rate. Its aim is to keep inflation at 4 per cent, with 2 per cent on either side.", k="stmt", a=1)
add("E", 0, EC, "India's trade agreement with which country, called CETA, came into force in July 2026?",
    ["United Kingdom", "New Zealand", "Oman", "Australia"],
    "CETA means Comprehensive Economic and Trade Agreement. It was signed on 24 July 2025 and came into force on 15 July 2026. The agreement with New Zealand came into force in October 2026. The one with Oman, signed at Muscat in December 2025, is called CEPA.", n=True)
add("H", 1, EC, "Which of the following Committees recommended the establishment of the National Stock Exchange (NSE) in India?",
    ["Pherwani Committee", "Narasimham Committee", "Rangarajan Committee", "Abid Hussain Committee"],
    "The Pherwani Committee gave its report in 1991, and the NSE was set up at Mumbai in 1992. The Narasimham Committee is about banking reforms, and the Abid Hussain Committee about small industries and trade policy. The Bombay Stock Exchange (1875) is the oldest in Asia.", src="2025 Q61")
add("M", 1, EC, "Which one of the following is NOT a capital receipt of the Government?",
    ["Income tax", "Market borrowing", "Sale of shares of public companies", "Recovery of loans"],
    "Income tax is a revenue receipt: it makes no debt and sells no property. A capital receipt either makes a debt (borrowing) or reduces what the government owns (sale of shares, loans paid back). Fiscal deficit was asked in 2025.", k="not")

# ------------------------------------------------------------------ Governance (5)
add("M", 1, GO, "The Northcote-Trevelyan Report of 1854 in Britain recommended that civil servants be chosen by",
    ["open competitive examination", "nomination by ministers", "election by the people", "promotion by age only"],
    "Before this, posts were given to friends and relatives. The report also asked for a permanent and neutral civil service, and that part was asked in 2021. For India, the Macaulay Committee of the same year ended the patronage of the Company, and the first open examination was held in London in 1855.")
add("H", 1, GO, "The Indian Institute of Public Administration was set up on the recommendation of",
    ["Paul H. Appleby", "A. D. Gorwala", "Gopalaswami Ayyangar", "D. S. Kothari"],
    "Appleby was an American expert who gave his report on Indian administration in 1953. It also led to the Organisation and Methods (O&M) Division. The Institute began in 1954, and the year was asked in 2025. Gorwala gave a report on public administration in 1951.")
add("M", 1, GO, "Consider the following statements about the right to information in India:\n1. A person asking for information must give the reason for it.\n2. Tamil Nadu was the first State to make a law on it.\nWhich of the above statements is/are correct?",
    S12, "Only the second is correct. Tamil Nadu made its law in 1997, eight years before the national Act of 2005. Under the Act no reason has to be given. Sweden made the first such law in the world, in 1766.", k="stmt", a=1)
add("M", 1, GO, "New rules of August 2026 make Indian Standard Time the only legal time of India. Under which law were they made?",
    ["Legal Metrology Act", "Information Technology Act", "Telecommunications Act", "Bureau of Indian Standards Act"],
    "Metrology is the science of measuring. This law of 2009 deals with weights and measures, and time is also a measure. Indian Standard Time is taken from 82½° East longitude, asked in 2018, and is 5½ hours ahead of Greenwich time.", n=True)
add("E", 0, GO, "'DigiLocker' is a service of the Government of India used for",
    ["storing documents", "paying income tax", "booking railway tickets", "filing police complaints"],
    "It was started in 2015 as a part of Digital India. A driving licence or mark sheet in DigiLocker is treated the same as the original paper. UMANG is one app for many government services, and BHASHINI (asked in 2021) is for Indian languages.")

# ------------------------------------------------------------------ India Geography (5)
add("E", 0, IG, "Which is the highest peak of the Western Ghats?",
    ["Anamudi", "Doddabetta", "Mahendragiri", "Kalsubai"],
    "Anamudi (2,695 m) is in Kerala and is the highest peak of South India. Doddabetta is the highest of the Nilgiri Hills, and Kalsubai is the highest in Maharashtra. Hills near Kanyakumari were asked in 2025.")
add("M", 1, IG, "In August 2026 border trade with China began again through Nathu La, Shipki La and which pass of Uttarakhand?",
    ["Lipulekh", "Rohtang", "Bomdi La", "Zoji La"],
    "Trade had stopped in 2020. Lipulekh is close to the meeting point of India, Nepal and China and is also used for the Kailash Mansarovar Yatra. Nathu La is in Sikkim, and Shipki La and Rohtang are in Himachal Pradesh. A wrong pair of pass and State was asked in 2021.", n=True)
add("H", 0, IG, "Arrange the following rivers in the order in which they join the Ganga, from west to east:\ni. Kosi\nii. Gomti\niii. Ramganga\niv. Ghaghara",
    ["iii, ii, iv, i", "ii, iii, iv, i", "iii, iv, ii, i", "iii, ii, i, iv"],
    "All four come from the north side. The Ramganga joins near Kannauj, the Gomti near Ghazipur, the Ghaghara near Chhapra and the Kosi near Kursela in Bihar. The Gandak joins between the Ghaghara and the Kosi. The Kosi is called the 'sorrow of Bihar'.", k="order")
add("M", 1, IG, "Match the minerals with the places known for them:\na. Copper\nb. Gold\nc. Diamond\nd. Uranium\n1. Panna\n2. Jaduguda\n3. Khetri\n4. Kolar",
    [M(3, 4, 1, 2), M(4, 3, 1, 2), M(3, 4, 2, 1), M(2, 4, 1, 3)],
    "Khetri is in Rajasthan, Kolar in Karnataka (the mine closed in 2001), Panna in Madhya Pradesh and Jaduguda in Jharkhand. A match of minerals and places came in 2025.", k="match")
add("H", 0, IG, "The Duncan Passage lies between",
    ["South Andaman and Little Andaman", "Little Andaman and Car Nicobar", "Great Nicobar and Sumatra", "Minicoy and the Maldives"],
    "Little Andaman and Car Nicobar are separated by the Ten Degree Channel. Great Nicobar and Sumatra have the Great Channel, also called the Six Degree Channel, between them. Minicoy and the Maldives have the Eight Degree Channel.")

# ------------------------------------------------------------------ Odisha (4)
add("M", 1, OD, "Which one of the following districts of Odisha does NOT touch the sea?",
    ["Jajpur", "Bhadrak", "Kendrapara", "Ganjam"],
    "The districts on the sea coast are Balasore, Bhadrak, Kendrapara, Jagatsinghpur, Puri and Ganjam. Jajpur lies inside, and is known for the Biraja temple and the chromite of Sukinda. The rivers that built the coast of Odisha were asked in 2021 and 2025.", k="not")
add("M", 0, OD, "Who received the Sahitya Akademi Fellowship in 2026 and is the author of the Odia novel 'Yajnaseni'?",
    ["Pratibha Ray", "Binapani Mohanty", "Sitakant Mahapatra", "Manoj Das"],
    "'Yajnaseni' tells the Mahabharata through the eyes of Draupadi. Pratibha Ray also won the Jnanpith Award for 2011. Sitakant Mahapatra and Gopinath Mohanty are the other Jnanpith winners for writing in Odia, with Sachidananda Routray.", n=True)
add("M", 0, OD, "The Debrigarh Wildlife Sanctuary lies on the side of which reservoir?",
    ["Hirakud", "Rengali", "Balimela", "Upper Indravati"],
    "Debrigarh is in Bargarh district, between the forest and the Hirakud lake on the Mahanadi. Veer Surendra Sai used the hills of Barapahad here as his base. Hirakud became a Ramsar site in 2021. The Hirakud project was asked in 2025.")
add("E", 0, OD, "In the Rath Yatra of Puri, 'Nandighosha' is the name of the chariot of",
    ["Lord Jagannath", "Lord Balabhadra", "Devi Subhadra", "Lord Madanmohan"],
    "Nandighosha has 16 wheels. The chariot of Lord Balabhadra is Taladhwaja (14 wheels) and that of Devi Subhadra is Darpadalana (12 wheels). New chariots are built every year, and the gods stay at the Gundicha Temple for about a week.")

# ------------------------------------------------------------------ Science & Tech (3)
add("E", 1, SC, "Malaria is spread by the bite of which mosquito?",
    ["Female Anopheles", "Male Anopheles", "Female Aedes", "Female Culex"],
    "Only the female drinks blood, because she needs it to make eggs. The disease is caused by a tiny parasite called Plasmodium, found by Ronald Ross in the mosquito in 1897 in India. Aedes spreads dengue and Culex spreads filariasis. Malaria was asked in 2015.")
add("M", 0, SC, "Consider the following statements about Vikram-1, the first rocket built by an Indian private company to reach orbit:\n1. It was made by Skyroot Aerospace.\n2. It was launched from Kulasekarapattinam.\nWhich of the above statements is/are correct?",
    S12, "Only the first is correct. Vikram-1 was launched from Sriharikota in Andhra Pradesh on 18 July 2026. Kulasekarapattinam in Tamil Nadu is the second launch centre, still being built. Skyroot is a company of Hyderabad, and the rocket is named after Vikram Sarabhai.", k="stmt", a=0, n=True)
add("H", 0, SC, "LIGO-India, the laboratory for finding gravitational waves, is being built in which State?",
    ["Maharashtra", "Karnataka", "Tamil Nadu", "Rajasthan"],
    "The place is Hingoli district. Gravitational waves are very small ripples in space made when heavy bodies such as black holes join. Albert Einstein spoke of them in 1916, and the LIGO laboratory in the USA first found them in 2015.")
