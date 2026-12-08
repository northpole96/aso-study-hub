# Reasoning Mock 03 (6 Dec 2026): 50 questions, figures included, drawn with
#   python3 .claude/skills/aso-mock/scripts/draw.py reasoning --n 50 --seed 3012
# Build: python3 .claude/skills/aso-mock/scripts/build.py src/tools/reasoning_mock3_questions.py
# First option is right unless a is given (figure questions fix their order with a).
import sys, math, itertools
sys.path.insert(0, "/Users/v8/Desktop/ASO/src/tools")
import reasoning_mock1_questions as m1   # figure helpers only (its own Q list is not used)
from reasoning_mock1_questions import (svg, tx, rect, line, poly, dot, ring, lab, move, rot, INK, BLUE,
                                        iso, net as _net, ngon, nine, flag_shape, hook, four_options,
                                        arrow, nvs1_cell, nvs2_cell, series_fig, word_row)

META = dict(
    paper="reasoning",
    title="ASO Reasoning Mock 03",
    hub_title="Reasoning Mock 03",
    masthead="Reasoning 03",
    heading="Paper II (A) · Reasoning and Mental Ability · Mock 03",
    tagline="50 questions drawn by probability<br>from the <b>2018, 2021 and 2025</b> papers.",
    key="aso-reasoning-mock-2027-3",
    code="RE03",
    out="reasoning/mocks/mock-3.html",
    minutes=45,
    seed=20261206,
    order="mixed",
    date="6 Dec 2026",
    draw="python3 scripts/draw.py reasoning --n 50 --seed 3012",
    intro=[
        "This is a full Reasoning paper: fifty questions in forty-five minutes, the time you get in the hall if you split "
        "the ninety minutes of Paper II evenly with Maths. The topic counts were drawn by probability from the 2018, 2021 "
        "and 2025 papers (2021 and 2025 at full weight, 2018 at half), and inside each topic the question families were "
        "drawn by how often the examiner uses them. Every question is the next angle of a past question, not a copy.",
        "Sixteen questions have figures, as in the real booklet: two series, a mirror image, two water images, a net, "
        "three dice, two counting figures, three grouping sets and an embedded figure. Three are real past questions word "
        "for word (2025 Q16, 2025 Q44 and 2025 Q40), because this paper repeats itself more than any other. Every answer "
        "shows the working and the shortcut.",
    ],
)

Q = []
def add(s, q, o, e, k="one", n=False, c=False, a=None, **x):
    d = dict(s=s, q=q, o=o, e=e, k=k, n=n, c=c, a=a); d.update(x); Q.append(d)

SE, DI, CO, RK, AR, BR, AN, NV, MI, CU, GR, EM = ("Number series", "Direction sense", "Coding and decoding",
    "Number ranking", "Arithmetic reasoning", "Blood relations", "Analogy and classification", "Non-verbal series",
    "Mirror images", "Cubes and dice", "Grouping identical figures", "Embedded figures")

# ================================================================ Number series (5)
add(SE, "Find the wrong term in the series:\n7, 10, 16, 28, 52, 98, 196",
    ["98", "52", "28", "16"],
    "Why: look at the gaps: 3, 6, 12, 24, then 46 and 98. Each gap should double (3, 6, 12, 24, 48, 96), so the sixth term should be 52 + 48 = 100, and then 100 + 96 = 196. The wrong term is 98. "
    "Grew from: 2021 Q30/Q32 and 2025 Q48–50 (wrong term, three papers in a row). Family: test the gaps first; if the gaps double, add the doubled gap each time.")
_s = "M 4 K 9 B 2 E 7 T 6 R 3 D 8 A".split()
assert sum(1 for i in range(len(_s) - 1) if _s[i].isalpha() and _s[i] not in "AEIOU" and _s[i + 1].isdigit() and int(_s[i + 1]) % 2 == 0) == 4
add(SE, "How many consonants in the following arrangement are immediately followed by an even number?\nM 4 K 9 B 2 E 7 T 6 R 3 D 8 A",
    ["4", "3", "5", "2"],
    "Why: check each consonant and the character after it. M 4 (yes), K 9 (odd, no), B 2 (yes), E is a vowel (skip), T 6 (yes), R 3 (odd, no), D 8 (yes). That is 4. "
    "Grew from: 2018 Q3 (4s preceded by a 7 but not followed by a 3). Family: write the string with a tick or cross under each pair; do not count by eye.")
add(SE, "How many pairs of letters in the word CONTRAST have as many letters between them in the word as in the English alphabet (in either direction)?",
    ["3", "2", "4", "1"],
    "Why: write the positions: C1 O2 N3 T4 R5 A6 S7 T8. Pair O and N: letters between them in the word = 0, in the alphabet (N, O are next to each other) = 0, so yes. "
    "Pair O and R (positions 2 and 5): two letters between them in the word (N, T); in the alphabet O, P, Q, R: two letters between (P, Q), so yes. Pair S and T (7 and 8): next to each other in both, so yes. No other pair works. The answer is 3. "
    "Grew from: 2018 Q38 (CASTRAPHONE: pairs of letters with as many letters between them as in the alphabet). Family: for every pair, compare the gap in the word with the gap in the alphabet.", a=0)
_d = [5, 6, 7, 3, 4, 9, 2, 3]
assert sum(1 for i in range(7) if _d[i + 1] - _d[i] == 1) == 4
add(SE, "How many digits in the number 5 6 7 3 4 9 2 3 are immediately followed by a digit that is exactly one more than itself?",
    ["4", "3", "5", "2"],
    "Why: check each neighbour pair: 5-6 (yes), 6-7 (yes), 7-3 (no), 3-4 (yes), 4-9 (no), 9-2 (no), 2-3 (yes). That is 4. "
    "Grew from: 2018 Q2 (pairs of digits with as many digits between them as in order) and 2018 Q3. Family: write each pair and tick it.")
add(SE, "Find the missing pair in the series:\nAZ, CX, FU, JQ, ?",
    ["OL", "NK", "PM", "OM"],
    "Why: the first letters are A(1), C(3), F(6), J(10): gaps +2, +3, +4, so the next gap is +5 and the letter is O(15). The second letters are Z(26), X(24), U(21), Q(17): gaps −2, −3, −4, so the next gap is −5 and the letter is L(12). The pair is OL. "
    "Grew from: 2025 Q1 (V, R, N, _, F, B) and the number series of 2018 Q13–15. Family: treat each row of letters as its own series.")

