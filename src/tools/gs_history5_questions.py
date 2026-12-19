# GS Modern History Mock 05: 100 questions, all on British rule and the freedom struggle (19 Dec 2026).
# Drawn with draw.py ga --topics his --n 100 --seed 725296. Questions are in slot order.
# First option is right unless a is given.

S3 = ["Only 1 and 2", "Only 2 and 3", "Only 1 and 3", "1, 2 and 3"]
def M(a, b, c, d):
    return "a-%d, b-%d, c-%d, d-%d" % (a, b, c, d)

META = dict(
    paper="ga",
    title="ASO GS Modern History Mock 05 (100 questions)",
    hub_title="Modern History 100 · GS Mock 05",
    link_title="Modern History 100 mock",
    masthead="GS History 05",
    heading="General Studies Paper I · Modern History Mock 05",
    tagline="100 questions on<br><b>modern history and the freedom struggle</b><br>and nothing else.",
    key="aso-gs-history-5",
    code="HIS5",
    out="ga/mocks/modern-history-5.html",
    minutes=90,
    seed=725296,
    order="given",
    topic="his",
    date="19 Dec 2026",
    draw="python3 scripts/draw.py ga --topics his --n 100 --seed 725296",
    intro=[
        "This is a full-length mock on one topic only: British rule and the freedom struggle. It runs from the wars of the East India Company to the first years after 1947. The plan was drawn by probability, so the kinds of question the examiner likes most, such as Acts, sessions, the press, Viceroys and education, come most often.",
        "Four questions are exact past questions, from 2021 and 2025. The other 96 take a topic the examiner likes and ask it from a new side. Every explanation says why the answer is right, what it grew from, and the facts that sit next to it.",
    ],
    weights_note="Topics follow the 2018, 2021 and 2025 papers, limited to modern history. The answer key is ours; OPSC has not published one.",
)

Q = []
def add(q, o, e, k="one", n=False, c=False, a=None, **x):
    d = dict(s="Modern History", q=q, o=o, e=e, k=k, n=n, c=c, a=a); d.update(x); Q.append(d)

# 1 acts NOT
add("Which one of the following statements about Pitt's India Act, 1784 is NOT correct?",
    ["It ended the Company's monopoly of trade with India.", "It set up a Board of Control in London.", "It cut the Governor-General's Council to three members.", "It gave Bengal more control over Bombay and Madras."],
    "Why: The trade monopoly with India ended only with the Charter Act of 1813. Pitt's Act was about political control: a Board of Control watched the Company's civil, military and revenue work, while the Directors kept the trade. "
    "Grew from: 2025 Q76 (a wrongly matched Act). "
    "Family: the Regulating Act of 1773 came before it, to bring the Company under Parliament for the first time. The 1813 Act left the Company its monopoly of tea and of trade with China.", k="not")
# 2 gandhi
add("After his arrest on 9 August 1942, where was Mahatma Gandhi kept as a prisoner?",
    ["Aga Khan Palace, Poona", "Ahmednagar Fort", "Yerwada Jail, Poona", "Naini Jail, Allahabad"],
    "Why: Gandhi was held in the Aga Khan Palace at Poona till May 1944. His wife Kasturba and his secretary Mahadev Desai both died there. Ahmednagar Fort is the trap: Nehru, Patel, Azad and other Working Committee members were held there. "
    "Grew from: 2018 Q87 (the order of Gandhi's movements). "
    "Family: Nehru wrote 'The Discovery of India' in Ahmednagar Fort. Gandhi was in Yerwada Jail in 1932 when the Poona Pact was made.")
# 3 REPEAT
add("Deindustrialisation was the result of:",
    ["An effort by the colonial rulers to destroy India's economy", "India's industry not being able to adjust to modern industrial production", "Lack of scientific and technical education in India", "India not having easy access to petroleum sources"],
    "Why: British policy let machine-made cloth into India almost free of duty, while Indian cloth paid heavy duties in Britain. So weavers and other craftsmen lost their work and went back to the land. Option two blames Indian industry itself, which is the trap. "
    "Family: the Charter Act of 1813 opened India to all British traders. Dadabhai Naoroji's Drain of Wealth and R. C. Dutt's 'Economic History of India' describe the same damage.", src="2021 Q27")
# 4 labour NOT
add("Who among the following was NOT jailed in the Kanpur Bolshevik Conspiracy Case of 1924?",
    ["P. C. Joshi", "S. A. Dange", "Muzaffar Ahmed", "Shaukat Usmani"],
    "Why: Dange, Muzaffar Ahmed, Shaukat Usmani and Nalini Gupta were jailed in the Kanpur case. P. C. Joshi was still a student then; he was tried later, in the Meerut Conspiracy Case of 1929. "
    "Grew from: 2025 Q97 (who was NOT linked with a left party). "
    "Family: the Peshawar cases (1922 to 1927) came first, then Kanpur (1924) and Meerut (1929 to 1933). All three were meant to stop communism in India. Joshi became General Secretary of the Communist Party in 1935.", k="not")
# 5 education
add("The universities opened at Calcutta, Bombay and Madras in 1857 were modelled on the University of:",
    ["London", "Oxford", "Cambridge", "Edinburgh"],
    "Why: Like London University then, the three Indian universities did not teach; they held examinations and gave degrees, while colleges did the teaching. Wood's Despatch of 1854 had asked for this plan. Oxford and Cambridge were teaching universities with their own colleges. "
    "Grew from: 2025 Q81 (education commissions in order). "
    "Family: Lord Canning was Governor-General in 1857. The Indian Universities Act of 1904 and the Sadler Commission of 1917 later pushed universities to teach as well.")
# 6 acts
add("Which Act ended the East India Company's monopoly of the tea trade and of trade with China?",
    ["Charter Act, 1833", "Charter Act, 1813", "Charter Act, 1853", "Charter Act, 1793"],
    "Why: The monopoly ended in two steps. The Act of 1813 opened trade with India, but left tea and China to the Company. The Act of 1833 took those away too. If the question says only 'trade with India', the answer is 1813. "
    "Grew from: 2021 Q23 (the Charter Act of 1813) and 2025 Q76. "
    "Family: the 1833 Act also added a Law Member, Macaulay, to the Council. The 1853 Act was the last Charter Act and fixed no time limit for the Company's rule.")
# 7 INA
add("Who was the chief defence lawyer of the INA officers tried at the Red Fort in 1945?",
    ["Bhulabhai Desai", "Tej Bahadur Sapru", "Asaf Ali", "Kailash Nath Katju"],
    "Why: Bhulabhai Desai led the defence and argued that soldiers of a government at war are not criminals. The other three were also in the defence team, so the word 'chief' decides the answer. Jawaharlal Nehru too put on a lawyer's gown again for this trial. "
    "Grew from: 2018 Q33 (Bose's Provisional Government). "
    "Family: the three officers in the first trial were Shah Nawaz Khan, P. K. Sahgal and G. S. Dhillon: a Muslim, a Hindu and a Sikh. They were found guilty, but Auchinleck let them go.")
# 8 sessions stmt
add("Consider the following statements about the Faizpur session of the Congress (1936):\n1. Jawaharlal Nehru presided over it.\n2. Faizpur lies in present-day Gujarat.\n3. It adopted a programme for farmers.\nWhich of the statements given above are correct?",
    S3, "Why: Nehru presided and the session passed an agrarian programme asking for lower rent and revenue. Statement 2 is the trap: Faizpur is in the Jalgaon district of Maharashtra, not in Gujarat. "
    "Grew from: 2025 Q31 (statements about the Karachi session). "
    "Family: Nehru also presided at Lucknow earlier in 1936, where the All India Kisan Sabha was born. Haripura (1938), under Subhas Bose, is the village session in Gujarat.", k="stmt", a=2)
# 9 viceroys
add("The policy of 'masterly inactivity' towards Afghanistan is linked with which Viceroy?",
    ["Sir John Lawrence", "Lord Lytton", "Lord Dufferin", "Lord Lansdowne"],
    "Why: John Lawrence (1864 to 1869) kept out of the fight for the Afghan throne, so his policy was called masterly inactivity. Lytton did the opposite: his forward policy led to the Second Afghan War in 1878. "
    "Grew from: 2025 Q10 (a policy and its Viceroy). "
    "Family: Lansdowne's time brought the Durand Line of 1893. Lawrence also made Simla the regular summer capital in 1864.")
# 10 revolutionaries
add("Who defended Aurobindo Ghose in the Alipore Bomb Case of 1908–09?",
    ["Chittaranjan Das", "Bhulabhai Desai", "Motilal Nehru", "Surendranath Banerjea"],
    "Why: C. R. Das, then a young barrister, won Aurobindo's release in 1909 and became famous. Aurobindo's brother Barindra Kumar Ghosh was found guilty and sent to the Andamans. "
    "Grew from: 2018 Q30 (revolutionary groups). "
    "Family: the case began after Khudiram Bose and Prafulla Chaki threw a bomb at Muzaffarpur in April 1908, meant for the judge Kingsford. After his release Aurobindo left politics and went to Pondicherry in 1910.")
# 11 press match
add("Match List I (paper brought out abroad) with List II (person linked with it):\nList I\na. The Indian Sociologist\nb. Bande Mataram, of the Paris group\nc. Ghadar\nd. Free Hindustan\nList II\n1. Lala Har Dayal\n2. Taraknath Das\n3. Shyamji Krishna Varma\n4. Madam Bhikaji Cama",
    [M(3,4,1,2), M(4,3,1,2), M(3,4,2,1), M(3,1,4,2)],
    "Why: Shyamji Krishna Varma ran The Indian Sociologist from London (1905), Madam Cama brought out Bande Mataram from Europe (1909), Har Dayal edited Ghadar at San Francisco (1913), and Taraknath Das ran Free Hindustan in North America (1908). "
    "Grew from: 2018 Q30 (the Ghadar Party) and 2021 Q28 (people and papers). "
    "Family: do not mix up the two papers named Bande Mataram. The Calcutta daily of 1906 was Bipin Chandra Pal's and Aurobindo Ghose's.", k="match")
