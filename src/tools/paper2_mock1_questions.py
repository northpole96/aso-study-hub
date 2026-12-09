# Paper II Mock 01 (9 Dec 2026): the whole of Paper II in one sitting, Reasoning Q1-50 then Maths Q51-100, 90 minutes.
# User: "make a math and reasoning mock 100 questions 90 minutes".
# Plans: python3 .claude/skills/aso-mock/scripts/draw.py reasoning --n 50 --seed 869985
#        python3 .claude/skills/aso-mock/scripts/draw.py maths --n 50 --seed 295523
# Build: python3 .claude/skills/aso-mock/scripts/build.py src/tools/paper2_mock1_questions.py
# First option is right unless a is given (figure questions fix their order with a). Maths questions carry calc.
import sys, math, itertools
sys.path.insert(0, "/Users/v8/Desktop/ASO/src/tools")
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import reasoning_mock1_questions as m1   # figure helpers only (its own Q list is not used)
from reasoning_mock1_questions import (svg, tx, rect, line, poly, dot, ring, lab, move, rot, INK, BLUE,
                                        iso, ngon, nine, four_options, arrow, series_fig, word_row)

RE_LABELS = ["Number series", "Direction sense", "Coding and decoding", "Number ranking", "Arithmetic reasoning",
             "Blood relations", "Analogy and classification", "Non-verbal series", "Mirror images", "Cubes and dice",
             "Grouping identical figures"]
MA_LABELS = ["Arithmetic", "Algebra", "Mensuration", "Statistics & Probability"]

META = dict(
    paper="reasoning",
    extra_labels=MA_LABELS,
    title="ASO Paper II Mock 01",
    hub_title="Paper II Mock 01 · Reasoning + Maths",
    masthead="Paper II · 01",
    heading="Paper II · Reasoning and Mathematics · Mock 01",
    tagline="100 questions in 90 minutes, drawn by probability<br>from the <b>2015, 2018, 2021 and 2025</b> papers.",
    key="aso-paper2-mock-2027-1",
    code="P201",
    out="reasoning/mocks/paper-ii-mock-1.html",
    minutes=90,
    seed=20261209,
    order="blocks",
    blocks=RE_LABELS + MA_LABELS,
    date="9 Dec 2026",
    draw="draw.py reasoning --n 50 --seed 869985; draw.py maths --n 50 --seed 295523",
    weights_note="Reasoning: 50 questions drawn from the 2018, 2021 and 2025 papers (2021 and 2025 at full weight, 2018 at half). "
                 "Maths: 50 questions drawn from the 2015, 2018, 2021 and 2025 papers (2015 and 2018 at half). Both follow the official syllabus.",
    intro=[
        "This is the whole of Paper II as you will sit it on exam day: fifty Reasoning questions (Q1 to Q50) and then fifty "
        "Mathematics questions (Q51 to Q100), one hundred marks in ninety minutes, with a quarter mark taken off for each wrong "
        "answer. The two halves were drawn separately by probability from the past papers, so each half looks like one real "
        "paper: the topic counts, the question families and the styles follow how often the examiner has used them.",
        "Twelve Reasoning questions have figures, as in the real booklet: two figure series, two mirror images, two water images, "
        "a die, a counting figure, three grouping sets and a colouring figure. Five questions are real past questions word for "
        "word (Reasoning 2025 Q50, 2021 Q13 and 2025 Q5; Maths 2025 Q100 and 2021 Q89), because Paper II repeats itself. "
        "Plan your time: about 40 minutes for Reasoning leaves 50 for Maths. Every answer shows the working and the shortcut.",
    ],
)

Q = []
def add(s, q, o, e, k="one", n=False, c=False, a=None, **x):
    d = dict(s=s, q=q, o=o, e=e, k=k, n=n, c=c, a=a); d.update(x); Q.append(d)

SE, DI, CO, RA, AR, BR, AN, NV, MI, CU, GR = RE_LABELS
ARI, ALG, MEN, STP = MA_LABELS

# ================================================================ REASONING (50)
# ---- Number series (5)
add(SE, "Find the wrong term in the series:\n7, 10, 16, 25, 37, 54, 70",
    ["54", "37", "25", "70"],
    "Why: the gaps are 3, 6, 9, 12, then 17 and 16. The gaps should go up by 3 each time: 3, 6, 9, 12, 15, 18. "
    "So after 37 comes 37 + 15 = 52, and 52 + 18 = 70. The wrong term is 54 (it should be 52). "
    "Grew from: 2021 Q32 and 2025 Q48-50 (find the wrong term, four times in two papers). Method: write the gaps first; if they are not equal, look at the gaps of the gaps.")
add(SE, "Find out the wrong term in the number series:\n2, 5, 10, 50, 500, 5000",
    ["5000", "50", "500", "10"],
    "Why: each term is the product of the two terms before it: 2 × 5 = 10, 5 × 10 = 50, 10 × 50 = 500, and the next is 50 × 500 = 25000. "
    "So 5000 is wrong. The trap is to think the series is ×10 at the end (50, 500, 5000). "
    "Family: wrong-term series came three times in a row in 2025 (Q48, Q49, Q50); test +, ×, then 'two terms before'.",
    src="2025 Q50")
add(SE, "In the series below, how many 3s are immediately preceded by a prime digit but not immediately followed by 8?\n5 3 8 2 3 1 4 3 7 3 8 9 3 2 7 3 6 1 3 5 3 4 2 3 6",
    ["4", "6", "7", "3"],
    "Why: the prime digits are 2, 3, 5 and 7 (1 is not prime). Check every 3 (there are nine). '5 3 8': followed by 8, out. '2 3 1': yes. '4 3 7': 4 is not prime. '7 3 8': followed by 8, out. '9 3 2': 9 is not prime. '7 3 6': yes. '1 3 5': 1 is not prime. '5 3 4': yes. '2 3 6': yes. So 4. "
    "(Six 3s have a prime before them and seven are not followed by 8: those are the traps.) "
    "Grew from: 2018 Q3 (how many 4s are preceded by 7 but not followed by 3). Check both sides of each 3, one at a time.")
add(SE, "How many pairs of letters are there in the word PLANTING which have as many letters between them in the word as in the English alphabet (counting both forwards and backwards)?",
    ["1", "2", "3", "4"],
    "Why: compare every pair. P-T: P is 16th, T is 20th, so 3 letters (Q, R, S) lie between them in the alphabet; in PLANTING, L, A, N lie between P and T. Pair. "
    "L-N: M lies between them in the alphabet, and A lies between them in the word. Pair. I-G (backwards): H between in the alphabet, N between in the word. Pair. No other pair fits. So 3. "
    "Grew from: 2018 Q38 (CASTRAPHONE) and 2018 Q2 (pairs of digits). Shortcut: check neighbours first (letters next to each other in the alphabet), then gaps of one, two, three.", a=2)
add(SE, "Find the missing number in the series:\n5, 8, 14, 25, 43, ?",
    ["70", "68", "72", "66"],
    "Why: the gaps are 3, 6, 11, 18. The gaps of the gaps are 3, 5, 7 (odd numbers), so the next is 9 and the next gap is 18 + 9 = 27. 43 + 27 = 70. "
    "Grew from: 2018 Q13-15 and 2025 Q15 (missing number). When the first gaps do not show a rule, take the gaps again.")

# ---- Direction sense (3)
add(DI, "Ravi walks 12 km towards South. He turns left and walks 5 km. He then turns left again and walks 24 km. How far is he from the starting point, and in which direction?",
    ["13 km, North-East", "13 km, South-East", "17 km, North-East", "41 km, North-East"],
    "Why: facing South, a left turn faces East; facing East, a left turn faces North. So: 12 km South, 5 km East, 24 km North. "
    "Up-down: 24 − 12 = 12 km North. Across: 5 km East. Distance = √(12² + 5²) = √169 = 13 km, and he is North-East of the start. "
    "41 km is the total walk (12 + 5 + 24), not the distance. Grew from: 2025 Q17 and Q4 (walks and distance). Shortcut: 5-12-13 and 3-4-5 triangles come again and again.")
add(DI, "Starting from his house, Kiran walks 15 m North, turns right and walks 9 m, turns right again and walks 27 m, then turns left and walks 7 m. How far is he now from his house?",
    ["20 m", "16 m", "12 m", "28 m"],
    "Why: North 15, then right = East 9, then right = South 27, then left (from South) = East 7. "
    "Up-down: 15 − 27 = 12 m South. Across: 9 + 7 = 16 m East. Distance = √(12² + 16²) = √400 = 20 m (South-East of his house). "
    "Grew from: 2021 Q14 (Rasik's walk) and 2025 Q17. Write the North-South and East-West totals separately, then use Pythagoras.")
add(DI, "One evening, just before sunset, Asha and Bina stand facing each other. Asha's shadow falls exactly to her right. Which direction is Bina facing?",
    ["South", "North", "East", "West"],
    "Why: at sunset the sun is in the West, so shadows fall to the East. Asha's right side is East, so Asha faces North. "
    "Bina faces Asha, so Bina faces South. "
    "Grew from: 2018 Q23 (shadow after sunrise). Rule: morning shadows fall West, evening shadows fall East; at noon there is almost no shadow.")

# ---- Coding and decoding (6)
add(CO, "In a code language, BAT is written as 69 and SUN as 162. How is CAKE written in that code?",
    ["80", "60", "84", "100"],
    "Why: add the alphabet places and multiply by the number of letters. BAT: 2 + 1 + 20 = 23, × 3 = 69. SUN: 19 + 21 + 14 = 54, × 3 = 162. "
    "CAKE: 3 + 1 + 11 + 5 = 20, × 4 = 80. (60 is 20 × 3: the trap is to multiply by 3 again.) "
    "Grew from: 2021 Q17, Q34 and 2025 Q42, Q43 (letter values). Family next: sum of reversed values, squares of places, sum × letters.")
