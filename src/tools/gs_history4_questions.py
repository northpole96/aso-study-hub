# GS Modern History Mock 04: 30 questions on the freedom struggle, 1899 to 1947 only (19 Dec 2026).
# Not a random draw: the history map's families, with everything before 1899 left out. Order as written.
# First option is right unless a is given.

S3 = ["Only 1 and 2", "Only 2 and 3", "Only 1 and 3", "1, 2 and 3"]
def M(a, b, c, d):
    return "a-%d, b-%d, c-%d, d-%d" % (a, b, c, d)

META = dict(
    paper="ga",
    title="ASO GS Modern History Mock 04 (1899 to 1947)",
    hub_title="Freedom Struggle 1899–1947 · 30 · GS Mock 04",
    link_title="Freedom Struggle 1899–1947 mock",
    masthead="GS History 04",
    heading="General Studies Paper I · Modern History Mock 04",
    tagline="30 questions on<br><b>the freedom struggle, 1899 to 1947</b><br>from Curzon to Independence.",
    key="aso-gs-history-4",
    code="HIS4",
    out="ga/mocks/modern-history-4.html",
    minutes=27,
    seed=20261219,
    order="given",
    topic="his",
    date="19 Dec 2026",
    draw="Not drawn at random: the history map's families, limited to 1899 to 1947.",
    intro=[
        "This is a 30-question mock on one period only: 1899, when Lord Curzon became Viceroy, to 1947, when India became free. It covers Congress sessions, the Acts, the Viceroys, the press, Gandhi's movements, the talks of the 1930s and 1940s, peasant and labour groups, the revolutionaries, the INA and Odisha.",
        "Two questions are exact past questions, from 2018 and 2025. The other 28 take a topic the examiner likes and ask it from a side your earlier mocks have not used. Every explanation says why the answer is right, what it grew from, and the facts that sit next to it.",
    ],
    weights_note="Topics follow the 2018, 2021 and 2025 papers, limited to 1899 to 1947. The answer key is ours; OPSC has not published one.",
)

Q = []
def add(s, q, o, e, k="one", n=False, c=False, a=None, **x):
    d = dict(s=s, q=q, o=o, e=e, k=k, n=n, c=c, a=a); d.update(x); Q.append(d)
H = "Modern History"

# 1 sessions
add(H, "Who presided over the Calcutta session of the Indian National Congress in 1906, where 'Swaraj' was declared as the goal?",
    ["Dadabhai Naoroji", "Gopal Krishna Gokhale", "Rash Behari Ghosh", "Bal Gangadhar Tilak"],
    "Why: Dadabhai Naoroji was chosen because both the Moderates and the Extremists respected him, so a split was put off for a year. From the chair he named Swaraj, or self-rule, as the goal. Tilak is the trap: the Extremists wanted him, but he never became Congress President. "
    "Grew from: 2025 Q54 (the date of Poorna Swaraj) and 2018 Q88 (Gandhi's only session). "
    "Family: Gokhale presided at Banaras in 1905 and Rash Behari Ghosh at Surat in 1907, where the party split. Naoroji was President three times: 1886, 1893 and 1906.")

# 2 viceroys
add(H, "The Police Commission of 1902, set up by Lord Curzon, was headed by:",
    ["Andrew Fraser", "Thomas Raleigh", "Antony MacDonnell", "Colin Scott-Moncrieff"],
    "Why: Sir Andrew Fraser headed the Police Commission, which found the police badly trained and corrupt. All four men led a Curzon commission, so you must match the man to the subject. "
    "Grew from: 2025 Q10 (an event and its Viceroy) and 2025 Q81 (commissions). "
    "Family: Raleigh headed the Universities Commission (1902), MacDonnell the Famine Commission (1900) and Scott-Moncrieff the Irrigation Commission (1901). Curzon was Viceroy from 1899 to 1905.")

# 3 acts NOT
add(H, "Which one of the following statements about the Indian Councils Act, 1909 is NOT correct?",
    ["It made ministers in the provinces responsible to the legislature.", "It gave Muslims separate electorates.", "It let members ask supplementary questions.", "It allowed non-official majorities in the provincial councils."],
    "Why: Ministers answerable to a legislature came only with the 1919 Act, under dyarchy. The 1909 Act made the councils bigger and let members speak more, but the Government did not have to obey them. "
    "Grew from: 2018 Q28 (which Act brought elections) and 2025 Q76 (a wrongly matched Act). "
    "Family: the Act is also called the Morley–Minto Reforms, after Secretary of State Morley and Viceroy Minto. In the same year S. P. Sinha became the first Indian member of the Viceroy's Executive Council.",
    k="not")

