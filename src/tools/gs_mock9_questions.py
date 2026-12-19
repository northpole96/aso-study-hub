# GS Mock 09 (19 Dec 2026). Drawn with: python3 .claude/skills/aso-mock/scripts/draw.py ga --n 100 --seed 167668
# Exact past questions: 2021 Q21 (ruler pairs), 2025 Q80 (Congo), 2025 Q95 (Lee Commission), 2021 Q94 (hotspots).
# The drawn repeat 2025 Q45 (firsts) was swapped for 2021 Q21: GS Mock 08 had already repeated 2025 Q45.
# News: ga/guides/ca-jan-nov-2026.md (items without a Check line); web reports for the Maldives tobacco ban, the 29th NCeG,
# the Combined Commanders' Conference, the BBNJ Agreement and the two Article 21 rulings.
# Slots 5, 12 and 60 were drawn as news and became static; slot 73 was drawn as static and became news.
S12 = ["Only 1", "Only 2", "Both 1 and 2", "Neither 1 nor 2"]
S3 = ["Only 1 and 2", "Only 2 and 3", "Only 1 and 3", "1, 2 and 3"]
def M(a, b, c, d):
    return "a-%d, b-%d, c-%d, d-%d" % (a, b, c, d)

META = dict(
    paper="ga",
    title="ASO GS Mock 09",
    hub_title="GS Mock 09",
    masthead="GS Mock 09",
    heading="General Studies Paper I · Mock 09",
    tagline="100 questions drawn by probability<br>from the <b>2018, 2021 and 2025</b> papers.",
    key="aso-gs-mock-2027-9",
    code="GS09",
    out="ga/mocks/gs-mock-9.html",
    minutes=90,
    seed=20261219,
    order="mixed",
    date="19 Dec 2026",
    draw="python3 .claude/skills/aso-mock/scripts/draw.py ga --n 100 --seed 167668",
    intro=[
        "This is a full General Awareness paper of 100 questions in 90 minutes, with +1 for a right answer and −0.25 for a wrong one. The plan was drawn by probability from the 2018, 2021 and 2025 papers (2018 counts half) and the official syllabus, so Polity, Modern History, Defence and Environment come up most. Each question is the next angle of a family the examiner has already used, and the angles are new compared with the earlier GS mocks.",
        "Four questions are exact past questions (2021 Q21, 2025 Q80, 2025 Q95 and 2021 Q94). About a quarter is news, mostly from 2026. Every explanation says why the answer is right, which past question it grew from, and the neighbouring facts that may come next.",
    ],
)

Q = []
def add(s, q, o, e, k="one", n=False, c=False, a=None, **x):
    d = dict(s=s, q=q, o=o, e=e, k=k, n=n, c=c, a=a); d.update(x); Q.append(d)

GN, HIS, POL, WG, IG, OD, GOV, ECO, DEF, SCI, ENV, INS = ("General News", "Modern History", "Polity", "World Geography",
    "India Geography", "Odisha", "Governance", "Economy", "Defence", "Science & Tech", "Environment", "Institutions")
ST = "\nWhich of the statements given above is/are correct?"

# ---------------------------------------------------------------- (a)(b) General News (12)
add(GN, "In November 2026 an astronaut of which country became the first foreigner to visit China's Tiangong space station?",
    ["Pakistan", "Russia", "Egypt", "Kazakhstan"],
    "Why: Muhammad Zeeshan Ali of Pakistan's space agency SUPARCO flew on Shenzhou-24 on 25 November 2026. He was also the first Pakistani to reach orbit. Tiangong means 'heavenly palace', and China built it alone. Trap: Russia is China's partner in many space plans, but it runs its part of the International Space Station (ISS). Grew from: 2025 Q49 (the first country to do something). Family: Shubhanshu Shukla was the first Indian on the ISS (2025); Rakesh Sharma was the first Indian in space (1984).",
    n=True)

add(GN, "In July 2026 which company made the first orbital launch by a private Indian firm, with its rocket Vikram-1?",
    ["Skyroot Aerospace", "Agnikul Cosmos", "Pixxel", "Dhruva Space"],
    "Why: Skyroot Aerospace of Hyderabad launched Vikram-1 from Sriharikota on 18 July 2026, and it reached orbit on its first flight. The rocket is named after Vikram Sarabhai. Trap: Agnikul Cosmos of Chennai also builds rockets, but Pixxel and Dhruva Space make satellites. Grew from: 2018 Q53 and 2021 Q5 (a 'first in India'). Family: Skyroot's Vikram-S (2022) was the first private Indian rocket, but it did not go into orbit; IN-SPACe is the body that permits private space work.",
    n=True)

add(GN, "The new Dedicated Freight Corridor announced in the Union Budget 2026-27 will join Dankuni in West Bengal with which city?",
    ["Surat", "Ludhiana", "Vijayawada", "Mumbai"],
    "Why: The new corridor will run from Dankuni in the east to Surat in Gujarat in the west. A freight corridor is a railway line kept only for goods trains. Trap: Ludhiana is an end of the Eastern corridor that is already built. Grew from: 2018 Q17 (the two ends of the first bullet train). Family: Eastern corridor, Ludhiana to Sonnagar; Western corridor, Dadri to Jawaharlal Nehru Port; the first bullet train line joins Mumbai and Ahmedabad.",
    n=True)

add(GN, "Which one of the following pairs (country in the news in 2026 – capital) is NOT correctly matched?",
    ["Myanmar – Yangon", "Seychelles – Victoria", "Kyrgyzstan – Bishkek", "Azerbaijan – Baku"],
    "Why: The capital of Myanmar is Naypyidaw. Yangon (Rangoon) is the largest city and was the capital until the government moved in 2005-06. The other pairs are right: Seychelles kept 50 years of freedom in 2026, Bishkek hosted the SCO summit and Baku hosted World Environment Day. Grew from: 2021 Q17 (the incorrect statement about a country). Family: other capitals that are not the largest city are Canberra (Australia), Ankara (Türkiye), Astana (Kazakhstan) and Brasília (Brazil).",
    k="not")

add(GN, "Match List I (folk theatre or ritual dance) with List II (State):\nList I:\na. Theyyam\nb. Yakshagana\nc. Bhavai\nd. Nautanki\nList II:\n1. Karnataka\n2. Uttar Pradesh\n3. Kerala\n4. Gujarat",
    [M(3, 1, 4, 2), M(1, 3, 4, 2), M(3, 1, 2, 4), M(4, 1, 3, 2)],
    "Why: Theyyam is a ritual dance of north Kerala in which the dancer is worshipped as a god. Yakshagana is the dance-drama of coastal Karnataka, Bhavai is the folk theatre of Gujarat and Nautanki is the folk opera of Uttar Pradesh. Trap: Theyyam and Yakshagana both have tall headgear and come from neighbouring States. Grew from: 2021 Q6 (match the State and its dance). Family: Tamasha, Maharashtra; Jatra, Odisha and Bengal; Therukoothu, Tamil Nadu; Daskathia and Prahlad Natak, Odisha.",
    k="match")

add(GN, "The PM RAHAT scheme, launched in February 2026, gives:",
    ["cashless treatment to victims of road accidents", "monthly pensions to widows and the elderly", "crop insurance to small farmers", "houses to families hit by floods"],
    "Why: PM RAHAT stands for Road Accident Victim Hospitalisation and Assured Treatment. A victim gets hospital care without paying, up to Rs 1.5 lakh, for the first seven days after the accident. The Ministry of Road Transport and Highways runs it. Trap: the pension scheme NSAP was the one renamed PM Samajik Sahayata Yojana in October 2026. Grew from: 2018 Q20 (POSHAN Abhiyaan). Family: crop insurance is PM Fasal Bima Yojana; the number to call after an accident is 112.",
    n=True)

add(GN, "'Taiwan Travelogue', which won the International Booker Prize in May 2026, was first written in which language?",
    ["Mandarin Chinese", "Japanese", "Korean", "Malay"],
    "Why: Yáng Shuāng-zǐ wrote the novel in Mandarin Chinese, and Lin King translated it. It is the first book translated from Mandarin to win. The prize is for a book translated into English, so the writer and the translator share the money. Grew from: 2018 Q21 and 2021 Q19 (winners of world awards). Family: Banu Mushtaq's 'Heart Lamp' (Kannada, translated by Deepa Bhasthi) won in 2025; Geetanjali Shree's 'Tomb of Sand' (Hindi) won in 2022.",
    n=True)

add(GN, "In September 2026 Odisha signed an MoU worth about Rs 2.1 lakh crore with the International Holding Company (IHC). IHC belongs to which country?",
    ["United Arab Emirates", "Saudi Arabia", "Singapore", "Qatar"],
    "Why: IHC is a large company of Abu Dhabi in the United Arab Emirates (UAE). The pact was signed there on 9 September 2026, during the Chief Minister's visit, and the Adani Group is also a partner. It covers 14 projects, mostly in metals. Grew from: 2021 Q3 (Villages of Excellence with Israel). Family: India and the UAE have had a trade pact called CEPA since 2022; the UAE joined BRICS in 2024 and left OPEC in May 2026.",
    n=True)

add(GN, "Which was the first country to enforce a 'generational' ban on tobacco, so that no one born on or after 1 January 2007 can ever buy it there?",
    ["Maldives", "New Zealand", "United Kingdom", "Bhutan"],
    "Why: The Maldives brought the ban into force on 1 November 2025, and it covers tourists too. Trap: New Zealand was first to pass such a law, in 2022, but repealed it before it began. Grew from: 2025 Q49 (the first country to make AI-made child abuse material a crime). Family: Australia was the first to bar children under 16 from social media (December 2025); World No Tobacco Day is 31 May.",
    n=True)

