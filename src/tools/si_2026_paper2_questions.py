# -*- coding: utf-8 -*-
# Odisha Police SI 2026, Paper II (General Studies, 200 Q, 180 min), held 26 Dec 2026 by the OUSSSC. Real paper, cleaned.
# Source: Adda247 scans of booklets A, B, C, D: the same 200 questions, only the starting point is rotated. Set A order is used.
# User, 30 Dec 2026: "remove anything out of aso syllabus". 157 kept, 43 left out (Set A numbers):
#   computer use 1-4 7 9 12-19 196-200 (19) · ancient/medieval history and art 71-80 (10) · statement logic 146 148-154 157 (9)
#   scientists' quotes 29 · crops, textiles, shifting cultivation 104 105 111 117
# The first field of every question is its Set A number; it is printed at the end of the reason, so the page can be checked
# against the official key. No official key existed on 30 Dec 2026: the key is ours (news answers checked on the web that day).
# When the OUSSSC key comes out, check every letter here, then drop the CHECK flags (c=True) on 10, 156, 163.
# Changing only the letter, the reason or c keeps saved attempts valid.
# Cleaned: English and punctuation tidied (no fact or option changed), and misprints put right: 11 Rey -> Ray Tomlinson, 63 Haljen -> Halzen, 83 Rippon -> Ripon.
# Run from the ASO folder: python3 src/tools/si_2026_paper2_questions.py   ->  pyq/si-2026-paper-2.html
from si_2026_questions import build

NEWS, HIS, POL, WG, IG, OD, GOV, ECO, DEF, SCI, ENV, INS = ("General News", "Modern History", "Polity", "World Geography",
    "India Geography", "Odisha", "Governance", "Economy", "Defence", "Science & Tech", "Environment", "Institutions")
RD, RA, RS, RL = "Reasoning · Enough information?", "Reasoning · Analogy and odd one out", "Reasoning · Series and figures", "Reasoning · Letters, clock, relations"
MP, MR, MT, MN = "Maths · Percentage, profit, interest", "Maths · Ratio, average, ages", "Maths · Time, work, speed", "Maths · Numbers and algebra"

Q, KEPT = [], []
def A(n, s, key, q, o, e, k="one", c=False, f=None):
    """n = Set A number; o = the four printed options split by ' | '; key = the letter of the right one."""
    d = dict(s=s, q=q.strip(), o=[x.strip() for x in o.split(" | ")], a="ABCD".index(key), e=e + " (Set A, question %d)" % n, k=k, c=c)
    if not s.startswith(("Reasoning", "Maths")): d["d"] = "General awareness"   # tag shown before answering: "Odisha" would give answers away
    if f: d["f"] = f
    Q.append(d); KEPT.append(n)

def M(n, s, key, stem, left, right, codes, e):
    """Match the lists. codes = four codes split by ' | ', each the partners of a, b, c, d: 'ii iii iv i'."""
    L, R = left.split(" | "), right.split(" | "); rn = ["i", "ii", "iii", "iv"]
    assert len(L) == 4 and len(R) == 4
    o = []
    for code in codes.split(" | "):
        p = code.split(); assert sorted(p) == sorted(rn), (n, code)
        o.append(", ".join("%s–%s" % x for x in zip("abcd", p)))
    t = stem + "\n" + "\n".join("%s. %s" % x for x in list(zip("abcd", L)) + list(zip(rn, R)))
    A(n, s, key, t, " | ".join(o), e, k="match")

# ---------------- SCIENCE AND INVENTIONS ----------------
A(5, SCI, "D", "Who among the following is considered the “Father of the Computer”?", "Linus Torvalds | Margaret Hamilton | Ada Lovelace | Charles Babbage",
  "Charles Babbage, an English mathematician, designed the Analytical Engine in the 1830s, the first plan of a general computer. Ada Lovelace wrote the first program for it. Linus Torvalds made Linux, and Margaret Hamilton led the software of the Apollo Moon flights.")
A(6, SCI, "A", "Who invented the World Wide Web?", "Tim Berners-Lee | Dennis Ritchie | Barbara Liskov | Donald Knuth",
  "Tim Berners-Lee invented the Web in 1989 at CERN, the physics laboratory near Geneva. Dennis Ritchie made the C language.")
A(8, SCI, "C", "The supercomputer developed by C-DAC is:", "CRAY-1 | PRATYUSH | PARAM | MIHIR",
  "C-DAC (Pune) built PARAM 8000 in 1991, India's first supercomputer. PRATYUSH and MIHIR are weather computers of the Earth Sciences Ministry. CRAY-1 is American.")
A(10, SCI, "A", "The layer on an Integrated Circuit chip is generally made of:", "Silicon | Silica | Silicone | Titanium",
  "The chip itself is a thin slice of silicon, and silicon is the usual exam answer. The doubt: the thin insulating layer grown on top of it is silicon dioxide, which is silica.", c=True)
A(11, SCI, "B", "Who is called the Father of E-mail?", "Charles Babbage | Ray Tomlinson | Tim Berners-Lee | Barbara Liskov",
  "Ray Tomlinson sent the first e-mail between two computers in 1971 and chose the @ sign for addresses.")
M(20, SCI, "C", "Match the inventor with the programming language:", "John Kemeny and Thomas Kurtz | John Backus | Grace Hopper | Guido van Rossum", "COBOL | BASIC | FORTRAN | Python",
  "iv iii ii i | i ii iii iv | ii iii i iv | iii ii i iv",
  "Kemeny and Kurtz made BASIC (1964), Backus made FORTRAN (1957), Grace Hopper's work led to COBOL (1959), and Guido van Rossum made Python (1991).")
A(21, ECO, "A", "The “BHAVYA” portal is a dedicated online platform to give States/UTs Central support for the development of:", "Industrial parks | Adarsh Vidyalayas | Metro railways | None of the above",
  "BHAVYA is the Bharat Audyogik Vikas Yojana. It aims to build 100 ready-to-use industrial parks from 2026-27 to 2031-32.")
A(22, WG, "B", "The total solar radiation received at any point on the Earth's surface is termed:", "Insulation | Insolation | Radiation | Insulated radiation",
  "Insolation = incoming solar radiation. Insulation, with a u, means stopping heat or current from passing.")
A(23, SCI, "D", "The planet in our Solar System with the maximum number of satellites is:", "Jupiter | Uranus | Neptune | Saturn",
  "Saturn has more than 270 known moons. Jupiter comes second with about 100. Older books say Jupiter, so be careful.")
A(24, SCI, "B", "Which of the following is responsible for the transport of water and minerals in plants?", "Cambium | Xylem | Phellogen | Calyptra",
  "Xylem carries water and minerals up from the roots. Phloem carries food made in the leaves. Cambium makes new xylem and phloem.")
A(25, SCI, "C", "A car's windshield does not shatter into sharp flying pieces when it breaks, because it contains a layer of:", "Dimethyl sulphoxide | O-nitrophenol | Polyvinyl butyral | P-nitrophenol",
  "The windshield is two sheets of glass with a clear plastic sheet, polyvinyl butyral (PVB), between them. The broken pieces stay stuck to the plastic. This is laminated glass.")
A(26, GOV, "D", "Services under AYUSH do not include:", "Sowa Rigpa | Unani | Both (A) and (B) | None of the above",
  "AYUSH includes both, so nothing here is left out. It covers Ayurveda, Yoga and Naturopathy, Unani, Siddha and Homoeopathy, and also Sowa Rigpa, the Tibetan system followed in Ladakh and other Himalayan areas.", k="not")
A(27, SCI, "B", "Loudness of sound is related to its:", "Frequency | Amplitude | Speed | Pitch",
  "Amplitude (the size of the vibration) decides loudness. Frequency decides pitch, that is, how shrill the sound is.")
M(28, SCI, "B", "Match the following:", "Anemometer | Beaufort Scale | Crescograph | Theodolite", "Measures and records the growth of plants | Wind force classification system | Used in land surveying | Measures the speed of wind",
  "iii i ii iv | iv ii i iii | ii iii iv i | i iv iii ii",
  "Anemometer = wind speed. Beaufort Scale = wind force from 0 (calm) to 12 (hurricane). Crescograph = plant growth, made by J. C. Bose. Theodolite = angles in land surveying.")
