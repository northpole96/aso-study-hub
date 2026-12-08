# Reasoning Mock 02 (5 Dec 2026): 50 questions, no figures (user: "50 question reasoning mock same type as math, do not include figures").
# Composition agreed in chat first: series 8, coding 7, analogy 6, ranking 7, arithmetic 7, direction 4, blood 4, cubes and dice 5, mirror 2.
# Figure families (non-verbal series, grouping, embedded, paper folding, nets, counting triangles) are replaced by text versions.
# Exact past repeats: 2021 Q36, 2021 Q23, 2021 Q28. First option is right unless `a` is given. Answers re-checked by asserts below.
# Build: python3 .claude/skills/aso-mock/scripts/build.py src/tools/reasoning_mock2_questions.py
import itertools, datetime

META = dict(
    paper="reasoning",
    title="ASO Reasoning Mock 02",
    hub_title="Reasoning Mock 02 · no figures",
    masthead="Reasoning 02",
    heading="Paper II (A) · Reasoning and Mental Ability · Mock 02",
    tagline="50 questions, <b>no figures</b>, across the whole syllabus<br>at the level of the 2021 and 2025 papers.",
    key="aso-reasoning-mock-2027-2",
    code="RE02",
    out="reasoning/mocks/mock-2.html",
    minutes=45,
    seed=20261205,
    order="given",
    date="5 Dec 2026",
    draw="composition agreed in chat (series 8, coding 7, analogy 6, ranking 7, arithmetic 7, direction 4, blood 4, cubes and dice 5, mirror 2)",
    intro=[
        "A full Reasoning paper with no pictures. Every family of the verbal syllabus has its own questions: wrong and missing terms, "
        "letter pairs and counting, four kinds of coding, analogy and odd one out, row rank, dictionary order and ordering puzzles, ages, "
        "calendar, clock, direction and shadow, blood relations, painted cubes, dice and mirror images. The picture families "
        "(figure series, grouping, embedded figures, paper folding) are replaced by text versions of the same ideas.",
        "Three questions are real past questions word for word (2021 Q36, Q23 and Q28). Every other question is the next angle of a past one, "
        "and its explanation says so. Press Copy answers at the end and paste the report into the chat for a redo set.",
    ],
)

Q = []
def add(s, q, o, e, k="one", n=False, c=False, a=None, **x):
    d = dict(s=s, q=q, o=o, e=e, k=k, n=n, c=c, a=a); d.update(x); Q.append(d)

SE = "Number series"; CO = "Coding and decoding"; AN = "Analogy and classification"; BL = "Blood relations"
RK = "Number ranking"; AR = "Arithmetic reasoning"; DI = "Direction sense"; CU = "Cubes and dice"; MI = "Mirror images"
A = lambda i: ord(i) - 64

# ---- helpers used only to re-check answers
def letter_pairs(w):
    return sum(1 for i in range(len(w)) for j in range(i + 1, len(w)) if w[i] != w[j] and j - i == abs(ord(w[i]) - ord(w[j])))
def matchings(xs):
    if not xs: yield []; return
    a = xs[0]
    for b in xs[1:]:
        rest = [x for x in xs if x not in (a, b)]
        for m in matchings(rest): yield [(a, b)] + m
def dice(views):
    return [m for m in matchings([1, 2, 3, 4, 5, 6]) if all(not ({a, b} <= set(v)) for v in views for a, b in m)]

# 1 -------------------------------------------------------------- coding: reverse letter values
assert A("S") and (27 - A("S")) + (27 - A("U")) + (27 - A("N")) == 27
assert sum(27 - A(c) for c in "BAD") == 74 and sum(27 - A(c) for c in "HEN") == 54
add(CO, "In a certain code, the letters are numbered from the back (Z = 1, Y = 2 and so on) and a word is written as the sum of its letter numbers. "
        "If BAD is written as 74 and HEN as 54, how is SUN written?",
    ["27", "57", "30", "39"],
    "Why: from the back, S = 8, U = 6, N = 13. 8 + 6 + 13 = 27. Check with BAD: 25 + 26 + 23 = 74. Trap: counting from the front gives S + U + N = 19 + 21 + 14 = 54, "
    "which is HEN's code. Grew from: 2021 Q17 (ZIP, numbers from the back) and 2025 Q42. Family: letter values; next angle is the sum multiplied by the number of letters.")
