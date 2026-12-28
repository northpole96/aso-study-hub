# GS Mock 11: "new ground" paper (user, 27-28 Dec 2026: Mock 10 felt too like the 2021/2025 papers and older mocks).
# No past question and no question from an older mock is repeated. Every question was compared with the 400 past
# questions and 1,905 older mock/practice questions. News facts checked on the web on 27-28 Dec 2026.
# First option is right unless a is given.

S12 = ["Only 1", "Only 2", "Both 1 and 2", "Neither 1 nor 2"]
S3 = ["Only 1 and 2", "Only 2 and 3", "Only 1 and 3", "1, 2 and 3"]
def M(a, b, c, d):
    return "a-%d, b-%d, c-%d, d-%d" % (a, b, c, d)

META = dict(
    paper="ga",
    title="ASO GS Mock 11",
    hub_title="GS Mock 11 · new ground, no repeats",
    masthead="GS Mock 11",
    heading="General Awareness Paper I · New ground",
    tagline="100 questions on syllabus topics<br>that <b>no past paper</b> and <b>no older mock</b> here has asked.",
    key="aso-gs-mock-2027-11",
    code="GS11",
    out="ga/mocks/gs-mock-11.html",
    minutes=90,
    seed=20270228,
    order="mixed",
    date="28 Dec 2026",
    intro=[
        "This mock is harder than the last one on purpose. It has no exact past question and no question from an older mock. Every question was compared with the 400 past questions and about 1,900 questions of the older mocks and practice sets.",
        "It stays inside the official syllabus. The topics are the parts of each subject that were left out so far: smaller Articles of the Constitution, lesser-known movements, defence departments, environment rules and the news of 2026. A lower score than usual is normal here. Use the explanations to learn the new facts.",
    ],
    weights_note="Subject counts stay close to the real paper. The angles are new: 18 statement questions, 8 match-the-lists, 5 arrange-in-order and 13 “which is not correct” questions.",
)

Q = []
def add(s, q, o, e, k="one", n=False, c=False, a=None, **x):
    d = dict(s=s, q=q, o=o, e=e, k=k, n=n, c=c, a=a); d.update(x); Q.append(d)

GN, HI, PO, GO, EC, IN = "General News", "Modern History", "Polity", "Governance", "Economy", "Institutions"
DE, WG, IG, OD, EN, SC = "Defence", "World Geography", "India Geography", "Odisha", "Environment", "Science & Tech"

# ------------------------------------------------------------------ Polity (16)
add(PO, "Match the Articles that give special provisions with the States:\na. Article 371A\nb. Article 371B\nc. Article 371F\nd. Article 371G\n1. Mizoram\n2. Assam\n3. Nagaland\n4. Sikkim",
    [M(3, 2, 4, 1), M(2, 3, 4, 1), M(3, 2, 1, 4), M(4, 1, 3, 2)],
    "371A is Nagaland, 371B Assam, 371F Sikkim and 371G Mizoram. In Nagaland and Mizoram, a law of Parliament on their customs or land applies only if the State Assembly agrees. Others: 371C Manipur, 371H Arunachal Pradesh, 371-I Goa, 371J the Hyderabad-Karnataka region. Odisha has no such Article.", k="match")
add(PO, "Consider the following statements about Article 31C of the Constitution:\n1. It was added by the 42nd Amendment.\n2. It protects laws made to carry out Article 39(b) and 39(c).\n3. In the Minerva Mills case, the Supreme Court struck down its widening to all the Directive Principles.\nWhich of the above are correct?",
    S3, "Article 31C came with the 25th Amendment (1971), so statement 1 is wrong. Articles 39(b) and (c) say that resources should serve the common good and wealth should not collect in a few hands. The 42nd Amendment (1976) stretched the protection to every Directive Principle. Minerva Mills (1980) cancelled that stretch.", k="stmt", a=1)
add(PO, "An old law clashes with a Fundamental Right. It is not dead, only asleep, and it wakes up if the Constitution is later amended to remove the clash. This idea is called the doctrine of",
    ["Eclipse", "Severability", "Pith and substance", "Colourable legislation"],
    "The Supreme Court used the doctrine of eclipse in the Bhikaji Narain Dhakras case (1955). Severability means only the bad part of a law is cut out. Pith and substance looks at the true subject of a law to see which List it falls in. Colourable legislation means doing indirectly what a legislature cannot do directly.")
add(PO, "A motion to remove a judge of the Supreme Court can be admitted only if it is signed by at least",
    ["100 members of the Lok Sabha or 50 of the Rajya Sabha", "50 members of the Lok Sabha or 25 of the Rajya Sabha", "100 members of the Lok Sabha and 100 of the Rajya Sabha", "one-fourth of the total members of either House of Parliament"],
    "The Judges (Inquiry) Act, 1968 fixes these numbers. The Speaker or the Chairman may then set up a three-member committee to look into the charge. After that, each House must pass the motion by a special majority. One-fourth of the members is the rule for starting the impeachment of the President.")
add(PO, "Which Article of the Constitution provides for a Special Officer for Linguistic Minorities?",
    ["Article 350B", "Article 350A", "Article 347", "Article 351"],
    "Article 350B was added by the 7th Amendment (1956). The President appoints the officer, who reports on the safeguards for people who speak a minority language in a State. Article 350A is about primary teaching in the mother tongue, 347 about recognising a language spoken in a State and 351 about spreading Hindi.")
add(PO, "Which of the following Bills does NOT lapse when the Lok Sabha is dissolved?",
    ["A Bill pending in the Rajya Sabha, not yet passed by the Lok Sabha", "A Bill that began in the Lok Sabha and is still pending there", "A Bill passed by the Lok Sabha and now pending in the Rajya Sabha", "A Bill passed by the Rajya Sabha and now pending in the Lok Sabha"],
    "The Rajya Sabha is never dissolved, so a Bill lying only with it stays alive. Any Bill lying in the Lok Sabha, or already passed by it and pending above, lapses (Article 107). A Bill waiting for the President's assent also does not lapse.", k="not")
add(PO, "Consider the following statements about Article 361:\n1. No criminal case can be started in any court against the President or a Governor during the term of office.\n2. A civil case over a personal act can be filed against a Governor only after two months' notice in writing.\n3. The same protection is given to the Prime Minister and Chief Ministers.\nWhich of the above are correct?",
    S3, "Article 361 protects only the President and the Governors. The Prime Minister, Chief Ministers and other Ministers get no such protection from the Constitution. The protection from criminal cases ends when the term ends.", k="stmt", a=0)
add(PO, "Which one of the following statements about the Zonal Councils is NOT correct?",
    ["They are constitutional bodies named in Article 263", "The Union Home Minister is the chairman of each of them", "They were set up by the States Reorganisation Act, 1956", "Odisha is a member of the Eastern Zonal Council"],
    "Zonal Councils are statutory bodies: they come from an Act, not from the Constitution. Article 263 is about the Inter-State Council. The Eastern Zonal Council has Odisha, Bihar, Jharkhand and West Bengal. There are five Zonal Councils, and the North Eastern Council was made by a separate Act of 1971.", k="not")