M(30, SCI, "C", "Match the general name with its compound:", "Baking powder | Vinegar | Chloroform | Laughing gas", "Acetic acid | Trichloromethane | Nitrous oxide | Sodium bicarbonate",
  "iii ii i iv | ii iii iv i | iv i ii iii | i iv iii ii",
  "Baking powder has sodium bicarbonate, vinegar is dilute acetic acid, chloroform is trichloromethane (CHCl₃) and laughing gas is nitrous oxide (N₂O).")
A(31, SCI, "C", "Atoms of the same element with a different number of neutrons are called:", "Isotones | Isomers | Isotopes | Isobars",
  "Isotopes: same protons, different neutrons, like carbon-12 and carbon-14. Isobars have the same mass number. Isotones have the same number of neutrons.")
A(32, SCI, "A", "Who became the first Indian to orbit in space?", "Squadron Leader Rakesh Sharma | Wing Commander Ravish Malhotra | Both (A) and (B) | Group Captain Shubhanshu Shukla",
  "Rakesh Sharma flew on the Soviet Soyuz T-11 on 3 April 1984. Ravish Malhotra was his back-up and did not fly. Shubhanshu Shukla (2025) was the second Indian in orbit and the first on the International Space Station.")
A(33, SCI, "A", "The splitting of white light into its seven colours while passing through a prism is called:", "Dispersion | Reflection | Diffraction | Polarization",
  "Dispersion happens because each colour bends by a different amount: violet the most, red the least. Diffraction is the bending of light round an edge.")
A(34, NEWS, "C", "India's H-I-T policy is associated with which of the following countries?", "Australia | Pakistan | Nepal | None of the above",
  "HIT = Highways, I-ways (information ways) and Transways (transmission lines). Prime Minister Modi offered it to Nepal in Kathmandu in August 2014.")
A(35, GOV, "A", "“UMANG” is:", "An app through which citizens access major Government services on mobile | A scheme for children | A shelter home for old age persons | None of the above",
  "UMANG = Unified Mobile Application for New-age Governance, started in 2017. One app gives many Central and State services.")
A(36, SCI, "D", "Which of the statements below is false about the Kalpakkam nuclear reactor?", "It attained first criticality | It is a Prototype Fast Breeder Reactor | It has a capacity of 500 MWe | None of the above",
  "All three statements are true, so none is false. The 500 MWe Prototype Fast Breeder Reactor reached first criticality (a steady chain reaction) on 6 April 2026. It starts stage two of India's nuclear programme.", k="not")
A(37, SCI, "A", "The IndiaAI Mission supported the launch of “Varya”, which is:", "An indigenous video story generating AI model | A garbage management tool | A tool to design missiles | None of the above",
  "Varya was launched on 12 June 2026. The company Avataar.ai made it with support from the IndiaAI Mission. It makes videos from text or pictures.")
A(38, SCI, "D", "P-Series fuel, an “alternative fuel”, contains, among other things:", "Methyltetrahydrofuran | Pentanes Plus | Ethanol | All of the above",
  "P-Series fuel is a blend of ethanol, methyltetrahydrofuran (made from plant waste) and natural gas liquids called pentanes plus. It can be used in flex-fuel cars in place of petrol.")
A(39, ECO, "A", "The Production Linked Incentive Scheme covers the “White Goods” manufacturing value chain. These “White Goods” are:", "Air conditioners and LED lights | Ice | Milk and milk products | Sugar",
  "White goods are large home appliances. This scheme, approved in 2021 for ₹6,238 crore, covers parts of air conditioners and LED lights.")
A(40, SCI, "C", "Which two villages became India's first batch of smart villages to adopt Light-Fidelity (Li-Fi) based internet?", "Bidar and Bijapur in Karnataka | Bayad and Bhiloda in Gujarat | Akrund and Navanagar in Gujarat | None of the above",
  "Akrund and Navanagar are in Aravalli district of Gujarat (2021). Li-Fi sends data by light, while Wi-Fi uses radio waves.")
A(41, SCI, "A", "The main source of energy in the Sun is:", "Nuclear fusion | Nuclear fission | Chemical reaction | Not known",
  "In fusion, light hydrogen nuclei join to make helium and give out energy. Fission is the splitting of a heavy nucleus such as uranium, used in nuclear power plants.")
A(42, SCI, "B", "The core metal used in the battery of a mobile phone is:", "Cobalt | Lithium | Nickel | Manganese",
  "Phones use lithium-ion batteries. Lithium is the lightest metal. Cobalt, nickel and manganese are only helpers in the positive end of the battery.")
A(43, NEWS, "C", "India's first Liquefied Natural Gas (LNG) driven train, with a dual fuel system, was made operational in the State of:", "Assam | Tamil Nadu | Gujarat | West Bengal",
  "It runs from Sabarmati in Ahmedabad and burns LNG along with diesel. It was flagged off on 27 September 2026.")
A(44, OD, "A", "The Dr. A.P.J. Abdul Kalam Planetarium of Odisha is located in:", "Burla | Rourkela | Baripada | Keonjhar",
  "It is at Burla in Sambalpur district and opened in 2017. The older Pathani Samanta Planetarium is in Bhubaneswar.")
A(45, SCI, "C", "The autonomous underwater vehicle developed by India to monitor the coral reefs of the Indian Ocean is:", "A-Bot | B-Bot | C-Bot | D-Bot",
  "C stands for coral. The CSIR-National Institute of Oceanography, Goa, launched C-Bot in January 2024. It can go about 200 metres deep.")
A(46, NEWS, "D", "Ms. Harmanpreet Kaur Bhullar, the Indian women's cricket captain, was recently awarded the:", "Bharat Ratna | Padma Vibhushan | Padma Bhushan | Padma Shri",
  "She was given the Padma Shri of 2026, after leading India to the women's One Day World Cup in 2025. Rohit Sharma got the Padma Shri in the same list.")
A(47, NEWS, "A", "India defeated which country to win the SAFF Women's Championship 2026?", "Bangladesh | Bhutan | Nepal | Pakistan",
  "India beat Bangladesh 3–1 in the final in Goa on 6 June 2026. It is India's sixth title. SAFF = South Asian Football Federation.")
A(48, DEF, "A", "The recruitment scheme for youth to serve in the Indian Armed Forces is:", "Agnipath | Agniveers | Agnibaan | Agnisakhi",
  "Agnipath is the scheme (June 2022). The young people recruited under it for four years are called Agniveers. Agnibaan is a private rocket.")
A(49, DEF, "A", "Integrated Theatre Commands relate to:", "Optimum utilization of the Defence Services | Movie making | Management of planetariums | Management of open sky theatres",
  "A theatre command puts the Army, Navy and Air Force units of one area under one commander, so that they plan and fight together.")
A(50, NEWS, "B", "The Union Cabinet recently approved a Bench of the High Court of Jammu & Kashmir and Ladakh in:", "Jammu | Ladakh | Kashmir | None of the above",
  "The new Bench is at Leh in Ladakh. It opened on 18 October 2026. The High Court already sat at Srinagar and Jammu.")
A(51, ECO, "A", "“Bank in a Box”, launched recently, is meant to help which banks adopt modern banking technology?", "Urban Cooperative Banks | Grameen Banks | Private Banks | None of the above",
  "It was launched on 8 August 2026 under NUCFDC, the umbrella body of urban cooperative banks. Small banks share ready-made technology and do not each have to buy their own.")
A(52, NEWS, "C", "The CEO of the India Semiconductor Mission is:", "Shri Sarin Surinder | Dr. Surinder Singh | Shri Amitesh Kumar Sinha | None of the above",
  "Amitesh Kumar Sinha has held the post since April 2025. The Mission works under the Ministry of Electronics and Information Technology.")
A(53, NEWS, "D", "“Ek Desh, Ek Dhadkan” (One Nation, One Heartbeat) is a Government of India initiative to:", "Fight against malnutrition | Encourage achievements in the coming Olympics | Promote performance in space science | Honour the brave hearts of the nation",
  "The Ministry of Culture started it in May 2025, after Operation Sindoor, to honour the bravehearts of India.")
A(54, DEF, "D", "The Indian Coast Guard undertakes “Operation Olivia” every year in the State of:", "Arunachal Pradesh | Karnataka | Assam | Odisha",
  "It protects olive ridley turtles, which come to lay eggs on the Odisha coast at Gahirmatha, the Devi mouth and the Rushikulya mouth. OPSC asked this in 2025 too.")