add(GN, "Which country was ranked first in the World Happiness Report 2026, for the ninth year in a row?",
    ["Finland", "Denmark", "Iceland", "Norway"],
    "Why: Finland was first again in the report of 20 March 2026, the International Day of Happiness. Iceland was second and Denmark third, so all the wrong options are near neighbours. India was 116th of 147 countries and Afghanistan was last. Grew from: 2018 Q8 (Global Peace Index) and 2021 Q18 (World Giving Index). Family: Norway was first in the World Press Freedom Index 2026, and Singapore has the strongest passport in the Henley Index.",
    n=True)

add(GN, "In the Swachh Vayu Sarvekshan (clean air survey) 2026, which Odisha city stood first among cities with 3 to 10 lakh people?",
    ["Rourkela", "Cuttack", "Sambalpur", "Berhampur"],
    "Why: Rourkela was first in its group, and Lucknow was first among cities with more than 10 lakh people. The results came out on 7 September 2026, the International Day of Clean Air for Blue Skies. Another Odisha town, Kalinganagar, led the group below 3 lakh. Grew from: 2018 Q6 (the India Smart Cities Award). Family: the survey is a part of the National Clean Air Programme (2019); Swachh Survekshan is different, as it ranks cities by cleanliness.",
    n=True)

add(GN, "'Operation Nanhe Farishte' of the Railway Protection Force (RPF) is meant to:",
    ["rescue children found alone at stations", "stop the theft of railway property", "catch people who sell tickets illegally", "save passengers who fall near trains"],
    "Why: Nanhe Farishte means 'little angels'. Under it the RPF finds runaway, lost or trafficked children on trains and at stations and hands them to child care bodies. Grew from: 2021 Q4 (Operation Sajag) and 2025 Q11 (Operation Jindagi). Family: the RPF's other operations are Operation AAHT, against human trafficking; Operation Jeewan Raksha, saving lives on the tracks; and Meri Saheli, for the safety of women passengers.")

# ---------------------------------------------------------------- (c) Modern History (13)
add(HIS, "Which medal, given to him for his humanitarian work in South Africa, did Gandhiji return to the Viceroy in August 1920?",
    ["Kaiser-i-Hind medal", "Victoria Cross", "Order of Merit", "Star of India"],
    "Why: Gandhi sent back the Kaiser-i-Hind gold medal when the Khilafat and Non-Cooperation protest began on 1 August 1920. Giving up titles was the first step of Non-Cooperation. Trap: Rabindranath Tagore gave up his knighthood, but in 1919, after Jallianwala Bagh. Grew from: 2018 Q87 (order of Gandhi's movements). Family: Non-Cooperation was approved at Calcutta in September 1920 and at Nagpur in December 1920, and was called off in February 1922 after Chauri Chaura.")

add(HIS, "In 1792 the ryotwari way of settling land revenue was first tried in the Baramahal region of Madras by:",
    ["Alexander Read", "Holt Mackenzie", "John Shore", "James Thomason"],
    "Why: Captain Alexander Read first tried it in Baramahal (the Salem area of Tamil Nadu). His assistant Thomas Munro then spread it over the Madras Presidency. In this system the government settled the tax directly with the ryot, the farmer. Traps: Holt Mackenzie planned the Mahalwari system, and John Shore worked on the Permanent Settlement. Grew from: 2025 Q88 (where Ryotwari was used). Family: Elphinstone took Ryotwari to Bombay; Cornwallis made the Permanent Settlement of 1793.")

add(HIS, "During whose time as Viceroy was Malhar Rao Gaekwad of Baroda removed from his throne, in 1875?",
    ["Lord Northbrook", "Lord Lytton", "Lord Mayo", "Lord Ripon"],
    "Why: The Gaekwad was tried for an attempt to poison the British Resident, Colonel Phayre, and was removed for misrule in 1875. Lord Northbrook was Viceroy from 1872 to 1876. The British then placed Sayajirao III on the throne. Grew from: 2018 Q86 and 2025 Q10 (which Viceroy saw the Ilbert Bill). Family: the Prince of Wales also came to India in 1875-76 under Northbrook; next came Lytton, with the Delhi Durbar of 1877 and the Vernacular Press Act of 1878.")

add(HIS, "Which of the following is not a matched pair?",
    ["Shah Shuja / Rohilkhand", "Gulab Singh / Jammu", "Duleep Singh / Punjab", "Wajid Ali Shah / Awadh"],
    "Why: Shah Shuja was a ruler of Afghanistan, not of Rohilkhand. The British put him back on the throne of Kabul in the First Afghan War (1839-42). The leader of the Rohillas was Hafiz Rahmat Khan. This is the exact question of 2021 (Q21). Family: Duleep Singh was the last Maharaja of the Punjab, which was annexed in 1849; Wajid Ali Shah lost Awadh in 1856; Gulab Singh got Kashmir by the Treaty of Amritsar (1846). The next question of that paper, Q22, was of the same kind.",
    k="not", src="2021 Q21")

add(HIS, "Which British politician told the House of Commons in July 1857 that the Revolt was a 'national revolt' and not just a military mutiny?",
    ["Benjamin Disraeli", "Lord Palmerston", "William Gladstone", "John Bright"],
    "Why: Disraeli was then a leader of the opposition. He asked, 'Is it a military mutiny, or is it a national revolt?', and blamed British policy. Trap: Palmerston was the Prime Minister in 1857. Grew from: 2018 Q29 and 2025 Q75 (the Revolt of 1857). Family of views: V. D. Savarkar called it the First War of Independence; John Lawrence and John Seeley called it a sepoy mutiny; R. C. Majumdar said it was neither first, nor national, nor a war of independence.")

add(HIS, "Arrange the following in the order in which they came, earliest first:\n1. Federal Court of India\n2. First Law Commission under Macaulay\n3. Adalats set up in the districts by Warren Hastings\n4. First Code of Criminal Procedure",
    ["3, 2, 4, 1", "2, 3, 4, 1", "3, 4, 2, 1", "3, 2, 1, 4"],
    "Why: Warren Hastings set up a Diwani Adalat (civil court) and a Faujdari Adalat (criminal court) in each district in 1772. The First Law Commission came in 1834, after the Charter Act of 1833. The first Code of Criminal Procedure was passed in 1861, a year after the Indian Penal Code. The Federal Court began in 1937 under the Act of 1935. Grew from: 2021 Q24 (courts from the lowest to the highest). Family: Supreme Court at Calcutta, 1774; Cornwallis Code, 1793; Indian High Courts Act, 1861.",
    k="order")

add(HIS, "The annexation of Sindh in 1843 was carried out by which British general?",
    ["Charles Napier", "Hugh Gough", "David Ochterlony", "Eyre Coote"],
    "Why: Sir Charles Napier defeated the Amirs of Sindh at Miani and Dabo in 1843, when Lord Ellenborough was the Governor-General. Traps: Hugh Gough led the army in the Sikh Wars, Ochterlony fought in the Nepal War, and Eyre Coote won at Wandiwash in 1760. Grew from: 2021 Q21 and Q22 (rulers and their states). Family: the Punjab was annexed in 1849 after the Second Sikh War; Satara (1848), Nagpur and Jhansi went under the Doctrine of Lapse; Awadh was taken in 1856 for misgovernment.")

add(HIS, "In 1929 the moderate leaders left the All India Trade Union Congress and formed the Indian Trade Union Federation. Who led them?",
    ["N. M. Joshi", "S. A. Dange", "M. N. Roy", "B. T. Ranadive"],
    "Why: At the Nagpur session of 1929, presided over by Jawaharlal Nehru, the AITUC voted to boycott the Royal Commission on Labour. N. M. Joshi, V. V. Giri and other moderates disagreed and walked out to form the new body. Traps: Dange, Roy and Ranadive were communists. Grew from: 2018 Q67 and 2025 Q58 (labour bodies and leaders). Family: the AITUC split again in 1931, when the Red Trade Union Congress was formed; the two main parts joined again in 1940.")

add(HIS, "Consider the following statements about sessions of the Indian National Congress:\n1. Rabindranath Tagore sang 'Vande Mataram' at the Calcutta session of 1896.\n2. 'Jana Gana Mana' was first sung at the Calcutta session of 1911.\n3. A. O. Hume presided over the first session, held in 1885." + ST,
    S3, "Why: Statements 1 and 2 are right. Both songs were first heard at sessions in Calcutta, fifteen years apart. Statement 3 is wrong: Hume, a retired British officer, started the Congress and was its General Secretary, but W. C. Bonnerjee presided at Bombay in 1885. Grew from: 2025 Q31 (Karachi session) and Q54 (Poorna Swaraj). Family: 'Vande Mataram' comes from Bankim Chandra's novel 'Anandamath'; the Calcutta session of 1906 made Swaraj the goal; Jawaharlal Nehru presided at Lahore in 1929.",
    k="stmt", a=0)