add(PO, "The form of oath of which one of the following is given in the Third Schedule of the Constitution?",
    ["Comptroller and Auditor-General", "President of India", "Vice-President of India", "Governor of a State"],
    "The Third Schedule has the oaths of Ministers, MPs, MLAs, judges and the CAG. The oaths of the President (Article 60), the Vice-President (Article 69) and the Governor (Article 159) are written in the Articles themselves.")
add(PO, "The 'curative petition', the last chance after a review petition fails in the Supreme Court, comes from which case?",
    ["Rupa Ashok Hurra v. Ashok Hurra", "S. R. Bommai v. Union of India", "L. Chandra Kumar v. Union of India", "Vishaka v. State of Rajasthan"],
    "The Court made this remedy in 2002 to prevent a gross failure of justice. It first goes to the three senior-most judges and the judges who gave the earlier decision. Bommai (1994) is about President's Rule, Chandra Kumar (1997) about tribunals and Vishaka (1997) about sexual harassment at work.")
add(PO, "Under Article 293, a State must take the consent of the Union before raising a loan when",
    ["it still owes money on a loan from the Union", "the loan is taken from a bank within India", "the loan is to be paid back after ten years", "its Assembly has already passed the budget"],
    "Article 293(3) asks for consent if any part of a loan given or guaranteed by the Union is still unpaid. Almost every State owes such money, so in practice all need consent. States can borrow only inside India. Kerala (now Keralam) took this Article to the Supreme Court, and in April 2024 the case went to a Constitution Bench.")
add(PO, "The office of the 'whip' of a political party in Parliament is based on",
    ["parliamentary convention", "the Tenth Schedule", "the Rules of Procedure of the House", "the Representation of the People Act"],
    "The post is not created by the Constitution or by the Rules of the House. It grew from custom. The whip makes sure that party members are present and vote as the party wants. The Tenth Schedule only says what happens to a member who votes against the party's direction.")
add(PO, "On the night of 14-15 August 1947, who presented the National Flag to the Constituent Assembly on behalf of the women of India?",
    ["Hansa Mehta", "Sarojini Naidu", "Sucheta Kripalani", "Rajkumari Amrit Kaur"],
    "Hansa Mehta said it was fitting that the first flag to fly over the House should be a gift from the women of India. Sucheta Kripalani sang Vande Mataram at the same session. Fifteen women were members of the Constituent Assembly. Hansa Mehta also worked on the Universal Declaration of Human Rights.")
add(PO, "Arrange the following bodies in the order in which they were set up, earliest first:\ni. National Human Rights Commission\nii. National Commission for Protection of Child Rights\niii. National Commission for Women\niv. Central Information Commission",
    ["iii, i, iv, ii", "i, iii, iv, ii", "iii, i, ii, iv", "iii, iv, i, ii"],
    "Women: January 1992. Human Rights: October 1993. Information: October 2005, after the RTI Act. Child Rights: March 2007. All four are statutory bodies, which means they come from Acts of Parliament.", k="order")
add(PO, "Consider the following statements about the Departmentally Related Standing Committees of Parliament:\n1. There are 24 such committees.\n2. A Minister can be a member of these committees.\n3. Each has 21 members from the Lok Sabha and 10 from the Rajya Sabha.\nWhich of the above are correct?",
    S3, "A Minister cannot be a member, because the committees check the work of the Ministries. They began in 1993 with 17 committees and grew to 24 in 2004. Sixteen work under the Speaker and eight under the Chairman of the Rajya Sabha. They study budgets, Bills and yearly reports.", k="stmt", a=2)
add(PO, "In March 2026, the Supreme Court ruled on conversion and Scheduled Caste status. Under the Presidential Order of 1950, as it stands now, people of which religions can be Scheduled Caste members?",
    ["Hindu, Sikh and Buddhist", "Hindu and Sikh only", "Hindu, Buddhist and Christian", "Hindu, Sikh and Jain"],
    "The Order first covered only Hindus. Sikhs were added in 1956 and Buddhists in 1990. On 24 March 2026 the Court held that a person who converts to another religion, such as Christianity, loses Scheduled Caste status. There is no such religion rule for Scheduled Tribes.", n=True)

# ------------------------------------------------------------------ Modern History (14)
add(HI, "Match the committees and commissions of British India with their subjects:\na. Welby Commission\nb. Butler Committee\nc. Muddiman Committee\nd. Fraser Commission\n1. Working of diarchy\n2. Police reforms\n3. Government expenditure\n4. Relations with princely States",
    [M(3, 4, 1, 2), M(4, 3, 1, 2), M(3, 4, 2, 1), M(3, 1, 4, 2)],
    "Welby (1895) studied how India's money was spent, and Naoroji sat on it. Butler (1927) studied the ties between the Crown and the princely States. Muddiman (1924) checked how diarchy was working. Fraser (1902) looked at the police under Curzon.", k="match")
add(HI, "The policy of 'ring fence', under which the Company defended its neighbours' borders to keep its own lands safe, is linked with",
    ["Warren Hastings (1772-85)", "Lord Wellesley (1798-1805)", "Lord Hastings (1813-23)", "Lord Dalhousie (1848-56)"],
    "The Company was still weak, so it used Awadh as a buffer (a wall of friendly land) against the Marathas and Afghans. Wellesley went further with the Subsidiary Alliance. Lord Hastings, a different man, claimed that British power was supreme. Dalhousie used the Doctrine of Lapse.")
add(HI, "Consider the following statements about the Vellore Mutiny of 1806:\n1. New rules on the turban, beard and caste marks angered the sepoys.\n2. Lord William Bentinck was the Governor of Madras at that time.\n3. The family of Tipu Sultan was then living in the Vellore Fort.\nWhich of the above are correct?",
    S3, "All three are right. The sepoys rose on 10 July 1806, more than fifty years before 1857. The mutiny was crushed within a day. Tipu's family was moved to Calcutta, and Bentinck was called back. He returned later as Governor-General (1828-35).", k="stmt", a=3)
add(HI, "Which body was formed in 1830 to oppose the ban on Sati?",
    ["Dharma Sabha", "Atmiya Sabha", "Tattvabodhini Sabha", "Landholders' Society"],
    "Radhakanta Deb led the Dharma Sabha. It appealed to the Privy Council in London against Bentinck's ban of 1829 and lost in 1832. Ram Mohan Roy started the Atmiya Sabha (1815), Debendranath Tagore the Tattvabodhini Sabha (1839). The Landholders' Society (1838) was for zamindars.")
