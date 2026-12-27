# GS Mock 10: forecast of the 17 January 2027 General Awareness paper.
# Written only from the official syllabus and the raw 2018, 2021 and 2025 papers (user, 27 Dec 2026:
# no old mocks, guides or mock instructions were opened). News facts checked on the web on 27 Dec 2026.
# First option is right unless a is given.

S12 = ["Only 1", "Only 2", "Both 1 and 2", "Neither 1 nor 2"]
S3 = ["Only 1 and 2", "Only 2 and 3", "Only 1 and 3", "1, 2 and 3"]
def M(a, b, c, d):
    return "a-%d, b-%d, c-%d, d-%d" % (a, b, c, d)

META = dict(
    paper="ga",
    title="ASO GS Mock 10",
    hub_title="GS Mock 10 · January 2027 forecast",
    masthead="GS Mock 10",
    heading="General Awareness Paper I · January 2027 forecast",
    tagline="100 questions written only from<br>the <b>syllabus</b> and the <b>2018, 2021 and 2025</b> papers.",
    key="aso-gs-mock-2027-10",
    code="GS10",
    out="ga/mocks/gs-mock-10.html",
    minutes=90,
    seed=20270117,
    order="mixed",
    date="27 Dec 2026",
    intro=[
        "This is a forecast of the paper on 17 January 2027. It was written from the official syllabus and the three real papers only, without looking at any older mock or guide. The number of questions in each subject follows the 2025 paper most closely, because it is the newest.",
        "The mix of question types also follows 2025: 15 statement questions, 6 match-the-lists, 3 arrange-in-order and many “which is not correct” questions. News questions stay mostly between February and September 2026, because the news in the 2025 paper was mostly 3 to 10 months old. Three questions are exact past questions.",
    ],
    weights_note="Topic counts follow the 2018, 2021 and 2025 papers, with 2025 given the most weight, and all ten heads of the official syllabus.",
)

Q = []
def add(s, q, o, e, k="one", n=False, c=False, a=None, **x):
    d = dict(s=s, q=q, o=o, e=e, k=k, n=n, c=c, a=a); d.update(x); Q.append(d)

GN, HI, PO, GO, EC, IN = "General News", "Modern History", "Polity", "Governance", "Economy", "Institutions"
DE, WG, IG, OD, EN, SC = "Defence", "World Geography", "India Geography", "Odisha", "Environment", "Science & Tech"

# ------------------------------------------------------------------ General news (11)
add(GN, "What is the theme of National Voters' Day, 2026?",
    ["My India, My Vote", "Nothing Like Voting, I Vote for Sure", "Making Elections Inclusive, Accessible and Participative", "Electoral Literacy for Stronger Democracy"],
    "National Voters' Day is 25 January, the day the Election Commission was set up in 1950. The 2026 theme was “My India, My Vote”. “Nothing Like Voting, I Vote for Sure” was the theme in the years just before, up to 2025. Past link: 2025 Q99 asked the 2025 theme.", n=True)
add(GN, "Which of the following statements regarding the Supreme Court's January 2026 judgment on menstrual health is/are INCORRECT?\n1. The Court held that menstrual health is a part of the right to life under Article 21.\n2. The Court directed that free sanitary napkins be given to girl students in schools.\n3. The Court held that the right comes from the freedom of trade under Article 19(1)(g).",
    ["Only 3", "Only 1 and 2", "Only 2 and 3", "1, 2 and 3"],
    "On 30 January 2026 the Court said menstrual health is part of the right to life with dignity (Article 21). It also linked it to the right to education (Article 21A) and ordered free napkins and separate toilets in schools. Article 19(1)(g) is about trade and has no role here. Past link: 2025 Q6 asked the same way about maternity leave.", k="stmt", n=True)
add(GN, "Which Union Ministry runs the 'Bal Vivah Mukt Bharat' campaign?",
    ["Ministry of Women and Child Development", "Ministry of Home Affairs", "Ministry of Social Justice and Empowerment", "Ministry of Education"],
    "The name means “child-marriage-free India”. The Ministry of Women and Child Development began it on 27 November 2024 and ran a 100-day drive up to 8 March 2026. Past link: 2025 Q3 (a Beti Bachao campaign) and 2025 Q42 (which ministry hosted Purple Fest).", n=True)
add(GN, "National Consumer Day is observed in India every year on",
    ["24 December", "15 March", "10 December", "25 January"],
    "The Consumer Protection Act got the President's assent on 24 December 1986, so India keeps that day. 15 March is World Consumer Rights Day. 10 December is Human Rights Day and 25 January is National Voters' Day. Past link: 2025 Q28 asked World Consumer Rights Day.")
add(GN, "In 2026, the Odisha Cabinet approved a scheme to give free education in government and government-aided institutions from",
    ["KG to PG", "Class I to Class XII", "KG to Class X", "Class IX to Graduation"],
    "The Chief Minister announced it in June 2026 and the Cabinet approved about ₹5,468 crore for five years on 1 July 2026. It covers kindergarten to post-graduation from the 2026-27 session. Past link: 2025 Q25 and Q27 took their news from Odisha.", n=True)
add(GN, "Which one of the following is NOT one of the three 'Sutras' of the India AI Impact Summit held in New Delhi in February 2026?",
    ["Profit", "People", "Planet", "Progress"],
    "The summit was built on three Sutras (guiding ideas): People, Planet and Progress. Under them came seven Chakras (working themes). It ended with the New Delhi Declaration. Past link: 2025 Q49 asked about artificial intelligence and the law.", k="not", n=True)
add(GN, "Which was the first country to ban social media accounts for children under 16 years of age?",
    ["Australia", "Denmark", "Indonesia", "France"],
    "Australia's ban began on 10 December 2025 and covers platforms such as TikTok, Instagram, Facebook and YouTube. Indonesia followed in 2026 as the first in Southeast Asia. Past link: 2025 Q49 asked the first country to make AI child-abuse material a crime.", n=True)
add(GN, "Which Indian site was inscribed on the UNESCO World Heritage List in July 2026?",
    ["Ancient Buddhist Site of Sarnath", "Lingaraj Temple, Bhubaneswar", "Maratha Military Landscapes", "Moidams of Charaideo"],
    "Sarnath in Uttar Pradesh, where the Buddha gave his first sermon, became India's 45th World Heritage site at the Busan (South Korea) session. The Maratha forts were added in 2025 and the Moidams of Assam in 2024. Past link: 2025 Q86 asked about a UNESCO register.", n=True)