# 2 -------------------------------------------------------------- analogy word
add(AN, "Kid : Goat :: Cygnet : ?", ["Swan", "Duck", "Goose", "Peacock"],
    "Why: a kid is the young one of a goat. A cygnet is the young one of a swan. Grew from: 2021 Q33 and Q29 (word pairs). Family: young one and its parent; next angles are tool and worker, product and source.")
# 3 -------------------------------------------------------------- blood: photograph
add(BL, "Pointing to a girl, Tapan said, \"She is the daughter of my mother's only brother.\" How is the girl related to Tapan?",
    ["Cousin", "Sister", "Niece", "Aunt"],
    "Why: Tapan's mother's brother is his maternal uncle (mama). The uncle's daughter is Tapan's cousin. Trap: 'sister' is for the daughter of his own parents. "
    "Grew from: 2018 and 2021 'pointing to' questions (2021 Q16). Family: uncle's and aunt's children are cousins.")

# 4 -------------------------------------------------------------- coding: alternate shift
add(CO, "In a certain code, CAMEL is written as DZNDM. How will TIGER be written in that code?",
    ["UHHDS", "UJHFS", "SJFDQ", "UHHFS"],
    "Why: the letters move +1, −1, +1, −1, +1. C+1 = D, A−1 = Z, M+1 = N, E−1 = D, L+1 = M. So T+1 = U, I−1 = H, G+1 = H, E−1 = D, R+1 = S: UHHDS. "
    "Grew from: 2021 Q21 (MOTHER, alternate 0 and +1) and 2025 Q2. Family: letter shift; the pattern changes by place.")
# 5 -------------------------------------------------------------- odd number
add(AN, "Find the odd one out: 17, 23, 29, 33, 41", ["33", "17", "29", "41"],
    "Why: 17, 23, 29 and 41 are prime numbers. 33 = 3 × 11 is not. Grew from: 2018 and 2021 odd-one-out questions (2021 Q22, Q23). Family: prime, square, cube and multiple sets.")
# 6 -------------------------------------------------------------- row rank total
add(RK, "In a queue, Sunita is 23rd from the front and 18th from the back. How many persons are there in the queue?",
    ["40", "41", "39", "42"],
    "Why: total = front + back − 1 = 23 + 18 − 1 = 40. Trap: 41 forgets to take Sunita out once. Grew from: 2025 Q3 (33rd from both ends). Family: row rank.")

# 7 -------------------------------------------------------------- wrong term n^2+n
assert [n*n+n for n in range(1, 7)] == [2, 6, 12, 20, 30, 42]
add(SE, "One term in the number series is wrong. Find it.\n2, 6, 12, 20, 31, 42",
    ["31", "20", "12", "42"],
    "Why: the terms are n² + n: 2, 6, 12, 20, 30, 42. The gaps are 4, 6, 8, 10, 12. So 30 should stand in place of 31. Grew from: 2021 Q31, Q32 and 2025 Q48 to Q50 (one wrong term). "
    "Family: wrong term; gaps that go up by the same step are the first check.")
# 8 -------------------------------------------------------------- counting 7s
s8 = "7 3 4 9 3 6 2 3 8 7 3 5 3 8 1".split()
c8 = [i for i in range(1, len(s8)-1) if s8[i] == "3" and int(s8[i-1]) > 5 and int(s8[i+1]) % 2 == 0]
assert len(c8) == 2
add(SE, "How many 3s are there in the following series, each of which is preceded by a digit greater than 5 and followed by an even digit?\n7 3 4 9 3 6 2 3 8 7 3 5 3 8 1",
    ["1", "2", "3", "4"],
    "Why: check every 3 for both conditions. 7-3-4 (yes), 9-3-6 (yes). 2-3-8: 2 is not greater than 5. 7-3-5: 5 is odd. 5-3-8: 5 is not greater than 5. So 2. "
    "Grew from: 2018 Q3 (4s preceded by 7 and not followed by 3). Family: symbol counting; test both conditions on every digit.", a=1)