add(HIS, "Chakhi Khuntia, who took part in the Revolt of 1857 and was close to Rani Lakshmibai, was:",
    ["a priest (panda) of Puri", "a zamindar of Sambalpur", "a tribal chief of Ghumusar", "a Paika leader of Khordha"],
    "Why: Chakhi Khuntia, also called Chandan Hajuri, was a priest of Puri. He served the sepoys who came as pilgrims, and he carried the message of revolt among them. Traps: Surendra Sai fought at Sambalpur, the Kondh leader of Ghumusar was Chakra Bisoi, and the Paika leader of Khordha was Buxi Jagabandhu (1817). Grew from: 2025 Q75 (centres of the Revolt). Family: Surendra Sai surrendered in 1862 and died in Asirgarh fort in 1884.")

add(HIS, "The Anglo-Nepalese War of 1814-16, which ended with the Treaty of Sugauli, was fought when the Governor-General was:",
    ["Lord Hastings", "Lord Minto I", "Lord Amherst", "Lord Wellesley"],
    "Why: Lord Hastings (the Marquess of Hastings) was Governor-General from 1813 to 1823. Nepal gave up Garhwal and Kumaon by the Treaty of Sugauli. Trap: Lord Amherst fought the First Burmese War (1824-26). Do not mix Lord Hastings with Warren Hastings, who governed from 1772 to 1785. Grew from: 2018 Q86 and 2025 Q10 (who was in office at the time of an event). Family: Lord Hastings also crushed the Pindaris and ended the power of the Peshwa in 1818.")

add(HIS, "Which leader of the freedom struggle was respectfully called 'Mahamana'?",
    ["Madan Mohan Malaviya", "Gopal Krishna Gokhale", "Chittaranjan Das", "Rajendra Prasad"],
    "Why: Mahamana means 'great soul' or 'noble mind'. Madan Mohan Malaviya founded the Banaras Hindu University in 1916 and presided over the Congress at Lahore (1909) and Delhi (1918). He was given the Bharat Ratna in 2015. Traps: Chittaranjan Das was Deshbandhu, and Rajendra Prasad was Ajatashatru. Grew from: 2025 Q96 (Lala Lajpat Rai). Family: Punjab Kesari, Lajpat Rai; Frontier Gandhi, Khan Abdul Ghaffar Khan; Utkalmani, Gopabandhu Das; Utkal Gourav, Madhusudan Das.")

add(HIS, "The power to issue ordinances in an emergency, valid for six months, was first given to the Governor-General by the:",
    ["Indian Councils Act, 1861", "Indian Councils Act, 1892", "Charter Act, 1853", "Government of India Act, 1858"],
    "Why: The Act of 1861 let the Viceroy make ordinances without his council, for up to six months. It also gave law-making powers back to Bombay and Madras and let the Viceroy name Indians to his council. Trap: the Act of 1892 let members ask questions and discuss the budget. Grew from: 2018 Q28 and 2025 Q76 (what each Act brought). Family: today the President makes ordinances under Article 123 and the Governor under Article 213.")

# ---------------------------------------------------------------- (d) Polity (14)
add(POL, "Consider the following statements about the Election Commission of India:\n1. Article 324 gives it control of elections to Parliament, the State Legislatures and the offices of President and Vice-President.\n2. The Constitution lays down the qualifications of the Election Commissioners.\n3. The Chief Election Commissioner can be removed only like a judge of the Supreme Court." + ST,
    S3, "Why: Statements 1 and 3 are right. Statement 2 is wrong, because the Constitution is silent on qualifications. An Act of Parliament of 2023 now says that they must be, or have been, officers equal in rank to a Secretary to the Government of India. Grew from: 2025 Q34 (statements on the Election Commission). Family: the other Election Commissioners can be removed only if the Chief Election Commissioner recommends it; panchayat and municipal elections are held by the State Election Commission (Article 243K).",
    k="stmt", a=2)

add(POL, "Consider the following statements about rulings of the Supreme Court:\n1. In April 2025 it held that digital access is a part of the right to life under Article 21.\n2. In the M. K. Ranjitsinh case (2024) it recognised a right to be free from the bad effects of climate change.\n3. In the Vanashakti case (July 2026) it allowed every project to get green clearance after starting work." + ST,
    S3, "Why: Statements 1 and 2 are right. The digital access case was brought by acid attack survivors who could not complete online KYC checks. The Ranjitsinh case, about the Great Indian Bustard, used Articles 14 and 21. Statement 3 is wrong: the Vanashakti ruling struck down, for the future, the 2021 order that let projects get clearance after starting work with no cut-off date. Grew from: 2025 Q6 (maternity leave) and 2018 Q16 (privacy). Family: privacy, Puttaswamy (2017); livelihood, Olga Tellis (1985); speedy trial, Hussainara Khatoon (1979).",
    k="stmt", a=0, n=True)

add(POL, "The provisions on freedom of trade, commerce and intercourse within the country (Part XIII) were borrowed from the Constitution of:",
    ["Australia", "Canada", "South Africa", "Ireland"],
    "Why: Articles 301 to 307 keep trade free across all the States, and the idea came from Australia. The Concurrent List and the joint sitting of the two Houses came from Australia too. Traps: Canada gave the federation with a strong Centre, South Africa the amendment procedure and Ireland the Directive Principles. Grew from: 2021 Q31 (single citizenship) and 2025 Q17 (nomination to the Rajya Sabha). Family: Fundamental Rights and judicial review, USA; parliamentary system and rule of law, UK; procedure established by law, Japan.")

add(POL, "Consider the following statements about the Public Service Commissions:\n1. The advice of the UPSC is binding on the Government.\n2. The Chairman of the UPSC cannot take any other government job after leaving office.\n3. The Chairman of a State Public Service Commission can become the Chairman of the UPSC." + ST,
    S3, "Why: Statements 2 and 3 are right, and both come from Article 319. Statement 1 is wrong, because the advice of the UPSC is only advice. The government must, however, tell Parliament why it did not accept the advice. Grew from: 2021 Q38 and 2025 Q56 (Public Service Commissions). Family: Articles 315 to 323; a member serves six years or till 65 in the UPSC and 62 in a State commission; a Joint Commission for two or more States is made by an Act of Parliament.",
    k="stmt", a=1)

add(POL, "In which case of 1995 did the Supreme Court again say that the Preamble is an integral part of the Constitution?",
    ["Union Government v. LIC of India", "S. R. Bommai v. Union of India", "Golaknath v. State of Punjab", "Minerva Mills v. Union of India"],
    "Why: In the LIC of India case (1995) the Court repeated what it had said in Kesavananda Bharati (1973). Traps: Bommai (1994) was about President's Rule and called secularism a basic feature; Golaknath was in 1967 and Minerva Mills in 1980. Grew from: 2018 Q34, 2025 Q32 and Q35 (the Preamble). Family: in the Berubari case (1960) the Court had said the Preamble is not a part of the Constitution; it has been amended once, by the 42nd Amendment in 1976.")

add(POL, "Consider the following statements about the State Legislative Council:\n1. Its members take part in the election of Rajya Sabha members from the State.\n2. A Money Bill cannot be introduced in it.\n3. It can delay an ordinary Bill by at most four months." + ST,
    S3, "Why: Statements 2 and 3 are right. The Council can hold a Bill for three months the first time and one month the second time, and then the Assembly's will prevails. Statement 1 is wrong: only the elected members of the Legislative Assembly elect the Rajya Sabha members. Grew from: 2021 Q35 and 2025 Q33 (the Legislative Council). Family: members of the Council also have no vote in the election of the President; there is no joint sitting in a State; the minimum age for the Council is 30.",
    k="stmt", a=1)

add(POL, "The 100th Amendment of the Constitution (2015) was passed to give effect to:",
    ["the Land Boundary Agreement with Bangladesh", "the Goods and Services Tax", "the National Judicial Appointments Commission", "the 10% quota for weaker economic sections"],
    "Why: India and Bangladesh exchanged their enclaves, which were small pieces of one country lying inside the other. The amendment changed the First Schedule for Assam, West Bengal, Meghalaya and Tripura. Traps: the NJAC was the 99th Amendment, GST the 101st and the 10% quota the 103rd. Grew from: 2021 Q37 (the 99th Amendment) and 2025 Q91 (the 91st). Family: 102nd, National Commission for Backward Classes; 104th, end of the Anglo-Indian seats; 106th, one-third seats for women.")

add(POL, "The 16th Finance Commission added a new basis for dividing the tax share among the States. What is it?",
    ["Contribution to the GDP", "Forest cover", "Population of 2011", "Income distance"],
    "Why: The Commission, chaired by Arvind Panagariya, gave a weight of 10% to a State's contribution to the country's GDP. This helps the richer States. The other three were already in use under the 15th Commission. Odisha's share came down from 4.53% to 4.42%. Grew from: 2021 Q43 (members of the Finance Commission). Family: the Commission is set up by the President every five years under Article 280 and has a chairman and four members; the share of all States stays at 41%.")

add(POL, "Which State lost its Legislative Council in 2019, when it was turned into Union Territories?",
    ["Jammu and Kashmir", "Andhra Pradesh", "Tamil Nadu", "West Bengal"],
    "Why: The Jammu and Kashmir Reorganisation Act, 2019 made two Union Territories, Jammu and Kashmir with an Assembly and Ladakh without one, and ended the Council. Traps: Tamil Nadu lost its Council in 1986 and West Bengal in 1969. Andhra Pradesh got its Council back in 2007 and still has it. Grew from: 2021 Q35 (who can abolish a Council) and 2025 Q33. Family: six States have a Council: Andhra Pradesh, Bihar, Karnataka, Maharashtra, Telangana and Uttar Pradesh.")