# 4 gandhi
add(H, "During the Civil Disobedience Movement of 1930, who led the salt march from Tiruchirappalli to Vedaranyam?",
    ["C. Rajagopalachari", "K. Kelappan", "Sarojini Naidu", "K. Kamaraj"],
    "Why: C. Rajagopalachari (Rajaji) led this march on the Tanjore coast of the Madras Presidency in April 1930. K. Kelappan is the close trap: he led the salt march from Calicut to Payyanur in Malabar. "
    "Grew from: 2018 Q32 (the date Gandhi broke the salt law at Dandi). "
    "Family: Sarojini Naidu led the Dharasana raid in May 1930, Khan Abdul Ghaffar Khan led the movement at Peshawar, and in Odisha the main salt centre was Inchudi in Balasore.")

# 5 match viceroys
add(H, "Match List I (Viceroy) with List II (event in his time):\nList I\na. Lord Minto II\nb. Lord Hardinge II\nc. Lord Reading\nd. Lord Willingdon\nList II\n1. Chauri Chaura incident\n2. Foundation of Banaras Hindu University\n3. Communal Award\n4. Indian Press Act, 1910",
    [M(4, 2, 1, 3), M(2, 4, 1, 3), M(4, 2, 3, 1), M(4, 1, 2, 3)],
    "Why: Minto II was Viceroy from 1905 to 1910, so the Press Act of 1910 is his. Hardinge II laid the foundation stone of Banaras Hindu University in February 1916. Reading was Viceroy at the time of Chauri Chaura in February 1922, and Willingdon when the Communal Award came in August 1932. "
    "Grew from: 2018 Q86 and 2025 Q10 (the Viceroy of the Ilbert Bill). "
    "Family: the order is Curzon, Minto II, Hardinge II, Chelmsford, Reading, Irwin, Willingdon, Linlithgow, Wavell, Mountbatten.",
    k="match")

# 6 revolutionaries NOT
add(H, "Who among the following was NOT hanged in the Kakori Conspiracy Case?",
    ["Chandrashekhar Azad", "Ram Prasad Bismil", "Ashfaqulla Khan", "Rajendra Nath Lahiri"],
    "Why: Azad took part in the Kakori train action of August 1925, but the police never caught him. He died in a shoot-out at Allahabad in February 1931. "
    "Grew from: 2018 Q30 (the headquarters of the Ghadar Party). "
    "Family: four men were hanged in December 1927: Bismil, Ashfaqulla Khan, Roshan Singh and Rajendra Nath Lahiri. Azad then rebuilt the group as the Hindustan Socialist Republican Association at Delhi in 1928.",
    k="not")

# 7 acts stmt
add(H, "Consider the following statements about the Indian Independence Act, 1947:\n1. It kept the office of the Secretary of State for India.\n2. It ended British paramountcy over the princely States.\n3. It was passed by the British Parliament in July 1947.\nWhich of the statements given above are correct?",
    S3,
    "Why: The Act did away with the Secretary of State for India, so statement 1 is wrong. It ended paramountcy, which means Britain's control over the princely States. The Bill was passed in July 1947 and got royal assent on 18 July. "
    "Grew from: 2025 Q38 (where this Act was a wrong option). "
    "Family: the Act put the Mountbatten Plan of 3 June 1947 into law. It made two dominions, India and Pakistan, and each Constituent Assembly also became that country's law-making body.",
    k="stmt", a=1)

# 8 sessions
add(H, "Who was the President of the Indian National Congress when India became independent on 15 August 1947?",
    ["J. B. Kripalani", "Maulana Abul Kalam Azad", "Jawaharlal Nehru", "Rajendra Prasad"],
    "Why: Acharya J. B. Kripalani was elected for the Meerut session of November 1946 and was still President in August 1947. Nehru is the trap: he held the post for a short time in 1946 and gave it up after joining the Interim Government. "
    "Grew from: 2025 Q31 (who presided at Karachi). "
    "Family: Azad was President from 1940 to 1946, the longest run before freedom. Rajendra Prasad took over from Kripalani late in 1947, and Pattabhi Sitaramayya presided at Jaipur in 1948.")