# 9 -------------------------------------------------------------- direction turns
add(DI, "A man is facing North. He turns 135° clockwise, then 90° anticlockwise, and then 225° clockwise. In which direction is he facing now?",
    ["West", "East", "South", "North-West"],
    "Why: North + 135° clockwise = South-East. 90° anticlockwise gives North-East. 225° clockwise from North-East (45° + 225° = 270°) gives West. "
    "Grew from: 2021 Q37 = 2025 Q29 (facing West, 45°, 180°, 270°). Family: turns by degrees; each 45° is one step round the eight directions.")
# 10 ------------------------------------------------------------- dictionary order
w = ["PLATE", "PLANT", "PLANE", "PLANK", "PLAIN"]; assert sorted(w)[2] == "PLANK"
add(RK, "Arrange the following words in the order in which they appear in a dictionary. Which word will be third?\nPLATE, PLANT, PLANE, PLANK, PLAIN",
    ["PLANK", "PLANE", "PLANT", "PLATE"],
    "Why: all start with PLA. Fourth letters: I, N, N, N, T. Order: PLAIN, PLANE, PLANK, PLANT, PLATE. Within PLAN-: E, K, T. The third word is PLANK. "
    "Grew from: 2021 Q42, 2025 Q16, Q26, Q28 (dictionary order, asked every year). Family: dictionary order; match letters left to right.")
# 11 ------------------------------------------------------------- painted cube: two faces
add(CU, "A cube of side 4 cm is painted on all its faces and then cut into 1 cm cubes. How many small cubes have exactly two faces painted?",
    ["24", "8", "12", "36"],
    "Why: a cube has 12 edges. On each edge the cubes between the two corner cubes have two painted faces: 4 − 2 = 2 on each edge. 12 × 2 = 24. "
    "Corners (8) have three faces; face-centre cubes have one face. Grew from: painted cube questions in all three papers. Family: painted cube cut into small cubes.")
# 12 ------------------------------------------------------------- coding: sentences
add(CO, "In a certain code language, 'sun is bright' is written as 'pa ru ti', 'bright moon rises' is written as 'ti ko ma' and 'moon is far' is written as 'ko pa si'. "
        "What is the code for 'sun'?",
    ["ru", "pa", "ti", "si"],
    "Why: 'bright' is common to the first two, so bright = ti. 'is' is common to the first and third, so is = pa. In the first sentence only 'ru' is left, so sun = ru. "
    "Grew from: 2021 Q15, 2025 Q18 and Q30 (coded sentences). Family: find the word common to two sentences.")
# 13 ------------------------------------------------------------- ages (repeat 2021 Q28)
add(AR, "Seven years from now, Anamika will be as old as Malini was 4 years ago. Srinidhi was born 2 years ago. The average age of Anamika, Malini and Srinidhi 10 years from now will be 33 years. What is the present age of Anamika?",
    ["28 years", "30 years", "31 years", "29 years"],
    "Why: Malini = Anamika + 11. Srinidhi is 2. Ten years later the ages add up to 33 × 3 = 99. (A + 10) + (A + 21) + 12 = 99, so 2A + 43 = 99 and A = 28. "
    "Exact past question: 2021 Q28 (key D, 28 years). Family: ages with averages.",
    src="2021 Q28")
# 14 ------------------------------------------------------------- odd word (repeat 2021 Q23)
add(AN, "Find the odd one out: (A) Lion (B) Tiger (C) Fox (D) Deer", ["Deer", "Lion", "Tiger", "Fox"],
    "Why: lion, tiger and fox eat meat. The deer eats only plants. Exact past question: 2021 Q23 (key D). Family: odd one out by food, habitat or kind.",
    src="2021 Q23")
# 15 ------------------------------------------------------------- wrong term zig-zag
assert [5, 10, 8, 16, 14, 28, 26] == [5, 5*2, 5*2-2, (5*2-2)*2, (5*2-2)*2-2, ((5*2-2)*2-2)*2, ((5*2-2)*2-2)*2-2]
add(SE, "One term in the number series is wrong. Find it.\n5, 10, 8, 16, 14, 28, 25",
    ["25", "14", "16", "8"],
    "Why: the rule is × 2, then − 2, then × 2, then − 2: 5, 10, 8, 16, 14, 28, 26. The last term should be 26, not 25. Grew from: 2025 Q48 (125, 126, 124 zig-zag) and 2021 Q31. "
    "Family: wrong term; if the gaps look random, look for two operations taking turns.")
