# GS Mock 07 (14 Dec 2026). Drawn with: python3 .claude/skills/aso-mock/scripts/draw.py ga --n 100 --seed 72244
# Exact past questions: 2021 Q25 (Bhangi), 2025 Q91 (91st Amendment), 2025 Q98 (DPSP added in 1976), 2025 Q69 (Kyoto).
# News comes from ga/guides/ca-jan-nov-2026.md (items without a Check line only).
# Slot notes: slot 55 (Odisha physiography, drawn as news) became a static NOT question: no Odisha landform news exists.
S12 = ["Only 1", "Only 2", "Both 1 and 2", "Neither 1 nor 2"]
S3 = ["Only 1 and 2", "Only 2 and 3", "Only 1 and 3", "1, 2 and 3"]
def M(a, b, c, d):
    return "a-%d, b-%d, c-%d, d-%d" % (a, b, c, d)

META = dict(
    paper="ga",
    title="ASO GS Mock 07",
    hub_title="GS Mock 07",
    masthead="GS Mock 07",
    heading="General Studies Paper I · Mock 07",
    tagline="100 questions drawn by probability<br>from the <b>2018, 2021 and 2025</b> papers.",
    key="aso-gs-mock-2027-7",
    code="GS07",
    out="ga/mocks/gs-mock-7.html",
    minutes=90,
    seed=20261214,
    order="mixed",
    date="14 Dec 2026",
    draw="python3 .claude/skills/aso-mock/scripts/draw.py ga --n 100 --seed 72244",
    intro=[
        "This is a full General Awareness paper of 100 questions in 90 minutes, with +1 for a right answer and −0.25 for a wrong one. The plan was drawn by probability from the 2018, 2021 and 2025 papers (2018 counts half) and the official syllabus, so Polity, Modern History, Defence and Environment come up most. Every question is the next angle of a family the examiner has already used, and none repeats a question of the earlier GS mocks.",
        "Four questions are exact past questions (2021 Q25, 2025 Q91, 2025 Q98 and 2025 Q69). About a quarter is news from 2025 and 2026, taken from the Current Affairs Jan–Nov 2026 guide and always tied to a fact that stays true. Every explanation says why the answer is right, which past question it grew from, and the neighbouring facts that may come next.",
    ],
)

Q = []
def add(s, q, o, e, k="one", n=False, c=False, a=None, **x):
    d = dict(s=s, q=q, o=o, e=e, k=k, n=n, c=c, a=a); d.update(x); Q.append(d)

GN, HIS, POL, WG, IG, OD, GOV, ECO, DEF, SCI, ENV, INS = ("General News", "Modern History", "Polity", "World Geography",
    "India Geography", "Odisha", "Governance", "Economy", "Defence", "Science & Tech", "Environment", "Institutions")

# ---------------------------------------------------------------- (a)(b) General News (12)
add(GN, "In October 2026 the Union Cabinet extended the National Social Assistance Programme (NSAP) to 2030-31 and gave it a new name. What is it called now?",
    ["Pradhan Mantri Samajik Sahayata Yojana", "Pradhan Mantri Shram Yogi Maan-dhan", "Pradhan Mantri Vaya Vandana Yojana", "Pradhan Mantri Jan Suraksha Yojana"],
    "Why: NSAP pays pensions to poor old people, widows and disabled people, and gives a lump sum to a poor family when its earner dies. In October 2026 it was continued with ₹53,428 crore and renamed Pradhan Mantri Samajik Sahayata Yojana; it stays with the Ministry of Rural Development. Trap: Vaya Vandana is an old LIC pension plan for senior citizens. Grew from: 2018 Q20 (the aim and month of a central scheme). Family: NSAP began on 15 August 1995 and rests on Article 41 (public help in old age); VB-G RAM G replaced MGNREGA on 1 July 2026.",
    n=True)

add(GN, "Who was elected President of the 81st session of the United Nations General Assembly in June 2026?",
    ["Khalilur Rahman of Bangladesh", "Annalena Baerbock of Germany", "Andreas Kakouris of Cyprus", "Philemon Yang of Cameroon"],
    "Why: On 2 June 2026 the General Assembly chose Bangladesh's Foreign Minister Khalilur Rahman, from the Asia-Pacific group, in a rare contested vote (99 to 91 against Andreas Kakouris of Cyprus). The 81st session opened on 8 September 2026. Annalena Baerbock led the 80th session (2025-26) and Philemon Yang the 79th. Grew from: 2018 Q7 (a newly sworn-in leader). Family: the UNGA presidency rotates among five regional groups every year; the race for the next UN Secretary-General (Guterres's term ends on 31 December 2026) is the next likely question.",
    n=True)

add(GN, "Bring out the only INCORRECT statement:",
    ["The New START treaty, which expired in February 2026, was between the USA and China.", "The withdrawal of the United States from the WHO took effect in January 2026.", "Mojtaba Khamenei became the third Supreme Leader of Iran in March 2026.", "The India–UK Comprehensive Economic and Trade Agreement came into force in July 2026."],
    "Why: New START (2010) was a nuclear arms treaty between the USA and Russia, not China; it capped each side at 1,550 deployed strategic warheads and ended on 5 February 2026. The other three are right: the US left the WHO on 22 January 2026, Mojtaba Khamenei was chosen by Iran's Assembly of Experts on 8 March 2026, and the India–UK CETA came into force on 15 July 2026. Grew from: 2018 Q90 (the only incorrect statement among unrelated facts). Family: INF Treaty ended in 2019; India is not part of the NPT or CTBT.",
    n=True)

add(GN, "Which one of the following pairs (award of 2026 – winner) is NOT correctly matched?",
    ["Nobel Prize in Literature 2026 – László Krasznahorkai", "Ramon Magsaysay Award 2026 – Tommy Koh", "International Booker Prize 2026 – Taiwan Travelogue", "Nobel Peace Prize 2026 – Navi Pillay"],
    "Why: László Krasznahorkai of Hungary won the Literature Nobel in 2025. The 2026 Literature Nobel went to the Canadian poet Anne Carson. The other pairs are right: Tommy Koh, a Singapore diplomat, was one of three Magsaysay winners of 2026; Taiwan Travelogue (translated from Mandarin) won the International Booker; Navi Pillay of South Africa won the Peace Prize. Grew from: 2018 Q21 (Magsaysay winners) and 2021 Q19 (an international medal). Family: the year-before trap is common; Banu Mushtaq's Heart Lamp (Kannada) won the International Booker in 2025.",
    k="not", n=True)

add(GN, "Which dance form became the latest to be recognised as a classical dance of India by the Sangeet Natak Akademi, in the year 2000?",
    ["Sattriya", "Odissi", "Mohiniyattam", "Kuchipudi"],
    "Why: Sattriya, a dance of Assam's Vaishnava monasteries (sattras) begun by Srimanta Sankardev in the 15th century, was recognised as a classical dance in 2000. It made the list of eight: Bharatanatyam, Kathak, Kathakali, Kuchipudi, Odissi, Manipuri, Mohiniyattam and Sattriya. Odissi was recognised much earlier, in the 1950s. Grew from: 2021 Q6 (folk dances matched with States). Family: Ghumura (Kalahandi), Sambalpuri and Chhau (Mayurbhanj) are Odisha's folk forms; Chhau is on UNESCO's intangible heritage list (2010).")

add(GN, "Which Gulf country left OPEC and OPEC+ on 1 May 2026, saying it wanted to be free of production quotas?",
    ["United Arab Emirates", "Qatar", "Kuwait", "Oman"],
    "Why: The UAE announced its exit on 28 April 2026 and left on 1 May, after nearly six decades in OPEC. Trap: Qatar left OPEC in 2019 and Angola in 2024; Oman was never an OPEC member. OPEC now has 11 members, with its headquarters in Vienna. Grew from: 2021 Q12 and 2018 Q22 (a country's decision in the news). Family: OPEC was founded in Baghdad in 1960 by Iran, Iraq, Kuwait, Saudi Arabia and Venezuela; OPEC+ (2016) adds Russia and others.",
    n=True)

add(GN, "World Ozone Day 2026 (16 September) marked ten years of which agreement?",
    ["The Kigali Amendment to the Montreal Protocol", "The Montreal Protocol", "The Vienna Convention for the Protection of the Ozone Layer", "The Minamata Convention"],
    "Why: The 2026 theme, 'Global action for a cooler planet', celebrated ten years of the Kigali Amendment (Kigali, Rwanda, October 2016), which cuts HFCs: cooling gases that do not harm the ozone layer but heat the planet strongly. The Montreal Protocol was signed on 16 September 1987, which is why the day falls on 16 September. Grew from: 2025 Q22 and Q28 (dates and themes of days). Family: 2025 marked 40 years of the Vienna Convention (1985); India's HFC freeze year under Kigali is 2028.",
    k="one", n=True)

add(GN, "MGNREGA, which was replaced by the VB-G RAM G Act on 1 July 2026, was first launched on 2 February 2006 in which district?",
    ["Anantapur, Andhra Pradesh", "Gorakhpur, Uttar Pradesh", "Ranchi, Jharkhand", "Sikar, Rajasthan"],
    "Why: Prime Minister Manmohan Singh launched the rural job guarantee at Bandlapalli village in Anantapur district on 2 February 2006. MGNREGA gave 100 days of wage work a year; the new VB-G RAM G Act gives 125 days and makes the States share the cost. Grew from: 2025 Q3 (the district where a national campaign was launched). Family: PM-KISAN was launched at Gorakhpur (2019) and Ayushman Bharat PM-JAY at Ranchi (2018).",
    n=True)

add(GN, "Which country became the 21st member of the eurozone by adopting the euro on 1 January 2026?",
    ["Bulgaria", "Croatia", "Romania", "Czech Republic"],
    "Why: Bulgaria replaced its currency, the lev, with the euro on 1 January 2026. Croatia was the 20th member, in 2023. Romania and the Czech Republic are EU members that still use their own currencies. Grew from: 2021 Q17 (a NOT-correct statement about a country) and the 'new member of a group' angle. Family: the euro began in 1999 (notes and coins in 2002); the European Central Bank is in Frankfurt; Bulgaria got its first woman President, Iliana Iotova, in January 2026.",
    n=True)

