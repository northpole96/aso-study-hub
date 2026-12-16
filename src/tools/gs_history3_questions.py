# GS Modern History Mock 03: 30 questions on syllabus topic (c) British rule and freedom struggle (16 Dec 2026).
# Same plan as Polity Mock 02, not a random draw: every S family of the history map two or three times, every A family once,
# plus the INA, the national song, the Simon Commission and tribal revolts. Order as written.
# First option is right unless a is given. (Mock 02 was retired into ga/practice/modern-history-150.html, so this is 03.)

S12 = ["Only 1", "Only 2", "Both 1 and 2", "Neither 1 nor 2"]
S3 = ["Only 1 and 2", "Only 2 and 3", "Only 1 and 3", "1, 2 and 3"]
def M(a, b, c, d):
    return "a-%d, b-%d, c-%d, d-%d" % (a, b, c, d)

META = dict(
    paper="ga",
    title="ASO GS Modern History Mock 03",
    hub_title="Modern History 30 · GS Mock 03",
    link_title="Modern History 30 mock",
    masthead="GS History 03",
    heading="General Studies Paper I · Modern History Mock 03",
    tagline="30 questions on<br><b>British rule and the freedom struggle</b><br>from the likeliest topics.",
    key="aso-gs-history-3",
    code="HIS3",
    out="ga/mocks/modern-history-3.html",
    minutes=27,
    seed=20261216,
    order="given",
    topic="his",
    date="16 Dec 2026",
    draw="Not drawn at random: every S family of the history map two or three times, every A family once, then four more topics.",
    intro=[
        "This is a 30-question mock on syllabus topic (c), British rule in India and the freedom struggle. It covers the topics the 2018, 2021 and 2025 papers return to: the press, the Acts, Congress sessions, the Viceroys, the Revolt of 1857, education commissions and the labour and left groups come two or three times each, and the other main topics once.",
        "Each question takes a topic the examiner has already used and asks it from a new side, and none of them repeats your earlier history sets. Every explanation says why the answer is right, which past question it grew from, and the facts that sit next to it.",
    ],
    weights_note="Topics follow the 2018, 2021 and 2025 papers, with more questions for the topics asked most often. The answer key is ours; OPSC has not published one.",
)

Q = []
def add(s, q, o, e, k="one", n=False, c=False, a=None, **x):
    d = dict(s=s, q=q, o=o, e=e, k=k, n=n, c=c, a=a); d.update(x); Q.append(d)
H = "Modern History"

# 1 acts
add(H, "Which Act ended dyarchy in the provinces and proposed to bring it in at the Centre?",
    ["Government of India Act, 1935", "Government of India Act, 1919", "Indian Councils Act, 1909", "Indian Independence Act, 1947"],
    "Why: The 1935 Act gave the provinces autonomy, so dyarchy ended there. It planned dyarchy for the Centre, but that part never came into force because the princely States did not join the Federation. The trap is the 1919 Act, which started dyarchy in the provinces. "
    "Grew from: 2025 Q38 (provincial autonomy and the federal court). "
    "Family: dyarchy means dual rule, with some subjects under ministers and some under the Governor; the Federal Court began in 1937; Burma was separated from India under the same Act.")

# 2 press NOT
add(H, "Which one of the following statements about the Vernacular Press Act of 1878 is NOT correct?",
    ["It applied to English newspapers as well.", "It was passed in the time of Lord Lytton.", "A magistrate could make a printer sign a bond.", "There was no appeal in a court against the magistrate's order."],
    "Why: The Act was only for papers in Indian languages. English papers were left free, and that is why people hated it. It was called the 'Gagging Act'. "
    "Grew from: 2025 Q76 (the year of its repeal) and 2025 Q30 (the press curbs of 1799). "
    "Family: Lytton passed it in 1878 and Ripon repealed it in 1882. Amrita Bazar Patrika became an English paper to escape it.",
    k="not")