add(POL, "Under which Article can Parliament make a law on a State List subject if two or more States pass resolutions asking for it?",
    ["Article 252", "Article 249", "Article 250", "Article 253"],
    "Why: Article 252 works by the consent of the States. The law applies only to the States that asked for it and to those that adopt it later. The Wild Life (Protection) Act, 1972 was made in this way. Traps: Article 249 needs a Rajya Sabha resolution, Article 250 works during a National Emergency, and Article 253 is for carrying out treaties. Grew from: 2018 Q39 and 2021 Q50 (the three lists). Family: Article 248, the residuary powers are with Parliament.")

add(POL, "The PESA Act of 1996 extended the Panchayat system, with some changes, to the:",
    ["Fifth Schedule Areas", "Sixth Schedule Areas", "Union Territories", "cantonment areas"],
    "Why: PESA is the Panchayats (Extension to the Scheduled Areas) Act. Part IX of the Constitution did not cover the tribal areas of the Fifth Schedule, so this Act took it there and gave the Gram Sabha a strong voice. Trap: the Sixth Schedule covers tribal areas of Assam, Meghalaya, Tripura and Mizoram, which have their own district councils. Grew from: 2018 Q40 (the amendment for Municipalities). Family: the Bhuria Committee suggested PESA; Odisha has Fifth Schedule areas such as Mayurbhanj, Sundargarh and Koraput.")

add(POL, "The right of an arrested person to be brought before a magistrate within 24 hours is given by:",
    ["Article 22", "Article 20", "Article 21", "Article 23"],
    "Why: Article 22 protects people against wrong arrest. The person must be told the reason, may meet a lawyer, and must be brought before the nearest magistrate within 24 hours, not counting travel time. Traps: Article 20 protects people accused of crimes (no double punishment), and Article 23 bans human trafficking and forced labour. Grew from: 2021 Q33 (Article 21A) and 2025 Q82 (right to religion). Family: Article 22 also allows preventive detention, for up to three months without an Advisory Board.")

add(POL, "Consider the following statements:\n1. In the Vishaka case (1997) the Supreme Court laid down rules against sexual harassment of women at work.\n2. In the Unni Krishnan case (1993) it held that education up to the age of 14 is a part of the right to life." + ST,
    S12, "Why: Both are right. The Vishaka rules used Articles 14, 19 and 21, and they were the law until Parliament passed the Act of 2013 on sexual harassment at the workplace. The Unni Krishnan ruling led to Article 21A, added by the 86th Amendment in 2002. Grew from: 2018 Q16 (privacy) and 2025 Q6 (maternity leave). Family: Maneka Gandhi (1978), the procedure must be fair; M. C. Mehta cases, a clean environment; D. K. Basu (1997), rules for arrest. Article 21 cannot be suspended even in an Emergency.",
    k="stmt", a=2)

add(POL, "If the President of India wants to resign, the letter of resignation is addressed to the:",
    ["Vice-President", "Chief Justice of India", "Speaker of the Lok Sabha", "Prime Minister"],
    "Why: Article 56 says the President resigns by writing to the Vice-President, who must at once tell the Speaker of the Lok Sabha. Trap: the Chief Justice of India gives the President the oath of office (Article 60) but does not receive the resignation. Grew from: 2018 Q66 and 2021 Q36 (the President). Family: the Vice-President resigns to the President; the Speaker resigns to the Deputy Speaker; a Governor and a Supreme Court judge resign to the President.")

# ---------------------------------------------------------------- (e) World Geography (9)
add(WG, "The troposphere, the lowest layer of the atmosphere, is thickest over the:",
    ["Equator", "Poles", "Tropic of Cancer", "Arctic Circle"],
    "Why: The troposphere reaches about 18 km over the Equator and only about 8 km over the Poles. Strong heating at the Equator makes the air rise and pushes the top of the layer up. Grew from: 2018 Q41 and 2025 Q85 (what the atmosphere is made of). Family: the top of the troposphere is called the tropopause; nearly all clouds and weather lie below it; the stratosphere above it holds the ozone layer and goes up to about 50 km.")

add(WG, "Consider the following statements:\n1. The Sargasso Sea lies in the Pacific Ocean.\n2. The Mid-Atlantic Ridge runs along the line where plates move apart." + ST,
    S12, "Why: Statement 2 is right. Hot rock rises where the plates part, and this builds the long ridge under the Atlantic. Statement 1 is wrong: the Sargasso Sea lies in the North Atlantic. It has no coast, because ocean currents form its edges, and it is named after the sargassum seaweed. Grew from: 2018 Q83 (the sea with no coastline) and 2018 Q80 (Ninety East Ridge). Family: the Ninety East Ridge is in the Indian Ocean; the deepest point of all is the Challenger Deep in the Mariana Trench.",
    k="stmt", a=1)

add(WG, "The Hayli Gubbi volcano, whose ash cloud reached north India in November 2025, is in which country?",
    ["Ethiopia", "Kenya", "Indonesia", "Yemen"],
    "Why: Hayli Gubbi is in the Afar region of Ethiopia, where the East African Rift is slowly pulling Africa apart. It erupted on 23 November 2025, the first eruption ever recorded there, and the ash crossed the Arabian Sea and troubled flights in Delhi. Grew from: 2025 Q43 (Mount Lewotobi Laki-Laki in Indonesia). Family: Erta Ale, Ethiopia; Nyiragongo, DR Congo; Kilimanjaro, Tanzania; Dukono and Semeru, Indonesia; Etna and Stromboli, Italy.")

add(WG, "Which river crosses the equator twice?",
    ["Congo", "Amazon", "Nile", "Niger"],
    "Why: The Congo makes a great bend in Central Africa. It crosses the Equator going north and crosses it again going south-west before it reaches the Atlantic Ocean. This is the exact question of 2025 (Q80). Family: the Limpopo crosses the Tropic of Capricorn twice, and the Mahi in India crosses the Tropic of Cancer twice; the Congo is the deepest river in the world; the Mississippi has a bird-foot delta (2021 Q66).",
    src="2025 Q80")

add(WG, "Match List I (Köppen's symbol) with List II (climate):\nList I:\na. Am\nb. Aw\nc. Cs\nd. EF\nList II:\n1. Mediterranean (dry summer)\n2. Tropical monsoon\n3. Ice cap\n4. Tropical savanna (dry winter)",
    [M(2, 4, 1, 3), M(4, 2, 1, 3), M(2, 4, 3, 1), M(2, 1, 4, 3)],
    "Why: The first letter gives the main group: A is tropical, C is warm temperate and E is polar. The second letter gives the detail: m is monsoon, w is dry winter, s is dry summer and F is frost all the year. Trap: Am and Aw are easy to mix up. Grew from: 2021 Q69 (match Köppen's symbols). Family: Af, rainforest; BWh, hot desert; BSh, hot steppe; ET, tundra. In India, Am is found on the west coast south of Goa and Aw over most of the plateau.",
    k="match")

add(WG, "Which earthquake waves cannot pass through the liquid outer core of the Earth?",
    ["S-waves", "P-waves", "Both P-waves and S-waves", "Neither P-waves nor S-waves"],
    "Why: S-waves (secondary waves) move only through solids. They stop at the outer core, and this told scientists that the outer core is liquid. P-waves (primary waves) pass through solids, liquids and gases, but they bend at the core. Grew from: 2018 Q43 (the incorrect statement on earthquakes). Family: P-waves are the fastest and arrive first; surface waves arrive last and do the most damage; the focus is the point inside the Earth, and the epicentre is right above it.")

add(WG, "Consider the following statements:\n1. In a La Niña year the trade winds over the Pacific are stronger than usual.\n2. The Southern Oscillation is measured by comparing the air pressure at Tahiti and Darwin.\n3. The name El Niño was first used by the fishermen of Peru and Ecuador." + ST,
    S3, "Why: All three are right. Strong trade winds in a La Niña year push warm water west and bring cold water up near Peru. The index compares Tahiti, in the middle of the Pacific, with Darwin in Australia. Fishermen used the name El Niño, 'the boy child', because the warm water came around Christmas. Grew from: 2025 Q39 (the Indian Ocean Dipole). Family: El Niño often weakens the Indian monsoon; a positive Indian Ocean Dipole helps it.",
    k="stmt", a=3)

add(WG, "Match List I (local wind) with List II (where it blows):\nList I:\na. Chinook\nb. Foehn\nc. Sirocco\nd. Harmattan\nList II:\n1. The Alps\n2. From the Sahara to the Mediterranean\n3. West Africa\n4. The Rocky Mountains",
    [M(4, 1, 2, 3), M(1, 4, 2, 3), M(4, 1, 3, 2), M(4, 2, 1, 3)],
    "Why: The Chinook (the 'snow eater') and the Foehn are the same kind of wind, warm and dry, coming down a mountain. One blows in the Rockies and the other in the Alps. The Sirocco is hot and dusty and goes north over the sea to Italy. The Harmattan is dry and blows over West Africa, where it is called 'the doctor'. Grew from: 2025 Q85 (match on the atmosphere). Family: Mistral, cold, the Rhône valley of France; Bora, cold, the Adriatic; Loo, hot, north India.",
    k="match")

add(WG, "The word 'tsunami', used for the giant waves caused by an earthquake under the sea, comes from which language?",
    ["Japanese", "Indonesian", "Spanish", "Hawaiian"],
    "Why: In Japanese 'tsu' means harbour and 'nami' means wave. Japan lies on the Pacific Ring of Fire and has seen many such waves, the last great one in 2011. Grew from: 2018 Q43 and 2021 Q65 (earthquakes and volcanoes). Family: the tsunami of 26 December 2004 began off Sumatra; India's warning centre is at INCOIS, Hyderabad; World Tsunami Awareness Day is 5 November. 'Lahar', a mud flow from a volcano, is an Indonesian word.")