add(CO, "In a code language, Z = 1, Y = 2, X = 3, ... , A = 26, and a word is written as the sum of the values of its letters. If BED is written as 70, how is SOFT written?",
    ["48", "60", "52", "46"],
    "Why: the value of a letter is 27 minus its place. BED: 25 + 22 + 23 = 70 (check). SOFT: S = 27 − 19 = 8, O = 27 − 15 = 12, F = 27 − 6 = 21, T = 27 − 20 = 7. Sum = 48. "
    "Grew from: 2025 Q42 and Q43 (sum codes). Shortcut: the reverse value of a letter is 27 minus its normal place.")
add(CO, "If G = 49 and K = 121, then how is DEN written in the same code?",
    ["1625196", "1625169", "1525196", "1624196"],
    "Why: each letter is the square of its place: G is 7th, 7² = 49; K is 11th, 11² = 121. D = 4² = 16, E = 5² = 25, N = 14² = 196. Written together: 1625196. "
    "(169 is 13², the place of M: one letter off.) Grew from: 2025 Q43 (N = 28, ORE = 76).")
add(CO, "In a code language, 'mi la po' means 'tea is hot', 'ra po ke' means 'coffee is cold', and 'la su ke' means 'hot and cold'. What is the code for 'tea'?",
    ["mi", "la", "po", "su"],
    "Why: 'is' is in the first two sentences, and the only code in both is 'po'. 'hot' is in the first and third, and the common code is 'la'. "
    "So in 'mi la po' (tea is hot) the code left for 'tea' is 'mi'. "
    "Grew from: 2021 Q15 and 2025 Q18, Q30 (coded sentences, every year). Method: find the word that two sentences share, then its code is the code they share.")
add(CO, "In a code language:\n'kap jo ri' means 'sun gives light'\n'ri mo tez' means 'light and heat'\n'jo ban tez' means 'sun and moon'\n'mo kel' means 'heat waves'\nWhich of the following is the code for 'gives moon'?",
    ["kap ban", "jo ban", "kap tez", "ri ban"],
    "Why: sun (sentences 1 and 3) = jo; light (1 and 2) = ri; and (2 and 3) = tez; heat (2 and 4) = mo. "
    "So in sentence 1, gives = kap, and in sentence 3, moon = ban. 'gives moon' = 'kap ban'. "
    "Grew from: 2025 Q18 (four coded sentences; code for two words). Find each shared word first; the last word of a sentence is whatever code is left.")
add(CO, "In a certain code, TRAIN is written as 47295, PLATE as 38246 and SPIN as 1395. How is PAINTER written in that code?",
    ["3295467", "3259467", "3295476", "2395467"],
    "Why: each letter keeps one digit. From the three words: T = 4, R = 7, A = 2, I = 9, N = 5, P = 3, L = 8, E = 6, S = 1. "
    "PAINTER = P 3, A 2, I 9, N 5, T 4, E 6, R 7 = 3295467. "
    "Grew from: 2018 Q22 (ROSE = 6821, CHAIR = 73456, PREACH = 961473: code SEARCH). Write the letter-digit table first, then read off the new word.")

# ---- Number ranking (5)
add(RA, "In a row of 40 students facing North, Sunil is 14th from the left end. He moves 5 places to his right. What is his new position from the right end?",
    ["22nd", "21st", "27th", "23rd"],
    "Why: facing North, his right is the right end of the row, so his new place from the left is 14 + 5 = 19th. "
    "From the right: 40 − 19 + 1 = 22nd. (21st forgets the + 1; 27th moves him the wrong way.) "
    "Grew from: 2025 Q32 (row of 26: 13th from the right moves three places left) and 2025 Q31, Q44. Rule: place from one end = total − place from the other end + 1.")
add(RA, "Arrange the following words in the order in which they appear in an English dictionary:\n1. Pleasant  2. Plenty  3. Pleat  4. Plead  5. Please",
    ["4, 1, 5, 3, 2", "4, 5, 1, 3, 2", "1, 4, 5, 3, 2", "4, 1, 3, 5, 2"],
    "Why: all begin with 'Ple'. Plenty has 'n' next, so it comes last; the other four have 'a'. Next letter: Plea-d, Plea-s, Plea-s, Plea-t, so Plead first and Pleat after the two 'Pleas' words. "
    "Pleas-a-nt comes before Pleas-e. Order: Plead (4), Pleasant (1), Please (5), Pleat (3), Plenty (2). "
    "Grew from: 2021 Q13, Q42 and 2025 Q16, Q26 (dictionary order, every year). Compare letter by letter; the first letter that differs decides.")
add(RA, "Arrange the following words in the order in which they appear in an English dictionary:\n(I) Meticulous (II) Metric (III) Method (IV) Mettle (V) Meter",
    ["(V), (III), (I), (II), (IV)", "(V), (III), (I), (IV), (II)", "(III), (IV), (V), (I), (II)", "(V), (I), (III), (II), (IV)"],
    "Why: all start with 'Met'. The fourth letters are: Meter e, Method h, Meticulous i, Metric r, Mettle t. So: V, III, I, II, IV. "
    "Family: dictionary order came in 2021 (Q13, Q42) and 2025 (Q16, Q26, Q28); the follow-up asks which word is fourth from the left or right.",
    src="2021 Q13")
add(RA, "Five friends A, B, C, D and E have different weights. A is heavier than D but lighter than C. E is heavier than C. B is lighter than D. Who is the second heaviest?",
    ["C", "A", "E", "D"],
    "Why: from the clues: C > A > D, E > C, and D > B. Put together: E > C > A > D > B. The second heaviest is C. "
    "Grew from: 2025 Q19 (seven persons of different heights). Method: write one chain and fit each new clue into it.")
add(RA, "Seven boys L, M, N, O, P, Q and R are of different heights. Q is taller than all the others. M is taller than only N. L is taller than R but shorter than Q. O is shorter than R but taller than P. P is taller than M. Who is fourth from the top?",
    ["O", "R", "P", "L"],
    "Why: Q is first. 'M is taller than only N' puts N last and M sixth. L > R > O > P, and P > M. So the order from the top is Q, L, R, O, P, M, N. Fourth from the top is O. "
    "Grew from: 2025 Q19. 'Taller than only N' means N is the shortest and M is just above him.")

# ---- Arithmetic reasoning (5)
add(AR, "A bus leaves a depot every 45 minutes. Ramesh reached the depot 20 minutes after a bus had left, and was told that the next bus would leave at 10:15 a.m. At what time did he reach the depot?",
    ["9:50 a.m.", "9:55 a.m.", "9:30 a.m.", "10:05 a.m."],
    "Why: the bus before the 10:15 bus left 45 minutes earlier, at 9:30 a.m. He came 20 minutes after it: 9:50 a.m. "
    "(9:30 is when the last bus left; 9:55 is 20 minutes before the next bus.) "
    "Grew from: 2021 Q24 (doctor visits every 3 h 30 min). Work back from the next departure, then forward.")
add(AR, "1 January 2027 is a Friday. On which day of the week will 15 August 2027 fall?",
    ["Sunday", "Saturday", "Monday", "Friday"],
    "Why: count the days after 1 January: the rest of January 30, February 28 (2027 is not a leap year), March 31, April 30, May 31, June 30, July 31 and 15 days of August. "
    "Total 226 days. 226 = 7 × 32 + 2, so 2 odd days: Friday + 2 = Sunday. (Saturday is the trap of counting from 31 January or forgetting a day.) "
    "Grew from: 2021 Q12 (day of the week of 31 January 2007) and 2025 Q14 (a year with the same calendar). Count the odd days only.")
add(AR, "A ribbon 60 m long is to be cut into pieces of 4 m each. If one cut takes 2 minutes, how long will it take to cut the whole ribbon?",
    ["28 minutes", "30 minutes", "26 minutes", "15 minutes"],
    "Why: 60 ÷ 4 = 15 pieces, but the last piece needs no cut: 14 cuts. 14 × 2 = 28 minutes. "
    "Grew from: 2018 Q26 (a tailor cuts rolls into pieces) and 2021 Q6, Q7, Q11. Same idea: poles along a road (pieces + 1), cuts in a log (pieces − 1).")
add(AR, "The average age of the 8 players of a team is 24 years. When the coach is also included, the average age goes up by 2 years. What is the age of the coach?",
    ["42 years", "26 years", "40 years", "44 years"],
    "Why: total of 8 players = 8 × 24 = 192. With the coach, 9 people average 26: total 234. Coach = 234 − 192 = 42. "
    "Shortcut: the coach brings his own share (24) plus 2 for each of the 9 people: 24 + 18 = 42. "
    "Grew from: 2025 Q33 (average age of A, B, C and A, C, D) and 2021 Q28.")
add(AR, "At present, A is younger than B by 8 years. If 4 years ago, their ages were in the ratio 1 : 2, then what is the present age of B (in years)?",
    ["20", "12", "11", "18"],
    "Why: 4 years ago, let A = x and B = 2x. The gap is always 8, so 2x − x = 8, x = 8. B then = 16, now = 20. "
    "Family: ages came four times in 2021 and 2025 (ratio now and later, average with a person added).",
    src="2025 Q5")

# ---- Blood relations (3)
add(BR, "M is the son of N. N is the sister of O. O is the father of P. How is M related to P?",
    ["Cousin", "Brother", "Nephew", "Uncle"],
    "Why: N (M's mother) and O (P's father) are sister and brother. So M and P are children of a brother and a sister: cousins. "
    "(Nephew would be right for M and O, not M and P.) "
    "Grew from: 2018 Q11 (A is B's sister, C is B's mother ...) and 2018 Q8. Draw the tree: the two parents on one level, the two children under them.")