add(GN, "India's Comprehensive Economic Partnership Agreement (CEPA) that came into force on 1 June 2026 is India's second trade pact with a Gulf Cooperation Council country after the UAE. It is with",
    ["Oman", "Saudi Arabia", "Qatar", "Bahrain"],
    "Why: The India–Oman CEPA was signed in Muscat on 18 December 2025 and came into force on 1 June 2026. Oman gives duty-free entry on about 98% of its tariff lines; it is Oman's first-ever CEPA. Grew from: 2021 Q3 (the partner country of an Indian programme). Family: India's other pacts in force: UAE CEPA (2022), Australia ECTA (2022), EFTA TEPA (2025), UK CETA (15 July 2026), New Zealand FTA (20 October 2026); India–GCC FTA talks began in February 2026.",
    n=True)

add(GN, "In 2025, which of the following became the first Indian organisation to receive the Ramon Magsaysay Award?",
    ["Educate Girls", "Pratham", "Goonj", "SEWA"],
    "Why: Educate Girls, founded by Safeena Husain in 2007, works to bring out-of-school girls in rural India back to class. It won the Magsaysay Award in 2025, the first Indian organisation to do so. In 2026 there was no Indian winner (Tommy Koh, Runa Khan and Bo Kyi won). Grew from: 2018 Q21 (who won the Magsaysay Award). Family: the award, often called Asia's Nobel, began in 1957 in memory of Philippine President Ramon Magsaysay; Vinoba Bhave (1958) was the first Indian winner.",
    n=True)

add(GN, "Which one of the following pairs (day of 2026 – its fact) is NOT correctly matched?",
    ["International Day of Yoga 2026 – main national event at Visakhapatnam", "World Tourism Day 2026 – hosted by El Salvador", "World Environment Day 2026 – hosted by Azerbaijan", "National Voters' Day 2026 – theme 'My India, My Vote'"],
    "Why: The main event of the 12th International Day of Yoga (21 June 2026, theme 'Yoga for Healthy Ageing') was on Red Road, Kolkata. Visakhapatnam hosted it in 2025. The other pairs are right. Grew from: 2025 Q22, Q28 and Q99 (days, dates and themes), and the year-before trap of 2025 Q2. Family: World Tourism Day is 27 September (2027 host Cabo Verde); World Environment Day is 5 June (2025 host Republic of Korea); National Voters' Day is 25 January (ECI founded 1950).",
    k="not", n=True)

# ---------------------------------------------------------------- (c) Modern History (12)
add(HIS, "At which session did the Indian National Congress decide to reorganise its Provincial Congress Committees on linguistic lines?",
    ["Nagpur, 1920", "Calcutta (special session), 1920", "Gaya, 1922", "Belgaum, 1924"],
    "Why: The Nagpur session of December 1920 (president C. Vijayaraghavachariar) confirmed Non-Cooperation, changed the Congress goal to Swaraj by peaceful and legitimate means, and set up Provincial Congress Committees on linguistic lines. The special Calcutta session (September 1920, Lala Lajpat Rai) had first passed the Non-Cooperation resolution. Grew from: 2018 Q88 (Belgaum, Gandhi's only session) and 2025 Q31 (Karachi). Family: Gaya 1922 (C. R. Das; Swarajists born soon after), Lahore 1929 (Purna Swaraj), Haripura 1938 (Bose).")

add(HIS, "The University Education Commission of 1948-49 was headed by",
    ["S. Radhakrishnan", "D. S. Kothari", "A. Lakshmanaswami Mudaliar", "Tara Chand"],
    "Why: Free India's first education commission studied universities under Dr S. Radhakrishnan, later President of India. A. L. Mudaliar headed the Secondary Education Commission (1952-53) and D. S. Kothari the Education Commission of 1964-66. Grew from: 2025 Q81 (order of education commissions) and 2021 Q23 (Charter Act 1813). Family: Wood's Despatch 1854, Hunter 1882 (primary education), Raleigh 1902 (universities), Sadler 1917 (Calcutta University), Hartog 1929, Sargent Plan 1944.")

add(HIS, "The Treaty of Seringapatam (1792), under which Tipu Sultan gave up about half of his kingdom, ended the",
    ["Third Anglo-Mysore War", "First Anglo-Mysore War", "Second Anglo-Mysore War", "Fourth Anglo-Mysore War"],
    "Why: The Third Anglo-Mysore War (1790-92) was fought by Lord Cornwallis with the Marathas and the Nizam against Tipu. Tipu lost half his land and paid a large indemnity, and two of his sons were held as hostages. Trap: the Fourth War (1799) ended with Tipu's death, not a treaty. Grew from: 2018 Q26 (Wandiwash) and 2018 Q71 (Treaty of Bassein). Family: Treaty of Madras 1769 (First War), Mangalore 1784 (Second), Salbai 1782 (First Anglo-Maratha War), Bassein 1802.")

add(HIS, "The Royal Commission on Labour in India (1929-31), which studied the conditions of industrial workers, was headed by",
    ["J. H. Whitley", "John Simon", "Lord Lee", "Lord Linlithgow"],
    "Why: The Whitley Commission reported in 1931 on wages, hours, housing and health in factories, mines and plantations. Many later labour laws grew from it. John Simon led the Statutory Commission of 1927, Lord Lee the commission on superior civil services (1923-24) and Linlithgow the Royal Commission on Agriculture (1926-28). Grew from: 2018 Q67 (Ahmedabad Textile Labour Association) and 2025 Q97 (Labour Swaraj Party). Family: AITUC 1920 (first president Lala Lajpat Rai), Meerut Conspiracy Case 1929, Trade Disputes Act 1929.")

add(HIS, "Which one of the following treaties is NOT correctly matched with the Indian or neighbouring power that signed it with the British?",
    ["Treaty of Yandabo (1826) – Nepal", "Treaty of Sugauli (1816) – Nepal", "Treaty of Amritsar (1809) – Ranjit Singh", "Treaty of Lahore (1846) – the Sikh kingdom of Punjab"],
    "Why: The Treaty of Yandabo ended the First Anglo-Burmese War (1824-26); Burma gave up Assam, Manipur, Arakan and Tenasserim. Nepal signed the Treaty of Sugauli after the Anglo-Nepal War (1814-16), giving up Kumaon and Garhwal. Ranjit Singh agreed at Amritsar (1809) to keep north of the Sutlej, and the Treaty of Lahore ended the First Anglo-Sikh War. Grew from: 2021 Q21 and Q22 (matched pairs of states and rulers). Family: Subsidiary Alliance (Hyderabad first, 1798), Doctrine of Lapse (Satara first, 1848), Awadh annexed for misrule (1856).",
    k="not")
add(HIS, "Bhangi was a clan that ruled over a part of:",
    ["Dakhan", "Rohilkhand", "Kaveri Delta", "Punjab"],
    "Why: The Bhangis were one of the twelve Sikh misls (confederacies) of 18th-century Punjab, holding Lahore and Amritsar for a time. Ranjit Singh of the Sukerchakia misl took Lahore from them in 1799. This is an exact past question. Grew from: 2021 Q25 itself. Family: other misls: Sukerchakia, Ahluwalia, Ramgarhia, Kanhaiya, Phulkian; Ranjit Singh signed the Treaty of Amritsar with the British in 1809.",
    a=3, src="2021 Q25")

add(HIS, "The Ancient Monuments Preservation Act, 1904, was passed during the tenure of",
    ["Lord Curzon", "Lord Minto", "Lord Lansdowne", "Lord Elgin II"],
    "Why: Curzon (Viceroy 1899-1905) cared about India's old buildings; he revived the Archaeological Survey under John Marshall (1902) and passed the 1904 Act to protect monuments. His other acts: the Indian Universities Act 1904 and the Partition of Bengal 1905. Grew from: 2018 Q86 and 2025 Q10 (the event under a Viceroy). Family: Lansdowne (Durand Line 1893, Factory Act 1891), Elgin II (famine of 1896-97), Minto II (Morley-Minto reforms 1909).")

add(HIS, "Abhinav Bharat, a secret revolutionary society started in 1904, was founded by",
    ["V. D. Savarkar", "Barindra Kumar Ghosh", "Sachindra Nath Sanyal", "Lala Har Dayal"],
    "Why: Vinayak Damodar Savarkar and his brother Ganesh turned their Nasik group Mitra Mela into Abhinav Bharat in 1904. Barindra Ghosh led the Jugantar group of Bengal, Sachindra Nath Sanyal founded the Hindustan Republican Association (1924) and Lala Har Dayal the Ghadar Party (1913). Grew from: 2018 Q30 (headquarters of the Ghadar Party). Family: India House, London (Shyamji Krishna Varma, 1905), Anushilan Samiti (1902), Kakori 1925, Chittagong 1930.")

add(HIS, "Which Act of 1908 let magistrates seize printing presses that published matter inciting murder or acts of violence?",
    ["Newspapers (Incitement to Offences) Act", "Vernacular Press Act", "Indian Press Act", "Licensing Regulation"],
    "Why: After the Muzaffarpur bomb case (1908), Lord Minto's government passed the Newspapers (Incitement to Offences) Act, 1908. The Indian Press Act came two years later (1910); the Vernacular Press Act was Lytton's (1878, repealed by Ripon in 1882); the Licensing Regulation was Adam's (1823). Grew from: 2025 Q30 (Censorship of the Press Act, 1799) and 2025 Q64. Family: press laws in order: 1799, 1823, 1835 Metcalfe, 1857 Licensing Act, 1878, 1908, 1910.")