# 12 land
add("The 'Sunset Law' under the Permanent Settlement meant that:",
    ["an estate could be sold if its revenue was not paid by sunset on the due date", "farmers had to leave the fields by sunset", "the settlement would come to an end after thirty years", "land lying empty went back to the Company at the end of the year"],
    "Why: The zamindar had to pay a fixed sum by sunset on a fixed day. If he failed, his estate was put up for auction. Many old zamindars lost their land in this way, and city merchants bought it. "
    "Grew from: 2025 Q88 (land revenue systems). "
    "Family: Cornwallis brought in the Permanent Settlement in 1793 for Bengal, Bihar and Orissa. The revenue was fixed for ever, so thirty years is the trap: that belongs to ryotwari and mahalwari settlements.")
# 13 expansion NOT
add("Which one of the following pairs (battle – war) is NOT correctly matched?",
    ["Wandiwash, 1760 – First Carnatic War", "Porto Novo, 1781 – Second Anglo-Mysore War", "Laswari, 1803 – Second Anglo-Maratha War", "Chillianwala, 1849 – Second Anglo-Sikh War"],
    "Why: Wandiwash was fought in the Third Carnatic War (1758 to 1763), where Eyre Coote beat the French under Count de Lally. The First Carnatic War ended as early as 1748. "
    "Grew from: 2018 Q26 (Wandiwash ended the French challenge). "
    "Family: Eyre Coote also beat Haidar Ali at Porto Novo. Lake won at Laswari and Arthur Wellesley at Assaye, both in 1803. After Gujarat (February 1849), Punjab was annexed.", k="not")
# 14 viceroys match
add("Match List I (Viceroy) with List II (event in his time):\nList I\na. Lord Mayo\nb. Lord Lansdowne\nc. Lord Curzon\nd. Lord Linlithgow\nList II\n1. Agricultural research institute at Pusa\n2. Cripps Mission\n3. First step to share finances with the provinces\n4. Age of Consent Act",
    [M(3,4,1,2), M(4,3,1,2), M(3,1,4,2), M(2,4,1,3)],
    "Why: Mayo's resolution of 1870 gave provinces fixed grants for some subjects. Lansdowne's time saw the Age of Consent Act of 1891, Curzon set up the Pusa institute in Bihar, and Cripps came in 1942 under Linlithgow. "
    "Grew from: 2018 Q86 and 2025 Q10 (the Ilbert Bill and its Viceroy). "
    "Family: Mayo also founded Mayo College at Ajmer. Linlithgow was the longest-serving Viceroy (1936 to 1943).", k="match")
# 15 leaders
add("Who said, 'Political freedom is the life-breath of a nation'?",
    ["Aurobindo Ghose", "Bal Gangadhar Tilak", "Bipin Chandra Pal", "Subhas Chandra Bose"],
    "Why: Aurobindo Ghose wrote this in 1907, in his articles on passive resistance. He meant that social reform or industry cannot come before freedom. Tilak is the trap, because his line 'Swaraj is my birthright' carries the same idea. "
    "Grew from: 2025 Q96 (what was said by and about a leader). "
    "Family: Aurobindo's early articles 'New Lamps for Old' (1893) attacked the Moderates. He later wrote 'The Life Divine' at Pondicherry.")
# 16 press match
add("Match List I (early newspaper or journal) with List II (person linked with it):\nList I\na. Bombay Samachar\nb. Som Prakash\nc. Tattwabodhini Patrika\nd. Darpan\nList II\n1. Debendranath Tagore\n2. Fardunji Marzban\n3. Balshastri Jambhekar\n4. Dwarkanath Vidyabhushan",
    [M(2,4,1,3), M(4,2,1,3), M(2,1,4,3), M(3,4,1,2)],
    "Why: Fardunji Marzban began Bombay Samachar in Gujarati in 1822; it is still printed. Dwarkanath Vidyabhushan edited Som Prakash (1858), Debendranath Tagore started Tattwabodhini Patrika (1843), and Jambhekar's Darpan (1832) was the first Marathi newspaper. "
    "Grew from: 2025 Q64 (papers and founders). "
    "Family: Som Prakash was one of the first papers punished under the Vernacular Press Act of 1878. Ishwar Chandra Vidyasagar was behind its founding.", k="match")
# 17 symbols NOT
add("Which one of the following statements about the National Flag of India is NOT correct?",
    ["Its length is twice its height.", "Its wheel has 24 spokes.", "The Constituent Assembly adopted it on 22 July 1947.", "Its wheel is taken from Ashoka's Lion Capital at Sarnath."],
    "Why: The ratio of length to height is 3 : 2, so the length is one and a half times the height. The other three statements are true. "
    "Grew from: 2018 Q89 (where the flag was first hoisted: Calcutta). "
    "Family: Pingali Venkayya of Andhra showed Gandhi his flag design in 1921. The Congress adopted the tricolour with the spinning wheel in 1931. The Ashoka wheel took the place of the spinning wheel in 1947.", k="not")
# 18 states
add("Rani Chennamma, who fought the British in 1824 when they refused to accept her adopted son, was the queen of:",
    ["Kittur", "Jhansi", "Ramgarh", "Sivaganga"],
    "Why: Kittur is in the Belagavi district of Karnataka. Chennamma's men killed the British Collector Thackeray, but she was caught and died in prison in 1829. This came more than twenty years before Dalhousie's Doctrine of Lapse. "
    "Grew from: 2021 Q22 (rulers and their states). "
    "Family: Velu Nachiyar ruled Sivaganga in Tamil Nadu, Avantibai ruled Ramgarh in Madhya Pradesh, and Lakshmibai ruled Jhansi. Sangolli Rayanna carried on Chennamma's fight till 1831.")
# 19 economy
add("The commission that inquired into the Bengal Famine of 1943 was headed by:",
    ["Sir John Woodhead", "Sir James Lyall", "Sir Antony MacDonnell", "Sir George Campbell"],
    "Why: The Famine Inquiry Commission of 1944 was led by John Woodhead. The other three belong to earlier famines: Campbell to the Orissa famine of 1866, Lyall to the commission of 1898, and MacDonnell to that of 1900. "
    "Grew from: 2021 Q27 (the economic harm of British rule). "
    "Family: the first Famine Commission (1880) was under Strachey and led to the Famine Code of 1883. Linlithgow was Viceroy when the 1943 famine began, and Wavell took over that October.")
# 20 gandhi
add("On which date did Mahatma Gandhi come back to India from South Africa, a day now kept as Pravasi Bharatiya Divas?",
    ["9 January 1915", "26 January 1915", "2 October 1914", "30 January 1916"],
    "Why: Gandhi landed at Bombay on 9 January 1915. India keeps 9 January as the day of Indians living abroad, because he was the best-known Indian to return. "
    "Grew from: 2018 Q32 (an exact Gandhi date). "
    "Family: he founded his first ashram at Kochrab, Ahmedabad, in May 1915 and moved to Sabarmati in 1917. Gokhale told him to travel for a year before speaking on politics. His first struggle in India was Champaran (1917).")
# 21 states
add("Which territory did the Nizam of Hyderabad hand over to the British in 1853, under Lord Dalhousie, to pay for troops?",
    ["Berar", "Sambalpur", "Khandesh", "Baghelkhand"],
    "Why: The Nizam could not pay for the Hyderabad Contingent, a force he had to keep up, so Dalhousie took the cotton land of Berar. This was not the Doctrine of Lapse, since the Nizam was alive and stayed on his throne. "
    "Grew from: 2021 Q22 (Hyderabad and its rulers). "
    "Family: Sambalpur (1849) was a lapse case. Curzon made the Nizam lease Berar for ever in 1902. Berar is the Vidarbha side of today's Maharashtra.")
# 22 order
add("Arrange the following in the order in which they came, earliest first:\n1. Fort William College, Calcutta\n2. Cornwallis Code\n3. Regulating Act\n4. East India College, Haileybury",
    ["3, 2, 1, 4", "3, 1, 2, 4", "2, 3, 1, 4", "3, 2, 4, 1"],
    "Why: The Regulating Act came in 1773, the Cornwallis Code in 1793, Fort William College in 1800 and the college at Haileybury, England, in 1806. The trap is the last pair: Wellesley trained officers in Calcutta first, and the Directors then set up their own college in England. "
    "Grew from: 2021 Q24 (the colonial courts in order). "
    "Family: the Cornwallis Code split revenue work from justice. Haileybury closed in 1858, after open competition began.", k="order")
# 23 firsts
add("Who was the first Chief Justice of the Federal Court of India, which opened in 1937?",
    ["Sir Maurice Gwyer", "Sir Elijah Impey", "Sir Patrick Spens", "Harilal J. Kania"],
    "Why: Maurice Gwyer led the Federal Court from 1937 to 1943. Impey is the trap: he was first Chief Justice of the Supreme Court at Calcutta in 1774. "
    "Grew from: 2025 Q45 (Impey) and 2025 Q38 (the Act that created the Federal Court). "
    "Family: Spens came after Gwyer. Kania was the last Chief Justice of the Federal Court and the first of the Supreme Court of India in 1950. Gwyer was also Vice-Chancellor of Delhi University.")