add(BR, "Introducing Ravi, Sunita said, 'His father is the only son of my mother.' How is Sunita related to Ravi?",
    ["Aunt (father's sister)", "Mother", "Sister", "Grandmother"],
    "Why: the only son of Sunita's mother is Sunita's brother. So Ravi's father is Sunita's brother, and Sunita is Ravi's aunt (his father's sister). "
    "She cannot be his mother: then the 'only son of my mother' would be her own brother married to her. "
    "Grew from: 2021 Q45 (Nandini is the only daughter of Madan's sister Sangita's brother). Break the sentence from the end: 'the only son of my mother' = my brother.")
add(BR, "In a family of six members P, Q, R, S, T and U, there are two married couples. Q is the father of T. U is the grandfather of R. S is the grandmother of T. T is the brother of R. Who is the mother of R?",
    ["P", "S", "U", "Q"],
    "Why: T and R are brother and sister (or brothers), children of Q. U and S are the grandparents, one married couple. "
    "The second couple must be Q and his wife, and the only person left is P. So P is the mother of T and R. "
    "Grew from: 2018 Q10 (six persons: two fathers, three brothers, a mother) and 2021 Q18-20 (family puzzles). Place the grandparents, then the parents, then the children.")

# ---- Analogy and classification (6)
add(AN, "Select the set whose numbers are related in the same way as the numbers of the set (3, 4, 25).",
    ["(5, 12, 169)", "(6, 8, 48)", "(2, 3, 12)", "(7, 1, 49)"],
    "Why: 3² + 4² = 9 + 16 = 25. Check: 5² + 12² = 25 + 144 = 169. Yes. 6² + 8² = 100, not 48; 2² + 3² = 13, not 12; 7² + 1² = 50, not 49. "
    "Grew from: 2021 Q10 = Q43 (24, 10, 392) and 2025 Q25 (18, 6, 216). Try +, ×, squares and cubes on the first two to get the third.")
add(AN, "7 is related to 50 in the same way as 11 is related to:",
    ["122", "121", "132", "120"],
    "Why: 7² + 1 = 50, so 11² + 1 = 122. (121 forgets the + 1; 132 is 11 × 12.) "
    "Grew from: 2018 Q40 (34 is related to 12 as 59 is related to ?). Check squares, cubes and n(n + 1) first.")
add(AN, "Ammeter : Electric current :: Hygrometer : ?",
    ["Humidity", "Air pressure", "Temperature", "Density of liquids"],
    "Why: an ammeter measures electric current; a hygrometer measures humidity (the water vapour in the air). A barometer measures air pressure, a thermometer temperature, a hydrometer the density of liquids. "
    "Grew from: 2018 Q5 (Seismography : Earthquake :: Tachometer : ?). Learn the -meters: anemometer wind speed, odometer distance, lactometer milk.")
add(AN, "Words: MET, ZIP, HOE, BUD, SKI. If the second letter of each word is changed to the letter just before it in the English alphabet, how many of the new letter groups will have no vowel?",
    ["1", "2", "3", "4"],
    "Why: MET → MDT (no vowel), ZIP → ZHP (no vowel), HOE → HNE (E is a vowel), BUD → BTD (no vowel), SKI → SJI (I is a vowel). Three groups have no vowel. "
    "Grew from: 2021 Q41 (THE MOD CPU RAM SHE) and 2025 Q27 (LAP BUT CAR SON HID): the same frame in two papers.", a=2)
add(AN, "Jaundice : Liver :: Cataract : ?",
    ["Eye", "Ear", "Skin", "Lungs"],
    "Why: jaundice is a disease of the liver; cataract is a disease of the eye (the lens turns cloudy). "
    "Grew from: 2025 Q24 (Tuberculosis : Lungs :: Typhoid : ?). Family: glaucoma eye, otitis ear, eczema skin, goitre thyroid, pneumonia lungs.")
add(AN, "Silk : Cocoon :: Pearl : ?",
    ["Oyster", "Sea", "Diver", "Necklace"],
    "Why: silk comes from the cocoon of the silkworm; a pearl comes from an oyster. The pair is product and the thing it is got from. "
    "Grew from: 2021 Q33 (Latex is to Rubber as Flax is to ?). Family: honey : hive, wool : sheep, lac : lac insect, paper : wood pulp.")

# ---- Non-verbal series (2)
POS = {"TL": (12, 12), "TM": (35, 12), "TR": (58, 12), "RM": (58, 35), "BR": (58, 58), "BM": (35, 58), "BL": (12, 58), "LM": (12, 35)}
def nvs_a(x, y, deg, p):
    px, py = POS[p]
    return rect(x, y, 70, 70) + arrow(x + 35, y + 35, deg) + dot(x + px, y + py)
F_NV1 = series_fig([(0, "TL"), (-90, "TM"), (-180, "TR"), (-270, "RM"), None],
                   [(90, "BR"), (0, "BM"), (0, "BR"), (180, "BR")], nvs_a)
add(NV, "Which answer figure will come in place of the question mark (?) in the series?",
    ["1", "2", "3", "4"],
    "Why: two things change. The arrow turns 90° anticlockwise each step (up, left, down, right), so the fifth points up again. "
    "The dot moves clockwise round the edge of the box, one step at a time (top-left, top-middle, top-right, right-middle), so the fifth is at the bottom-right. "
    "Up arrow with the dot at the bottom-right = figure (3). (1) has the arrow turned the wrong way, (2) moves the dot one step too far, (4) points down. "
    "Grew from: 2025 Q7, Q20, Q34, Q35 (figure series, five in 2025). Follow one part at a time.",
    k="fig", a=2, f=F_NV1)

def nvs_b(x, y, n, mark):
    cx, cy = x + 35, y + 35
    b = rect(x, y, 70, 70) + ngon(cx, cy, 27, n)
    if mark == "+": b += line(cx - 8, cy, cx + 8, cy) + line(cx, cy - 8, cx, cy + 8)
    else: b += line(cx - 6, cy - 6, cx + 6, cy + 6) + line(cx - 6, cy + 6, cx + 6, cy - 6)
    return b
F_NV2 = series_fig([(3, "+"), (4, "x"), (5, "+"), (6, "x"), None],
                   [(7, "x"), (8, "+"), (7, "+"), (6, "+")], nvs_b)
add(NV, "Select the answer figure that continues the series of figures.",
    ["1", "2", "3", "4"],
    "Why: the outline gets one more side each step (3, 4, 5, 6), so the fifth has 7 sides. The mark inside changes between + and × (+, ×, +, ×), so the fifth has +. "
    "Seven sides with + = figure (3). (1) has 7 sides but ×, (2) has 8 sides, (4) has 6 sides. "
    "Grew from: 2025 Q7 and Q34 (a count that grows and a mark that changes). Count the sides carefully: 7 and 8 look alike.",
    k="fig", a=2, f=F_NV2)

# ---- Mirror images (5)
def word_fig(word, opts, water=False):
    m1.WORD = word
    if water:
        b = lab(30, 36, "(X)") + word_row(120, 36, "plain") + line(100, 62, 330, 62, True, BLUE) + tx(342, 62, "W", 11, "start", BLUE)
    else:
        b = lab(30, 40, "(X)") + word_row(130, 40, "plain") + line(130 + 17 * len(word), 14, 130 + 17 * len(word), 66, True, BLUE) + tx(142 + 17 * len(word), 40, "M", 11, "start", BLUE)
    b += line(10, 84, 510, 84, True)
    pos = [(40, 120), (290, 120), (40, 185), (290, 185)]
    for i, m in enumerate(opts):
        x, y = pos[i]
        b += lab(x - 12, y, "(%d)" % (i + 1)) + word_row(x + 22, y, m)
    return svg(520, 215, b)
F_MI1 = word_fig("JAJPUR4568", ["rev", "flipeach", "mirror", "water"])
add(MI, "Which answer figure is the correct mirror image of (X) when the mirror is held on its right side (line M)?",
    ["1", "2", "3", "4"],
    "Why: a mirror on the right reverses the order of the characters (8 comes first, next to the mirror) and also flips each character left to right. Figure (3) does both. "
    "(1) only reverses the order, (2) only flips each character in place, (4) is the water image (upside down). "
    "Grew from: 2018 Q42 = 2021 Q46 (TARAIN1014A, asked twice) and 2025 Q36 (EFFECTIVE). Letters like A and U look the same, so judge by J, P, R and the digits 4, 5, 6.",
    k="fig", a=2, f=F_MI1)
F_MI2 = word_fig("PURI2026", ["mirror", "water", "rev", "flipeach"], water=True)
add(MI, "Which answer figure is the water image of (X)? (The water surface is the line W below it.)",
    ["1", "2", "3", "4"],
    "Why: a water image turns each character upside down and keeps the order from left to right. Figure (2) does this. "
    "(1) is the mirror image (order reversed and flipped sideways), (3) only reverses the order, (4) flips each character sideways. "
    "Grew from: 2021 Q47 (water image). Judge by P, R and the digits 2 and 6, which change when turned upside down.",
    k="fig", a=1, f=F_MI2)
F_MI3 = word_fig("8205796", ["water", "flipeach", "rev", "mirror"])
add(MI, "Which answer figure is the correct mirror image of the number (X) when the mirror is held on its right side (line M)?",
    ["1", "2", "3", "4"],
    "Why: the mirror reverses the order (6 comes first) and flips each digit left to right: figure (4). "
    "(1) is the water image, (2) flips each digit but keeps the order, (3) reverses the order but does not flip the digits. "
    "Grew from: 2018 Q42 = 2021 Q46 (letters and digits in a mirror). 8 and 0 look the same; watch 2, 5, 7, 9 and 6.",
    k="fig", a=3, f=F_MI3)