add(GN, "Consider the following statements about Census 2027:\n1. It is the first Census of India to be done by digital means.\n2. Caste is being recorded in the house-listing phase.\n3. Its reference date for most of the country is 1 March 2027.\nWhich of the above statements is/are correct?",
    S3, "House-listing ran from April to September 2026. Caste is recorded in the second phase, population enumeration, in February 2027, so statement 2 is wrong. The reference date is 00:00 hours of 1 March 2027; for snow-bound areas it was 1 October 2026. Past link: statement questions on a running national programme, as in 2025 Q52.", k="stmt", n=True, a=2)
add(GN, "What is India's rank in the Global Peace Index, 2026?",
    ["127th", "115th", "136th", "105th"],
    "India ranked 127th of 163 countries. It was 115th in 2025. Iceland is again the most peaceful country. The index is made by the Institute for Economics and Peace, Sydney. Past link: 2018 Q8 asked India's rank in the 2018 index.", n=True)
add(GN, "The 31st Conference of Parties (COP31) to the UN climate convention was held in November 2026 at",
    ["Antalya, Türkiye", "Belém, Brazil", "Adelaide, Australia", "Baku, Azerbaijan"],
    "Türkiye hosted COP31 in Antalya, while Australia led the negotiations. COP29 was in Baku (2024) and COP30 in Belém (2025). Adelaide was Australia's own bid city. Past link: 2021 Q14 asked where a world congress was held.", n=True)

# ------------------------------------------------------------------ Modern history (14)
add(HI, "The Vernacular Press Act, 1878 was repealed during the tenure of which Viceroy?",
    ["Lord Ripon", "Lord Lytton", "Lord Dufferin", "Lord Lansdowne"],
    "Lord Lytton made the Act in 1878 to control newspapers in Indian languages. Lord Ripon repealed it in 1882. Ripon is also the Viceroy of the Ilbert Bill (1883) and local self-government. Past link: 2025 Q76 gave a wrong year for this repeal, and the Ilbert Bill was asked in both 2018 and 2025.")
add(HI, "Which one of the following pairs is wrongly matched?",
    ["Lord Hardinge II - Rowlatt Act", "Lord Lytton - Delhi Durbar of 1877", "Lord Dufferin - Foundation of the Indian National Congress", "Lord Curzon - Partition of Bengal"],
    "The Rowlatt Act (1919) came under Lord Chelmsford. Lord Hardinge II (1910-16) is known for the Delhi Durbar of 1911 and the move of the capital to Delhi. Past link: 2025 Q45 and Q76.", k="not")
add(HI, "Which of the following Acts introduced dyarchy in the provinces of British India?",
    ["The Government of India Act, 1919", "The Indian Councils Act, 1909", "The Government of India Act, 1935", "The Indian Councils Act, 1892"],
    "Dyarchy means double rule. The 1919 Act split provincial subjects into “reserved” (Governor) and “transferred” (Indian ministers). The 1935 Act ended this in the provinces, gave provincial autonomy and proposed dyarchy at the Centre. Past link: 2018 Q28 and 2025 Q38 asked other features of these Acts.")
add(HI, "Who became the first Governor-General of India under the Charter Act of 1833?",
    ["Lord William Bentinck", "Warren Hastings", "Lord Canning", "Lord Dalhousie"],
    "Warren Hastings was the first Governor-General of Bengal (Fort William). The 1833 Act changed the title to Governor-General of India, and Bentinck was the first. Lord Canning was the first Viceroy (1858). Past link: 2025 Q45 used Hastings and Canning; 2021 Q23 asked the 1813 Charter Act.")
add(HI, "Which of the following statements are true regarding the Lahore Session of the Indian National Congress (1929)?\ni. Jawaharlal Nehru presided over it.\nii. It declared 'Poorna Swaraj' as the goal of the Congress.\niii. It passed the resolution on Fundamental Rights and Economic Programme.\niv. It decided to observe 26 January 1930 as Independence Day.",
    ["i, ii and iv", "i, ii and iii", "ii, iii and iv", "i, iii and iv"],
    "The resolution on Fundamental Rights and Economic Programme came later, at the Karachi Session of 1931 under Sardar Patel. The other three belong to Lahore. Past link: 2025 Q31 (Karachi) and 2025 Q54 (Poorna Swaraj).", k="stmt")
add(HI, "Which one of the following storm-centres of the Revolt of 1857 is wrongly matched with its leader?",
    ["Faizabad - Kunwar Singh", "Lucknow - Begum Hazrat Mahal", "Bareilly - Khan Bahadur Khan", "Kanpur - Nana Sahib"],
    "Maulvi Ahmadullah Shah led the revolt at Faizabad. Kunwar Singh led it at Jagdishpur (Arrah) in Bihar. Past link: 2025 Q75, where Faizabad was again the wrong pair.", k="not")
add(HI, "What is the correct chronological sequence of the following?\ni. Hunter Education Commission\nii. Wood's Despatch\niii. Macaulay's Minute\niv. Raleigh (Indian Universities) Commission",
    ["iii, ii, i, iv", "ii, iii, i, iv", "iii, i, ii, iv", "iii, ii, iv, i"],
    "Macaulay's Minute 1835, Wood's Despatch 1854, Hunter Commission 1882, Raleigh Commission 1902. After these come Sadler (1917), Hartog (1929) and Sargent (1944). Past link: 2025 Q81 asked Hunter, Sadler, Hartog and Kothari.", k="order")
add(HI, "Match the following organisations with their founders:\na. East India Association\nb. Indian Association\nc. Servants of India Society\nd. Ghadar Party\n1. Surendranath Banerjea\n2. Dadabhai Naoroji\n3. Lala Har Dayal\n4. Gopal Krishna Gokhale",
    [M(2, 1, 4, 3), M(1, 2, 4, 3), M(2, 1, 3, 4), M(4, 1, 2, 3)],
    "East India Association: Naoroji, London, 1866. Indian Association: Surendranath Banerjea (with Ananda Mohan Bose), Calcutta, 1876. Servants of India Society: Gokhale, Pune, 1905. Ghadar Party: Har Dayal and Sohan Singh Bhakna, San Francisco, 1913. Past link: 2025 Q57 and Q58; 2018 Q30.", k="match")
add(HI, "Which one of the following pairs of newspaper and editor/founder is NOT correct?",
    ["Comrade - Lala Lajpat Rai", "Kesari - Bal Gangadhar Tilak", "Al-Hilal - Maulana Abul Kalam Azad", "Mooknayak - B. R. Ambedkar"],
    "Maulana Mohammad Ali started “Comrade” in 1911. Lajpat Rai is linked with “The Punjabee” and “The People”. Past link: 2025 Q64 and 2021 Q28 asked newspapers and their founders.", k="not")