# ================================================================ Direction sense (4)
add(DI, "Anil is facing South-West. He turns 135° clockwise, then 225° anticlockwise and then 45° clockwise. In which direction is he facing now?",
    ["South", "South-East", "West", "North"],
    "Why: measure clockwise from North: South-West = 225°. Add 135° = 360° = 0° (North). Take away 225°: 0° − 225° = −225° = 135° (South-East). Add 45°: 180° = South. "
    "Grew from: 2021 Q37 = 2025 Q29 (facing West, then 45°, 180°, 270°). Family: turns by degrees. Each 45° is one step round the eight directions.")
add(DI, "A man starts from point P and walks 9 km East. He turns left and walks 8 km. He then turns left again and walks 3 km. How far is he from P now?",
    ["10 km", "11 km", "9 km", "12 km"],
    "Why: East 9 km puts him at (9, 0). Turning left from East means North: 8 km puts him at (9, 8). Turning left again means West: 3 km puts him at (6, 8). The distance from P is √(6² + 8²) = √100 = 10 km (and he is North-East of P). "
    "Grew from: 2021 Q14 and 2025 Q4, Q17, Q41 (walk, turn, distance). Family: draw the walk and use a 3-4-5 or 6-8-10 triangle.")
add(DI, "On an evening, Reena stands in an open field with her shadow falling on her left side. In which direction is she facing?",
    ["South", "North", "East", "West"],
    "Why: in the evening the sun is in the West, so a shadow falls towards the East. The East is on Reena's left. If you face South, your left hand points East. So she faces South. "
    "Grew from: 2018 Q23 (after sunrise, the shadow of a pole falls to Suresh's right). Rule: morning, shadow points West; evening, shadow points East. Then place the shadow on the correct side of the person.")
add(DI, "A girl walks 15 m South, turns West and walks 20 m, then turns North and walks 15 m, and finally turns East and walks 8 m. How far and in which direction is she from the starting point?",
    ["12 m West", "12 m East", "28 m West", "8 m West"],
    "Why: South 15 m and North 15 m cancel out. West 20 m and East 8 m leave 20 − 8 = 12 m to the West. So she is 12 m West of the start. "
    "Grew from: 2025 Q17 (10 km North, 6 km South, 3 km East) and 2025 Q4. Family: cancel opposite walks, then measure what is left.")

# ================================================================ Coding and decoding (5)
add(CO, "In a certain code language, 'rain falls daily' is written as 'ru pa ne', 'daily news paper' is written as 'ne ga su' and 'news falls fast' is written as 'ga pa lo'. What is the code for 'paper'?",
    ["su", "ru", "lo", "ga"],
    "Why: 'daily' is common to the first two sentences, so daily = ne. 'falls' is common to the first and third, so falls = pa. 'news' is common to the last two, so news = ga. In the second sentence only 'su' is left, so paper = su. "
    "Grew from: 2018 Q17, 2021 Q15 and 2025 Q18, Q30 (coded sentences). Family: find the word common to two sentences and the code common to the same two.")
add(CO, "In a certain code, BEAD is written as 5 8 4 7. How will FACE be written in that code?",
    ["9468", "9478", "8468", "9368"],
    "Why: every letter is replaced by its place number plus 3. B(2)+3 = 5, E(5)+3 = 8, A(1)+3 = 4, D(4)+3 = 7. So F(6)+3 = 9, A(1)+3 = 4, C(3)+3 = 6, E(5)+3 = 8. FACE = 9468. "
    "Grew from: 2018 Q22 and 2021 Q44 (letters written as numbers). Family: find the number rule from the given word and apply it to the new word.")
_v = sum(ord(c) - 64 for c in "ODISHA"); assert _v == 56 and sum(ord(c) - 64 for c in "CAT") == 24 and sum(ord(c) - 64 for c in "DOG") == 26
add(CO, "If CAT = 24 and DOG = 26, then ODISHA = ?",
    ["56", "52", "58", "60"],
    "Why: each letter has its place number (A = 1, B = 2 ... Z = 26) and the code is the total. CAT: 3 + 1 + 20 = 24; DOG: 4 + 15 + 7 = 26. So ODISHA: 15 + 4 + 9 + 19 + 8 + 1 = 56. "
    "Grew from: 2021 Q2 (VIRTUE = 201) and 2025 Q42, Q43 (MOST = 134; N = 28, ORE = 76). Family: word value = sum of place numbers; test the rule on both given words.")
add(CO, "In a certain code, DELHI is written as EGOLN. How will ROUND be written in that code?",
    ["SQXRI", "SQXRJ", "SPXRI", "SQWRI"],
    "Why: compare each letter of DELHI with EGOLN: D→E (+1), E→G (+2), L→O (+3), H→L (+4), I→N (+5). The shifts grow by one each time. Apply them to ROUND: R+1 = S, O+2 = Q, U+3 = X, N+4 = R, D+5 = I. ROUND = SQXRI. "
    "Grew from: 2018 Q20, Q21 and 2021 Q21, Q35 (letter shifts). Family: write the shift for each position; look for +1, +2, +3 or a repeated pattern.")
add(CO, "If the letters of the alphabet are numbered in reverse order, A = 26, B = 25, ... Z = 1, what is the sum of the values of the letters in the word BOX?",
    ["40", "42", "38", "45"],
    "Why: in reverse numbering the value of a letter is 27 − its normal place number. B: 27 − 2 = 25. O: 27 − 15 = 12. X: 27 − 24 = 3. Sum = 25 + 12 + 3 = 40. "
    "Grew from: 2018 Q49 (Z = 52, ACT = 48) and 2025 Q43 (word values). Shortcut: reverse value = 27 − normal value, so the sum for 3 letters is 81 − (2 + 15 + 24) = 40.")

# ================================================================ Number ranking (6)
add(RK, "Arrange the following words in the order in which they appear in an English Dictionary:\n(I) Radical  (II) Radiate  (III) Racket  (IV) Radius  (V) Radar",
    ["(III), (V), (II), (I), (IV)", "(III), (V), (II), (IV), (I)", "(III), (V), (IV), (II), (I)", "(III), (IV), (II), (I), (V)"],
    "Exact past question: 2025 Q16 (key A). Why: all start with RA. Third letter: Racket has C, the rest have D, so Racket is first. Radar, Radiate, Radical, Radius share RAD; fourth letter: Radar has A, Radiate has I, Radical has I, Radius has I, so Radar is second. "
    "Radiate and Radical are both RADI-; the next letter is A in Radiate and C in Radical, so Radiate comes first. Radius has U, so it is last. Order: Racket, Radar, Radiate, Radical, Radius.",
    src="2025 Q16", a=0)
