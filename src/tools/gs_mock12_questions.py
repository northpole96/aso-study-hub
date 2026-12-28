# GS Mock 12: exam-level paper (user, 28 Dec 2026: Mock 10 repeated too much, Mock 11 was too hard; wants the pattern and
# difficulty of the 2021 and 2025 papers). All 200 questions of 2021 and 2025 were graded easy / medium / hard by hand
# (average 28 / 50 / 22) and this paper follows that split, the subject counts and the question types of those two papers.
# LEVEL holds one tag per question: (difficulty E/M/H, 1 if its small topic was asked in 2015-2025).
# Two exact past questions (src). News facts checked on the web on 28 Dec 2026. First option is right unless a is given.

S12 = ["Only 1", "Only 2", "Both 1 and 2", "Neither 1 nor 2"]
S3 = ["Only 1 and 2", "Only 2 and 3", "Only 1 and 3", "1, 2 and 3"]
def M(a, b, c, d):
    return "a-%d, b-%d, c-%d, d-%d" % (a, b, c, d)

META = dict(
    paper="ga",
    title="ASO GS Mock 12",
    hub_title="GS Mock 12 · level of the 2021 and 2025 papers",
    masthead="GS Mock 12",
    heading="General Awareness Paper I · Exam level",
    tagline="100 questions with the <b>pattern and difficulty</b><br>of the <b>2021 and 2025</b> papers.",
    key="aso-gs-mock-2027-12",
    code="GS12",
    out="ga/mocks/gs-mock-12.html",
    minutes=90,
    seed=20270312,
    order="mixed",
    date="28 Dec 2026",
    intro=[
        "This mock copies the level of the real papers. All 200 questions of 2021 and 2025 were first graded as easy, medium or hard. On average a real paper has about 28 easy, 50 medium and 22 hard questions, and this mock has the same split.",
        "A little more than half of the questions are on small topics that OPSC has asked before, such as NHRC, amendments, Congress sessions and world days, but from a new side. The rest are new. Two questions are exact past questions, because the real paper also repeats one or two.",
    ],
    weights_note="Subject counts and question types are the average of the 2021 and 2025 papers: 10 statement questions, 6 match-the-lists, 2 arrange-in-order, 14 “which is not correct” and 68 plain questions.",
)

Q, LEVEL = [], []
def add(d, old, s, q, o, e, k="one", n=False, c=False, a=None, **x):
    r = dict(s=s, q=q, o=o, e=e, k=k, n=n, c=c, a=a); r.update(x); Q.append(r); LEVEL.append((d, old))

GN, HI, PO, GO, EC, IN = "General News", "Modern History", "Polity", "Governance", "Economy", "Institutions"
DE, WG, IG, OD, EN, SC = "Defence", "World Geography", "India Geography", "Odisha", "Environment", "Science & Tech"

# ------------------------------------------------------------------ Polity (16)
add("M", 1, PO, "By which Constitutional Amendment did Sikkim become a full State of India?",
    ["36th Amendment Act", "35th Amendment Act", "42nd Amendment Act", "52nd Amendment Act"],
    "The 36th Amendment (1975) made Sikkim the 22nd State of India. One year before, the 35th Amendment had made it only an 'associate State', and this is the trap. The 42nd (1976) added the Fundamental Duties and the 52nd (1985) brought the anti-defection law. OPSC asked about an amendment in 2018, 2021 and 2025.")
add("E", 1, PO, "In which case did the Supreme Court hold that the Preamble is a part of the Constitution?",
    ["Kesavananda Bharati case", "Golaknath case", "A. K. Gopalan case", "Minerva Mills case"],
    "The Kesavananda Bharati case (1973) said that the Preamble is a part of the Constitution, and it also gave the idea of the 'basic structure'. Earlier, in the Berubari case (1960), the Court had said it was not a part. The Preamble has been amended only once, by the 42nd Amendment (1976).")
add("M", 1, PO, "Which one of the following is NOT a Directive Principle of State Policy?",
    ["Safeguarding public property", "Free legal aid to the poor", "Workers' share in the management of industries", "Separation of the judiciary from the executive"],
    "Safeguarding public property and giving up violence is a Fundamental Duty of citizens under Article 51A. The other three are Directive Principles, which tell the State what to do: free legal aid (Article 39A), workers in management (43A) and separation of the judiciary from the executive (50).", k="not")
add("M", 1, PO, "The National Human Rights Commission cannot look into a complaint if the event took place more than",
    ["one year ago", "six months ago", "three years ago", "five years ago"],
    "The Protection of Human Rights Act, 1993 fixes a limit of one year from the date of the event. The Commission can only advise the government; it cannot punish anyone. Its Chairperson holds office for 3 years or until the age of 70. NHRC came in the 2018, 2021 and 2025 papers.")
add("M", 1, PO, "The provision for a joint sitting of the two Houses of Parliament was borrowed from the Constitution of",
    ["Australia", "Canada", "Ireland", "the United States of America"],
    "Joint sitting (Article 108) and the Concurrent List both came from Australia. Canada gave the strong Centre and residuary powers, Ireland the Directive Principles and the nomination of Rajya Sabha members, and the USA the Fundamental Rights and judicial review. OPSC asked a borrowed feature in 2021 and in 2025.")
add("E", 1, PO, "How many members are in Finance Commission?",
    ["A chairman and four other members", "A chairman and two other members", "A chairman and three other members", "A chairman and five other members"],
    "Article 280 provides for a Finance Commission of a chairman and four other members, set up every five years by the President. It tells how taxes should be shared between the Centre and the States. The 16th Finance Commission, headed by Arvind Panagariya, covers 2026 to 2031.", src="2021 Q43")
add("E", 0, PO, "Who summons the two Houses of Parliament to meet for a session?",
    ["The President of India", "The Prime Minister of India", "The Speaker of the Lok Sabha", "The Vice-President of India"],
    "Under Article 85, the President summons and prorogues (ends the session of) the Houses and can dissolve the Lok Sabha. The gap between two sessions cannot be more than six months. The Speaker or the Chairman can only adjourn a sitting, which means to stop it for some time.")
add("H", 1, PO, "Who called the Constitution of India 'a lawyer's paradise'?",
    ["Sir Ivor Jennings", "Sir Ernest Barker", "Granville Austin", "K. C. Wheare"],
    "Ivor Jennings said this because the Constitution is long and full of legal detail. The other names have their own lines: Ernest Barker called the Preamble the 'keynote' (asked in 2025), Granville Austin called the Constitution 'first and foremost a social document', and K. C. Wheare called India 'quasi-federal'.")