add(HI, "Who among the following is most closely associated with the introduction of the Ryotwari System in the Madras Presidency?",
    ["Thomas Munro", "Holt Mackenzie", "Lord Cornwallis", "John Shore"],
    "In the Ryotwari System the peasant (ryot) paid revenue straight to the government. Munro spread it in Madras in the 1820s. Holt Mackenzie planned the Mahalwari System (1822). Cornwallis and Shore belong to the Permanent Settlement of Bengal (1793). Past link: 2025 Q88 asked the region.")
add(HI, "By which treaty did the Bhonsle Raja of Nagpur cede Odisha to the East India Company in 1803?",
    ["Treaty of Deogaon", "Treaty of Bassein", "Treaty of Surji-Arjungaon", "Treaty of Salbai"],
    "Raghuji Bhonsle II signed the Treaty of Deogaon on 17 December 1803 and gave up Cuttack and Balasore. Sindhia signed Surji-Arjungaon. Bassein (1802) was with Peshwa Baji Rao II, and Salbai (1782) ended the First Anglo-Maratha War. Past link: 2018 Q27 tested this conquest, with the wrong treaty name as the trap.")
add(HI, "Arrange the following events in the correct order of their chronology:\ni. Poona Pact\nii. Arrival of the Simon Commission in India\niii. Gandhi-Irwin Pact\niv. Nehru Report",
    ["ii, iv, iii, i", "iv, ii, iii, i", "ii, iii, iv, i", "ii, iv, i, iii"],
    "Simon Commission landed in February 1928. The Nehru Report came in August 1928 as India's answer to it. The Gandhi-Irwin Pact was on 5 March 1931 and the Poona Pact on 24 September 1932. Past link: 2018 Q87.", k="order")
add(HI, "Which of the following statements about Bal Gangadhar Tilak are true?\ni. He edited 'Kesari' and 'Mahratta'.\nii. He was the first Indian elected to the British House of Commons.\niii. He made the Ganapati and Shivaji festivals public events.\niv. Valentine Chirol called him the 'Father of Indian Unrest'.",
    ["i, iii and iv", "i, ii and iii", "ii, iii and iv", "i, ii and iv"],
    "Dadabhai Naoroji, not Tilak, was elected to the House of Commons in 1892. The other three are about Tilak. Past link: 2025 Q96 asked four statements like these on Lala Lajpat Rai.", k="stmt")
add(HI, "Who among the following was NOT a member of the Cabinet Mission of 1946?",
    ["Lord Wavell", "Lord Pethick-Lawrence", "Sir Stafford Cripps", "A. V. Alexander"],
    "The Mission had three British ministers: Pethick-Lawrence (its leader), Cripps and Alexander. Lord Wavell was the Viceroy at that time, not a member of the Mission. Past link: 2025 Q97 asked who was not linked with a body.", k="not")

# ------------------------------------------------------------------ Polity (16)
add(PO, "Match the features of the Indian Constitution with their sources:\na. Concurrent List\nb. Fundamental Duties\nc. Procedure for amendment\nd. Suspension of Fundamental Rights during Emergency\n1. USSR\n2. Germany (Weimar Constitution)\n3. South Africa\n4. Australia",
    [M(4, 1, 3, 2), M(1, 4, 3, 2), M(4, 1, 2, 3), M(4, 3, 1, 2)],
    "Concurrent List: Australia. Fundamental Duties: USSR. Amendment procedure: South Africa. Suspension of rights in an Emergency: Weimar Germany. Past link: 2021 Q31 (single citizenship) and 2025 Q17 (nomination to the Rajya Sabha, from Ireland).", k="match")
add(PO, "Who described the Preamble as the 'horoscope of our sovereign democratic republic'?",
    ["K. M. Munshi", "Ernest Barker", "Thakurdas Bhargava", "N. A. Palkhivala"],
    "Munshi said horoscope. Barker called it the “key-note”, Bhargava the “soul of the Constitution” and Palkhivala its “identity card”. Past link: 2025 Q35 asked Barker's phrase.")
add(PO, "Which Articles of the Constitution deal with the Right against Exploitation?",
    ["Articles 23 and 24", "Articles 19 to 22", "Articles 25 to 28", "Articles 29 and 30"],
    "Article 23 bans human trafficking and forced labour. Article 24 bans children below 14 from factories, mines and dangerous work. Past link: 2025 Q82 asked the Articles for the Right to Religion; 2021 Q33 asked Article 21A.")
add(PO, "Which writ is issued by a court to inquire into the legality of a person's claim to a public office?",
    ["Quo Warranto", "Mandamus", "Certiorari", "Prohibition"],
    "Quo Warranto means “by what authority”. Mandamus orders an officer to do a duty. Certiorari cancels the order of a lower court. Prohibition stops a lower court from going beyond its power. Past link: 2018 Q38 asked Mandamus.")
add(PO, "The voting age for elections to the Lok Sabha and State Assemblies was lowered from 21 to 18 years by the",
    ["61st Amendment Act", "42nd Amendment Act", "44th Amendment Act", "73rd Amendment Act"],
    "The 61st Amendment (1988) changed Article 326 and came into force in 1989. The 73rd Amendment (1992) gave Panchayats constitutional status. Past link: amendments came in all three papers (2018 Q75, 2021 Q39, 2025 Q32 and Q91).")
add(PO, "Which one of the following Directive Principles was NOT added by the 42nd Amendment Act, 1976?",
    ["Promotion of co-operative societies", "Free legal aid to the poor", "Participation of workers in management of industries", "Protection of environment, forests and wild life"],
    "Promotion of co-operative societies (Article 43B) came with the 97th Amendment, 2011. The 42nd added free legal aid (39A), workers in management (43A), environment (48A) and healthy growth of children (39(f)). Past link: 2025 Q98 asked which principle was added in 1976.", k="not")
add(PO, "Which one of the following pairs is NOT correctly matched?",
    ["Ninth Schedule - Powers of Municipalities", "Seventh Schedule - Union, State and Concurrent Lists", "Eighth Schedule - Recognised languages", "Tenth Schedule - Disqualification on ground of defection"],
    "The Ninth Schedule protects certain laws, mainly land reform laws. Municipalities are in the Twelfth Schedule and Panchayats in the Eleventh. Past link: 2025 Q77 asked the wrong Schedule pair.", k="not")
add(PO, "Consider the following statements about a Money Bill:\n1. It can be introduced only in the Lok Sabha.\n2. The Rajya Sabha can reject it.\n3. The Rajya Sabha must return it within 14 days.\nWhich of the statements given above is/are correct?",
    S3, "The Rajya Sabha can only suggest changes within 14 days, and the Lok Sabha is free to accept or refuse them. It cannot reject or amend a Money Bill (Article 109). Past link: 2025 Q19.", k="stmt", a=2)