add(RK, "Rina is 18th from the left end of a row of girls and Tina is 25th from the right end. When they exchange places, Rina becomes 28th from the left end. How many girls are there in the row?",
    ["52", "53", "51", "50"],
    "Why: after the exchange Rina stands where Tina stood, so Tina was 28th from the left end. Tina is also 25th from the right. Total = 28 + 25 − 1 = 52. "
    "Grew from: 2018 Q48 and 2025 Q31 (two people in a row swap places). Shortcut: total = left place + right place − 1 for the same person.")
add(RK, "In a row of boys, Bhavuk is at 7th position from the left end. Bhavan is at 16th position from the right end. If there are 6 boys between them, how many boys are there in the row?",
    ["29", "26", "27", "20"],
    "Exact past question: 2025 Q44 (key C, 29). Why: Bhavuk is 7th from the left; six boys between them, so Bhavan is 7 + 6 + 1 = 14th from the left. Total = 14 + 16 − 1 = 29. "
    "(Bhavan cannot be on the left of Bhavuk: that would need a place numbered 0.)",
    src="2025 Q44", a=0)
add(RK, "Arrange the following words in the order in which they appear in a dictionary:\n1. Monitor  2. Monsoon  3. Monarch  4. Money  5. Monk",
    ["3, 4, 1, 5, 2", "3, 4, 1, 2, 5", "4, 3, 1, 5, 2", "3, 1, 4, 5, 2"],
    "Why: all start with MON. The fourth letter decides: Monarch (A), Money (E), Monitor (I), Monk (K), Monsoon (S). A, E, I, K, S is the alphabet order. So the order is 3, 4, 1, 5, 2. "
    "Grew from: 2021 Q1, Q13 and 2025 Q26 (words with a long common start). Method: cross out the common start, then compare the first letter that differs.")
add(RK, "In a row of 45 boys, Hari is 12th from the left end. He moves 8 places to the right. What is his position from the right end now?",
    ["26th", "25th", "27th", "28th"],
    "Why: after the move Hari is 12 + 8 = 20th from the left. From the right end: 45 − 20 + 1 = 26th. "
    "Grew from: 2025 Q32 (a boy moves three places left in a row of 26). Shortcut: position from the right = total − position from the left + 1.")
add(RK, "Arrange the following words in the order in which they appear in an English Dictionary. Which word comes third?\nCulture, Cultural, Culminate, Cultivate, Culprit",
    ["Cultivate", "Culprit", "Cultural", "Culture"],
    "Why: all start with CUL. Fourth letter: M (Culminate), P (Culprit), T (the other three). So Culminate, Culprit come first. Among CULT-: Cultivate (I), Cultural (U), Culture (U). Cultural and Culture share CULTUR; the next letter is A in Cultural and E in Culture, so Cultural comes first. "
    "Order: Culminate, Culprit, Cultivate, Cultural, Culture. The third is Cultivate. "
    "Grew from: 2021 Q42 and 2025 Q28 (the word in a given place after the dictionary order).")

# ================================================================ Arithmetic reasoning (5)
add(AR, "The present ages of a father and his son are in the ratio 7 : 2. After 5 years the ratio of their ages will be 8 : 3. What is the present age of the father?",
    ["35 years", "42 years", "28 years", "49 years"],
    "Why: let the ages be 7x and 2x. After 5 years: (7x + 5) : (2x + 5) = 8 : 3. Cross-multiply: 21x + 15 = 16x + 40, so 5x = 25 and x = 5. Father = 35, son = 10. Check: 40 : 15 = 8 : 3. "
    "Grew from: 2025 Q47 (ages in a ratio 3 : 5) and 2025 Q5. Family: put the ages as 7x and 2x, add the years to both, and solve.")
add(AR, "Today is Wednesday. What day of the week will it be 75 days from today?",
    ["Monday", "Sunday", "Tuesday", "Friday"],
    "Why: the days repeat every 7. 75 ÷ 7 = 10 weeks and 5 days left over. Wednesday + 5 days = Monday. "
    "Grew from: 2021 Q12 and 2025 Q14 (days of the week and calendars). Shortcut: use only the remainder when you divide by 7.")
add(AR, "In a field there are some rabbits and some pigeons. Together they have 35 heads and 94 legs. How many rabbits are there?",
    ["12", "14", "11", "23"],
    "Why: if all 35 were pigeons there would be 70 legs. The extra 94 − 70 = 24 legs come from rabbits, each of whom has 2 extra legs. Rabbits = 24 ÷ 2 = 12 (pigeons 23). Check: 12 × 4 + 23 × 2 = 48 + 46 = 94. "
    "Grew from: 2021 Q11 (80 heads and 200 legs). Method: assume all are the smaller kind, then count the extra.")
add(AR, "A mother is 3 times as old as her daughter. Six years ago she was 5 times as old as her daughter. What is the present age of the daughter?",
    ["12 years", "10 years", "15 years", "9 years"],
    "Why: let the daughter be x, so the mother is 3x. Six years ago: 3x − 6 = 5(x − 6). So 3x − 6 = 5x − 30, 2x = 24 and x = 12. Mother = 36. Check: 6 years ago 30 and 6, and 30 = 5 × 6. "
    "Grew from: 2025 Q5 (ages four years ago) and 2021 Q28. Family: write the relation for each time and solve.")
add(AR, "The sum of the present ages of A and B is 48 years. Four years ago A's age was 3 times the age of B. What is the present age of A?",
    ["34 years", "32 years", "36 years", "30 years"],
    "Why: let B be b now, so A is 48 − b. Four years ago: 48 − b − 4 = 3(b − 4), so 44 − b = 3b − 12, 4b = 56 and b = 14. A = 34. Check: 4 years ago 30 and 10. "
    "Grew from: 2025 Q5, Q33 and 2021 Q28. Family: the sum of ages now and a ratio in the past.")

# ================================================================ Blood relations (3)
add(BR, "In a certain code, 'A + B' means 'A is the mother of B', 'A − B' means 'A is the brother of B' and 'A × B' means 'A is the father of B'. If P × Q + R, how is P related to R?",
    ["Grandfather", "Father", "Uncle", "Grandmother"],
    "Why: P × Q means P is the father of Q. Q + R means Q is the mother of R. So P is the father of R's mother, that is, R's maternal grandfather. "
    "Grew from: Not asked yet in these three papers; it is a standard form of the relation family (2018 Q8, Q11 and 2021 Q45). Family: translate each symbol into words, then put them in a tree.")
add(BR, "Pointing to a man in a photograph, Seema said, \"His mother is the wife of my mother's husband's only son.\" How is the man related to Seema?",
    ["Nephew", "Son", "Brother", "Cousin"],
    "Why: my mother's husband is my father; his only son is my brother. The wife of my brother is my sister-in-law. She is the man's mother, so the man is the son of my brother, that is, Seema's nephew. "
    "Grew from: 2018 Q9, Q12 and 2021 Q16 (pointing questions). Family: take the sentence one link at a time from the end back to the speaker.")