A(55, GOV, "C", "“Sagar Mein Samman” refers to:", "An award for protecting the environment in oceans | An award for bravery in rescuing ships | Empowering women at sea | None of the above",
  "Samman means respect. The Shipping Ministry launched this policy in May 2025 for women seafarers.")
A(56, NEWS, "D", "BRICS nations unanimously adopted the “Indore Declaration”, which relates to:", "Critical Minerals Supply Framework | International Tourism | Issues on Petrochemicals | Global Agriculture Initiative",
  "The BRICS agriculture ministers adopted it at Indore on 13 June 2026, when India was chair of BRICS.")
A(57, INS, "C", "“QUAD”, whose main aim is a free, open and prosperous Indo-Pacific region, does not include which country?", "India | USA | China | Japan",
  "The four members of QUAD are India, the USA, Japan and Australia.", k="not")
A(58, NEWS, "B", "The Under-23 Asian Wrestling Championships 2026, where India won a record 11 gold, 7 silver and 9 bronze medals, was held in:", "Kyrgyzstan | Vietnam | Japan | India",
  "It was held at Da Nang, Vietnam, in May 2026. India won 27 medals in all.")
A(59, NEWS, "C", "Which country won the FIFA World Cup 2026?", "France | Argentina | Spain | England",
  "Spain beat Argentina 1–0 in the final on 19 July 2026.")
A(60, NEWS, "A", "The Centenary Commonwealth Games will be held in (country and year):", "India, in 2030 | India, in 2032 | Australia, in 2030 | England, in 2032",
  "Ahmedabad will host the Games in 2030. The first Games were in 1930 at Hamilton, Canada, so 2030 is the hundredth year.")
A(61, NEWS, "A", "In the Asian Games 2026, the top four countries by total number of medals are:", "China, Japan, South Korea, India | China, Japan, India, South Korea | Japan, China, India, South Korea | Japan, China, South Korea, India",
  "The Games were at Aichi–Nagoya, Japan. China was first, then Japan, the hosts, then South Korea. India was fourth with 85 medals: 21 gold, 27 silver and 37 bronze.", k="order")
A(62, NEWS, "D", "With which country did India recently sign a landmark Free Trade Agreement giving duty-free access to 100% of Indian exports and opening new avenues for trade, investment, services and skilled mobility?", "Denmark | Canada | Brazil | New Zealand",
  "The India–New Zealand agreement was signed on 27 April 2026 and came into force on 20 October 2026.")
M(63, NEWS, "C", "Match the Nobel laureates of 2026 with the field of their prize:", "Navi Pillay | Francis Halzen | Anne Carson | Karl Deisseroth, Peter Hegemann and Georg Nagel", "Literature | Peace | Physics | Physiology or Medicine",
  "iii ii iv i | i iv iii ii | ii iii i iv | iv i ii iii",
  "Navi Pillay of South Africa was the UN human rights chief. Francis Halzen built the IceCube neutrino observatory at the South Pole. Anne Carson is a Canadian poet. The three Medicine winners found a way to control nerve cells with light.")
A(64, ENV, "A", "An emergency has been declared for El Niño, the warming of the ocean surface that shifts weather patterns, in which of these countries?", "Ecuador | Sweden | Italy | India",
  "Ecuador declared a 90-day national emergency in mid-December 2026 after floods. El Niño warms the Pacific Ocean near Ecuador and Peru, so these countries get very heavy rain. India usually gets a weak monsoon.")
A(65, NEWS, "D", "The US recently announced a major oil deal with which of the following countries?", "Algeria | New Zealand | Brazil | Venezuela",
  "President Trump announced the deal on 28 August 2026. Venezuela has the largest proven oil reserves in the world.")
A(66, GOV, "A", "“Mission Vatsalya” aims to foster a sensitive, supportive and synchronized ecosystem for:", "Children | Senior citizens | Persons with disability | Pregnant women",
  "Vatsalya means the love of a parent for a child. The mission is for child protection and is run by the Women and Child Development Ministry.")
A(67, POL, "D", "The first North-East State to adopt the Uniform Civil Code is:", "Nagaland | Arunachal Pradesh | Manipur | Assam",
  "The Assam Assembly passed the bill on 27 May 2026. It leaves out the Scheduled Tribes. Uttarakhand and Gujarat did it before Assam. The Code is in Article 44, a Directive Principle.")
A(68, GOV, "B", "The national calendar based on the Saka Era, adopted by the Government of India, has which month as its first month?", "Ashadha | Chaitra | Magha | Phalguna",
  "The Saka calendar was adopted on 22 March 1957. The year begins with Chaitra and ends with Phalguna. 1 Chaitra falls on 22 March (21 March in a leap year).")
A(69, SCI, "B", "The Indian footwear sizing system introduced by the CSIR-Central Leather Research Institute is named:", "Paduka | Bha | Swan | None of the above",
  "Bha stands for Bharat. It was proposed in 2024 after a foot survey of over one lakh Indians, to replace UK and US shoe sizes. The institute is in Chennai.")
A(70, SCI, "C", "Which of the following is a low-cost portable device that gives therapy to persons with neurological and musculoskeletal conditions?", "URANUS | NEPTUNE | PLUTO | VENUS",
  "PLUTO = Plug and Train Robot. IIT Madras and CMC Vellore made it. It helps patients, for example after a stroke, to train the hand again.")

# ---------------- MODERN HISTORY ----------------
M(81, HIS, "A", "Match the following:", "Warren Hastings | Lord Cornwallis | Lord William Bentinck | Lord Metcalfe", "Liberation of the Indian press | Abolition of the Dual System | Codification of laws | First Governor-General of India",
  "ii iii iv i | i ii iii iv | iii i ii iv | iv ii iii i",
  "Hastings ended the Dual System of Bengal in 1772. Cornwallis put the rules together in the Cornwallis Code of 1793. Bentinck was the first Governor-General of India under the Charter Act of 1833. Metcalfe freed the press in 1835. Trap: Hastings was the first Governor-General of Bengal, not of India.")
M(82, HIS, "C", "Match the following:", "Aligarh Movement | Shuddhi Movement | Ahmadiyya Movement | Young Bengal Movement", "Swami Dayananda Saraswati | Mirza Ghulam Ahmad | Henry Louis Vivian Derozio | Sir Syed Ahmad Khan",
  "iii i ii iv | ii i iv iii | iv i ii iii | i iv ii iii",
  "Sir Syed Ahmad Khan led the Aligarh Movement for modern education among Muslims. Dayananda founded the Arya Samaj, which ran the Shuddhi movement. Mirza Ghulam Ahmad began the Ahmadiyya movement in 1889. Derozio was a young teacher of Hindu College, Calcutta.")
A(83, HIS, "C", "The Vernacular Press Act was passed by:", "Lord Curzon | Lord Ripon | Lord Lytton | Lord Linlithgow",
  "Lytton passed it in 1878 to control newspapers in Indian languages. Lord Ripon repealed it in 1882.")
A(84, OD, "B", "Who placed the demand for a separate province for the Odia-speaking people at the First Round Table Conference in London?", "Utkal Gaurav Madhusudan Das | Maharaja Krushna Chandra Gajapati | Utkalamani Gopabandhu Das | Maharaja Sri Ramachandra Bhanj Deo",
  "The Maharaja of Paralakhemundi did it in 1930. The province was formed on 1 April 1936, and in 1937 he became its first Prime Minister. Gopabandhu Das had died in 1928.")
A(85, HIS, "A", "Which of the following did Lord Dalhousie describe as “a cherry that will drop into our mouth one day”?", "Kingdom of Awadh | Kingdom of Mysore | Maratha Empire | Kingdom of Sindh",
  "He wrote this about Awadh in 1851. The British took Awadh in 1856, giving misrule as the reason. This anger helped the Revolt of 1857.")
M(86, HIS, "A", "Match the following:", "Satyashodhak Samaj | Servants of India Society | Brahmo Samaj | Theosophical Society", "Gopal Krishna Gokhale | Jyotiba Phule | Helena Blavatsky | Raja Rammohan Roy",
  "ii i iv iii | i iv ii iii | iv iii ii i | iii ii iv i",
  "Phule began the Satyashodhak Samaj in 1873, Gokhale the Servants of India Society in 1905, Rammohan Roy the Brahmo Samaj in 1828, and Blavatsky (with Colonel Olcott) the Theosophical Society in 1875.")