add("M", 0, PO, "Which Article of the Constitution deals with disputes over the waters of inter-State rivers?",
    ["Article 262", "Article 263", "Article 280", "Article 300A"],
    "Under Article 262, Parliament passed the Inter-State River Water Disputes Act, 1956. The Mahanadi dispute between Odisha and Chhattisgarh went to a tribunal under this law. Article 263 is about the Inter-State Council, 280 the Finance Commission and 300A the right to property.")
add("E", 1, PO, "Which of the following is NOT a Fundamental Right at present?",
    ["Right to Property", "Right to Equality", "Right against Exploitation", "Right to Constitutional Remedies"],
    "The 44th Amendment (1978) removed the Right to Property from the Fundamental Rights. It is now only a legal right under Article 300A. Six Fundamental Rights remain. Dr. Ambedkar called the Right to Constitutional Remedies (Article 32) the 'heart and soul' of the Constitution.", k="not")
add("M", 1, PO, "Which one of the following languages was added to the Eighth Schedule by the 92nd Amendment Act, 2003?",
    ["Santhali", "Sindhi", "Konkani", "Nepali"],
    "The 92nd Amendment added four languages: Bodo, Dogri, Maithili and Santhali. Sindhi was added in 1967 (21st Amendment), and Konkani, Manipuri and Nepali in 1992 (71st Amendment). The Schedule now has 22 languages. Odia has been there from the beginning.")
add("M", 1, PO, "Consider the following statements about a National Emergency:\n1. It can be declared on the ground of war, external aggression or armed rebellion.\n2. Articles 20 and 21 stay in force during such an Emergency.\n3. Parliament must approve it within two months.\nWhich of the above statements are correct?",
    S3, "Parliament must approve a National Emergency (Article 352) within one month, so statement 3 is wrong. Two months is the limit for President's Rule (356) and Financial Emergency (360). The 44th Amendment put 'armed rebellion' in place of 'internal disturbance' and protected Articles 20 and 21.", k="stmt", a=0)
add("E", 1, PO, "Consider the following statements about the Governor of a State:\n1. The Governor is elected by the members of the State Legislature.\n2. A person must be at least 35 years old to become a Governor.\n3. The same person can be the Governor of two or more States.\nWhich of the above statements are correct?",
    S3, "The Governor is appointed by the President (Article 155), so statement 1 is wrong. The minimum age is 35 years, the same as for the President and the Vice-President. The 7th Amendment (1956) allowed one person to be the Governor of two or more States.", k="stmt", a=1)
add("E", 0, PO, "Which one of the following statements about the Lok Sabha is NOT correct?",
    ["Its Speaker is appointed by the President", "Its normal term is five years", "The minimum age to be its member is 25 years", "Its quorum is one-tenth of its total members"],
    "The members of the Lok Sabha elect their own Speaker (Article 93). The President appoints only a pro tem Speaker for the first sitting. The minimum age is 25 years for the Lok Sabha and 30 years for the Rajya Sabha and a Legislative Council.", k="not")
add("M", 0, PO, "In 2026 Parliament raised the number of judges of the Supreme Court by an ordinary law. Which Article gives it this power?",
    ["Article 124", "Article 126", "Article 129", "Article 143"],
    "Article 124(1) says that Parliament may by law fix a larger number of judges. The new strength is 38 with the Chief Justice; before that it was 34. Article 126 is about an acting Chief Justice, 129 makes the Court a 'court of record' and 143 lets the President ask for its advice.", n=True)
add("M", 0, PO, "Match the committees of the Constituent Assembly with their chairmen:\na. Drafting Committee\nb. Union Constitution Committee\nc. Provincial Constitution Committee\nd. Steering Committee\n1. Sardar Vallabhbhai Patel\n2. Dr. Rajendra Prasad\n3. Dr. B. R. Ambedkar\n4. Jawaharlal Nehru",
    [M(3, 4, 1, 2), M(3, 1, 4, 2), M(3, 4, 2, 1), M(2, 4, 1, 3)],
    "Nehru headed the committees about the Union (Union Constitution, Union Powers, States). Patel headed the Provincial Constitution Committee and the Advisory Committee on Fundamental Rights and Minorities. Rajendra Prasad headed the Steering Committee and the Rules of Procedure Committee.", k="match")

# ------------------------------------------------------------------ Modern History (12)
add("M", 1, HI, "Who was the Viceroy of India at the time of the Jallianwala Bagh massacre?",
    ["Lord Chelmsford", "Lord Hardinge II", "Lord Reading", "Lord Irwin"],
    "The massacre took place at Amritsar on 13 April 1919, when Lord Chelmsford was Viceroy (1916 to 1921). The Rowlatt Act and the Government of India Act, 1919 also belong to his time. Hardinge II came before him. Reading came after him, and then Irwin, in whose time the Dandi March took place.")
add("E", 1, HI, "The only session of the Indian National Congress presided over by Mahatma Gandhi was held at",
    ["Belgaum", "Faizpur", "Allahabad", "Karachi"],
    "Gandhi presided over the Belgaum session in 1924. Faizpur (1936, president Nehru) was the first session held in a village. Karachi (1931, president Sardar Patel) passed the resolution on Fundamental Rights, asked in 2025.", src="2018 Q88")
add("M", 1, HI, "The Supreme Court at Calcutta was set up under which Act?",
    ["The Regulating Act, 1773", "Pitt's India Act, 1784", "The Charter Act, 1813", "The Charter Act, 1833"],
    "The Regulating Act, 1773 made Warren Hastings the first Governor-General of Bengal and set up the Supreme Court at Calcutta in 1774, with Sir Elijah Impey as its first Chief Justice. Pitt's India Act created the Board of Control. The Charter Act of 1813 set aside money for education, and the Act of 1833 made the Governor-General of Bengal the Governor-General of India.")
add("E", 1, HI, "Which one of the following pairs of book and author is NOT correct?",
    ["Anandamath - Rabindranath Tagore", "Gita Rahasya - Bal Gangadhar Tilak", "India Wins Freedom - Maulana Abul Kalam Azad", "The Indian Struggle - Subhas Chandra Bose"],
    "Anandamath (1882) was written by Bankim Chandra Chattopadhyay, and 'Vande Mataram' comes from it. Tagore wrote Gitanjali and Gora. Tilak wrote Gita Rahasya in Mandalay jail. OPSC asked about books of leaders in 2015 (Annihilation of Caste) and 2021 (Hind Swaraj).", k="not")