add(PO, "Who among the following take part in the election of the President but NOT in the election of the Vice-President?",
    ["Elected members of State Legislative Assemblies", "Elected members of the Rajya Sabha", "Nominated members of the Rajya Sabha", "Elected members of the Lok Sabha"],
    "President: elected MPs and elected MLAs (Article 54). Vice-President: all MPs, elected and nominated, but no MLAs (Article 66). Past link: 2018 Q36 and 2021 Q36.")
add(PO, "How many States in India have a Legislative Council at present?",
    ["Six", "Five", "Seven", "Eight"],
    "The six are Andhra Pradesh, Bihar, Karnataka, Maharashtra, Telangana and Uttar Pradesh. Parliament creates or abolishes a Council under Article 169 after a State Assembly resolution. Past link: 2021 Q35 (who abolishes it) and 2025 Q33 (minimum age).")
add(PO, "Elections to the Panchayats in a State are conducted by the",
    ["State Election Commission", "Election Commission of India", "State Finance Commission", "State Public Service Commission"],
    "Article 243K gives Panchayat elections to the State Election Commission, and Article 243ZA does the same for Municipalities. The Election Commission of India (Article 324) runs elections to Parliament, State Legislatures and the offices of President and Vice-President. Past link: 2025 Q34 used this as a wrong statement.")
add(PO, "The Chairman or a member of a State Public Service Commission can be removed from office by the",
    ["President", "Governor", "State Legislature", "Chief Justice of the High Court"],
    "The Governor appoints them but only the President can remove them (Article 317). For misbehaviour the President first refers the case to the Supreme Court. Past link: 2021 Q38 and 2025 Q56 were on Public Service Commissions.")
add(PO, "Consider the following statements about the National Human Rights Commission:\n1. It is a constitutional body.\n2. After the 2019 amendment, a former Judge of the Supreme Court can also be its Chairperson.\n3. Its Chairperson holds office for three years or up to the age of 70 years, whichever is earlier.\nWhich of the above statements is/are correct?",
    S3, "The Commission is a statutory body, made by the Protection of Human Rights Act, 1993. Before 2019 only a former Chief Justice of India could head it, and the term was five years. Past link: the Commission came in all three papers (2018 Q65, 2021 Q51, 2025 Q87).", k="stmt", a=1)
add(PO, "The Constitution (131st Amendment) Bill, 2026, which was defeated in the Lok Sabha in April 2026, was mainly about",
    ["Increase in Lok Sabha seats and early women's reservation", "Simultaneous elections to the Lok Sabha and State Assemblies", "Removal of ministers held in custody for 30 days", "Appointment of Judges to the higher courts"],
    "The Bill would have raised the Lok Sabha to as many as 850 seats and started one-third reservation for women by 2029. It got 298 votes for and 230 against, short of the two-thirds needed under Article 368. The 129th Bill is about simultaneous elections and the 130th about ministers in custody. Past link: 2021 Q37 and 2025 Q91 on amendments.", n=True)
add(PO, "Which Article of the Constitution directs the State to secure a Uniform Civil Code for the citizens?",
    ["Article 44", "Article 40", "Article 48", "Article 50"],
    "Article 40 is on village Panchayats, 48 on agriculture and cow protection, and 50 on separating the judiciary from the executive. All are Directive Principles. Past link: 2025 Q78 asked Article 51.")
add(PO, "Who among the following has the right to speak in both Houses of Parliament without being a member, but has no right to vote?",
    ["Attorney General of India", "Comptroller and Auditor General of India", "Chief Election Commissioner", "Solicitor General of India"],
    "Article 88 gives this right to the Attorney General, the Government's highest law officer, appointed by the President under Article 76. Past link: 2018 Q90 used Article 76; 2021 Q40 asked who appoints the Comptroller and Auditor General.")

# ------------------------------------------------------------------ Governance (4)
add(GO, "Which of the following has submitted the 'Right to Information: Master Key to Good Governance' report?",
    ["Administrative Reforms Commission - 2", "Administrative Reforms Commission - 1", "Sarkaria Commission", "Punchhi Commission"],
    "It was the first report (2006) of the Second Administrative Reforms Commission, headed by Veerappa Moily. The Sarkaria and Punchhi Commissions studied Centre-State relations.", src="2021 Q41")
add(GO, "The concept of the Citizen's Charter was first introduced in",
    ["United Kingdom", "United States of America", "Sweden", "New Zealand"],
    "Prime Minister John Major's government began it in 1991. India took it up in 1997. A charter tells citizens what service to expect, how fast, and where to complain. Sweden is the home of the Ombudsman. Past link: 2025 Q1 asked Sevottam, a model that has the Citizen's Charter as one of its three parts.")
add(GO, "The first Public Service Commission in India was set up in 1926 on the recommendation of the",
    ["Lee Commission", "Islington Commission", "Aitchison Commission", "Hota Committee"],
    "The Lee Commission (1923-24), or the Royal Commission on Superior Civil Services, pressed for it. The Aitchison Commission sat in 1886-87 and the Islington Commission in 1912-15. The Hota Committee (2004) studied civil service reform. Past link: 2025 Q95 asked this Commission's popular name.")
add(GO, "The 29th National Conference on e-Governance was held in 2026 at",
    ["Jaipur", "Visakhapatnam", "Mumbai", "Indore"],
    "It was held on 1-2 July 2026 on “Viksit Bharat 2047: AI-Enabled, Data-Driven and Secure Digital Governance”. Visakhapatnam hosted the 28th (2025), Mumbai the 27th (2024) and Indore the 26th (2023). Past link: 2018 Q50 asked the theme of the 21st conference.", n=True)

# ------------------------------------------------------------------ Economy (7)
add(EC, "The 'Rolling Plan' was in operation in India during",
    ["1978-80", "1966-69", "1974-78", "1990-92"],
    "The Janata Government of Morarji Desai ended the Fifth Plan early and ran the Rolling Plan, which is reset every year. 1966-69 was the Plan Holiday, 1974-78 the Fifth Plan and 1990-92 the years of Annual Plans. Past link: the Rolling Plan came in all three papers (2018 Q51, 2021 Q49, 2025 Q40).")
add(EC, "Which one of the following Committees is NOT associated with the estimation of poverty in India?",
    ["Raja Chelliah Committee", "Lakdawala Committee", "Suresh Tendulkar Committee", "C. Rangarajan Committee"],
    "The Chelliah Committee (1991) was on tax reform. Lakdawala (1993), Tendulkar (2009) and Rangarajan (2014) worked on the poverty line. Past link: 2025 Q61 and Q63; 2021 Q48.", k="not")
add(EC, "Fiscal Deficit minus interest payments is equal to",
    ["Primary Deficit", "Revenue Deficit", "Effective Revenue Deficit", "Budgetary Deficit"],
    "Primary Deficit shows how much the government borrows for this year's needs, leaving out interest on old loans. Revenue Deficit is revenue expenditure minus revenue receipts. Past link: 2025 Q65 listed these deficits.")