add(MI, "At which of the following times will a clock and its image in a plane mirror show exactly the same time?",
    ["6:00", "3:00", "9:00", "4:30"],
    "Why: mirror time = 11:60 − real time. They are the same only when the time is half of 11:60 = 5:60, that is 6:00 (or 12:00). "
    "At 6:00 both hands lie on the line from 12 to 6, which the mirror does not move. At 3:00 the mirror shows 9:00 and at 4:30 it shows 7:30. "
    "Grew from: 2018 Q46, Q47 and 2021 Q50 (clocks in a mirror, three times). Rule both ways: actual = 11:60 − mirror time.")
def fshape(cx, cy, fx=1, fy=1, deg=0):
    bar = move([(-12, -26), (-12, 26)], cx, cy, deg, fx, fy)
    top = move([(-12, -26), (18, -26)], cx, cy, deg, fx, fy)
    mid = move([(-12, -4), (8, -4)], cx, cy, deg, fx, fy)
    d = move([(14, 16)], cx, cy, deg, fx, fy)[0]
    return (line(bar[0][0], bar[0][1], bar[1][0], bar[1][1]) + line(top[0][0], top[0][1], top[1][0], top[1][1])
            + line(mid[0][0], mid[0][1], mid[1][0], mid[1][1]) + dot(d[0], d[1]))
def img(fn, kind):
    return {"plain": lambda x, y: fn(x, y), "mirror": lambda x, y: fn(x, y, -1, 1), "water": lambda x, y: fn(x, y, 1, -1),
            "turn": lambda x, y: fn(x, y, 1, 1, 180), "rot90": lambda x, y: fn(x, y, 1, 1, 90)}[kind]
# point sets of the options must all differ
def pts(kind):
    fx, fy, dg = {"mirror": (-1, 1, 0), "water": (1, -1, 0), "turn": (1, 1, 180), "rot90": (1, 1, 90)}[kind]
    return frozenset(move([(-12, -26), (-12, 26), (18, -26), (-12, -4), (8, -4), (14, 16)], 0, 0, dg, fx, fy))
assert len({pts(k) for k in ("turn", "mirror", "water", "rot90")}) == 4
b = lab(150, 50, "(X)") + rect(190, 12, 80, 76) + fshape(230, 50) + line(175, 100, 285, 100, True, BLUE) + tx(295, 100, "W", 11, "start", BLUE)
b += line(10, 118, 510, 118, True)
b += four_options(135, [img(fshape, "turn"), img(fshape, "rot90"), img(fshape, "mirror"), img(fshape, "water")])
F_MI5 = svg(520, 240, b)
add(MI, "Which answer figure is the water image of the figure (X)? (The water surface is the line W below it.)",
    ["1", "2", "3", "4"],
    "Why: a water image swaps top and bottom and keeps left and right. In (X) the long arm is at the top and both arms point right, with the dot at the bottom right. "
    "In the water image the long arm goes to the bottom, the arms still point right and the dot moves to the top right: figure (4). "
    "(1) is the figure turned 180° (the arms point left), (2) is a quarter turn, (3) is the mirror image (arms point left, long arm still at the top). "
    "Grew from: 2021 Q47 (water image of a figure). Check one thing at a time: which way the arms point, where the long arm is, where the dot is.",
    k="fig", a=3, f=F_MI5)

# ---- Cubes and dice (5)
add(CU, "The six faces of a cube are to be painted so that no two faces that share an edge have the same colour. What is the largest number of faces that can be painted with one colour?",
    ["1", "2", "3", "4"],
    "Why: a face touches four of the other five faces; only the opposite face does not touch it. So one colour can go on two opposite faces at most. "
    "That is why three colours are enough for a cube (three pairs of opposite faces). "
    "Grew from: 2025 Q38 (minimum colours to paint a cube so that no two adjacent faces match: 3).", a=1)
add(CU, "A triangular prism has two triangular faces and three rectangular faces. What is the minimum number of colours needed to paint it so that no two faces sharing an edge have the same colour?",
    ["4", "3", "2", "5"],
    "Why: the three rectangles all touch one another, so they need three different colours. Each triangle touches all three rectangles, so it needs a fourth colour. "
    "The two triangles do not touch each other, so they can share that fourth colour. Total 4. "
    "Grew from: 2025 Q38 (cube: 3 colours). Method: find the faces that all touch one another first.")
add(CU, "A cube is painted on all its faces and then cut into 216 small cubes of the same size. How many small cubes have at most two faces painted?",
    ["208", "48", "144", "152"],
    "Why: 216 = 6 × 6 × 6. Only the 8 corner cubes have three faces painted. 'At most two' means two, one or none: 216 − 8 = 208. "
    "(Two faces: 12 × 4 = 48; one face: 6 × 16 = 96; none: 4³ = 64; 48 + 96 + 64 = 208.) "
    "Grew from: 2025 Q45 ('at least two faces painted') and 2025 Q21, 2021 Q4-5. Read 'at least' and 'at most' carefully.")
add(CU, "A cuboid of size 6 cm × 4 cm × 3 cm is painted on all its faces and then cut into cubes of side 1 cm. How many of the small cubes have exactly two faces painted?",
    ["28", "24", "32", "40"],
    "Why: the two-face cubes lie along the 12 edges, leaving out the corners. A cuboid has 4 edges of each length. "
    "Edges of 6: 4 × (6 − 2) = 16; edges of 4: 4 × (4 − 2) = 8; edges of 3: 4 × (3 − 2) = 4. Total 28. "
    "Grew from: 2025 Q21 and Q45 (painted cubes in all three papers). For a cuboid a × b × c: two faces = 4[(a − 2) + (b − 2) + (c − 2)].")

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
def consistent(views):
    sol = []
    for p in itertools.permutations(range(1, 7)):
        die = dict(zip("TSENWB", p))
        if all(any(die[g["T"]] == t and die[g["S"]] == l and die[g["E"]] == r for g in ROTS) for (t, l, r) in views): sol.append(die)
    return sol
def opp_of(views, x):
    out = set()
    for d in consistent(views):
        pos = [k for k, v in d.items() if v == x][0]
        out.add(d[{"T": "B", "B": "T", "N": "S", "S": "N", "E": "W", "W": "E"}[pos]])
    return out
VD = [(3, 1, 2), (3, 6, 5), (4, 6, 2)]
assert consistent(VD) and opp_of(VD, 4) == {3} and opp_of(VD, 1) == {6} and opp_of(VD, 2) == {5}
b = (iso(80, 70, 38, "3", "1", "2") + lab(80, 134, "I") + iso(220, 70, 38, "3", "6", "5") + lab(220, 134, "II")
     + iso(360, 70, 38, "4", "6", "2") + lab(360, 134, "III"))
F_CU = svg(440, 150, b)
add(CU, "Three positions of the same die are shown. If the face showing 4 is at the bottom, which number is on the top?",
    ["3", "1", "6", "5"],
    "Why: the number on top is the one opposite 4. The face 3 is seen next to 1, 2 (in I), 6 and 5 (in II). So 3 touches 1, 2, 5 and 6, and the only face left, 4, must be opposite 3. "
    "So with 4 at the bottom, 3 is on top. (The other pairs are 1-6 and 2-5.) "
    "Grew from: 2025 Q9 and Q37 (number on top when another is at the bottom) and 2021 Q40 (three positions). Shortcut: a face seen next to four different faces is opposite the fifth.",
    k="fig", a=0, f=F_CU)

# ---- Grouping identical figures (5)
# counting: a square with both diagonals and both mid-lines
def count_triangles(segs):
    def inter(s1, s2):
        (x1, y1), (x2, y2) = s1; (x3, y3), (x4, y4) = s2
        d = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
        if d == 0: return None
        t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / d
        u = -((x1 - x2) * (y1 - y3) - (y1 - y2) * (x1 - x3)) / d
        if -1e-9 <= t <= 1 + 1e-9 and -1e-9 <= u <= 1 + 1e-9: return (round(x1 + t * (x2 - x1), 6), round(y1 + t * (y2 - y1), 6))
    P = set()
    for i in range(len(segs)):
        for j in range(i + 1, len(segs)):
            p = inter(segs[i], segs[j])
            if p: P.add(p)
    def on(p, s):
        (x1, y1), (x2, y2) = s
        cr = (x2 - x1) * (p[1] - y1) - (y2 - y1) * (p[0] - x1)
        return abs(cr) < 1e-6 and min(x1, x2) - 1e-6 <= p[0] <= max(x1, x2) + 1e-6 and min(y1, y2) - 1e-6 <= p[1] <= max(y1, y2) + 1e-6
    def joined(a, b): return any(on(a, s) and on(b, s) for s in segs)
    n = 0
    for a, b_, c in itertools.combinations(sorted(P), 3):
        if abs((b_[0] - a[0]) * (c[1] - a[1]) - (b_[1] - a[1]) * (c[0] - a[0])) < 1e-6: continue
        if joined(a, b_) and joined(b_, c) and joined(a, c): n += 1
    return n
TRI = [((4.5, 0), (0, 6)), ((4.5, 0), (9, 6)), ((4.5, 0), (3, 6)), ((4.5, 0), (6, 6)), ((0, 6), (9, 6)), ((2.25, 3), (6.75, 3))]
assert count_triangles(TRI) == 12
b = "".join(line(20 + 20 * a, 10 + 20 * b_, 20 + 20 * c, 10 + 20 * d) for (a, b_), (c, d) in TRI)
F_GR1 = svg(220, 140, b)
add(GR, "How many triangles are there in the figure? (Two lines are drawn from the top corner to the base, and one line is drawn across, parallel to the base.)",
    ["12", "10", "8", "14"],
    "Why: every triangle has the top corner as its apex. Four lines come down from the apex (the two sides and the two inside lines), so any two of them make a pair: 4 × 3 ÷ 2 = 6 pairs. "
    "Each pair is closed by a straight line across: the middle line or the base. So 6 × 2 = 12 triangles. "
    "Grew from: 2021 Q8 and 2018 Q27 (number of triangles). Rule: (pairs of lines from the apex) × (number of lines across).",
    k="fig", a=0, f=F_GR1)