add(BR, "Pointing to a boy, Mohan said, \"He is the son of the only son of my grandfather.\" How is the boy related to Mohan?",
    ["Brother", "Cousin", "Uncle", "Nephew"],
    "Why: the only son of my grandfather is my father. His son is my brother. So the boy is Mohan's brother. "
    "Grew from: 2018 Q12 and 2021 Q16 (relations through father and mother). Trap: 'only son' means there is no uncle on that side, so the boy cannot be a cousin.")

# ================================================================ Analogy and classification (5)
add(AN, "Find the odd one out:\n(A) Parrot  (B) Bat  (C) Crow  (D) Sparrow",
    ["Bat", "Parrot", "Crow", "Sparrow"],
    "Exact past question: 2025 Q40 (key B). Why: parrot, crow and sparrow are birds. A bat is a mammal: it gives birth to young ones and feeds them milk, even though it flies.",
    src="2025 Q40")
add(AN, "Select the set in which the numbers are related in the same way as the numbers of the set (9, 5, 56).",
    ["(10, 6, 64)", "(7, 4, 35)", "(8, 5, 41)", "(6, 2, 36)"],
    "Why: 9² − 5² = 81 − 25 = 56. So the rule is a² − b² = the third number. (10, 6, 64): 100 − 36 = 64, yes. (7, 4, 35): 49 − 16 = 33, no. (8, 5, 41): 64 − 25 = 39, no. (6, 2, 36): 36 − 4 = 32, no. "
    "Grew from: 2021 Q10 (24, 10, 392), 2025 Q25 (18, 6, 216) and 2018 Q18, Q40. Family: try a + b, a × b, a² ± b² and 'times 2' on the given set first.")
add(AN, "Which of the following words cannot be formed from the letters of the word CELEBRATION, using each letter as many times as it appears in the word?",
    ["RATIONALE", "TREBLE", "BEACON", "CORNET"],
    "Why: CELEBRATION has the letters C, E, L, E, B, R, A, T, I, O, N: two E's but only one A. RATIONALE needs two A's, so it cannot be formed. TREBLE needs two E's (yes, there are two), BEACON and CORNET use each letter once. "
    "Grew from: 2018 Q39 (words from E, S, R, O). Method: count each letter of the given word first.")
assert [i for i, (a, b) in enumerate(zip("PLANET", sorted("PLANET"))) if a == b] == [3, 5]
add(AN, "If the letters of the word PLANET are arranged in alphabetical order, how many letters remain in the same position as in the word?",
    ["2", "1", "3", "0"],
    "Why: PLANET in alphabetical order is A E L N P T. Compare place by place: P/A, L/E, A/L, N/N (same), E/P, T/T (same). Two letters, N and T, keep their place. "
    "Grew from: 2018 Q25, Q50 and 2021 Q25 (letters of a word rearranged). Method: write the new word under the old one and compare.")
add(AN, "Ornithologist : Birds :: Entomologist : ?",
    ["Insects", "Fishes", "Snakes", "Plants"],
    "Why: an ornithologist studies birds. An entomologist studies insects. (A zoologist studies animals, an ichthyologist fishes, a herpetologist reptiles and a botanist plants.) "
    "Grew from: 2018 Q5 (Seismography : Earthquake) and 2025 Q24 (Tuberculosis : Lungs).")

# ================================================================ figures
# ---- Non-verbal series (2)
F34 = series_fig([(0, "TL"), (-90, "TR"), (-180, "BR"), (-270, "BL"), None],
                 [(0, "TR"), (270, "TL"), (0, "TL"), (180, "TL")], nvs1_cell)
add(NV, "Which answer figure will come in place of the question mark (?) in the series?",
    ["1", "2", "3", "4"],
    "Why: two things change. The arrow turns 90° anticlockwise each step (up, left, down, right), so the fifth step is up again. The dot goes round the corners the other way: top-left, top-right, bottom-right, bottom-left, so the fifth is top-left. "
    "Up arrow with the dot top-left = figure (3). (1) has the right arrow but the dot is on the top-right; (2) has the dot right but the arrow points left (a turn that has gone the wrong way); (4) points down. "
    "Grew from: the five non-verbal series of 2025 (Q7, Q20, Q34, Q35). Look for two changes at once: a turn and a moving mark.",
    k="fig", a=2, f=F34)
F35 = series_fig([(0, 5), (-90, 4), (-180, 3), (-270, 2), None],
                 [(270, 1), (0, 2), (0, 1), (90, 1)], nvs2_cell)
add(NV, "Select the answer figure that continues the series of figures.",
    ["1", "2", "3", "4"],
    "Why: the triangle turns 90° anticlockwise each step (point up, left, down, right), so the fifth points up again. One dot is taken away each step (5, 4, 3, 2), so the fifth has 1 dot. Point up with one dot = figure (3). "
    "(1) points left (turned the wrong way), (2) has two dots, (4) points right. "
    "Grew from: 2025 Q7 and Q20 (a turn and a count together).",
    k="fig", a=2, f=F35)

# ---- Mirror and water images (4)
m1.WORD = "BHADRAK07"
def wt(x0, y, mode): return m1.word_row(x0, y, mode)
def mtext(opts, ans_idx_unused=None):
    b = lab(30, 40, "(X)") + wt(130, 40, "plain") + line(300, 14, 300, 66, True, BLUE) + tx(312, 40, "M", 11, "start", BLUE)
    b += line(10, 84, 510, 84, True)
    pos = [(40, 120), (290, 120), (40, 185), (290, 185)]
    for i, m in enumerate(opts):
        x, y = pos[i]
        b += lab(x - 12, y, "(%d)" % (i + 1)) + wt(x + 22, y, m)
    return svg(520, 215, b)
F36 = mtext(["water", "mirror", "flipeach", "rev"])
add(MI, "Which answer figure is the correct mirror image of the word (X) when the mirror is held on its right side (line M)?",
    ["1", "2", "3", "4"],
    "Why: a mirror on the right reverses the order of the characters (the last one comes first, next to the mirror) and flips every character left to right. Figure (2) does both. (1) is the water image (upside down), (3) only flips each letter in place, (4) only reverses the order. "
    "Grew from: 2021 Q46 = 2018 Q42 (TARAIN1014A, asked twice) and 2025 Q36 (EFFECTIVE). Symmetric letters (A, H, I, M, O, T...) look the same, so judge by B, D, K, R and the digits.",
    k="fig", a=1, f=F36)