add(EC, "Mutual Funds are regulated in India by which among the following?",
    ["SEBI", "RBI", "Stock Exchanges", "RBI and SEBI both"],
    "The Securities and Exchange Board of India got its legal powers in 1992. It regulates shares, stock exchanges and mutual funds. RBI looks after banks and money supply, and IRDAI looks after insurance.", src="2018 Q95")
add(EC, "What share of the divisible pool of central taxes has the Sixteenth Finance Commission recommended for the States for 2026-31?",
    ["41 per cent", "32 per cent", "42 per cent", "50 per cent"],
    "The Commission, headed by Arvind Panagariya, kept the share at 41 per cent. The Fourteenth Commission gave 42 per cent and the Thirteenth 32 per cent. Many States had asked for 50 per cent. Past link: 2021 Q43 was on the Finance Commission.", n=True)
add(EC, "Consider the following statements about the VB-G RAM G Act:\n1. It guarantees 125 days of wage employment in a year to a rural household.\n2. In most States the cost is shared by the Centre and the State in the ratio 60:40.\n3. It works side by side with MGNREGA, which stays in force.\nWhich of the above statements is/are correct?",
    S3, "The Act (Viksit Bharat-Guarantee for Rozgar and Ajeevika Mission, Gramin) replaced MGNREGA, 2005 from 1 July 2026. MGNREGA gave 100 days. For North-Eastern and Himalayan States the ratio is 90:10. Past link: 2025 Q52, statements on a government body; poverty and employment are named in the syllabus.", k="stmt", n=True, a=0)
add(EC, "More people work on a farm than are needed, and output does not fall even if some of them leave. This is called",
    ["Disguised unemployment", "Seasonal unemployment", "Frictional unemployment", "Cyclical unemployment"],
    "The extra workers look employed but add nothing to output. It is common in Indian farming. Seasonal means no work in some months, frictional means the gap between two jobs, and cyclical comes with a slump in business. Employment is named in the syllabus and has not been asked directly so far.")

# ------------------------------------------------------------------ Institutions (8)
add(IN, "Which among the following countries was elected to the UN Security Council as a non-permanent member in June 2026?",
    ["Portugal", "Philippines", "Denmark", "Pakistan"],
    "Austria, Kyrgyzstan, Portugal, Trinidad and Tobago, and Zimbabwe were elected for 2027-28. The Philippines lost to Kyrgyzstan. Denmark and Pakistan end their terms in December 2026. Past link: 2021 Q57 asked the June 2022 election in the same words.", n=True)
add(IN, "Where was the summit of the Shanghai Cooperation Organisation (SCO) held in 2026?",
    ["Bishkek", "Tianjin", "Astana", "Tashkent"],
    "Kyrgyzstan hosted it in Bishkek from 31 August to 1 September 2026. Tianjin (China) hosted in 2025 and Astana (Kazakhstan) in 2024. Pakistan is the next chair. Past link: 2021 Q53 asked the host of the 20th SCO summit.", n=True)
add(IN, "Which country joined NATO in March 2024 as its 32nd member?",
    ["Sweden", "Finland", "Ukraine", "Georgia"],
    "Finland joined as the 31st member in April 2023 and Sweden as the 32nd on 7 March 2024. NATO's headquarters is in Brussels. Its 2026 summit was in Ankara. Past link: 2021 Q54 asked the number of members (30 then) and Q55 the headquarters.")
add(IN, "Match the organisations with their headquarters:\na. World Meteorological Organization\nb. International Atomic Energy Agency\nc. International Solar Alliance\nd. BIMSTEC\n1. Dhaka\n2. Gurugram\n3. Geneva\n4. Vienna",
    [M(3, 4, 2, 1), M(4, 3, 2, 1), M(3, 4, 1, 2), M(2, 3, 4, 1)],
    "WMO: Geneva, Switzerland. IAEA: Vienna, Austria. ISA: Gurugram, Haryana. BIMSTEC Secretariat: Dhaka, Bangladesh. Past link: 2025 Q5 used Vienna as a wrong headquarters for WMO; 2021 Q52 asked ISA.", k="match")
add(IN, "Consider the following statements about BRICS:\n1. India hosted the 18th BRICS Summit in New Delhi in September 2026.\n2. Indonesia is yet to become a member of BRICS.\n3. India took over the BRICS chair from Brazil.\nWhich of the above statements is/are correct?",
    S3, "Indonesia joined as a full member in January 2025, so statement 2 is wrong. Brazil held the chair in 2025 and India in 2026. The summit met at Bharat Mandapam on 12-13 September 2026. Past link: 2021 Q56 and 2025 Q44 asked summit hosts.", k="stmt", n=True, a=2)
add(IN, "Which one of the following pairs of institution and location is NOT correct?",
    ["Indian Institute of Public Administration - Hyderabad", "National Institute of Rural Development and Panchayati Raj - Hyderabad", "Lal Bahadur Shastri National Academy of Administration - Mussoorie", "V. V. Giri National Labour Institute - Noida"],
    "The Indian Institute of Public Administration is in New Delhi (set up in 1954). Past link: 2025 Q15 (NIRDPR, Hyderabad), 2025 Q37 (the National Police Academy) and 2025 Q71 (this Institute's year).", k="not")
add(IN, "Which one of the following is NOT a specialised agency of the United Nations?",
    ["World Trade Organization", "International Labour Organization", "Food and Agriculture Organization", "World Health Organization"],
    "The WTO (1995, Geneva) is a separate body outside the UN system. The other three are specialised agencies. Past link: 2018 Q97 asked the same with the Red Cross as the answer.", k="not")
add(IN, "The Secretary-General of the United Nations is appointed by the",
    ["General Assembly on the recommendation of the Security Council", "Security Council on the recommendation of the General Assembly", "Permanent members of the Security Council alone", "International Court of Justice"],
    "This is Article 97 of the UN Charter. A permanent member can block a name in the Security Council with its veto. António Guterres's term ends on 31 December 2026, so the office was in the news all year. Past link: the UN came in all three papers (2018 Q99, 2021 Q58, 2025 Q74).")

# ------------------------------------------------------------------ Defence (13)
add(DE, "The 7th edition of 'Exercise Dharma Guardian' between India and Japan was held in February-March 2026 at",
    ["Chaubattia, Uttarakhand", "East Fuji, Japan", "Mahajan, Rajasthan", "Umroi, Meghalaya"],
    "The exercise is held in India and Japan by turns. East Fuji hosted the 6th edition in 2025 and Mahajan the 5th in 2024. Past link: this exercise was asked in both 2021 (Q20) and 2025 (Q90).", n=True)