M(87, OD, "A", "Match the following:", "Paika Rebellion | Utkal Sammilani | Prajamandal Movement | Defiance of the British Salt Law at Inchudi", "Buxi Jagabandhu | Acharya Harihara and Gopabandhu Choudhury | Dr. Harekrushna Mahatab | Madhusudan Das",
  "i iv iii ii | iv iii ii i | ii iv iii i | iii iv ii i",
  "Paika Rebellion, 1817: Buxi Jagabandhu. Utkal Sammilani, 1903: Madhusudan Das. Prajamandal, the people's movement in the princely states: Mahatab. Salt law broken at Inchudi, Balasore, April 1930: Acharya Harihara and Gopabandhu Choudhury.")
A(88, HIS, "D", "Which of the following is not true about Maulavi Ahmadullah Shah?", "Moved from village to village preaching rebellion against the British | Was popularly known as “Danka Shah” | Fought the Battle of Chinhat and defeated the British forces | Fought the Battle of Chinhat, in which he was defeated by the British",
  "In the Battle of Chinhat near Lucknow (30 June 1857) the rebels defeated the British under Henry Lawrence. So the last statement is false. People called him Danka Shah, the maulavi with the drum.", k="not")
A(89, OD, "A", "Who revolted against the East India Company to save the Khurda Kingdom, but was captured and brutally executed?", "Jayi Rajguru | Buxi Jagabandhu | Laxman Naik | None of the above",
  "Jayi Rajguru, the royal priest and minister of Khurda, led the revolt of 1804 and was put to death in 1806. Buxi Jagabandhu led the Paika Rebellion of 1817. Laxman Naik of Koraput was hanged in 1943.")
A(90, HIS, "A", "On whose advice did Gandhiji spend a year travelling around British India?", "Gopal Krishna Gokhale | Sardar Vallabhbhai Patel | Rabindranath Tagore | Raja Rammohan Roy",
  "Gandhiji came back from South Africa in January 1915. Gokhale, his political guru, asked him to see the country for a year before speaking on politics.")
A(91, HIS, "D", "On which day was “Purna Swaraj” observed, after the Lahore Session of the Indian National Congress?", "31 December 1930 | 26 January 1931 | 31 December 1929 | 26 January 1930",
  "The Lahore Session of December 1929, under Nehru, asked for Purna Swaraj (full independence). 26 January 1930 was then kept as the first Independence Day. That is why the Constitution began on 26 January.")
A(92, HIS, "B", "“It would be impossible to ignore the fact that you are in a different category from any person I have ever tried or am likely to try.” The Judge said these words at the trial of:", "Sardar Patel | Gandhiji | Jamnalal Bajaj | Subhas Chandra Bose",
  "Judge C. N. Broomfield said this at Ahmedabad in March 1922. Gandhiji was tried for sedition for his articles in Young India and got six years in jail.")
A(93, HIS, "C", "Who among the following helped in integrating over 560 princely states into the Indian Union?", "Pandit Jawaharlal Nehru, Sardar Vallabhbhai Patel and Rabindranath Tagore | Gandhiji, Sardar Vallabhbhai Patel and Lal Bahadur Shastri | Sardar Vallabhbhai Patel, V. P. Menon and Dr. Harekrushna Mahatab | Gandhiji, Sardar Vallabhbhai Patel and M. N. Roy",
  "Patel headed the States Ministry and V. P. Menon was its Secretary. Mahatab, then head of the Odisha government, helped to merge the Odisha states in 1948. Tagore had died in 1941.")
A(94, HIS, "B", "After the failure of the August Offer, Gandhiji chose “Individual Satyagraha” instead of mass Civil Disobedience. Who was selected as the first individual satyagrahi?", "C. Rajagopalachari | Acharya Vinoba Bhave | Khudiram Bose | Prafulla Chaki",
  "Vinoba Bhave began it on 17 October 1940. Jawaharlal Nehru was the second. Khudiram Bose and Prafulla Chaki had died in 1908.")
A(95, OD, "B", "Who among the following was a member of the Constituent Assembly?", "Sarala Devi | Malati Choudhury | Rama Devi | Parbati Giri",
  "Malati Choudhury was one of the 15 women in the Constituent Assembly. She left it early to work with Gandhiji in the villages. The other three were also freedom fighters of Odisha.")

# ---------------- GEOGRAPHY AND ENVIRONMENT ----------------
A(96, IG, "B", "The Eastern Ghats and the Western Ghats meet at the:", "Gandhamardan Hills | Nilgiri Hills | Mahendragiri | Deomali Hills",
  "They meet at the Nilgiri Hills, where Tamil Nadu, Kerala and Karnataka touch. The highest peak there is Doddabetta. The other three are hills of Odisha. Deomali is the highest peak of Odisha.")
A(97, IG, "C", "India's smallest Union Territory having coral reefs is:", "Dadra and Nagar Haveli and Daman and Diu | Puducherry | Lakshadweep | Andaman and Nicobar Islands",
  "Lakshadweep has only 32 square km of land and its islands are themselves coral. India's other main reefs are in the Andaman and Nicobar Islands, the Gulf of Mannar and the Gulf of Kutch.")
A(98, IG, "A", "What are Drang-Drung, Zemu and Milam?", "Glaciers | Small rivers in the Deccan region | Fruits of the Himalayan region | Tribes in North-Eastern India",
  "Drang-Drung is in Ladakh (Zanskar), Zemu is in Sikkim and Milam is in Uttarakhand.")
A(99, OD, "C", "The coastal plain of which State is called the “Gift of Six Rivers”?", "Andhra Pradesh | Karnataka | Odisha | West Bengal",
  "The six rivers are the Subarnarekha, Budhabalanga, Baitarani, Brahmani, Mahanadi and Rushikulya. Their silt made the Odisha coast.")
A(100, ENV, "A", "The India State of Forest Report (ISFR) 2023 names four States with the largest increase in forest and tree cover compared with ISFR 2021. Arrange them in descending order:\n(i) Odisha\n(ii) Uttar Pradesh\n(iii) Rajasthan\n(iv) Chhattisgarh", "(iv), (ii), (i), (iii) | (iii), (ii), (i), (iv) | (ii), (i), (iii), (iv) | (i), (iv), (ii), (iii)",
  "Chhattisgarh 684 square km, then Uttar Pradesh and Odisha at about 559 each (Uttar Pradesh a little ahead), then Rajasthan 394. OPSC asked these four States in 2025.", k="order")
A(101, IG, "A", "Arrange these States/UTs in decreasing order of the length of their coastline:\n(i) Andaman and Nicobar Islands\n(ii) Gujarat\n(iii) Tamil Nadu\n(iv) Maharashtra", "(i), (ii), (iii), (iv) | (i), (iv), (ii), (iii) | (i), (iii), (ii), (iv) | (i), (ii), (iv), (iii)",
  "New measured lengths: Andaman and Nicobar about 3,084 km, Gujarat 2,341 km, Tamil Nadu 1,069 km, Maharashtra 878 km. The older figures (1,962, 1,215, 907 and 653 km) give the same order.", k="order")
A(102, IG, "A", "“Indira Point”, the southernmost point of India, is located on:", "Great Nicobar Island | Little Nicobar Island | Cape Comorin | Little Andaman Island",
  "Indira Point is at the southern tip of Great Nicobar. Cape Comorin (Kanyakumari) is the southern tip of the mainland only.")
A(103, IG, "C", "Through which of the following States does the Tropic of Cancer not pass?", "Tripura | Mizoram | Assam | Rajasthan",
  "It passes through eight States: Gujarat, Rajasthan, Madhya Pradesh, Chhattisgarh, Jharkhand, West Bengal, Tripura and Mizoram. Assam lies to the north of it. Odisha lies to the south.", k="not")
A(106, ECO, "B", "The Agriculture Census in India is conducted every:", "Ten years | Five years | Three years | Two years",
  "It has been held every five years since 1970-71. It counts farm holdings: their number, size and who works them. The population census is every ten years.")
A(107, ENV, "A", "Sites identified and designated as “Biosphere Reserves” in India, for the conservation and rational use of the resources of the biosphere, number:", "Eighteen | Nine | Eight | None of the above",
  "India has 18 biosphere reserves. Nilgiri (1986) was the first. Similipal is the one in Odisha.")