# 3 revolt 1857
add(H, "Who was the Governor-General of India when the Revolt of 1857 broke out?",
    ["Lord Canning", "Lord Dalhousie", "Lord Ellenborough", "Lord Elgin"],
    "Why: Lord Canning was Governor-General from 1856, so he faced the Revolt. In 1858 he also became the first Viceroy. Dalhousie is the trap: his annexations made people angry, but he had left in 1856. "
    "Grew from: 2018 Q29 (where the Revolt started) and 2025 Q45 (the first Viceroy). "
    "Family: the Universities of Calcutta, Bombay and Madras also opened in 1857 under Canning; Lord Palmerston was the British Prime Minister.")

# 4 british expansion order
add(H, "Arrange the following battles in the order in which they were fought, earliest first:\n1. Battle of Buxar\n2. Battle of Plassey\n3. Third Battle of Panipat\n4. Battle of Wandiwash",
    ["2, 4, 3, 1", "2, 3, 4, 1", "2, 1, 4, 3", "4, 2, 3, 1"],
    "Why: Plassey was in 1757, Wandiwash in 1760, the Third Battle of Panipat in 1761 and Buxar in 1764. The close pair is Wandiwash and Panipat, only a year apart. "
    "Grew from: 2018 Q26 (Wandiwash ended the French challenge). "
    "Family: Plassey defeated Siraj-ud-Daulah, Wandiwash the French, Panipat the Marathas (by Ahmad Shah Abdali), and Buxar the joint army of Mir Qasim, Shuja-ud-Daula and Shah Alam II.",
    k="order")

# 5 congress sessions
add(H, "Who was the first European to become President of the Indian National Congress?",
    ["George Yule", "A. O. Hume", "William Wedderburn", "Annie Besant"],
    "Why: George Yule, a Scottish merchant, presided over the Allahabad session of 1888. A. O. Hume is the trap: he founded the Congress but never became its President. "
    "Grew from: 2018 Q88 (the only session under Gandhi) and 2025 Q31 (the Karachi session). "
    "Family: W. C. Bonnerjee was the first President (1885), Badruddin Tyabji the first Muslim (1887), Annie Besant the first woman (1917) and Sarojini Naidu the first Indian woman (1925). Wedderburn presided in 1889 and 1910.")

# 6 education
add(H, "The 10+2+3 pattern of education in India was recommended by the:",
    ["Kothari Commission", "Radhakrishnan Commission", "Sadler Commission", "Hartog Committee"],
    "Why: The Kothari Commission (1964–66) asked for one common 10+2+3 pattern in the whole country. It also wanted 6% of the national income to be spent on education. "
    "Grew from: 2025 Q81 (the order of Hunter, Sadler, Hartog and Kothari). "
    "Family: the Radhakrishnan Commission (1948) was on universities, Sadler (1917) on Calcutta University, and Hartog (1929) on waste in primary schools. The first National Policy on Education (1968) followed Kothari.")

# 7 viceroys
add(H, "The first Factory Act of India (1881), which limited child labour in factories, was passed in the time of:",
    ["Lord Ripon", "Lord Lytton", "Lord Dufferin", "Lord Lansdowne"],
    "Why: Lord Ripon was Viceroy from 1880 to 1884. The Act stopped the work of children below seven and limited the hours of those below twelve. Lansdowne is the trap: the second Factory Act (1891) came in his time. "
    "Grew from: 2025 Q76 (the year of the first Factory Act) and 2018 Q86 and 2025 Q10 (the Ilbert Bill under Ripon). "
    "Family: Ripon also repealed the Vernacular Press Act (1882), set up the Hunter Commission (1882) and started local self-government (1882).")

# 8 leaders stmt
add(H, "Consider the following statements about Gopal Krishna Gokhale:\n1. Gandhi called him his political guru.\n2. He presided over the Surat session of the Congress in 1907.\n3. He founded the Servants of India Society.\nWhich of the statements given above are correct?",
    S3,
    "Why: Statement 2 is wrong. Rash Behari Ghosh presided at Surat in 1907, where the Congress split. Gokhale had presided at Banaras in 1905, the same year he founded the Servants of India Society. "
    "Grew from: 2025 Q96 (true statements about Lala Lajpat Rai). "
    "Family: Gokhale was a leading Moderate and a follower of M. G. Ranade. Gandhi's political guru was Gokhale; Subhas Chandra Bose's was C. R. Das.",
    k="stmt", a=2)