add(HI, "Arrange the following events in the life of Mahatma Gandhi in the correct order of time:\ni. Setting up of Tolstoy Farm\nii. Founding of the Natal Indian Congress\niii. Setting up of the Phoenix Settlement\niv. Final return to India from South Africa",
    ["ii, iii, i, iv", "iii, ii, i, iv", "ii, i, iii, iv", "i, iii, ii, iv"],
    "Natal Indian Congress 1894, Phoenix Settlement near Durban 1904, Tolstoy Farm near Johannesburg 1910, return to India on 9 January 1915. The weekly “Indian Opinion” began in 1903. His German friend Hermann Kallenbach gave the land for Tolstoy Farm.", k="order")
add(HI, "Vinoba Bhave offered the first Individual Satyagraha in October 1940. Who was chosen to follow him as the second?",
    ["Jawaharlal Nehru", "Vallabhbhai Patel", "C. Rajagopalachari", "Rajendra Prasad"],
    "Nehru was arrested on 31 October 1940, before his turn came on 7 November. The third was Brahma Dutt, a member of Gandhi's ashram. The satyagrahis spoke in public against joining the war. It answered the August Offer of 1940 and was also called the “Delhi Chalo” movement.")
add(HI, "In the Deccan Riots of 1875, what did the peasants mainly seize and burn?",
    ["Debt bonds and account books", "Indigo vats and storehouses", "Railway sheds and telegraph poles", "Police stations and court papers"],
    "The peasants of Poona and Ahmednagar were deep in debt after cotton prices fell. The riots began at Supa in May 1875. The crowd wanted the moneylenders' bonds, not their lives. The Deccan Agriculturists' Relief Act of 1879 followed, so that peasants could not be jailed for debt.")
add(HI, "The Rahnumai Mazdayasnan Sabha, founded in Bombay in 1851, worked for reform among the",
    ["Parsis", "Sikhs", "Jews", "Muslims"],
    "Naoroji Furdonji, Dadabhai Naoroji and S. S. Bengalee started it. Its paper was “Rast Goftar”, which means the truth teller. It worked for the education of women, a higher marriage age and an end to purdah.")
add(HI, "Consider the following statements about the Flag (Jhanda) Satyagraha of 1923:\n1. Its main centre was Nagpur.\n2. Vallabhbhai Patel led it in its last stage.\nWhich of the above statements is/are correct?",
    S12, "Both are right. People marched every day with the national flag into the Civil Lines, where it was not allowed. Jamnalal Bajaj led the marches first and was jailed. Patel then took charge, and the government released the prisoners. In the same year Patel also led the Borsad Satyagraha in Gujarat against a police tax.", k="stmt", a=2)
add(HI, "Which body was started at Adyar, Madras, in 1917 by Margaret Cousins, Annie Besant and Dorothy Jinarajadasa?",
    ["Women's Indian Association", "All India Women's Conference", "Bharat Stree Mahamandal", "National Council of Women in India"],
    "In 1917 a group led by Sarojini Naidu also met Montagu to ask for votes for women. Sarala Devi Chaudhurani began the Bharat Stree Mahamandal in 1910. The National Council of Women came in 1925 and the All India Women's Conference in 1927, again with Margaret Cousins.")
add(HI, "Which one of the following statements about the dual government in Bengal is NOT correct?",
    ["The Nawab got real power without any responsibility", "Robert Clive started it after the Treaty of Allahabad", "The Company held the right to collect the revenue", "Warren Hastings brought it to an end in 1772"],
    "It was the other way round. The Company had the money and power (Diwani). The Nawab had the duty to run law and order (Nizamat) but no money. Nobody cared for the people, and the Bengal famine of 1770 came in these years.", k="not")
add(HI, "Who gave the title 'Rani' to Gaidinliu, the young Naga leader jailed by the British?",
    ["Jawaharlal Nehru", "Mahatma Gandhi", "Subhas Chandra Bose", "Sarojini Naidu"],
    "Nehru met her in Shillong jail in 1937 and called her the Rani of the Nagas. She had joined the Heraka movement of her cousin Haipou Jadonang at 13 and was arrested in 1932 at about 16. She was freed only in 1947 and later received the Padma Bhushan.")
add(HI, "In April 1930 at Peshawar, soldiers of which regiment refused to fire on unarmed Khudai Khidmatgars?",
    ["Royal Garhwal Rifles", "Gurkha Rifles", "Dogra Regiment", "Sikh Regiment"],
    "Chandra Singh Garhwali led the soldiers who refused the order on 23 April 1930, in the Qissa Khwani Bazaar. They were tried and jailed. The crowd was protesting the arrest of Khan Abdul Ghaffar Khan during the Civil Disobedience Movement.")
add(HI, "Baba Ram Singh asked his followers to refuse British cloth, courts and schools, long before the Swadeshi Movement. Which movement did he lead?",
    ["Kuka Movement", "Akali Movement", "Singh Sabha Movement", "Ghadar Movement"],
    "The Kukas, also called Namdharis, were Sikh reformers of Punjab. In January 1872 many of them were tied to cannons and killed at Malerkotla. Ram Singh was sent to Rangoon. Singh Sabhas began in 1873 to protect the Sikh faith, and the Akalis freed the gurdwaras in the 1920s.")

# ------------------------------------------------------------------ Defence (13)
add(DE, "The Colombo Security Conclave is a security group of countries of the Indian Ocean. Which of the following is NOT its member?",
    ["Malaysia", "Mauritius", "Maldives", "Bangladesh"],
    "Its members are India, Sri Lanka, Maldives, Mauritius, Bangladesh and Seychelles, which joined last, in November 2025. Malaysia came to that New Delhi meeting only as a guest. The national security advisers of the members meet there. The office is in Colombo, and the group works against terror, smuggling and cyber crime.", k="not")
add(DE, "In October 2021 the Ordnance Factory Board was split into seven companies. Which of the following is NOT one of the seven?",
    ["Bharat Dynamics Limited", "Munitions India Limited", "Yantra India Limited", "Troop Comforts Limited"],
    "Bharat Dynamics is much older (Hyderabad, 1970) and makes missiles. The seven are Munitions India, Yantra India, Troop Comforts, India Optel, Gliders India, Armoured Vehicles Nigam, and Advanced Weapons and Equipment India. The ordnance factory at Badmal in Balangir, Odisha, is under Munitions India.", k="not")
add(DE, "INS Baaz, the southernmost air station of the Indian Navy, is located at",
    ["Campbell Bay", "Port Blair", "Arakkonam", "Minicoy"],
    "Campbell Bay is on Great Nicobar, near the Six Degree Channel and the Strait of Malacca. INS Utkrosh is at Port Blair, now called Sri Vijaya Puram. INS Rajali is at Arakkonam in Tamil Nadu, INS Garuda at Kochi and INS Dega at Visakhapatnam.")