# 16 ------------------------------------------------------------- calendar 1
assert datetime.date(2026, 8, 15).strftime("%A") == "Saturday" and datetime.date(2027, 8, 15).strftime("%A") == "Sunday"
add(AR, "If 15 August 2026 is a Saturday, which day of the week will 15 August 2027 be?",
    ["Sunday", "Saturday", "Monday", "Tuesday"],
    "Why: from 15 August 2026 to 15 August 2027 is one ordinary year, 365 days = 52 weeks + 1 day. So the day moves ahead by 1: Saturday + 1 = Sunday. "
    "Trap: Monday is for a leap year (+2); 2027 is not a leap year. Grew from: 2018 and 2021 calendar questions. Family: odd days (a normal year gives 1, a leap year 2).")
# 17 ------------------------------------------------------------- blood: coded
add(BL, "In a certain code, 'A + B' means A is the father of B, 'A − B' means A is the sister of B, and 'A × B' means A is the mother of B. "
        "In 'P × Q + R', how is P related to R?",
    ["Grandmother", "Mother", "Aunt", "Great-grandmother"],
    "Why: P × Q means P is the mother of Q. Q + R means Q is the father of R. So P is the mother of R's father: R's paternal grandmother. "
    "Grew from: coded-relation questions in 2018 and 2021 (2021 Q16). Family: read each symbol as one link and join the links.")
# 18 ------------------------------------------------------------- row swap
add(RK, "In a row of 30 children, Neha is 18th from the left end. If she moves 5 places towards the right end, what will be her position from the right end?",
    ["8th", "7th", "13th", "12th"],
    "Why: after moving she is 18 + 5 = 23rd from the left. From the right: 30 − 23 + 1 = 8th. Trap: 13th is her old place from the right (30 − 18 + 1 = 13). "
    "Grew from: 2025 Q32 (row of 26 facing north, a child moves three places left). Family: a person moves in a row.")

# 19 ------------------------------------------------------------- coding: sum x letters
f = lambda w: len(w) * sum(A(c) for c in w)
assert f("DOG") == 78 and f("CAT") == 72 and f("BAT") == 69
add(CO, "In a certain code, DOG is written as 78 and CAT as 72. How will BAT be written in that code?",
    ["69", "66", "63", "23"],
    "Why: add the letter numbers and multiply by the number of letters. DOG: 4 + 15 + 7 = 26, × 3 = 78. CAT: 3 + 1 + 20 = 24, × 3 = 72. BAT: 2 + 1 + 20 = 23, × 3 = 69. "
    "Trap: 23 is only the sum. Grew from: 2021 Q17 (sum plus letters times 6) and 2021 Q34. Family: letter values with a multiplier.")
# 20 ------------------------------------------------------------- number analogy
add(AN, "7 : 48 :: 11 : ?", ["120", "121", "110", "132"],
    "Why: 48 = 7² − 1. So 11 : 11² − 1 = 120. Trap: 121 forgets the −1; 132 is 11 × 12. Grew from: 2021 Q10 and Q43 (number relations). Family: n² − 1, n² + 1, n³ − n.")
# 21 ------------------------------------------------------------- mirror string
add(MI, "A mirror is placed on the right side of the line below. Ignoring the shape of each character, in which order will the characters appear in the mirror?\nR 8 5 T",
    ["T 5 8 R", "R 8 5 T", "8 R T 5", "T R 5 8"],
    "Why: a mirror on the right reverses the order from left to right. The character nearest the mirror (T) comes first: T, 5, 8, R. "
    "Grew from: 2018 Q42 = 2021 Q46 (mirror image of TARAIN1014A, asked word for word). Family: mirror of a line of letters and digits.")
# 22 ------------------------------------------------------------- walk (repeat 2021 Q36)
add(DI, "The door of Aditya's house faces the East. From the back side of his house, he walks straight 50 meters, then turns to the right and walks 50 meters again. Finally, he turns towards left and stops after walking 25 meters. Now, Aditya is in which direction from the starting point?",
    ["North-West", "South-East", "North-East", "South-West"],
    "Why: the back of the house is West. West 50 m, then a right turn gives North 50 m, then a left turn gives West 25 m. He is 75 m west and 50 m north of the start: North-West. "
    "Exact past question: 2021 Q36 (key D).", src="2021 Q36")