# ---------------------------------------------------------------- (f) India Geography (5)
add(IG, "The coast of Tamil Nadu gets most of its rain from the:",
    ["north-east monsoon", "south-west monsoon", "western disturbances", "mango showers"],
    "Why: From October to December the returning winds cross the Bay of Bengal, pick up moisture and bring rain to the Coromandel Coast. In the summer monsoon this coast stays rather dry, because it lies in the rain shadow of the Western Ghats and runs parallel to the Bay winds. Grew from: 2021 Q79 (the monsoon). Family: western disturbances bring winter rain to the north-west; Mawsynram in Meghalaya is the wettest place; mango showers fall in Kerala and Karnataka before the monsoon.")

add(IG, "The Eight Degree Channel separates Minicoy island of Lakshadweep from:",
    ["the Maldives", "Sri Lanka", "the Nicobar Islands", "Amindivi Islands"],
    "Why: The channel is named after the latitude of 8° North. It lies between Minicoy, the southernmost island of Lakshadweep, and the Maldives. Trap: the Nine Degree Channel separates Minicoy from the rest of Lakshadweep. Grew from: 2018 Q46 and Q72 (India's coast). Family: the Ten Degree Channel lies between the Andaman and the Nicobar Islands; the Palk Strait between Tamil Nadu and Sri Lanka; Indira Point on Great Nicobar is the southernmost point of India.")

add(IG, "Match List I (State) with List II (countries that it touches):\nList I:\na. Tripura\nb. Sikkim\nc. Arunachal Pradesh\nd. Mizoram\nList II:\n1. Myanmar and Bangladesh\n2. Bangladesh only\n3. Nepal, China and Bhutan\n4. Bhutan, China and Myanmar",
    [M(2, 3, 4, 1), M(1, 3, 4, 2), M(2, 4, 3, 1), M(2, 3, 1, 4)],
    "Why: Tripura is surrounded by Bangladesh on three sides. Sikkim has Nepal on the west, China on the north and Bhutan on the east. Arunachal Pradesh has Bhutan, China and Myanmar. Mizoram lies between Bangladesh and Myanmar. Trap: Tripura looks near Myanmar but does not touch it. Grew from: 2025 Q67 (match States and boundaries). Family: West Bengal touches Nepal, Bhutan and Bangladesh; Assam touches Bhutan and Bangladesh; Nagaland and Manipur touch only Myanmar.",
    k="match")

add(IG, "Consider the following statements about India's land borders:\n1. Uttar Pradesh shares a border with China.\n2. India's longest land border is with Bangladesh.\n3. Gujarat, Rajasthan and Punjab share a border with Pakistan." + ST,
    S3, "Why: Statements 2 and 3 are right. The border with Bangladesh is about 4,096 km long. Statement 1 is wrong: Uttar Pradesh touches only Nepal. The States that touch China are Himachal Pradesh, Uttarakhand, Sikkim and Arunachal Pradesh, along with the Union Territory of Ladakh. Grew from: 2025 Q67 (States on the international boundaries). Family: the shortest land border is with Afghanistan, about 106 km; five States touch Bangladesh: West Bengal, Assam, Meghalaya, Tripura and Mizoram.",
    k="stmt", a=1)

add(IG, "The Tel, which flows through Kalahandi, Balangir and Boudh, is a tributary of which river?",
    ["Mahanadi", "Godavari", "Brahmani", "Vamsadhara"],
    "Why: The Tel joins the Mahanadi from the right near Sonepur (Subarnapur). It is the largest right-bank tributary of the Mahanadi in Odisha. Trap: the Indravati also starts in Kalahandi, but it goes to the Godavari. Grew from: 2021 Q72 (rivers of the Maikal range). Family: the Ib joins the Mahanadi from the left, and the Ong from the right; the Mahanadi rises near Sihawa in Chhattisgarh; the Sankh and the Koel make the Brahmani.")

# ---------------------------------------------------------------- (f) Odisha (4)
add(OD, "Which one of the following pairs (waterfall – district of Odisha) is NOT correctly matched?",
    ["Badaghagara – Ganjam", "Duduma – Koraput", "Khandadhar – Sundargarh", "Pradhanpat – Deogarh"],
    "Why: Badaghagara and Sanaghagara are in Keonjhar district, on the northern plateau. Duduma is on the Machkund river in Koraput, Khandadhar is near Bonai in Sundargarh, and Pradhanpat is beside Deogarh town. Waterfalls come where rivers drop from the plateaus and hills. Grew from: 2025 Q60 (hills from north to south) and 2021 Q77 (uplands and river basins). Family: Barehipani and Joranda are in Similipal, Mayurbhanj; Harishankar is in Balangir; Deomali in Koraput is the highest peak.",
    k="not")

add(OD, "Much of the upland soil of Odisha is acidic. What do farmers add to correct this?",
    ["Lime", "Gypsum", "Urea", "Common salt"],
    "Why: Heavy rain washes calcium and other bases out of red and laterite soils, so they turn acidic. Lime puts the calcium back and lowers the acidity. Trap: gypsum is used for alkaline (sodic) soils. Grew from: 2021 Q78 (Ranga Mati and Rugidia soils). Family: pH 7 is neutral, and a lower number means acidic; red soil covers the largest area of Odisha; saline soils lie along the coast; alluvial soil is found in the deltas.")

add(OD, "Chilika Lake spreads over which three districts of Odisha?",
    ["Puri, Khordha and Ganjam", "Puri, Cuttack and Khordha", "Ganjam, Gajapati and Khordha", "Puri, Jagatsinghpur and Ganjam"],
    "Why: Most of the lake lies in Puri district, and the rest lies in Khordha and Ganjam. The Daya and the Bhargavi, two branches of the Mahanadi system, bring fresh water from the north, and sea water comes in from the Bay of Bengal. Grew from: 2018 Q45 (why Chilika is called a lagoon). Family: Chilika became one of India's first two Ramsar sites in 1981, with Keoladeo; Nalabana island is its bird sanctuary; the Irrawaddy dolphin is best seen at Satapada.")

add(OD, "The reddish stone blocks called 'mankada pathara', used for building houses around Khordha and Bhubaneswar, are cut from:",
    ["laterite", "black soil", "alluvium", "limestone"],
    "Why: Laterite is soft when it is dug and becomes hard in the air, so it can be cut like bricks. The Latin word 'later' means brick. It forms where heavy rain washes the soil and leaves iron and aluminium behind. Grew from: 2021 Q78 (local names of Odisha's soils). Family: laterite is poor for crops but good for cashew; black soil cracks when dry and suits cotton; alluvial soil is best for paddy.")

# ---------------------------------------------------------------- (g) Governance (5)
add(GOV, "The Royal Commission on Superior Civil Service in India is popularly known as",
    ["Lee Commission", "Islington Commission", "British Commission", "Civil Service Commission"],
    "Why: Lord Lee of Fareham headed the Royal Commission on the Superior Civil Services in India, which reported in 1924. It asked for a Public Service Commission, and this was set up on 1 October 1926. This is the exact question of 2025 (Q95). Family: the Aitchison Commission (1886) divided the services into Imperial, Provincial and Subordinate; the Islington Commission (1912) asked for exams in India too; the first chairman of the Public Service Commission was Sir Ross Barker.",
    src="2025 Q95")

add(GOV, "Where was the 29th National Conference on e-Governance held in July 2026?",
    ["Jaipur", "Visakhapatnam", "Bhubaneswar", "Indore"],
    "Why: The conference was held at the Rajasthan International Centre, Jaipur, on 1 and 2 July 2026. Its theme was 'Viksit Bharat 2047: AI-Enabled, Data-Driven and Secure Digital Governance'. Trap: the 28th conference (September 2025) was at Visakhapatnam. Grew from: 2018 Q50 (the theme of the 21st conference). Family: it is held every year by the Department of Administrative Reforms and Public Grievances (DARPG) with the IT Ministry and the host State, and the National e-Governance Awards are given there.",
    n=True)

add(GOV, "Vigilance Awareness Week is kept every year in the week of the birthday of:",
    ["Sardar Vallabhbhai Patel", "Lal Bahadur Shastri", "K. Santhanam", "Jayaprakash Narayan"],
    "Why: The Central Vigilance Commission (CVC) keeps the week around 31 October, the birthday of Sardar Patel. People take a pledge of honesty. Trap: K. Santhanam headed the committee that led to the CVC. Grew from: 2021 Q42 and 2025 Q47 (the Santhanam Committee). Family: the CVC was set up in 1964 and got legal status by an Act of 2003; 31 October is also National Unity Day; International Anti-Corruption Day is 9 December.")

add(GOV, "The report of Paul Appleby on public administration in India (1953) led to the setting up of the:",
    ["Indian Institute of Public Administration", "Central Vigilance Commission", "Union Public Service Commission", "Department of Personnel and Training"],
    "Why: Appleby was an American expert called by the Government of India. On his advice the Indian Institute of Public Administration (IIPA) was set up at New Delhi in 1954. He also asked for an Organisation and Methods (O&M) division. Trap: the CVC came from the Santhanam Committee. Grew from: 2021 Q46 and 2025 Q41 (committees on civil services). Family: A. D. Gorwala reported on public administration in 1951; the First Administrative Reforms Commission was set up in 1966 and the second in 2005.")