def img(fn, deg, kind):
    """kind: plain, mirror (left-right), water (top-bottom), turn (180)."""
    if kind == "plain": return lambda x, y: fn(x, y, 1, 1, deg)
    if kind == "mirror": return lambda x, y: fn(x, y, -1, 1, -deg)
    if kind == "water": return lambda x, y: fn(x, y, 1, -1, -deg)
    if kind == "turn": return lambda x, y: fn(x, y, 1, 1, deg + 180)
    if kind == "rot90": return lambda x, y: fn(x, y, 1, 1, deg + 90)
def hook3(cx, cy, fx=1, fy=1, deg=0): return hook(cx, cy, fx, fy, deg)
b = lab(150, 55, "(X)") + rect(190, 15, 80, 80) + hook3(230, 55, 1, 1, 90) + line(290, 10, 290, 100, True, BLUE) + tx(300, 55, "M", 11, "start", BLUE)
b += line(10, 115, 510, 115, True)
b += four_options(135, [img(hook3, 90, "water"), img(hook3, 90, "turn"), img(hook3, 90, "rot90"), img(hook3, 90, "mirror")])
F37 = svg(520, 240, b)
add(MI, "If a mirror is placed on the line M, which of the answer figures is the right image of the figure (X)?",
    ["1", "2", "3", "4"],
    "Why: a mirror on the right swaps left and right and keeps top and bottom. In (X) the dot is at the top left, the ring is at the bottom left, and the line ends in an upright on the right. In the mirror image the dot is at the top right, the ring is at the bottom right and the upright is on the left: figure (4). "
    "(1) is the water image (top and bottom swapped), (2) is the figure turned half round, (3) is the figure turned a quarter turn. "
    "Grew from: 2021 Q48 and 2025 Q8, Q39 (mirror image of a figure). Test one part at a time: where the dot is, where the ring is, which way the line ends.",
    k="fig", a=3, f=F37)

m1.WORD = "PRAGATI7"
def wtext_water(opts):
    b = lab(30, 36, "(X)") + wt(120, 36, "plain") + line(100, 62, 330, 62, True, BLUE) + tx(342, 62, "W", 11, "start", BLUE)
    b += line(10, 84, 510, 84, True)
    pos = [(40, 120), (290, 120), (40, 185), (290, 185)]
    for i, m in enumerate(opts):
        x, y = pos[i]
        b += lab(x - 12, y, "(%d)" % (i + 1)) + wt(x + 22, y, m)
    return svg(520, 215, b)
F38 = wtext_water(["mirror", "rev", "water", "flipeach"])
add(MI, "Which answer figure is the water image of the word (X)? (The water surface is the line W below it.)",
    ["1", "2", "3", "4"],
    "Why: a water image flips the word top to bottom and keeps the order of the letters from left to right. Figure (3) is the word upside down in the same order. (1) is the mirror image (order reversed and letters flipped sideways), (2) only reverses the order, (4) flips each letter sideways. "
    "Grew from: 2021 Q47 (water image) and 2025 Q36. Letters like B, C, D, E, H, I, K, O, X look the same upside down, so judge by letters such as P, R, G and the digit 7.",
    k="fig", a=2, f=F38)

b = lab(150, 50, "(X)") + rect(190, 12, 80, 76) + flag_shape(230, 50, 1, 1, 90) + line(175, 100, 285, 100, True, BLUE) + tx(295, 100, "W", 11, "start", BLUE)
b += line(10, 118, 510, 118, True)
b += four_options(135, [img(flag_shape, 90, "turn"), img(flag_shape, 90, "mirror"), img(flag_shape, 90, "rot90"), img(flag_shape, 90, "water")])
F39 = svg(520, 240, b)
add(MI, "Which answer figure is the water image of the figure (X)? (The water surface is the line W below it.)",
    ["1", "2", "3", "4"],
    "Why: the water image turns the figure upside down but keeps left and right. In (X) the pole lies along the top with the flag hanging below it on the right and the dot above the pole. In the water image the pole lies along the bottom, the flag stands up on it and the dot is below: figure (4). "
    "(1) is the figure turned half round (left and right swapped too), (2) is the mirror image (left and right swapped, top and bottom kept), (3) is a quarter turn. "
    "Grew from: 2021 Q47 (water image). Turned 180° is the common trap: it swaps both left-right and top-bottom.",
    k="fig", a=3, f=F39)

# ---- Cubes and dice (5)
# fold simulation: the net is seen from above, flaps fold away from you (labels on the outside)
def fold(cells, start):
    """cells: {(col,row): label}. Returns labels of the top, south and east faces of the cube
    when the start cell is the top face and the rest folds down."""
    st = dict(T=0, N=1, S=2, E=3, W=4, B=5)
    lab_of = {}
    seen = {start}
    stack = [(start, st)]
    lab_of[st["T"]] = cells[start]
    init = dict(st)
    mv = {"E": ("E", "B", "W", "T"), "W": ("W", "B", "E", "T"), "N": ("N", "B", "S", "T"), "S": ("S", "B", "N", "T")}
    while stack:
        (c, r), s = stack.pop()
        for d, (dc, dr) in {"E": (1, 0), "W": (-1, 0), "N": (0, -1), "S": (0, 1)}.items():
            nc = (c + dc, r + dr)
            if nc in cells and nc not in seen:
                seen.add(nc)
                n = dict(s)
                # the face on side d becomes the top; top goes to the opposite side; opposite goes to bottom; bottom goes to side d
                opp = {"E": "W", "W": "E", "N": "S", "S": "N"}[d]
                n["T"], n[opp], n["B"], n[d] = s[d], s["T"], s[opp], s["B"]
                lab_of[n["T"]] = cells[nc]
                stack.append((nc, n))
    return lab_of[init["T"]], lab_of[init["S"]], lab_of[init["E"]]
NETC = {(2, 0): "1", (0, 1): "2", (1, 1): "3", (2, 1): "4", (3, 1): "5", (2, 2): "6"}
_t, _l, _r = fold(NETC, (2, 1))
# opposites by the rule 'one face between in a row': 2-4, 3-5, 1-6
assert {_t, _l, _r}.isdisjoint(set()) and len({_t, _l, _r}) == 3
OPP = {"2": "4", "4": "2", "3": "5", "5": "3", "1": "6", "6": "1"}
assert OPP[_t] not in (_l, _r) and OPP[_l] != _r
assert (_t, _l, _r) == ('4', '6', '5'), (_t, _l, _r)
def netfig(x, y, s):
    b = ""
    for (cx, cy), t in NETC.items():
        b += rect(x + cx * s, y + cy * s, s, s) + tx(x + cx * s + s / 2, y + cy * s + s / 2, t, 15)
    return b