M(108, INS, "A", "Match the following premier institutions with their locations:", "Coffee Board of India | The Rubber Board | Tea Board India | National Research Centre for Banana", "Kolkata | Kottayam | Tiruchirappalli | Bengaluru",
  "iv ii i iii | iii i ii iv | ii iii iv i | i iv iii ii",
  "Each board sits near its crop: coffee in Karnataka (Bengaluru), rubber in Kerala (Kottayam), tea in the east (Kolkata), bananas in Tamil Nadu (Tiruchirappalli).")
M(109, IG, "C", "Match the solar power plants with their States:", "Bhadla | Shakti Sthala | Rewa | Charanka", "Madhya Pradesh | Gujarat | Rajasthan | Karnataka",
  "ii i iii iv | iv iii ii i | iii iv i ii | i ii iv iii",
  "Bhadla is in the desert of Rajasthan. Shakti Sthala is the solar park at Pavagada, Karnataka. Rewa is in Madhya Pradesh. Charanka is in Patan district, Gujarat.")
M(110, OD, "A", "Match the following:", "Gorumahisani | Damanjodi | Biramitrapur | Jamda", "Iron ore | Manganese | Limestone | Bauxite",
  "i iv iii ii | ii iii i iv | iii ii iv i | iv i ii iii",
  "Gorumahisani (Mayurbhanj) has one of India's oldest iron mines. Damanjodi (Koraput) has NALCO's alumina plant, fed by bauxite. Biramitrapur (Sundargarh) has limestone. Jamda, on the Keonjhar side, has manganese.")
M(112, WG, "C", "Match the following:", "Strait of Hormuz | Suez Canal | Strait of Malacca | Bering Strait", "Mediterranean Sea to Red Sea | Persian Gulf to Gulf of Oman | Andaman Sea with South China Sea | Arctic Ocean with Pacific Ocean",
  "i iv iii ii | i ii iii iv | ii i iii iv | iv i iii ii",
  "Hormuz lies between Iran and Oman, Suez is a man-made canal in Egypt, Malacca lies between Malaysia and Sumatra, and the Bering Strait lies between Russia and Alaska.")
M(113, WG, "B", "Match the landforms with the factor that causes them:", "Fluvial | Karst | Aeolian | Glacial", "Wind action | Ground water | Ice action | Running water",
  "i ii iii iv | iv ii i iii | iii ii i iv | ii iii i iv",
  "Fluvial = rivers (running water). Karst = ground water dissolving limestone, which makes caves. Aeolian = wind, which makes sand dunes. Glacial = moving ice.")
A(114, WG, "D", "The International Date Line passes through which of the following places?", "Alaska | Tonga | Midway Island | None of the above",
  "The line follows 180° but bends, so that it does not cut through land. Alaska and Midway stay on its east side and Tonga stays on its west side.")
A(115, WG, "A", "The Exclusive Economic Zone extends from the baseline up to a distance of:", "200 nautical miles | 200 miles | 200 kilometres | 200 metres",
  "Within 200 nautical miles (about 370 km) only that country can use the fish and minerals. The territorial sea is 12 nautical miles and the contiguous zone is 24.")
M(116, WG, "C", "Match the wind with its description:", "Berg | Mistral | Sirocco | Khamsin", "A southerly wind that blows from North Africa across the Mediterranean Sea | Hot dry wind that blows across Egypt | Cold dry wind rushing from the Central Plateau of France | Hot dry wind on the coast of South Africa",
  "i ii iii iv | iii ii i iv | iv iii i ii | ii iv iii i",
  "Mistral is the only cold wind here. The other three are hot: Berg in South Africa, Sirocco from the Sahara to southern Europe, Khamsin in Egypt.")
A(118, WG, "A", "Which of the following rivers crosses the Equator twice?", "Congo | Amazon | Blue Nile | Zambezi",
  "The Congo makes a big bend and crosses the Equator two times. Do not mix it with the Limpopo, which crosses the Tropic of Capricorn twice, and the Mahi, which crosses the Tropic of Cancer twice.")
A(119, WG, "A", "Which of the following is true about wind movement and its deflection?", "In the Northern Hemisphere, the low pressure area lies to the left of the wind direction | In the Northern Hemisphere, the low pressure area lies to the right of the wind direction | In the Southern Hemisphere, the low pressure area lies to the left of the wind direction | None of the above",
  "This is Buys Ballot's law. The Earth's spin turns winds to the right in the Northern Hemisphere, so the low pressure stays on the left. In the Southern Hemisphere it is on the right.")
M(120, WG, "D", "Match the grasslands with the region:", "Prairie | Veld | Steppe | Downs", "Australia | South Africa | Central Asia | North America",
  "iii ii iv i | i ii iii iv | ii iv iii i | iv ii iii i",
  "Prairie = North America, Veld = South Africa, Steppe = Central Asia, Downs = Australia. One more to know: Pampas = Argentina.")

# ---------------- POLITY, GOVERNANCE, ECONOMY ----------------
A(121, POL, "C", "Which type of electoral roll revision has the Election Commission of India taken up very recently in Odisha?", "Part Summary and Part Intensive Revision | Special Summary Revision | Special Intensive Revision | None of the above",
  "In the Special Intensive Revision (SIR), officers went house to house in Odisha from 30 May to 28 June 2026 to make the voter list again. The Election Commission gets this power from Article 324.")
A(122, POL, "B", "There is a freeze on the “readjustment” of seats in the Lok Sabha and State Legislative Assemblies until the first census after:", "2016 | 2026 | 2036 | None of the above",
  "The 42nd Amendment (1976) froze the seats till 2000. The 84th Amendment (2001) carried it on till the first census after 2026.")
A(123, POL, "C", "Article 85 of the Constitution says that the gap between two sessions of Parliament should not be more than:", "180 days | Three months | Six months | Ninety days",
  "The words of Article 85 are “six months”, so 180 days is a trap. Parliament must therefore meet at least twice a year. Article 174 has the same rule for State legislatures.")
A(124, POL, "C", "A joint sitting of Parliament, called by the President to end a deadlock on a Bill, is presided over by the:", "President | Vice-President | Speaker of the Lok Sabha | None of the above",
  "The President calls the joint sitting under Article 108, but the Speaker presides. The Vice-President is Chairman of the Rajya Sabha and never presides over it. There is no joint sitting for a Money Bill or an amendment Bill.")
A(125, POL, "A", "The name of the High Court of “Orissa” at Cuttack can be changed to “Odisha” by:", "An Act of Parliament | An Act of the Odisha Legislative Assembly | The Central Government | The Government of Odisha",
  "The constitution and organisation of High Courts is in the Union List, so only Parliament can do it. The Act of 2011 changed the name of the State but not of the High Court.")
A(126, POL, "A", "Who is the second law officer of India?", "Solicitor General of India | Attorney General of India | Additional Solicitor General of India | None of the above",
  "The Attorney General (Article 76) is the first law officer. The Solicitor General comes next, and is not mentioned in the Constitution.")
M(127, POL, "C", "Match the source with the provision borrowed for the Constitution of India:", "British Constitution | Constitution of USA | Constitution of Australia | Irish Constitution", "Parliamentary form of Government | Charter of Fundamental Rights | Concurrent List | Directive Principles of State Policy",
  "iii iv ii i | ii i iv iii | i ii iii iv | iv iii i ii",
  "Britain gave the parliamentary form, the USA the Fundamental Rights, Australia the Concurrent List and Ireland the Directive Principles.")
A(128, POL, "A", "Which of the following Amendments relate to the Fundamental Duties in the Constitution of India?", "42nd and 86th | 43rd and 86th | 44th and 87th | 45th and 87th",
  "The 42nd Amendment (1976) added ten duties in Article 51A. The 86th (2002) added the eleventh: parents must give their child of 6 to 14 years a chance for education.")
A(129, POL, "B", "If a member of a House of a State Legislature is absent from all its meetings without permission, the House may declare the seat vacant after a period of:", "Thirty days | Sixty days | Ninety days | One hundred and twenty days",
  "Article 190(4) says sixty days. Article 101(4) gives the same rule for Parliament.")