# 24 culture NOT
add("Which one of the following pairs (institution – founder) is NOT correctly matched?",
    ["Bharatiya Vidya Bhavan – C. Rajagopalachari", "Visva-Bharati – Rabindranath Tagore", "Kerala Kalamandalam – Vallathol Narayana Menon", "Kalakshetra – Rukmini Devi Arundale"],
    "Why: K. M. Munshi founded the Bharatiya Vidya Bhavan at Bombay in 1938. Rajagopalachari's books on the Ramayana and the Mahabharata were printed by it, which makes the trap. "
    "Grew from: 2018 Q82 and 2021 Q26 (culture questions). "
    "Family: Tagore opened Visva-Bharati at Santiniketan in 1921. Vallathol began Kalamandalam in 1930 to save Kathakali, and Rukmini Devi set up Kalakshetra at Madras in 1936 for Bharatanatyam.", k="not")
# 25 land
add("Who worked with Lord Cornwallis on the Bengal land settlement, but did not want it made permanent at once?",
    ["Sir John Shore", "Philip Francis", "Holt Mackenzie", "Charles Grant"],
    "Why: John Shore was the revenue expert. He wanted a trial of ten years first, because the Company did not yet know what the land could yield. Cornwallis did not agree, and made the ten-year settlement of 1790 permanent in 1793. "
    "Grew from: 2025 Q88 (land revenue systems). "
    "Family: Shore followed Cornwallis as Governor-General (1793 to 1798). Philip Francis had argued for a permanent settlement in the 1770s. Holt Mackenzie belongs to Mahalwari.")
# 26 expansion match
add("Match List I (treaty) with List II (war that it ended or was linked with):\nList I\na. Treaty of Aix-la-Chapelle, 1748\nb. Treaty of Mangalore, 1784\nc. Treaty of Lahore, 1846\nd. Treaty of Gandamak, 1879\nList II\n1. Second Anglo-Mysore War\n2. Second Anglo-Afghan War\n3. First Carnatic War\n4. First Anglo-Sikh War",
    [M(3,1,4,2), M(1,3,4,2), M(3,1,2,4), M(3,4,1,2)],
    "Why: Aix-la-Chapelle gave Madras back to the English and ended the First Carnatic War. Mangalore was signed with Tipu Sultan on equal terms. Lahore followed the British win at Sobraon, and Gandamak closed the first part of the Second Afghan War. "
    "Grew from: 2018 Q71 (the Treaty of Bassein). "
    "Family: the Second Carnatic War ended with the Treaty of Pondicherry (1754) and the Third with the Treaty of Paris (1763).", k="match")
# 27 1857
add("The General Service Enlistment Act of 1856, which angered the sepoys before the Revolt, required new recruits to:",
    ["serve overseas if ordered", "give up caste marks on parade", "use the Enfield rifle", "serve without a pension"],
    "Why: New soldiers of the Bengal Army had to promise to go wherever they were sent, even across the sea. Many high-caste sepoys believed that crossing the sea would cost them their caste. "
    "Grew from: 2018 Q29 (where the Revolt began). "
    "Family: this Act was passed under Canning. Ending the foreign service allowance was one more complaint. The greased cartridges of the Enfield rifle were the immediate cause, not the subject of this Act.")
# 28 judicial
add("Which Governor-General abolished the Provincial Courts of Appeal and Circuit in 1831?",
    ["Lord William Bentinck", "Lord Cornwallis", "Lord Hastings", "Lord Auckland"],
    "Why: Cornwallis had set up these four courts in 1793, but by Bentinck's time they were slow and full of old cases. Bentinck closed them and gave their work to commissioners and district judges. "
    "Grew from: 2021 Q24 (the ladder of colonial courts). "
    "Family: the four courts sat at Calcutta, Dacca, Murshidabad and Patna. Bentinck also set up a separate Sadr Diwani and Sadr Nizamat Adalat at Allahabad, and let Indian languages be used in lower courts.")
# 29 acts match
add("Match List I (Act) with List II (Governor-General or Viceroy at that time):\nList I\na. Indian Slavery Act, 1843\nb. Arms Act, 1878\nc. Indian Universities Act, 1904\nd. Defence of India Act, 1915\nList II\n1. Lord Curzon\n2. Lord Hardinge II\n3. Lord Ellenborough\n4. Lord Lytton",
    [M(3,4,1,2), M(4,3,1,2), M(3,4,2,1), M(3,1,4,2)],
    "Why: Ellenborough's time (1842 to 1844) saw the Act that ended the legal standing of slavery. Lytton's Arms Act made Indians take a licence for weapons, but left Europeans free. Curzon tightened control of universities, and Hardinge II passed the wartime Act. "
    "Grew from: 2025 Q76 (Acts and years). "
    "Family: the Arms Act and the Vernacular Press Act came in the same year, 1878. The Rowlatt Act of 1919 carried on the powers of the 1915 Act.", k="match")
# 30 order
add("Arrange the following in the order in which they came, earliest first:\n1. Indian Evidence Act\n2. Opening of the Supreme Court at Bombay\n3. Ilbert Bill\n4. Opening of the Calcutta High Court",
    ["2, 4, 1, 3", "4, 2, 1, 3", "2, 1, 4, 3", "2, 4, 3, 1"],
    "Why: The Supreme Court at Bombay opened in 1824, the Calcutta High Court in 1862, the Evidence Act came in 1872 and the Ilbert Bill in 1883. High Courts took the place of the old Supreme Courts, so the Supreme Court must come first. "
    "Grew from: 2021 Q24 (order of courts) and 2025 Q10 (the Ilbert Bill). "
    "Family: the Supreme Court at Calcutta dates from 1774 and the one at Madras from 1801. James Fitzjames Stephen drafted the Evidence Act.", k="order")
# 31 press
add("'Samachar Darpan', one of the first Bengali newspapers (1818), was brought out by:",
    ["the Baptist missionaries of Serampore", "the Asiatic Society of Bengal", "the Brahmo Samaj", "the teachers of Hindu College"],
    "Why: The missionaries William Carey, Joshua Marshman and William Ward worked from Serampore, then a Danish town near Calcutta. J. C. Marshman edited the paper. The Brahmo Samaj was formed only in 1828. "
    "Grew from: 2025 Q64 (who founded which paper). "
    "Family: the Serampore press also printed the monthly Digdarshan in 1818 and the Bible in many Indian languages, Odia among them. Rammohan Roy's Sambad Kaumudi (1821) was partly a reply to missionary writing.")
# 32 viceroys
add("The first complete census taken at one time across British India, in 1881, was held under which Viceroy?",
    ["Lord Ripon", "Lord Mayo", "Lord Lytton", "Lord Dufferin"],
    "Why: The 1881 census was the first to cover the country at the same time, and it came in Ripon's term (1880 to 1884). Mayo is the trap: the first attempt, in 1872, was planned in his time but was not done everywhere on one date. "
    "Grew from: 2018 Q86 and 2025 Q10 (Lord Ripon). "
    "Family: since 1881 a census has come every ten years, till the 2021 one was put off. In the same year, 1881, Ripon's government passed the first Factory Act.")
# 33 organisations
add("The Madras Mahajana Sabha (1884) was founded by:",
    ["M. Viraraghavachariar, G. Subramania Iyer and P. Anandacharlu", "Pherozeshah Mehta, K. T. Telang and Badruddin Tyabji", "M. G. Ranade, G. V. Joshi and S. H. Chiplunkar", "Sisir Kumar Ghosh, Motilal Ghosh and Sambhu Charan Mukherjee"],
    "Why: Viraraghavachariar and Subramania Iyer were also behind 'The Hindu', so the Sabha and the paper share founders. Each wrong option belongs to another city: Mehta's group to Bombay, Ranade's to Poona and the Ghosh brothers to Calcutta. "
    "Grew from: 2025 Q57 (who founded an early association). "
    "Family: Anandacharlu became Congress President in 1891. The Indian League (1875) was Sisir Kumar Ghosh's body, and the Bombay Presidency Association came in 1885.")
# 34 organisations
add("Fergusson College at Poona was opened in 1885 by which body?",
    ["Deccan Education Society", "Poona Sarvajanik Sabha", "Servants of India Society", "Satyashodhak Samaj"],
    "Why: Tilak, G. G. Agarkar and their friends began the New English School in 1880, formed the Deccan Education Society in 1884 and opened Fergusson College in 1885. The idea was cheap, national education run by Indians. "
    "Grew from: 2025 Q57 (organisations and founders). "
    "Family: the college took its name from James Fergusson, Governor of Bombay. Gokhale taught there for years. Tilak left the Society in 1890 after a quarrel. Willingdon College, Sangli, is run by the same body.")
# 35 sessions
add("Who presided over the Calcutta session of the Indian National Congress in December 1928?",
    ["Motilal Nehru", "Jawaharlal Nehru", "M. A. Ansari", "Subhas Chandra Bose"],
    "Why: Motilal Nehru presided, and the session gave the British one year to accept the Nehru Report. When the year ran out, his son Jawaharlal presided at Lahore in 1929. Ansari had presided at Madras in 1927. "
    "Grew from: 2025 Q31, which wrongly put Motilal Nehru at Karachi. "
    "Family: Motilal was President twice, at Amritsar (1919) and at Calcutta (1928). At Calcutta, Subhas Bose and Jawaharlal Nehru wanted full freedom at once, not Dominion Status.")