# options: correct (t,l,r) ; mirror trap (t,r,l); two with an opposite pair
_cor = (_t, _l, _r)
_mir = (_t, _r, _l)
_bad1 = (_t, OPP[_t], _l)
_bad2 = (OPP[_l], _t, _r)
opts = [_bad1, _mir, _cor, _bad2]
assert len(set(opts)) == 4
b = lab(120, 60, "(X)") + netfig(150, 8, 34)
b += line(10, 118, 510, 118, True)
for i, (t, l, r) in enumerate(opts):
    cx = 75 + i * 123
    b += iso(cx, 172, 36, t, l, r) + lab(cx, 228, "(%d)" % (i + 1))
F40 = svg(520, 240, b)
add(CU, "The sheet (X) is folded to make a cube. Which of the answer cubes can be formed from it?",
    ["1", "2", "3", "4"],
    "Why: in the row of four (2, 3, 4, 5), faces with one face between them are opposite: 2 and 4, 3 and 5. The faces above and below the row, 1 and 6, are opposite too. Opposite faces can never be seen together, so any cube that shows 2 with 4, 3 with 5 or 1 with 6 is wrong. "
    "Now fold with 4 on top: 1 is the back, 6 is the front, 3 is the left and 5 is the right (2 is the bottom). Seen from the front-right corner the three faces are 4 (top), 6 (front-left) and 5 (right), which is figure (3). Figure (2) shows the same three numbers in the mirror order. "
    "Grew from: 2018 Q30 = 2021 Q9 (boxes from a sheet, the same words twice). Rule: pairs first (they can never meet), then the order round a corner.",
    k="fig", a=2, f=F40)

add(CU, "A wooden cube of side 5 cm is painted on all its faces and then cut into 125 small cubes of side 1 cm. How many small cubes have exactly one face painted?",
    ["54", "36", "48", "27"],
    "Why: only the middle part of each face has one painted face. Each face of the big cube has a 5 × 5 grid; take away the border and 3 × 3 = 9 cubes are left. 6 faces × 9 = 54. "
    "(For side n: three faces painted 8, two faces 12(n − 2) = 36, one face 6(n − 2)² = 54, none (n − 2)³ = 27. Check: 8 + 36 + 54 + 27 = 125.) "
    "Grew from: 2021 Q3, Q4, Q5 and 2025 Q21, Q45 (painted cubes in all three papers).")

# dice by brute force
ROLL = {
    "E": lambda s: dict(T=s["W"], E=s["T"], B=s["E"], W=s["B"], N=s["N"], S=s["S"]),
    "S": lambda s: dict(T=s["N"], S=s["T"], B=s["S"], N=s["B"], E=s["E"], W=s["W"]),
}
def rotations():
    base = dict(T="T", B="B", N="N", S="S", E="E", W="W")
    seen = {tuple(sorted(base.items()))}; out = [base]; q = [base]
    while q:
        s = q.pop()
        for f in ROLL.values():
            n = f(s); k = tuple(sorted(n.items()))
            if k not in seen: seen.add(k); out.append(n); q.append(n)
    return out
ROTS = rotations(); assert len(ROTS) == 24
def consistent(views, nums=range(1, 7)):
    sol = []
    for p in itertools.permutations(nums):
        die = dict(zip("TSENWB", p))
        ok = True
        for (t, l, r) in views:
            if not any(die[g["T"]] == t and die[g["S"]] == l and die[g["E"]] == r for g in ROTS): ok = False; break
        if ok: sol.append(die)
    return sol
def opposite(die, x):
    pos = [k for k, v in die.items() if v == x][0]
    return die[{"T": "B", "B": "T", "N": "S", "S": "N", "E": "W", "W": "E"}[pos]]
def opp_of(views, x):
    return {opposite(d, x) for d in consistent(views)}

V42 = [(2, 4, 6), (2, 1, 4)]
sol = consistent(V42); assert sol and opp_of(V42, 6) == {1}, opp_of(V42, 6)
b = iso(110, 70, 42, "2", "4", "6") + lab(110, 138, "Position I") + iso(330, 70, 42, "2", "1", "4") + lab(330, 138, "Position II")
F42 = svg(440, 150, b)
add(CU, "Two positions of the same die are shown. Which number is on the face opposite 6?",
    ["1", "3", "5", "4"],
    "Why: 2 is on top in both positions, so the die has only turned about the vertical line. The four side faces go round in a ring. In Position I the front is 4 and the right is 6. In Position II the front is 1 and the right is 4, so 4 has moved from the front to the right, and the face that was on the left in I has come to the front. That face is 1. "
    "The left face and the right face of a die are opposite, so the left face of I (which is 1) is opposite the right face of I (which is 6). So 6 is opposite 1. "
    "Grew from: 2018 Q28, 2021 Q40 and 2025 Q9, Q37 (positions of a die). Shortcut: when one face stays on top, the side faces move round in a ring; the face that comes in at the front was the left face, and it is opposite the old right face.",
    k="fig", a=0, f=F42)

V43 = [(1, 2, 3), (1, 3, 5), (4, 2, 1)]
assert consistent(V43) and opp_of(V43, 3) == {4} and opp_of(V43, 1) == {6} and opp_of(V43, 2) == {5}
# V43 is a three-view die: Position I (1,2,3), II (1,3,5), III (4,2,1)
b = (iso(80, 70, 38, "1", "2", "3") + lab(80, 134, "I") + iso(220, 70, 38, "1", "3", "5") + lab(220, 134, "II")
     + iso(360, 70, 38, "4", "2", "1") + lab(360, 134, "III"))
F43 = svg(440, 150, b)
add(CU, "Three positions of the same die are shown. Which number is on the face opposite 3?",
    ["4", "5", "6", "2"],
    "Why: from I to II the top stays 1, so the die only turned about the vertical line: the right face 3 came to the front, and a new face 5 came to the right. The new face came from the back, behind 2, so 2 and 5 are opposite. "
    "The face 1 has been seen next to 2, 3, 4 (in III) and 5, so the only face left, 6, is opposite 1. That leaves the pair 3 and 4: the face opposite 3 is 4. "
    "Grew from: 2018 Q28, 2021 Q40 (three positions of a die) and 2025 Q9, Q37. Shortcut: a face that has been seen next to four different faces has the fifth as its opposite.",
    k="fig", a=0, f=F43)