add(HIS, "After the Revolt of 1857, which commission recommended the reorganisation of the Indian Army, raising the share of European soldiers?",
    ["Peel Commission", "Hunter Commission", "Aitchison Commission", "Simon Commission"],
    "Why: The Peel Commission (1858-59) advised more British troops in relation to Indian ones, British control of artillery, and mixing castes and regions in each regiment so that soldiers could not unite again. Grew from: 2018 Q29 (where the Revolt was kindled) and 2025 Q75 (storm-centres). Family: Queen Victoria's Proclamation (1 November 1858, read by Canning at Allahabad), Government of India Act 1858, Bahadur Shah Zafar exiled to Rangoon.")

add(HIS, "The Asiatic Society of Bengal, founded at Calcutta in 1784 to study India's past and languages, was started by",
    ["Sir William Jones", "James Prinsep", "Charles Wilkins", "Max Müller"],
    "Why: Sir William Jones, a judge of the Supreme Court at Calcutta, founded the Society with Warren Hastings as patron. Charles Wilkins made the first English translation of the Bhagavad Gita (1785); James Prinsep, a later secretary, read the Brahmi script of Ashoka's edicts (1837); Max Müller edited the Rig Veda. Grew from: 2021 Q26 (a Rig Veda line) and 2018 Q82 (Mount Meru). Family: Fort William College 1800, Calcutta Madrasa 1781 (Hastings), Sanskrit College Benares 1791 (Jonathan Duncan).")

add(HIS, "Which Act ended the East India Company's activities as a trading body, so that it became a purely administrative body?",
    ["Charter Act, 1833", "Charter Act, 1813", "Charter Act, 1853", "Government of India Act, 1858"],
    "Why: The Charter Act of 1813 ended the Company's trade monopoly in India except in tea and trade with China; the Charter Act of 1833 ended even those, so the Company became only a ruler. The 1858 Act ended the Company's rule itself. Grew from: 2018 Q28, 2025 Q38 and Q76 (what each Act brought). Family: 1773 Regulating Act (Governor-General of Bengal, Supreme Court), 1784 Pitt's India Act (Board of Control), 1853 (open competition), 1861 (portfolio system), 1909 (separate electorates).")

# ---------------------------------------------------------------- (d) Polity (15)
add(POL, "The advisory jurisdiction of the Supreme Court, under which the President can seek its opinion (Article 143), was borrowed from the Constitution of",
    ["Canada", "Ireland", "United States of America", "Australia"],
    "Why: From Canada India took a federation with a strong Centre, residuary powers with the Centre, appointment of State Governors by the Centre and the advisory jurisdiction of the Supreme Court. Grew from: 2021 Q31 (single citizenship) and 2025 Q17 (nomination to the Rajya Sabha). Family: USA (Fundamental Rights, judicial review), Ireland (DPSP, method of electing the President), Australia (Concurrent List, joint sitting), Japan ('procedure established by law'), USSR (Fundamental Duties), South Africa (amendment procedure).")

add(POL, "In the Preamble, India is called a 'Republic'. This means that",
    ["the head of the State is elected and not hereditary", "India is free from the control of any foreign power", "the State has no religion of its own", "power is used by the elected representatives of the people"],
    "Why: A republic has an elected head of State; India's President is elected for five years, unlike a hereditary king or queen. The other options explain other words of the Preamble: Sovereign (no foreign control), Secular (no State religion) and Democratic (rule by elected representatives). Grew from: 2018 Q34 and 2025 Q32, Q35 (the words and meaning of the Preamble). Family: 'Socialist', 'Secular' and 'Integrity' came by the 42nd Amendment (1976); the Preamble's date is 26 November 1949.")

add(POL, "Santali, written in the Ol Chiki script, was added to the Eighth Schedule of the Constitution by which Amendment?",
    ["92nd Amendment, 2003", "71st Amendment, 1992", "21st Amendment, 1967", "96th Amendment, 2011"],
    "Why: The 92nd Amendment added four languages: Bodo, Dogri, Maithili and Santali, taking the Eighth Schedule to 22. The 71st added Konkani, Manipuri and Nepali; the 21st added Sindhi; the 96th changed 'Oriya' to 'Odia'. Santali is spoken widely in Mayurbhanj and Keonjhar. Grew from: 2025 Q77 (Schedules and their contents). Family: Third Schedule oaths, Seventh lists, Tenth anti-defection, Eleventh Panchayats (29 subjects), Twelfth Municipalities (18 subjects).")

add(POL, "Which Constitutional Amendment made it possible for the same person to be appointed Governor of two or more States?",
    ["7th Amendment, 1956", "42nd Amendment, 1976", "44th Amendment, 1978", "24th Amendment, 1971"],
    "Why: The 7th Amendment (1956), which reorganised the States on linguistic lines, added a proviso to Article 153 so that one person can be Governor of two or more States. Grew from: 2025 Q89 (the commission that advised on appointing Governors). Family: Article 155 (appointed by the President), Article 157 (minimum age 35), Article 161 (pardoning power), Article 163 (aid and advice of ministers), Article 213 (ordinances), Sarkaria (1983) and Punchhi (2007) commissions.")

add(POL, "Consider the following statements about the Union Council of Ministers:\n1. A person who is not a member of either House of Parliament can be a minister for up to six months.\n2. The Council of Ministers is collectively responsible to the Rajya Sabha.\n3. Ministers hold office during the pleasure of the President.\nWhich of the statements given above is/are correct?",
    S3, "Why: Statements 1 and 3 are right (Article 75(5) and 75(2)). Statement 2 is wrong: under Article 75(3) the Council of Ministers is collectively responsible to the Lok Sabha only, which is why a no-confidence motion can be moved only there. Grew from: 2025 Q18 (statements on the PM and Council of Ministers). Family: the 91st Amendment limits the Council to 15% of the Lok Sabha; Article 74 (aid and advice); Article 78 (PM's duty to inform the President).",
    k="stmt", a=2)

add(POL, "Which of the following is true of the orders of the Delimitation Commission of India?",
    ["They have the force of law and cannot be challenged in any court.", "They must be approved by Parliament within six months.", "The Election Commission can change them after a general election.", "They come into force only after the President signs each order."],
    "Why: The Delimitation Commission redraws the boundaries of Lok Sabha and Assembly constituencies. Its orders are published in the Gazette, have the force of law and cannot be called in question in any court; Parliament and the Assemblies can see them but cannot change them. Grew from: 2025 Q83 (the election method for the Lok Sabha). Family: delimitation commissions of 1952, 1963, 1973 and 2002; the 84th Amendment froze the seats till the first census after 2026; the 131st Amendment on delimitation was defeated in April 2026.")

add(POL, "The qualifications of the members of the Finance Commission are laid down by",
    ["Parliament, by law", "the Constitution itself, in Article 280", "the President, by an order", "the Union Ministry of Finance"],
    "Why: Article 280(2) lets Parliament decide the qualifications and selection of members. Parliament did so in the Finance Commission (Miscellaneous Provisions) Act, 1951: the chairman must have experience of public affairs, and the four members come from the judiciary, finance and accounts, administration and economics. Grew from: 2021 Q43 (how many members). Family: the President sets it up every five years; its advice is not binding; the 16th Commission (Arvind Panagariya) kept the States' share at 41%.")

add(POL, "Under which Article of the Constitution does the Governor hold office during the pleasure of the President?",
    ["Article 156", "Article 155", "Article 153", "Article 161"],
    "Why: Article 156 says the Governor holds office during the pleasure of the President and has a five-year term. Article 153 says there shall be a Governor for each State, Article 155 is about appointment by the President, and Article 161 is the Governor's pardoning power. Grew from: 2025 Q89 (the Governor's appointment). Family: the B. P. Singhal case (2010) said a Governor cannot be removed at whim; Article 163 (discretion), Article 200 (assent to Bills), Article 213 (ordinances).")

add(POL, "The Preamble promises liberty of several kinds to all citizens. Which one of the following is NOT among them?",
    ["Liberty of occupation", "Liberty of thought", "Liberty of belief", "Liberty of worship"],
    "Why: The Preamble promises 'LIBERTY of thought, expression, belief, faith and worship'. Freedom of occupation is a Fundamental Right under Article 19(1)(g), but it is not in the Preamble. Grew from: 2018 Q34 (what is not correct about the Preamble). Family: JUSTICE social, economic and political (from the Russian Revolution); EQUALITY of status and of opportunity; FRATERNITY assuring the dignity of the individual and the unity and integrity of the Nation; liberty, equality and fraternity come from the French Revolution.",
    k="not")
add(POL, "The Vice-President of India can be removed from office by",
    ["a resolution of the Rajya Sabha passed by a majority of all its members and agreed to by the Lok Sabha", "impeachment in the same way as the President", "the President, on the advice of the Prime Minister", "an order of the Supreme Court after an inquiry"],
    "Why: Under Article 67(b), the Vice-President is removed by a Rajya Sabha resolution passed by a majority of all its then members (an effective majority) and agreed to by the Lok Sabha, after 14 days' notice. No formal impeachment is needed and no ground is named. Grew from: 2018 Q36 (who elects the Vice-President) and 2021 Q36. Family: the President is impeached under Article 61; the Vice-President is the ex officio Chairman of the Rajya Sabha (Article 64); minimum age 35 for both.")

add(POL, "Which one of the following is NOT an ex officio (deemed) member of the National Human Rights Commission?",
    ["Chief Information Commissioner", "Chairperson of the National Commission for Women", "Chairperson of the National Commission for Minorities", "Chairperson of the National Commission for Scheduled Castes"],
    "Why: Under the Protection of Human Rights Act, 1993 (as amended in 2019), the chairpersons of the national commissions for Scheduled Castes, Scheduled Tribes, Women, Minorities, Backward Classes and Protection of Child Rights, and the Chief Commissioner for Persons with Disabilities, are deemed members. The Chief Information Commissioner, who heads the RTI body, is not. Grew from: 2018 Q65, 2021 Q51 and 2025 Q87 (eligibility, first chairperson, selection committee). Family: term three years or age 70; State commissions appointed by the Governor.")