# 9 labour repeat
add(H, "Who among the following was NOT associated with the Labour Swaraj Party (1925)?",
    ["S. A. Dange", "Muzaffar Ahmed", "Qazi Nazrul Islam", "Hemanta Kumar Sarkar"],
    "Why: The Labour Swaraj Party was a Bengal group. Muzaffar Ahmed, Qazi Nazrul Islam and Hemanta Kumar Sarkar all worked in it, while S. A. Dange worked in Bombay. "
    "Grew from: this is 2025 Q97 itself. 2025 Q58 also asked about the same party, so it came twice in one paper. "
    "Family: the party's paper was Langal (The Plough). It soon became the Peasants' and Workers' Party of Bengal. Dange and Muzaffar Ahmed were both accused in the Kanpur (1924) and Meerut (1929) conspiracy cases.",
    k="not", src="2025 Q97")

# 10 order 1905-09
add(H, "Arrange the following events in the order in which they took place, earliest first:\n1. Morley–Minto Reforms\n2. Founding of the Muslim League\n3. Partition of Bengal\n4. Surat split of the Congress",
    ["3, 2, 4, 1", "3, 4, 2, 1", "2, 3, 4, 1", "3, 2, 1, 4"],
    "Why: The Partition of Bengal took effect in October 1905, the Muslim League was founded at Dhaka in December 1906, the Congress split at Surat in December 1907, and the Morley–Minto Reforms came in 1909. The close pair is the League and the split, one year apart. "
    "Grew from: 2018 Q87 (the order of the national movements). "
    "Family: each step leads to the next. Partition brought Swadeshi, Swadeshi divided the Congress, and the British then offered reforms to win over the Moderates and the League. The Partition was cancelled in 1911.",
    k="order")

# 11 press year
add(H, "In which year did Mahatma Gandhi start the weekly 'Harijan'?",
    ["1933", "1919", "1925", "1942"],
    "Why: Harijan began in February 1933, when Gandhi was in Yervada jail, as part of his work against untouchability after the Poona Pact. 1919 is the trap, because that is when he took over Young India. "
    "Grew from: 2025 Q64 (which said correctly that Gandhi brought out Young India). "
    "Family: Indian Opinion (South Africa, 1903), Young India and Navajivan (1919), Harijan (English), Harijan Sevak (Hindi) and Harijan Bandhu (Gujarati). The Harijan Sevak Sangh was set up in 1932 with G. D. Birla as President.")

# 12 INA
add(H, "In April 1944, the Indian National Army hoisted its tricolour on the Indian mainland at:",
    ["Moirang", "Kohima", "Imphal", "Dimapur"],
    "Why: Colonel Shaukat Malik raised the flag at Moirang in Manipur on 14 April 1944. Imphal and Kohima are the traps: the INA and the Japanese attacked them but could not capture Imphal. "
    "Grew from: 2018 Q33 (where Bose set up the Provisional Government). "
    "Family: the Provisional Government was formed at Singapore in October 1943 and Bose hoisted the flag at Port Blair in December 1943. Moirang now has the INA Memorial.")

# 13 pacts stmt
add(H, "Consider the following statements about the Gandhi–Irwin Pact of March 1931:\n1. People living near the coast could make salt for their own use.\n2. The Government agreed to hold an inquiry into police excesses.\n3. Political prisoners not guilty of violence were to be set free.\nWhich of the statements given above are correct?",
    S3,
    "Why: Irwin agreed to the salt rule and to free the non-violent prisoners, but he refused the inquiry into the police. He also did not change the death sentence of Bhagat Singh, and this made many young people angry with the Pact. "
    "Grew from: 2025 Q31 (the Karachi session, which approved the Pact). "
    "Family: in return the Congress stopped Civil Disobedience and joined the Second Round Table Conference. The Pact was signed on 5 March 1931, and Bhagat Singh, Rajguru and Sukhdev were hanged on 23 March.",
    k="stmt", a=2)

# 14 education
add(H, "Who was the first Principal of the Bengal National College, opened at Calcutta in 1906 during the Swadeshi Movement?",
    ["Aurobindo Ghose", "Satish Chandra Mukherjee", "Rabindranath Tagore", "Ashutosh Mukherjee"],
    "Why: Aurobindo Ghose left his post at Baroda to become the first Principal. Satish Chandra Mukherjee is the trap: he founded the Dawn Society and ran the college as its Superintendent. "
    "Grew from: 2025 Q81 (education commissions in order). "
    "Family: the National Council of Education (1906) ran the college so that Indians could study outside the Government system. It later grew into Jadavpur University. Tagore built his own school at Santiniketan.")