# standard die (opposite faces add to 7): top 4, front 2, right 6; roll right, then roll towards you
def roll(s, d): return ROLL[d](s) if d in ROLL else None
s0 = dict(T=4, S=2, E=6, B=3, N=5, W=1)
sE = dict(T=s0["W"], E=s0["T"], B=s0["E"], W=s0["B"], N=s0["N"], S=s0["S"])
sS = dict(T=sE["N"], S=sE["T"], B=sE["S"], N=sE["B"], E=sE["E"], W=sE["W"])
assert sE["T"] == 1 and sS["T"] == 5
b = iso(200, 75, 46, "4", "2", "6") + lab(200, 150, "Standard die")
F44 = svg(400, 165, b)
add(CU, "The figure shows a standard die (the numbers on opposite faces add up to 7). The die is rolled once to the right, and then once towards you. Which number is on the top face now?",
    ["5", "1", "2", "3"],
    "Why: at the start: top 4, front 2, right 6. Opposites: 4–3, 2–5, 6–1, so the bottom is 3, the back is 5 and the left is 1. Rolling to the right, the left face comes to the top: top = 1 (the right face becomes the bottom, the old top becomes the right). Now top 1, front 2, back 5, left 3 (old bottom), right 4 (old top). "
    "Rolling towards you, the back face comes to the top: top = 5. "
    "Grew from: 2025 Q9 and Q37 (turning a die and reading the top). Shortcut: rolling to the right brings the left face on top; rolling towards you brings the back face on top.",
    k="fig", a=0, f=F44)

# ---- Grouping and counting (5)
x0, y0, cw, ch = 20, 12, 50, 40
b = ""
for i in range(5): b += line(x0 + i * cw, y0, x0 + i * cw, y0 + 3 * ch)
for j in range(4): b += line(x0, y0 + j * ch, x0 + 4 * cw, y0 + j * ch)
F45 = svg(240, 140, b)
add(GR, "How many squares are there in the figure? (The figure is a grid of squares, 4 columns and 3 rows, and all the small squares are equal.)",
    ["20", "18", "17", "22"],
    "Why: count by size. Small squares: 4 × 3 = 12. Squares of 2 × 2 small squares: 3 × 2 = 6. Squares of 3 × 3 small squares: 2 × 1 = 2. A 4 × 4 square does not fit in 3 rows. Total 12 + 6 + 2 = 20. "
    "Grew from: 2021 Q26 and Q49 (rhombuses and rectangles in a diagram) and 2018 Q31. Rule for m columns and n rows: add (m − k + 1)(n − k + 1) for k = 1, 2, ... until you run out of rows.",
    k="fig", a=0, f=F45)

A, B0, D0 = (90, 12), (10, 112), (170, 112)
b = poly([A, B0, D0])
for t in (0.25, 0.5, 0.75):
    b += line(A[0], A[1], B0[0] + (D0[0] - B0[0]) * t, 112)
F46 = svg(180, 125, b)
add(GR, "How many triangles are there in the figure? (Three lines are drawn from the top corner to the base, and they cut the base into four parts.)",
    ["10", "8", "12", "14"],
    "Why: every triangle has the top corner as its apex and two of the lines as its sides. With 5 lines (the two sloping sides and the 3 inside lines) the number of triangles is the number of pairs of lines: 5 × 4 ÷ 2 = 10. Or count by size: 4 single parts, 3 of two parts, 2 of three parts and 1 whole = 4 + 3 + 2 + 1 = 10. "
    "Grew from: 2021 Q8 and 2018 Q27 (number of triangles). Rule: n parts on the base give n(n + 1)/2 triangles.",
    k="fig", a=0, f=F46)

def box(x, y, fn, w=40, h=34):
    return rect(x - w / 2, y - h / 2, w, h) + fn(x, y)
def L(x1, y1, x2, y2): return lambda x, y: line(x + x1, y + y1, x + x2, y + y2)
def segs(*ls): return lambda x, y: "".join(line(x + a, y + b_, x + c, y + d) for a, b_, c, d in ls)
G47 = [
    lambda x, y: box(x, y, segs((-20, -17, 20, 17))),                                                # 1: 1 line
    lambda x, y: box(x, y, segs((-20, 0, 20, 0), (0, -17, 0, 17))),                                  # 2: 2 lines
    lambda x, y: box(x, y, segs((-7, -17, -7, 17), (0, -17, 0, 17), (7, -17, 7, 17))),               # 3: 3 lines
    lambda x, y: box(x, y, segs((-20, -17, 20, 17), (20, -17, -20, 17))),                            # 4: 2 lines
    lambda x, y: box(x, y, segs((-20, 0, 20, 0), (0, -17, 0, 17), (-20, -17, 20, 17))),              # 5: 3 lines
    lambda x, y: box(x, y, segs((-20, 0, 20, 0))),                                                   # 6: 1 line
    lambda x, y: box(x, y, segs((0, -17, 0, 17))),                                                   # 7: 1 line
    lambda x, y: box(x, y, segs((-20, -6, 20, -6), (-20, 6, 20, 6), (0, -17, 0, 17))),               # 8: 3 lines
    lambda x, y: box(x, y, segs((-20, -6, 20, -6), (-20, 6, 20, 6))),                                # 9: 2 lines
]
def nine2(draws):
    b = ""
    for i, fn in enumerate(draws):
        x = 15 + (i % 9) * 56
        b += fn(x + 26, 38) + lab(x + 26, 76, str(i + 1))
    return svg(520, 96, b)
add(GR, "Divide the nine figures into three groups of three, each group having figures that share one common property.",
    ["1, 6, 7; 2, 4, 9; 3, 5, 8", "1, 6, 9; 2, 4, 7; 3, 5, 8", "1, 2, 7; 4, 6, 9; 3, 5, 8", "1, 6, 7; 2, 5, 9; 3, 4, 8"],
    "Why: all nine are boxes, so the difference lies in the lines drawn inside each box. One line: 1, 6, 7. Two lines: 2, 4, 9. Three lines: 3, 5, 8. "
    "Grew from: 2025 Q11, Q22, Q23, Q46 (grouping figures, five questions in 2025). Method: sides first, then lines inside, then dots or shading.",
    k="fig", a=0, f=nine2(G47))

def poly_n(*pts):
    return lambda x, y: poly([(x + a, y + b_) for a, b_ in pts], False)