add(DE, "The Inter-Services Organisations (Command, Control and Discipline) Act, 2023",
    ["lets joint commanders discipline staff of all three services", "merges the Army, Navy and Air Force into a single service", "puts the paramilitary forces under the Chief of Defence Staff", "fixes one common retirement age for officers of all services"],
    "Before this, a naval head of a joint body could not punish an Army or Air Force soldier under him. The Act came into force in May 2024. It helps bodies such as the Andaman and Nicobar Command, and it prepares the way for theatre commands. The Army, Navy and Air Force Acts stay as they are.")
add(DE, "Consider the following statements about the National Security Council of India:\n1. The Defence Minister is its chairman.\n2. Brajesh Mishra was the first National Security Adviser.\n3. It was set up in 1998, after the Pokhran-II tests.\nWhich of the above are correct?",
    S3, "The Prime Minister heads the Council, so statement 1 is wrong. Under it work the Strategic Policy Group, the National Security Advisory Board and the Secretariat. Ajit Doval has been the National Security Adviser since 2014.", k="stmt", a=1)
add(DE, "Match the heads of defence committees with their subjects:\na. K. Subrahmanyam\nb. Bhagat Singh Koshyari\nc. D. B. Shekatkar\nd. Dhirendra Singh\n1. Combat power and defence spending\n2. Review of the Kargil War\n3. Defence buying and Make in India\n4. One Rank One Pension",
    [M(2, 4, 1, 3), M(2, 1, 4, 3), M(4, 2, 1, 3), M(2, 4, 3, 1)],
    "Subrahmanyam led the Kargil Review Committee (1999). Koshyari's committee of the Rajya Sabha backed One Rank One Pension (2011). Dhirendra Singh's experts (2015) dealt with buying rules and Make in India. Lt Gen Shekatkar's report (2016) looked for more fighting strength from the money spent.", k="match")
add(DE, "'Varunastra', made for the Indian Navy, is a",
    ["heavyweight anti-submarine torpedo", "ship-based surface-to-air missile", "long-range underwater drone", "naval mine laid by submarines"],
    "The Naval Science and Technological Laboratory of DRDO at Visakhapatnam designed it, and Bharat Dynamics makes it. The Navy took it in 2016. A torpedo is a weapon that moves under water to its target. Its lightweight partner is Shyena, and Maareech is a system that misleads enemy torpedoes.")
add(DE, "Match the new ships of the Indian Navy with their types:\na. INS Anjadip\nb. INS Nipun\nc. INS Samarthak\nd. INS Ikshak\n1. Diving support vessel\n2. Anti-submarine shallow water craft\n3. Survey vessel\n4. Multi-purpose vessel",
    [M(2, 1, 4, 3), M(2, 4, 1, 3), M(1, 2, 4, 3), M(3, 1, 4, 2)],
    "Anjadip (February 2026) hunts submarines near the coast. Nipun (August 2026) helps divers and submarine rescue. Samarthak (October 2026) is the first multi-purpose vessel, built by L&T. Ikshak (November 2025) measures the sea bed to make charts.", k="match", n=True)
add(DE, "In January 2026, India signed a 'Security and Defence Partnership' at New Delhi with the",
    ["European Union", "Association of Southeast Asian Nations", "Gulf Cooperation Council", "African Union"],
    "It was signed on 27 January 2026 by S. Jaishankar and Kaja Kallas, the foreign policy chief of the European Union. It covers sea safety, cyber defence and the fight against terror. The first yearly Security and Defence Dialogue under it was held in New Delhi in March 2026.", n=True)
add(DE, "The Iranian warship IRIS Dena, sunk near Sri Lanka in March 2026, had just taken part in which naval exercise hosted by India?",
    ["MILAN", "Malabar", "Varuna", "SLINEX"],
    "Dena came to Visakhapatnam in February 2026 for the International Fleet Review and MILAN, a many-nation exercise that began in 1995. A United States submarine sank it on 4 March 2026. Malabar is held with the USA, Japan and Australia, Varuna with France and SLINEX with Sri Lanka.", n=True)
add(DE, "Under the Central Armed Police Forces (General Administration) Act, 2026, what share of the posts of Inspector General is kept for IPS officers on deputation?",
    ["50 per cent", "25 per cent", "33 per cent", "67 per cent"],
    "Deputation means being sent to work in another service for some years. For Additional Director General the share is at least 67 per cent. The posts of Special DG and DG are filled only by deputation. The Act covers the CRPF, BSF, CISF, ITBP and SSB, all under the Home Ministry.", n=True)
add(DE, "Consider the following statements about Sainik Schools:\n1. The Sainik Schools Society works under the Ministry of Education.\n2. Odisha has Sainik Schools at Bhubaneswar and Sambalpur.\nWhich of the above statements is/are correct?",
    S12, "The Society is under the Ministry of Defence, so statement 1 is wrong. The schools began in 1961 on the idea of V. K. Krishna Menon. They prepare students for the National Defence Academy. Girls are now admitted too, after a trial at Chhingchhip in Mizoram.", k="stmt", a=1)
add(DE, "Which of the following is NOT a department of the Ministry of Defence?",
    ["Department of Border Management", "Department of Defence Production", "Department of Military Affairs", "Department of Ex-Servicemen Welfare"],
    "Border Management is in the Ministry of Home Affairs, because the border forces (BSF, ITBP, SSB) work under it. The Defence Ministry has five departments: Defence, Military Affairs, Defence Production, Defence Research and Development, and Ex-Servicemen Welfare.", k="not")

# ------------------------------------------------------------------ General News (11)
add(GN, "Parliament named Amaravati the capital of Andhra Pradesh in 2026 by changing which law?",
    ["Andhra Pradesh Reorganisation Act, 2014", "States Reorganisation Act, 1956", "Andhra State Act, 1953", "Capital Region Development Act, 2014"],
    "The 2014 Act made Hyderabad the shared capital for up to ten years and left the new capital without a name. The change got the President's assent on 6 April 2026 and counts from 2 June 2024. Andhra State was cut out of Madras in 1953 with Kurnool as its capital.", n=True)
add(GN, "The National Dental Commission began work in March 2026 in place of the Dental Council of India. Which old law was ended with this change?",
    ["Dentists Act, 1948", "Pharmacy Act, 1948", "Indian Medical Council Act, 1956", "Indian Nursing Council Act, 1947"],
    "The National Dental Commission Act was passed in 2023 and brought into force on 19 March 2026. In the same way, the National Medical Commission took the place of the Medical Council of India in 2020 and ended the Act of 1956.", n=True)
add(GN, "In August 2026 the Supreme Court asked the RBI for a procedure on 'mule accounts'. A mule account is a bank account that",
    ["criminals use to move stolen money", "has had no activity for two years", "has been frozen by order of a court", "is opened without any first deposit"],
    "The order came in the case on “digital arrest” scams, in which cheats pose as police on a video call. The owner of a mule account may lend it for money or may not know. The helpline for cyber fraud is 1930, and the centre that leads this work is I4C, under the Home Ministry.", n=True)