# 36 leaders NOT
add("Which one of the following titles is NOT correctly matched with its leader?",
    ["Lokanayak – Vinoba Bhave", "Andhra Kesari – T. Prakasam", "Deshapriya – Jatindra Mohan Sengupta", "Periyar – E. V. Ramasamy"],
    "Why: Lokanayak, 'leader of the people', is Jayaprakash Narayan. Vinoba Bhave is called Acharya. Prakasam got his name, 'Lion of Andhra', after he bared his chest to police guns in the Simon Commission protest at Madras in 1928. "
    "Grew from: 2025 Q96 (titles and leaders). "
    "Family: Deshbandhu is C. R. Das and Deshapriya is J. M. Sengupta, so do not swap them. Madan Mohan Malaviya is Mahamana, and C. F. Andrews is Deenabandhu.", k="not")
# 37 1857 NOT
add("Who among the following did NOT join the rebels in the Revolt of 1857?",
    ["Jayajirao Sindhia of Gwalior", "Shah Mal of Baraut", "Nahar Singh of Ballabhgarh", "Birjis Qadr of Awadh"],
    "Why: Sindhia stayed loyal to the British, though his own troops joined Tantia Tope and Rani Lakshmibai. Shah Mal led Jat farmers in western Uttar Pradesh, Nahar Singh was hanged at Delhi, and the boy Birjis Qadr was crowned at Lucknow by his mother, Hazrat Mahal. "
    "Grew from: 2025 Q75 (leaders and centres). "
    "Family: Holkar of Indore, the Nizam and the Sikh chiefs of Patiala and Nabha also stood by the British. Canning called such princes 'breakwaters in the storm'.", k="not")
# 38 culture
add("The prayer 'Asato ma sad gamaya' (lead me from untruth to truth) comes from the:",
    ["Brihadaranyaka Upanishad", "Mundaka Upanishad", "Bhagavad Gita", "Atharva Veda"],
    "Why: This peace prayer is in the Brihadaranyaka Upanishad, one of the oldest and longest Upanishads. Mundaka is the trap, because 'Satyameva Jayate' comes from there. "
    "Grew from: 2021 Q26 ('Ekam sat' from the Vedas). "
    "Family: the next lines ask to be led from darkness to light and from death to life. The Brihadaranyaka belongs to the Shukla Yajur Veda, and has the talks of Yajnavalkya with Gargi and Maitreyi.")
# 39 revolutionaries
add("Who shot dead A. M. T. Jackson, the Collector of Nasik, in December 1909?",
    ["Anant Laxman Kanhere", "Damodar Chapekar", "Khudiram Bose", "Vasudev Balwant Phadke"],
    "Why: Kanhere, a member of the Abhinav Bharat group, shot Jackson in a Nasik theatre and was hanged in 1910. Damodar Chapekar is the trap: he and his brother killed the plague officer Rand at Poona in 1897. "
    "Grew from: 2018 Q30 (revolutionary groups). "
    "Family: Ganesh Savarkar's sentence of transport for life was the reason for the Jackson killing. The case led to V. D. Savarkar's arrest in London in 1910. Phadke led an armed rising in 1879.")
# 40 firsts
add("Who was the first Indian to sit as a judge of the Calcutta High Court, in 1863?",
    ["Shambhunath Pandit", "Syed Mahmood", "Romesh Chunder Mitra", "Badruddin Tyabji"],
    "Why: Shambhunath Pandit, a Kashmiri Brahmin living in Calcutta, took his seat in 1863, one year after the High Court opened. Syed Mahmood was the first Indian judge at Allahabad. "
    "Grew from: 2025 Q45 (firsts in law and government). "
    "Family: Romesh Chunder Mitra was the first Indian to act as Chief Justice of Calcutta, in 1882. Badruddin Tyabji, Congress President of 1887, became a judge of the Bombay High Court.")
# 41 firsts
add("Who became the first elected Indian President (Speaker) of the Central Legislative Assembly, in 1925?",
    ["Vithalbhai Patel", "G. V. Mavalankar", "Sir Frederick Whyte", "Sir Abdur Rahim"],
    "Why: Vithalbhai Patel, elder brother of Vallabhbhai, won the post in 1925 as a Swaraj Party man. Frederick Whyte, before him, had been named by the government and was not an Indian. "
    "Grew from: 2025 Q45 (firsts). "
    "Family: the 1919 Act created the Assembly, and the post was then called President. Abdur Rahim held it from 1935 to 1945. Mavalankar was the last President and then the first Speaker of the Lok Sabha in 1952.")
# 42 culture
add("The saying 'Vasudhaiva Kutumbakam' (the world is one family), used for India's G20 year, is found in the:",
    ["Maha Upanishad", "Isha Upanishad", "Rig Veda", "Manusmriti"],
    "Why: The line comes in the Maha Upanishad, a minor Upanishad. It says that small minds ask 'is this man mine or a stranger?', but for the large-hearted the whole earth is a family. Rig Veda is the trap, because 'Ekam sat' comes from there. "
    "Grew from: 2021 Q26 (the source of a Sanskrit line). "
    "Family: the words are cut at the entrance of the Parliament House. India led the G20 in 2023 with the theme 'One Earth, One Family, One Future'.")
# 43 states
add("Which princely State was placed under direct British rule in 1831 and given back to its royal family in 1881?",
    ["Mysore", "Baroda", "Awadh", "Travancore"],
    "Why: Bentinck took over Mysore from Krishnaraja Wodeyar III after a farmers' revolt, saying he ruled badly. Fifty years later Ripon gave it back to Chamarajendra Wodeyar; this is called the Rendition of Mysore. "
    "Grew from: 2021 Q22 (the Wodeyars of Mysore). "
    "Family: the Wodeyars had been put back on the throne in 1799, after Tipu Sultan's death. Awadh was taken in 1856 for misrule and never given back. Mysore set up a Representative Assembly in 1881.")
# 44 labour
add("Which British communist was among those tried in the Meerut Conspiracy Case?",
    ["Philip Spratt", "C. F. Andrews", "Fenner Brockway", "Shapurji Saklatvala"],
    "Why: Three Englishmen were tried at Meerut: Philip Spratt, Ben Bradley and Lester Hutchinson. Spratt had been sent to India to build up workers' groups. Saklatvala is the trap: he was a communist Member of the British Parliament, but was not tried here. "
    "Grew from: 2025 Q58 and Q97 (left parties and their people). "
    "Family: 31 men were arrested in March 1929, and the case ran till 1933. Nehru, M. A. Ansari and others helped the defence.")
# 45 labour
add("The bombs thrown in the Central Legislative Assembly in April 1929 were a protest against the Public Safety Bill and the:",
    ["Trade Disputes Bill", "Rowlatt Bill", "Press (Emergency Powers) Bill", "Workmen's Compensation Bill"],
    "Why: The Public Safety Bill aimed at foreign communists, and the Trade Disputes Bill put limits on strikes. Bhagat Singh and B. K. Dutt threw harmless bombs 'to make the deaf hear', and let themselves be arrested. "
    "Grew from: 2025 Q58 (the labour movement). "
    "Family: the Trade Disputes Act was passed in 1929. The Workmen's Compensation Act came earlier, in 1923, and helped workers hurt at work. The Press (Emergency Powers) Act came in 1931.")
# 46 states
add("Velu Thampi, who rose against the British in 1808–09, was the Diwan (chief minister) of:",
    ["Travancore", "Mysore", "Hyderabad", "Cochin"],
    "Why: Velu Thampi Dalawa of Travancore fought the Resident Macaulay over heavy payments under the subsidiary alliance. Cochin is the trap: its minister, Paliath Achan, joined him, but Velu Thampi served Travancore. "
    "Grew from: 2021 Q22 (people and their States). "
    "Family: his call to the people in January 1809 is known as the Kundara Proclamation. He killed himself to avoid capture. The Resident was Colin Macaulay, not the T. B. Macaulay of the education Minute.")
# 47 viceroys
add("The 'Breakdown Plan', a secret plan to pull the British out of India province by province, was drawn up by:",
    ["Lord Wavell", "Lord Mountbatten", "Lord Linlithgow", "Lord Ismay"],
    "Why: In 1946 Wavell feared that law and order would fail, so he planned a step-by-step withdrawal to the Muslim-majority provinces. London turned it down and replaced him with Mountbatten in 1947. "
    "Grew from: 2025 Q10 (a Viceroy and his work). "
    "Family: do not mix this up with the Wavell Plan of 1945, which was about an Indian Executive Council and led to the Simla Conference. Mountbatten's first draft was the 'Plan Balkan'; his final plan is the 3 June Plan.")
# 48 revolutionaries
add("Who shot dead Michael O'Dwyer, the former Governor of Punjab, at London in March 1940?",
    ["Udham Singh", "Madan Lal Dhingra", "Ajit Singh", "Kartar Singh Sarabha"],
    "Why: Udham Singh killed O'Dwyer at Caxton Hall, since O'Dwyer had been Lieutenant-Governor of Punjab at the time of Jallianwala Bagh and had supported General Dyer. Dhingra is the trap: he killed Curzon Wyllie in London, but in 1909. "
    "Grew from: 2018 Q30 (Punjabi revolutionaries abroad). "
    "Family: Dyer gave the order to fire; O'Dwyer backed him. Dyer died in 1927. Udham Singh was hanged in July 1940, and gave his name as Ram Mohammad Singh Azad.")
# 49 firsts NOT
add("Which one of the following pairs about the first Cabinet of free India (1947) is NOT correct?",
    ["Finance – John Mathai", "Education – Maulana Abul Kalam Azad", "Law – B. R. Ambedkar", "Home – Sardar Vallabhbhai Patel"],
    "Why: The first Finance Minister of free India was R. K. Shanmukham Chetty, who gave the first Budget on 26 November 1947. John Mathai took over only in 1948; in 1947 he had Railways. "
    "Grew from: 2025 Q45 (which 'first' is NOT correct). "
    "Family: Baldev Singh had Defence, Rajkumari Amrit Kaur Health, Syama Prasad Mookerjee Industry, and Jagjivan Ram Labour. Nehru kept Foreign Affairs himself.", k="not")