add(GOV, "Consider the following statements:\n1. Madhya Pradesh was the first State to pass a law that guarantees public services within a fixed time.\n2. The word 'Sevottam' joins the Hindi words for service and excellence." + ST,
    S12, "Why: Both are right. The Madhya Pradesh law of 2010 fines an officer who delays a service without a good reason, and many States copied it. Odisha passed its Right to Public Services Act in 2012. 'Sevottam' is made of 'seva' and 'uttam'. Grew from: 2025 Q1 (Sevottam). Family: Sevottam has three parts: the Citizen's Charter, the handling of grievances, and the ability to deliver services; CPGRAMS is the online site for grievances.",
    k="stmt", a=2)

# ---------------------------------------------------------------- (g) Economy (7)
add(ECO, "Which of the following is NOT a way in which the Government of India finances its fiscal deficit?",
    ["Collecting more income tax", "Selling government bonds in the market", "Using the National Small Savings Fund", "Taking loans from foreign lenders"],
    "Why: The fiscal deficit is the gap left after all receipts other than borrowings, taxes included, are counted. So it is filled by borrowing, not by tax. Selling bonds to banks and others is the largest source. Grew from: 2025 Q65 (which is not a part of the fiscal deficit). Family: revenue deficit is revenue expenditure minus revenue receipts; primary deficit is the fiscal deficit minus interest payments; since the FRBM Act (2003) the RBI does not normally buy new bonds directly from the government.",
    k="not")

add(ECO, "In national accounts, which of the following is called the 'National Income' of a country?",
    ["Net National Product at factor cost", "Gross Domestic Product at market prices", "Gross National Product at market prices", "Net Domestic Product at factor cost"],
    "Why: National Income is Net National Product (NNP) at factor cost. 'Net' means that the wear and tear of machines is taken away. 'National' means that income from abroad is counted. 'Factor cost' means that indirect taxes are taken out and subsidies are added. Grew from: 2018 Q52 and 2025 Q21 (GDP). Family: GNP = GDP + net income from abroad; NNP = GNP − depreciation; per capita income = national income divided by the population.")

add(ECO, "A Payments Bank in India is NOT allowed to:",
    ["give loans", "accept savings deposits", "issue debit cards", "offer mobile banking"],
    "Why: Payments Banks were started on the advice of the Nachiket Mor Committee to take simple banking to more people. They can take deposits up to Rs 2 lakh per customer and send money, but they cannot lend or issue credit cards. Grew from: 2018 Q92 (the limit of RTGS). Family: Airtel Payments Bank was the first (2017) and India Post Payments Bank began in 2018; Small Finance Banks can lend; RTGS has a minimum of Rs 2 lakh and no upper limit set by the RBI.")

add(ECO, "Consider the following statements about NITI Aayog:\n1. It decides the Plan grants given to the States.\n2. Its Vice-Chairperson is appointed by the Prime Minister.\n3. It guides the Aspirational Districts Programme." + ST,
    S3, "Why: Statements 2 and 3 are right. The Aspirational Districts Programme was started in January 2018 for 112 backward districts. Statement 1 is wrong: the old Planning Commission had a say in Plan grants, but NITI Aayog is only a think tank, and it has no money to give. Grew from: 2025 Q52 (statements on NITI Aayog). Family: the Prime Minister is the Chairperson; NITI stands for National Institution for Transforming India; it took over from the Planning Commission on 1 January 2015.",
    k="stmt", a=1)

add(ECO, "The punishment for a cheque that bounces for lack of money in the account is laid down in the:",
    ["Negotiable Instruments Act, 1881", "Indian Contract Act, 1872", "Sale of Goods Act, 1930", "Banking Regulation Act, 1949"],
    "Why: Section 138 of the Negotiable Instruments Act makes a bounced cheque an offence, with up to two years in jail, a fine up to twice the amount, or both. A negotiable instrument is a paper that can pass from hand to hand as payment, such as a cheque, a bill of exchange or a promissory note. Grew from: 2018 Q94 (the mercantile law of India). Family: the Contract Act (1872) covers agreements; the Sale of Goods Act (1930) was earlier a part of it.")

add(ECO, "Who made the first estimate of the national income of India, for the year 1867-68?",
    ["Dadabhai Naoroji", "V. K. R. V. Rao", "P. C. Mahalanobis", "William Digby"],
    "Why: Dadabhai Naoroji put the income of an Indian at only about Rs 20 a year, and used this to show how poor British rule had made the people. Trap: V. K. R. V. Rao made the first scientific estimate, for 1931-32. Mahalanobis headed the National Income Committee of 1949. Grew from: 2018 Q52 and 2025 Q21 (GDP). Family: today GDP is released by the National Statistical Office (NSO), and the base year is 2022-23.")

add(ECO, "The Task Force of 1979 (Y. K. Alagh) fixed India's poverty line by the calories a person needs each day. How much was this for rural areas?",
    ["2,400 calories", "2,100 calories", "1,800 calories", "2,800 calories"],
    "Why: The need was put at 2,400 calories a day in villages and 2,100 in towns, because people in villages do heavier physical work. Trap: 2,100 is the number for towns. Grew from: 2021 Q48 and 2025 Q63 (measuring poverty). Family: the Lakdawala group (1993) used State-wise price indices; Tendulkar (2009) moved away from calories and counted health and education too; Rangarajan (2014) put the line at Rs 32 a day in villages and Rs 47 in towns.")

# ---------------------------------------------------------------- (h) Defence (10)
add(DEF, "Which one of the following pairs (old name – new name) is NOT correctly matched?",
    ["Havelock Island – Shaheed Dweep", "Fort William – Vijay Durg", "Ross Island – Netaji Subhas Chandra Bose Dweep", "Kitchener House – Manekshaw House"],
    "Why: Havelock Island became Swaraj Dweep, and Neil Island became Shaheed Dweep. These three islands were renamed in December 2018, 75 years after Netaji raised the flag at Port Blair. Fort William and Kitchener House in Kolkata got their new names when the Army dropped colonial names. Grew from: 2025 Q14 (historical structures and their new names). Family: St George's Gate became Shivaji Gate; Port Blair became Sri Vijaya Puram in 2024; Rajpath became Kartavya Path in 2022.",
    k="not", n=True)

add(DEF, "In January 2026 India sent its first export consignment of guided Pinaka rockets. Which country bought them?",
    ["Armenia", "Philippines", "Vietnam", "Egypt"],
    "Why: Rajnath Singh flagged off the guided Pinaka rockets for Armenia from Nagpur on 18 January 2026. Pinaka is a multi-barrel rocket launcher made by DRDO and named after Lord Shiva's bow. Trap: the Philippines was the first buyer of the BrahMos missile. Grew from: 2018 Q57 and 2021 Q87 (which country a weapon came from). Family: Armenia has also bought the Akash missile and the ATAGS gun from India; its capital is Yerevan.",
    n=True)

add(DEF, "A Flying Officer of the Indian Air Force is equal in rank to which officer of the Army?",
    ["Lieutenant", "Captain", "Major", "Subedar"],
    "Why: Flying Officer, Lieutenant (Army) and Sub Lieutenant (Navy) are equal, and they are the first ranks an officer gets. Traps: a Captain of the Army equals a Flight Lieutenant, and a Major equals a Squadron Leader. A Subedar is a junior commissioned officer. Grew from: 2021 Q90 (Squadron Leader and Major). Family: Lieutenant Colonel = Wing Commander = Commander; Colonel = Group Captain = Captain of the Navy. So a 'Captain' of the Navy is three ranks above a Captain of the Army.")

add(DEF, "Who was awarded the Ashoka Chakra on the eve of Republic Day 2026?",
    ["Group Captain Shubhanshu Shukla", "Group Captain Prasanth Balakrishnan Nair", "Wing Commander Vyomika Singh", "Colonel Sofiya Qureshi"],
    "Why: The Ashoka Chakra, the highest gallantry award in peacetime, went to Shubhanshu Shukla of the Air Force, who flew to the International Space Station in 2025. Trap: Prasanth Nair was his backup for that flight. Vyomika Singh and Sofiya Qureshi spoke to the press during Operation Sindoor. Grew from: 2021 Q86 (the only Air Force officer with the Param Vir Chakra). Family: peacetime order: Ashoka Chakra, Kirti Chakra, Shaurya Chakra; wartime order: Param Vir, Maha Vir, Vir Chakra.",
    n=True)

add(DEF, "Which one of the following pairs (multinational military exercise – country that leads it) is NOT correctly matched?",
    ["Orion – Germany", "Valiant Shield – United States", "Kakadu – Australia", "Desert Flag – United Arab Emirates"],
    "Why: Orion is a large exercise of France, and the Indian Air Force flew its Rafales in it in 2023. The other pairs are right. Valiant Shield was held again in the western Pacific in June 2026, and Kakadu is a naval exercise of Australia. Grew from: 2025 Q7 (countries in Sea Dragon). Family: RIMPAC and Red Flag, USA; Pitch Black, the air exercise of Australia; Tarang Shakti (air) and MILAN (navy), India; Cobra Gold, Thailand with the USA.",
    k="not", n=True)