add(GN, "Barham Salih, who became the UN High Commissioner for Refugees in January 2026, is a former President of",
    ["Iraq", "Syria", "Lebanon", "Jordan"],
    "Salih, a Kurdish leader, was President of Iraq from 2018 to 2022. He took over from Filippo Grandi of Italy. The refugee agency (UNHCR) was set up in 1950 at Geneva and won the Nobel Peace Prize in 1954 and 1981.", n=True)
add(GN, "Madhav Gadgil, who died in January 2026, is best known as the head of an expert panel on the",
    ["Western Ghats", "Sundarbans", "Himalayan glaciers", "Chilika Lake"],
    "His panel (2011) wanted the whole of the Western Ghats treated as ecologically sensitive, with three levels of zones. States said this would stop development. The Kasturirangan panel (2013) then cut the protected part to about 37 per cent.", n=True)
add(GN, "'Observing Today, Protecting Tomorrow' was the 2026 theme of",
    ["World Meteorological Day", "World Water Day", "World Environment Day", "Earth Day"],
    "It falls on 23 March, the day the convention of the World Meteorological Organization came into force in 1950. The theme is about weather stations and satellites, whose data make early warnings possible. World Water Day is one day earlier, on 22 March.", n=True)
add(GN, "The President of which country was the chief guest at the Raisina Dialogue held in New Delhi in March 2026?",
    ["Finland", "Poland", "Greece", "Norway"],
    "Alexander Stubb of Finland gave the opening address on 5 March 2026. The Raisina Dialogue is India's main yearly meeting on world politics. The Observer Research Foundation and the Ministry of External Affairs have held it since 2016. In 2025 the chief guest was the Prime Minister of New Zealand.", n=True)
add(GN, "Which Indian chess player won the Women's Candidates Tournament in April 2026?",
    ["R. Vaishali", "Divya Deshmukh", "Koneru Humpy", "Harika Dronavalli"],
    "By winning in Cyprus she earned a match with the world champion, Ju Wenjun of China. Vaishali and R. Praggnanandhaa are sister and brother, and both are Grandmasters. Divya Deshmukh won the Women's World Cup in 2025.", n=True)
add(GN, "'The Second Orbit', released in June 2026, is the memoir of",
    ["Shubhanshu Shukla", "Rakesh Sharma", "Prasanth Nair", "S. Somanath"],
    "Group Captain Shukla flew to the International Space Station on Axiom-4 in June 2025. He was the first Indian to reach the station and the second Indian in space, after Rakesh Sharma in 1984. That is the reason for the title. Sharma wrote the foreword.", n=True)
add(GN, "Under the 2026 amendment to the Transgender Persons Act, the District Magistrate gives an identity certificate after looking at the recommendation of a",
    ["medical board", "gram sabha", "family court", "school committee"],
    "The amendment changed the 2019 Act, under which a person's own statement was enough. Critics say it goes against the NALSA judgment of 2014, in which the Supreme Court said that people can decide their own gender identity. The Ministry of Social Justice and Empowerment looks after this law.", n=True)
add(GN, "In November 2025 the Supreme Court accepted a definition of the Aravalli Hills based on height above the land around, and stopped it a month later. What was the height?",
    ["100 metres", "50 metres", "200 metres", "300 metres"],
    "People feared that lower hills would be opened to mining, so the Court put its own order on hold on 29 December 2025. The question then went to an expert committee. The Aravallis hold back the Thar Desert and refill ground water. The highest peak is Guru Shikhar at Mount Abu.", n=True)

# ------------------------------------------------------------------ Environment (10)
add(EN, "Consider the following statements about the Forest Rights Act, 2006:\n1. It covers people who lived in and used the forest before 13 December 2005.\n2. The Ministry of Environment is the nodal ministry for it.\n3. A family can get rights over at most four hectares of forest land.\nWhich of the above are correct?",
    S3, "The nodal (main) ministry is Tribal Affairs, so statement 2 is wrong. Forest dwellers who are not Scheduled Tribes must also show that they lived there for three generations, or 75 years. The Gram Sabha starts the process of deciding the claims.", k="stmt", a=2)
add(EN, "The National Green Tribunal can NOT hear cases under which of the following laws?",
    ["Wildlife (Protection) Act, 1972", "Water (Pollution) Act, 1974", "Forest (Conservation) Act, 1980", "Biological Diversity Act, 2002"],
    "The Tribunal hears civil cases under seven laws listed in the NGT Act, 2010. The Wildlife Act and the Forest Rights Act are not on that list. The other listed laws are the Water Cess Act, the Air Act, the Environment Act and the Public Liability Insurance Act. It should decide a case within six months.", k="not")
add(EN, "'Van (Sanrakshan Evam Samvardhan) Adhiniyam' is the new name, since 2023, of the",
    ["Forest (Conservation) Act, 1980", "Indian Forest Act, 1927", "Wildlife (Protection) Act, 1972", "Forest Rights Act, 2006"],
    "The name means the law for protecting and growing forests. The 1980 Act says that forest land cannot be used for other work without the Centre's approval. The 2023 change left out some land, such as strips within 100 km of the border for national security projects.")
add(EN, "Match the bacteria with their work in the nitrogen cycle:\na. Rhizobium\nb. Nitrosomonas\nc. Nitrobacter\nd. Pseudomonas\n1. Takes nitrogen from the air in root nodules\n2. Changes nitrate back into nitrogen gas\n3. Changes ammonia into nitrite\n4. Changes nitrite into nitrate",
    [M(1, 3, 4, 2), M(1, 4, 3, 2), M(3, 1, 4, 2), M(2, 3, 4, 1)],
    "Rhizobium lives in the roots of peas, beans and other pulses. Nitrosomonas works first and Nitrobacter second in nitrification. Pseudomonas does denitrification, which sends nitrogen back to the air. Azotobacter and blue-green algae also fix nitrogen, but they live free in soil and water.", k="match")
add(EN, "What does the 'Dobson unit' measure?",
    ["Thickness of the ozone layer", "Loudness of sound in a city", "Dust and smoke in the air", "Radioactivity in water"],
    "A normal value is about 300 Dobson units. Below 220 units over Antarctica is called the ozone hole. It is widest in September and October. Sound is measured in decibels, dust in micrograms per cubic metre and radioactivity in becquerels.")
add(EN, "Consider the following statements about acid rain:\n1. Its main causes are sulphur dioxide and oxides of nitrogen.\n2. Rain is called acid rain when its pH is below about 5.6.\nWhich of the above statements is/are correct?",
    S12, "Both are right. Clean rain is already slightly acidic, because carbon dioxide mixes with it. Coal power plants give sulphur dioxide, and vehicles give oxides of nitrogen. Acid rain harms fish, forest soil and marble. This damage to the Taj Mahal is called marble cancer.", k="stmt", a=2)