add(POL, "What should be the maximum size of the Council of Ministers as per the 91st Constitution Amendment Act (2003)?",
    ["10% of the Lok Sabha's total members", "15% of the Lok Sabha's total members", "20% of the Lok Sabha's total members", "No fixed limit"],
    "Why: The 91st Amendment (2003) capped the Union Council of Ministers, including the Prime Minister, at 15% of the total members of the Lok Sabha (Article 75(1A)); in a State it is 15% of the Assembly, with at least 12. It also barred defectors from becoming ministers. This is an exact past question. Grew from: 2025 Q91 itself. Family: 52nd Amendment (anti-defection, 1985), 61st (voting age 18), 73rd and 74th (Panchayats, Municipalities), 86th (Article 21A), 101st (GST).",
    a=1, src="2025 Q91")

add(POL, "Which of the following Directive Principles of State Policy was added to the Indian Constitution in 1976?",
    ["Organization of Village Panchayats", "Prohibition of Cow Slaughter", "Uniform Civil Code", "Free Legal Aid to the Poor"],
    "Why: The 42nd Amendment (1976) added Article 39A (equal justice and free legal aid), Article 43A (workers in management) and Article 48A (environment), and widened Article 39(f) for children. Village panchayats (Article 40), cow slaughter (Article 48) and the Uniform Civil Code (Article 44) were in the original Constitution. This is an exact past question. Grew from: 2025 Q98 itself. Family: the 44th Amendment (1978) added Article 38(2) on reducing inequality; the 86th (2002) changed Article 45 to early childhood care.",
    a=3, src="2025 Q98")

add(POL, "Consider the following statements about rulings on Article 21 (right to life):\n1. In March 2026 the Supreme Court held that giving maternity leave to adoptive mothers only when the child is below three months violates Articles 14 and 21.\n2. In the Harish Rana case (March 2026) the Supreme Court allowed life support to be withdrawn from a man who had been in a vegetative state for about 13 years.\n3. Active euthanasia, by giving a lethal injection, became legal in India after the Common Cause case (2018).\nWhich of the statements given above is/are correct?",
    S3, "Why: Statements 1 and 2 are right. In Hamsaanandini Nanduri v Union of India (17 March 2026) the Court struck down the three-month limit, so any adoptive mother now gets 12 weeks. On 11 March 2026 it allowed passive euthanasia for Harish Rana, the first such order. Statement 3 is wrong: only passive euthanasia (withdrawing treatment) is legal; Common Cause (2018) allowed living wills, but active euthanasia is still illegal. Grew from: 2025 Q6 (maternity leave read into Article 21) and 2018 Q16 (privacy). Family: Aruna Shanbaug (2011), Puttaswamy (privacy, 2017), Olga Tellis (livelihood, 1985), Vanashakti (2026, post-facto green clearance).",
    k="stmt", a=0, n=True)
add(POL, "The right of minorities, based on religion or language, to establish and administer educational institutions of their choice is given by",
    ["Article 30", "Article 29", "Article 26", "Article 28"],
    "Why: Article 30 lets religious and linguistic minorities set up and run their own schools and colleges. Article 29 protects the language, script and culture of any section of citizens; Article 26 lets religious groups manage their own religious affairs; Article 28 deals with religious instruction in schools. Grew from: 2021 Q33 (Article 21A) and 2025 Q82 (Articles on the right to religion). Family: Articles 25-28 (religion), 29-30 (cultural and educational rights), 32 (constitutional remedies).")

# ---------------------------------------------------------------- (e) World Geography (8)
add(WG, "Which river carries the largest volume of water of any river in the world?",
    ["Amazon", "Nile", "Congo", "Yangtze"],
    "Why: The Amazon carries about a fifth of all the river water that flows into the oceans, more than the next several rivers together. The Nile is usually counted the longest river; the Congo, second in volume, crosses the Equator twice (2025 Q80). Grew from: 2025 Q80 and 2021 Q66 (Mississippi's bird-foot delta). Family: Limpopo crosses the Tropic of Capricorn twice; the Volga is Europe's longest and flows into the Caspian Sea; the Ganga–Brahmaputra delta is the world's largest.")

add(WG, "Which is the longest freshwater lake in the world and also the second deepest, after Lake Baikal?",
    ["Lake Tanganyika", "Lake Malawi", "Lake Victoria", "Lake Superior"],
    "Why: Lake Tanganyika in Africa's Rift Valley is about 670 km long and nearly 1,470 m deep. Lake Victoria is Africa's largest and the largest tropical lake (2018 Q84); Lake Superior is the largest freshwater lake by area. Grew from: 2018 Q84. Family: Baikal (Russia) is the deepest; Titicaca (Peru–Bolivia) the highest navigable; the Caspian Sea the largest lake of all; the Dead Sea the lowest.")

add(WG, "The theory of continental drift was put forward in 1912 by",
    ["Alfred Wegener", "Harry Hess", "Arthur Holmes", "W. M. Davis"],
    "Why: The German scientist Alfred Wegener said all continents once formed one land mass, Pangaea, surrounded by one ocean, Panthalassa, and slowly drifted apart. Harry Hess gave sea-floor spreading (1960s), Arthur Holmes the idea of convection currents in the mantle, and W. M. Davis the cycle of erosion. Grew from: 2021 Q61 (plate pairs). Family: plate tectonics (1960s); converging plates make fold mountains such as the Himalaya; diverging plates make mid-ocean ridges.")

add(WG, "Where does the world's highest tidal range, about 16 metres, occur?",
    ["Bay of Fundy, Canada", "Gulf of Khambhat, India", "Bay of Bengal", "Gulf of Mexico"],
    "Why: The funnel shape of the Bay of Fundy, between New Brunswick and Nova Scotia, piles up the tide to about 16 m. In India the Gulf of Khambhat has the highest tides, which is why tidal power is planned there. Grew from: 2018 Q80 and Q83, 2021 Q70, 2025 Q70 (ocean features). Family: Challenger Deep (deepest point), Sargasso Sea (sea without a coast), widest continental shelf off Siberia, Grand Banks fishing ground.")

add(WG, "The normal lapse rate, the fall in temperature as one goes up through the troposphere, is about",
    ["6.5 °C for every kilometre", "1 °C for every kilometre", "10 °C for every kilometre", "3 °C for every kilometre"],
    "Why: Air is heated mainly from the ground, so it grows cooler with height, about 6.5 °C per km (roughly 1 °C for every 165 m). This is why hill stations are cool. Grew from: 2018 Q41 and 2025 Q85 (the gases of the atmosphere). Family: layers in order: troposphere, stratosphere (ozone layer, jet planes), mesosphere, thermosphere with the ionosphere (radio waves); temperature inversion happens on clear winter nights.")

add(WG, "Which of the following statements is NOT correct?",
    ["A ship crossing the International Date Line from west to east skips a day.", "On 21 June the Sun is overhead at the Tropic of Cancer.", "On 22 December the Southern Hemisphere has its longest day.", "On the equinoxes, about 21 March and 23 September, day and night are nearly equal everywhere."],
    "Why: Going from west to east across the Date Line (from Asia towards America), a traveller goes back one day, so the date is repeated, not skipped. Going east to west, a day is skipped. The other three are right. Grew from: 2018 Q81 (the longest day in Australia). Family: the Date Line follows 180° longitude with bends; every 15° of longitude makes one hour of time; India's standard time is 5½ hours ahead of Greenwich.",
    k="not")

add(WG, "Iceland is a part of which mid-ocean ridge that rises above the sea?",
    ["Mid-Atlantic Ridge", "East Pacific Rise", "Ninety East Ridge", "Carlsberg Ridge"],
    "Why: Iceland sits on the Mid-Atlantic Ridge, where the North American and Eurasian plates move apart; that is why it has many volcanoes and hot springs. The Ninety East Ridge (2018 Q80) and the Carlsberg Ridge are in the Indian Ocean; the East Pacific Rise is in the Pacific. Grew from: 2018 Q80 (Ninety East Ridge). Family: deepest trenches: Mariana (Pacific), Puerto Rico (Atlantic), Java or Sunda (Indian Ocean).")

add(WG, "The Llanos, the tropical grasslands of Venezuela and Colombia, lie in the basin of which river?",
    ["Orinoco", "Amazon", "Parana", "Mississippi"],
    "Why: The Llanos are flat, seasonally flooded savanna plains along the Orinoco. Grew from: 2021 Q63 and 2025 Q53 (grasslands and savannas). Family: tropical: Llanos (Orinoco), Campos (Brazil), Savanna (Africa); temperate: Prairies (North America), Pampas (Argentina), Veld (South Africa), Steppes (Eurasia), Downs (Australia), Puszta (Hungary).")

# ---------------------------------------------------------------- (f) India Geography (5)
add(IG, "The Standard Meridian of India (82°30′ E) passes through all of the following States EXCEPT",
    ["Jharkhand", "Chhattisgarh", "Odisha", "Andhra Pradesh"],
    "Why: 82°30′ E passes through Uttar Pradesh (near Mirzapur), Madhya Pradesh, Chhattisgarh, Odisha and Andhra Pradesh. Jharkhand lies further east of it. Grew from: 2018 Q68 (why 82½° E matters) and 2018 Q44 (Tropic of Cancer). Family: the Tropic of Cancer crosses eight States (Gujarat, Rajasthan, Madhya Pradesh, Chhattisgarh, Jharkhand, West Bengal, Tripura, Mizoram); India extends from about 68°7′ E to 97°25′ E.",
    k="not")

add(IG, "The longitudinal valleys between the Lesser Himalaya and the Shiwaliks, such as the one at Dehradun, are called",
    ["Duns", "Duars", "Karewas", "Bhabar"],
    "Why: Duns (or duns) are flat, wide valleys like Dehradun, Kotli Dun and Patli Dun. Duars are the foothill plains of West Bengal and Assam near Bhutan; Karewas are lake deposits in the Kashmir valley used for saffron; Bhabar is the belt of pebbles at the foot of the Shiwaliks. Grew from: 2018 Q47, Q73 and 2021 Q71 (relief and geology). Family: Himalayan ranges: Greater (Himadri), Lesser (Himachal) and Outer (Shiwalik); the Aravallis are the oldest fold mountains.")