# 15 1942 NOT
add(H, "Which one of the following pairs (place – leader of the struggle there in 1942–43) is NOT correctly matched?",
    ["Satara – Jayaprakash Narayan", "Ballia – Chittu Pandey", "Tamluk – Satish Chandra Samanta", "Mathili, Koraput – Laxman Naik"],
    "Why: The Prati Sarkar (parallel government) of Satara in Maharashtra was led by Nana Patil. Jayaprakash Narayan was famous in 1942 for another reason: he escaped from Hazaribagh jail and worked underground. "
    "Grew from: 2025 Q75 (the same kind of question on the centres of 1857). "
    "Family: people set up their own governments at Ballia (Uttar Pradesh), Tamluk (Bengal, the Jatiya Sarkar) and Satara, which lasted the longest. Laxman Naik, a tribal leader of Koraput in Odisha, was hanged in Berhampur jail in March 1943.",
    k="not")

# 16 sessions repeat
add(H, "The only session of the Indian National Congress presided over by Mahatma Gandhi was held at",
    ["Belgaum", "Faizpur", "Allahabad", "Karachi"],
    "Why: Gandhi presided only once, at Belgaum (now Belagavi, Karnataka) in December 1924. Karachi and Faizpur are famous for other reasons. "
    "Grew from: this is 2018 Q88 itself. "
    "Family: Sarojini Naidu followed him at Kanpur in 1925. Karachi (1931) was under Sardar Patel and passed the resolution on Fundamental Rights. Faizpur (1936) was under Nehru and was the first session held in a village.",
    src="2018 Q88")

# 17 revolutionaries
add(H, "Who shot dead the British official Curzon Wyllie in London in July 1909?",
    ["Madan Lal Dhingra", "Udham Singh", "Khudiram Bose", "V. D. Savarkar"],
    "Why: Madan Lal Dhingra, a student linked to India House, shot Curzon Wyllie and was hanged in August 1909. Udham Singh is the trap: he also shot a British official in London, but that was Michael O'Dwyer in 1940, to avenge Jallianwala Bagh. "
    "Grew from: 2018 Q30 (revolutionaries working abroad). "
    "Family: India House was started by Shyamji Krishna Varma in 1905. Khudiram Bose and Prafulla Chaki threw the Muzaffarpur bomb in 1908, meant for the judge Kingsford.")

# 18 acts
add(H, "Which Act extended separate electorates to Sikhs, Indian Christians, Anglo-Indians and Europeans?",
    ["Government of India Act, 1919", "Indian Councils Act, 1909", "Government of India Act, 1935", "Indian Councils Act, 1892"],
    "Why: The 1909 Act gave separate electorates to Muslims alone. The 1919 Act took the same idea to Sikhs, Indian Christians, Anglo-Indians and Europeans. A separate electorate means only voters of that community choose its member. "
    "Grew from: 2018 Q28 (elections) and 2025 Q38 (what the 1935 Act brought). "
    "Family: the Communal Award of 1932 tried to add the depressed classes, and the Poona Pact changed that to reserved seats. The 1919 Act is also called the Montagu–Chelmsford Reforms.")

# 19 peasant match
add(H, "Match List I (movement) with List II (person linked with it):\nList I\na. Champaran Satyagraha\nb. Bardoli Satyagraha\nc. Eka Movement\nd. Rampa Rebellion (1922–24)\nList II\n1. Alluri Sitarama Raju\n2. Madari Pasi\n3. Raj Kumar Shukla\n4. Vallabhbhai Patel",
    [M(3, 4, 2, 1), M(3, 4, 1, 2), M(4, 3, 2, 1), M(2, 4, 3, 1)],
    "Why: Raj Kumar Shukla was the farmer who brought Gandhi to Champaran in 1917. Patel led Bardoli in 1928. Madari Pasi led the Eka (Unity) Movement in Awadh in 1921–22, and Alluri Sitarama Raju led the hill people of the Godavari Agency in the Rampa Rebellion. "
    "Grew from: 2018 Q67 (Gandhi and the Ahmedabad mill workers). "
    "Family: Champaran was about indigo, Bardoli about a rise in land revenue, Eka about high rents, and Rampa about the forest laws. The All India Kisan Sabha came in 1936 at Lucknow.",
    k="match")