add(EN, "When India moved to Bharat Stage VI fuel and vehicle rules on 1 April 2020, which stage did it skip?",
    ["BS V", "BS IV", "BS III", "BS II"],
    "India jumped straight from BS IV to BS VI. BS VI fuel has at most 10 parts per million of sulphur, against 50 in BS IV. Delhi got the new fuel first, in April 2018. These rules follow the Euro norms of Europe.")
add(EN, "Consider the following statements about the Supreme Court's Vanashakti ruling of July 2026:\n1. It struck down the 2021 office order that allowed green clearance after a project had already begun.\n2. It said that such after-the-fact clearance can be given to any project as a routine step.\nWhich of the above statements is/are correct?",
    S12, "Clearance given after work has begun is called ex post facto clearance. The Court said it can be allowed only by a narrow, time-bound rule made under the law, not as a routine. So statement 2 is wrong. The normal rule is the Environment Impact Assessment Notification of 2006, which wants clearance first.", k="stmt", n=True, a=0)
add(EN, "'Extended Producer Responsibility' in India's waste rules means that",
    ["makers must see that their used products are collected and recycled", "buyers must pay a deposit for each plastic item that they purchase", "city bodies must run a waste plant in every ward of the town", "factories must work only in areas kept apart for industry"],
    "The duty of the company does not end when it sells the product. India uses this rule for plastic packaging, electronic waste, batteries, tyres and used oil. The companies register on a portal of the Central Pollution Control Board and buy recycling certificates.")
add(EN, "'Lack of full scientific proof is no excuse for delaying action when serious damage is feared.' This is the",
    ["precautionary principle", "polluter pays principle", "public trust doctrine", "absolute liability rule"],
    "The Supreme Court made it a part of Indian law in the Vellore Citizens' Welfare Forum case (1996) on tanneries. Polluter pays means that the one who harms must pay for the repair. Public trust means that the State holds rivers and forests for the people. Absolute liability came after the Oleum gas leak in Delhi.")

# ------------------------------------------------------------------ Institutions (7)
add(IN, "Match the notices of INTERPOL with their purpose:\na. Red notice\nb. Blue notice\nc. Yellow notice\nd. Black notice\n1. To identify a dead body\n2. To find a missing person\n3. To get information about a person\n4. To find and arrest a wanted person",
    [M(4, 3, 2, 1), M(3, 4, 2, 1), M(4, 3, 1, 2), M(4, 2, 3, 1)],
    "A red notice is a request to other countries. It is not an arrest warrant. Green warns about a person's crimes, orange about a danger, and purple shares methods of crime. Interpol is at Lyon in France. In India the Central Bureau of Investigation works with it.", k="match")
add(IN, "The Organisation for the Prohibition of Chemical Weapons, winner of the Nobel Peace Prize in 2013, has its headquarters at",
    ["The Hague", "Vienna", "Geneva", "Brussels"],
    "It carries out the Chemical Weapons Convention, in force since 1997. India is a member and finished destroying its own stock in 2009. The International Court of Justice and the International Criminal Court are also at The Hague. The atomic energy agency (IAEA) and the test ban body (CTBTO) are at Vienna.")
add(IN, "Which one of the following pairs (meeting of 2026 - host city) is NOT correctly matched?",
    ["WTO Ministerial Conference - Abu Dhabi", "NATO Summit - Ankara", "APEC Leaders' Meeting - Shenzhen", "Commonwealth Heads of Government Meeting - St John's"],
    "The 14th WTO Ministerial Conference (March 2026) was at Yaoundé in Cameroon. Abu Dhabi hosted the 13th in 2024. At Yaoundé the old promise not to tax digital trade ran out. St John's is the capital of Antigua and Barbuda, and Shenzhen is in China.", k="not", n=True)
add(IN, "Which of the following is NOT an official language of the United Nations?",
    ["Portuguese", "Arabic", "Spanish", "Russian"],
    "The six official languages are Arabic, Chinese, English, French, Russian and Spanish. Arabic came last, in 1973. The Secretariat does its daily work in English and French. The UN also puts out news in Hindi, but Hindi is not an official language.", k="not")
add(IN, "Consider the following statements about the Financial Action Task Force (FATF):\n1. Its secretariat is in Paris.\n2. India is not yet a full member of it.\nWhich of the above statements is/are correct?",
    S12, "India became a full member in 2010, so statement 2 is wrong. The G7 set up FATF in 1989 to fight money laundering, which means hiding the source of dirty money. Work against terror funding was added in 2001. Countries with weak rules go on its grey or black list.", k="stmt", a=0)
add(IN, "The UN Trusteeship Council stopped its regular work in 1994 after the last trust territory became independent. Which was it?",
    ["Palau", "Nauru", "Samoa", "Tuvalu"],
    "Palau, in the Pacific Ocean, was looked after by the United States. There were eleven trust territories. The Council still exists on paper as one of the six main organs of the UN, and it can meet if needed.")
add(IN, "Which one of the following statements about the Press Council of India is NOT correct?",
    ["It also controls news channels on television", "It can warn or censure a newspaper", "It works under an Act of the year 1978", "It was first set up in the year 1966"],
    "The Press Council deals only with print media and news agencies. By custom its chairman has been a retired judge of the Supreme Court. It can criticise, but it cannot fine or jail anyone. National Press Day, 16 November, marks the day it began work in 1966.", k="not")

# ------------------------------------------------------------------ Economy (7)
add(EC, "The phrase 'Hindu rate of growth', used for India's slow growth of about 3.5 per cent a year before the 1980s, was coined by",
    ["Raj Krishna", "Amartya Sen", "V. K. R. V. Rao", "Jagdish Bhagwati"],
    "Raj Krishna was an economist at the Delhi School of Economics. The slow growth had nothing to do with religion. People blame controls, licences and little foreign trade. V. K. R. V. Rao is known for the early estimates of national income.")
add(EC, "Which of the following is NOT a part of narrow money (M1) in India?",
    ["Fixed deposits kept in banks", "Notes and coins with the public", "Money in current accounts of banks", "Other deposits with the RBI"],
    "M1 has only money that can be spent at once. Fixed deposits (time deposits) take time to turn into cash. They are added to M1 to get M3, called broad money. M3 is the figure mostly used for the money supply.", k="not")
add(EC, "Indian commercial banks must give what share of their net bank credit as priority sector loans?",
    ["40 per cent", "18 per cent", "25 per cent", "60 per cent"],
    "Priority sectors are areas that may not get enough loans, such as farming, small business, education, housing and weaker sections. Inside the 40 per cent, farming alone must get 18 per cent. A bank that falls short can buy certificates from a bank that has given more.")
