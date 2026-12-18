# GS Defence Mock 03: 30 questions on syllabus topic (h) Defence (18 Dec 2026).
# Drawn with: python3 .claude/skills/aso-mock/scripts/draw.py ga --topics def --n 30 --seed 730712
# 2026 facts come from ga/guides/ca-jan-nov-2026.md. First option is right unless a is given.

S12 = ["Only 1", "Only 2", "Both 1 and 2", "Neither 1 nor 2"]
S3 = ["Only 1 and 2", "Only 2 and 3", "Only 1 and 3", "1, 2 and 3"]
def M(a, b, c, d):
    return "a-%d, b-%d, c-%d, d-%d" % (a, b, c, d)

META = dict(
    paper="ga",
    title="ASO GS Defence Mock 03",
    hub_title="Defence 30 · GS Mock 03",
    link_title="Defence 30 mock",
    masthead="GS Defence 03",
    heading="General Studies Paper I · Defence Mock 03",
    tagline="30 questions on<br><b>defence and the armed forces</b><br>drawn by probability.",
    key="aso-gs-defence-3",
    code="DEF3",
    out="ga/mocks/defence-3.html",
    minutes=27,
    seed=20261218,
    order="given",
    topic="def",
    date="18 Dec 2026",
    draw="python3 scripts/draw.py ga --topics def --n 30 --seed 730712",
    intro=[
        "This is a 30-question mock on syllabus topic (h), defence and the Indian armed forces. Defence grew from 8 questions in 2018 to 13 in 2025, so it is one of the best places to score. The topics were drawn by how often the 2018, 2021 and 2025 papers used them: operations, exercises, aircraft and ships, and the service chiefs come most.",
        "Most questions rest on the news of 2026, and the rest are fixed facts. One is an exact past question, from 2021. The others ask an old topic from a side your earlier defence sets did not use. Every explanation gives the reason, the past question it grew from, and the facts that sit next to it.",
    ],
    weights_note="Topics were drawn by probability from the 2018, 2021 and 2025 papers. The answer key is ours; OPSC has not published one.",
)

Q = []
def add(q, o, e, k="one", n=False, c=False, a=None, **x):
    d = dict(s="Defence", q=q, o=o, e=e, k=k, n=n, c=c, a=a); d.update(x); Q.append(d)

# 1 operations
add("'Operation Talwar', carried out during the Kargil War of 1999, was the operation of the:",
    ["Indian Navy", "Indian Army", "Indian Air Force", "Border Security Force"],
    "Why: The Navy moved its ships into the Arabian Sea in Operation Talwar and put pressure on Pakistan's sea trade, above all near Karachi. The trap is that the Army and the Air Force had their own names for the same war. "
    "Grew from: the operations family, 2025 Q20 (Zero Line) and Q50 (Keller). "
    "Family: in the Kargil War the Army ran Operation Vijay and the Air Force ran Operation Safed Sagar. Kargil Vijay Diwas is 26 July, and the memorial is at Dras, Ladakh.")

# 2 army exercises
add("CINBAX-II, held at Kampong Speu in May 2026, was a joint army exercise between India and:",
    ["Cambodia", "Vietnam", "Indonesia", "Malaysia"],
    "Why: CINBAX is the India–Cambodia army exercise, and Kampong Speu is a province of Cambodia. The first edition was held at Pune in December 2024. The other three options are also ASEAN partners, which is the trap. "
    "Grew from: 2021 Q20 and 2025 Q90 (partner of Dharma Guardian). "
    "Family: VINBAX is with Vietnam, Garuda Shakti with Indonesia, Harimau Shakti with Malaysia and Maitree with Thailand.", n=True)

# 3 chiefs
add("General Dhiraj Seth, who became the 31st Chief of the Army Staff on 30 June 2026, comes from which arm of the Army?",
    ["Armoured Corps", "Infantry", "Regiment of Artillery", "Corps of Engineers"],
    "Why: General Seth was commissioned into the 2nd Lancers, a tank regiment of the Armoured Corps. He is the first Army Chief from this arm since General Shankar Roychowdhury (1994–97). "
    "Grew from: 2021 Q82 (present Chief of Air Staff). "
    "Family: he succeeded General Upendra Dwivedi. Before that he was Vice Chief of the Army Staff and head of the Southern Command, Pune. The CDS is General N. S. Raja Subramani and the Navy Chief is Admiral Krishna Swaminathan.", n=True)