A(130, GOV, "A", "Three AI-enabled modules, NIRMAL, ASHA and SAKSHAM, have been introduced in the:", "Public Distribution System | National Health Mission | Swachh Bharat Mission | Jal Jeevan Mission",
  "They belong to the SARTHAK-PDS scheme, approved on 27 May 2026. NIRMAL keeps the list of ration card holders clean, ASHA takes complaints and SAKSHAM follows the grain from store to shop.")
A(131, GOV, "D", "The SVAMITVA Scheme relates to:", "A reform to establish clear ownership of property in rural inhabited areas | Providing ownership of small scale industries | Mapping rural land using drones and Continuous Operating Reference Stations, together with the Survey of India | Both (A) and (C)",
  "The scheme (2020) maps village houses by drone and gives the owners a property card. It is run by the Panchayati Raj Ministry. It has nothing to do with industries.")
A(132, POL, "D", "Under the 73rd Amendment Act, 1992, if a Panchayat is dissolved, elections are to be held before the end of what period from the date of its dissolution?", "Three months | Six months | No election is necessary if the remaining term of the dissolved Panchayat is less than six months | Both (B) and (C)",
  "Both rules are in Article 243E. A Panchayat elected after a dissolution serves only the time that was left of the five years.")
A(133, POL, "D", "To review the finances of Panchayati Raj Institutions and Urban Local Bodies, a State Finance Commission is to be constituted every:", "Two years | Three years | Four years | Five years",
  "The Governor sets it up every five years under Article 243-I. The same commission looks at towns under Article 243-Y.")
A(134, ECO, "A", "Name the new inflation index launched in India to begin the shift from the Wholesale Price Index:", "Producer Price Index | Consumer Price Index | Consumer Food Price Index | None of the above",
  "The Producer Price Index was launched on 15 June 2026 and will slowly replace the WPI over five years. It measures the price the producer gets, and it also covers services.")
A(135, ECO, "C", "The full form of “UPI”, a real-time instant payment system, is:", "Universal Payment Interface | Unique Payment Identification | Unified Payments Interface | None of the above",
  "UPI was started in 2016 by the National Payments Corporation of India (NPCI).")
A(136, ECO, "B", "The current Cash Reserve Ratio is:", "2% | 3% | 4% | None of the above",
  "The CRR is the part of its deposits a bank must keep with the RBI. The RBI cut it from 4% to 3% in four steps from September to November 2025, and it was still 3% in December 2026. Do not mix it with the repo rate (6% from 4 December 2026).")
A(137, ECO, "A", "The letters “NITI” in NITI Aayog stand for:", "National Institution for Transforming India | National Information for Transforming India | National Institute for Trading in India | None of the above",
  "NITI Aayog replaced the Planning Commission on 1 January 2015. The Prime Minister is its Chairman.")
A(138, ECO, "D", "Which of the following is not included under “PM GatiShakti”?", "Railways | Waterways | Roads | None of the above",
  "All three are included, so none is left out. The plan (October 2021) has seven engines: railways, roads, ports, waterways, airports, mass transport and logistics infrastructure.", k="not")
A(139, INS, "A", "Which two institutions are together referred to as the “World Bank”?", "IBRD and IDA | IDA and IFC | IFC and IBRD | IBRD and MIGA",
  "IBRD lends to middle-income countries and IDA gives cheap loans to the poorest. With IFC, MIGA and ICSID they make the World Bank Group of five.")
A(140, GOV, "D", "The Aspirational Districts Programme, which aims to quickly transform the most underdeveloped districts of the country, is anchored by:", "The State Governments, each for its own State | The Unique Identification Authority of India | The Cabinet Secretariat | NITI Aayog",
  "NITI Aayog has run it since January 2018 for 112 districts. The districts are ranked every month.")
A(141, GOV, "A", "The “DPI@2047 for Viksit Bharat” roadmap to expand Digital Public Infrastructure was launched by:", "NITI Aayog | Ministry of Electronics and Information Technology | Ministry of Micro, Small and Medium Enterprises | Government of Odisha",
  "NITI Aayog launched it on 27 April 2026. Digital Public Infrastructure means shared systems like Aadhaar, UPI and DigiLocker.")
M(142, ECO, "A", "Match the revolutions in the agriculture sector with their themes:", "Yellow Revolution | Pink Revolution | Grey Revolution | Golden Revolution", "Shrimp | Edible oilseeds production | Horticulture and honey | Fertilisers",
  "ii i iv iii | i iii ii iv | iii iv i ii | iv ii iii i",
  "Yellow = oilseeds (think of mustard flowers), Pink = shrimp, Grey = fertilisers, Golden = fruit, vegetables and honey. Also know: White = milk, Blue = fish.")
A(143, ECO, "C", "The Pradhan Mantri Mudra Yojana, which gives collateral-free credit to micro enterprises, has the following categories:", "Shishu, Kishor and Tarun | Kishor, Tarun and TarunPlus | Shishu, Kishor, Tarun and TarunPlus | None of the above",
  "Shishu is up to ₹50,000, Kishor up to ₹5 lakh, Tarun up to ₹10 lakh. TarunPlus, up to ₹20 lakh, was added in 2024 for people who repaid a Tarun loan.")
A(144, SCI, "C", "The national mission “MAHIR” supports startups in the sector of:", "Agriculture | Education | Power | Sports",
  "MAHIR = Mission on Advanced and High-Impact Research. The Ministry of Power and the Ministry of New and Renewable Energy began it in 2023 for new power technology.")
A(145, ECO, "B", "In India, inflation is controlled through the monetary policy framework by the:", "SBI | RBI | NABARD | SEBI",
  "The RBI's Monetary Policy Committee of six members sets the repo rate. The target for inflation is 4%, with 2% allowed on either side.")

# ---------------- REASONING ----------------
A(147, RD, "D", "Consider these statements:\nI. @ is younger than #, but older than & and %.\nII. # is the oldest.\nIII. & is older than %.\nQuestion: Who amongst &, %, @ and # is the youngest?", "The question can be answered by statement I only | The question can be answered by statements I and II together | The question can be answered by statements II and III together | The question can be answered by statements I and III together",
  "Statement I gives # older than @, and @ older than both & and %. So the youngest is & or %. Statement III settles it: & is older than %. So % is the youngest, from I and III.", k="stmt")
A(155, RD, "B", "Consider the two statements and the question:\nI. B is four ranks above A, and A is 31st from the bottom in a class of 40 students.\nII. C is two ranks above B and is 37th from the bottom.\nQuestion: What is the rank of B from the top?", "Statement I alone is not sufficient to answer the question | Statement II alone is not sufficient to answer the question | Either statement I alone or statement II alone is sufficient to answer the question | Both statements I and II are required to answer the question",
  "Statement I: B is 31 + 4 = 35th from the bottom, so 40 − 35 + 1 = 6th from the top. So I alone is enough. Statement II: B is 35th from the bottom, but the size of the class is not given. So II alone is not enough.", k="stmt")
A(156, RD, "A", "Consider the two statements and the question:\nI. Twice the weight of A is less than the weight of B or the weight of C.\nII. Twice the weight of C is greater than the weight of B or that of A.\nQuestion: Whose weight is the least?", "The weight of A is the least | The weight of B is the least | The weight of C is the least | It cannot be determined",
  "Read statement I as “less than B, and also less than C”. Then even 2 × A is less than both, so A is the lightest. The doubt: if “or” means only one of the two, the answer becomes “cannot be determined”.", k="stmt", c=True)
A(158, RA, "C", "EiHiiK is related to FiIiiL. In the same way, MiPiiS is related to:", "OiRiiU | LiOiiR | NiQiiT | PiSiiV",
  "Each capital letter moves one step ahead and the small i and ii stay: E→F, H→I, K→L. So M→N, P→Q, S→T.")
A(159, RA, "C", "12 : 157 :: 15 : ?", "215 | 230 | 241 | None of the above",
  "The rule is the square of the number, then the number and 1 added: 12² + 12 + 1 = 157. So 15² + 15 + 1 = 241.")
A(160, RA, "B", "Hepatology : Liver :: Mycology : ?", "Bacteria | Fungi | Virus | Archaea",
  "Hepatology is the study of the liver and mycology is the study of fungi. Bacteriology is for bacteria and virology for viruses.")