def gfig(kind):
    def f(x, y):
        if kind == "tri": return poly([(x - 18, y + 16), (x + 18, y + 16), (x, y - 18)])
        if kind == "sq": return rect(x - 16, y - 16, 32, 32)
        if kind == "zig": return poly([(x - 20, y + 12), (x - 8, y - 14), (x + 4, y + 12), (x + 18, y - 14)], False)
        if kind == "circle": return ring(x, y, 18)
        if kind == "ellipse": return '<ellipse cx="%g" cy="%g" rx="22" ry="12"/>' % (x, y)
        if kind == "wave": return '<path d="M%g %g q 10 -20 20 0 t 20 0"/>' % (x - 20, y)
        if kind == "semi": return '<path d="M%g %g a 20 20 0 0 1 40 0 z"/>' % (x - 20, y + 10)
        if kind == "drop": return '<path d="M%g %g l 30 0 a 30 30 0 0 0 -30 -30 z"/>' % (x - 15, y + 15)
        if kind == "pin": return line(x, y + 18, x, y - 4) + ring(x, y - 12, 8)
    return f
G1 = [gfig(k) for k in ("tri", "circle", "semi", "sq", "wave", "drop", "zig", "ellipse", "pin")]
add(GR, "Group the nine figures into three classes on the basis of identical properties.",
    ["1, 4, 7; 2, 5, 8; 3, 6, 9", "1, 4, 7; 2, 6, 8; 3, 5, 9", "1, 4, 8; 2, 5, 7; 3, 6, 9", "1, 3, 7; 2, 5, 8; 4, 6, 9"],
    "Why: look at the kind of lines each figure is drawn with. Only straight lines: 1 (triangle), 4 (square), 7 (zig-zag). Only curved lines: 2 (circle), 5 (wave), 8 (oval). "
    "Both straight and curved lines: 3 (half circle), 6 (quarter circle) and 9 (pin: a straight stem and a ring). "
    "Grew from: 2025 Q11, Q22, Q23, Q46 (grouping, five questions in 2025). Method: sides first, then straight or curved, then lines inside, then dots or shading.",
    k="fig", a=0, f=nine(G1))

GREY = "#d9d9d9"
def shaded(shape, part):
    def f(x, y):
        out = ""
        if shape == "sq":
            if part == "full": out += '<rect x="%g" y="%g" width="34" height="34" fill="%s" stroke="none"/>' % (x - 17, y - 17, GREY)
            if part == "half": out += '<rect x="%g" y="%g" width="17" height="34" fill="%s" stroke="none"/>' % (x - 17, y - 17, GREY)
            out += rect(x - 17, y - 17, 34, 34)
        elif shape == "circle":
            if part == "full": out += '<circle cx="%g" cy="%g" r="18" fill="%s" stroke="none"/>' % (x, y, GREY)
            if part == "half": out += '<path d="M%g %g a 18 18 0 0 0 0 36 z" fill="%s" stroke="none"/>' % (x, y - 18, GREY)
            out += ring(x, y, 18)
            if part == "half": out += line(x, y - 18, x, y + 18)
        elif shape == "tri":
            P = [(x - 19, y + 16), (x + 19, y + 16), (x, y - 19)]
            if part == "full": out += '<polygon points="%s" fill="%s" stroke="none"/>' % (" ".join("%g,%g" % p for p in P), GREY)
            if part == "half": out += '<polygon points="%s" fill="%s" stroke="none"/>' % (" ".join("%g,%g" % p for p in [(x - 19, y + 16), (x, y + 16), (x, y - 19)]), GREY)
            out += poly(P)
            if part == "half": out += line(x, y + 16, x, y - 19)
        elif shape == "hex":
            P = [(round(x + 19 * math.cos(math.radians(60 * i)), 1), round(y + 19 * math.sin(math.radians(60 * i)), 1)) for i in range(6)]
            if part == "full": out += '<polygon points="%s" fill="%s" stroke="none"/>' % (" ".join("%g,%g" % p for p in P), GREY)
            if part == "half": out += '<polygon points="%s" fill="%s" stroke="none"/>' % (" ".join("%g,%g" % p for p in [P[3], P[4], P[5], P[0]]), GREY)
            out += poly(P)
            if part == "half": out += line(P[3][0], P[3][1], P[0][0], P[0][1])
        if shape == "sq" and part == "half": out += line(x, y - 17, x, y + 17)
        return out
    return f
G2 = [shaded("sq", "half"), shaded("circle", "none"), shaded("tri", "full"), shaded("hex", "none"), shaded("tri", "half"),
      shaded("circle", "full"), shaded("tri", "none"), shaded("hex", "half"), shaded("sq", "full")]
add(GR, "Divide the nine figures into three groups of three, each group having figures that share one common property.",
    ["1, 5, 8; 2, 4, 7; 3, 6, 9", "1, 5, 8; 2, 4, 9; 3, 6, 7", "1, 3, 8; 2, 4, 7; 5, 6, 9", "1, 5, 7; 2, 4, 8; 3, 6, 9"],
    "Why: the outlines repeat (square, circle, triangle, hexagon) in every group, so they cannot be the rule. Look at the shading. Half shaded: 1, 5, 8. Not shaded: 2, 4, 7. Fully shaded: 3, 6, 9. "
    "Grew from: 2025 Q11, Q22, Q23, Q46. When the shapes do not split into three sets of three, look at what is done to them: shading, lines inside, dots.",
    k="fig", a=0, f=nine(G2))

def colour_fig():
    cx, cy = 90, 75
    b = ring(cx, cy, 62) + ring(cx, cy, 22)
    for i in range(6):
        a = math.radians(-90 + 60 * i)
        b += line(cx + 22 * math.cos(a), cy + 22 * math.sin(a), cx + 62 * math.cos(a), cy + 62 * math.sin(a))
    return svg(180, 150, b)
# regions: centre disc 0 touches sectors 1-5; sectors form a ring of five
ADJ = {(0, i) for i in range(1, 7)} | {(i, i % 6 + 1) for i in range(1, 7)}
def min_colours():
    for k in range(1, 7):
        for c in itertools.product(range(k), repeat=7):
            if all(c[a] != c[b_] for a, b_ in ADJ): return k
assert min_colours() == 3
add(GR, "What is the minimum number of colours needed to colour the figure so that no two regions sharing a boundary line have the same colour? (A small circle in the middle, and the ring around it cut into six parts.)",
    ["3", "2", "4", "6"],
    "Why: the six parts of the ring form a closed chain of six. An even chain can be coloured with two colours one after the other (red, blue, red, blue, red, blue), and the sixth part, blue, sits next to the first, red: no clash. "
    "The middle circle touches all six parts, so it needs a third colour. Total 3. (With five parts in the ring the chain would be odd and the answer 4.) "
    "Grew from: 2021 Q27 (minimum colours for a figure of rings and lines). Count the parts round the ring: even needs 2, odd needs 3, then add 1 for a middle region that touches them all.",
    k="fig", a=0, f=colour_fig())
def mark(shape, where):
    def f(x, y):
        if shape == "sq": out = rect(x - 15, y - 15, 30, 30); edge = (x + 15, y); outside = (x + 15, y - 22); inside = (x, y)
        elif shape == "circle": out = ring(x, y, 16); edge = (x - 16, y); outside = (x + 13, y + 21); inside = (x, y)
        elif shape == "tri": out = poly([(x - 18, y + 14), (x + 18, y + 14), (x, y - 18)]); edge = (x, y + 14); outside = (x - 19, y - 12); inside = (x, y + 4)
        elif shape == "dia": out = poly([(x, y - 20), (x + 16, y), (x, y + 20), (x - 16, y)]); edge = (x + 8, y - 10); outside = (x + 16, y + 18); inside = (x, y)
        px, py = {"in": inside, "on": edge, "out": outside}[where]
        return out + ring(px, py, 4)
    return f
G3 = [mark("sq", "on"), mark("circle", "in"), mark("tri", "out"), mark("dia", "in"), mark("sq", "out"),
      mark("tri", "on"), mark("circle", "out"), mark("dia", "on"), mark("tri", "in")]
add(GR, "Group the nine figures into three classes on the basis of identical properties.",
    ["1, 6, 8; 2, 4, 9; 3, 5, 7", "1, 6, 8; 2, 4, 7; 3, 5, 9", "1, 6, 9; 2, 4, 8; 3, 5, 7", "1, 4, 8; 2, 6, 9; 3, 5, 7"],
    "Why: every figure has a small ring. Look at where it sits. On the outline: 1, 6, 8. Inside the figure: 2, 4, 9. Outside the figure: 3, 5, 7. "
    "Grew from: 2025 Q11, Q22, Q23, Q46 (grouping). The shapes are mixed in every group on purpose: the rule is the position of the small ring.",
    k="fig", a=0, f=nine(G3))

# ================================================================ MATHS (50)
# ---- Arithmetic (25)
add(ARI, "The HCF of two numbers is 12 and their product is 4320. How many such pairs of numbers are possible?",
    ["4", "2", "3", "8"],
    "Why: write the numbers as 12a and 12b, where a and b have no common factor. 144ab = 4320, so ab = 30. "
    "Co-prime pairs with product 30: (1, 30), (2, 15), (3, 10), (5, 6). So 4 pairs: (12, 360), (24, 180), (36, 120), (60, 72). "
    "Grew from: 2015 Q57 and Q52-53 (theory of real numbers: HCF, Euclid's division). Check: the LCM is always 4320 ÷ 12 = 360.",
    calc="4")