add(DE, "Which of the following countries did NOT take part in the anti-submarine warfare exercise Sea Dragon, 2026, held at Guam, USA?",
    ["South Korea", "Australia", "Japan", "New Zealand"],
    "The five teams in March 2026 were Australia, India, Japan, New Zealand and the USA. India sent its P-8I aircraft. South Korea had taken part in 2025. Past link: 2025 Q7 asked the same question for 2025.", k="not", n=True)
add(DE, "Match the joint military exercises with India's partner countries:\na. Dustlik\nb. Nomadic Elephant\nc. Garuda Shakti\nd. Mitra Shakti\n1. Sri Lanka\n2. Uzbekistan\n3. Indonesia\n4. Mongolia",
    [M(2, 4, 3, 1), M(4, 2, 3, 1), M(2, 4, 1, 3), M(2, 3, 4, 1)],
    "Dustlik: Uzbekistan (April 2026, at Namangan). Nomadic Elephant: Mongolia (18th edition, Pithoragarh, from 21 September 2026). Garuda Shakti: Indonesia. Mitra Shakti: Sri Lanka. Past link: 2025 Q55 asked Nomadic Elephant.", k="match")
add(DE, "Consider the following statements about Exercise MILAN, 2026:\n1. It is a multilateral exercise hosted by the Indian Navy.\n2. It was held at Visakhapatnam along with the International Fleet Review.\n3. The first MILAN was held in 2020.\nWhich of the above statements is/are correct?",
    S3, "MILAN began in 1995 with four guest navies in the Andaman and Nicobar Islands. The 2026 edition, in February, was the 13th. Past link: 2025 Q4 (TROPEX-25) and 2025 Q73 (Desert Flag-10).", k="stmt", n=True, a=0)
add(DE, "The India-USA joint military exercise 'Yudh Abhyas 2026' was conducted at",
    ["Auli and Mahajan", "Pithoragarh and Pokhran", "Aundh and Belagavi", "Jodhpur and Bikaner"],
    "The 22nd edition began on 15 September 2026 at two places: Auli in the mountains of Uttarakhand and the Mahajan Field Firing Range in the desert of Rajasthan. Past link: 2025 Q55 used Yudh Abhyas as an option.", n=True)
add(DE, "Consider the following statements about the Kusha missile, first flight-tested in July 2026:\n1. It is an air-to-surface cruise missile made for naval warfare.\n2. It has been imported from Russia.\nWhich of the above statements is/are correct?",
    S12, "Kusha is a long-range surface-to-air missile, made in India by DRDO to stop enemy aircraft and missiles. Its first test was on 23 July 2026 from Dr. A. P. J. Abdul Kalam Island, Odisha. The Russian system is the S-400. Past link: 2025 Q36 asked Pralay the same way, with both statements wrong.", k="stmt", n=True, a=3)
add(DE, "Which one of the following missiles is NOT correctly matched with its type?",
    ["BrahMos - Ballistic missile", "Nag - Anti-tank missile", "Akash - Surface-to-air missile", "Astra - Air-to-air missile"],
    "BrahMos is a supersonic cruise missile made by India and Russia. A cruise missile flies on engine power all the way, while a ballistic missile such as Agni climbs and falls in an arc. Past link: 2021 Q87 and 2025 Q36.", k="not")
add(DE, "INS Mahendragiri, commissioned at Visakhapatnam in July 2026, is a",
    ["Stealth frigate of Project 17A", "Guided missile destroyer of Project 15B", "Submarine of Project 75", "Anti-submarine corvette of Project 28"],
    "It is a Nilgiri-class frigate, named after the Mahendragiri hill of Odisha. Project 15B is the Visakhapatnam class of destroyers, Project 75 the Kalvari class of submarines and Project 28 the Kamorta class of corvettes. Past link: 2021 Q85 asked about a naval induction.", n=True)
add(DE, "Who took charge as the Chief of Defence Staff of India on 31 May 2026?",
    ["General N. S. Raja Subramani", "General Dhiraj Seth", "Admiral Krishna Swaminathan", "General Anil Chauhan"],
    "He followed General Anil Chauhan. On the same day Admiral Krishna Swaminathan became the Navy chief, and on 30 June 2026 General Dhiraj Seth became the Army chief. Past link: 2021 Q82 asked the Chief of Air Staff.", n=True)
add(DE, "Consider the following statements about 'Operation Trashi-I' of 2026:\n1. It was conducted in the Kishtwar district of Jammu and Kashmir.\n2. The terrorists killed in it belonged to Hizbul Mujahideen.\nWhich of the above statements is/are correct?",
    S12, "The Army's White Knight Corps gave the operation its name in January 2026. The terrorists killed were from Jaish-e-Mohammed, so statement 2 is wrong. Past link: 2025 Q50 asked Operation Keller (Shopian) in the same form.", k="stmt", n=True, a=0)
add(DE, "The Indian Navy's 'Operation Sankalp', begun in 2019, is meant to",
    ["Protect merchant ships in the Gulf region", "Bring back Indians stranded by COVID-19", "Give relief after the Nepal earthquake", "Guard Olive Ridley turtles on the Odisha coast"],
    "Sankalp gives safe passage to Indian ships near the Gulf of Oman and the Strait of Hormuz. It was in the news in 2026 when Indian gas and oil ships needed escorts. The others are Samudra Setu (COVID-19), Maitri (Nepal) and Olivia (turtles). Past link: 2025 asked four operations by name (Q11, Q20, Q27, Q50).")
add(DE, "Consider the following statements about the Border Security Force (BSF):\n1. It works under the Ministry of Defence.\n2. It was raised in 1965, after the war with Pakistan.\n3. It guards the borders with Pakistan and Bangladesh.\nWhich of the above statements is/are correct?",
    S3, "BSF works under the Ministry of Home Affairs, like all Central Armed Police Forces. It was raised on 1 December 1965. ITBP guards the China border, SSB the Nepal and Bhutan borders, and Assam Rifles the Myanmar border. Past link: 2025 Q29 asked three statements on ITBP.", k="stmt", a=1)
add(DE, "The rank in the Indian Navy equal to a Brigadier in the Indian Army is",
    ["Commodore", "Captain", "Commander", "Rear Admiral"],
    "Brigadier = Commodore (Navy) = Air Commodore (Air Force). A Navy Captain equals a Colonel, a Commander equals a Lieutenant Colonel, and a Rear Admiral equals a Major General. Past link: 2021 Q90 asked the Army rank equal to a Squadron Leader.")