add(DEF, "General Dhiraj Seth became the 31st Chief of the Army Staff on 30 June 2026. Which post did he hold just before that?",
    ["Vice Chief of the Army Staff", "Head of the Northern Command", "Director General of Military Operations", "Chief of Integrated Defence Staff"],
    "Why: He was the Vice Chief, the second-highest post in the Army, and before that he headed the Southern Command at Pune. He took over from General Upendra Dwivedi. Lieutenant General Sandeep Jain then became the Vice Chief. Grew from: 2021 Q82 (the present Chief of Air Staff). Family: the other chiefs of 2026 are General N. S. Raja Subramani (Chief of Defence Staff), Admiral Krishna Swaminathan (Navy) and Air Chief Marshal Ashutosh Dixit (Air Force).",
    n=True)

add(DEF, "Consider the following statements:\n1. A ramjet engine can start by itself from rest, without a booster.\n2. A speed of more than Mach 5 is called hypersonic.\n3. DRDO's High-Altitude Platform, flown in October 2026, is an airship that floats in the stratosphere." + ST,
    S3, "Why: Statements 2 and 3 are right. DRDO's airship rose to about 21 km over Sheopur in Madhya Pradesh and is meant to watch and listen like a low-cost satellite. Statement 1 is wrong: a ramjet squeezes air by its own forward speed, so a booster must first push it fast. Grew from: 2025 Q51 (the scramjet engine). Family: Mach 1 is the speed of sound; supersonic is above Mach 1; BrahMos, at about Mach 2.8, is supersonic; in a scramjet the air stays supersonic while the fuel burns.",
    k="stmt", a=1, n=True)

add(DEF, "The HQ-9, a long-range air-defence missile system also used by Pakistan, was made by which country?",
    ["China", "Russia", "Türkiye", "North Korea"],
    "Why: The HQ-9 is a Chinese surface-to-air system, and its name means 'Red Banner'. It was in the news in May 2025, when India struck air-defence sites in Pakistan during Operation Sindoor. Trap: the S-400, which India uses, is from Russia. Grew from: 2025 Q9 (Golden Dome) and 2021 Q87 (S-400). Family: Golden Dome, Patriot and THAAD, USA; Iron Dome, Arrow and David's Sling, Israel; Steel Dome, Türkiye; Sudarshan Chakra, India.")

add(DEF, "The 11th edition of Garuda Shakti, the India–Indonesia special forces exercise, was held in 2026 at Banyuwangi. On which island is Banyuwangi?",
    ["Java", "Sumatra", "Bali", "Borneo"],
    "Why: Banyuwangi is at the eastern end of Java, just across a narrow strait from Bali. The exercise ran from 27 October to 5 November 2026. Indonesia's old capital, Jakarta, is also on Java. Trap: do not mix up Garuda Shakti with Garuda, the air exercise with France. Grew from: 2025 Q55 and Q90 and 2021 Q20 (the partner in an army exercise). Family: the India–Indonesia naval exercise is Samudra Shakti; army exercises with neighbours of Indonesia are Harimau Shakti (Malaysia) and Maitree (Thailand).",
    n=True)

add(DEF, "The 16th Combined Commanders' Conference, opened by the Prime Minister in September 2025, was held at:",
    ["Kolkata", "Bhopal", "Lucknow", "Kevadia"],
    "Why: It was held from 15 to 17 September 2025 at Vijay Durg (the old Fort William) in Kolkata, the headquarters of the Eastern Command. The theme was 'Year of Reforms – Transformation for the Future'. It was the first such meeting after Operation Sindoor. Trap: Bhopal hosted it in 2023 and Kevadia in 2021. Grew from: 2018 Q3 (the Air Force Commanders' Conference). Family: this is the top meeting of the leaders of all three services; the Eastern Command looks after the border in the north-east.",
    n=True)

# ---------------------------------------------------------------- (i) Science & Tech (3)
add(SCI, "EOS-05, launched by ISRO's GSLV-F17 in September 2026, is India's first imaging satellite meant to work from which orbit?",
    ["Geosynchronous orbit", "Sun-synchronous polar orbit", "Low Earth orbit", "Halo orbit around L1"],
    "Why: From about 36,000 km up, a satellite goes round the Earth in the same time as the Earth spins, so EOS-05 can watch India almost all the time. Trap: most earth observation satellites use a Sun-synchronous polar orbit, as EOS-09 was meant to. Aditya-L1 is in a halo orbit. Grew from: 2025 Q48 (the orbit of EOS-09). Family: EOS-05 took the place of EOS-03 (GISAT-1), which was lost in 2021; GSLV-F18 launched the navigation satellite NVS-03 in October 2026.",
    n=True)

add(SCI, "Leptospirosis, a disease that often breaks out after floods, mostly reaches people through:",
    ["water dirtied by the urine of rats", "the bite of the Aedes mosquito", "the cough of a sick person", "food kept in rusted tins for long"],
    "Why: The Leptospira bacteria leave the body of an infected rat, dog or cow in its urine. They mix with flood water and enter a person through cuts in the skin or through the eyes and mouth. So people who wade in flood water or work in paddy fields are at risk. Traps: Aedes spreads dengue and chikungunya, and coughing spreads tuberculosis. Grew from: 2025 Q24 (Mumps). Family: diseases that pass from animals to people are called zoonotic, such as rabies, plague and leptospirosis; cholera and typhoid spread through dirty water.")

add(SCI, "Match List I (Nobel Prize 2025) with List II (winners):\nList I:\na. Physics\nb. Physiology or Medicine\nc. Literature\nd. Economic Sciences\nList II:\n1. Joel Mokyr, Philippe Aghion and Peter Howitt\n2. László Krasznahorkai\n3. John Clarke, Michel Devoret and John Martinis\n4. Mary Brunkow, Fred Ramsdell and Shimon Sakaguchi",
    [M(3, 4, 2, 1), M(4, 3, 2, 1), M(3, 4, 1, 2), M(1, 4, 2, 3)],
    "Why: Physics was for quantum tunnelling shown in an electric circuit big enough to hold. Medicine was for finding how the body stops its own defence cells from attacking it (regulatory T cells). Literature went to a writer from Hungary. Economics was for explaining growth through new ideas. Grew from: 2021 Q91 (Nobel in Chemistry 2019): the paper asked about an earlier year. Family: Chemistry 2025 went to Kitagawa, Robson and Yaghi for metal–organic frameworks; Peace 2025 went to María Corina Machado of Venezuela.",
    k="match", n=True)

# ---------------------------------------------------------------- (i) Environment (10)
add(ENV, "'Acting locally for global impact' was the theme in 2026 of which day?",
    ["International Day for Biological Diversity", "World Environment Day", "World Wildlife Day", "World Ocean Day"],
    "Why: This day is kept on 22 May, because the text of the Convention on Biological Diversity was adopted on 22 May 1992. The theme links local work with the 23 global targets for nature. Traps: World Wildlife Day is 3 March, World Environment Day is 5 June and World Ocean Day is 8 June. Grew from: 2018 Q61, 2021 Q10 and 2025 Q2 (theme of Earth Day). Family: one of the targets is '30 by 30', to protect 30% of land and sea by 2030; the Earth Day theme of 2026 was 'Our Power, Our Planet'.",
    n=True)

add(ENV, "The BBNJ Agreement, which came into force on 17 January 2026, is about protecting:",
    ["marine life in the high seas", "migratory birds and their flyways", "the ozone layer", "forests in tropical countries"],
    "Why: BBNJ stands for Biodiversity Beyond National Jurisdiction. It is also called the High Seas Treaty, because it covers the sea that belongs to no country, nearly two-thirds of the ocean. It became law 120 days after the 60th country ratified it. Grew from: 2021 Q16 (Minamata Convention) and 2025 Q69 (Kyoto Protocol). Family: it is made under the UN Convention on the Law of the Sea (UNCLOS, 1982); a country's exclusive economic zone goes up to 200 nautical miles; migratory animals are under the Bonn Convention.")

add(ENV, "What was the theme of World Wetlands Day, 2 February 2026?",
    ["Wetlands and traditional knowledge", "Protecting wetlands for our common future", "Wetlands and human wellbeing", "It's time for wetlands restoration"],
    "Why: The full theme was 'Wetlands and traditional knowledge: Celebrating cultural heritage'. It honours the ways in which local people have long cared for wetlands. The wrong options are the themes of 2025, 2024 and 2023, in that order. Grew from: 2018 Q61, 2021 Q10 and 2025 Q2 (themes of Earth Day; 2025 asked about the year before). Family: the day marks the signing of the Ramsar Convention in Iran on 2 February 1971; Chilika and Keoladeo were India's first Ramsar sites (1981).",
    n=True)

add(ENV, "Match List I (pollutant in water) with List II (its effect on people):\nList I:\na. Fluoride\nb. Arsenic\nc. Mercury\nd. Cadmium\nList II:\n1. Minamata disease\n2. Itai-itai disease\n3. Black foot disease and skin patches\n4. Stained teeth and weak bones",
    [M(4, 3, 1, 2), M(3, 4, 1, 2), M(4, 3, 2, 1), M(4, 1, 3, 2)],
    "Why: Too much fluoride causes fluorosis. Arsenic in groundwater is a big problem in West Bengal and Bihar. Mercury poisoned people at Minamata in Japan through fish, and cadmium caused Itai-itai ('it hurts, it hurts') in Japan. Trap: both Minamata and Itai-itai are from Japan. Grew from: 2025 Q46 (groundwater) and 2021 Q16 (Minamata Convention). Family: nitrate causes blue baby syndrome; lead harms the brain; the Atal Bhujal Yojana is for better use of groundwater.",
    k="match")