# 20 pacts
add(H, "Who among the following attended all three Round Table Conferences?",
    ["B. R. Ambedkar", "Mahatma Gandhi", "Sarojini Naidu", "Madan Mohan Malaviya"],
    "Why: Dr Ambedkar went to all three, in 1930, 1931 and 1932, to speak for the depressed classes. Gandhi, Sarojini Naidu and Malaviya went only to the Second. "
    "Grew from: 2018 Q87 (the order of movements in these years). "
    "Family: the Congress stayed away from the First and the Third. Tej Bahadur Sapru also attended all three. The talks led to a White Paper in 1933 and then the Government of India Act, 1935.")

# 21 lahore stmt
add(H, "Consider the following statements about the Lahore session of the Congress (December 1929):\n1. Jawaharlal Nehru presided over it.\n2. It decided to stay away from the Round Table Conference.\n3. It allowed the launch of a civil disobedience programme.\nWhich of the statements given above are correct?",
    S3,
    "Why: All three are right. Under Nehru the session made Poorna Swaraj, or complete independence, the goal. It refused to join the First Round Table Conference and allowed the All India Congress Committee to start civil disobedience. "
    "Grew from: 2025 Q54 (the date of Poorna Swaraj) and 2025 Q31 (statements on the Karachi session). "
    "Family: the tricolour was raised on the bank of the Ravi at midnight on 31 December 1929. 26 January 1930 was kept as Independence Day, and that is why the Constitution began on 26 January.",
    k="stmt", a=3)

# 22 viceroys
add(H, "On which Viceroy was a bomb thrown at Delhi in December 1912?",
    ["Lord Hardinge II", "Lord Minto II", "Lord Chelmsford", "Lord Curzon"],
    "Why: The bomb was thrown on 23 December 1912 as Lord Hardinge II entered Delhi, the new capital, on an elephant. He was hurt but lived. "
    "Grew from: 2018 Q86 and 2025 Q10 (an event and its Viceroy). "
    "Family: this is the Delhi Conspiracy Case. Rash Behari Bose planned the attack and later escaped to Japan, where he helped to build the Indian Independence League. Basanta Kumar Biswas, Amir Chand, Avadh Behari and Bal Mukund were hanged.")

# 23 order 1940s
add(H, "Arrange the following in the order in which they came, earliest first:\n1. Cabinet Mission\n2. August Offer\n3. Wavell Plan\n4. Cripps Mission",
    ["2, 4, 3, 1", "4, 2, 3, 1", "2, 4, 1, 3", "2, 3, 4, 1"],
    "Why: The August Offer came in 1940, the Cripps Mission in March 1942, the Wavell Plan in June 1945 and the Cabinet Mission in March 1946. "
    "Grew from: 2018 Q87 (the order of movements). "
    "Family: each was a British offer, and each gave a little more. The August Offer spoke of dominion status some day, Cripps promised it after the war, Wavell offered an Indian Executive Council, and the Cabinet Mission planned the Constituent Assembly. The Mountbatten Plan of 3 June 1947 came last.",
    k="order")

# 24 gandhi
add(H, "Who ran the secret Congress Radio in Bombay during the Quit India Movement?",
    ["Usha Mehta", "Aruna Asaf Ali", "Sucheta Kripalani", "Matangini Hazra"],
    "Why: Usha Mehta, then a student, ran the secret Congress Radio from August to November 1942, when she was caught and jailed. Aruna Asaf Ali is the trap: she hoisted the flag at Gowalia Tank on 9 August 1942. "
    "Grew from: 2018 Q87 (which listed the Quit India Movement). "
    "Family: Ram Manohar Lohia also spoke on this radio. Matangini Hazra was shot dead at Tamluk in Bengal while carrying the flag. The main leaders were all arrested on the morning of 9 August.")

# 25 press NOT
add(H, "Which one of the following pairs (paper – person linked with it) is NOT correctly matched?",
    ["The Punjabee – Bipin Chandra Pal", "Leader – Madan Mohan Malaviya", "Al-Balagh – Abul Kalam Azad", "Free Hindustan – Tarak Nath Das"],
    "Why: The Punjabee was Lala Lajpat Rai's paper. Bipin Chandra Pal's paper was New India. The two are easy to mix up because both belong to the Lal-Bal-Pal trio. "
    "Grew from: 2025 Q96 (Lajpat Rai and The Punjabee) and 2025 Q64 (a wrong paper and founder). "
    "Family: the Leader was started at Allahabad in 1909. Azad began Al-Balagh after the Government shut Al-Hilal. Tarak Nath Das brought out Free Hindustan in North America, before the Ghadar Party was formed.",
    k="not")