A(161, IG, "D", "Select the odd one out:", "Duncan Passage | Ten Degree Channel | Sombrero Channel | Nine Degree Channel",
  "The first three are among the Andaman and Nicobar Islands in the Bay of Bengal. The Nine Degree Channel is in the Arabian Sea, between Minicoy and the rest of Lakshadweep.", k="not")
A(162, RL, "B", "If every 5th letter of the English alphabet, counting from A, is deleted, which will be the last letter left?", "Y | Z | X | W",
  "The deleted letters are the 5th, 10th, 15th, 20th and 25th: E, J, O, T and Y. Z is the 26th letter, so it stays and is the last.")
A(163, RA, "D", "Rearrange the jumbled letters into meaningful words, then select the one different from the others:\n(i) DOMEERF\n(ii) KOTSOV\n(iii) UOHZNEHS\n(iv) AAAANNGGY", "DOMEERF | KOTSOV | UOHZNEHS | AAAANNGGY",
  "The words are FREEDOM, VOSTOK, SHENZHOU and GAGANYAAN: the first crewed spacecraft of the USA, the Soviet Union, China and India. The first three have carried people to space. Gaganyaan has not yet done so. The doubt: someone may pick FREEDOM as the odd one because it is also an ordinary word.", k="not", c=True)
A(164, RS, "A", "Find the missing number: 6, 10, 27, 104, ?", "515 | 315 | 415 | 215",
  "Multiply and subtract the same number, which grows by 1: 6 × 2 − 2 = 10, 10 × 3 − 3 = 27, 27 × 4 − 4 = 104. So 104 × 5 − 5 = 515.")
A(165, RL, "A", "Arrange the following words in the order of the English dictionary:\n(i) Culvert\n(ii) Caution\n(iii) Chaotic\n(iv) Champion", "(ii), (iv), (iii), (i) | (iv), (iii), (ii), (i) | (iii), (ii), (i), (iv) | (ii), (i), (iii), (iv)",
  "Caution (Ca), then Champion and Chaotic (Cha: m comes before o), then Culvert (Cu).", k="order")
A(166, RL, "D", "Ramu was walking with the granddaughter of the father of his mother's brother. With whom was Ramu walking?", "Mother | Granddaughter | Daughter | Cousin",
  "The father of his mother's brother is Ramu's grandfather (mother's father). A granddaughter of that man is Ramu's cousin.")
A(167, RL, "C", "In a 12-hour clock with hour and minute hands, the time shown in the mirror image is 5.25. Find the actual time:", "6.40 | 6.25 | 6.35 | 6.45",
  "Take the mirror time away from 11.60 (that is, 12 o'clock): 11.60 − 5.25 = 6.35.")

def _arrow(x1, x2, y):
    d = 1 if x2 > x1 else -1
    return '<path d="M%g %gH%g" stroke="#111" stroke-width="3" fill="none"/><path d="M%g %gl%g -6v12z" fill="#111"/>' % (x1, y, x2 - d * 9, x2, y, -d * 11)
def _panel(x, y, dirs, w=96):
    s = '<rect x="%g" y="%g" width="%g" height="%g" fill="#fff" stroke="#111" stroke-width="1.4"/>' % (x, y, w, w); n = len(dirs)
    for i, d in enumerate(dirs):
        yy = y + w * (i + 1) / (n + 1)
        s += _arrow(x + 12, x + w - 12, yy) if d == "r" else _arrow(x + w - 12, x + 12, yy)
    return s
def _t(x, y, t): return '<text x="%g" y="%g" font-size="16" font-family="IBM Plex Mono, monospace" text-anchor="middle" fill="#111">%s</text>' % (x, y, t)
F168 = ('<svg viewBox="0 0 560 290" role="img" aria-label="Four panels with 1, 2, 3 and 4 arrows, then a question mark. Four answer panels: A right and left; B left; C right, left, right, left, right; D left and right.">'
        + _panel(6, 6, "r") + _panel(116, 6, "rl") + _panel(226, 6, "rlr") + _panel(336, 6, "rlrl")
        + '<rect x="446" y="6" width="96" height="96" fill="none" stroke="#111" stroke-width="1.4" stroke-dasharray="4 4"/>' + _t(494, 60, "?")
        + '<path d="M6 130H554" stroke="#999" stroke-dasharray="2 4"/>'
        + "".join(_panel(x, 154, d) + _t(x + 48, 278, l) for x, d, l in ((22, "rl", "A"), (162, "l", "B"), (302, "rlrlr", "C"), (442, "lr", "D"))) + "</svg>")
A(168, RS, "C", "Which figure comes next in the series?", "Figure A | Figure B | Figure C | Figure D",
  "Each panel has one arrow more: 1, 2, 3, 4. The arrows go right, left, right, left, always starting with right. So the next panel has five arrows: right, left, right, left, right.", k="fig", f=F168)
F169 = ('<svg viewBox="0 0 320 190" role="img" aria-label="A rectangle with both diagonals, one horizontal middle line and one vertical middle line, all meeting at the centre">'
        '<path d="M20 15H300V175H20ZM20 15L300 175M300 15L20 175M20 95H300M160 15V175" fill="none" stroke="#111" stroke-width="1.8" stroke-linejoin="round"/></svg>')
A(169, RS, "C", "How many triangles are there in the figure?", "12 | 14 | 16 | 18",
  "The lines cut the rectangle into 8 small triangles. Two small ones side by side make 4 more, each standing on one full side of the rectangle. Each diagonal gives 2 half-rectangles, so 4 more. 8 + 4 + 4 = 16.", k="fig", f=F169)
A(170, RA, "D", "Choose the odd one out:", "JK 21 | BT 22 | QZ 43 | AE 10",
  "Add the places of the two letters. J + K = 10 + 11 = 21, B + T = 2 + 20 = 22, Q + Z = 17 + 26 = 43. But A + E = 1 + 5 = 6, not 10.", k="not")

# ---------------- MATHS ----------------
A(171, MR, "A", "The average of five consecutive odd numbers is 31. Four is added to each of the first three numbers and six is subtracted from each of the other two. Find the new average:", "31 | 32 | 33 | 34",
  "Added: 3 × 4 = 12. Taken away: 2 × 6 = 12. The total does not change, so the average is still 31.")
A(172, MR, "A", "If W1 : W2 = 10 : 9 and W1 : W3 = 10 : 7, then W2 : W3 is:", "9 : 7 | 7 : 9 | 6 : 16 | None of the above",
  "W1 is 10 in both ratios, so W2 = 9 and W3 = 7. The ratio is 9 : 7.")
A(173, MP, "A", "The price of an article was first increased by 10% and then by 20%. If the final price is ₹33, the original price was:", "₹25 | ₹30 | ₹20 | ₹15",
  "Original × 1.1 × 1.2 = 33, so original = 33 ÷ 1.32 = ₹25.")
A(174, MP, "C", "Boyonika gives successive discounts of 10%, 20% and 30% on a single purchase. This equals a single discount of:", "60% | 50.4% | 49.6% | None of the above",
  "On ₹100 the buyer pays 100 × 0.9 × 0.8 × 0.7 = ₹50.40. The discount is 100 − 50.4 = 49.6%. Trap: 50.4% is what is paid, not the discount.")
A(175, MP, "A", "For which compounding period are simple interest and compound interest always equal?", "First | Second | Third | Fourth",
  "In the first period there is no earlier interest to earn interest on. The two become different from the second period.")
A(176, MR, "B", "A's present age is 4 times his daughter's age and 2/3 of his mother's present age. The sum of the three present ages is 121 years. The difference between the present ages of A's mother and daughter is:", "45 years | 55 years | 35 years | Cannot be determined",
  "Let the daughter be d. Then A = 4d and the mother = 4d × 3/2 = 6d. So 11d = 121 and d = 11. Mother 66, daughter 11, difference 55.")
A(177, MN, "A", "Find the missing term:\n(x² − 4)/(x + 5) ÷ ?/(x + 5) = x − 2", "x + 2 | x + 3 | x + 4 | None of the above",
  "The two (x + 5) cancel, so (x² − 4) ÷ ? = x − 2. Since x² − 4 = (x − 2)(x + 2), the missing term is x + 2.")
A(178, MR, "B", "The average of X1, X2 and X3 is 14. Twice the sum of X2 and X3 is 30. Find X1:", "26 | 27 | 25 | None of the above",
  "The sum of the three is 14 × 3 = 42. X2 + X3 = 30 ÷ 2 = 15. So X1 = 42 − 15 = 27.")