add(IG, "Which of the following statements about India's climate is NOT correct?",
    ["Western disturbances bring winter rain to Kerala and Tamil Nadu.", "The south-west monsoon usually reaches Kerala around 1 June.", "The Coromandel coast gets most of its rain from the north-east (retreating) monsoon.", "The Arabian Sea branch of the south-west monsoon is stronger than the Bay of Bengal branch."],
    "Why: Western disturbances come from the Mediterranean region and bring winter rain to north-west India and snow to the western Himalaya, not to the far south. The other statements are right. Grew from: 2021 Q75 and Q79 (climatic regions and monsoon factors). Family: mango showers (Kerala and Karnataka), Kal Baisakhi (West Bengal), Loo (north Indian plains), Mawsynram the wettest place, Köppen's climatic regions.",
    k="not")

add(IG, "Which soil type covers the largest area of India?",
    ["Alluvial soil", "Black soil", "Red and yellow soil", "Laterite soil"],
    "Why: Alluvial soil, laid down by rivers, covers about 40 per cent of India: the northern plains, river deltas and coastal strips. Black (regur) soil of the Deccan suits cotton; red soil forms on old crystalline rocks; laterite forms by leaching in heavy rain. Grew from: 2021 Q73 (the largest forest type). Family: tropical deciduous forests cover the largest area; khadar is new alluvium and bhangar old alluvium; mangroves at Sundarbans and Bhitarkanika.")

add(IG, "The hot and humid weather called 'October heat' in India is a feature of the",
    ["retreating monsoon season", "cold weather season", "hot weather season", "advancing monsoon season"],
    "Why: In October the monsoon withdraws. Skies clear and days become hot, but the ground is still wet, so the air is humid and oppressive: this is 'October heat'. Grew from: 2021 Q79 (monsoon fluctuation). Family: the four seasons of the IMD: cold weather (December–February), hot weather (March–May), south-west monsoon (June–September), retreating monsoon (October–November); cyclones of the Bay of Bengal peak in October–November.")

# ---------------------------------------------------------------- (f) Odisha (4)
add(OD, "Chilika Lake was placed on the Montreux Record of threatened Ramsar sites in 1993. In which year was it removed from that record, the first Ramsar site in Asia to be removed?",
    ["2002", "1998", "2008", "2012"],
    "Why: After the new mouth to the sea was opened in 2000 and weeds were cleared, salinity and fish catch recovered, so Chilika came off the Montreux Record in 2002. The Ramsar Convention later gave the Chilika Development Authority its Wetland Conservation Award (2002). Grew from: 2018 Q45 (why Chilika is a lagoon). Family: Chilika became a Ramsar site in 1981 (India's first, with Keoladeo); Nalabana bird sanctuary; Irrawaddy dolphins at Satapada; 11.32 lakh birds counted in January 2026.")

add(OD, "Arrange the following places in the order in which the Mahanadi passes them, from its source to the sea:\n1. Cuttack\n2. Hirakud\n3. Sonepur\n4. Sihawa",
    ["4, 2, 3, 1", "4, 3, 2, 1", "2, 4, 3, 1", "4, 2, 1, 3"],
    "Why: The Mahanadi rises near Sihawa in Dhamtari district, Chhattisgarh, enters Odisha and is dammed at Hirakud near Sambalpur (1957). It then flows past Sonepur (Subarnapur), where the Tel joins it, cuts through the Satkosia gorge, and splits into many branches at Cuttack before reaching the sea near Paradip. Grew from: 2025 Q94 (Hirakud and the Mahanadi canal) and 2021 Q76 (rivers forming the coastal plain). Family: Mahanadi tributaries: Seonath, Hasdeo, Mand, Ib (left); Ong, Tel (right); its branches Kathajodi, Devi and Kuakhai.",
    k="order")
add(OD, "Which of the following hill ranges does NOT belong to the Eastern Ghats region of Odisha?",
    ["Similipal hills", "Mahendragiri", "Deomali", "Niyamgiri"],
    "Why: The Similipal hills, with Meghasani peak, lie on the Northern Plateau in Mayurbhanj. Mahendragiri (Gajapati), Deomali (Koraput, Odisha's highest peak at about 1,672 m) and Niyamgiri (Rayagada and Kalahandi) are part of the Eastern Ghats. Grew from: 2025 Q60 (hill ranges from north to south) and 2025 Q16 (Hexadeltaic region). Family: Odisha's four regions: Northern Plateau, Eastern Ghats, Central Tableland and Coastal Plains; Gandhamardan lies on the Bargarh–Balangir border.",
    k="not")

add(OD, "Arrange the following rivers in order of their length, longest first:\n1. Baitarani\n2. Mahanadi\n3. Rushikulya\n4. Brahmani",
    ["2, 4, 1, 3", "2, 1, 4, 3", "4, 2, 1, 3", "2, 4, 3, 1"],
    "Why: Mahanadi (about 851 km) is Odisha's longest river, then the Brahmani (about 799 km, formed by the Sankh and the South Koel at Rourkela), then the Baitarani (about 360 km, rising in the Gonasika hills of Keonjhar) and the Rushikulya (about 165 km, rising in the Daringbadi hills of Kandhamal). Grew from: 2021 Q76 and 2025 Q94. Family: Hirakud on the Mahanadi (1957), Rengali on the Brahmani, Upper Indravati and Balimela in the south-west.",
    k="order")

# ---------------------------------------------------------------- (g) Governance (5)
add(GOV, "When Morarji Desai became Deputy Prime Minister in 1967, who took over as chairman of the First Administrative Reforms Commission?",
    ["K. Hanumanthaiah", "Veerappa Moily", "V. Ramachandran", "T. N. Chaturvedi"],
    "Why: The First ARC was set up in January 1966 under Morarji Desai; K. Hanumanthaiah led it from 1967 and it gave 20 reports. The Second ARC (2005) was chaired by Veerappa Moily and later V. Ramachandran; its first report was 'Right to Information: Master Key to Good Governance' (2021 Q41). Grew from: 2021 Q41. Family: the First ARC proposed the Lokpal and Lokayukta (1966); the Second ARC gave 15 reports, including 'Ethics in Governance' and 'Citizen Centric Administration'.")

add(GOV, "The B. S. Baswan Committee (2016) was set up to review",
    ["the eligibility, syllabus and pattern of the Civil Services Examination", "the training of IAS officers at Mussoorie", "the pay of Central government employees", "the working of the Central Vigilance Commission"],
    "Why: The Department of Personnel and Training set up the Baswan Committee to examine the age limit, number of attempts, syllabus and scheme of the UPSC Civil Services Examination. Grew from: 2021 Q46 and 2025 Q41 (committees linked to civil services). Family: Kothari (1976, the three-stage exam), Satish Chandra (1989), Alagh (2001), Hota (2004, reforms), Yugandhar (training); Pay Commissions handle pay.")

add(GOV, "The Citizen's Charter, a public promise by an office about the standard and time limit of its services, was first launched in 1991 in",
    ["United Kingdom", "United States of America", "Sweden", "Canada"],
    "Why: Prime Minister John Major began the Citizen's Charter in the UK in 1991 to make public services answerable to the people who use them. India took it up in 1997 after a Conference of Chief Ministers; the Department of Administrative Reforms and Public Grievances guides it. Grew from: 2021 Q44 (the most effective means of citizens' control) and 2018 Q49 (a tool of executive control). Family: citizens' control: elections, public opinion, RTI (2005), social audit (MGNREGA), the Sevottam model; legislative control: Question Hour, CAG audit, committees; judicial control: writs.")
add(GOV, "In which year was the examination for the Indian Civil Service held in India (at Allahabad) for the first time, alongside the one in London?",
    ["1922", "1858", "1892", "1935"],
    "Why: For decades the ICS exam was held only in London, which kept most Indians out. After the Montagu–Chelmsford reforms, a simultaneous exam was held in India from 1922, first at Allahabad and later at Delhi. Grew from: 2025 Q95 (Lee Commission) and 2021 Q46 (civil service neutrality). Family: open competition from 1853 (Charter Act); Satyendranath Tagore the first Indian in the ICS (1863); Aitchison Commission 1886; Islington 1912; Lee 1924 led to the Public Service Commission of 1926.")

add(GOV, "Which one of the following pairs (digital platform – what it is for) is NOT correctly matched?",
    ["MCA21 – filing income tax returns", "DigiLocker – keeping official documents in digital form", "UMANG – one mobile app for many government services", "ECINET – one platform for the Election Commission's services"],
    "Why: MCA21 is the Ministry of Corporate Affairs' e-governance system for company filings, such as registering a company and filing annual returns. Income tax returns are filed on the Income Tax Department's e-filing portal. The other pairs are right; ECINET was launched on 22 January 2026 and merges more than 40 ECI apps. Grew from: 2018 Q50 (theme of the e-governance conference). Family: National e-Governance Plan 2006, Digital India 2015, e-Office, CPGRAMS (grievances), GeM (government buying).",
    k="not", n=True)

# ---------------------------------------------------------------- (g) Economy (6)
add(ECO, "In June 2025 the World Bank raised its international extreme poverty line to",
    ["$3.00 a day", "$2.15 a day", "$1.90 a day", "$4.20 a day"],
    "Why: Using the new 2021 prices (purchasing power parity), the World Bank moved the extreme poverty line from $2.15 to $3.00 a person a day. Grew from: 2021 Q48 (who assesses poverty) and 2025 Q63 (the data behind India's MPI). Family: the global MPI is made by UNDP and Oxford's OPHI; India's poverty lines came from the Lakdawala, Tendulkar (2009) and Rangarajan (2014) groups; NITI Aayog makes the national MPI from NFHS data.")