# 4 navy events, statements
add("Consider the following statements about the International Fleet Review held in India in February 2026:\n1. The fleet was reviewed by the Prime Minister.\n2. It was the third International Fleet Review hosted by India.\n3. Its theme was 'United Through Oceans'.\nWhich of the statements given above is/are correct?",
    S3,
    "Why: Statement 1 is wrong. President Droupadi Murmu reviewed the fleet on 18 February, because the President is the Supreme Commander of the armed forces. Statements 2 and 3 are right. "
    "Grew from: 2025 Q4 (statements on TROPEX-25). "
    "Family: India's first International Fleet Review was at Mumbai in 2001 and the second at Visakhapatnam in 2016. The 2026 review was also at Visakhapatnam, together with Exercise MILAN. A President's Fleet Review, with Indian ships only, is held once in each President's term.",
    k="stmt", n=True, a=1)

# 5 world systems
add("'Steel Dome', a project to join many air-defence systems into one shield, belongs to which country?",
    ["Türkiye", "Israel", "South Korea", "Poland"],
    "Why: Steel Dome (Çelik Kubbe in Turkish) is the layered air-defence project of Türkiye, approved in 2024. The trap is Israel, whose system is the Iron Dome. "
    "Grew from: 2025 Q9 (Golden Dome, USA). "
    "Family: Golden Dome is the planned shield of the United States. Iron Dome, David's Sling and Arrow belong to Israel. India's own planned shield is Mission Sudarshan Chakra, announced on 15 August 2025.", n=True)

# 6 BRO
add("'Project Dantak' of the Border Roads Organisation builds and looks after roads in which country?",
    ["Bhutan", "Nepal", "Myanmar", "Afghanistan"],
    "Why: Project Dantak was set up in 1961 to build roads in Bhutan, and it still works there. It also built Paro airport. "
    "Grew from: 2021 Q89 (Sela Tunnel, Border Roads Organisation). "
    "Family: the BRO was formed on 7 May 1960 and is under the Ministry of Defence. Its other projects include Himank in Ladakh, Beacon in Kashmir and Vartak in Arunachal Pradesh. In Afghanistan the BRO built the Zaranj–Delaram highway, which is why that option tempts.")

# 7 weapons, ships
add("INS Taragiri, commissioned at Visakhapatnam in April 2026, is a stealth frigate built under:",
    ["Project 17A", "Project 75", "Project 15B", "Project 28"],
    "Why: INS Taragiri is the fourth ship of the Nilgiri class, which is built under Project 17A. Mazagon Dock in Mumbai built it. "
    "Grew from: the weapons and platforms family, 2021 Q85 and Q87. "
    "Family: Project 75 is the Kalvari (Scorpene) submarines, Project 15B is the Visakhapatnam-class destroyers, and Project 28 is the Kamorta-class anti-submarine ships. Project 17A has seven frigates: Nilgiri, Udaygiri, Himgiri, Taragiri, Dunagiri, Mahendragiri and Vindhyagiri.", n=True)

# 8 operations, statements
add("Consider the following statements about security operations of 2025:\n1. In Operation Mahadev, the terrorists behind the Pahalgam attack were killed near Srinagar.\n2. Operation Black Forest was carried out against Maoists in the Karregutta hills.\n3. Operation Akhal took place in Manipur.\nWhich of the statements given above is/are correct?",
    S3,
    "Why: Statement 3 is wrong, because Operation Akhal (August 2025) was in Kulgam district of Jammu and Kashmir. Operation Mahadev ended on 28 July 2025 near Srinagar. Operation Black Forest was fought on the Chhattisgarh–Telangana border in April and May 2025. "
    "Grew from: 2025 Q50 (statements on Operation Keller). "
    "Family: Operation Keller was in Shopian in May 2025. Operation Korag in Budgam killed Hashim Moosa in September 2026. Match each name with its district, because that is how the examiner sets the trap.",
    k="stmt", n=True, a=0)