A(179, MT, "D", "How many degrees does the hour hand of a clock turn when it moves from 7 o'clock to 3 o'clock?", "200 degrees | 210 degrees | 220 degrees | 240 degrees",
  "From 7 to 3 is 8 hours. The hour hand turns 30° in an hour, so 8 × 30 = 240°.")
A(180, MN, "B", "A Plant Lovers' Association has 210 members, 2/3 of whom are men. Of the women, 9 are unmarried. The number of married women members is:", "60 | 61 | 70 | 140",
  "Women = 1/3 of 210 = 70. Married women = 70 − 9 = 61.")
A(181, MN, "C", "If X = −3, then X³ − X² − X − 1 is:", "−21 | 21 | −34 | 34",
  "X³ = −27, X² = 9 and −X = +3. So −27 − 9 + 3 − 1 = −34.")
A(182, MT, "B", "The volume of water in a tub doubles every 15 minutes. If 60 minutes are needed to fill it completely, how much time is needed to fill half of it?", "30 minutes | 45 minutes | 60 minutes | None of the above",
  "The water doubles in the last 15 minutes, so the tub was half full 15 minutes before the end: 60 − 15 = 45 minutes.")
A(183, MN, "D", "How many times does the digit 4 appear in the numbers from 401 to 600?", "134 | 135 | 136 | 139",
  "Hundreds place: 401 to 499 = 99 times. Tens place: 440 to 449 and 540 to 549 = 20 times. Units place: 404, 414 … 594 = 20 times. Total 99 + 20 + 20 = 139.")
A(184, MN, "A", "The HCF of two numbers is 1/4 of their LCM. If the product of the two numbers is 900, their HCF is:", "15 | 20 | 25 | None of the above",
  "HCF × LCM = product of the numbers. With HCF = h and LCM = 4h, 4h² = 900, so h² = 225 and h = 15.")
A(185, MT, "A", "Horse 1 and Horse 2 run at 20 and 22 km per hour. Horse 2 is 100 metres behind Horse 1. How much time will Horse 2 take to reach Horse 1?", "Three minutes | Four minutes | Five minutes | Six minutes",
  "Horse 2 gains 22 − 20 = 2 km in an hour, that is 2,000 metres in 60 minutes. So it gains 100 metres in 3 minutes.")
A(186, MT, "C", "Inlet 1 can fill an empty tank in 3 hours and Inlet 2 in 4 hours. An outlet can empty the tank in 3 hours. If all three are opened together, the tank will be full in:", "2 hours | 3 hours | 4 hours | 5 hours",
  "In one hour: 1/3 + 1/4 − 1/3 = 1/4 of the tank. Inlet 1 and the outlet cancel each other. So it takes 4 hours.")
A(187, MR, "A", "The average age of 5 students increases by 1 year when one of them, aged 8 years, is replaced by a new student. The age of the new student is:", "13 years | 11 years | 9 years | 7 years",
  "The total rises by 5 × 1 = 5 years. So the new student is 8 + 5 = 13 years old.")
A(188, MP, "A", "At 10% compound interest per annum, in how many years will ₹2,000 become ₹2,662?", "3 years | 3.5 years | 4 years | 4.5 years",
  "2,662 ÷ 2,000 = 1.331 = 1.1 × 1.1 × 1.1. So it takes 3 years.")
A(189, MP, "A", "If 135 is 15% of a number, then 20% of the same number is:", "180 | 160 | 380 | 270",
  "15% is 135, so 5% is 45 and 20% is 45 × 4 = 180.")
A(190, MR, "C", "The ratio of two numbers is 3 : 2 and the difference of their squares is 45. The numbers are:", "9 and 2 | 9 and 3 | 9 and 6 | 9 and 5",
  "(3x)² − (2x)² = 5x² = 45, so x = 3. The numbers are 9 and 6. Quick way: only 9 : 6 is 3 : 2.")
A(191, MR, "D", "The ratios of water and milk in 3 containers of equal size are 1 : 2, 2 : 3 and 3 : 4. If all the containers are mixed, the ratio of water to milk will be:", "193 : 122 | 190 : 102 | 180 : 130 | 122 : 193",
  "Water = 1/3 + 2/5 + 3/7 = (35 + 42 + 45)/105 = 122/105. Milk = 3 − 122/105 = 193/105. So water : milk = 122 : 193. Quick way: every container has less water than milk, and only the last option has that.")
A(192, MP, "C", "A product is sold for ₹8,00,000 at a loss of 5%. Its purchase price is:", "₹8,40,000 | ₹8,41,000 | ₹8,42,105 | ₹8,39,100",
  "The selling price is 95% of the cost. 8,00,000 ÷ 0.95 = ₹8,42,105 (nearly). Trap: adding 5% to 8,00,000 gives 8,40,000, which is wrong.")
A(193, MP, "A", "In an exhibition, a product is marked 20% above the cost price. After a discount, the profit is 8%. The discount percentage is:", "10 | 12 | 8 | 6",
  "Let the cost be 100. The marked price is 120 and the selling price is 108. The discount is 12 on 120 = 10%.")
A(194, MT, "B", "12 persons working 6 hours a day complete a job in 5 days. The same 12 persons working 5 hours a day will complete it in:", "5 days | 6 days | 7 days | 8 days",
  "The job needs 6 × 5 = 30 hours of the group. At 5 hours a day that is 30 ÷ 5 = 6 days.")
A(195, MT, "A", "In a T20 cricket match, the run rate for the first 5 overs is 6. If the target is 180, the run rate needed in the remaining overs is:", "10 | 12 | 15 | None of the above",
  "Runs made = 5 × 6 = 30. Runs left = 150 in 15 overs, so 10 runs an over.")

LEFT_OUT = [1, 2, 3, 4, 7, 9] + list(range(12, 20)) + [29] + list(range(71, 81)) + [104, 105, 111, 117, 146] + list(range(148, 155)) + [157] + list(range(196, 201))

META = dict(paper="ga", title="SI 2026 · Paper II", masthead="SI 2026 Paper II", key="si-2026-paper2", out="pyq/si-2026-paper-2.html",
    minutes=140, seed=2, order="given", date="30 Dec 2026", heading="SI PYQ · Odisha Police Sub-Inspector · General Studies",
    tagline="The real Odisha Police SI paper<br>of <b>26 December 2026</b>:<br>the 157 questions in the ASO syllabus.",
    intro=["This is Paper II (General Studies) of the Odisha Police Sub-Inspector exam, held on 26 December 2026 by the Odisha Uniformed Services Staff Selection Commission. The real paper had 200 questions and 180 minutes. This page keeps the 157 that fit the ASO syllabus: 117 on general awareness, 15 on reasoning and 25 on maths. Sets A, B, C and D had the same questions, so this one page covers all four.",
           "The 43 questions left out are on using a computer (19), ancient and medieval history (10), statements and arguments (9), crops and textiles (4) and sayings of scientists (1). The time is cut to match: 140 minutes.",
           "The Commission has not given out its answer key yet. The answers here are ours. Three of them could go another way and carry a Check tag. Each reason ends with the question number in booklet Set A, so you can compare with the official key when it comes."],
    extra_labels=[RD, RA, RS, RL, MP, MR, MT, MN],
    bpnote={NEWS: "2026 sports, awards, trade", SCI: "inventions, daily science, space, AI", RS: "2 with figures"},
    weights_note="Counts are of the 157 questions kept. The facts and the options are the printed ones. Only the English, the spelling and the punctuation were tidied.",
    footer="SI PYQ · Odisha Police Sub-Inspector exam, Paper II, 26 December 2026 · page made on 30 December 2026. No official key was out on that day.")

if __name__ == "__main__":
    assert len(Q) == 157 and len(set(KEPT)) == 157 and KEPT == sorted(KEPT)
    assert sorted(KEPT + LEFT_OUT) == list(range(1, 201)), "every printed question is either kept or left out, once"
    assert [q["a"] for q in Q].count(None) == 0
    n = sum(1 for q in Q if not q["s"].startswith(("Reasoning", "Maths"))); print("GA", n, "| reasoning", sum(q["s"].startswith("Reasoning") for q in Q), "| maths", sum(q["s"].startswith("Maths") for q in Q))
    build(META, Q)