# 50 labour
add("Who presided over the first open conference of the Communists of India, held at Kanpur in December 1925?",
    ["M. Singaravelu Chettiar", "M. N. Roy", "S. A. Dange", "Satyabhakta"],
    "Why: Singaravelu of Madras was President. Satyabhakta is the trap, since he called the conference but did not preside. M. N. Roy was abroad at the time. "
    "Grew from: 2025 Q58 and Q97 (left parties and people). "
    "Family: Singaravelu also held India's first May Day meeting, at Madras on 1 May 1923. Roy had formed a party at Tashkent in 1920. This is why some books give 1920 and others 1925 as the birth of the Communist Party of India.")
# 51 culture
add("Swami Vivekananda's call, 'Arise, awake, and stop not till the goal is reached', was based on a verse of the:",
    ["Katha Upanishad", "Kena Upanishad", "Sama Veda", "Yoga Sutra"],
    "Why: The Sanskrit words 'Uttishthata jagrata' come in the Katha Upanishad, where Yama, the god of death, teaches the boy Nachiketa. Vivekananda gave the words his own free translation. "
    "Grew from: 2021 Q26 (the source of a famous line). "
    "Family: Vivekananda founded the Ramakrishna Mission in 1897. His birthday, 12 January, is National Youth Day. Subhas Bose called him the spiritual father of the modern national movement.")
# 52 revolutionaries
add("Who wrote 'The Philosophy of the Bomb', the HSRA's reply to Gandhi's article 'The Cult of the Bomb'?",
    ["Bhagwati Charan Vohra", "Bhagat Singh", "Sachindranath Sanyal", "Ram Prasad Bismil"],
    "Why: Vohra wrote it with the help of Chandrashekhar Azad, and it came out in January 1930. Gandhi had blamed the revolutionaries after the bomb on Lord Irwin's train in December 1929. Bhagat Singh was in jail then, and his famous essay is 'Why I am an Atheist'. "
    "Grew from: 2018 Q30 (revolutionary groups). "
    "Family: Sachindranath Sanyal wrote 'Bandi Jiwan'. Vohra died in May 1930 while testing a bomb. His wife was Durgawati Devi, called Durga Bhabhi.")
# 53 gandhi
add("The Vaikom Satyagraha of 1924–25 was held to win for the lower castes the right to:",
    ["use the public roads around a temple", "draw water from a public tank", "enter the Guruvayur temple", "send their children to State schools"],
    "Why: At Vaikom in Travancore, people called 'untouchable' could not even walk on the roads near the Shiva temple. The satyagraha asked for the roads, not for entry into the temple. Gandhi went there in March 1925. "
    "Grew from: 2018 Q87 (Gandhi-age movements). "
    "Family: water from a tank was Ambedkar's Mahad Satyagraha (1927). Guruvayur was a later struggle (1931–32) under K. Kelappan. Travancore opened its temples to all Hindus in 1936.")
# 54 culture
add("The painting 'Bharat Mata' (1905), made in the time of the Swadeshi Movement, is the work of:",
    ["Abanindranath Tagore", "Raja Ravi Varma", "Nandalal Bose", "Jamini Roy"],
    "Why: Abanindranath Tagore, a nephew of Rabindranath, showed Mother India as a calm woman in saffron with four hands that hold a book, rice, cloth and beads. It became a picture of Swadeshi. "
    "Grew from: 2018 Q82 and 2021 Q26 (culture). "
    "Family: he led the Bengal School and helped found the Indian Society of Oriental Art in 1907. His student Nandalal Bose did the art of the Constitution and the Haripura posters of 1938. Ravi Varma used a European oil style.")
# 55 1857 NOT
add("Which one of the following pairs (book on the Revolt of 1857 – author) is NOT correctly matched?",
    ["The Great Rebellion – R. C. Majumdar", "Eighteen Fifty-Seven – S. N. Sen", "The Causes of the Indian Revolt – Sir Syed Ahmad Khan", "The Indian War of Independence, 1857 – V. D. Savarkar"],
    "Why: 'The Great Rebellion' is by Asoka Mehta. Majumdar's book is 'The Sepoy Mutiny and the Revolt of 1857'. S. N. Sen's book was the official history, written for the hundred years in 1957. "
    "Grew from: 2025 Q75 and 2018 Q29 (the Revolt of 1857). "
    "Family: Syed Ahmad Khan wrote in Urdu in 1859 that Indians had no voice in the law-making councils. Savarkar's book came out in 1909 and was banned.", k="not")
# 56 acts
add("Under the dyarchy of the Government of India Act, 1919, which one of the following was a 'transferred' subject?",
    ["Education", "Police", "Land revenue", "Irrigation"],
    "Why: Provincial subjects were cut in two. Transferred subjects such as education, public health and local self-government went to Indian ministers who answered to the council. Reserved subjects such as police, justice, land revenue and irrigation stayed with the Governor. "
    "Grew from: 2025 Q38 (the 1935 Act) and 2018 Q28 (Acts). "
    "Family: ministers had the work but not the money, as finance was reserved. The 1935 Act ended this in the provinces. The 1919 Act is also called the Montagu–Chelmsford Reforms.")
# 57 order
add("Arrange the civil courts of Bengal under Lord Cornwallis from the lowest to the highest:\n1. Provincial Court of Appeal\n2. Munsif's Court\n3. Sadr Diwani Adalat\n4. Zilla (District) Court",
    ["2, 4, 1, 3", "4, 2, 1, 3", "2, 1, 4, 3", "2, 4, 3, 1"],
    "Why: A small case began with the Munsif, an Indian judge. Above him stood the Zilla Court under a British judge, then one of the four Provincial Courts, and then the Sadr Diwani Adalat at Calcutta. "
    "Grew from: 2021 Q24, which gave the ladder without the Provincial Court. "
    "Family: from the Sadr Diwani Adalat a big case could go to the King-in-Council in London. 'Diwani' means civil and 'Nizamat' or 'Faujdari' means criminal.", k="order")
# 58 tribal
add("The Santhal Hul (rebellion) of 1855–56 was led by:",
    ["Sidhu and Kanhu", "Budhu Bhagat and Joa Bhagat", "Tirot Singh and Bar Manik", "Gomdhar Konwar and Piyali Phukan"],
    "Why: The brothers Sidhu and Kanhu Murmu called thousands of Santhals together at Bhognadih in June 1855, against moneylenders, zamindars and the Company. Their brothers Chand and Bhairav fought with them. Budhu Bhagat is the trap: he led the Kol rising of 1831–32. "
    "Grew from: the peasant and tribal line of syllabus topic (c), not yet asked directly. "
    "Family: the British made a separate district, Santhal Parganas, after the revolt. Tirot Singh led the Khasis and Gomdhar Konwar the Ahoms. 30 June is Hul Diwas.")
# 59 acts
add("The Act of Settlement of 1781 was passed mainly to:",
    ["limit the powers of the Supreme Court at Calcutta", "fix the land revenue of Bengal for ever", "set up the Board of Control", "let Christian missionaries enter India"],
    "Why: The Regulating Act did not make clear who was above whom, so the Supreme Court and the Governor-General's Council fought. The 1781 Act said that the Court could not try the Governor-General and Council for their official acts, nor deal with revenue matters. "
    "Grew from: 2025 Q76 (Acts) and 2025 Q45 (Impey). "
    "Family: it is also called the Amending Act or the Declaratory Act of 1781. The word 'Settlement' is the trap: land revenue was fixed in 1793.")
# 60 acts NOT
add("Which one of the following Acts is NOT correctly matched with its year?",
    ["Punjab Land Alienation Act – 1919", "Female Infanticide Prevention Act – 1870", "Native Marriage Act – 1872", "Ancient Monuments Preservation Act – 1904"],
    "Why: The Punjab Land Alienation Act came in 1900, under Curzon. It stopped farm land from passing to moneylenders. In 1919 the laws to remember are the Rowlatt Act and the Government of India Act. "
    "Grew from: 2025 Q76, which asked the same kind of pair. "
    "Family: the Native Marriage Act, pushed by Keshab Chandra Sen, fixed the marriage age at 14 for girls and 18 for boys. The Ancient Monuments Act is also from Curzon's time.", k="not")
# 61 culture
add("In the old Indian picture of the world, the island-continent in which India (Bharatavarsha) lies is called:",
    ["Jambudvipa", "Plakshadvipa", "Pushkaradvipa", "Shakadvipa"],
    "Why: Hindu, Buddhist and Jain texts place India in the south of Jambudvipa, 'the island of the jambu tree', with Mount Meru at its middle. The other three are further island-continents in the Puranas. "
    "Grew from: 2018 Q82 (Mount Meru as the centre of the universe). "
    "Family: the Puranas speak of seven such islands, each with a ring of sea around it. Ashoka used the name Jambudvipa for his land in a Minor Rock Edict.")
# 62 land
add("The Bombay Survey System of 1835, which fixed land revenue field by field, was the work of:",
    ["Goldsmid and Wingate", "Bird and Thomason", "Read and Munro", "Cornwallis and Shore"],
    "Why: H. E. Goldsmid and George Wingate measured each field in the Deccan, graded its soil and fixed the revenue for thirty years. The other pairs belong to other systems: Bird and Thomason to Mahalwari, Read and Munro to Ryotwari in Madras, and Cornwallis and Shore to Bengal. "
    "Grew from: 2025 Q88 (Ryotwari in Madras and Bombay). "
    "Family: Elphinstone was Governor of Bombay when ryotwari began there. Heavy revenue and debt led to the Deccan Riots of 1875.")