# 9 labour and left
add(H, "The weekly 'Langal' (The Plough), the paper of the Labour Swaraj Party, was brought out in 1925 under the direction of:",
    ["Kazi Nazrul Islam", "S. A. Dange", "M. N. Roy", "N. M. Joshi"],
    "Why: The poet Kazi Nazrul Islam was one of the founders of the Labour Swaraj Party in Bengal, and Langal was its paper. Dange worked in Bombay and brought out 'The Socialist', so he is the trap. "
    "Grew from: 2025 Q97 (who was not in the Labour Swaraj Party) and 2025 Q58 (the party matched with Nazrul Islam). "
    "Family: Muzaffar Ahmed and Hemanta Kumar Sarkar were in the party too. It grew into the Workers and Peasants Party of Bengal. Langal was later renamed 'Ganavani'.")

# 10 indian states
add(H, "By which treaty did the British hand over Kashmir to Gulab Singh of Jammu in 1846?",
    ["Treaty of Amritsar", "Treaty of Lahore", "Treaty of Gandamak", "Treaty of Sugauli"],
    "Why: After the First Anglo-Sikh War the Sikhs gave up Kashmir by the Treaty of Lahore (March 1846). A week later the British sold it to Gulab Singh for 75 lakh rupees by the Treaty of Amritsar. The Treaty of Lahore is the trap. "
    "Grew from: 2021 Q21 (Gulab Singh matched with Jammu). "
    "Family: another Treaty of Amritsar (1809) was signed with Ranjit Singh. Sugauli (1816) was with Nepal and Gandamak (1879) with Afghanistan.")

# 11 acts match
add(H, "Match List I (Act) with List II (what it brought):\nList I\na. Regulating Act, 1773\nb. Charter Act, 1813\nc. Indian Councils Act, 1861\nd. Indian Councils Act, 1909\nList II\n1. Christian missionaries were allowed into India\n2. An Indian could join the Viceroy's Executive Council\n3. A Supreme Court at Calcutta\n4. Bombay and Madras got back the power to make laws",
    [M(3, 1, 4, 2), M(3, 4, 1, 2), M(1, 3, 4, 2), M(3, 1, 2, 4)],
    "Why: The Regulating Act led to the Supreme Court at Calcutta (1774). The Charter Act of 1813 let missionaries come and gave one lakh rupees a year for education. The Act of 1861 gave law-making power back to Bombay and Madras. After the Act of 1909, S. P. Sinha became the first Indian in the Viceroy's Executive Council. "
    "Grew from: 2025 Q76 (Acts and their years) and 2018 Q28 (the principle of elections). "
    "Family: 1833 took law-making power away from Bombay and Madras; 1909 also gave separate electorates to Muslims.",
    k="match")

# 12 gandhi movements
add(H, "Who led the march on the Dharasana Salt Works in May 1930, after Gandhi had been arrested?",
    ["Sarojini Naidu", "Kasturba Gandhi", "C. Rajagopalachari", "Vallabhbhai Patel"],
    "Why: Gandhi was arrested on 5 May 1930. Abbas Tyabji took over and was arrested too, and then Sarojini Naidu led the raid on 21 May. Rajagopalachari is the trap: he led the salt march to Vedaranyam in Tamil Nadu. "
    "Grew from: 2018 Q32 (the date Gandhi broke the salt law). "
    "Family: K. Kelappan led the salt march in Kerala; Khan Abdul Ghaffar Khan led the movement in Peshawar; in Odisha it was at Inchudi in Balasore. The American reporter Webb Miller wrote about Dharasana.")

# 13 press founder
add(H, "The papers 'New India' and 'Commonweal', which spread the idea of Home Rule, were brought out by:",
    ["Annie Besant", "Bal Gangadhar Tilak", "Bipin Chandra Pal", "Motilal Nehru"],
    "Why: Annie Besant started both papers in Madras in 1914, before her Home Rule League (1916). Tilak also led a Home Rule League, but his papers were Kesari and Mahratta. "
    "Grew from: 2025 Q64 (papers and their founders) and 2021 Q28 (leaders and their papers). "
    "Family: 'Young India' belonged to Gandhi, 'The Independent' to Motilal Nehru, 'National Herald' to Jawaharlal Nehru and 'Pratap' to Ganesh Shankar Vidyarthi.")