# 23 ------------------------------------------------------------- missing: woven
add(SE, "Find the missing term.\n3, 5, 6, 9, 12, 13, 24, ?",
    ["17", "21", "26", "48"],
    "Why: two series are woven. Terms 1, 3, 5, 7: 3, 6, 12, 24 (× 2). Terms 2, 4, 6, 8: 5, 9, 13, ? (+ 4), so the missing term is 17. "
    "Trap: 48 continues the × 2 series. Grew from: 2018 Q14 (5, 5, 19, 7, 41, 9, ?). Family: two series mixed; read the odd and even places apart.")
# 24 ------------------------------------------------------------- clock angle
add(AR, "What is the angle between the hour hand and the minute hand of a clock at 3:40?",
    ["130°", "120°", "140°", "150°"],
    "Why: at 3:40 the hour hand is at 3 × 30 + 40 × 0.5 = 110°. The minute hand is at 40 × 6 = 240°. The gap is 240 − 110 = 130°. "
    "Trap: 120° forgets that the hour hand has moved. Grew from: 2018 and 2021 clock questions. Family: angle = |30H − 5.5M|.")
# 25 ------------------------------------------------------------- dictionary order 2
w = ["NATION", "NATIVE", "NATURE", "NASAL", "NAVY"]; assert sorted(w)[::-1][3] == "NATION" and sorted(w) == ["NASAL", "NATION", "NATIVE", "NATURE", "NAVY"]
add(RK, "If the following words are arranged in the order in which they appear in a dictionary, which word will be fourth from the right?\nNATION, NATIVE, NATURE, NASAL, NAVY",
    ["NATION", "NATIVE", "NASAL", "NATURE"],
    "Why: all start with NA. Third letters: T, T, T, S, V, so NASAL comes first and NAVY last. Among NATION, NATIVE, NATURE the fourth letters are I, I, U, so NATURE is last; NATION and NATIVE share NATI, and O comes before V. Order: NASAL, NATION, NATIVE, NATURE, NAVY. From the right: NAVY, NATURE, NATIVE, NATION. The fourth from the right is NATION. "
    "Grew from: 2025 Q28 (same words, fourth from the right) and 2021 Q42. Family: dictionary order.")
# 26 ------------------------------------------------------------- coding: reversed halves
add(CO, "In a certain code, PLANET is written as ALPTEN. How will BASKET be written in that code?",
    ["SABTEK", "SABKET", "TEKSAB", "SABTKE"],
    "Why: PLANET is split into PLA and NET, and each half is written backwards: ALP and TEN. BASKET becomes BAS and KET, written backwards: SAB and TEK. So SABTEK. "
    "Trap: TEKSAB swaps the halves too. Grew from: 2025 Q2 (STRAIGHT is written TSARGITH). Family: reversed halves.")

# 27 ------------------------------------------------------------- letter pairs
assert letter_pairs("CHILDHOOD") == 3
add(SE, "How many pairs of letters are there in the word CHILDHOOD, each of which has as many letters between them in the word as there are between them in the English alphabet?",
    ["1", "2", "3", "4"],
    "Why: C (1st) and H (6th) have 4 letters between them in the word, and D, E, F, G between them in the alphabet. H (2nd) and I (3rd) have none between them in both. L (4th) and O (7th) have 2 between them in the word, and M, N in the alphabet. That is 3 pairs. "
    "Grew from: 2018 Q38 (CASTRAPHONE) and 2018 Q2. Family: letter pairs by alphabet gap.", a=2)
# 28 ------------------------------------------------------------- dice 1
v = [(1, 2, 3), (1, 3, 5), (2, 4, 3)]; mm = dice(v); assert mm == [[(1, 4), (2, 5), (3, 6)]]
add(CU, "Three positions of the same dice are shown by the three numbers visible in each: (1, 2, 3), (1, 3, 5) and (2, 4, 3). Which number is opposite to 2?",
    ["5", "4", "6", "1"],
    "Why: faces that are seen together are neighbours. 2 is seen with 1, 3 and 4, so it cannot be opposite to any of them. The only number left is 5. "
    "Check: 1 is opposite 4 and 3 is opposite 6. Grew from: 2021 Q40 (positions 6, 1, 4 / 5, 3, 6 / 4, 1, 2). Family: dice, opposite faces by elimination.")