add("M", 1, HI, "Who wrote 'Eighteen Fifty-Seven', the official history of the Revolt of 1857 brought out by the Government of India?",
    ["S. N. Sen", "R. C. Majumdar", "V. D. Savarkar", "Bipan Chandra"],
    "Surendra Nath Sen wrote it for the hundred years of the Revolt, in 1957. R. C. Majumdar wrote his own book in the same year and said the Revolt was neither the first, nor national, nor a war of independence. V. D. Savarkar had called it the 'First War of Indian Independence' in 1909. The Revolt began at Meerut on 10 May 1857.")
add("H", 1, HI, "Which body was set up in 1906, during the Swadeshi Movement, to give education on national lines and under Indian control?",
    ["National Council of Education", "Deccan Education Society", "Servants of India Society", "Indian Association"],
    "The National Council of Education opened the Bengal National College at Calcutta with Aurobindo Ghose as its Principal. The Deccan Education Society (1884) started Fergusson College at Poona. Gokhale founded the Servants of India Society in 1905, and Surendranath Banerjea and Ananda Mohan Bose the Indian Association in 1876.")
add("M", 1, HI, "Arrange the following events in the correct order of time:\ni. Kheda Satyagraha\nii. Chauri Chaura incident\niii. Champaran Satyagraha\niv. Jallianwala Bagh massacre",
    ["iii, i, iv, ii", "i, iii, iv, ii", "iii, iv, i, ii", "i, iii, ii, iv"],
    "Champaran (1917) was Gandhi's first satyagraha in India, against the forced growing of indigo. Kheda followed in 1918, Jallianwala Bagh in April 1919 and Chauri Chaura in February 1922. After Chauri Chaura, Gandhi stopped the Non-Cooperation Movement.", k="order")
add("M", 0, HI, "Match the revolutionary events with the persons linked with them:\na. Kakori train action\nb. Chittagong Armoury Raid\nc. Muzaffarpur bomb case\nd. Central Assembly bomb case\n1. Khudiram Bose\n2. Batukeshwar Dutt\n3. Surya Sen\n4. Ram Prasad Bismil",
    [M(4, 3, 1, 2), M(4, 1, 3, 2), M(3, 4, 1, 2), M(2, 3, 1, 4)],
    "Muzaffarpur was in 1908 (Khudiram Bose and Prafulla Chaki), Kakori in 1925 (Bismil, Ashfaqullah Khan), the Assembly bomb in 1929 (Bhagat Singh and Batukeshwar Dutt) and Chittagong in 1930 (Surya Sen, called 'Masterda').", k="match")
add("M", 1, HI, "Which of the following statements about Madhusudan Das are true?\ni. He was the first graduate of Odisha.\nii. He was the leading founder of the Utkal Sammilani (1903).\niii. He started the newspaper 'The Samaja'.\niv. He set up the Utkal Tannery at Cuttack.",
    ["i, ii and iv", "i and iii", "ii, iii and iv", "i, ii and iii"],
    "The Samaja was started in 1919 by Gopabandhu Das, not by Madhusudan Das. Do not mix the two: Madhusudan Das is 'Utkal Gourab' and Gopabandhu Das is 'Utkalmani'. The Utkal Sammilani asked for one province for all Odia-speaking areas, which came in 1936. In 2025 OPSC asked this kind of question on Lala Lajpat Rai.", k="stmt")
add("H", 1, HI, "Which one of the following is NOT a correct pair of ruler and State?",
    ["Suraj Mal - Rohilkhand", "Martanda Varma - Travancore", "Saadat Khan - Awadh", "Murshid Quli Khan - Bengal"],
    "Suraj Mal was the great Jat ruler of Bharatpur. Rohilkhand was the land of the Rohilla Afghans. Saadat Khan started the line of the Nawabs of Awadh, and Murshid Quli Khan made Bengal almost independent of Delhi. The 2021 paper had two questions of this kind.", k="not")
add("M", 0, HI, "Who led the Rampa Rebellion of 1922-24 in the Andhra hills?",
    ["Alluri Sitarama Raju", "Komaram Bheem", "Birsa Munda", "Laxman Naik"],
    "Alluri Sitarama Raju led the hill people against the forest laws of the British and was killed in 1924. Birsa Munda led the Ulgulan of 1899-1900 near Ranchi. Komaram Bheem fought the Nizam's officers. Laxman Naik of Koraput, Odisha, was hanged in 1943 after the Quit India Movement.")
add("H", 1, HI, "In the Mahalwari System of land revenue, what does the word 'mahal' mean?",
    ["A village or an estate", "A single field of a peasant", "The palace of a zamindar", "A yearly rent in cash"],
    "In this system the tax was fixed for the whole village or estate, and its people were together responsible for paying it. It was used in the North-Western Provinces, the Punjab and parts of central India. In the Ryotwari System (asked in 2025) each peasant paid directly, and in the Permanent Settlement the zamindar paid.")

# ------------------------------------------------------------------ Defence (12)
add("H", 1, DE, "In which State was the 13th edition of 'Khanjar', the joint exercise of India and Kyrgyzstan, held in February 2026?",
    ["Assam", "Uttarakhand", "Himachal Pradesh", "Rajasthan"],
    "It was held at Misamari in Assam from 4 to 17 February 2026. Khanjar is an exercise of the special forces of the two countries, and the two take turns as host. Other Central Asian partners: Dustlik with Uzbekistan and Kazind with Kazakhstan.", n=True)
add("M", 1, DE, "Match the naval exercises with India's partner countries:\na. Varuna\nb. SIMBEX\nc. Naseem Al Bahr\nd. Konkan\n1. United Kingdom\n2. Singapore\n3. Oman\n4. France",
    [M(4, 2, 3, 1), M(4, 3, 2, 1), M(1, 2, 3, 4), M(3, 2, 4, 1)],
    "Varuna is with France, SIMBEX with Singapore, Naseem Al Bahr ('sea breeze') with Oman and Konkan with the United Kingdom. Two more to know: SLINEX with Sri Lanka and JIMEX with Japan.", k="match")