# 63 sessions stmt
add("Consider the following statements about the Nagpur session of the Congress (December 1920):\n1. C. Vijayaraghavachariar presided over it.\n2. It made the goal Swaraj by peaceful and legitimate means.\n3. M. A. Jinnah spoke against Non-Cooperation there.\nWhich of the statements given above are correct?",
    S3, "Why: All three are true. Nagpur confirmed the Non-Cooperation plan of the Calcutta special session and changed the Congress aim from self-rule by constitutional means to Swaraj. Jinnah disliked mass action and left the Congress soon after. "
    "Grew from: 2025 Q31 (three statements on one session). "
    "Family: Nagpur also set up a Working Committee of 15 and opened membership at four annas a year. Lala Lajpat Rai presided over the special session at Calcutta in September 1920.", k="stmt", a=3)
# 64 press
add("The newspaper 'The Tribune' was started at Lahore in 1881 by:",
    ["Dyal Singh Majithia", "Lala Lajpat Rai", "Lala Hansraj", "Sir Ganga Ram"],
    "Why: Sardar Dyal Singh Majithia, a rich Sikh of liberal views, started The Tribune. Lajpat Rai is the trap, since his papers were The Punjabee, The People and the Urdu Bande Mataram. "
    "Grew from: 2025 Q96 (Lajpat Rai's paper) and 2025 Q64 (founders). "
    "Family: after Partition the paper moved and is now printed from Chandigarh. Dyal Singh also left money for Dyal Singh College. Lala Hansraj led the DAV school at Lahore (1886).")
# 65 reform
add("'One caste, one religion, one God for mankind' was the message of:",
    ["Sree Narayana Guru", "Kandukuri Veeresalingam", "Jyotirao Phule", "Dayananda Saraswati"],
    "Why: Sree Narayana Guru of Kerala, born in the Ezhava caste, taught this and opened temples to everyone. The SNDP Yogam was formed in 1903 to spread his work, with Dr Palpu and the poet Kumaran Asan. "
    "Grew from: the reform line of syllabus topic (c), next to 2025 Q57 (founders). "
    "Family: Veeresalingam worked for widow remarriage in Andhra. Phule founded the Satyashodhak Samaj (1873). Dayananda's call was 'Back to the Vedas'. The Guru met Gandhi in 1925 at the time of the Vaikom Satyagraha.")
# 66 organisations
add("Who was the first President of the Harijan Sevak Sangh, founded in 1932?",
    ["G. D. Birla", "B. R. Ambedkar", "Jamnalal Bajaj", "M. C. Rajah"],
    "Why: The industrialist Ghanshyam Das Birla was President, and Amritlal Thakkar (Thakkar Bapa) was Secretary. Gandhi set up the body just after the Poona Pact to fight untouchability. Ambedkar was not its head; he wanted political rights, not only service. "
    "Grew from: 2025 Q57 (organisations). "
    "Family: the first name was the All India Anti-Untouchability League. Gandhi then began his Harijan tour (1933–34), part of it on foot in Odisha. Ambedkar founded the Depressed Classes Institute, or Bahishkrit Hitakarini Sabha, in 1924.")
# 67 revolutionaries NOT
add("Which one of the following pairs (organisation – founder) is NOT correctly matched?",
    ["Naujawan Bharat Sabha – Sachindranath Sanyal", "Mitra Mela – V. D. Savarkar", "Anushilan Samiti, Calcutta – Pramathanath Mitra", "Indian Independence League – Rash Behari Bose"],
    "Why: Bhagat Singh founded the Naujawan Bharat Sabha at Lahore in 1926, to bring young people into the struggle. Sachindranath Sanyal helped found the Hindustan Republican Association in 1924. "
    "Grew from: 2018 Q30 (the Ghadar Party). "
    "Family: Mitra Mela (1899) grew into Abhinav Bharat in 1904. Anushilan began in 1902, and Pulin Behari Das ran its Dacca branch. Rash Behari Bose gave the League to Subhas Bose in 1943.", k="not")
# 68 economy
add("The first successful cotton textile mill of Bombay was planned in 1854 by:",
    ["Cowasji Nanabhai Davar", "Jamsetji Tata", "Dwarkanath Tagore", "Premchand Roychand"],
    "Why: Davar, a Parsi businessman, founded the Bombay Spinning and Weaving Company in 1854, and the mill began work in 1856. Jamsetji Tata came later, with the Empress Mill at Nagpur in 1877. "
    "Grew from: 2021 Q27 (industry under British rule). "
    "Family: cotton mills were mostly in Indian hands, while jute and tea were in British hands. Dwarkanath Tagore started Carr, Tagore and Company in 1834. Tata Iron and Steel came up at Sakchi, now Jamshedpur, in 1907.")
# 69 press
add("Which editor was jailed in 1883 for contempt of court over an article in his paper 'The Bengalee'?",
    ["Surendranath Banerjea", "Bal Gangadhar Tilak", "Motilal Ghosh", "Kristo Das Pal"],
    "Why: Banerjea had criticised Justice Norris of the Calcutta High Court for bringing a holy stone image into court. He was jailed for two months, and students protested in the streets. Tilak's well-known jail terms, for sedition, came in 1897 and 1908. "
    "Grew from: 2025 Q64 and 2021 Q28 (papers and editors). "
    "Family: this was the same year as the Ilbert Bill row. Motilal Ghosh edited Amrita Bazar Patrika, and Kristo Das Pal the Hindoo Patriot. Banerjea's life story is called 'A Nation in Making'.")
# 70 sessions
add("Who presided over the Bombay session of the Congress in October 1934?",
    ["Rajendra Prasad", "Vallabhbhai Patel", "Jawaharlal Nehru", "M. A. Ansari"],
    "Why: Rajendra Prasad presided at Bombay in 1934. Soon after this session Gandhi gave up his membership of the Congress, to work on village uplift. Patel had presided in 1931 and Nehru was to preside in 1936. "
    "Grew from: 2025 Q31 and 2018 Q88 (sessions and Presidents). "
    "Family: this session set up the All India Village Industries Association, with J. C. Kumarappa. Prasad led the party again in 1939, after Subhas Bose stepped down. He became the first President of India in 1950.")
# 71 expansion
add("In which battle of 1759 did the English defeat the Dutch in Bengal?",
    ["Battle of Bedara", "Battle of Swally", "Battle of Adyar", "Battle of Ambur"],
    "Why: At Bedara, near Chinsurah, the English ended the hopes of the Dutch, who had been in secret talks with Mir Jafar. Each wrong option is a real battle: Swally (1612) was against the Portuguese, and Adyar (1746) and Ambur (1749) belong to the Carnatic Wars. "
    "Grew from: 2018 Q26 (the battle that ended the French challenge). "
    "Family: so the Portuguese lost at Swally, the Dutch at Bedara and the French at Wandiwash. The Dutch centre in Bengal was Chinsurah, and the French one was Chandernagore.")
# 72 REPEAT
add("Who founded the 'Central National Mohammedan Association' (1877-78)?",
    ["Sayyid Amir Ali", "Abdul Latif Khan", "Sayyid Ahmed Khan", "Muhammad Ali"],
    "Why: Syed Ameer Ali, a Calcutta lawyer and later a judge, founded it so that Muslims could take part in politics. Abdul Latif is the trap: his body is the Mohammedan Literary Society of 1863. "
    "Family: Sir Syed Ahmad Khan founded the Scientific Society (1864), the MAO College (1875) and the Muhammadan Educational Conference (1886). Ameer Ali wrote 'The Spirit of Islam', and in 1909 became the first Indian on the Judicial Committee of the Privy Council.", src="2025 Q57")
# 73 culture NOT
add("Which one of the following pairs (great saying – Upanishad) is NOT correctly matched?",
    ["Ayam Atma Brahma – Kena", "Tat Tvam Asi – Chandogya", "Aham Brahmasmi – Brihadaranyaka", "Prajnanam Brahma – Aitareya"],
    "Why: 'Ayam Atma Brahma' (this self is Brahman) is in the Mandukya Upanishad, the shortest of the main ones. These four lines are the Mahavakyas, one from each Veda. "
    "Grew from: 2021 Q26 (the source of 'Ekam sat'). "
    "Family: Aitareya belongs to the Rig Veda, Brihadaranyaka to the Yajur Veda, Chandogya to the Sama Veda and Mandukya to the Atharva Veda. Mundaka, with 'Satyameva Jayate', also belongs to the Atharva Veda.", k="not")
# 74 sessions
add("Who was the third woman to become President of the Indian National Congress, at Calcutta in 1933?",
    ["Nellie Sengupta", "Sucheta Kripalani", "Vijaya Lakshmi Pandit", "Kamala Nehru"],
    "Why: Nellie Sengupta, born in England and married to J. M. Sengupta, was chosen when the leaders were in jail and the session was banned. Sucheta Kripalani is the trap: she was the first woman Chief Minister of a State, not a Congress President. "
    "Grew from: 2018 Q88 (who presided where). "
    "Family: Annie Besant (Calcutta, 1917) was the first and Sarojini Naidu (Kanpur, 1925) the second. Madan Mohan Malaviya had been chosen for 1933, but was arrested on the way.")
# 75 land
add("Which land revenue system covered the largest share of British India?",
    ["Ryotwari", "Permanent Settlement", "Mahalwari", "Ijaradari (farming system)"],
    "Why: Ryotwari covered about 51 per cent of the land. Mahalwari covered about 30 per cent and the Permanent Settlement only about 19 per cent. The Permanent Settlement is the most famous, so many people choose it wrongly. "
    "Grew from: 2025 Q88 (where Ryotwari was used). "
    "Family: Ryotwari ran in Madras, Bombay, Berar and Assam. Mahalwari ran in the North-Western Provinces, Punjab and parts of Central India. Ijaradari, the auction of revenue rights, was Warren Hastings' five-year plan of 1772.")