# 29 ------------------------------------------------------------- blood: chain
add(BL, "A is B's brother. C is A's mother. D is C's father. E is D's mother. How is E related to B?",
    ["Great-grandmother", "Grandmother", "Mother's mother", "Aunt"],
    "Why: C is the mother of A and B. D is C's father, so D is B's grandfather. E is D's mother, so E is B's great-grandmother (D's mother, C's grandmother). "
    "Grew from: 2018 and 2021 family-chain questions. Family: build the tree one link at a time.")
# 30 ------------------------------------------------------------- ages 2
assert (7*5+10)*4 == (2*5+10)*9
add(AR, "The present ages of a father and his son are in the ratio 7 : 2. After 10 years the ratio will be 9 : 4. What is the present age of the son?",
    ["10 years", "14 years", "8 years", "12 years"],
    "Why: let the ages be 7x and 2x. (7x + 10) : (2x + 10) = 9 : 4, so 28x + 40 = 18x + 90, 10x = 50, x = 5. The son is 10 and the father 35. Check: 45 : 20 = 9 : 4. "
    "Trap: 35 is the father's age. Grew from: 2018 and 2021 age questions (2021 Q28). Family: ages by ratio.")
# 31 ------------------------------------------------------------- shadow
add(DI, "In the evening Raju stands in an open ground with his shadow falling exactly behind him. In which direction is he facing?",
    ["West", "East", "North", "South"],
    "Why: in the evening the sun is in the West, so shadows fall towards the East. The shadow falls behind him, so he faces the opposite way: West. "
    "Grew from: 2018 Q23 (after sunrise, shadow to the right). Family: shadow; morning shadows point West, evening shadows point East.")
# 32 ------------------------------------------------------------- ordering 1
add(RK, "Five friends P, Q, R, S and T took a test. P scored more than Q but less than R. S scored less than Q. T scored more than R. Who scored the second highest?",
    ["R", "P", "T", "Q"],
    "Why: P > Q, R > P, S < Q, T > R. So T > R > P > Q > S. T is highest, R is second. Trap: 'T' is the highest, not the second. Grew from: 2025 Q19 (seven persons of different heights). Family: ordering puzzle.")
# 33 ------------------------------------------------------------- heads and legs
assert 18 * 2 + 12 * 4 == 84 and 18 + 12 == 30
add(AR, "In a field there are only hens and goats. They have 30 heads and 84 legs in all. How many goats are there?",
    ["12", "18", "10", "14"],
    "Why: let goats be g. If all 30 were hens there would be 60 legs. The 24 extra legs come from goats, 2 extra each: g = 12. Hens are 18. Check: 18 × 2 + 12 × 4 = 36 + 48 = 84. "
    "Trap: 18 is the number of hens. Grew from: 2018 and 2025 arithmetic reasoning questions. Family: heads and legs.")
# 34 ------------------------------------------------------------- word puzzle
assert sum(1 for a, b in zip("PLANET", sorted("PLANET")) if a == b) == 2
add(AN, "If the letters of the word PLANET are arranged in alphabetical order, how many letters remain at the same position as in the word?",
    ["0", "1", "2", "3"],
    "Why: PLANET has the letters P, L, A, N, E, T in places 1 to 6. In alphabetical order: A, E, L, N, P, T. Compare place by place: P/A, L/E, A/L, N/N (same), E/P, T/T (same). So 2. "
    "Grew from: 2021 Q25 (SEPTUAGENARIAN, how many letters change position) and 2021 Q41. Family: rearranging the letters of a word.", a=2)

# 35 ------------------------------------------------------------- coding: number sentences
add(CO, "In a certain code language, 'tall green tree' is written as '7 2 9', 'green tree grows' is written as '2 9 4' and 'tree is tall' is written as '9 5 7'. What is the code for 'grows'?",
    ["4", "2", "5", "7"],
    "Why: 'tree' is in all three sentences and 9 is in all three codes, so tree = 9. 'tall' is in the first and third, 7 is in both, so tall = 7. 'green' is in the first two, 2 is in both: green = 2. "
    "In the second sentence only 4 is left: grows = 4. Grew from: 2025 Q18 and Q30. Family: coded sentences in digits.")