add("E", 1, DE, "Who is the present Chief of the Naval Staff of India?",
    ["Admiral Krishna Swaminathan", "Admiral Dinesh K. Tripathi", "Admiral R. Hari Kumar", "Admiral Karambir Singh"],
    "He took over from Admiral Dinesh K. Tripathi on 31 May 2026. The same year General N. S. Raja Subramani became the Chief of Defence Staff, General Dhiraj Seth the Army Chief and Air Chief Marshal Ashutosh Dixit the Air Chief. The 2021 paper asked for the 'present Chief of Air Staff'.", n=True)
add("M", 1, DE, "Consider the following statements about the Central Reserve Police Force (CRPF):\n1. It was raised in 1939 as the Crown Representative's Police.\n2. It works under the Ministry of Defence.\n3. CoBRA is its special unit for jungle warfare.\nWhich of the above statements are correct?",
    S3, "The CRPF works under the Ministry of Home Affairs, like all the Central Armed Police Forces. It is the largest of them and got its present name in 1949. The border forces are the BSF for Pakistan and Bangladesh, ITBP for China (asked in 2025), SSB for Nepal and Bhutan, and Assam Rifles for Myanmar.", k="stmt", a=2)
add("E", 0, DE, "Consider the following statements about the BrahMos missile:\n1. It was developed jointly by India and Russia.\n2. Its name comes from the rivers Brahmaputra and Moskva.\nWhich of the above statements is/are correct?",
    S12, "Both are correct. BrahMos is a supersonic cruise missile that flies at almost three times the speed of sound. It can be fired from land, ships, submarines and aircraft. The Philippines was the first foreign buyer.", k="stmt", a=2)
add("M", 0, DE, "Consider the following statements about INS Aridhaman, commissioned in April 2026:\n1. It is a nuclear-powered ballistic missile submarine.\n2. It is the first submarine of the Arihant class.\nWhich of the above statements is/are correct?",
    S12, "INS Aridhaman is the third of its class. INS Arihant was the first and INS Arighaat (2024) the second. These submarines carry nuclear missiles and stay hidden under the sea, so India can hit back even if it is attacked first.", k="stmt", a=0, n=True)
add("M", 0, DE, "Nyoma, one of the highest airfields in the world and used by the Indian Air Force, is in",
    ["Ladakh", "Sikkim", "Arunachal Pradesh", "Himachal Pradesh"],
    "Nyoma is in eastern Ladakh, at a height of about 13,700 feet and close to the Line of Actual Control with China. Daulat Beg Oldie, still higher, is also in Ladakh. The Siachen Glacier, the highest battlefield, lies in the same Union Territory.")
add("E", 1, DE, "Who was the first person to be awarded the Param Vir Chakra?",
    ["Major Somnath Sharma", "Major Shaitan Singh", "Captain Vikram Batra", "Havildar Abdul Hamid"],
    "Major Somnath Sharma of the Kumaon Regiment got it after his death in the battle of Badgam, near Srinagar, in November 1947. Shaitan Singh got it for Rezang La (1962), Abdul Hamid for the 1965 war and Vikram Batra for Kargil (1999). Nirmal Jit Singh Sekhon is the only winner from the Air Force, asked in 2021.")
add("H", 1, DE, "'Project Vartak' of the Border Roads Organisation builds and looks after roads mainly in",
    ["Arunachal Pradesh", "Ladakh", "Sikkim", "Mizoram"],
    "Vartak is one of the oldest projects of the BRO and works in western Arunachal Pradesh and nearby Assam. It built the Sela Tunnel, asked in 2021. Other projects: Himank in Ladakh, Beacon in Kashmir, Swastik in Sikkim and Pushpak in Mizoram.")
add("H", 0, DE, "'Operation Him Setu', carried out by the Indian Army in April 2026, rescued tourists stranded in",
    ["North Sikkim", "Lahaul and Spiti", "Kedarnath", "Tawang"],
    "Landslides cut the road near Lachen in North Sikkim. The Army brought out more than 1,300 tourists within about two days. In 2025 OPSC asked the same kind of question about 'Operation Zindagi' (the Silkyara tunnel in Uttarakhand).", n=True)
add("M", 0, DE, "Which one of the following is NOT a submarine of the Indian Navy?",
    ["INS Visakhapatnam", "INS Kalvari", "INS Khanderi", "INS Vagsheer"],
    "INS Visakhapatnam is a guided missile destroyer of Project 15B. Kalvari, Khanderi and Vagsheer are three of the six Scorpene submarines made at Mazagon Dock, Mumbai, with French help (Project 75). Vagsheer is the sixth and last.", k="not")
add("M", 1, DE, "'Tiger Triumph', a disaster relief exercise of all the three services, is held between India and",
    ["the United States of America", "the United Kingdom", "Australia", "Japan"],
    "Tiger Triumph is with the USA and is held on the east coast near Visakhapatnam. Other exercises with the USA are Yudh Abhyas (Army), Vajra Prahar (special forces) and Cope India (Air Force). Austrahind is with Australia and Dharma Guardian with Japan.")

# ------------------------------------------------------------------ General News (9)
add("M", 1, GN, "National Handloom Day is observed in India every year on",
    ["7 August", "29 August", "31 October", "11 November"],
    "The day recalls the start of the Swadeshi Movement at Calcutta on 7 August 1905. It has been observed since 2015. The other dates: 29 August is National Sports Day, 31 October National Unity Day and 11 November National Education Day.")
add("M", 0, GN, "What was the theme of the International Day of Yoga, 2026?",
    ["Yoga for Healthy Ageing", "Yoga for One Earth, One Health", "Yoga for Self and Society", "Yoga for Vasudhaiva Kutumbakam"],
    "The day is kept on 21 June, and in 2026 the main event was at Kolkata. 'One Earth, One Health' was the theme of 2025, 'Self and Society' of 2024 and 'Vasudhaiva Kutumbakam' of 2023. OPSC sometimes asks the theme of the year before, so learn the last two.", n=True)
add("H", 0, GN, "Who was chosen for the 60th Jnanpith Award, announced in March 2026?",
    ["R. Vairamuthu", "Vinod Kumar Shukla", "Rambhadracharya", "Damodar Mauzo"],
    "R. Vairamuthu is a Tamil poet and film song writer. The 59th award went to the Hindi writer Vinod Kumar Shukla, and the 58th was shared by Gulzar and Rambhadracharya. From Odisha, Gopinath Mohanty, Sachidananda Routray, Sitakant Mahapatra and Pratibha Ray have won it.", n=True)