# 14 inc sessions NOT
add(H, "Which one of the following pairs of Congress session and President is NOT correctly matched?",
    ["Lucknow, 1916 – Bal Gangadhar Tilak", "Banaras, 1905 – Gopal Krishna Gokhale", "Calcutta, 1906 – Dadabhai Naoroji", "Belgaum, 1924 – Mahatma Gandhi"],
    "Why: Ambika Charan Mazumdar presided at Lucknow in 1916. Tilak came back to the Congress there, but he never became its President. "
    "Grew from: 2018 Q88 (Belgaum) and 2025 Q31 (who presided at Karachi). "
    "Family: at Calcutta in 1906 Naoroji first used the word 'Swaraj' for the goal of the Congress. The Lucknow session is known for the pact with the Muslim League.",
    k="not")

# 15 judicial
add(H, "Who set up a Diwani Adalat and a Faujdari Adalat in each district of Bengal in 1772?",
    ["Warren Hastings", "Lord Cornwallis", "Robert Clive", "Lord Wellesley"],
    "Why: Warren Hastings set up a Diwani Adalat for civil cases and a Faujdari Adalat for criminal cases in every district. Cornwallis is the trap: his Code came later, in 1793, and took judicial work away from the Collector. "
    "Grew from: 2021 Q24 (the order of courts from lowest to highest). "
    "Family: the top courts were the Sadr Diwani Adalat and the Sadr Nizamat Adalat. The lowest civil courts were those of the Munsif and the Sadr Amin.")

# 16 revolt centre
add(H, "Who led the Revolt of 1857 at Allahabad?",
    ["Maulvi Liaquat Ali", "Khan Bahadur Khan", "Nana Sahib", "Kunwar Singh"],
    "Why: Maulvi Liaquat Ali was a school teacher who took charge of Allahabad in June 1857. Khan Bahadur Khan led at Bareilly, Nana Sahib at Kanpur and Kunwar Singh at Jagdishpur. "
    "Grew from: 2025 Q75 (the wrongly matched centre of the Revolt). "
    "Family: Faizabad had Maulvi Ahmadullah Shah, so keep the two Maulvis apart. Delhi had Bakht Khan, Lucknow Begum Hazrat Mahal, Baghpat Shah Mal and Sambalpur Surendra Sai.")

# 17 culture
add(H, "The Gayatri Mantra is found in the:",
    ["Rig Veda", "Sama Veda", "Atharva Veda", "Mundaka Upanishad"],
    "Why: The Gayatri Mantra is in the third Mandala (book) of the Rig Veda. It is a prayer to the sun god Savitri and is linked with the sage Vishvamitra. "
    "Grew from: 2021 Q26 ('ekam sat…', also from the Rig Veda). "
    "Family: 'Satyameva Jayate' is from the Mundaka Upanishad. The Sama Veda is the Veda of songs and the Atharva Veda has charms and cures. The Purusha Sukta is in the tenth Mandala of the Rig Veda.")

# 18 simon stmt
add(H, "Consider the following statements about the Simon Commission:\n1. None of its members was an Indian.\n2. Lord Reading was the Viceroy when it came to India in 1928.\nWhich of the statements given above is/are correct?",
    S12,
    "Why: All seven members were British members of Parliament, and so Indians met it with black flags and 'Simon Go Back'. Statement 2 is wrong: Lord Irwin was the Viceroy; Reading had left in 1926. "
    "Grew from: 2018 Q87 (the boycott of the Simon Commission in the order of events). "
    "Family: it was set up in November 1927 to review the Act of 1919. Clement Attlee was one of its members. The Nehru Report of 1928 was the Indian answer.",
    k="stmt", a=0)

# 19 firsts
add(H, "Who was the first Secretary of State for India?",
    ["Lord Stanley", "Charles Wood", "John Morley", "Edwin Montagu"],
    "Why: The Government of India Act of 1858 made this post, and Lord Stanley was the first to hold it. Charles Wood came soon after him and is better known for the Despatch of 1854. "
    "Grew from: 2025 Q45 (firsts of British India). "
    "Family: Morley was Secretary of State for the 1909 reforms and Montagu for the 1919 reforms. The post had a Council of 15 members and ended in 1947.")