# 26 peasant
add(H, "What was the main demand of the Tebhaga Movement in Bengal in 1946?",
    ["Two-thirds of the crop for sharecroppers", "An end to forced indigo growing", "A lower salt tax for poor farmers", "Full ownership of forest land for tribals"],
    "Why: 'Tebhaga' means three shares. Sharecroppers (bargadars) had been giving half the crop to the landowner, and now they wanted to keep two parts out of three. "
    "Grew from: the syllabus line on the freedom struggle, and 2025 Q58 and Q97 (left groups in Bengal). "
    "Family: the Bengal Kisan Sabha led it. In the same year the Telangana movement began against the Nizam's landlords, and the Punnapra-Vayalar rising took place in Travancore.")

# 27 cabinet stmt
add(H, "Consider the following statements about the Cabinet Mission Plan of 1946:\n1. It turned down the demand for a separate Pakistan.\n2. It put the provinces into three groups.\n3. It said all adults would vote directly for the Constituent Assembly.\nWhich of the statements given above are correct?",
    S3,
    "Why: The Mission refused a full Pakistan and offered a weak Centre with the provinces in three groups, A, B and C. Statement 3 is wrong, because the members of the Provincial Assemblies chose the Constituent Assembly. So it was an indirect election. "
    "Grew from: 2018 Q87 (the last years of the movement). "
    "Family: the Centre would keep only defence, foreign affairs and communications. The League took back its support in July 1946 and called Direct Action Day on 16 August. The Constituent Assembly first met on 9 December 1946.",
    k="stmt", a=0)

# 28 labour
add(H, "Who was the first General Secretary of the All India Trade Union Congress, formed in 1920?",
    ["Dewan Chaman Lall", "Lala Lajpat Rai", "B. P. Wadia", "V. V. Giri"],
    "Why: Dewan Chaman Lall was the first General Secretary. Lala Lajpat Rai is the trap: he was the first President, at the same Bombay session. CHECK: most sources name Chaman Lall, but one list gives V. M. Pawar for the first session. "
    "Grew from: 2025 Q58 (bodies and people, with the trade union congress) and 2018 Q67 (the Ahmedabad Textile Labour Association). "
    "Family: B. P. Wadia began the Madras Labour Union in 1918. The AITUC split in 1929, when N. M. Joshi and others left. The Trade Unions Act came in 1926, and the Congress-backed INTUC in 1947.", c=True)

# 29 pacts
add(H, "The Simla Conference of 1945 broke down mainly because Jinnah demanded that:",
    ["the League alone should name all Muslim members", "the Viceroy should leave India at once", "the Congress should end the Quit India Movement", "elections should be held before any talks"],
    "Why: Viceroy Wavell offered a new Executive Council with equal numbers of Muslims and caste Hindus. Jinnah said only the Muslim League could name the Muslims. The Congress could not agree, as it had Muslim leaders such as Azad, its own President. "
    "Grew from: the pacts and conferences group, which sits beside 2025 Q31 and 2018 Q87. "
    "Family: the conference met from 25 June to 14 July 1945. Labour won the British election that July, the INA trials followed, and the Cabinet Mission came in 1946.")

# 30 odisha
add(H, "In January 1939, during the Prajamandal (people's) movement, the British Political Agent Major Bazalgette was killed by a crowd in which princely State of Odisha?",
    ["Ranpur", "Dhenkanal", "Talcher", "Nilgiri"],
    "Why: The crowd killed Major Bazalgette near the palace at Ranpur (now in Nayagarh district). Raghunath Mohanty and Dibakar Parida were later hanged for it. Dhenkanal and Talcher are the traps, because they also had strong people's movements. "
    "Grew from: the Odisha part of the freedom struggle, with the same idea as 2025 Q75 (a centre and its event). "
    "Family: the boy Baji Rout was shot at Dhenkanal in October 1938 for refusing to ferry the police. In Talcher, thousands left their homes for Angul in protest. Nilgiri joined Odisha in November 1947, the first to merge.")