# ------------------------------------------------------------------ World geography (5)
add(WG, "The Strait of Hormuz connects the",
    ["Persian Gulf and Gulf of Oman", "Red Sea and Gulf of Aden", "Black Sea and Sea of Marmara", "Mediterranean Sea and Atlantic Ocean"],
    "It lies between Iran and Oman, and a large part of the world's oil passes through it. It was at the centre of the 2026 crisis. The others are Bab-el-Mandeb, Bosporus and Gibraltar. Past link: 2025 Q43 took a place from the news; 2018 Q83 asked about seas.")
add(WG, "Which one of the following is NOT correctly matched?",
    ["Llanos - South Africa", "Pampas - Argentina", "Downs - Australia", "Prairies - North America"],
    "Llanos is the tropical grassland of Venezuela and Colombia. The grassland of South Africa is the Veld. Pampas, Downs and Prairies are temperate grasslands. Past link: 2021 Q63 (this same pattern) and 2025 Q53 (Savannas).", k="not")
add(WG, "Which river crosses the Tropic of Capricorn twice?",
    ["Limpopo", "Zambezi", "Orange", "Congo"],
    "The Limpopo of southern Africa makes a big curve and cuts the Tropic of Capricorn twice. The Congo crosses the Equator twice. In India, the Mahi crosses the Tropic of Cancer twice. Past link: 2025 Q80 asked the river that crosses the Equator twice.")
add(WG, "Mount Mayon, an active volcano that was erupting in mid-2026, is located in which country?",
    ["Philippines", "Indonesia", "Japan", "Papua New Guinea"],
    "Mayon is on Luzon island in the Philippines and is known for its almost perfect cone. It stands on the Pacific Ring of Fire. Past link: 2025 Q43 asked Lewotobi Laki-Laki (Indonesia) with the Philippines as an option.", n=True)
add(WG, "Match the layers of the atmosphere with their features:\na. Troposphere\nb. Stratosphere\nc. Mesosphere\nd. Ionosphere\n1. Meteors burn up here\n2. Radio waves are reflected back to the earth\n3. Almost all weather takes place here\n4. Contains the ozone layer",
    [M(3, 4, 1, 2), M(4, 3, 1, 2), M(3, 4, 2, 1), M(3, 1, 4, 2)],
    "From the ground up: troposphere (weather), stratosphere (ozone, jet planes), mesosphere (meteors burn, coldest layer), and thermosphere, whose charged part is the ionosphere. Past link: 2025 Q85 matched the gases of the atmosphere; 2018 Q41 asked nitrogen.", k="match")

# ------------------------------------------------------------------ India geography (4)
add(IG, "Consider the following statements about El Niño:\n1. It usually makes the south-west monsoon in India stronger.\n2. It is an unusual warming of the central and eastern Pacific Ocean near the Equator.\nWhich of the above statements is/are correct?",
    S12, "El Niño usually weakens the Indian monsoon. In 2026 it was one cause of a rain shortfall of about 13 per cent. La Niña, the cooling phase, usually helps the monsoon. Past link: 2025 Q39 asked the Indian Ocean Dipole and compared it with El Niño.", k="stmt", a=1)
add(IG, "Which one of the following States shares its international boundary only with Bangladesh?",
    ["Tripura", "Mizoram", "Assam", "West Bengal"],
    "Tripura is surrounded by Bangladesh on three sides. Mizoram touches Bangladesh and Myanmar. Assam touches Bangladesh and Bhutan. West Bengal touches Bangladesh, Bhutan and Nepal. (Meghalaya too touches only Bangladesh.) Past link: 2025 Q67 matched States with border countries.")
add(IG, "The Zojila Tunnel, whose breakthrough was achieved in June 2026, will give all-weather road link between",
    ["Kashmir Valley and Ladakh", "Lahaul and Zanskar", "Tawang and the rest of Arunachal Pradesh", "Sikkim and Tibet"],
    "The 13-km tunnel runs under the Zojila Pass on the Srinagar-Leh road. Shinku La is the tunnel between Lahaul and Zanskar, Sela the one on the way to Tawang, and Nathu La is the pass between Sikkim and Tibet. Past link: 2021 Q80 (passes) and Q89 (Sela Tunnel).", n=True)
add(IG, "Arrange the following hills from North to South:\ni. Satpura Range\nii. Nilgiri Hills\niii. Vindhya Range\niv. Cardamom Hills",
    ["iii, i, ii, iv", "i, iii, ii, iv", "iii, i, iv, ii", "iii, ii, i, iv"],
    "The Vindhyas lie north of the Narmada and the Satpuras south of it. The Nilgiris stand where the Western and Eastern Ghats meet, and the Cardamom Hills are further south, near the end of the Western Ghats. Past link: 2025 Q12 (Cardamom Hills) and Q60 (hills of Odisha, north to south).", k="order")

# ------------------------------------------------------------------ Odisha (5)
add(OD, "Match the places in Odisha with their minerals:\na. Sukinda Valley (Jajpur)\nb. Panchpatmali (Koraput)\nc. Badampahar (Mayurbhanj)\nd. Ib Valley (Jharsuguda)\n1. Bauxite\n2. Coal\n3. Chromite\n4. Iron ore",
    [M(3, 1, 4, 2), M(4, 1, 3, 2), M(3, 4, 1, 2), M(1, 3, 4, 2)],
    "Sukinda holds almost all of India's chromite. NALCO mines bauxite at Panchpatmali. Badampahar is an old iron ore area, and Ib Valley is a big coalfield like Talcher. Past link: 2025 Q79 matched four other places and minerals.", k="match")
add(OD, "Deomali, the highest peak of Odisha, is located in which district?",
    ["Koraput", "Gajapati", "Mayurbhanj", "Rayagada"],
    "Deomali (about 1,672 m) is in the Eastern Ghats of Koraput. Mahendragiri (about 1,501 m) is in Gajapati and Meghasani is in Mayurbhanj. Past link: 2025 Q60 arranged the hill ranges of Odisha.")
add(OD, "Which one of the following rivers is NOT among the six rivers that form the 'Hexadeltaic region' of Odisha?",
    ["Vansadhara", "Subarnarekha", "Budhabalanga", "Rushikulya"],
    "The six are Subarnarekha, Budhabalanga, Baitarani, Brahmani, Mahanadi and Rushikulya. The Vansadhara meets the sea in Andhra Pradesh. Past link: 2025 Q16 asked why the region has this name; 2021 Q76 ranked these rivers.", k="not")
add(OD, "The Rengali Dam of Odisha is built on which river?",
    ["Brahmani", "Mahanadi", "Baitarani", "Tel"],
    "Rengali is in Angul district. Hirakud is on the Mahanadi. The Brahmani is formed where the Sankh and South Koel meet at Vedavyas near Rourkela. Past link: 2025 Q94 (Hirakud) and 2021 Q77 (river basins).")