add(ECO, "India's national Multidimensional Poverty Index (MPI) has three equally weighted dimensions. Which of the following is NOT one of them?",
    ["Income", "Health", "Education", "Standard of living"],
    "Why: The MPI measures what people lack, not what they earn: health (nutrition, child and adolescent mortality, maternal health), education (years of schooling, attendance) and standard of living (cooking fuel, sanitation, drinking water, electricity, housing, assets, bank account). Grew from: 2025 Q63 (the data used, NFHS). Family: 12 indicators in India's index; NITI Aayog said about 24.82 crore people left multidimensional poverty between 2013-14 and 2022-23.")

add(ECO, "In October 2026 the Prime Minister opened a Reserve Bank of India Data Centre and Cyber Security Training Institute that will host payment systems such as RTGS and NEFT. Where is it?",
    ["Bhubaneswar, Odisha", "Hyderabad, Telangana", "Pune, Maharashtra", "Chennai, Tamil Nadu"],
    "Why: The campus at Info Valley-II, Jatni (Khordha district), near Bhubaneswar, was opened on 25 October 2026. It cost about ₹169 crore and will also train people in cyber security and AI. Grew from: 2025 Q68 (what the RBI does and does not do). Family: RTGS is for large transfers (usually ₹2 lakh and above), NEFT for normal ones; RBI was set up on 1 April 1935 and nationalised in 1949; its Governor heads the six-member Monetary Policy Committee.",
    n=True)

add(ECO, "Who made the first scientific estimate of India's national income, for the year 1931-32?",
    ["V. K. R. V. Rao", "Dadabhai Naoroji", "P. C. Mahalanobis", "R. C. Dutt"],
    "Why: V. K. R. V. Rao used a scientific method to estimate national income for 1931-32. Dadabhai Naoroji made the first rough estimate (for 1867-68) in 'Poverty and Un-British Rule in India'. P. C. Mahalanobis chaired the National Income Committee of 1949. Grew from: 2018 Q52 (the best measure of growth) and 2025 Q21 (the largest sector of GDP). Family: the NSO releases GDP; the new GDP series of 2026 uses the base year 2022-23; GVA = GDP − product taxes + product subsidies.")

add(ECO, "Since the Forward Markets Commission was merged into it in 2015, which body regulates the commodity derivatives market in India?",
    ["Securities and Exchange Board of India (SEBI)", "Reserve Bank of India", "NABARD", "Ministry of Consumer Affairs"],
    "Why: In September 2015 the Forward Markets Commission, which had regulated commodity futures since 1953, was merged with SEBI, so one regulator now watches both share and commodity markets. Grew from: 2018 Q69 (insurance regulator) and 2018 Q95 (mutual funds). Family: IRDAI (insurance, Hyderabad), PFRDA (pensions), TRAI (telecom), CCI (competition), FSSAI (food safety); SEBI got statutory powers in 1992.")

add(ECO, "Which Five Year Plan had the theme 'Growth with Social Justice and Equality'?",
    ["Ninth Plan (1997-2002)", "Eighth Plan (1992-97)", "Tenth Plan (2002-07)", "Seventh Plan (1985-90)"],
    "Why: The Ninth Plan, the first after the 1991 reforms had settled, aimed at growth with social justice and equality. The Eleventh Plan aimed at 'faster and more inclusive growth' and the Twelfth at 'faster, more inclusive and sustainable growth'. Grew from: 2018 Q51, 2021 Q47, Q49 and 2025 Q40 (the Rolling Plan and the aims of the plans). Family: Second Plan (Mahalanobis, heavy industry), Plan holiday 1966-69, Rolling Plan 1978-80, NITI Aayog replaced the Planning Commission on 1 January 2015.")

# ---------------------------------------------------------------- (h) Defence (12)
add(DEF, "Hashim Moosa, a Lashkar-e-Taiba commander accused in the Pahalgam attack, was killed in Budgam district in September 2026 in which operation?",
    ["Operation Korag", "Operation Mahadev", "Operation Keller", "Operation Sindoor"],
    "Why: Operation Korag was run in the Korag area of Yousmarg, Budgam, on the night of 29 September 2026 by the Army's Chinar Corps, J&K Police and CRPF. Operation Mahadev (July 2025) killed three Pahalgam attackers near Srinagar; Operation Keller (Shopian, May 2025) was asked in 2025; Operation Sindoor (7 May 2025) was India's strike on terror camps after Pahalgam. Grew from: 2025 Q20 and Q50 (Operation Zero Line, Operation Keller). Family: the Pahalgam attack of 22 April 2025 killed 26 people at Baisaran.",
    n=True)

add(DEF, "Exercise Khaan Quest, in which an Indian Army contingent took part in June–July 2026, is a multinational peacekeeping exercise hosted by",
    ["Mongolia", "Kazakhstan", "Kyrgyzstan", "Uzbekistan"],
    "Why: Mongolia hosts Khaan Quest every year at the Five Hills Training Area near Ulaanbaatar. The 23rd edition (20 June–3 July 2026) trained for UN peacekeeping; India sent 40 soldiers, mostly from the JAT Regiment. Grew from: 2021 Q20 and 2025 Q55, Q90 (partners of exercises). Family: India–Mongolia bilateral: Nomadic Elephant (18th edition, Pithoragarh, 2026); Kazakhstan: KAZIND; Kyrgyzstan: KHANJAR; Uzbekistan: DUSTLIK.",
    n=True)

add(DEF, "The Indian Army declared 2026 as the",
    ["Year of Networking and Data Centricity", "Year of Reforms", "Year of Technology Absorption", "Year of Transformation"],
    "Why: In January 2026 the Army named 2026 the 'Year of Networking and Data Centricity', to link its units and sensors through secure networks and use data in decisions. The Ministry of Defence had called 2025 the 'Year of Reforms', and the Army called 2024 the 'Year of Technology Absorption'. Grew from: 2025 Q13 (which ministry launched Bharat Ranbhoomi Darshan). Family: the Army's 'Decade of Transformation' (2023-2032); Bhairav light commando battalions (2026); the 78th Army Day parade at Jaipur.",
    n=True)

add(DEF, "The European Sky Shield Initiative, a plan for European countries to build a common air and missile defence, was started in 2022 by",
    ["Germany", "France", "Poland", "United Kingdom"],
    "Why: Chancellor Olaf Scholz of Germany proposed the European Sky Shield Initiative in August 2022 after Russia attacked Ukraine; many European countries joined to buy air-defence systems together. Grew from: 2025 Q9 (the country of 'Golden Dome'). Family: Golden Dome (USA, 2025), Iron Dome and Arrow (Israel), THAAD and Patriot (USA), S-400 (Russia, bought by India), Mission Sudarshan Chakra (India's planned national shield, announced in 2025).")

add(DEF, "Which of the following countries did NOT take part in Exercise PRAGATI 2026, which the Indian Army hosted at Umroi, Meghalaya?",
    ["Bangladesh", "Bhutan", "Laos", "Seychelles"],
    "Why: PRAGATI (Partnership of Regional Armies for Growth and Transformation in the Indian Ocean Region) began on 20 May 2026 with 12 friendly armies: Bhutan, Cambodia, Indonesia, Laos, Malaysia, Maldives, Myanmar, Nepal, Philippines, Seychelles, Sri Lanka and Vietnam. Bangladesh was not among them. Grew from: 2025 Q7 (the country that did NOT take part in Sea Dragon). Family: other exercises India hosts for many nations: MILAN (navy), Tarang Shakti (air force), Sahayata Setu (relief).",
    k="not", n=True)

add(DEF, "The National Defence College, which trains senior officers of the armed forces and the civil services in national strategy, is located at",
    ["New Delhi", "Secunderabad", "Mhow", "Wellington"],
    "Why: The National Defence College was opened in New Delhi in 1960; it runs a one-year course for brigadiers and their equals and for senior civil servants. Secunderabad has the College of Defence Management, Mhow the Army War College, and Wellington the Defence Services Staff College. Grew from: 2018 Q58 and 2021 Q81 (the Indian National Defence University at Binola). Family: NDA Khadakwasla, IMA Dehradun, INA Ezhimala, Air Force Academy Dundigal, RIMC Dehradun.")

add(DEF, "Who was the first woman to rise to the rank of Lieutenant General in the Indian Armed Forces?",
    ["Punita Arora", "Padma Bandopadhyay", "Madhuri Kanitkar", "Sadhna Saxena Nair"],
    "Why: Dr Punita Arora of the Army Medical Corps became the first woman Lieutenant General in 2004 and later the first woman Vice Admiral of the Navy. Padma Bandopadhyay became the first woman Air Marshal (2004); Madhuri Kanitkar and Sadhna Saxena Nair became Lieutenant Generals later. Grew from: 2021 Q84 (the 'Missile Woman of India', Tessy Thomas). Family: A. P. J. Abdul Kalam (Missile Man), Sam Manekshaw (first Field Marshal, 1973), Arjan Singh (Marshal of the Air Force), Avani Chaturvedi (first woman to fly a fighter solo).")

add(DEF, "Which document did the Raksha Mantri release at the Army Commanders' Conference in New Delhi in October 2026?",
    ["Land Warfare Doctrine 2026", "RAKSHA document on defence diplomacy", "Joint Doctrine for Cyberspace Operations", "Indian Maritime Security Strategy"],
    "Why: On 23 October 2026 Rajnath Singh released the Land Warfare Doctrine 2026, which prepares the Army for drones, artificial intelligence and multi-domain war over the next 20-30 years. The RAKSHA document on defence diplomacy came out in September 2026. Grew from: 2018 Q3 (the IAF Commanders' Conference). Family: the Army Commanders' Conference meets twice a year; the earlier Land Warfare Doctrine was of 2018; the Navy Commanders' Conference and the Combined Commanders' Conference are its neighbours.",
    n=True)