# 20 land revenue
add(H, "Under the Ryotwari system, the Company settled the land revenue directly with the:",
    ["individual cultivator", "zamindar", "village community", "village headman"],
    "Why: 'Ryot' means cultivator. Each ryot had his own agreement with the Government and no zamindar stood between them. "
    "Grew from: 2025 Q88 (the regions of the Ryotwari system). "
    "Family: the zamindar belongs to the Permanent Settlement (Bengal, 1793) and the village community to the Mahalwari system (the North-West). Alexander Reed and Thomas Munro built the Ryotwari system in Madras.")

# 21 national song stmt
add(H, "Consider the following statements about 'Vande Mataram':\n1. It was adopted as the National Song on 15 August 1947.\n2. It appears in the novel 'Anandamath'.\n3. Rabindranath Tagore sang it at the Calcutta session of the Congress in 1896.\nWhich of the statements given above are correct?",
    S3,
    "Why: Statement 1 is wrong. The Constituent Assembly gave it the place of National Song on 24 January 1950, the day Jana Gana Mana became the National Anthem. Bankim Chandra Chattopadhyay wrote it and put it in Anandamath (1882). "
    "Grew from: 2018 Q89 (the first hoisting of the national flag). "
    "Family: the song completed 150 years on 7 November 2025, and the celebration ran for a year. Jana Gana Mana was first sung at the Calcutta session of 1911.",
    k="stmt", a=1)

# 22 education NOT
add(H, "Which one of the following pairs of commission or plan and its main subject is NOT correctly matched?",
    ["Raleigh Commission (1902) – Primary education", "Sadler Commission (1917) – Calcutta University", "Sargent Plan (1944) – Education after the War", "Radhakrishnan Commission (1948) – University education"],
    "Why: The Raleigh Commission, set up by Lord Curzon, was about universities. It led to the Indian Universities Act of 1904. Primary education was the main subject of the Hunter Commission of 1882. "
    "Grew from: 2025 Q81 (the order of the commissions). "
    "Family: Wood's Despatch (1854), Hunter (1882), Raleigh (1902), Sadler (1917), Hartog (1929), Sargent (1944), Radhakrishnan (1948), Mudaliar on secondary education (1952), Kothari (1964).",
    k="not")

# 23 revolutionaries
add(H, "Who was the first President of the Ghadar Party, founded in 1913?",
    ["Sohan Singh Bhakna", "Lala Har Dayal", "Kartar Singh Sarabha", "Rash Behari Bose"],
    "Why: Sohan Singh Bhakna was its President and Lala Har Dayal its General Secretary. Har Dayal is the trap because he was the best-known leader and thinker of the party. "
    "Grew from: 2018 Q30 (the headquarters of the Ghadar Party at San Francisco). "
    "Family: the office was called Yugantar Ashram and the paper was 'Ghadar' (revolt). Kartar Singh Sarabha was hanged in 1915 in the Lahore Conspiracy Case.")

# 24 acts
add(H, "Which Act first said that no Indian should be kept out of a post under the Company because of religion, birthplace, descent or colour?",
    ["Charter Act, 1833", "Charter Act, 1813", "Charter Act, 1853", "Government of India Act, 1858"],
    "Why: Section 87 of the Charter Act of 1833 said this, but it stayed mostly on paper. The Queen's Proclamation of 1858 repeated the promise. The Act of 1853 is the trap: it opened the civil service to a competitive examination. "
    "Grew from: 2021 Q23 (the Charter Act of 1813) and 2025 Q38. "
    "Family: 1833 also made the Governor-General of Bengal the Governor-General of India (Bentinck), added a Law Member (Macaulay) and ended the Company's trade.")