add(OD, "Chilika Lake does NOT touch which one of the following districts of Odisha?",
    ["Jagatsinghpur", "Puri", "Khordha", "Ganjam"],
    "Chilika, a brackish-water lagoon, spreads over Puri, Khordha and Ganjam. It became one of India's first two Ramsar sites in 1981. Past link: 2018 Q45 asked why Chilika is called a lagoon.", k="not")

# ------------------------------------------------------------------ Environment (9)
add(EN, "What is the theme of World Earth Day - 2026?",
    ["Our Power, Our Planet", "Planet vs. Plastics", "Invest in Our Planet", "Restore Our Earth"],
    "Earth Day is 22 April. The 2026 theme is the same as in 2025. “Planet vs. Plastics” was 2024, “Invest in Our Planet” 2022 and 2023, and “Restore Our Earth” 2021. Past link: Earth Day's theme was asked in all three papers (2018 Q61, 2021 Q10, 2025 Q2).", n=True)
add(EN, "Which country was the global host of World Environment Day, 2026?",
    ["Azerbaijan", "South Korea", "Saudi Arabia", "Kenya"],
    "The main event was in Baku on 5 June 2026, with climate change as its focus. South Korea hosted in 2025 and Saudi Arabia in 2024. Kenya is the home of UNEP, which leads the day. Past link: 2025 Q22 and 2018 Q9 on environment days.", n=True)
add(EN, "Who developed the concept of hotspots?",
    ["Norman Myers", "Stuart L. Pimm", "Edward J. Laurent", "John Muir"],
    "Norman Myers gave the idea of biodiversity hotspots in 1988: areas with very many plants found nowhere else, which have lost at least 70 per cent of their natural vegetation. India has parts of four: Himalaya, Western Ghats, Indo-Burma and Sundaland.", src="2021 Q94")
add(EN, "Consider the following statements about Olive Ridley turtles:\n1. Their mass nesting is called 'arribada'.\n2. Gahirmatha and the Rushikulya river mouth in Odisha are mass nesting places.\n3. They are listed as Vulnerable in the IUCN Red List.\nWhich of the above statements is/are correct?",
    S3, "All three are right. The third nesting place in Odisha is the mouth of the Devi river. In India the turtle also has the highest protection, under Schedule I of the Wild Life (Protection) Act, 1972. Past link: 2018 Q62 and 2025 Q27.", k="stmt", a=3)
add(EN, "Which one of the following international conventions is NOT correctly matched with its subject?",
    ["Basel Convention - Ozone layer", "Minamata Convention - Mercury", "Ramsar Convention - Wetlands", "Stockholm Convention - Persistent organic pollutants"],
    "The Basel Convention (1989) controls the movement of hazardous waste between countries. The ozone layer is covered by the Vienna Convention (1985) and the Montreal Protocol (1987). Past link: 2021 Q16 (Minamata) and 2025 Q69 (Kyoto Protocol).", k="not")
add(EN, "The transition zone between two different ecosystems is known as",
    ["Ecotone", "Niche", "Biome", "Ecotype"],
    "An estuary or the edge of a forest is an ecotone. It often has more species than either side, which is called the edge effect. A niche is the role of a species, and a biome is a very large natural region. Past link: 2025 Q84 asked edge species, whose answer used this word.")
add(EN, "According to the India State of Forest Report, 2023, which State has the largest forest cover by area?",
    ["Madhya Pradesh", "Arunachal Pradesh", "Chhattisgarh", "Odisha"],
    "Madhya Pradesh has about 77,073 sq. km, followed by Arunachal Pradesh and Chhattisgarh. By share of its own area, Mizoram leads the States. Past link: 2018 Q48 asked the highest percentage and 2025 Q92 the biggest increase.")
add(EN, "Which one of the following places in Odisha is NOT a Ramsar site?",
    ["Similipal", "Satkosia Gorge", "Ansupa Lake", "Tampara Lake"],
    "Odisha has six Ramsar sites: Chilika, Bhitarkanika, Satkosia Gorge, Hirakud Reservoir, Tampara and Ansupa. Similipal is a tiger reserve, national park and UNESCO biosphere reserve, not a wetland site. Past link: 2018 Q45 and Q70; biodiversity is named in the syllabus.", k="not")
add(EN, "Consider the following statements based on reports of the World Meteorological Organization:\n1. The year 2024 is the warmest year on record.\n2. The years 2015 to 2025 are the eleven warmest years on record.\nWhich of the above statements is/are correct?",
    S12, "Both are right. 2024 was about 1.55°C warmer than 1850-1900. 2025 was about 1.43°C warmer and ranked second or third. Past link: 2025 Q5 had the 2024 record as a correct statement.", k="stmt", n=True, a=2)

# ------------------------------------------------------------------ Science (4)
add(SC, "In May 2026, the WHO declared the outbreak of which disease in the Democratic Republic of the Congo and Uganda a public health emergency of international concern?",
    ["Ebola", "Mpox", "Marburg", "Cholera"],
    "It was Ebola disease caused by the Bundibugyo virus. Mpox had been given the same status in August 2024, also after a spread in the Congo, so it is the trap here. Past link: 2025 Q24 (Mumps) and Q72 (World Tuberculosis Day).", n=True)
add(SC, "Which one of the following statements about NASA's Artemis II mission of April 2026 is correct?",
    ["It carried four astronauts around the Moon without landing", "It landed two astronauts near the south pole of the Moon", "It placed a robotic rover on the far side of the Moon", "It carried the first crew to the Gateway space station"],
    "The crew of four, Reid Wiseman, Victor Glover, Christina Koch and Jeremy Hansen, flew around the Moon and came back on 10 April 2026. It was the first crewed trip to the Moon's area since Apollo 17 in 1972. Past link: 2025 Q8 and Q48; 2018 Q59.", n=True)
add(SC, "Which one of the following diseases is caused by a bacterium?",
    ["Typhoid", "Mumps", "Measles", "Dengue"],
    "Typhoid is caused by Salmonella Typhi and spreads through dirty food and water. Mumps and measles are viral and spread through the air. Dengue is viral and spreads by the Aedes mosquito. Past link: 2025 Q24 asked the kind of disease mumps is.")
add(SC, "Liquefied Petroleum Gas (LPG) used in kitchens is mainly a mixture of",
    ["Propane and butane", "Methane and ethane", "Hydrogen and carbon monoxide", "Ethylene and acetylene"],
    "Methane is the main part of natural gas (CNG, PNG) and biogas. Ethyl mercaptan is added to LPG to give a smell when it leaks. LPG supply was in the news in 2026. Past link: 2018 Q60 asked the coating of non-stick pans; “science in everyday life” is in the syllabus.")

if __name__ == "__main__":
    import collections
    print(len(Q), collections.Counter(q["s"] for q in Q), collections.Counter(q["k"] for q in Q), sum(q["n"] for q in Q))