add(EC, "Consider the following statements about the National Food Security Act, 2013:\n1. It covers up to 50 per cent of the rural and 75 per cent of the urban population.\n2. People of priority households get 5 kg of food grain a month each.\n3. The oldest woman of 18 years or more is treated as the head of the household.\nWhich of the above are correct?",
    S3, "Statement 1 has the numbers the wrong way round. It is up to 75 per cent of rural and 50 per cent of urban people. Antyodaya families, the poorest, get 35 kg for the whole family. The grain has been free since January 2023.", k="stmt", a=1)
add(EC, "In a Regional Rural Bank, the Centre, the State government and the sponsor bank own shares in the ratio",
    ["50 : 15 : 35", "50 : 35 : 15", "35 : 15 : 50", "51 : 24 : 25"],
    "The first five such banks opened on 2 October 1975, and an Act followed in 1976. Under “One State, One RRB”, the two banks of Odisha were joined in May 2025 into the Odisha Grameen Bank, with its head office at Bhubaneswar.")
add(EC, "Consider the following statements about how India counts jobs:\n1. The labour force has people who are working and people who are looking for work.\n2. A full-time student who is not looking for a job is counted as unemployed.\nWhich of the above statements is/are correct?",
    S12, "Such a student is outside the labour force. A person is unemployed only if he or she wants work, looks for it and does not find it. The unemployment rate is a share of the labour force, not of the whole population.", k="stmt", a=0)
add(EC, "Arrange India's trade agreements in the order in which they came into force, earliest first:\ni. EFTA (Switzerland, Norway, Iceland and Liechtenstein)\nii. United Arab Emirates\niii. Oman\niv. Australia",
    ["ii, iv, i, iii", "iv, ii, i, iii", "ii, i, iv, iii", "i, ii, iv, iii"],
    "United Arab Emirates: May 2022. Australia: December 2022. EFTA: October 2025. Oman: 1 June 2026. After these came the United Kingdom on 15 July 2026 and New Zealand on 20 October 2026. The deal with the European Union was agreed in January 2026.", k="order", n=True)

# ------------------------------------------------------------------ World Geography (6)
add(WG, "A doubly landlocked country is one whose neighbours are all landlocked too. Liechtenstein is one. Which is the other?",
    ["Uzbekistan", "Mongolia", "Kyrgyzstan", "Bolivia"],
    "People of Uzbekistan must cross at least two countries to reach a sea coast. Its neighbours are Kazakhstan, Kyrgyzstan, Tajikistan, Afghanistan and Turkmenistan. None of them touches an ocean. Mongolia lies between Russia and China, and both have coasts.")
add(WG, "Albedo is the share of sunlight that a surface sends back. Which of these has the highest albedo?",
    ["Fresh snow", "Dry sand", "Dense forest", "Wet black soil"],
    "Fresh snow sends back about 80 to 90 per cent of the light. Dry sand gives back roughly a third, and dark forest and wet soil only a little. The Earth as a whole sends back about 30 per cent. When ice melts, dark sea takes in more heat and the melting speeds up.")
add(WG, "Consider the following statements about the Hadley Cell of the atmosphere:\n1. It lies between 30° and 60° latitude.\n2. Its air sinks at the Equator and rises near 30°.\nWhich of the above statements is/are correct?",
    S12, "Both are wrong. The Hadley Cell lies between the Equator and about 30°. Hot air rises at the Equator and sinks near 30°, where the big deserts are found. The Ferrel Cell is between 30° and 60° and the Polar Cell beyond 60°.", k="stmt", a=3)
add(WG, "When streams flow out in all directions from a central hill or volcano, the drainage pattern is called",
    ["Radial", "Trellis", "Dendritic", "Centripetal"],
    "The rivers around Amarkantak, such as the Narmada and the Son, are the usual Indian example. Dendritic looks like the branches of a tree. In trellis, short streams join the main river at right angles between long ridges. In centripetal, streams from all sides flow into one lake or basin.")
add(WG, "Arrange the following wind belts in order from the Equator to the North Pole:\ni. Polar easterlies\nii. Trade winds\niii. Westerlies\niv. Doldrums",
    ["iv, ii, iii, i", "ii, iv, iii, i", "iv, iii, ii, i", "iv, ii, i, iii"],
    "The doldrums are the calm belt near the Equator. Trade winds blow from about 30° towards the Equator. Westerlies blow from about 30° to 60°, and polar easterlies come from the Pole. The calm belt near 30° is called the horse latitudes.", k="order")
add(WG, "Consider the following statements about soils of the world:\n1. Chernozem is a black soil rich in humus, found under temperate grassland.\n2. Podzol is an acid soil found under coniferous forest.\n3. Laterite forms in cold and dry deserts.\nWhich of the above are correct?",
    S3, "Laterite forms in hot and wet lands, where heavy rain washes out silica and leaves iron and aluminium. Chernozem makes Ukraine and south Russia great wheat lands. Podzol is poor for farming, because water carries its minerals down.", k="stmt", a=0)

# ------------------------------------------------------------------ India Geography (4)
add(IG, "The Meghalaya plateau is a part of the Peninsular plateau. Which gap cuts it off from the rest?",
    ["Garo-Rajmahal Gap", "Palghat Gap", "Goran Ghat Gap", "Thal Ghat Gap"],
    "It is also called the Malda Gap. The land between the Rajmahal Hills and the Garo Hills sank, and the Ganga and Brahmaputra filled it with soil. Palghat Gap joins Keralam and Tamil Nadu. Thal Ghat is on the way from Mumbai to Nashik, and Goran Ghat is in the Aravallis.")
add(IG, "A doab is the land between two rivers. Match the doabs of Punjab with their rivers:\na. Bist Doab\nb. Bari Doab\nc. Rechna Doab\nd. Chaj Doab\n1. Beas and Ravi\n2. Ravi and Chenab\n3. Chenab and Jhelum\n4. Beas and Satluj",
    [M(4, 1, 2, 3), M(1, 4, 2, 3), M(4, 1, 3, 2), M(4, 2, 1, 3)],
    "The names help. Bist is Beas and Satluj, Bari is Beas and Ravi, Rechna is Ravi and Chenab, Chaj is Chenab and Jhelum. The fifth, Sindh Sagar Doab, lies between the Jhelum with the Chenab and the Indus. The old alluvial soil is bhangar and the new one khadar.", k="match")
add(IG, "Which is the highest peak of the Andaman and Nicobar Islands?",
    ["Saddle Peak", "Mount Thullier", "Mount Harriet", "Mount Diavolo"],
    "Saddle Peak (about 730 m) is on North Andaman. Mount Thullier (about 640 m) is the highest on Great Nicobar. Mount Harriet in South Andaman was renamed Mount Manipur in 2021. The islands are the tops of hills that lie under the sea.")