add("E", 0, GN, "Who became the Prime Minister of Nepal in March 2026?",
    ["Balendra Shah", "K. P. Sharma Oli", "Sushila Karki", "Pushpa Kamal Dahal"],
    "Balendra Shah, a former Mayor of Kathmandu, won with the Rastriya Swatantra Party. Before him, Sushila Karki led the interim government that was formed after the youth protests of September 2025, when K. P. Sharma Oli resigned.", n=True)
add("M", 0, GN, "Which organisation did the United States of America formally leave on 22 January 2026?",
    ["World Health Organization", "World Trade Organization", "International Labour Organization", "World Intellectual Property Organization"],
    "The USA had given one year's notice in January 2025. It said that the WHO had handled the COVID-19 pandemic badly. The WHO was founded on 7 April 1948, has its headquarters at Geneva, and 7 April is World Health Day.", n=True)
add("E", 0, GN, "Which State of India was officially given a new name in August 2026?",
    ["Kerala", "West Bengal", "Goa", "Nagaland"],
    "Kerala is now 'Keralam', the name used in Malayalam. Parliament can change the name of a State by an ordinary law under Article 3. In 2011 Orissa became Odisha in the same way, along with the 96th Amendment that changed 'Oriya' to 'Odia' in the Eighth Schedule.", n=True)
add("M", 0, GN, "'Bharat-VISTAAR', launched in February 2026, is a tool of artificial intelligence that gives advice to",
    ["farmers", "small shopkeepers", "school students", "patients in villages"],
    "It was announced in the Union Budget 2026-27 and launched at Jaipur. Farmers can ask about crops, pests, weather, mandi prices and government schemes, and even an ordinary phone call is enough. AgriStack is the store of farmers' digital records that works behind it.", n=True)
add("H", 0, GN, "In July 2026, Varsha Ashok Aglawe became the first woman to head the",
    ["Geological Survey of India", "Archaeological Survey of India", "Botanical Survey of India", "Survey of India"],
    "She is the 54th Director General of the Geological Survey of India, which was founded in 1851 and has its main office at Kolkata. It works under the Ministry of Mines. The Botanical Survey is also at Kolkata, and the Survey of India is at Dehradun.", n=True)
add("E", 1, GN, "Match the folk dances with their States:\na. Lavani\nb. Ghoomar\nc. Garba\nd. Bihu\n1. Assam\n2. Gujarat\n3. Maharashtra\n4. Rajasthan",
    [M(3, 4, 2, 1), M(4, 3, 2, 1), M(3, 2, 4, 1), M(2, 4, 3, 1)],
    "Lavani is from Maharashtra, Ghoomar from Rajasthan, Garba from Gujarat and Bihu from Assam. The 2021 paper matched the dances of the North-East: Wangala (Meghalaya), Cheraw or bamboo dance (Mizoram), Thang-ta (Manipur) and Hojagiri (Tripura).", k="match")

# ------------------------------------------------------------------ Environment (12)
add("E", 1, EN, "In which country was Earth Day celebrated for the first time, in 1970?",
    ["The United States of America", "Sweden", "Brazil", "Japan"],
    "Earth Day began in the USA on 22 April 1970. Sweden is linked with the Stockholm Conference of 1972, which gave us World Environment Day (5 June), Brazil with the Rio Earth Summit of 1992, and Japan with the Kyoto Protocol of 1997. Earth Day came in the 2018, 2021 and 2025 papers.")
add("E", 1, EN, "The Paris Agreement on climate change was adopted in the year",
    ["2015", "1997", "2009", "2021"],
    "It was adopted in December 2015 at COP21. Countries agreed to keep the rise in temperature well below 2°C and to try for 1.5°C. The Kyoto Protocol, asked in 2018 and 2025, was adopted in 1997, and COP26 at Glasgow was in 2021.")
add("E", 0, EN, "The heavy growth of algae in a lake because too much fertiliser flows into it is known as",
    ["Eutrophication", "Biomagnification", "Bioremediation", "Salinisation"],
    "The algae use up the oxygen in the water, and fish die. Biomagnification is the rise of a poison such as DDT at each step of the food chain. Bioremediation means cleaning pollution with the help of microbes.")
add("M", 1, EN, "Which gas makes the largest contribution to the natural greenhouse effect of the Earth?",
    ["Water vapour", "Carbon dioxide", "Methane", "Ozone"],
    "Water vapour causes about half of the natural greenhouse effect. Carbon dioxide is the most important gas among those added by people, so many students choose it. The Kyoto Protocol does not count water vapour. OPSC asked 'which is not a greenhouse gas' in 2018 and 2021.")
add("E", 1, EN, "Keibul Lamjao, known as the only floating national park in the world, is in which State?",
    ["Manipur", "Assam", "Meghalaya", "Tripura"],
    "The park lies on Loktak Lake in Manipur. It floats on thick mats of plants called phumdis and is the home of the sangai, or dancing deer. Parks of Assam have been asked more than once: Kaziranga, Manas and Dehing Patkai.")
add("M", 0, EN, "The species that are the first to settle on bare land, such as lichens on rock, are called",
    ["Pioneer species", "Keystone species", "Edge species", "Exotic species"],
    "Pioneer species start ecological succession, the slow change from bare land to a full forest. A keystone species has a very large effect on its ecosystem. Edge species live in the ecotone (asked in 2025). An exotic species is brought in from outside.")
add("M", 1, EN, "Which one of the following is NOT a part of any biodiversity hotspot of India?",
    ["Aravalli Range", "Western Ghats", "Eastern Himalaya", "Nicobar Islands"],
    "India has parts of four hotspots: the Himalaya, Indo-Burma, the Western Ghats with Sri Lanka, and Sundaland, which includes the Nicobar Islands. Norman Myers gave the idea of hotspots in 1988 (asked in 2021).", k="not")
add("H", 1, EN, "How many pollutants are covered by the National Ambient Air Quality Standards (NAAQS) of India, 2009?",
    ["12", "8", "6", "10"],
    "The Central Pollution Control Board sets limits for 12 pollutants, among them PM10, PM2.5, sulphur dioxide, nitrogen dioxide, ozone, lead and ammonia. The Air Quality Index (AQI) uses only 8 of them, which is the trap. The 2021 paper asked how often pollutants are checked under the monitoring programme.")
add("H", 0, EN, "Besides the Woman Farmer, to which other subject did the United Nations give the International Year 2026?",
    ["Rangelands and Pastoralists", "Glaciers' Preservation", "Quantum Science and Technology", "Cooperatives"],
    "Rangelands are open grasslands where animals graze, and pastoralists are the people who live by keeping these animals. The other three all belong to 2025, so they are strong traps. 2024 was the year of Camelids and 2023 of Millets, which India had proposed.", n=True)