# 76 firsts NOT
add("Which one of the following pairs (Indian woman – her 'first') is NOT correct?",
    ["Sarojini Naidu – first woman President of the UN General Assembly", "Rajkumari Amrit Kaur – first Health Minister of free India", "Cornelia Sorabji – first woman to practise law in India", "Sucheta Kripalani – first woman Chief Minister of a State"],
    "Why: Vijaya Lakshmi Pandit, Nehru's sister, was President of the UN General Assembly in 1953, the first woman from any country. Sarojini Naidu was the first woman Governor of a State. "
    "Grew from: 2025 Q45 (which 'first' is NOT correct). "
    "Family: Sucheta Kripalani led Uttar Pradesh from 1963. Cornelia Sorabji was also the first woman to study law at Oxford. Amrit Kaur helped to found AIIMS at Delhi.", k="not")
# 77 pacts
add("The C. R. Formula of 1944, drawn up by C. Rajagopalachari, offered the Muslim League:",
    ["a vote in Muslim-majority districts on separation, after the war", "one-third of all seats in the Central Assembly", "equal seats with the Congress in a federal Cabinet", "separate electorates in every province"],
    "Why: The League was to support the demand for freedom. In return, after the war, the people of Muslim-majority districts in the north-west and east would vote on whether to separate. "
    "Grew from: 2018 Q87 (the order of events in the Gandhi age). "
    "Family: the Gandhi–Jinnah talks of September 1944 were based on it and failed. Jinnah wanted only Muslims to vote, and called the offer a 'maimed' Pakistan. The Desai–Liaquat talks on equal seats came next, in 1945.")
# 78 leaders
add("The reformer who wrote under the name 'Lokahitawadi' was:",
    ["Gopal Hari Deshmukh", "Gopal Ganesh Agarkar", "Vishnushastri Chiplunkar", "Dhondo Keshav Karve"],
    "Why: Gopal Hari Deshmukh wrote his 'Hundred Letters' (Shatapatre) in the paper Prabhakar from 1848, attacking caste and the hold of priests. Agarkar is the trap: he ran the reform paper Sudharak. "
    "Grew from: 2025 Q96 (how leaders were known). "
    "Family: 'Lokahitawadi' means one who speaks for the people's good. Karve worked for widows and began the women's university in 1916. Chiplunkar wrote the 'Nibandhamala'.")
# 79 tribal Odisha
add("The Bhuyan rising of 1891 in the princely State of Keonjhar, in Odisha, was led by:",
    ["Dharanidhar Naik", "Laxman Naik", "Rendo Majhi", "Baji Rout"],
    "Why: Dharanidhar Naik led the Bhuyans against forced, unpaid labour and the harsh rule of King Dhanurjaya Bhanja. An earlier Keonjhar rising, in 1867–68, was led by Ratna Naik. "
    "Grew from: the peasant and tribal line of syllabus topic (c), with an Odisha side. "
    "Family: Laxman Naik of Koraput led the Mathili protest of 1942 and was hanged in 1943. Rendo Majhi led the Kondhs of Kalahandi in the 1850s. Baji Rout, a boat boy of Dhenkanal, was shot dead in 1938.")
# 80 education NOT
add("Which one of the following was NOT recommended by Wood's Despatch of 1854?",
    ["English as the medium of teaching in primary schools", "Grants-in-aid to private schools", "A department of public instruction in each province", "Schools for the training of teachers"],
    "Why: The Despatch wanted Indian languages in primary schools, both languages at the middle stage and English in higher education. So English from the first class was never its plan. "
    "Grew from: 2025 Q81 and 2021 Q23 (education policy). "
    "Family: Charles Wood was President of the Board of Control, and Dalhousie was Governor-General. The Despatch also asked for women's education and a chain of schools from village to university, unlike the 'downward filtration' idea.", k="not")
# 81 revolutionaries
add("In September 1932 Pritilata Waddedar led an attack on the European Club at Pahartali. This place is near:",
    ["Chittagong", "Dacca", "Midnapore", "Calcutta"],
    "Why: Pritilata was in Surya Sen's group, which had raided the Chittagong armoury in 1930. The club is said to have had a board that kept out 'dogs and Indians'. She took poison to avoid capture. "
    "Grew from: 2018 Q30 (revolutionary groups). "
    "Family: Kalpana Datta was her companion in the same group. Bina Das shot at Governor Stanley Jackson at Calcutta in 1932, and Santi Ghosh and Suniti Choudhury killed the Comilla magistrate in 1931. Chittagong is now in Bangladesh.")
# 82 land
add("Who is called the 'father of land settlement in northern India'?",
    ["Robert Merttins Bird", "James Thomason", "Thomas Munro", "Alexander Read"],
    "Why: Merttins Bird led the settlement of the North-Western Provinces from 1833, with maps of the fields and a list of rights for each village. Thomason is the trap: he carried the work on as Lieutenant-Governor after Bird. "
    "Grew from: 2025 Q88 (land revenue systems). "
    "Family: Holt Mackenzie first proposed the village settlement in 1822, and Bentinck's Regulation IX of 1833 made it work. Munro and Read belong to Ryotwari in the south.")
# 83 viceroys
add("The Statutory Civil Service, which kept some posts for Indians of good family, was begun by which Viceroy?",
    ["Lord Lytton", "Lord Ripon", "Lord Northbrook", "Lord Lansdowne"],
    "Why: Lytton's rules of 1878–79 let the government name Indians of good family to up to one-sixth of the posts held by the covenanted service. In the same years the top age for the ICS examination was cut from 21 to 19, which made it hard for Indians to sit the test in London. "
    "Grew from: 2025 Q10 (Viceroys and their work). "
    "Family: the Aitchison Commission of 1886 advised ending the Statutory service. Surendranath Banerjea toured India against the lower age limit.")
# 84 sessions stmt
add("Consider the following statements about the early sessions of the Congress:\n1. The first session was moved from Poona to Bombay because of cholera.\n2. The second session was held at Calcutta in 1886.\n3. About 1,000 delegates came to the first session.\nWhich of the statements given above are correct?",
    S3, "Why: Poona was the first choice, but cholera broke out there, so the meeting went to Gokuldas Tejpal Sanskrit College in Bombay. Only 72 delegates came, so statement 3 is wrong. "
    "Grew from: 2025 Q31 (statements about a session). "
    "Family: Dadabhai Naoroji presided at Calcutta in 1886, Badruddin Tyabji at Madras in 1887 and George Yule at Allahabad in 1888. Dufferin, the Viceroy, called the Congress a 'microscopic minority'.", k="stmt", a=0)
# 85 REPEAT
add("Which of the following statements about Lala Lajpat Rai are true?\ni. He was reverentially remembered by Indians as 'Uncrowned King of India'.\nii. He was a fearless journalist and founded and edited 'The Punjabee'.\niii. He also edited the Quarterly Journal of the 'Poona Sarvajanik Sabha'.\niv. He had the fighting spirit and pride in his Motherland characteristic of a true Arya Samajist.",
    ["i and ii", "ii and iii", "ii and iv", "i and iv"],
    "Why: Lajpat Rai was an Arya Samaj man from Punjab and was linked with The Punjabee. Statement iii is about Gokhale, who edited the Poona Sabha's journal. The first title does not belong to Lajpat Rai either; he was the Lion of Punjab, or Punjab Kesari. "
    "Family: he also founded the Servants of the People Society (1921), was the first President of the AITUC (1920), and wrote 'Unhappy India' in reply to Katherine Mayo's 'Mother India'.", k="stmt", a=2, src="2025 Q96")
# 86 firsts NOT
add("Which one of the following pairs (first of its kind in India – place) is NOT correct?",
    ["First telegraph line – Bombay to Thane", "First engineering college – Roorkee", "First jute mill – Rishra, near Calcutta", "First women's university – Poona"],
    "Why: The first telegraph line, an experimental one of 1850–51, ran from Calcutta to Diamond Harbour. Bombay to Thane is the first passenger railway (1853). Both came under Dalhousie, so they are easy to swap. "
    "Grew from: 2025 Q45 (which 'first' is NOT correct). "
    "Family: Roorkee's college of 1847 was later named after Thomason. The Rishra jute mill opened in 1855. D. K. Karve's women's university (1916) is now SNDT University, with its main office in Mumbai.", k="not")
# 87 economy
add("Under the guarantee system, the government promised private British railway companies in India a yearly return of:",
    ["5 per cent", "2 per cent", "10 per cent", "15 per cent"],
    "Why: If the line earned less than 5 per cent on the money put in, Indian taxpayers made up the gap. So the companies had no reason to save money, and nationalists counted this as part of the Drain of Wealth. "
    "Grew from: 2021 Q27 (the economic harm of British rule). "
    "Family: Dalhousie's Railway Minute of 1853 laid down the plan. The Acworth Committee (1921) advised State management, and the railway budget was separated from the general budget in 1924.")
# 88 land NOT
add("Which one of the following pairs (land revenue system – area) is NOT correctly matched?",
    ["Permanent Settlement – Berar", "Permanent Settlement – Banaras", "Ryotwari – Coorg", "Mahalwari – Punjab"],
    "Why: Berar was under Ryotwari, like the Bombay side next to it. Banaras surprises many people, but the Permanent Settlement was taken there in 1795. "
    "Grew from: 2025 Q88 (the region of the Ryotwari system). "
    "Family: the Permanent Settlement also covered Bengal, Bihar and the Northern Circars of Madras. After 1803, coastal Odisha (Cuttack, Puri, Balasore) had temporary settlements, not a permanent one.", k="not")