# 9 ranks
add("A Lieutenant Commander in the Indian Navy is equal in rank to which officer of the Indian Air Force?",
    ["Squadron Leader", "Flight Lieutenant", "Wing Commander", "Group Captain"],
    "Why: A Lieutenant Commander, a Squadron Leader and an Army Major all hold the same rank. The word 'Lieutenant' pulls you towards Flight Lieutenant, but that rank equals an Army Captain. "
    "Grew from: 2021 Q90 (Squadron Leader equals Major). "
    "Family: Navy Lieutenant = Captain = Flight Lieutenant; Commander = Lieutenant Colonel = Wing Commander; Navy Captain = Colonel = Group Captain; Vice Admiral = Lieutenant General = Air Marshal.")

# 10 ministry initiatives
add("The 'RAKSHA' document, released by the Defence Minister in September 2026, sets out India's ten-year plan for:",
    ["Defence diplomacy", "Nuclear weapons", "Recruitment of Agniveers", "Cantonment land"],
    "Why: The RAKSHA document is a ten-year policy for defence diplomacy, which means working with friendly countries through exercises, training, exports and maritime security. Rajnath Singh released it in New Delhi on 3 September 2026. "
    "Grew from: 2025 Q13 (Bharat Ranbhoomi Darshan). "
    "Family: it calls India a 'Net Security Provider' and 'First Responder' in the Indian Ocean Region. The Army's own document of October 2026 was the Land Warfare Doctrine. The Defence Ministry named 2025 its 'Year of Reforms'.", n=True)

# 11 alliances REPEAT
add("QUAD comprises of the following countries:",
    ["USA, India, Japan and Australia", "USA, UK, Japan and India", "Russia, UK, France, India and Australia", "UK, Japan, India and Australia"],
    "Why: The Quad (Quadrilateral Security Dialogue) has four members: India, the United States, Japan and Australia. The United Kingdom is in AUKUS, not in the Quad, and that is the trap in the other options. "
    "Grew from: this is the exact question of 2021 Q83. "
    "Family: the same four navies hold Exercise Malabar. AUKUS is Australia, the United Kingdom and the United States. The Quad idea began in 2007 and was revived in 2017.", src="2021 Q83")

# 12 missiles, statements
add("Consider the following statements about the Agni-4 missile, test-fired in August 2026:\n1. The launch was carried out by the Strategic Forces Command.\n2. It is a liquid-fuelled missile.\nWhich of the statements given above is/are correct?",
    S12,
    "Why: Statement 1 is right, because the Strategic Forces Command handles India's nuclear-capable missiles. Statement 2 is wrong: Agni-4 is a two-stage missile that runs on solid fuel, so it can be fired quickly. "
    "Grew from: 2025 Q36 (statements on Pralay). "
    "Family: Agni-4 is surface-to-surface with a range of about 4,000 km. Agni-1 reaches about 700 km, Agni-2 about 2,000 km, Agni-3 about 3,000 km and Agni-5 more than 5,000 km. The older Prithvi missile used liquid fuel.",
    k="stmt", n=True, a=0)

# 13 army exercises
add("Exercise 'Cyclone', held at Anshas in April 2026, is a joint special forces exercise of India and:",
    ["Egypt", "Oman", "Saudi Arabia", "United Arab Emirates"],
    "Why: Cyclone is the India–Egypt special forces exercise. The fourth edition was held at Anshas in Egypt from 9 to 17 April 2026. "
    "Grew from: 2025 Q90 (partner of Dharma Guardian). "
    "Family: the trap is 'Desert Cyclone', which is an India–UAE army exercise. Other special forces exercises are Vajra Prahar (USA), KHANJAR (Kyrgyzstan) and Garuda Shakti (Indonesia). Al Najah is the army exercise with Oman.", n=True)