add(DEF, "The Light Combat Aircraft 'Tejas' was designed by",
    ["Aeronautical Development Agency (ADA)", "Hindustan Aeronautics Limited (HAL)", "Bharat Electronics Limited (BEL)", "Defence Research and Development Laboratory (DRDL)"],
    "Why: The Aeronautical Development Agency, Bengaluru, under the Ministry of Defence, designed the Tejas; Hindustan Aeronautics Limited builds it. It joined the Air Force in 2016 with No. 45 Squadron 'Flying Daggers', and HAL handed over Tejas trainers in 2026. Trap: HAL is the maker, not the designer. Grew from: 2018 Q56 (first indigenous tank, Arjun), 2018 Q57 (Rafale) and 2021 Q85 (ALH inducted on INS Utkrosh). Family: ALH Dhruv and LCH Prachand (HAL), INS Vikrant (Cochin Shipyard, 2022), Arjun tank (CVRDE, Chennai).")
add(DEF, "'Iron Beam', a laser-based air-defence system that completed its development trials in 2025, belongs to which country?",
    ["Israel", "United States of America", "South Korea", "Taiwan"],
    "Why: Iron Beam, made by Israel's Rafael and Elbit, uses a high-power laser to shoot down rockets, drones and mortar shells at a very low cost per shot. It works with Israel's Iron Dome, David's Sling and Arrow systems. Grew from: 2025 Q9 (Golden Dome, USA). Family: THAAD and Patriot (USA), S-400 (Russia), Golden Dome (USA), European Sky Shield (Germany-led); India's DRDO tested its own laser weapon in 2025.",
    n=True)

add(DEF, "Consider the following statements about the Solid Fuel Ducted Ramjet (SFDR) flight demonstration of February 2026:\n1. The flight was carried out from Pokhran, Rajasthan.\n2. The lead laboratory is DRDO's Defence Research and Development Laboratory (DRDL), Hyderabad.\n3. The technology is meant mainly for very long-range air-to-air missiles.\nWhich of the statements given above is/are correct?",
    S3, "Why: Statements 2 and 3 are right. Statement 1 is wrong: the flight on 3 February 2026 was from the Integrated Test Range, Chandipur, Odisha. A ducted ramjet breathes in air to burn its solid fuel, so the missile keeps its speed over a long range; a booster first brings it up to speed. Grew from: 2025 Q51 (statements on the scramjet engine). Family: ramjet (needs speed, works up to about Mach 5), scramjet (air flows faster than sound inside; DRDL ran a combustor for 1,200 seconds in May 2026), MIRV (Mission Divyastra 2024).",
    k="stmt", a=1, n=True)

add(DEF, "The second edition of Exercise Tarang Shakti, the multinational air exercise hosted by the Indian Air Force (September–October 2026), was held at",
    ["Jodhpur", "Sulur", "Hindan", "Jamnagar"],
    "Why: Tarang Shakti 2026 ran from 26 September to 12 October 2026 at Jodhpur, Rajasthan, under the theme 'Power in Partnership'; seven foreign air forces flew and US F-35 stealth fighters took part for the first time. The first edition (2024) was held in two phases, at Sulur (Tamil Nadu) and Jodhpur. Grew from: 2025 Q73 (Desert Flag statements). Family: Pitch Black (Australia), Red Flag (USA), Garuda (France), Desert Flag (UAE), Veer Guardian (Japan).",
    n=True)

# ---------------------------------------------------------------- (i) Science & Tech (3)
add(SCI, "Which one of the following pairs (space mission – country or agency) is NOT correctly matched?",
    ["SLIM – India", "Artemis II – United States of America", "Tianwen-2 – China", "Hera – European Space Agency"],
    "Why: SLIM (Smart Lander for Investigating Moon) is Japan's: in January 2024 it made Japan the fifth country to soft-land on the Moon. Artemis II flew astronauts around the Moon in April 2026; Tianwen-2 is China's asteroid sample-return mission (2025); Hera is ESA's mission to the Didymos asteroids (2024). Grew from: 2021 Q11 (statements on Chang'e-5). Family: in November 2026 a Pakistani became the first foreign astronaut on China's Tiangong station; India's Chandrayaan-3 landed near the south pole in 2023.",
    k="not", n=True)

add(SCI, "Which one of the following pairs (national mission – ministry or department) is NOT correctly matched?",
    ["National Quantum Mission – Ministry of Earth Sciences", "Deep Ocean Mission – Ministry of Earth Sciences", "IndiaAI Mission – Ministry of Electronics and Information Technology", "National Green Hydrogen Mission – Ministry of New and Renewable Energy"],
    "Why: The National Quantum Mission (2023, about ₹6,000 crore to 2030-31) is run by the Department of Science and Technology. The other three pairs are right; the Deep Ocean Mission includes Samudrayaan, which will take three people 6,000 m down in the Matsya-6000 submersible. Grew from: 2021 Q8 and Q9 (statements on national missions and BHASHINI). Family: India Semiconductor Mission 2.0 (approved July 2026, MeitY), BHASHINI (language AI, MeitY), Prototype Fast Breeder Reactor at Kalpakkam (first criticality April 2026).",
    k="not", n=True)

add(SCI, "Match List I (Nobel Prize 2026) with List II (winners):\nList I: a. Physics  b. Chemistry  c. Physiology or Medicine  d. Economic Sciences\nList II: 1. Robert E. Hall and Michael Woodford  2. Francis Halzen  3. Karl Deisseroth, Peter Hegemann and Georg Nagel  4. Henri B. Kagan and Kensō Soai",
    [M(2, 4, 3, 1), M(4, 2, 3, 1), M(2, 4, 1, 3), M(2, 3, 4, 1)],
    "Why: Physics went to Francis Halzen for the IceCube Neutrino Observatory at the South Pole; Chemistry to Kagan (France) and Soai (Japan) for non-linear effects in making mirror-image molecules; Medicine to Deisseroth, Hegemann and Nagel for optogenetics (switching nerve cells on and off with light); Economics to Hall and Woodford for the microeconomic basis of keeping the economy stable. Grew from: 2021 Q91 (the Chemistry Nobel for lithium-ion batteries). Family: 2025 Physics went to Clarke, Devoret and Martinis (quantum tunnelling in circuits).",
    k="match", n=True)

# ---------------------------------------------------------------- (i) Environment (11)
add(ENV, "Earth Day (22 April) is observed by the United Nations under which name, adopted by the General Assembly in 2009?",
    ["International Mother Earth Day", "World Environment Day", "International Day for Biological Diversity", "World Nature Conservation Day"],
    "Why: In 2009 the UN General Assembly named 22 April 'International Mother Earth Day', on a proposal led by Bolivia. World Environment Day is 5 June (UNEP, first held in 1973) and the Day for Biological Diversity is 22 May. Grew from: 2018 Q61, 2021 Q10 and 2025 Q2 (Earth Day themes). Family: the first Earth Day was in 1970 in the USA (Senator Gaylord Nelson); the theme 'Our Power, Our Planet' was used in both 2025 and 2026.",
    k="one")

add(ENV, "The Kyoto Protocol was adopted on",
    ["11th December 1997", "21st December 2004", "10th December 1987", "9th December 2003"],
    "Why: The Kyoto Protocol to the UNFCCC was adopted at COP3 in Kyoto, Japan, on 11 December 1997 and came into force on 16 February 2005. It set binding cuts in six greenhouse gases for rich countries only. This is an exact past question. Grew from: 2025 Q69 itself, and 2018 Q63 (gases named in Kyoto). Family: UNFCCC 1992 (Rio), Paris Agreement 2015 (COP21), Montreal Protocol 1987, Kigali Amendment 2016, Minamata (mercury) 2013.",
    a=0, src="2025 Q69")

add(ENV, "The IUCN World Conservation Congress of October 2025 was held in",
    ["Abu Dhabi, United Arab Emirates", "Marseille, France", "Honolulu, United States of America", "Jeju, South Korea"],
    "Why: The IUCN Congress, held about every four years, met in Abu Dhabi from 9 to 15 October 2025, the first time in the Arab world. The previous ones were at Marseille (2021), Honolulu, Hawaii (2016) and Jeju (2012). Grew from: 2021 Q14 (the venue of the World Forestry Congress). Family: COP30 Belém, Brazil (2025); COP31 Antalya, Türkiye (2026); CBD COP16 Cali, Colombia (2024); IUCN's headquarters is at Gland, Switzerland, and it keeps the Red List.",
    n=True)

add(ENV, "Which of the following statements about the India State of Forest Report (ISFR) 2023 is NOT correct?",
    ["Forest and tree cover together make up about 40 per cent of India's area.", "It is the 18th report in the series.", "It was prepared by the Forest Survey of India, Dehradun.", "Lakshadweep has the highest forest cover as a share of its area among all States and Union Territories."],
    "Why: Forest and tree cover together make up about 25 per cent of India's area (25.17%), still short of the National Forest Policy goal of one-third. The other statements are right; ISFR 2023 was released in December 2024. Grew from: 2018 Q48 (State with the highest share of forest) and 2025 Q92 (top States for increase). Family: largest forest cover by area: Madhya Pradesh, then Arunachal Pradesh and Chhattisgarh; highest share among States: Mizoram; the report comes out every two years.",
    k="not", n=True)
add(ENV, "The role and position of a species in its environment, including what it eats, where it lives and how it interacts with others, is called its",
    ["ecological niche", "habitat", "ecotone", "biome"],
    "Why: A niche is a species' 'profession' in nature; its habitat is only its 'address'. An ecotone is the zone where two ecosystems meet (asked as edge species), and a biome is a large region with similar climate and vegetation, such as a desert or tundra. Grew from: 2018 Q15 (ecology), 2021 Q95 and 2025 Q23 (endemic species). Family: keystone species (holds the ecosystem together), flagship species (draws public support, like the tiger), umbrella species, ecological succession.")