# 89 education
add("The Sargent Plan of 1944 aimed to bring Indian education up to the level of England in how many years?",
    ["40 years", "10 years", "20 years", "60 years"],
    "Why: John Sargent, the government's education adviser, set out a 40-year plan. It asked for free and compulsory schooling for children of 6 to 14. Critics said that 40 years was far too long. "
    "Grew from: 2025 Q81 (education commissions in order). "
    "Family: the B. G. Kher Committee later cut the time to 16 years. The order to keep in mind is Wood 1854, Hunter 1882, Raleigh 1902, Sadler 1917, Hartog 1929, Wardha 1937, Sargent 1944, Radhakrishnan 1948.")
# 90 states match
add("Match List I (18th-century ruler) with List II (state):\nList I\na. Suraj Mal\nb. Alivardi Khan\nc. Chait Singh\nd. Sawai Jai Singh\nList II\n1. Banaras\n2. Amber (Jaipur)\n3. Bharatpur\n4. Bengal",
    [M(3,4,1,2), M(4,3,1,2), M(3,4,2,1), M(2,4,1,3)],
    "Why: Suraj Mal was the great Jat ruler of Bharatpur. Alivardi Khan was Nawab of Bengal before Siraj-ud-Daulah. Chait Singh of Banaras was pressed for money by Warren Hastings. Jai Singh of Amber built Jaipur city and the Jantar Mantars. "
    "Grew from: 2021 Q21 and Q22 (rulers and their states). "
    "Family: the Chait Singh affair and the case of the Begums of Awadh were among the charges when Hastings was tried by Parliament. Murshid Quli Khan made Bengal free in practice in 1717.", k="match")
# 91 education
add("In the Anglicist–Orientalist debate of the 1830s, who was a leader of the Orientalist side?",
    ["H. T. Prinsep", "T. B. Macaulay", "Charles Trevelyan", "Alexander Duff"],
    "Why: Orientalists such as H. T. Prinsep and H. H. Wilson wanted public money to support Sanskrit, Arabic and Persian learning. The other three wanted Western learning in English, and they won with Macaulay's Minute in 1835. "
    "Grew from: 2021 Q23 (Clause 43 of the Charter Act of 1813). "
    "Family: the one lakh rupees of 1813 was what both sides were fighting over. Do not mix up H. T. Prinsep with his brother James Prinsep, who read the Brahmi script of Ashoka in 1837.")
# 92 firsts
add("K. G. Gupta and Syed Husain Bilgrami were in 1907 the first Indians to be appointed to the:",
    ["Council of the Secretary of State for India", "Viceroy's Executive Council", "House of Lords", "Judicial Committee of the Privy Council"],
    "Why: Secretary of State Morley took two Indians into his India Council in London in 1907. The Viceroy's Executive Council is the trap: S. P. Sinha was the first Indian there, in 1909. "
    "Grew from: 2025 Q45 (firsts in government). "
    "Family: the India Council was set up with 15 members by the Act of 1858. Sinha was also the first Indian in the House of Lords (1919), and Ameer Ali the first on the Judicial Committee of the Privy Council (1909).")
# 93 INA
add("In which country did Subhas Chandra Bose set up the Free India Centre in 1941, where people began to call him 'Netaji'?",
    ["Germany", "Japan", "Singapore", "Italy"],
    "Why: After his escape from Calcutta in January 1941, Bose reached Berlin through Kabul and Moscow. There he set up the Free India Centre, Azad Hind Radio and an Indian Legion of prisoners of war. Singapore came later, in 1943. "
    "Grew from: 2018 Q33 (the Provisional Government at Singapore). "
    "Family: he travelled out of India as Muhammad Ziauddin and then used the Italian name Orlando Mazzotta. 'Jai Hind' became the greeting in Germany. He left by submarine in February 1943 for Asia.")
# 94 labour
add("Registered workers' unions in India first got legal standing under the:",
    ["Trade Unions Act, 1926", "Factory Act, 1881", "Industrial Disputes Act, 1947", "Factory Act, 1911"],
    "Why: The Trade Unions Act of 1926 let unions register and protected their leaders from being taken to court for lawful strikes. The Factory Acts dealt with working hours and child labour, not with unions. "
    "Grew from: 2025 Q76 (the first Factory Act, 1881) and 2025 Q58 (trade unions). "
    "Family: the push came after a court case against B. P. Wadia's Madras Labour Union (1918) over the Binny mills. N. M. Joshi worked for the law in the Assembly. The Industrial Disputes Act came in 1947.")
# 95 press match
add("Match List I (paper) with List II (person linked with it):\nList I\na. Udant Martand\nb. Pratap, Kanpur\nc. Zamindar, Lahore\nd. The Leader, Allahabad\nList II\n1. Ganesh Shankar Vidyarthi\n2. Madan Mohan Malaviya\n3. Jugal Kishore Shukla\n4. Zafar Ali Khan",
    [M(3,1,4,2), M(1,3,4,2), M(3,1,2,4), M(3,4,1,2)],
    "Why: Jugal Kishore Shukla's Udant Martand (Calcutta, 1826) was the first Hindi newspaper. Vidyarthi ran Pratap from 1913, Zafar Ali Khan made Zamindar a strong Urdu voice, and Malaviya helped to found The Leader in 1909. "
    "Grew from: 2021 Q28 (Vidyarthi, Malaviya and other editors). "
    "Family: 30 May, the day Udant Martand began, is Hindi Journalism Day. Vidyarthi was killed in the Kanpur riots of 1931 while saving people. Bhagat Singh once wrote for Pratap.", k="match")
# 96 REPEAT (swapped in for slot 98's 2025 Q97)
add("Match List I with List II:\nList I\ni. Communist Party of India\nii. Servants of the People Society\niii. Indian Trade Union Congress\niv. Labour Swaraj Party\nList II\na. N. M. Joshi\nb. Qazi Nazrul Islam\nc. Lala Lajpat Rai\nd. M. N. Roy",
    ["i-d, ii-c, iii-a, iv-b", "i-c, ii-d, iii-b, iv-a", "i-a, ii-b, iii-c, iv-d", "i-c, ii-d, iii-a, iv-b"],
    "Why: M. N. Roy formed the Communist Party at Tashkent in 1920, Lajpat Rai the Servants of the People Society in 1921, N. M. Joshi helped start the Trade Union Congress in 1920, and the poet Nazrul Islam the Labour Swaraj Party in 1925. Lajpat Rai was the first President of the Trade Union Congress, so the Society must decide his place. "
    "Family: Gokhale's Servants of India Society (1905) is a different body. Joshi was a member of it and left the Trade Union Congress in 1929.", k="match", src="2025 Q58")
# 97 organisations
add("The Khudai Khidmatgars, also called the Red Shirts, worked mainly in:",
    ["the North-West Frontier Province", "Sindh", "Kashmir", "East Bengal"],
    "Why: Khan Abdul Ghaffar Khan built this body of Pathans, 'servants of God', around 1929. They took an oath of non-violence. Their clothes were dyed brick red, so people called them Red Shirts; they had nothing to do with communism. "
    "Grew from: 2025 Q57 (organisations and founders). "
    "Family: in April 1930 troops fired on them at the Qissa Khwani Bazaar in Peshawar, and the Garhwal Rifles under Chandra Singh Garhwali refused to shoot. Ghaffar Khan got the Bharat Ratna in 1987.")
# 98 labour NOT
add("Which one of the following pairs (farmers' leader – area of work) is NOT correctly matched?",
    ["Indulal Yagnik – Punjab", "N. G. Ranga – Andhra", "Baba Ramchandra – Awadh", "Swami Sahajanand Saraswati – Bihar"],
    "Why: Indulal Yagnik worked in Gujarat. He edited the bulletin of the All India Kisan Sabha and later led the movement for a separate Gujarat State. "
    "Grew from: 2025 Q97 (who was NOT linked with a left group). "
    "Family: the All India Kisan Sabha was formed at Lucknow in April 1936, with Sahajanand as President and Ranga as General Secretary. Baba Ramchandra had been an indentured worker in Fiji; he led the Awadh Kisan Sabha of 1920.", k="not")
# 99 order
add("Arrange the following institutions in the order in which they were set up, earliest first:\n1. Hindu College, Calcutta\n2. Calcutta Madrasa\n3. Bethune School, Calcutta\n4. Sanskrit College, Banaras",
    ["2, 4, 1, 3", "4, 2, 1, 3", "2, 1, 4, 3", "2, 4, 3, 1"],
    "Why: Warren Hastings set up the Calcutta Madrasa in 1781. Jonathan Duncan began the Sanskrit College at Banaras in 1791. Hindu College came in 1817 and Bethune's girls' school in 1849. The first two were for old learning, to train helpers for the courts; the last two were for modern learning. "
    "Grew from: 2025 Q81 (put education events in order). "
    "Family: Hindu College became Presidency College in 1855. Derozio taught there and led the Young Bengal group.", k="order")
# 100 viceroys
add("Which Governor-General founded Fort William College at Calcutta, to train the Company's young officers?",
    ["Lord Wellesley", "Lord Cornwallis", "Warren Hastings", "Lord Minto I"],
    "Why: Wellesley opened the college in 1800, so that new officers could learn Indian languages, law and history. The Directors in London did not like the cost and cut it down to a language school. Cornwallis is called the father of the civil service, which makes him the trap. "
    "Grew from: 2025 Q30 (Wellesley's press law of 1799). "
    "Family: Wellesley also brought in the Subsidiary Alliance and won the Fourth Anglo-Mysore War (1799). John Gilchrist taught Hindustani at the college, and William Carey taught Bengali.")