# 36 ------------------------------------------------------------- painted cube: no paint
add(CU, "A cube of side 5 cm is painted red on all its faces and then cut into 1 cm cubes. How many small cubes have no face painted?",
    ["27", "9", "36", "64"],
    "Why: the cubes with no paint are the inner block: (5 − 2)³ = 3³ = 27. Trap: 64 is 4³ (taking away only one layer); 9 is the inner square of one face. "
    "Grew from: painted-cube questions in all three papers. Family: painted cube; no paint = (n − 2)³.")
# 37 ------------------------------------------------------------- missing: gaps of gaps
assert [1, 2, 6, 15, 31, 56, 92] == [sum(k*k for k in range(n)) + 1 for n in range(1, 8)]
add(SE, "Find the missing term.\n1, 2, 6, 15, 31, 56, ?",
    ["88", "90", "92", "96"],
    "Why: the gaps are 1, 4, 9, 16, 25 (squares). The next gap is 36, so 56 + 36 = 92. Trap: 90 adds 34 by guessing a pattern of even gaps. "
    "Grew from: 2018 Q13, Q15 (squares and cubes in a series) and 2021 Q31. Family: gaps that are themselves squares.", a=2)

# 38 ------------------------------------------------------------- row between
add(RK, "In a row of 35 students, A is 8th from the left end and B is 12th from the right end. How many students are there between A and B?",
    ["15", "14", "16", "12"],
    "Why: B is 35 − 12 + 1 = 24th from the left. Between 8th and 24th: 24 − 8 − 1 = 15. Grew from: 2021 Q38 (row of thirty, R and W). Family: students between two people.")
# 39 ------------------------------------------------------------- clock coincide
add(AR, "How many times do the hands of a clock coincide (lie on each other) in 12 hours?",
    ["11", "12", "10", "22"],
    "Why: in 12 hours the minute hand gains 11 full rounds on the hour hand, so the hands meet 11 times (the 11th meeting is at 12 o'clock again). In 24 hours: 22. "
    "Trap: 12 counts the start and the end twice. Grew from: 2018 and 2021 clock questions. Family: clock hands (coincide 11, right angle 22, opposite 11 in 12 hours).")
# 40 ------------------------------------------------------------- number code
add(CO, "In a certain code language, PEARL is written as 31245 and PLAN is written as 3526. How will LEARN be written in that code?",
    ["51246", "51264", "15246", "51245"],
    "Why: from PEARL: P = 3, E = 1, A = 2, R = 4, L = 5. From PLAN: N = 6. LEARN = L 5, E 1, A 2, R 4, N 6 = 51246. Grew from: 2021 Q35 (each letter has one fixed code). Family: letter-to-digit code.")
# 41 ------------------------------------------------------------- letter cluster
add(AN, "CAT : ECV :: DOG : ?", ["FQI", "FPI", "EPH", "FQH"],
    "Why: each letter moves two places forward. C+2 = E, A+2 = C, T+2 = V. So D+2 = F, O+2 = Q, G+2 = I: FQI. Grew from: 2025 Q2 and 2021 Q21 (letter shifts). Family: letter analogy.")
# 42 ------------------------------------------------------------- mirror time
add(MI, "A clock shows the time 4:20. What time will its mirror image show?",
    ["7:40", "8:40", "7:20", "8:20"],
    "Why: for a mirror image of a clock, subtract the time from 12:00 (written as 11:60): 11:60 − 4:20 = 7:40. Trap: 8:40 subtracts from 13:00 by mistake. Grew from: 2018 and 2021 mirror questions. Family: mirror clock.")
# 43 ------------------------------------------------------------- alphabet series
assert 26 - 2 - 3 - 4 - 5 == 12
add(SE, "Find the missing letter.\nZ, X, U, Q, ?", ["L", "M", "K", "N"],
    "Why: the letters move backwards with a growing step: −2, −3, −4, −5. Z (26) − 2 = X (24), − 3 = U (21), − 4 = Q (17), − 5 = L (12). "
    "Grew from: 2025 Q15 and 2018 alphabet-series questions. Family: letter series; write the place numbers first.")