# 25 organisations
add(H, "Which association was formed in 1885 by Pherozeshah Mehta, K. T. Telang and Badruddin Tyabji?",
    ["Bombay Presidency Association", "Poona Sarvajanik Sabha", "East India Association", "Madras Mahajana Sabha"],
    "Why: These three leaders of Bombay formed the Bombay Presidency Association in January 1885, the year the Congress was born. "
    "Grew from: 2025 Q57 (the founder of the Central National Mohammedan Association). "
    "Family: the Poona Sarvajanik Sabha (1870) is linked with M. G. Ranade and G. V. Joshi, the East India Association (London, 1866) with Dadabhai Naoroji, and the Madras Mahajana Sabha (1884) with M. Veeraraghavachariar and G. Subramania Iyer.")

# 26 viceroys
add(H, "Who was the Viceroy of India when the Quit India Movement began?",
    ["Lord Linlithgow", "Lord Wavell", "Lord Willingdon", "Lord Irwin"],
    "Why: Lord Linlithgow was Viceroy from 1936 to 1943, the longest term of all. The Quit India resolution was passed on 8 August 1942. Wavell came only in October 1943. "
    "Grew from: 2018 Q86 and 2025 Q10 (the Viceroy of an event) and 2018 Q87 (the order of movements). "
    "Family: the August Offer (1940) and the Cripps Mission (1942) were also in his time. Irwin had the Dandi March (1930), Willingdon the Poona Pact (1932), and Wavell the Cabinet Mission (1946).")

# 27 economic NOT
add(H, "Which one of the following was NOT a part of the 'Drain of Wealth' described by Dadabhai Naoroji?",
    ["Wages paid to Indian workers on the railways", "Home Charges paid in England", "Savings sent home by British officers", "Interest on debt owed to Britain"],
    "Why: The drain was the wealth that left India and brought nothing back. Wages paid to Indian workers stayed inside the country, so they were not a part of it. "
    "Grew from: 2021 Q27 (the result of deindustrialisation). "
    "Family: Home Charges were what India paid for the India Office in London, pensions and the army. Naoroji's book is 'Poverty and Un-British Rule in India' (1901); R. C. Dutt wrote 'The Economic History of India'.",
    k="not")

# 28 ina
add(H, "Subhas Chandra Bose announced the Provisional Government of Free India (Azad Hind) at Singapore on:",
    ["21 October 1943", "4 July 1943", "30 December 1943", "14 April 1944"],
    "Why: The Provisional Government was announced on 21 October 1943. The other dates are near it: on 4 July 1943 Bose took over the Indian Independence League, on 30 December 1943 he raised the flag at Port Blair, and on 14 April 1944 the INA raised the flag at Moirang in Manipur. "
    "Grew from: 2018 Q33 (the place where it was set up). "
    "Family: the INA was first formed by Captain Mohan Singh in 1942. The INA trials took place at the Red Fort in 1945–46, and Bhulabhai Desai led the defence.")

# 29 labour
add(H, "The Social Service League, which worked for factory workers in Bombay, was founded in 1911 by:",
    ["N. M. Joshi", "Hriday Nath Kunzru", "G. K. Gokhale", "Lala Lajpat Rai"],
    "Why: N. M. Joshi founded it to give workers night schools, libraries and legal help. He later helped to start the AITUC in 1920. Kunzru founded the Seva Samiti at Allahabad (1914). "
    "Grew from: 2025 Q58 (N. M. Joshi and the Trade Union Congress; Lajpat Rai and the Servants of the People Society). "
    "Family: Gokhale founded the Servants of India Society (1905), Lajpat Rai the Servants of the People Society (1921) and Gandhi the Ahmedabad Textile Labour Association (2018 Q67).")

# 30 tribal
add(H, "The 'Ulgulan' (the Great Tumult) of 1899–1900 was led by:",
    ["Birsa Munda", "Sidhu and Kanhu", "Alluri Sitarama Raju", "Tilka Manjhi"],
    "Why: Birsa Munda led the Mundas of the Ranchi region against landlords, moneylenders and British rule. He died in Ranchi jail in June 1900. "
    "Grew from: the syllabus line on the freedom struggle; the papers have not asked a tribal revolt yet. "
    "Family: his birthday, 15 November, is Janjatiya Gaurav Divas. Sidhu and Kanhu led the Santhals (1855), Alluri Sitarama Raju the Rampa revolt (1922), and Bakshi Jagabandhu the Paika Rebellion of Odisha (1817).")