add("M", 0, EN, "Which one of the following is NOT an example of in-situ conservation?",
    ["Botanical garden", "National park", "Biosphere reserve", "Sacred grove"],
    "In-situ means saving a species in its own natural home, as in a national park, a biosphere reserve or a sacred grove. A botanical garden, a zoo and a seed bank keep it outside that home, which is called ex-situ conservation.", k="not")
add("M", 0, EN, "Consider the following statements about Biochemical Oxygen Demand (BOD):\n1. It shows how much oxygen microbes need to break down the organic waste in water.\n2. The higher the BOD, the cleaner the water.\nWhich of the above statements is/are correct?",
    S12, "A high BOD means there is a lot of waste, so the water is dirty. Clean river water has a low BOD. When sewage enters a river, BOD goes up and dissolved oxygen goes down, and fish suffer.", k="stmt", a=0)
add("H", 0, EN, "From which country did India receive nine cheetahs for the Kuno National Park in February 2026?",
    ["Botswana", "Namibia", "South Africa", "Kenya"],
    "Nine cheetahs came from Botswana on 28 February 2026. The first group came from Namibia in September 2022 and the second from South Africa in February 2023. Kuno is in Sheopur district of Madhya Pradesh.", n=True)

# ------------------------------------------------------------------ Institutions (8)
add("M", 1, IN, "Which one of the following pairs of organisation and headquarters is NOT correct?",
    ["UNICEF - Geneva", "Asian Development Bank - Manila", "OPEC - Vienna", "INTERPOL - Lyon"],
    "UNICEF, the UN fund for children, has its headquarters in New York. Geneva has the WHO, ILO, WTO and WMO. OPSC has asked the headquarters of UNESCO (2015), NATO and the International Solar Alliance (2021).", k="not")
add("M", 1, IN, "Which one of the following countries is NOT a member of BIMSTEC?",
    ["Maldives", "Nepal", "Thailand", "Bhutan"],
    "BIMSTEC has seven members: Bangladesh, Bhutan, India, Myanmar, Nepal, Sri Lanka and Thailand. Maldives and Pakistan are in SAARC but not in BIMSTEC. Its Secretariat is at Dhaka. BIMSTEC came in 2021 and 2025.", k="not")
add("M", 1, IN, "In which city was the NATO Summit of July 2026 held?",
    ["Ankara", "The Hague", "Vilnius", "Brussels"],
    "The summit was held at Ankara, the capital of Türkiye, on 7 and 8 July 2026. The Hague was the host in 2025 and Vilnius in 2023. Brussels is the headquarters of NATO, asked in 2021. NATO was founded in 1949 and now has 32 members.", n=True)
add("M", 1, IN, "For how many years is a judge of the International Court of Justice elected?",
    ["9 years", "5 years", "6 years", "7 years"],
    "The Court has 15 judges elected for nine years by the UN General Assembly and the Security Council. It sits at The Hague in the Netherlands. Dr. Nagendra Singh was the Indian who became its President (asked in 2018).")
add("H", 1, IN, "Khaled El-Enany, who took office in November 2025, is the Director-General of",
    ["UNESCO", "the World Health Organization", "the World Trade Organization", "the Food and Agriculture Organization"],
    "Khaled El-Enany of Egypt is the first person from the Arab world to head UNESCO. He followed Audrey Azoulay of France. UNESCO has its headquarters at Paris (asked in 2015). The WHO is led by Tedros Ghebreyesus, the WTO by Ngozi Okonjo-Iweala and the FAO by Qu Dongyu.", n=True)
add("E", 1, IN, "The 'Global Gender Gap Report' is published every year by the",
    ["World Economic Forum", "World Bank", "UN Development Programme", "International Monetary Fund"],
    "The World Economic Forum has its headquarters near Geneva and holds its yearly meeting at Davos. The others also publish reports: the World Bank the World Development Report, UNDP the Human Development Report (asked in 2015) and the IMF the World Economic Outlook.")
add("M", 0, IN, "Which country ranked first in the Global Innovation Index, 2026?",
    ["Switzerland", "Sweden", "Singapore", "The United States of America"],
    "Switzerland was first for the 16th year in a row, followed by Sweden and the USA. India was 38th among 139 economies. The index is published by the World Intellectual Property Organization (WIPO), Geneva. In 2021 OPSC asked which country was on top of the World Giving Index.", n=True)
add("M", 1, IN, "Consider the following statements about SAARC:\n1. Its Secretariat is at Dhaka.\n2. Its first summit was held at Dhaka in 1985.\n3. Afghanistan was the last country to join it.\nWhich of the above statements are correct?",
    S3, "The SAARC Secretariat is at Kathmandu, Nepal. Only the first summit was at Dhaka, in December 1985. Afghanistan joined in 2007 as the eighth member. The BIMSTEC Secretariat is the one at Dhaka.", k="stmt", a=1)

# ------------------------------------------------------------------ World Geography (8)
add("M", 1, WG, "Which one of the following is a cold local wind?",
    ["Mistral", "Sirocco", "Khamsin", "Loo"],
    "The Mistral blows down the Rhone valley of France to the Mediterranean Sea in winter. The Bora of the Adriatic coast is also cold. Sirocco and Khamsin are hot winds from the Sahara, and Loo is the hot wind of north India in May and June. Local winds were asked in 2021.")
add("H", 0, WG, "Which cold ocean current flows along the coast of the Namib Desert in Africa?",
    ["Benguela Current", "Canaries Current", "Peru Current", "Agulhas Current"],
    "Cold currents on the western side of a continent bring little rain, so deserts are found there: Benguela and the Namib, Canaries and the Sahara, Peru (Humboldt) and the Atacama. The Agulhas is a warm current on the eastern side of southern Africa.")
add("M", 1, WG, "Which one of the following pairs of volcano and country is NOT correct?",
    ["Cotopaxi - Mexico", "Mount Fuji - Japan", "Mount Etna - Italy", "Mount Kilimanjaro - Tanzania"],
    "Cotopaxi is in Ecuador, in the Andes. Popocatépetl is the famous volcano of Mexico. Etna stands on the island of Sicily, and Kilimanjaro is the highest mountain of Africa. A volcano question came in 2021 and in 2025 (Lewotobi, Indonesia).", k="not")