# 14 match platforms
add("Match List I (Aircraft used by India) with List II (Country where it was developed):\nList I: a. Su-30  b. C-295  c. P-8I  d. Mirage 2000\nList II: 1. United States  2. France  3. Russia  4. Spain",
    [M(3, 4, 1, 2), M(3, 1, 4, 2), M(2, 4, 1, 3), M(4, 3, 1, 2)],
    "Why: The Su-30 fighter is Russian, the C-295 transport plane was developed in Spain (now part of Airbus), the P-8I sea patrol plane is made by Boeing of the United States, and the Mirage 2000 is by Dassault of France. "
    "Grew from: 2018 Q57 (Rafale from France) and 2021 Q87 (S-400 from Russia). "
    "Family: India's Su-30MKI is built by HAL at Nashik under licence. The C-295 is also assembled at Vadodara by Tata and Airbus. The Apache, Chinook and C-17 come from the United States.",
    k="match", n=True)

# 15 people
add("To whom did Lieutenant General A. A. K. Niazi of Pakistan surrender at Dhaka on 16 December 1971?",
    ["Lieutenant General Jagjit Singh Aurora", "General Sam Manekshaw", "Lieutenant General J. F. R. Jacob", "General K. S. Thimayya"],
    "Why: Lieutenant General Jagjit Singh Aurora led the Eastern Command and accepted the surrender for the joint forces of India and Bangladesh. Sam Manekshaw was the Army Chief, but he was not at Dhaka. Jacob was Aurora's chief of staff and arranged the terms. "
    "Grew from: the people family, 2021 Q84 (Missile Woman of India). "
    "Family: 16 December is Vijay Diwas. About 93,000 Pakistani soldiers surrendered. Manekshaw became India's first Field Marshal in 1973.")

# 16 technology, statements
add("Consider the following statements about the scramjet engine:\n1. In it, the air stays faster than sound while the fuel burns.\n2. It must carry its own supply of oxygen.\n3. In May 2026, DRDO ran a scramjet combustor on the ground for 1,200 seconds.\nWhich of the statements given above is/are correct?",
    S3,
    "Why: Statement 2 is wrong. A scramjet takes oxygen from the air around it, and that makes the missile lighter; a rocket carries its own. Statement 1 is the meaning of 'supersonic combustion'. Statement 3 is the test of 9 May 2026 at DRDL, Hyderabad. "
    "Grew from: 2025 Q51 (scramjet tested by DRDO). "
    "Family: in a ramjet the air slows below the speed of sound before the fuel burns. A scramjet cannot start from rest, so a booster rocket pushes it first. Scramjets are used in hypersonic cruise missiles, which fly above Mach 5.",
    k="stmt", n=True, a=2)

# 17 chiefs
add("Who took over as the Vice Chief of the Army Staff on 1 July 2026?",
    ["Lieutenant General Sandeep Jain", "Lieutenant General Pushpendra Singh", "Air Marshal Nagesh Kapoor", "Air Marshal Tejinder Singh"],
    "Why: Lieutenant General Sandeep Jain filled the post when General Dhiraj Seth became the Army Chief. He had been head of the Southern Command at Pune. Two options are Air Force officers, so they can be ruled out by rank. "
    "Grew from: 2021 Q82 (present Chief of Air Staff). "
    "Family: learn the vice chiefs, because they often become chiefs. Dhiraj Seth was Vice Chief of the Army, and Ashutosh Dixit was Vice Chief of the Air Staff before he became Air Chief on 31 October 2026.", n=True)

# 18 procurement
add("In February 2026 the Defence Acquisition Council cleared six more P-8I aircraft. For which service are they meant?",
    ["Indian Navy", "Indian Air Force", "Indian Coast Guard", "Indian Army"],
    "Why: The P-8I is the Navy's long-range patrol aircraft. It watches the sea and hunts submarines. Boeing of the United States makes it. "
    "Grew from: 2021 Q88 (aircraft cleared by the Defence Acquisition Council). "
    "Family: the council is headed by the Defence Minister, and its first approval is called 'Acceptance of Necessity'. On the same day it cleared 114 Rafale jets for the Air Force. The Navy's P-8I squadron is at INS Rajali, Arakkonam, in Tamil Nadu.", n=True)

# 19 world systems NOT
add("Which one of the following pairs (air-defence system – country that developed it) is NOT correctly matched?",
    ["IRIS-T SLM – France", "HQ-9 – China", "Patriot – United States", "S-500 – Russia"],
    "Why: IRIS-T SLM is made in Germany by the company Diehl. It became known when Germany gave it to Ukraine. The other three pairs are right. "
    "Grew from: 2025 Q9 (Golden Dome) and 2021 Q87 (S-400). "
    "Family: France and Italy together make the SAMP/T. Pakistan uses the Chinese HQ-9, which was in the news during Operation Sindoor. India uses the Russian S-400, the MR-SAM made with Israel, and its own Akash.",
    k="not", n=True)