add(ENV, "Which one of the following pairs is NOT correctly matched?",
    ["Intergovernmental Panel on Climate Change (IPCC) – set up at the Rio Earth Summit in 1992", "India's net-zero target year – 2070", "Paris Agreement – adopted at COP21 in 2015", "Glasgow Climate Pact – COP26 in 2021"],
    "Why: The IPCC was set up in 1988 by the World Meteorological Organization and UNEP to assess climate science; it does not come from the Rio Summit. The UNFCCC was the treaty opened for signing at Rio in 1992. The other pairs are right. Grew from: 2021 Q99 and 2025 Q66 (evidence and models of climate change). Family: IPCC's Sixth Assessment Report (2023); the Paris goal of well below 2 °C, aiming for 1.5 °C; India announced 2070 net zero at Glasgow.",
    k="not")

add(ENV, "The word 'ecosystem' was coined in 1935 by",
    ["A. G. Tansley", "Raymond Lindeman", "Eugene Odum", "Ernst Haeckel"],
    "Why: The British ecologist Arthur Tansley used the word 'ecosystem' for living things and their non-living surroundings working as one unit. Ernst Haeckel coined 'ecology' (1866); Raymond Lindeman gave the ten per cent law of energy flow (1942); Eugene Odum wrote the classic textbook on ecosystems. Grew from: 2018 Q13 (the upper part of a sea ecosystem) and 2021 Q100 (assimilation efficiency). Family: producers, consumers and decomposers; food chain and food web; plankton and nekton.")

add(ENV, "Earth Day, observed on 22 April in more than 190 countries, is organised worldwide by",
    ["EARTHDAY.ORG", "United Nations Environment Programme", "WWF", "IUCN"],
    "Why: EARTHDAY.ORG, the group that grew out of the first Earth Day of 1970, sets the theme each year; it is not a UN body. UNEP leads World Environment Day (5 June). The theme for both 2025 and 2026 was 'Our Power, Our Planet'; 2024 was 'Planet vs. Plastics' (asked in 2025). Grew from: 2018 Q61, 2021 Q10 and 2025 Q2. Family: World Wetlands Day (2 February), Biodiversity Day (22 May), World Oceans Day (8 June), Ozone Day (16 September).")

add(ENV, "The Khavda Renewable Energy Park, planned to be the world's largest renewable energy park (about 30 GW), is in which district?",
    ["Kutch, Gujarat", "Jaisalmer, Rajasthan", "Anantapur, Andhra Pradesh", "Rewa, Madhya Pradesh"],
    "Why: Khavda lies on the barren land of the Rann of Kutch near the Pakistan border; it combines solar and wind power on about 538 sq km. Grew from: 2021 Q98 (the world's largest solar park). Family: Bhadla Solar Park (Jodhpur, Rajasthan), Pavagada (Karnataka), Rewa Ultra Mega Solar (Madhya Pradesh); India's target is 500 GW of non-fossil capacity by 2030; Green Energy Corridors carry this power.",
    n=True)

add(ENV, "Under its Paris Agreement pledge (NDC), India aims to create an additional carbon sink through more forest and tree cover by 2030 of",
    ["2.5 to 3 billion tonnes of CO2 equivalent", "1 to 1.5 billion tonnes of CO2 equivalent", "5 billion tonnes of CO2 equivalent", "10 billion tonnes of CO2 equivalent"],
    "Why: India's NDC of 2015, updated in 2022, promises an additional carbon sink of 2.5-3 billion tonnes of CO2 equivalent by 2030, cutting emissions intensity of GDP by 45% from 2005 levels, and 50% of power capacity from non-fossil sources (reached in June 2025). Grew from: 2021 Q99 and 2025 Q66. Family: net zero by 2070 (Panchamrit, Glasgow 2021); Green India Mission; Mission LiFE.")

add(ENV, "'Blue baby syndrome' (methaemoglobinaemia) is caused by too much of which substance in drinking water?",
    ["Nitrate", "Fluoride", "Arsenic", "Lead"],
    "Why: Nitrate from fertilisers and sewage seeps into groundwater; in babies it turns blood haemoglobin into a form that cannot carry oxygen, so the skin looks blue. Too much fluoride causes fluorosis (teeth and bones), arsenic causes skin lesions and cancer (West Bengal, Bihar), and lead harms the brain. Grew from: 2025 Q46 (statements on groundwater). Family: the BIS limit for nitrate is 45 mg per litre; Jal Jeevan Mission (tap water to rural homes), Atal Bhujal Yojana; World Water Day 2026 theme 'Water and Gender'.")
# ---------------------------------------------------------------- (j) Institutions (7)
add(INS, "Which of the following countries began a two-year term as a non-permanent member of the UN Security Council in January 2026?",
    ["Latvia", "India", "Japan", "Brazil"],
    "Why: The members elected in June 2025 for 2026-27 are Bahrain, Colombia, the Democratic Republic of the Congo, Latvia and Liberia; Latvia is on the Council for the first time. India last served in 2021-22, Japan in 2023-24 and Brazil in 2022-23. Grew from: 2021 Q57 and Q58 (who was elected, and for how long) and 2018 Q99 (the P5). Family: ten non-permanent members, five elected each year by the General Assembly for two years; the P5 (USA, UK, France, Russia, China) hold the veto; India has served eight terms.",
    n=True)

add(INS, "The International Solar Alliance was launched in November 2015 at COP21 in Paris jointly by India and",
    ["France", "United States of America", "Germany", "Japan"],
    "Why: Prime Minister Modi and President François Hollande launched the ISA on 30 November 2015 to bring solar power to countries between the two Tropics. Its framework agreement came into force in December 2017, and it was the first treaty-based international body with headquarters in India (Gurugram, Haryana). Grew from: 2021 Q52 (ISA headquarters) and 2021 Q59 (One Sun One World One Grid). Family: CDRI (2019, New Delhi), Global Biofuels Alliance (G20 Delhi, 2023), International Big Cat Alliance (2023).")

add(INS, "Match List I (international court or tribunal) with List II (its seat):\nList I: a. International Court of Justice  b. International Tribunal for the Law of the Sea  c. European Court of Human Rights  d. Court of Arbitration for Sport\nList II: 1. Strasbourg  2. Lausanne  3. The Hague  4. Hamburg",
    [M(3, 4, 1, 2), M(4, 3, 1, 2), M(3, 4, 2, 1), M(3, 1, 4, 2)],
    "Why: The ICJ, the UN's main court, sits at The Hague (15 judges, nine-year terms). ITLOS, set up under the UN sea law convention (UNCLOS), sits at Hamburg; the European Court of Human Rights at Strasbourg; and the Court of Arbitration for Sport, which hears doping and selection cases, at Lausanne. Grew from: 2018 Q98 (an Indian President of the ICJ, Nagendra Singh). Family: the International Criminal Court is also at The Hague; Dalveer Bhandari is India's ICJ judge; in November 2026 the ICJ found Myanmar committed genocide against the Rohingya.",
    k="match")

add(INS, "Consider the following statements:\n1. Indonesia became a full member of BRICS in January 2025.\n2. Finland became the 31st member of NATO in April 2023.\n3. Iran became a full member of the Shanghai Cooperation Organisation in 2023.\nWhich of the statements given above is/are correct?",
    S3, "Why: All three are right. Indonesia joined BRICS on 6 January 2025 (BRICS now lists 11 members); Finland joined NATO on 4 April 2023 after Russia attacked Ukraine (Sweden became the 32nd in March 2024); Iran joined the SCO at India's virtual summit in July 2023, and Belarus in 2024. Grew from: 2021 Q13 (SAARC members), 2021 Q54 (NATO's strength) and 2018 Q64 (NAM). Family: Timor-Leste became ASEAN's 11th member in October 2025; English became an SCO official language in 2026.",
    k="stmt", a=3)

add(INS, "The 'Maratha Military Landscapes of India', inscribed as a UNESCO World Heritage Site in July 2025, is a group of twelve forts. Eleven are in Maharashtra. In which State is the twelfth, Gingee Fort?",
    ["Tamil Nadu", "Karnataka", "Goa", "Telangana"],
    "Why: The series covers forts such as Raigad, Rajgad, Pratapgad, Shivneri, Salher, Sindhudurg, Vijaydurg and Suvarnadurg in Maharashtra, and Gingee in Tamil Nadu, which the Marathas held in the 17th century. It became India's 44th World Heritage Site. Grew from: 2025 Q86 (what the Memory of the World Register keeps). Family: Sarnath became India's 45th site in July 2026; Odisha's only site is the Sun Temple, Konark (1984); Moidams of Assam (2024).")

add(INS, "Under India's chair, the 18th BRICS Summit was held in September 2026 at",
    ["New Delhi", "Rio de Janeiro", "Kazan", "Johannesburg"],
    "Why: India hosted the 18th summit in New Delhi on 12–13 September 2026 with the theme 'Building for Resilience, Innovation, Cooperation and Sustainability' and adopted the New Delhi Declaration. Rio de Janeiro hosted the 17th (2025), Kazan the 16th (2024) and Johannesburg the 15th (2023). China chairs BRICS in 2027. Grew from: 2018 Q23, 2021 Q53 and Q56 (hosts of summits). Family: SCO 2026 at Bishkek; G7 2026 at Évian-les-Bains, France; Quad leaders met at Manila in November 2026; BRICS's New Development Bank is at Shanghai.",
    n=True)

add(INS, "The Green Grids Initiative – One Sun One World One Grid (GGI–OSOWOG) was launched at COP26 in Glasgow (2021) jointly by India and",
    ["United Kingdom", "France", "Australia", "United Arab Emirates"],
    "Why: India's idea of 'One Sun One World One Grid' (first set out by PM Modi in 2018) was joined with the UK's Green Grids Initiative and launched at Glasgow on 2 November 2021, with the International Solar Alliance as its partner. The aim is a world grid that carries solar power across time zones. Grew from: 2021 Q59 (which body's vision is One Sun One World One Grid). Family: ISA (India and France, 2015), its headquarters at Gurugram; the World Bank is ISA's partner for financing.",
    n=True)