add("E", 1, WG, "Which rock changes into marble under great heat and pressure?",
    ["Limestone", "Sandstone", "Granite", "Shale"],
    "Marble is a metamorphic rock, which means a rock changed by heat and pressure. In the same way sandstone becomes quartzite, granite becomes gneiss and shale becomes slate. In 2018 OPSC asked the type of granite (igneous).")
add("E", 0, WG, "Which instrument is used to measure the pressure of the air?",
    ["Barometer", "Hygrometer", "Anemometer", "Hydrometer"],
    "A hygrometer measures the moisture in the air (asked in 2015), an anemometer the speed of wind and a hydrometer the density of liquids. A sudden fall in the barometer is a sign of a storm.")
add("M", 0, WG, "Consider the following statements about the Mediterranean type of climate:\nI. It gets most of its rain in winter.\nII. It is found on the eastern sides of the continents.",
    ["Only I", "Both I and II", "Only II", "Neither I nor II"],
    "It is found on the western sides of the continents, between 30° and 45° latitude, so statement II is wrong. Summers are hot and dry, and winters are mild and wet. Grapes, olives and oranges grow well there. California and central Chile also have it.", k="stmt", a=0)
add("M", 1, WG, "Match the deserts with the countries where they are found:\na. Atacama\nb. Gobi\nc. Kalahari\nd. Great Victoria\n1. Botswana\n2. Chile\n3. Australia\n4. Mongolia",
    [M(2, 4, 1, 3), M(4, 2, 1, 3), M(2, 4, 3, 1), M(2, 1, 4, 3)],
    "The Atacama, the driest desert outside the polar regions, lies along the Pacific coast of Chile. The Gobi is a cold desert shared by Mongolia and China. The Kalahari covers most of Botswana. The Great Victoria is the largest desert of Australia. A desert question came in 2015 (the Thar).", k="match")
add("H", 0, WG, "Lake Tanganyika in Africa is an example of",
    ["a rift valley lake", "a crater lake", "an ox-bow lake", "a glacial lake"],
    "It fills a deep crack in the land, called the Great Rift Valley, so it is long, narrow and very deep. Lake Malawi is of the same kind. Lonar in Maharashtra is a crater lake, and the Great Lakes of North America were cut by glaciers.")

# ------------------------------------------------------------------ Economy (6)
add("E", 1, EC, "The slogan 'Garibi Hatao' is linked with which Five Year Plan of India?",
    ["Fifth Plan", "Second Plan", "Third Plan", "Seventh Plan"],
    "The Fifth Plan (1974-78) made the removal of poverty and self-reliance its main aims. The Janata government ended it a year early and brought the Rolling Plan, which was asked in 2018, 2021 and 2025. The Second Plan was based on the Mahalanobis model of heavy industry.")
add("M", 1, EC, "The Reserve Bank of India was nationalised in the year",
    ["1949", "1935", "1955", "1969"],
    "The RBI began in 1935 as a private bank with shareholders and became fully government-owned on 1 January 1949. The Imperial Bank became the State Bank of India in 1955, and 14 big banks were nationalised in 1969.")
add("M", 1, EC, "Which one of the following pairs of committee and subject is NOT correct?",
    ["Raja Chelliah Committee - Population policy", "Narasimham Committee - Banking reforms", "Malhotra Committee - Insurance reforms", "Tendulkar Committee - Poverty estimation"],
    "The Raja Chelliah Committee (1991) was about tax reforms. The Malhotra Committee led to the insurance regulator, IRDA. The Tendulkar Committee (2009) gave a new way to measure poverty. In 2025 OPSC asked about the Pherwani Committee, which proposed the National Stock Exchange.", k="not")
add("H", 0, EC, "Which industry was added as the ninth core industry in the new Index of Core Industries, released in July 2026?",
    ["Iron ore", "Aluminium", "Copper", "Automobiles"],
    "The old eight are coal, crude oil, natural gas, refinery products, fertilisers, steel, cement and electricity. The new index uses 2022-23 as its base year in place of 2011-12. Electricity has the largest weight. The index shows how the basic industries of the country are doing each month.", n=True)
add("M", 1, EC, "Consider the following statements about the Goods and Services Tax (GST):\n1. The GST Council was set up under Article 279A.\n2. The Prime Minister is the Chairperson of the GST Council.\n3. Since September 2025, its two main rates are 5 and 18 per cent.\nWhich of the above statements are correct?",
    S3, "The Union Finance Minister is the Chairperson of the GST Council. GST began on 1 July 2017 after the 101st Amendment. The simpler rates came into force on 22 September 2025, with a 40 per cent rate only for luxury and harmful goods.", k="stmt", a=2, n=True)
add("H", 0, EC, "The Kisan Credit Card scheme was introduced in the year",
    ["1998", "1982", "2004", "2014"],
    "The scheme gives farmers easy short-term loans from banks for seeds, fertiliser and other needs. It was planned by NABARD, which itself was set up in 1982. The Jan Dhan Yojana began in 2014.")

# ------------------------------------------------------------------ Governance (5)
add("E", 0, GO, "Good Governance Day, observed on 25 December, marks the birthday of",
    ["Atal Bihari Vajpayee", "Sardar Vallabhbhai Patel", "Lal Bahadur Shastri", "Dr. Rajendra Prasad"],
    "The day has been observed since 2014. Sardar Patel's birthday, 31 October, is National Unity Day. Civil Services Day is on 21 April, and National Panchayati Raj Day is on 24 April.")
add("M", 1, GO, "The President appoints the Central Vigilance Commissioner on the advice of a committee of the Prime Minister, the Home Minister and the",
    ["Leader of the Opposition in the Lok Sabha", "Chief Justice of India", "Speaker of the Lok Sabha", "Chairman of the UPSC"],
    "This three-member committee is given in the CVC Act, 2003. The Commission was first set up in 1964 on the advice of the Santhanam Committee, asked in 2021 and 2025. For the NHRC the committee is bigger: it also has the Speaker and the Deputy Chairman of the Rajya Sabha.")
add("H", 1, GO, "How many reports did the Second Administrative Reforms Commission submit to the Government of India?",
    ["15", "20", "12", "8"],
    "The Second Commission (2005 to 2009), headed by Veerappa Moily and later by V. Ramachandran, gave 15 reports. The first one was 'Right to Information: Master Key to Good Governance', asked in 2021. The First Commission (1966 to 1970) gave 20 reports, which is the trap.")