# 44 ------------------------------------------------------------- blood: only son
add(BL, "Ravi said about a woman, \"She is the wife of the only son of my mother.\" How is the woman related to Ravi?",
    ["Wife", "Sister-in-law", "Mother", "Sister"],
    "Why: Ravi is a man. The only son of Ravi's mother is Ravi himself. So the woman is Ravi's wife. Trap: 'sister-in-law' is for a brother's wife. "
    "Grew from: 2021 Q16 (my wife's grandmother's only child). Family: 'only son / only daughter of my mother' means the speaker.")
# 45 ------------------------------------------------------------- ordering 2
add(RK, "Seven persons E, A, G, B, D, C and F are of different heights. G is taller than B but shorter than A. E is taller than A. D is shorter than B but taller than C. F is shorter than C. Who is the third tallest?",
    ["G", "A", "B", "D"],
    "Why: E > A > G > B > D > C > F. Order from the tallest: E, A, G, B, D, C, F. The third tallest is G. F is the shortest. Grew from: 2025 Q19 (seven persons, who is the shortest). Family: ordering puzzle.")
# 46 ------------------------------------------------------------- calendar 2
add(AR, "A month has 30 days and starts on a Saturday. How many Sundays are there in that month?",
    ["5", "4", "3", "6"],
    "Why: the Sundays fall on the 2nd, 9th, 16th, 23rd and 30th. That is 5. Rule: 30 days = 4 weeks + 2 extra days (Saturday and Sunday), so both of those days come 5 times. "
    "Grew from: 2018 and 2021 calendar questions. Family: extra days of a month.")
# 47 ------------------------------------------------------------- counting 2
V47 = "AEIOU"; t47 = "STUDENTSAREAPPLYING"
assert [t47[i] for i in range(1, len(t47)-1) if t47[i-1] in V47 and t47[i+1] not in V47 and t47[i] not in V47] == ["N", "P", "N"]
add(SE, "How many consonants are there in the word STUDENTSAREAPPLYING, each of which is immediately preceded by a vowel and immediately followed by a consonant?",
    ["2", "3", "4", "5"],
    "Why: check each consonant. E-N-T (yes), A-P-P (yes), I-N-G (yes). U-D-E: followed by a vowel. A-R-E: followed by a vowel. So 3. "
    "Grew from: 2018 Q3 and Q38 (counting in a printed string). Family: symbol counting in letters.", a=1)

# 48 ------------------------------------------------------------- painted cube: one face
add(CU, "A cube of side 6 cm is painted on all its faces and then cut into 1 cm cubes. How many small cubes have exactly one face painted?",
    ["96", "48", "24", "64"],
    "Why: each face has an inner square of (6 − 2) × (6 − 2) = 16 cubes with one painted face. 6 faces × 16 = 96. Trap: 24 is 6 × 4, the inner width only; 64 is the no-paint count 4³. "
    "Grew from: painted-cube questions in all three papers. Family: one face = 6 (n − 2)².")
# 49 ------------------------------------------------------------- walk 3-4-5
add(DI, "Meena walks 9 km towards the West, then turns right and walks 12 km. How far is she from her starting point and in which direction?",
    ["15 km, North-West", "21 km, North-West", "15 km, South-West", "15 km, North-East"],
    "Why: West 9, then a right turn from West is North, 12 km. She is 9 km west and 12 km north of the start. Distance = √(81 + 144) = √225 = 15 km, in the North-West. "
    "Trap: 21 km adds the two legs. Grew from: 2025 Q17 (10 km north, 6 km south, 3 km east) and 2025 Q4. Family: walk and distance.")
# 50 ------------------------------------------------------------- dice 2
v = [(2, 3, 5), (2, 4, 6), (1, 3, 4)]; mm = dice(v); assert mm == [[(1, 2), (3, 6), (4, 5)]]
add(CU, "Three positions of the same dice are shown by the three numbers visible in each: (2, 3, 5), (2, 4, 6) and (1, 3, 4). Which number is opposite to 4?",
    ["5", "6", "1", "3"],
    "Why: 4 is seen with 2, 6, 1 and 3, so it cannot be opposite to any of them. The only number left is 5. Check: 1 is opposite 2 and 3 is opposite 6. "
    "Grew from: 2021 Q40. Family: dice, opposite faces by elimination.")

assert len(Q) == 50, len(Q)
from collections import Counter
print(Counter(q["s"] for q in Q))