# 20 service news
add("The 78th Army Day parade, on 15 January 2026, was held in which city?",
    ["Jaipur", "Pune", "Lucknow", "Bengaluru"],
    "Why: The 2026 parade was held in Jaipur, on a city road. It was the first Army Day parade held outside a cantonment. The other three cities hosted earlier ones: Bengaluru in 2023, Lucknow in 2024 and Pune in 2025. "
    "Grew from: 2018 Q10 (a year named by the Army). "
    "Family: Army Day marks 15 January 1949, when General K. M. Cariappa became the first Indian Commander-in-Chief. Jaipur is the headquarters of the South Western Command. The Army named 2026 the 'Year of Networking and Data Centricity'.", n=True)

# 21 institutions
add("The Counter Insurgency and Jungle Warfare School of the Indian Army is located at Vairengte in:",
    ["Mizoram", "Assam", "Nagaland", "Meghalaya"],
    "Why: Vairengte is a town in Mizoram, close to the Assam border. The school trains soldiers for guerrilla war, and its motto is 'Fight the guerrilla like a guerrilla'. "
    "Grew from: 2018 Q58 and 2021 Q81 (place of the Indian National Defence University). "
    "Family: the High Altitude Warfare School is at Gulmarg, the Infantry School at Mhow, the Indian Military Academy at Dehradun and the Indian Naval Academy at Ezhimala.")

# 22 army exercises
add("The 16th edition of Vajra Prahar, the India–USA special forces exercise, was held in early 2026 at Bakloh. In which State is Bakloh?",
    ["Himachal Pradesh", "Uttarakhand", "Rajasthan", "Assam"],
    "Why: Bakloh is in the Chamba district of Himachal Pradesh, and the Army's Special Forces Training School is there. The other States hosted other exercises of 2026, so they look likely. "
    "Grew from: 2018 Q12 (in which State was Gandiv Vijay held). "
    "Family: Yudh Abhyas 2026 was at Auli (Uttarakhand) and Mahajan (Rajasthan), Dharma Guardian 2026 at Chaubattia (Uttarakhand) and KHANJAR 2026 at Missamari (Assam).", n=True)

# 23 weapons, ships
add("INS Sanshodhak, commissioned by the Prime Minister at Kolkata in June 2026, is a:",
    ["Survey vessel", "Stealth frigate", "Submarine", "Aircraft carrier"],
    "Why: INS Sanshodhak is a large survey vessel. Such ships measure the sea bed and help make charts for safe sailing. Its name means 'researcher'. INS Dunagiri, commissioned on the same day, is the stealth frigate, and that is the trap. "
    "Grew from: the weapons and platforms family, 2021 Q85 (helicopter at INS Utkrosh). "
    "Family: the third ship of that day was INS Agray, an anti-submarine craft. All three were built by Garden Reach Shipbuilders, Kolkata. The other survey ships of this class are Sandhayak, Nirdeshak and Ikshak.", n=True)

# 24 conferences
add("The ninth Conclave of Chiefs of the Indian Ocean Naval Symposium (IONS) was held in February 2026 at:",
    ["Visakhapatnam", "Kochi", "Mumbai", "Goa"],
    "Why: The navy chiefs met at Visakhapatnam on 20 February 2026, at the same time as Exercise MILAN. Kochi and Mumbai are the other two big naval headquarters, so they are the natural wrong choices. "
    "Grew from: 2018 Q3 (city of the Air Force Commanders' Conference). "
    "Family: the Indian Navy started IONS in 2008 as a forum of the navies of the Indian Ocean. The Joint Commanders' Conference of May 2026 was at Jaipur, and the Army and Navy commanders met in New Delhi.", n=True)