add("M", 0, GO, "Who was the first Chairperson of the Lokpal of India?",
    ["Justice Pinaki Chandra Ghose", "Justice A. M. Khanwilkar", "Justice Ranganath Misra", "Justice N. Santosh Hegde"],
    "Justice P. C. Ghose took office in March 2019. Justice A. M. Khanwilkar followed in 2024. Odisha was the first State to pass a Lokayukta law after the Lokpal Act of 2013. Ranganath Misra was the first Chairperson of the NHRC (asked in 2021).")
add("E", 0, GO, "'Mission Karmayogi' is a national programme to train",
    ["civil servants", "school teachers", "health workers", "police constables"],
    "Its full name is the National Programme for Civil Services Capacity Building, begun in 2020. Officers learn online on a platform called iGOT Karmayogi. The aim is to give each officer the skills needed for the job, not only the rules.")

# ------------------------------------------------------------------ India Geography (5)
add("E", 1, IG, "Which Indian State has the longest border with Bangladesh?",
    ["West Bengal", "Assam", "Meghalaya", "Tripura"],
    "West Bengal shares about 2,217 km. Five States touch Bangladesh: West Bengal, Assam, Meghalaya, Tripura and Mizoram. The border with Bangladesh is also the longest land border of India. OPSC asked a match on the border States in 2025.")
add("E", 0, IG, "Arrange the following rivers from north to south, by the place where they meet the sea:\ni. Krishna\nii. Mahanadi\niii. Kaveri\niv. Godavari",
    ["ii, iv, i, iii", "ii, i, iv, iii", "iv, ii, i, iii", "ii, iv, iii, i"],
    "The Mahanadi meets the Bay of Bengal in Odisha, the Godavari and the Krishna in Andhra Pradesh, and the Kaveri in Tamil Nadu. All four flow east and build deltas. The Narmada and the Tapi flow west and do not build deltas.", k="order")
add("H", 0, IG, "Which one of the following rivers is NOT a tributary of the Godavari?",
    ["Tungabhadra", "Indravati", "Manjira", "Pranhita"],
    "The Tungabhadra joins the Krishna. The Godavari, called the Dakshin Ganga, rises near Nashik. The Indravati and the Sabari, two of its tributaries, come from Odisha.", k="not")
add("M", 0, IG, "The new alluvium that rivers bring to the flood plains almost every year is called",
    ["Khadar", "Bhangar", "Bhabar", "Terai"],
    "Khadar is fresh and fertile. Bhangar is the older alluvium, on higher land that floods do not reach. Bhabar is the belt of stones at the foot of the Himalaya, and the Terai is the wet belt just south of it.")
add("H", 0, IG, "The Palghat Gap lies between the",
    ["Nilgiri Hills and Anaimalai Hills", "Anaimalai Hills and Cardamom Hills", "Nilgiri Hills and Shevaroy Hills", "Cardamom Hills and Palani Hills"],
    "The Palghat (Palakkad) Gap is a low opening in the Western Ghats that joins Kerala with Tamil Nadu by road and rail. The Nilgiris are north of it and the Anaimalais south of it. Further south come the Cardamom Hills, the ones nearest to Kanyakumari (asked in 2025).")

# ------------------------------------------------------------------ Odisha (4)
add("H", 0, OD, "Match the waterfalls of Odisha with their districts:\na. Barehipani\nb. Duduma\nc. Phurlijharan\nd. Sanaghagara\n1. Keonjhar\n2. Koraput\n3. Mayurbhanj\n4. Kalahandi",
    [M(3, 2, 4, 1), M(1, 2, 4, 3), M(3, 4, 2, 1), M(2, 3, 4, 1)],
    "Barehipani is inside Similipal in Mayurbhanj. Duduma is on the Machkund River in Koraput. Phurlijharan is near Bhawanipatna in Kalahandi, and Sanaghagara is close to Keonjhar town.", k="match")
add("M", 1, OD, "The Baitarani River rises from the Gonasika hills in which district of Odisha?",
    ["Keonjhar", "Mayurbhanj", "Sundargarh", "Angul"],
    "The river is called Guptaganga near its source, because it flows under the ground for a short way. It meets the Brahmani near the coast. It is one of the six rivers of the Hexadeltaic region, asked in 2025. The Budhabalanga rises in Mayurbhanj, and the Brahmani is formed at Vedvyas in Sundargarh.")
add("H", 0, OD, "Who won the Sahitya Akademi Award 2025 in Odia for the poetry book 'Padapurana'?",
    ["Girijakumar Baliyar Singh", "Subrat Senapati", "Pratibha Ray", "Haraprasad Das"],
    "The award was announced in March 2026. Subrat Senapati won the Yuva Puraskar, the award for young writers, for Kadambana. Pratibha Ray, the writer of Yajnaseni, was chosen for the Sahitya Akademi Fellowship in 2026.", n=True)
add("E", 0, OD, "Which city was the capital of Odisha before Bhubaneswar?",
    ["Cuttack", "Puri", "Sambalpur", "Berhampur"],
    "Cuttack was the capital when Odisha became a separate province on 1 April 1936. Bhubaneswar was chosen in 1948 and was planned by the German architect Otto Koenigsberger. The High Court is still at Cuttack.")

# ------------------------------------------------------------------ Science & Tech (3)
add("M", 1, SC, "Which one of the following diseases is NOT spread by mosquitoes?",
    ["Kala-azar", "Filariasis", "Chikungunya", "Yellow fever"],
    "Kala-azar is spread by the bite of the sandfly. Filariasis is spread mostly by the Culex mosquito, and chikungunya, yellow fever and dengue by the Aedes mosquito. Malaria is spread by the female Anopheles. Mumps, asked in 2025, spreads through the air.", k="not")
add("M", 1, SC, "ISRO is building its second launch centre at Kulasekarapattinam, which is in",
    ["Tamil Nadu", "Kerala", "Andhra Pradesh", "Karnataka"],
    "Kulasekarapattinam is on the coast of Thoothukudi district in Tamil Nadu. It is meant for small rockets such as the SSLV, which can fly straight south over the sea from there. The first centre, the Satish Dhawan Space Centre, is at Sriharikota in Andhra Pradesh.", n=True)
add("E", 0, SC, "Optical fibres carry signals of light by the principle of",
    ["total internal reflection", "dispersion", "diffraction", "scattering"],
    "The light keeps bouncing inside the thin glass thread and does not escape, so it can travel very far. A diamond shines for the same reason. Scattering makes the sky look blue, and dispersion makes a rainbow.")