add(ARI, "A man buys pens at 12 for Rs 10 and sells them at 10 for Rs 12. What is his gain per cent?",
    ["44%", "20%", "40%", "36%"],
    "Why: cost of one pen = 10/12 = Rs 5/6; selling price of one = 12/10 = Rs 6/5. Gain % = (6/5 ÷ 5/6 − 1) × 100 = (36/25 − 1) × 100 = 44%. "
    "Shortcut: the rate is (12 × 12)/(10 × 10) = 1.44. (20% is the trap of using only one rate.) "
    "Grew from: 2018 Q59, 2021 Q59 and 2025 Q72, Q89 (profit and loss in all three papers).",
    calc="((12/10)/(10/12)-1)*100")
add(ARI, "If the number 653xy is divisible by 90, then (x + y) = ?",
    ["4", "2", "3", "6"],
    "Why: 90 = 9 × 10. Divisible by 10, so y = 0. Divisible by 9: 6 + 5 + 3 + x + 0 = 14 + x must be a multiple of 9, so x = 4. x + y = 4. "
    "Family next: 653xy divisible by 80 or 72 (8 and 9 together), the largest or smallest such number.",
    calc="4", src="2025 Q100")
add(ARI, "A shopkeeper marks his goods 40% above the cost price and allows two successive discounts of 10% and 5%. What is his profit per cent?",
    ["19.7%", "25%", "26%", "21.5%"],
    "Why: take cost = 100. Marked price = 140. After 10% off: 126. After a further 5% off: 126 × 0.95 = 119.70. Profit = 19.7%. "
    "(25% is the trap of taking 40 − 15; 26% stops after the first discount.) "
    "Grew from: 2025 Q72 and Q89 (profit and loss); discounts are the next angle. Successive discounts multiply: 0.9 × 0.95 = 0.855, not 0.85.",
    calc="(1.4*0.9*0.95-1)*100")
add(ARI, "Pipe A can fill a tank in 12 hours and pipe B can fill it in 18 hours. Both are opened together, and after 4 hours pipe A is closed. How many more hours will B take to fill the rest of the tank?",
    ["8 hours", "6 hours", "10 hours", "4 hours"],
    "Why: together they fill 1/12 + 1/18 = 5/36 of the tank per hour. In 4 hours: 20/36 = 5/9. The rest is 4/9, and B alone fills it in 18 × 4/9 = 8 hours. "
    "Grew from: 2025 Q97 (after how much time should B be closed so the tank is full in 18 minutes) and Q91. Here the twist is turned round: one pipe is shut and you find the time for the rest.",
    calc="18*(1-4*(1/12+1/18))")
add(ARI, "What is the least number that must be added to 7231 to make it exactly divisible by 17?",
    ["11", "6", "7", "9"],
    "Why: 17 × 425 = 7225, so 7231 leaves a remainder of 6. To reach the next multiple add 17 − 6 = 11 (7242 = 17 × 426). "
    "(6 is the number to subtract, not add.) Grew from: 2025 Q56 (least number to subtract from 1672 for 17) and 2018 Q52.",
    calc="17-7231%17")
add(ARI, "A tank has two filling pipes that can fill it in 10 hours and 15 hours. Because of a leak at the bottom, both pipes together take 8 hours to fill it. In how many hours can the leak alone empty the full tank?",
    ["24 hours", "30 hours", "20 hours", "40 hours"],
    "Why: the two pipes fill 1/10 + 1/15 = 1/6 of the tank per hour. With the leak, they fill 1/8 per hour. The leak empties 1/6 − 1/8 = 1/24 per hour, so 24 hours. "
    "Grew from: 2025 Q74 (a leak: 3 hours becomes 3½ hours). LCM method: tank = 120 units; pipes 12 + 8 = 20 per hour; with leak 15 per hour; leak 5 per hour: 120/5 = 24.",
    calc="1/(1/10+1/15-1/8)")
add(ARI, "A train 300 m long is running at 66 km/h. In what time will it pass a man walking at 6 km/h towards the train?",
    ["15 seconds", "18 seconds", "20 seconds", "12 seconds"],
    "Why: they move towards each other, so add the speeds: 66 + 6 = 72 km/h = 72 × 5/18 = 20 m/s. The train must cover its own length: 300/20 = 15 seconds. "
    "(18 seconds is the answer if the man walked the same way: 60 km/h.) "
    "Grew from: 2025 Q59 and Q82 (a train passing a man running the other way). Next: the man's speed or the train's length is the unknown.",
    calc="300/((66+6)*5/18)")
add(ARI, "In a game of 100 points, A can give B 20 points and C 28 points. How many points can B give C in a game of 100 points?",
    ["10", "8", "12", "9"],
    "Why: when A scores 100, B scores 80 and C scores 72. So when B scores 80, C scores 72, and when B scores 100, C scores 72 × 100/80 = 90. B can give C 100 − 90 = 10 points. "
    "(8 is the trap of 28 − 20.) "
    "Grew from: 2025 Q60 and Q65 (races: A beats B, a start of 4 m). A game of points works like a race: 'give 20 points' = 'give a start of 20 m'.",
    calc="100-72*100/80")
add(ARI, "Simplify: (0.73³ + 0.27³) ÷ (0.73² − 0.73 × 0.27 + 0.27²)",
    ["1", "0.46", "2", "0.5"],
    "Why: a³ + b³ = (a + b)(a² − ab + b²). So the fraction is just a + b = 0.73 + 0.27 = 1. "
    "(0.46 = a − b, which comes from the a³ − b³ form.) Grew from: 2015 Q55, 2018 Q55 and 2021 Q55 (identities such as [(799 + 267)² − (799 − 267)²] ÷ (799 × 267) = 4).",
    calc="(0.73**3+0.27**3)/(0.73**2-0.73*0.27+0.27**2)")
add(ARI, "A farm has some hens and goats, looked after by 6 keepers. Altogether there are 50 heads and 142 feet. How many goats are there?",
    ["21", "22", "15", "27"],
    "Why: animal heads = 50 − 6 = 44; animal feet = 142 − 12 = 130. If all 44 were hens: 88 feet. The extra 130 − 88 = 42 feet come from goats, 2 extra each: 21 goats (and 23 hens). "
    "(Forgetting the keepers gives 22 or 27.) Grew from: 2025 Q75 (a caravan of hens, goats, camels and keepers) and Reasoning 2021 Q11 (deer and peacocks).",
    calc="(142-12-2*(50-6))/2")
add(ARI, "A number when divided by 6 leaves a remainder 4. The quotient, when divided by 5, leaves a remainder 3. What remainder will be left when the number is divided by 30?",
    ["22", "7", "12", "19"],
    "Why: number = 6q + 4 and q = 5k + 3. So number = 6(5k + 3) + 4 = 30k + 22. The remainder on division by 30 is 22. "
    "Shortcut for successive division: first divisor × second remainder + first remainder = 6 × 3 + 4 = 22. "
    "Grew from: 2025 Q70 and 2021 Q82 (number system).",
    calc="(6*(5*0+3)+4)%30")
add(ARI, "If x = 7 + 4√3, then the value of √x + 1/√x is:",
    ["4", "2√3", "2", "14"],
    "Why: 7 + 4√3 = 4 + 4√3 + 3 = (2 + √3)², so √x = 2 + √3. Then 1/√x = 1/(2 + √3) = 2 − √3. √x + 1/√x = (2 + √3) + (2 − √3) = 4. "
    "(2√3 is √x − 1/√x; 14 is x + 1/x.) Grew from: 2025 Q76, Q80, Q86 and Q93 (surds and indices). Look for a perfect square of the form (a + √b)².",
    calc="math.sqrt(7+4*math.sqrt(3))+1/math.sqrt(7+4*math.sqrt(3))")
add(ARI, "Find the sum: 1/(2 × 5) + 1/(5 × 8) + 1/(8 × 11) + ... + 1/(29 × 32)",
    ["5/32", "15/32", "1/6", "5/16"],
    "Why: each term splits as 1/(a × (a + 3)) = (1/3)(1/a − 1/(a + 3)). Adding, the middle terms cancel: (1/3)(1/2 − 1/32) = (1/3)(15/32) = 5/32. "
    "(15/32 forgets the 1/3.) Grew from: 2018 Q51 and 2021 Q51 (telescoping series, slot one in both papers). The factor in front is 1 ÷ the gap.",
    calc="(1/3)*(1/2-1/32)")
add(ARI, "In a 200 m race, A beats B by 20 m and B beats C by 20 m. By how many metres does A beat C in a 200 m race?",
    ["38 m", "40 m", "36 m", "42 m"],
    "Why: when A runs 200, B runs 180. When B runs 200, C runs 180, so when B runs 180, C runs 180 × 180/200 = 162. So A beats C by 200 − 162 = 38 m. "
    "(40 m is the trap of adding the two leads.) Grew from: 2025 Q60 and Q65 (races).",
    calc="200-200*0.9*0.9")
add(ARI, "A father is now three times as old as his son. Five years ago, he was four times as old as his son was then. After how many years will the father be twice as old as his son?",
    ["15 years", "10 years", "20 years", "30 years"],
    "Why: let the son be s; the father is 3s. Five years ago: 3s − 5 = 4(s − 5), so s = 15 and the father is 45. "
    "Twice as old after t years: 45 + t = 2(15 + t), so t = 15. (Then 60 and 30.) "
    "Grew from: 2025 Q52 (one year ago, four times as old) and Q85. Two steps: find the ages, then the year.",
    calc="45-2*15")