# 25 alliances
add("Which Article of the North Atlantic Treaty says that an attack on one NATO member is an attack on all?",
    ["Article 5", "Article 3", "Article 8", "Article 10"],
    "Why: Article 5 is the promise of collective defence. It has been used only once, after the attacks of 11 September 2001 on the United States. "
    "Grew from: the alliances family, 2021 Q83 (the Quad). "
    "Family: NATO was formed in 1949 and its headquarters is at Brussels. It has 32 members; Finland joined in 2023 and Sweden in 2024. Article 10 is about inviting new members. The Quad has no such promise.")

# 26 exercise participants NOT
add("Which of the following countries did NOT fly its aircraft in Exercise Tarang Shakti 2026, hosted by the Indian Air Force?",
    ["Japan", "France", "United Arab Emirates", "United States"],
    "Why: Japan's fighters were at Jodhpur just before this, for Exercise Veer Guardian (9 to 22 September), but Japan was not among the flying countries of Tarang Shakti. France sent Rafales, the UAE sent F-16s and the United States sent F-35s. "
    "Grew from: 2025 Q7 (country that did not take part in Sea Dragon). "
    "Family: seven foreign air forces took part, the other four being Australia, Bangladesh, Germany and Sri Lanka. The first Tarang Shakti was in 2024, at Sulur and Jodhpur.",
    k="not", n=True)

# 27 operations
add("'Operation Sagar Bandhu' was India's relief mission to Sri Lanka after which cyclone?",
    ["Ditwah", "Montha", "Remal", "Dana"],
    "Why: Cyclone Ditwah hit Sri Lanka in late November 2025, and India sent ships, aircraft and rescue teams in Operation Sagar Bandhu. The other three are also recent Bay of Bengal cyclones: Montha (October 2025, Andhra Pradesh), Dana (October 2024, Odisha) and Remal (May 2024, Bangladesh and West Bengal). "
    "Grew from: the operations family, 2025 Q20 (Operation Zero Line). "
    "Family: Operation Brahma (2025) helped Myanmar after an earthquake. Operation Dost (2023) helped Türkiye and Syria. Operation Maitri (2015) helped Nepal.", n=True)

# 28 renamed places
add("The headquarters of the Andaman and Nicobar Command is at Port Blair. In September 2024 this city was renamed:",
    ["Sri Vijaya Puram", "Shaheed Dweep", "Swaraj Dweep", "Netaji Subhas Puram"],
    "Why: Port Blair became Sri Vijaya Puram in September 2024. Shaheed Dweep and Swaraj Dweep are also new names in the Andamans, but they belong to islands renamed in 2018, so they are the trap. "
    "Grew from: 2025 Q14 (Fort William and other new names). "
    "Family: Neil Island became Shaheed Dweep, Havelock Island became Swaraj Dweep and Ross Island became Netaji Subhas Chandra Bose Dweep. The Andaman and Nicobar Command (2001) is India's first tri-service command.", n=True)

# 29 ministry / new units
add("The 'Bhairav' battalions, first seen in public at the Army Day parade of January 2026, are:",
    ["Light commando units", "Tank units", "Army medical units", "Missile units"],
    "Why: Bhairav battalions are small, fast commando units raised after Operation Sindoor. They stand between the normal infantry and the Para Special Forces, and are meant for quick strikes. "
    "Grew from: the Defence Ministry initiatives family, 2025 Q13. "
    "Family: the Army's other new units are the Rudra brigades (all arms together), Ashni platoons (drones), Shaktibaan regiments (artillery with drones) and Divyastra batteries. The Bhairav battalion also marched on Republic Day 2026.", n=True)

# 30 chiefs
add("Paramesh Sivamani, in the news in 2026, is the Director General of the:",
    ["Indian Coast Guard", "Border Security Force", "National Security Guard", "Indo-Tibetan Border Police"],
    "Why: Paramesh Sivamani is the 26th Director General of the Indian Coast Guard. The other three forces are under the Home Ministry and are normally led by officers of the Indian Police Service. "
    "Grew from: 2021 Q82 (present Chief of Air Staff). "
    "Family: the Coast Guard works under the Ministry of Defence, under the Coast Guard Act of 1978. Its motto is 'Vayam Rakshamah' (We Protect). In October 2026 it held the search and rescue exercise SAREX off Paradip, Odisha, for the first time.", n=True)