add(IG, "Mahabaleshwar gets more than 500 cm of rain in a year, but Pune, not far away, gets only about 70 cm. The main reason is that Pune",
    ["lies on the leeward side of the Western Ghats", "is much farther from the Equator than its neighbour", "gets its rain only from the north-east monsoon", "stands at a much greater height above the sea"],
    "Wet winds from the Arabian Sea rise at the Ghats, cool and drop their rain on the windward side. On the other side the air comes down, gets warmer and drier, and gives little rain. This dry side is called a rain shadow area.")

# ------------------------------------------------------------------ Odisha (5)
add(OD, "Match the hot springs of Odisha with their districts:\na. Atri\nb. Taptapani\nc. Deulajhari\nd. Tarabalo\n1. Ganjam\n2. Nayagarh\n3. Angul\n4. Khordha",
    [M(4, 1, 3, 2), M(1, 4, 3, 2), M(4, 1, 2, 3), M(4, 3, 1, 2)],
    "Atri is near Baghamari in Khordha. Taptapani is on a hill road near Berhampur in Ganjam. Deulajhari is near Athmallik in Angul and has a Shiva temple. Tarabalo is in Nayagarh. The water comes up hot from deep cracks in the rock and has sulphur in it.", k="match")
add(OD, "Which one of the following pairs (Biodiversity Heritage Site - district) is NOT correctly matched?",
    ["Mandasaru - Koraput", "Mahendragiri - Gajapati", "Gandhamardan - Bargarh and Balangir", "Gupteswar - Koraput"],
    "Mandasaru is a deep valley in Kandhamal, called the Silent Valley of Odisha. It was the State's first such site (2019). Then came Mahendragiri (2022), Gandhamardan (2023) and Gupteswar (2024). These sites are declared under the Biological Diversity Act, 2002.", k="not")
add(OD, "Into how many agro-climatic zones is Odisha divided for farming?",
    ["10", "4", "6", "15"],
    "The zones are based on soil, rain, height and climate. The North Western Plateau and the East and South Eastern Coastal Plain are two of them. By landform Odisha is often divided into four parts. India as a whole has 15 agro-climatic zones.")
add(OD, "In March 2026, Bhubaneswar was chosen as the host of which event of 2028?",
    ["World Athletics Indoor Championships", "World Aquatics Championships", "Asian Athletics Championships", "FIFA Under-20 World Cup"],
    "It will be the first time that India hosts this event. The indoor track at Kalinga Stadium is the venue. Bhubaneswar held the Asian Athletics Championships in 2017 and the men's hockey World Cup in 2018 and 2023.", n=True)
add(OD, "Consider the following statements about Mahima Dharma:\n1. Its main seat is at Joranda in Dhenkanal district.\n2. It teaches the worship of idols in temples.\nWhich of the above statements is/are correct?",
    S12, "Mahima Dharma prays to one formless God, called Alekha or Sunya, so statement 2 is wrong. Mahima Gosain began it in the 19th century. It opposed caste. The poet Bhima Bhoi, who wrote “Stuti Chintamani”, spread it. A big fair is held at Joranda on Magha Purnima.", k="stmt", a=0)

# ------------------------------------------------------------------ Governance (4)
add(GO, "Arrange the following steps of e-governance in India in the order of time, earliest first:\ni. Digital India programme\nii. National Informatics Centre\niii. First Aadhaar number given\niv. National e-Governance Plan",
    ["ii, iv, iii, i", "iv, ii, iii, i", "ii, iii, iv, i", "ii, iv, i, iii"],
    "National Informatics Centre 1976, National e-Governance Plan 2006, first Aadhaar number 2010 at Tembhli village in Maharashtra, Digital India 2015. Common Service Centres in villages came out of the 2006 plan.", k="order")
add(GO, "'Bhu-Aadhaar', a number of 14 digits that got a new push in 2026, is given to each",
    ["plot of land", "farmer family", "gram panchayat", "house in a village"],
    "Its full name is Unique Land Parcel Identification Number. It is made from the position of the plot on the map, and it stays with the land when the owner changes. It is a part of the Digital India Land Records Modernization Programme of the Ministry of Rural Development.", n=True)
add(GO, "The murder in 2003 of Satyendra Dubey, an engineer who had written about corruption in highway work, led to the demand for which law?",
    ["Whistle Blowers Protection Act, 2014", "Lokpal and Lokayuktas Act, 2013", "Right to Information Act, 2005", "Prevention of Corruption Act, 1988"],
    "A whistle blower is a person who reports wrongdoing from inside. After the murder, the government first made a resolution in 2004 that named the Central Vigilance Commission to receive such complaints. The Act came ten years later and says that the name of the person must be kept secret.")
add(GO, "Consider the following statements about Administrative Tribunals:\n1. Article 323A of the Constitution deals with them.\n2. Only Parliament can make the law to set them up.\n3. The Odisha Administrative Tribunal still hears the service cases of State employees.\nWhich of the above are correct?",
    S3, "The Odisha tribunal was abolished in August 2019, and the Supreme Court upheld this in March 2023. The Orissa High Court now hears these cases. The tribunals come from an Act of 1985. For other subjects such as land reform, Article 323B lets State legislatures make the law too.", k="stmt", a=0)

# ------------------------------------------------------------------ Science (3)
add(SC, "Consider the following statements about the Prototype Fast Breeder Reactor at Kalpakkam, which began its chain reaction in April 2026:\n1. It belongs to the second stage of India's nuclear programme.\n2. It is run by the Nuclear Power Corporation of India.\n3. Its fuel is a mix of uranium and plutonium oxides.\nWhich of the above are correct?",
    S3, "It is run by another government company, BHAVINI, so statement 2 is wrong. A breeder makes more fuel than it burns, and liquid sodium carries its heat. Heavy water reactors that burn natural uranium are the first stage. The third stage will use thorium, which India has in its beach sands.", k="stmt", n=True, a=2)
add(SC, "Which one of the following pairs (isotope - use) is NOT correctly matched?",
    ["Uranium-235 - finding the age of old bones", "Cobalt-60 - treating cancer", "Iodine-131 - treating the thyroid gland", "Phosphorus-32 - studying plant nutrition"],
    "The age of old bones and wood is found with carbon-14. Uranium-235 is the fuel of nuclear reactors. Isotopes are atoms of one element with different weights. Sodium-24 is used to find blocks in the flow of blood.", k="not")
add(SC, "NASA's Nancy Grace Roman Space Telescope, launched in August 2026, was sent to",
    ["the Sun-Earth L2 point", "the Sun-Earth L1 point", "a low orbit round the Earth", "an orbit round the Moon"],
    "L2 is about 15 lakh km from the Earth on the side away from the Sun. The James Webb telescope is there too. Aditya-L1 watches the Sun from L1, on the other side, and Hubble is in a low orbit. Roman will study dark energy and planets of other stars.", n=True)

if __name__ == "__main__":
    import collections
    print(len(Q), collections.Counter(q["s"] for q in Q), collections.Counter(q["k"] for q in Q), sum(q["n"] for q in Q))