add(ARI, "√0.00059049 = ?",
    ["0.0243", "0.243", "0.00243", "0.0729"],
    "Why: 59049 = 243², and 0.00059049 has 8 decimal places, so its root has 4: √0.00059049 = 0.0243. "
    "(0.243 has only 3 decimal places; 0.0729 is not a root of it.) Grew from: 2021 Q63 (√1.5625 = ?) and 2025 Q99 (least number to add for a perfect square). Rule: the root of a decimal has half as many decimal places.",
    calc="math.sqrt(0.00059049)")
add(ARI, "12 men working 8 hours a day can build a wall 96 m long in 10 days. In how many days will 16 men working 6 hours a day build a similar wall 72 m long?",
    ["7½ days", "10 days", "8 days", "6 days"],
    "Why: M1 × H1 × D1 / W1 = M2 × H2 × D2 / W2. 12 × 8 × 10 / 96 = 16 × 6 × D / 72. So 10 = 96D/72, D = 7.5 days. "
    "Grew from: 2018 Q61, 2021 Q61 and 2025 Q53, Q73, Q77, Q83 (time and work in all three papers).",
    calc="12*8*10*72/(96*16*6)")
add(ARI, "A sum of money earns Rs 1,200 more as simple interest in 4 years when the rate of interest is raised by 3% per annum. What is the sum?",
    ["Rs 10,000", "Rs 12,000", "Rs 9,000", "Rs 4,000"],
    "Why: the extra interest comes only from the extra 3%: P × 3 × 4 / 100 = 1200, so P = 1200 × 100 / 12 = Rs 10,000. "
    "(Rs 4,000 forgets the 4 years.) Grew from: 2018 Q60 and 2021 Q60 (CI − SI) and 2025 Q78, Q90. Next: the rate raised by r% for t years and a different extra interest.",
    calc="1200*100/(3*4)")
add(ARI, "(3.6 × 10⁻³) × (2.5 × 10⁵) = ?",
    ["9 × 10²", "9 × 10³", "9 × 10⁻²", "90 × 10³"],
    "Why: multiply the numbers and add the powers: 3.6 × 2.5 = 9, and 10⁻³ × 10⁵ = 10². Answer 9 × 10² = 900. "
    "Grew from: 2018 Q54 and 2021 Q54 (0.04 × 0.0162 and 0.03 × 0.0165: products of decimals).",
    calc="3.6e-3*2.5e5/100")
add(ARI, "What is the angle between the hour hand and the minute hand of a clock at 8:24?",
    ["108°", "112°", "120°", "96°"],
    "Why: the hour hand is at 30 × 8 + 0.5 × 24 = 252°, the minute hand at 6 × 24 = 144°. The angle = 252 − 144 = 108°. "
    "Shortcut: angle = |30H − 5.5M| = |240 − 132| = 108°. (96° forgets that the hour hand also moves: 240 − 144.) "
    "Grew from: 2025 Q55 and Q69 (clocks that gain or lose). Angle between the hands is the next angle of this family.",
    calc="30*8-5.5*24")
add(ARI, "What is the mean proportional between 0.08 and 0.18?",
    ["0.12", "0.13", "0.012", "1.2"],
    "Why: the mean proportional of a and b is √(ab) = √(0.08 × 0.18) = √0.0144 = 0.12. (0.13 is the average.) "
    "Grew from: 2018 Q68 and 2021 Q68 (fourth proportional) and 2025 Q92.",
    calc="math.sqrt(0.08*0.18)")
add(ARI, "Express 0.23̄ (that is, 0.2333...) as a fraction.",
    ["7/30", "23/99", "23/90", "2/9"],
    "Why: x = 0.2333... Then 100x = 23.333... and 10x = 2.333... Subtract: 90x = 21, so x = 21/90 = 7/30. "
    "Rule: (all the digits − the digits that do not repeat) over (as many 9s as repeating digits, then as many 0s as non-repeating digits) = (23 − 2)/90. "
    "(23/99 is 0.2323..., 2/9 is 0.222....) Grew from: 2021 Q56 (0.68 recurring + 0.73 recurring).",
    calc="7/30")
add(ARI, "Two trains, 150 m and 200 m long, run on parallel tracks in opposite directions at 54 km/h and 72 km/h. How long will they take to cross each other completely?",
    ["10 seconds", "70 seconds", "12 seconds", "14 seconds"],
    "Why: opposite directions, so add the speeds: 54 + 72 = 126 km/h = 126 × 5/18 = 35 m/s. Distance = 150 + 200 = 350 m. Time = 350/35 = 10 s. "
    "(70 s is the answer if they ran in the same direction: 18 km/h = 5 m/s.) Grew from: 2025 Q59 and Q82 (trains).",
    calc="350/((54+72)*5/18)")
add(ARI, "A man spends 1/3 of his salary on food, 1/4 of the rest on rent and 1/5 of what is then left on travel. He saves the remaining Rs 4,800. What is his salary?",
    ["Rs 12,000", "Rs 14,400", "Rs 10,000", "Rs 16,000"],
    "Why: after food 2/3 is left; after rent 3/4 of that; after travel 4/5 of that. Saved part = 2/3 × 3/4 × 4/5 = 2/5 of the salary. 2/5 of the salary = 4800, so the salary = Rs 12,000. "
    "(Rs 14,400 takes the three fractions of the whole salary: 1 − 1/3 − 1/4 − 1/5 = 13/60 is wrong here, because each fraction is of what is left.) "
    "Grew from: 2025 Q51 (a boy read 3/8, then 4/5 of the rest; 30 pages left). Multiply the parts that remain.",
    calc="4800/(2/3*3/4*4/5)")
# ---- Algebra (11)
add(ALG, "Three numbers are in A.P. Their sum is 27 and their product is 504. What is the largest of the three numbers?",
    ["14", "12", "13", "15"],
    "Why: take the numbers as a − d, a, a + d. Sum 3a = 27, so a = 9. Product 9(81 − d²) = 504, so 81 − d² = 56, d² = 25, d = 5. Numbers 4, 9, 14; the largest is 14. "
    "Grew from: 2018 Q74, Q76, 2021 Q74 and 2015 Q63-64 (A.P. in every paper).",
    calc="9+5")
add(ALG, "In a class of 80 students, 48 play cricket, 36 play football and 12 play neither game. How many students play both games?",
    ["16", "4", "28", "12"],
    "Why: students who play at least one game = 80 − 12 = 68. n(C ∪ F) = n(C) + n(F) − n(C ∩ F): 68 = 48 + 36 − x, so x = 16. "
    "(4 forgets the 12 who play neither.) Grew from: 2021 Q78 (500 students who speak Hindi or English) and 2018 Q78. Always remove the 'neither' group first.",
    calc="48+36-(80-12)")
add(ALG, "If A has 3 elements and B has 4 elements, how many elements does the power set of A × B have?",
    ["4096", "128", "144", "2048"],
    "Why: A × B has 3 × 4 = 12 ordered pairs. A set with 12 elements has 2¹² = 4096 subsets. "
    "(128 = 2⁷ adds 3 and 4 instead of multiplying.) Grew from: 2018 Q83 and 2021 Q83 (power set has 2ⁿ elements, asked twice).",
    calc="2**12")
add(ALG, "The polynomials x³ + ax² − 2x + 4 and x³ − x² + ax − 6 leave the same remainder when divided by (x − 2). What is the value of a?",
    ["−5", "5", "−3", "3"],
    "Why: by the remainder theorem, put x = 2 in each. First: 8 + 4a − 4 + 4 = 4a + 8. Second: 8 − 4 + 2a − 6 = 2a − 2. Equal: 4a + 8 = 2a − 2, so a = −5. "
    "Grew from: 2018 Q66 (x³ + 3x² − kx + 4 divided by x − 2 leaves remainder k) and 2015 Q74-75. If the remainder is 0, (x − 2) is a factor.",
    calc="-10/2")
add(ALG, "If one zero of the polynomial 2x² − 5x + k is the reciprocal of the other, what is the value of k?",
    ["2", "5", "−2", "1/2"],
    "Why: if the zeroes are α and 1/α, their product is 1. For ax² + bx + c the product of zeroes is c/a = k/2. So k/2 = 1, k = 2. "
    "Grew from: 2015 Q71-73 (zeroes of a polynomial). Sum of zeroes = −b/a, product = c/a.",
    calc="2")
add(ALG, "If (1/9)^(x − 2) = 27^(x + 1), then x = ?",
    ["1/5", "5", "−1/5", "1"],
    "Why: write both as powers of 3. 1/9 = 3⁻², so the left side is 3^(−2x + 4). 27 = 3³, so the right side is 3^(3x + 3). Equal bases: −2x + 4 = 3x + 3, so 5x = 1, x = 1/5. "
    "Grew from: 2021 Q65 (p^(5x + 3) = 1 gives x = −3/5) and 2025 Q67. A fraction base is a negative power.",
    calc="1/5")
add(ALG, "If α and β are the roots of x² − 6x + 4 = 0, find the value of 1/α² + 1/β².",
    ["7/4", "3/2", "9/4", "7/2"],
    "Why: α + β = 6, αβ = 4. α² + β² = (α + β)² − 2αβ = 36 − 8 = 28. 1/α² + 1/β² = (α² + β²)/(αβ)² = 28/16 = 7/4. "
    "(3/2 is 1/α + 1/β.) Grew from: 2018 Q64 and 2021 Q64 (α and β, slot 64 in both papers).",
    calc="(36-8)/16")