add(ENV, "Who developed the concept of hotspots?",
    ["Norman Myers", "Stuart L. Pimm", "Edward J. Laurent", "John Muir"],
    "Why: The British ecologist Norman Myers gave the idea of biodiversity hotspots in 1988. These are places with a great many species found nowhere else, which are also in great danger. This is the exact question of 2021 (Q94). Family: the world has 36 hotspots, and four of them touch India: the Himalaya, the Western Ghats and Sri Lanka, Indo-Burma and Sundaland (the Nicobar Islands); to count, a place must have 1,500 endemic plants and have lost 70% of its natural cover.",
    src="2021 Q94")

add(ENV, "Which one of the following pairs (living thing – its role in the ecosystem) is NOT correctly matched?",
    ["Grasshopper – secondary consumer", "Phytoplankton – producer", "Fungi – decomposer", "Zooplankton – primary consumer"],
    "Why: A grasshopper eats grass, so it is a primary consumer (herbivore). The frog that eats the grasshopper is the secondary consumer. Phytoplankton make food from sunlight, zooplankton eat them, and fungi break down dead matter. Grew from: 2018 Q13 (plankton) and 2021 Q100 (assimilation). Family: grass → grasshopper → frog → snake → hawk is the usual food chain of grassland; only about 10% of the energy goes up at each step; energy flows in one direction only.",
    k="not")

add(ENV, "The Silent Valley National Park in Kerala is best known for which animal?",
    ["Lion-tailed macaque", "Hoolock gibbon", "Golden langur", "Slender loris"],
    "Why: The lion-tailed macaque is a black monkey with a silver mane, found only in the Western Ghats. People's protest saved its rainforest from a dam on the Kunthipuzha river, and the park was opened in 1985. Traps: the hoolock gibbon, India's only ape, and the golden langur both live in the North-East. Grew from: 2018 Q70 (Manas Sanctuary) and 2021 Q92 (an online campaign that saved a rainforest). Family: Kaziranga, one-horned rhino; Dachigam, hangul; Keibul Lamjao, sangai; Gir, Asiatic lion.")

add(ENV, "Which one of the following pairs (greenhouse gas – a main source) is NOT correctly matched?",
    ["Sulphur hexafluoride – cattle", "Nitrous oxide – nitrogen fertilisers", "Carbon dioxide – burning of coal", "Hydrofluorocarbons – refrigerators and air conditioners"],
    "Why: Sulphur hexafluoride (SF₆) comes from electrical equipment such as high-voltage switches, where it is used to stop sparks. Cattle give out methane. The other pairs are right. Grew from: 2018 Q14 and 2021 Q93 (greenhouse gases). Family: methane also comes from paddy fields and waste dumps; the Kyoto Protocol covered carbon dioxide, methane, nitrous oxide, HFCs, PFCs and SF₆; the Kigali Amendment (2016) cuts HFCs.",
    k="not")

add(ENV, "Consider the following statements:\n1. Saving an 'umbrella species' also protects many other species that share its wide home.\n2. An 'invasive species' is one that is found only in one small region.\n3. A food web is made of many food chains joined together." + ST,
    S3, "Why: Statements 1 and 3 are right. The tiger is an umbrella species, because it needs a large forest, and everything in that forest is saved with it. Statement 2 is wrong: a species found only in one region is endemic. An invasive species comes from outside, spreads fast and harms local life, as Lantana and water hyacinth do in India. Grew from: 2025 Q23 (endemic species) and Q84 (edge species). Family: keystone species, small in number but with a big effect; flagship species, used to win public support.",
    k="stmt", a=2)

add(ENV, "Which is the largest biogeographic zone of India by area?",
    ["Deccan Peninsula", "Gangetic Plain", "Semi-arid zone", "Himalaya"],
    "Why: The Deccan Peninsula covers about 42% of India. Most of it has dry and moist deciduous forest, with teak and sal. Most of Odisha is in this zone, and its shore is in the Coasts zone. Grew from: 2025 Q93 (match the biogeographic regions). Family: India has ten zones: Trans-Himalaya, Himalaya, Desert, Semi-arid, Western Ghats, Deccan Peninsula, Gangetic Plain, Coasts, North-East and Islands. The Semi-arid zone is the second largest.")

# ---------------------------------------------------------------- (j) Institutions (8)
add(INS, "Which of the following was among the first Indian places put on the UNESCO World Heritage List, in 1983?",
    ["Ajanta Caves", "Sun Temple, Konark", "Khajuraho temples", "Group of Monuments at Hampi"],
    "Why: India's first four sites, all listed in 1983, were the Ajanta Caves, the Ellora Caves, Agra Fort and the Taj Mahal. Trap: the Sun Temple of Konark came one year later, in 1984, with Mahabalipuram. Khajuraho and Hampi came in 1986. Grew from: 2025 Q86 (UNESCO's Memory of the World Register). Family: Konark is the only World Heritage Site of Odisha; the Maratha Military Landscapes (2025) were the 44th Indian site and Sarnath (2026) the 45th.")

add(INS, "Which country was the chair of ASEAN in 2026?",
    ["Philippines", "Malaysia", "Singapore", "Thailand"],
    "Why: The Philippines led ASEAN in 2026 with the theme 'Navigating Our Future, Together', and the 49th summit was held at Manila in November. Traps: Malaysia was the chair in 2025, and Singapore is the chair in 2027. Grew from: 2021 Q53 and Q56 and 2025 Q44 (who hosted a summit). Family: ASEAN was set up by the Bangkok Declaration of 1967; its secretariat is at Jakarta; Timor-Leste became its 11th member in 2025; the Quad leaders also met at Manila in November 2026.",
    n=True)

add(INS, "The headquarters of the Universal Postal Union (UPU), a specialised agency of the United Nations, is at:",
    ["Berne", "Geneva", "Vienna", "Paris"],
    "Why: The UPU was set up by the Treaty of Berne in 1874, and it still works from Berne, the capital of Switzerland. Trap: many other UN agencies are at Geneva, which is also in Switzerland. Grew from: 2018 Q97 and 2025 Q5 (UN agencies). Family: Geneva has the WHO, ILO, WMO, ITU and WIPO; Vienna has the IAEA and UNIDO; Paris has UNESCO; Rome has the FAO and IFAD; World Post Day is 9 October.")

add(INS, "For the UN Security Council to pass a decision on an important (non-procedural) matter, how many of its 15 members must vote 'yes'?",
    ["9, with no veto by a permanent member", "8, with no veto by a permanent member", "10, with at least one permanent member", "All 15 members"],
    "Why: Article 27 of the UN Charter asks for nine 'yes' votes, and none of the five permanent members may vote against. If a permanent member only stays away from voting, it does not count as a veto. Grew from: 2018 Q99, 2021 Q57 and Q58 (the Security Council). Family: the five permanent members are China, France, Russia, the UK and the USA; the other ten serve for two years; the Council had only 11 members until 1965.")

add(INS, "Which one of the following pairs (summit of 2026 – place) is NOT correctly matched?",
    ["AI Impact Summit – Paris", "SCO Summit – Bishkek", "BRICS Summit – New Delhi", "G7 Summit – Évian-les-Bains"],
    "Why: The AI Impact Summit of February 2026 was held at New Delhi, the first in the Global South. Trap: Paris hosted the AI Action Summit of February 2025. The other pairs are right. Grew from: 2018 Q23 and 2025 Q44 (who hosted a summit). Family: the AI summits were held at Bletchley Park (2023), Seoul (2024), Paris (2025) and New Delhi (2026); the SCO kept its 25th year at Bishkek; COP31 was held at Antalya in Türkiye.",
    k="not", n=True)

add(INS, "Founded at Paris in 1865, which is the oldest of the bodies that are now specialised agencies of the UN?",
    ["International Telecommunication Union", "Universal Postal Union", "International Labour Organization", "World Meteorological Organization"],
    "Why: The ITU began in 1865 as the International Telegraph Union. It is eighty years older than the UN itself. Trap: the Universal Postal Union is the second oldest (1874). The ILO came in 1919. Grew from: 2018 Q97 and 2025 Q5 (UN agencies and the WMO). Family: the ITU is at Geneva and shares out radio waves and satellite orbits among countries; World Telecommunication Day, 17 May, marks its birth.")

add(INS, "The first summit of the leaders of the BRIC countries was held in June 2009 at:",
    ["Yekaterinburg, Russia", "Brasília, Brazil", "Sanya, China", "New Delhi, India"],
    "Why: Brazil, Russia, India and China met at Yekaterinburg in 2009. South Africa joined later, and the group became BRICS. Traps: Brasília hosted the second summit (2010), Sanya the third (2011), where South Africa first took part, and New Delhi the fourth (2012). Grew from: 2021 Q53 and Q56 (hosts of summits). Family: the word BRIC was coined by Jim O'Neill in 2001; the New Development Bank is at Shanghai; India hosted the 18th summit in 2026.")

add(INS, "The G4 is a group of countries that back each other for permanent seats in the UN Security Council. Which are they?",
    ["India, Brazil, Germany and Japan", "India, South Africa, Germany and Japan", "India, Brazil, Italy and Japan", "India, Brazil, Germany and South Africa"],
    "Why: India, Brazil, Germany and Japan have worked together since 2004-05 to make the Security Council bigger. Trap: India, Brazil and South Africa are together in IBSA. Italy is in the rival group, called Uniting for Consensus or the 'Coffee Club', with Pakistan and others. Grew from: 2021 Q13 (SAARC) and Q54 (NATO). Family: G7: Canada, France, Germany, Italy, Japan, the UK and the USA; Quad: India, the USA, Japan and Australia.")