G48 = [
    poly_n((-20, 14), (0, -16), (20, 14)),                                      # 1: 2 segments
    poly_n((-22, 14), (-11, -14), (0, 14), (11, -14), (22, 14)),                # 2: 4
    poly_n((-22, 14), (-22, -14), (0, -14), (0, 14)),                           # 3: 3
    poly_n((-22, 0), (-8, -16), (8, 16), (22, 0)),                              # 4: 3
    poly_n((-20, -16), (-20, 16), (20, 16)),                                    # 5: 2
    poly_n((-22, 10), (-12, -16), (0, 10), (10, -16), (22, 10)),                # 6: 4
    poly_n((-22, 16), (-10, 0), (6, 8), (22, -16)),                             # 7: 3
    poly_n((-22, -12), (2, 16), (22, -14)),                                     # 8: 2
    poly_n((-22, -14), (-6, 14), (-2, -14), (12, 14), (22, 0)),                 # 9: 4
]
add(GR, "Group the nine figures into three classes on the basis of identical properties.",
    ["1, 5, 8; 3, 4, 7; 2, 6, 9", "1, 5, 8; 3, 4, 6; 2, 7, 9", "1, 5, 7; 3, 4, 8; 2, 6, 9", "1, 4, 8; 3, 5, 7; 2, 6, 9"],
    "Why: none of the figures is closed, so count the straight lines (segments) each is drawn with. Two segments: 1, 5, 8. Three segments: 3, 4, 7. Four segments: 2, 6, 9. "
    "Grew from: 2025 Q11, Q22, Q23, Q46. When the shapes cannot be split by sides, count how many lines make each figure.",
    k="fig", a=0, f=nine2([lambda x, y, f=f: f(x, y) for f in G48]))

def sq_dots(n):
    def f(x, y, shape):
        s = shape(x, y)
        start = x - (n - 1) * 6.5
        for i in range(n): s += '<rect x="%g" y="%g" width="6" height="6" fill="%s" stroke="none"/>' % (start + i * 13 - 3, y - 3, INK)
        return s
    return f
shp = [lambda x, y: ring(x, y, 20), lambda x, y: poly([(x - 20, y + 16), (x + 20, y + 16), (x, y - 20)]), lambda x, y: rect(x - 20, y - 16, 40, 32),
       lambda x, y: ngon(x, y, 22, 5)]
G49 = [
    lambda x, y: sq_dots(1)(x, y, shp[0]),   # 1: 1
    lambda x, y: sq_dots(3)(x, y, shp[1]),   # 2: 3
    lambda x, y: sq_dots(2)(x, y, shp[2]),   # 3: 2
    lambda x, y: sq_dots(2)(x, y, shp[3]),   # 4: 2
    lambda x, y: sq_dots(1)(x, y, shp[2]),   # 5: 1
    lambda x, y: sq_dots(3)(x, y, shp[0]),   # 6: 3
    lambda x, y: sq_dots(2)(x, y, shp[1]),   # 7: 2
    lambda x, y: sq_dots(3)(x, y, shp[3]),   # 8: 3
    lambda x, y: sq_dots(1)(x, y, shp[1]),   # 9: 1
]
add(GR, "Divide the nine figures into three groups of three, each group sharing one common property.",
    ["1, 5, 9; 3, 4, 7; 2, 6, 8", "1, 5, 9; 3, 4, 8; 2, 6, 7", "1, 5, 7; 3, 4, 9; 2, 6, 8", "1, 3, 9; 5, 4, 7; 2, 6, 8"],
    "Why: the outlines are all different (circle, triangle, square, pentagon), so the class comes from what is inside. Count the small black squares. One black square: 1, 5, 9. Two black squares: 3, 4, 7. Three black squares: 2, 6, 8. "
    "Grew from: 2025 Q11, Q22, Q23, Q46. Look inside the figures when the outlines cannot be put in three sets.",
    k="fig", a=0, f=nine2(G49))

# ---- Embedded figure (1)
XSEG = [((-22, -10), (-22, 14)), ((-22, 14), (6, 14)), ((6, 14), (6, 0))]   # figure (X): a step shape
def segs_of(pts): return [(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
def covered(seg, allsegs, tol=0.6):
    (x1, y1), (x2, y2) = seg
    for k in range(0, 21):
        px, py = x1 + (x2 - x1) * k / 20, y1 + (y2 - y1) * k / 20
        ok = False
        for (a, b), (c, d) in allsegs:
            dx, dy = c - a, d - b; L2 = dx * dx + dy * dy
            u = 0 if L2 == 0 else max(0, min(1, ((px - a) * dx + (py - b) * dy) / L2))
            if (a + u * dx - px) ** 2 + (b + u * dy - py) ** 2 <= tol * tol: ok = True; break
        if not ok: return False
    return True
def contains_x(allsegs):
    for dx in range(-40, 41):
        for dy in range(-40, 41):
            if all(covered(((a + dx, b + dy), (c + dx, d + dy)), allsegs) for (a, b), (c, d) in XSEG): return True
    return False
def opt_segs(poly_pts, extra): return segs_of(poly_pts) + [((a, b), (c, d)) for a, b, c, d in extra]
XP = [(-22, -10), (-22, 14), (6, 14), (6, 0)]
E1 = ([(-22, -20), (-22, 6), (6, 6), (6, -4)], [(-30, -20, 30, 22), (6, -4, 30, -22)])     # left side too short? shifted shape: legs 26,28,10 -> wrong lengths
E2 = ([(-22, -10), (-22, 14), (6, 14), (-6, 2)], [(-30, -22, 30, -22), (6, 14, 30, 22)])      # last leg slanted
E3 = (XP, [(-30, -22, 30, 22), (6, 14, 30, 14), (-30, 22, -22, 14)])                           # contains X
E4 = ([(-22, 10), (-22, -14), (6, -14), (6, 0)], [(-22, 10, 30, 10), (6, 0, 30, 0)])           # step turned upside down
ES = [opt_segs(*e) for e in (E1, E2, E3, E4)]
print("embedded contains X:", [contains_x(s) for s in ES])
assert [contains_x(s) for s in ES] == [False, False, True, False]
b = lab(150, 60, "(X)") + poly([(230 + a, 60 + b_) for a, b_ in XP], False)
b += line(10, 108, 510, 108, True)
for i, (p_, ex) in enumerate((E1, E2, E3, E4)):
    x = 25 + i * 125
    s = poly([(x + 40 + a, 164 + b_) for a, b_ in p_], False)
    for (a, b_, c, d) in ex: s += line(x + 40 + a, 164 + b_, x + 40 + c, 164 + d)
    b += rect(x, 124, 80, 80) + s + lab(x + 40, 222, "(%d)" % (i + 1))
F50 = svg(520, 236, b)
add(EM, "Which answer figure contains the figure (X) as its part (same size, same way up)?",
    ["1", "2", "3", "4"],
    "Why: (X) is a step: a short side going up on the left, a long base, and a short stub going up at the right end. In (3) the same step is there at the same size, and three more lines are added round it. "
    "(1) has the step drawn with different side lengths, (2) has the last stub slanted, (4) is the step turned upside down. "
    "Grew from: 2025 Q12 and Q13 (embedded figures, first asked in 2025). Check size, angle and the way it faces.",
    k="fig", a=2, f=F50)

# ---- slot 'Number series' extra? none. Question count check
if __name__ == "__main__":
    print(len(Q))