add(ALG, "For what value of k will the equation kx² − 12x + 9 = 0 have two equal roots?",
    ["4", "3", "2", "6"],
    "Why: equal roots need the discriminant b² − 4ac = 0: 144 − 36k = 0, so k = 4. "
    "Grew from: 2018 Q72 and 2021 Q72 (the discriminant, asked twice). D > 0 two real roots, D = 0 equal roots, D < 0 no real roots.",
    calc="144/36")
add(ALG, "If (3x + 4y) : (2x + y) = 5 : 3, then x : y = ?",
    ["7 : 1", "1 : 7", "3 : 5", "5 : 1"],
    "Why: cross-multiply: 3(3x + 4y) = 5(2x + y), so 9x + 12y = 10x + 5y, which gives x = 7y. So x : y = 7 : 1. "
    "Grew from: 2018 Q67 and 2021 Q67 (ratio equations).",
    calc="7")
add(ALG, "For what value of k will the pair of equations 2x + ky = 5 and 6x + 15y = 11 have no solution?",
    ["5", "3", "15", "−5"],
    "Why: no solution when a1/a2 = b1/b2 ≠ c1/c2. 2/6 = k/15 gives k = 5, and then 5/11 ≠ 1/3, so the lines are parallel. "
    "(Equal ratios all through would give infinitely many solutions; a1/a2 ≠ b1/b2 gives exactly one.) Grew from: 2018 Q71-73 and 2021 Q71-73 (linear pairs).",
    calc="15/3")
add(ALG, "If a : b = 3 : 5, then (7a + 2b) : (4a + 3b) = ?",
    ["31 : 27", "27 : 31", "21 : 25", "13 : 9"],
    "Why: put a = 3 and b = 5: 7a + 2b = 21 + 10 = 31 and 4a + 3b = 12 + 15 = 27. So 31 : 27. "
    "Grew from: 2021 Q67 (x/5 = y/9: find (x + 5) : (y + 9)) and 2018 Q67. Shortcut: put the ratio numbers in directly.",
    calc="7*3+2*5")

# ---- Mensuration (3)
add(MEN, "A cone has base radius 14 cm and slant height 20 cm. What is its total surface area? (Take π = 22/7.)",
    ["1496 cm²", "880 cm²", "616 cm²", "1232 cm²"],
    "Why: total surface = curved surface + base = πr(l + r) = 22/7 × 14 × (20 + 14) = 44 × 34 = 1496 cm². "
    "(880 is the curved surface only; 616 is the base only.) Grew from: 2015 Q87, Q88 (cones) and 2021 Q88.",
    calc="44*34")
add(MEN, "A metal cylinder of radius 6 cm and height 32 cm is melted and made into small solid spheres of radius 2 cm. How many spheres are made?",
    ["108", "96", "72", "144"],
    "Why: volume of the cylinder = π × 36 × 32 = 1152π. Volume of one sphere = 4/3 × π × 8 = 32π/3. Number = 1152π ÷ 32π/3 = 108. "
    "Grew from: 2018 Q86 (a cylinder recast into spheres) and 2015 Q90. π always cancels: leave it out from the start.",
    calc="36*32/(4/3*8)")
add(MEN, "The curved surface area of a cylinder is 880 cm² and its radius is 7 cm. What is its volume? (Take π = 22/7.)",
    ["3080 cm³", "2860 cm³", "3520 cm³", "1540 cm³"],
    "Why: curved surface = 2πrh: 2 × 22/7 × 7 × h = 44h = 880, so h = 20 cm. Volume = πr²h = 22/7 × 49 × 20 = 3080 cm³. "
    "Shortcut: volume = curved surface × r/2 = 880 × 3.5 = 3080. Grew from: 2015 Q87-88 and 2021 Q88 (cone and cylinder surfaces).",
    calc="22/7*49*20")

# ---- Statistics & Probability (11)
add(STP, "A bag contains 4 red and 6 blue balls. Two balls are drawn at random together. What is the probability that at least one of them is red?",
    ["2/3", "1/3", "4/15", "2/5"],
    "Why: use the opposite event. Ways to pick 2 from 10 = 45. No red means both blue: 6C2 = 15. P(no red) = 15/45 = 1/3, so P(at least one red) = 1 − 1/3 = 2/3. "
    "(1/3 is the chance of no red; 4/15 is only red first and blue second, 4/10 × 6/9.) "
    "Grew from: 2021 Q84 and 2018 Q85 (marbles from a bag). 'At least one' is quickest as 1 − P(none).",
    calc="1-15/45")
add(STP, "The mean of 20 observations is 15. Later it was found that one observation, 34, was wrongly read as 43. What is the correct mean?",
    ["14.55", "15.45", "14.45", "15.55"],
    "Why: wrong total = 20 × 15 = 300. Correct total = 300 − 43 + 34 = 291. Correct mean = 291/20 = 14.55. "
    "(The mean falls by 9/20 = 0.45.) Grew from: 2018 Q95 and 2021 Q95 (averages of groups).",
    calc="(300-9)/20")
add(STP, "A letter is chosen at random from the letters of the word MATHEMATICS. What is the probability that it is a consonant?",
    ["7/11", "4/11", "6/11", "8/11"],
    "Why: MATHEMATICS has 11 letters. Vowels: A, E, A, I = 4. Consonants: 11 − 4 = 7. Probability = 7/11. "
    "Count every letter, repeats too. Grew from: 2021 Q89 (ASPIRATION) and 2018 Q89 (PROBABILITY).",
    calc="7/11")
add(STP, "A number is chosen at random from 1 to 100. What is the probability that it is a perfect square or a perfect cube?",
    ["3/25", "7/50", "1/10", "13/100"],
    "Why: perfect squares 1, 4, ..., 100: 10. Perfect cubes 1, 8, 27, 64: 4. Both (sixth powers) 1 and 64: 2. Squares or cubes = 10 + 4 − 2 = 12. Probability 12/100 = 3/25. "
    "(7/50 = 14/100 forgets to take away the 2 counted twice.) Grew from: 2018 Q84 and 2021 Q81 (a number chosen at random).",
    calc="12/100")
add(STP, "If the geometric mean of x, 9 and 27 is 9, then x = ?",
    ["3", "9", "1", "27"],
    "Why: the GM of three numbers is the cube root of their product. So x × 9 × 27 = 9³ = 729, and x = 729/243 = 3. "
    "Grew from: 2021 Q94 (GM of 4 and 16) and 2018 Q94.",
    calc="729/(9*27)")
add(STP, "If P(A) = 0.35, P(B) = 0.45 and P(A ∪ B) = 0.6, what is P(A ∩ B)?",
    ["0.2", "0.8", "0.25", "0.1"],
    "Why: P(A ∪ B) = P(A) + P(B) − P(A ∩ B). So 0.6 = 0.35 + 0.45 − P(A ∩ B), and P(A ∩ B) = 0.8 − 0.6 = 0.2. "
    "(0.8 is P(A) + P(B), which counts the overlap twice.) Grew from: 2021 Q91 (independent events with P(A ∪ B′)) and 2018 Q79, Q90 (probability basics). "
    "Here A and B are not independent: 0.35 × 0.45 = 0.1575, not 0.2.",
    calc="0.35+0.45-0.6")
add(STP, "What is the difference between the arithmetic mean and the geometric mean of 9 and 25?",
    ["2", "4", "1", "8"],
    "Why: AM = (9 + 25)/2 = 17. GM = √(9 × 25) = 15. Difference = 2. (The AM is never less than the GM.) "
    "Grew from: 2021 Q94 (GM of 4 and 16) and 2018 Q94.",
    calc="(9+25)/2-math.sqrt(9*25)")
add(STP, "A single letter is drawn at random from the word \"ASPIRATION\", the probability that it is a vowel is:",
    ["1/2", "1/3", "1/4", "0"],
    "Why: ASPIRATION has 10 letters. Vowels: A, I, A, I, O = 5. Probability = 5/10 = 1/2. "
    "Family: a vowel or consonant from a word (2018 Q89 PROBABILITY, 2021 Q89 ASPIRATION).",
    calc="5/10", src="2021 Q89")
add(STP, "What is the variance of the numbers 2, 4, 6, 8 and 10?",
    ["8", "6", "10", "4"],
    "Why: the mean is 6. Deviations: −4, −2, 0, 2, 4. Squares: 16, 4, 0, 4, 16, total 40. Variance = 40/5 = 8 (standard deviation √8 = 2√2). "
    "Shortcut: these are 2 × (1, 2, 3, 4, 5), and the variance of the first 5 natural numbers is (25 − 1)/12 = 2; multiplying by 2 multiplies the variance by 4: 8. "
    "Grew from: 2018 Q99 (variance of the first n natural numbers) and 2021 Q97.",
    calc="40/5")
add(STP, "A number x is chosen from {1, 2, 3, 4} and a number y from {1, 4, 9, 16}. What is the probability that xy < 16?",
    ["1/2", "3/8", "5/8", "7/16"],
    "Why: there are 4 × 4 = 16 pairs. x = 1: y = 1, 4, 9 (3 pairs). x = 2: y = 1, 4 (2). x = 3: y = 1, 4 (3 and 12; 2 pairs). x = 4: y = 1 (1). Total 8. Probability = 8/16 = 1/2. "
    "Grew from: 2021 Q85 (x from 1, 2, 3 and y from 1, 4, 9: P(xy < 9)). Count row by row.",
    calc="8/16")
add(STP, "What is the class mark of the class interval 10–25?",
    ["17.5", "15", "12.5", "7.5"],
    "Why: the class mark is the middle of the class: (lower limit + upper limit)/2 = (10 + 25)/2 = 17.5. (15 is the class width.) "
    "Grew from: 2015 Q93-94 (frequency and bar-graph basics). The class mark stands for the whole class when the mean is found.",
    calc="(10+25)/2")

if __name__ == "__main__":
    import collections
    print(len(Q), collections.Counter(q["s"] for q in Q))
