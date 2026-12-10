# Paper II Mock 02 (10 Dec 2026): the whole of Paper II in one sitting, Reasoning Q1-50 then Maths Q51-100, 90 minutes.
# User: "make a math and reasoning mock 100 questions 90 minutes".
# Plans: python3 .claude/skills/aso-mock/scripts/draw.py reasoning --n 50 --seed 660257
#        python3 .claude/skills/aso-mock/scripts/draw.py maths --n 50 --seed 464807
# Build: python3 .claude/skills/aso-mock/scripts/build.py src/tools/paper2_mock2_questions.py
# First option is right unless a is given (figure questions fix their order with a). Maths questions carry calc.
# The die and the net were solved by a brute-force folding script (see notes/page-log.md).
import sys, math
sys.path.insert(0, "/Users/v8/Desktop/ASO/src/tools")
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import reasoning_mock1_questions as m1   # figure helpers only (its own Q list is not used)
from reasoning_mock1_questions import (svg, tx, rect, line, poly, dot, ring, lab, move, rot, INK, BLUE,
                                        iso, ngon, four_options, series_fig)

RE_LABELS = ["Number series", "Direction sense", "Coding and decoding", "Number ranking", "Arithmetic reasoning",
             "Blood relations", "Analogy and classification", "Non-verbal series", "Mirror images", "Cubes and dice",
             "Grouping identical figures", "Embedded figures"]
MA_LABELS = ["Arithmetic", "Algebra", "Mensuration", "Statistics & Probability"]

META = dict(
    paper="reasoning",
    extra_labels=MA_LABELS,
    title="ASO Paper II Mock 02",
    hub_title="Paper II Mock 02 · Reasoning + Maths",
    masthead="Paper II · 02",
    heading="Paper II · Reasoning and Mathematics · Mock 02",
    tagline="100 questions in 90 minutes, drawn by probability<br>from the <b>2015, 2018, 2021 and 2025</b> papers.",
    key="aso-paper2-mock-2027-2",
    code="P202",
    out="reasoning/mocks/paper-ii-mock-2.html",
    minutes=90,
    seed=20261210,
    order="blocks",
    blocks=RE_LABELS + MA_LABELS,
    date="10 Dec 2026",
    draw="draw.py reasoning --n 50 --seed 660257; draw.py maths --n 50 --seed 464807",
    weights_note="Reasoning: 50 questions drawn from the 2018, 2021 and 2025 papers (2021 and 2025 at full weight, 2018 at half). "
                 "Maths: 50 questions drawn from the 2015, 2018, 2021 and 2025 papers (2015 and 2018 at half). Both follow the official syllabus.",
    intro=[
        "This is the whole of Paper II as you will sit it on exam day: fifty Reasoning questions (Q1 to Q50) and then fifty "
        "Mathematics questions (Q51 to Q100), one hundred marks in ninety minutes, with a quarter mark taken off for each wrong "
        "answer. The two halves were drawn separately by probability from the past papers, so each half looks like one real "
        "paper: the topic counts, the question families and the styles follow how often the examiner has used them.",
        "Fourteen Reasoning questions have figures, as in the real booklet: two figure series, two mirror and two water images, "
        "a die, a net, two grouping sets, a colouring figure, two counting figures and an embedded figure. Five questions are real "
        "past questions word for word (Reasoning 2021 Q37, 2025 Q32 and 2021 Q5; Maths 2025 Q54 and 2021 Q72), because Paper II "
        "repeats itself. Plan your time: about 40 minutes for Reasoning leaves 50 for Maths. Every answer shows the working and the shortcut.",
    ],
)

Q = []
def add(s, q, o, e, k="one", n=False, c=False, a=None, **x):
    d = dict(s=s, q=q, o=o, e=e, k=k, n=n, c=c, a=a); d.update(x); Q.append(d)

SE, DI, CO, RA, AR, BR, AN, NV, MI, CU, GR, EM = RE_LABELS
ARI, ALG, MEN, STP = MA_LABELS

# ================================================================ REASONING (50)
# ---- Number series (5)
add(SE, "Find the missing number in the series:\n23, 28, 38, 49, 62, 70, ?",
    ["77", "78", "80", "75"],
    "Why: each term is the term before it plus the sum of that term's digits. 23 + (2 + 3) = 28, 28 + (2 + 8) = 38, 38 + 11 = 49, "
    "49 + 13 = 62, 62 + 8 = 70, and 70 + (7 + 0) = 77. "
    "The gaps (5, 10, 11, 13, 8) jump about with no order, and that is the hint: when the gaps make no series, try the digits. "
    "Grew from: 2018 Q13-15 and 2025 Q15 (missing number, four times). This rule is new to our sets; add it to your list.")
add(SE, "If the English alphabet is written in reverse order (Z first, A last), which letter will be 7th to the right of the 15th letter from the left?",
    ["E", "S", "T", "D"],
    "Why: in the reversed alphabet the kth letter from the left is the letter at place 27 − k of the normal alphabet. "
    "15th from the left = place 12 = L. 7th to the right of it is the 22nd from the left = place 27 − 22 = 5 = E. "
    "(Forgetting to reverse gives the 22nd letter, V, which is not offered; counting 7 to the left instead gives the 8th letter of the reversed alphabet, S.) "
    "Grew from: 2018 Q6 (eighth to the right of the tenth to the left of the last but one). Write the reversed alphabet in fives: ZYXWV UTSRQ PONML KJIHG FEDCB A.")
add(SE, "Find the wrong term in the series:\n2, 5, 17, 65, 259, 1025",
    ["259", "65", "17", "1025"],
    "Why: each term is the one before it × 4 − 3. 2 × 4 − 3 = 5, 5 × 4 − 3 = 17, 17 × 4 − 3 = 65, 65 × 4 − 3 = 257, 257 × 4 − 3 = 1025. "
    "So 259 should be 257. Check: 259 × 4 − 3 = 1033, not 1025, so only 257 fits both sides. "
    "Grew from: 2021 Q32 and 2025 Q48-50 (find the wrong term, four times in two papers). When the ratio is about 4 but not exact, the rule is 'multiply, then add or take away'.")
add(SE, "Find the missing number in the series:\n4, 5, 8, 14, ?, 39, 60",
    ["24", "22", "26", "20"],
    "Why: the gaps are 1, 3, 6, 10, 15, 21: the triangular numbers (each gap grows by one more than the last: +2, +3, +4, +5, +6). "
    "So 14 + 10 = 24, and 24 + 15 = 39, 39 + 21 = 60 check it. "
    "Grew from: 2018 Q13 and 2025 Q15 (missing number). Method: write the gaps, then the gaps of the gaps (2, 3, 4, 5, 6).")
add(SE, "Find the wrong term in the series:\n3, 4, 8, 8, 13, 16, 18, 33, 23",
    ["33", "16", "13", "23"],
    "Why: two series are woven together. Odd places: 3, 8, 13, 18, 23 (+5 each). Even places: 4, 8, 16, 32 (×2 each). "
    "So 33 should be 32. "
    "Grew from: 2018 Q14 (two series mixed) and the wrong-term questions of 2021 Q32 and 2025 Q48-50. When the numbers go up and down, split odd and even places first.")

# ---- Direction sense (4)
add(DI, "Ramesh is facing East. He turns 225° anticlockwise and then 90° clockwise. In which direction is his back facing now?",
    ["South-East", "North-West", "South-West", "North-East"],
    "Why: count in degrees from North, clockwise. East = 90°. 225° anticlockwise: 90 − 225 = −135°, the same as 225° (South-West). "
    "90° clockwise: 225 + 90 = 315° (North-West). He faces North-West, so his back faces the opposite way: South-East. "
    "(North-West is the trap: it is the way he faces.) "
    "Grew from: 2021 Q37 = 2025 Q29 (turns by degrees, asked word for word twice). The twist to expect: his back, his left hand or his right hand.")
add(DI, "Sudha walks 10 km towards South. She turns right and walks 15 km, turns right again and walks 17 km, and then turns left and walks 9 km. How far is she from her starting point, and in which direction?",
    ["25 km North-West", "25 km North-East", "31 km North-West", "17 km South-West"],
    "Why: South 10, then right = West 15, then right = North 17, then left = West 9. North-South: −10 + 17 = 7 km North. East-West: 15 + 9 = 24 km West. "
    "Distance = √(24² + 7²) = √625 = 25 km, towards North-West. (31 km adds 24 and 7.) "
    "Grew from: 2025 Q17 (distance and direction from the start) and 2025 Q4, Q41. Know the triples 3-4-5, 5-12-13, 8-15-17, 7-24-25.")
add(DI, "A man is facing towards West and turns through 45° clock-wise, again 180° clock-wise and then turns through 270° anti clock-wise. In which direction is he facing now?",
    ["South-West", "West", "North-West", "North"],
    "Why: West + 45° clockwise = North-West. + 180° = South-East. 270° anticlockwise is the same as 90° clockwise: South-East + 90° = South-West. "
    "Net turn: 45 + 180 − 270 = −45°, so 45° anticlockwise from West = South-West. "
    "This exact question came in 2021 (Q37) and again in 2025 (Q29).",
    src="2021 Q37")
add(DI, "One morning after sunrise, Ravi and Mohan were standing face to face. Ravi's shadow fell exactly to Mohan's right. Which direction was Ravi facing?",
    ["North", "South", "East", "West"],
    "Why: in the morning the sun is in the East, so every shadow falls to the West. Ravi's shadow is to Mohan's right, so Mohan's right is West. "
    "A person whose right hand points West is facing South. Ravi faces Mohan, so Ravi faces North. "
    "(South is the trap: it is Mohan's direction.) "
    "Grew from: 2018 Q23 (after sunrise, the pole's shadow falls to Suresh's right). Rule: morning shadows go West, evening shadows go East.")

# ---- Coding and decoding (5)
add(CO, "In a certain code language, 'mo ka ti' means 'rain brings joy', 'ti ra lu' means 'joy of farmers' and 'ka ne ra' means 'rain of hope'. What is the code for 'farmers'?",
    ["lu", "ra", "ne", "mo"],
    "Why: compare two sentences at a time. 'joy' is in the first two sentences, and so is 'ti': joy = ti. 'of' is in the second and third: ra. "
    "So in 'ti ra lu' = 'joy of farmers', the code left over is lu = farmers. (rain = ka, brings = mo, hope = ne.) "
    "Grew from: 2021 Q15, 2025 Q18 and Q30 (coded sentences, every year). Find the common word and the common code of each pair.")
add(CO, "In a certain code, '246' means 'plant green trees', '415' means 'trees give shade' and '853' means 'shade for birds'. Which digit stands for 'give'?",
    ["1", "5", "4", "3"],
    "Why: 'trees' is in the first two sentences; the common digit is 4. 'shade' is in the last two; the common digit is 5. "
    "In '415' = 'trees give shade', 4 and 5 are used, so give = 1. "
    "Grew from: 2018 Q17 ('134' = good and tasty: the same digit frame) and 2021 Q15.")
add(CO, "In a certain code, GATE is written as 35 and WORD is written as 92. How is LAMP written in that code?",
    ["192", "180", "196", "168"],
    "Why: multiply the places of the first and the last letter. GATE: G = 7, E = 5, 7 × 5 = 35. WORD: W = 23, D = 4, 23 × 4 = 92. "
    "LAMP: L = 12, P = 16, 12 × 16 = 192. "
    "Grew from: 2021 Q17, Q34 and 2025 Q42, Q43 (letters to numbers, four times). Try in turn: the sum, the sum × letters, the first × last.")
add(CO, "If CANDLE is written as FMEOBD in a certain code, how is GARDEN written in that code?",
    ["OFESBH", "OFESHB", "HBSEFO", "OEFSBH"],
    "Why: two steps. Each letter moves one place forward (CANDLE → DBOEMF), then the whole word is written backwards (FMEOBD). "
    "GARDEN → HBSEFO → written backwards OFESBH. (HBSEFO is the trap of doing only the first step.) "
    "Grew from: 2021 Q21 (MOTHER → ONHURF) and 2025 Q2 (STRAIGHT → TSARGITH: halves reversed). Write the code under the word, letter by letter, before you look for a shift.")
add(CO, "In a certain code language:\n'pi lo ma' means 'sun is hot'\n'ma ku de' means 'hot tea cup'\n'ku zo pi' means 'cup is full'\n'de ra' means 'morning tea'\nWhat is the code for 'morning sun'?",
    ["ra lo", "de lo", "ra pi", "lo ma"],
    "Why: hot = ma (sentences 1 and 2), is = pi (1 and 3), cup = ku (2 and 3). Then sun = lo (left in sentence 1) and tea = de (left in sentence 2). "
    "Sentence 4: 'de ra' = 'morning tea', so morning = ra. 'morning sun' = ra lo. "
    "Grew from: 2025 Q18 (four coded sentences, code for 'lost drinks', two words at once).")

# ---- Ranking, order and dictionary order (6)
add(RA, "In a class test, Arun scored more than Bala but less than Chetan. Dinesh scored more than Ela but less than Bala. Firoz scored the highest marks. Who scored the third highest marks?",
    ["Arun", "Chetan", "Bala", "Dinesh"],
    "Why: Firoz is the highest. Chetan > Arun > Bala, and Bala > Dinesh > Ela. So from the top: Firoz, Chetan, Arun, Bala, Dinesh, Ela. The third highest is Arun. "
    "(Chetan is second; read 'third highest' carefully.) "
    "Grew from: 2025 Q19 (seven persons of different heights: who is the shortest). Write one chain, highest on the left, and fit each clue into it.")
add(RA, "In a row of 26 persons facing North, Person A is 13th from the right side. After shifting him third to the left from the existing position, what is his position from the left side now?",
    ["11", "10", "14", "12"],
    "Why: 13th from the right in a row of 26 = 26 − 13 + 1 = 14th from the left. Moving three places to the left: 14 − 3 = 11th from the left. "
    "(14 is the trap of stopping before the move.) "
    "This exact question came in 2025 (Q32). Rule: position from one end = total − position from the other end + 1.",
    src="2025 Q32")
add(RA, "In a row, Mina is 12th from the left end and Tara is 17th from the right end. When they interchange their positions, Mina becomes 21st from the left end. How many persons are there in the row?",
    ["37", "28", "38", "36"],
    "Why: after the swap Mina stands where Tara stood. So Tara's place was 21st from the left and 17th from the right. "
    "Total = 21 + 17 − 1 = 37. (28 = 12 + 17 − 1 uses Mina's old place: wrong.) "
    "Grew from: 2018 Q48 and 2025 Q31 (two people swap places). The swapped person's new place tells you the other person's old place.")
add(RA, "Arrange the following words in the order in which they would appear in a dictionary:\n1. Compute  2. Complete  3. Comprise  4. Compass  5. Compost",
    ["4, 2, 5, 3, 1", "4, 2, 3, 5, 1", "2, 4, 5, 3, 1", "4, 5, 2, 3, 1"],
    "Why: all begin with 'Comp', so compare the fifth letter: Compass (a), Complete (l), Compost (o), Comprise (r), Compute (u). "
    "Order: 4, 2, 5, 3, 1. "
    "Grew from: 2025 Q16 and Q26 (dictionary order) and 2021 Q42. When the start is the same, go to the first letter that differs.")
add(RA, "If the following words are arranged in dictionary order, which word will come fourth from the left?\nStation, Stature, Statement, Statistics, Statue",
    ["Statue", "Stature", "Statistics", "Station"],
    "Why: all begin with 'Stat'. Fifth letter: Statement (e), then the three 'Stati/Statu' words. Station and Statistics share 'Stati': "
    "then o comes before s, so Station, Statistics. Statue and Stature share 'Statu': then e comes before r, so Statue, Stature. "
    "Order: Statement, Station, Statistics, Statue, Stature. Fourth from the left = Statue. "
    "Grew from: 2021 Q42 and 2025 Q28 (the word fourth from the left or the right).")
add(RA, "In a telephone directory (surname first, then first name), which name will come fourth?\nMohanty Sujata, Mohapatra Ajit, Mohanty Pradeep, Mohanta Bijay, Mohapatra Abani",
    ["Mohapatra Abani", "Mohanty Sujata", "Mohapatra Ajit", "Mohanty Pradeep"],
    "Why: sort by surname first. Mohanta and Mohanty both begin 'Mohant', then a comes before y; both come before Mohapatra because 'Mohan' has n where 'Mohap' has p. "
    "Order: Mohanta Bijay, Mohanty Pradeep, Mohanty Sujata, Mohapatra Abani, Mohapatra Ajit. Fourth = Mohapatra Abani. "
    "Grew from: the dictionary-order family (2021 Q42, 2025 Q16, Q26, Q28). The syllabus line includes telephone-directory order: same surname, then compare first names.")

# ---- Arithmetic reasoning (5)
add(AR, "What day of the week was 26 January 1950?",
    ["Thursday", "Wednesday", "Friday", "Sunday"],
    "Why: count odd days. 1600 years: 0. 300 years: 1 (3 × 5 = 15, 15 mod 7 = 1). 49 years (1901-1949): 12 leap years and 37 ordinary = 12 × 2 + 37 = 61, 61 mod 7 = 5. "
    "26 days of January 1950: 26 mod 7 = 5. Total 0 + 1 + 5 + 5 = 11, 11 mod 7 = 4 = Thursday (0 = Sunday). "
    "Anchor: 15 August 1947 was a Friday; count forward to check. Grew from: 2021 Q12 (day of 31 January 2007).")
add(AR, "The average age of a family of five members is 28 years. When the grandmother joins them, the average age of the family becomes 33 years. What is the age of the grandmother?",
    ["58 years", "61 years", "53 years", "63 years"],
    "Why: total of five = 5 × 28 = 140. Total of six = 6 × 33 = 198. Grandmother = 198 − 140 = 58 years. "
    "Shortcut: she brings her own 33 plus 5 to each of the five old members: 33 + 5 × 5 = 58. "
    "Grew from: 2021 Q28 and 2025 Q33 (average ages). Work with totals, never with averages.")
add(AR, "2 October 2026 was a Friday. What day of the week will 2 October 2028 be?",
    ["Monday", "Sunday", "Tuesday", "Saturday"],
    "Why: from 2 October 2026 to 2 October 2027 there are 365 days (no 29 February in between): 1 odd day, so Saturday. "
    "From 2 October 2027 to 2 October 2028 the 29 February 2028 falls in between: 366 days, 2 odd days, so Monday. "
    "(Sunday is the trap of adding 1 for each year.) "
    "Grew from: 2021 Q12 and 2025 Q14 (calendars). Ask whether a 29 February lies between the two dates, not whether the year is a leap year.")
add(AR, "Six years ago, the ages of Kavya and Rina were in the ratio 5 : 3. Four years from now, the ratio of their ages will be 5 : 4. What is Rina's present age?",
    ["12 years", "16 years", "10 years", "15 years"],
    "Why: six years ago Kavya = 5x and Rina = 3x. Four years from now they will be 5x + 10 and 3x + 10. (5x + 10)/(3x + 10) = 5/4 gives "
    "20x + 40 = 15x + 50, so x = 2. Rina now = 3 × 2 + 6 = 12 years (Kavya 16). Check: in four years 20 : 16 = 5 : 4. "
    "Grew from: 2025 Q5 and Q47 (ratio now and later). The gap between the two dates is 10 years, so add 10 to each part.")
add(AR, "A man spends half of his money and Rs 10 more in each of three shops, one after another. He is left with Rs 15 at the end. How much money did he have at first?",
    ["Rs 260", "Rs 250", "Rs 240", "Rs 270"],
    "Why: work backwards: add Rs 10, then double. After shop 3: 15. Before shop 3: (15 + 10) × 2 = 50. Before shop 2: (50 + 10) × 2 = 120. "
    "Before shop 1: (120 + 10) × 2 = 260. Check: 260 − 140 = 120, 120 − 70 = 50, 50 − 35 = 15. "
    "Grew from: 2021 Q7 (the egg vendor who sells half and half an egg). The same 'work backwards' frame.")

# ---- Blood relations (3)
add(BR, "Pointing to an old man, Kamala said, \"His son is my son's paternal uncle (father's brother).\" How is the old man related to Kamala?",
    ["Father-in-law", "Father", "Uncle", "Grandfather"],
    "Why: the father of Kamala's son is Kamala's husband, so the son's paternal uncle is her husband's brother. The old man's son is her husband's brother, "
    "so the old man is her husband's father: her father-in-law. "
    "(Father would be right for a maternal uncle, Kamala's own brother: read which side the uncle is on.) "
    "Grew from: 2018 Q9 and Q12, 2021 Q16 ('pointing to a lady ...'). Check every possible branch, then use the extra clue to close one.")
add(BR, "Pointing to a girl, Nikhil said, \"She is the daughter of the only son of my paternal grandfather.\" How is the girl related to Nikhil?",
    ["Sister", "Cousin", "Niece", "Daughter"],
    "Why: Nikhil's paternal grandfather is his father's father. His only son is Nikhil's father. The daughter of Nikhil's father is Nikhil's sister. "
    "(Cousin would be right only if it said 'maternal grandfather': his only son is Nikhil's uncle.) "
    "Grew from: 2021 Q16 and 2018 Q12. Solve from the far end ('my paternal grandfather') towards the person.")
add(BR, "In a family of six members P, Q, R, S, T and U: R is the sister of S. U is the father of Q. T is the mother of S. P is the husband of R. Q is the brother of T. How is P related to T?",
    ["Son-in-law", "Son", "Brother", "Nephew"],
    "Why: T is the mother of S, and R is S's sister, so R is T's daughter. P is R's husband, so P is T's son-in-law. "
    "(The other clues place U as T's father, through T's brother Q: U is the grandfather of R and S.) "
    "Grew from: 2018 Q10 (six persons with two fathers and a mother) and 2021 Q18-20 (a family puzzle with three questions). Draw it: females in circles, males in squares, = for marriage.")

# ---- Analogy and classification (5)
add(AN, "Choose the odd one out:",
    ["KMP", "BDF", "HJL", "PRT"],
    "Why: BDF, HJL and PRT each skip one letter twice (+2, +2). KMP is +2, +3 (K, M, then N and O are skipped to P). "
    "Grew from: 2018 Q24, 2021 Q22, Q23 and 2025 Q40 (odd one out). Letter groups are the next angle: write the place numbers and the steps.")
add(AN, "Find the set of numbers that is related in the same way as (5, 3, 64).",
    ["(6, 4, 100)", "(7, 2, 63)", "(8, 1, 72)", "(6, 3, 45)"],
    "Why: (5 + 3)² = 8² = 64. Only (6, 4, 100) fits: (6 + 4)² = 100. The traps: 7 × 9 = 63 and 8 × 9 = 72 multiply instead of squaring the sum; 6² + 3² = 45 squares each number and adds. "
    "Grew from: 2021 Q10 = Q43 (24, 10, 392) and 2025 Q25 (18, 6, 216). Test +, −, ×, then squares and cubes of the sum or difference.")
add(AN, "Ammeter : Electric current :: Lactometer : ?",
    ["Purity of milk", "Air pressure", "Humidity", "Wind speed"],
    "Why: an ammeter measures electric current; a lactometer measures the density of milk, which shows how pure it is (water added to milk lowers it). "
    "Air pressure = barometer, humidity = hygrometer, wind speed = anemometer. "
    "Grew from: 2018 Q5 (Seismograph : Earthquake :: Tachometer : ?). Instrument and what it measures is a favourite pair; learn ten of them.")
add(AN, "4 : 63 :: 6 : ?",
    ["215", "217", "216", "210"],
    "Why: 4³ − 1 = 63, so 6³ − 1 = 216 − 1 = 215. (216 forgets the − 1; 217 adds it.) "
    "Grew from: 2018 Q40 (34 is related to 12 as 59 is related to ?) and the number sets of 2021 and 2025. Know cubes to 15: a number next to a cube is the hint.")
add(AN, "Frugal : Extravagant :: Candid : ?",
    ["Evasive", "Frank", "Honest", "Open"],
    "Why: frugal (careful with money) is the opposite of extravagant (wasteful). Candid means frank and open, so its opposite is evasive (avoiding a straight answer). "
    "Frank, honest and open are near-synonyms of candid: the trap. "
    "Grew from: 2021 Q29 (Nurture : Neglect :: Denigrate : ?, a pair of opposites).")

# ---- Non-verbal series (2), figures
def pin(cx, cy, deg):
    p = move([(0, 0), (0, -18)], cx, cy, deg)
    return line(p[0][0], p[0][1], p[1][0], p[1][1]) + ring(*move([(0, -22)], cx, cy, deg)[0], 4) + dot(cx, cy, 2.4)
def nva_cell(x, y, deg, n):
    b = rect(x, y, 70, 70) + pin(x + 35, y + 32, deg)
    start = x + 35 - (n - 1) * 4.5
    for i in range(n): b += line(start + i * 9, y + 59, start + i * 9, y + 66)
    return b
F34 = series_fig([(0, 1), (-45, 2), (-90, 3), (-135, 4), None],
                 [(-180, 4), (135, 5), (-180, 5), (-135, 5)], nva_cell)
add(NV, "Find the figure that comes next in the series.",
    ["1", "2", "3", "4"],
    "Why: two things change. The pin turns 45° anticlockwise each step (up, up-left, left, down-left), so next it points straight down. "
    "One short line is added at the bottom each step (1, 2, 3, 4), so next there are 5. Pin down with five lines = figure (3). "
    "(1) has only four lines, (2) turned the wrong way (clockwise), (4) did not turn. "
    "Grew from: the five non-verbal series of 2025 (Q7, Q20, Q34, Q35). Check the turn and the count separately.",
    k="fig", a=2, f=F34)

def nvb_cell(x, y, n, horiz):
    b = rect(x, y, 70, 70)
    gap = 70 / (n + 1)
    for i in range(1, n + 1):
        b += line(x + 10, y + i * gap, x + 60, y + i * gap) if horiz else line(x + i * gap, y + 10, x + i * gap, y + 60)
    return b
F35 = series_fig([(1, True), (2, False), (3, True), (4, False), None],
                 [(5, False), (5, True), (4, True), (6, True)], nvb_cell)
add(NV, "Which answer figure will continue the series of figures?",
    ["1", "2", "3", "4"],
    "Why: two things change. The number of lines grows by one each step (1, 2, 3, 4), so the fifth has 5 lines. "
    "The lines are flat, then standing, in turn (flat, standing, flat, standing), so the fifth are flat. Five flat lines = figure (2). "
    "(1) has the right count but standing lines, (3) has only 4, (4) has 6. "
    "Grew from: 2025 Q7, Q20, Q34, Q35 (figure series). Check the count and the direction separately.",
    k="fig", a=1, f=F35)

# ---- Mirror and water images (4)
def word_row(word, x0, y, mode, step=17, size=21):
    chars = list(word)
    if mode in ("mirror", "rot180", "rev", "revwater"): chars = chars[::-1]
    sx, sy = {"plain": (1, 1), "mirror": (-1, 1), "water": (1, -1), "rot180": (-1, -1), "rev": (1, 1),
              "flipeach": (-1, 1), "revwater": (1, -1)}[mode]
    out = ""
    for i, ch in enumerate(chars):
        x = x0 + i * step
        out += ('<text x="0" y="0" font-size="%d" text-anchor="middle" dominant-baseline="central" fill="%s" stroke="none" '
                'transform="translate(%g %g) scale(%d %d)">%s</text>' % (size, INK, x, y, sx, sy, ch))
    return out
def text_fig(word, opts, water=False):
    w = len(word) * 17
    b = lab(30, 40, "(X)") + word_row(word, 70, 40, "plain")
    if water:
        b += line(55, 66, 70 + w, 66, True, BLUE) + tx(78 + w, 66, "W", 11, "start", BLUE)
    else:
        b += line(70 + w, 14, 70 + w, 66, True, BLUE) + tx(80 + w, 40, "M", 11, "start", BLUE)
    b += line(10, 88, 510, 88, True)
    pos = [(40, 122), (290, 122), (40, 186), (290, 186)]
    for i, m in enumerate(opts):
        x, y = pos[i]
        b += lab(x - 12, y, "(%d)" % (i + 1)) + word_row(word, x + 22, y, m)
    return svg(520, 215, b)
F36 = text_fig("PARADIP84", ["mirror", "water", "rot180", "revwater"], water=True)
add(MI, "Choose the correct water image of the word (X). (The line W is the water surface.)",
    ["1", "2", "3", "4"],
    "Why: a water image turns every character upside down and keeps the order from left to right. Figure (2) does exactly that. "
    "(1) is the mirror image (order reversed, letters flipped sideways), (3) is the word turned half round (order reversed and upside down), "
    "(4) reverses the order as well, which water never does. "
    "Grew from: 2018 Q44, 2021 Q46 and 2025 Q36 (mirror images of words); the water image of a word is the next angle in the family. Judge by P, A, R and 4: D, I and 8 look the same upside down.",
    k="fig", a=1, f=F36)

def kite(cx, cy, fx=1, fy=1, deg=0):
    p = move([(-18, -22), (18, -22), (18, 2), (-4, 2)], cx, cy, deg, fx, fy)
    t = move([(-22, 10), (-8, 10), (-15, 22)], cx, cy, deg, fx, fy)
    d = move([(10, 15)], cx, cy, deg, fx, fy)[0]
    c = move([(-8, -11)], cx, cy, deg, fx, fy)[0]
    return poly(p, False) + poly(t) + dot(d[0], d[1]) + ring(c[0], c[1], 4.5)
b = lab(150, 55, "(X)") + rect(190, 15, 80, 80) + kite(230, 55) + line(290, 10, 290, 100, True, BLUE) + tx(300, 55, "M", 11, "start", BLUE)
b += line(10, 115, 510, 115, True)
b += four_options(135, [lambda x, y: kite(x, y, 1, 1, 180), lambda x, y: kite(x, y, 1, -1),
                        lambda x, y: kite(x, y, 1, 1, 90), lambda x, y: kite(x, y, -1, 1)])
F37 = svg(520, 240, b)
add(MI, "Choose the correct mirror image of the figure (X) when the mirror is placed on its right side (line M).",
    ["1", "2", "3", "4"],
    "Why: a mirror on the right swaps left and right and keeps top and bottom. In (X) the hook's long arm is at the top with its open end on the left side "
    "and the small triangle is at the bottom left. In the mirror image the arm stays at the top, the triangle moves to the bottom right, and the circle moves from the left half to the right half: figure (4). "
    "(1) is the figure turned 180°, (2) is the water image (top and bottom swapped), (3) is turned 90°. "
    "Grew from: 2021 Q48 and 2025 Q8, Q39 (mirror image of a figure, three times). Check one part at a time: what stays on top, what changes side.",
    k="fig", a=3, f=F37)

def stand(cx, cy, fx=1, fy=1, deg=0):
    p = move([(-18, 24), (-18, -24), (14, -24)], cx, cy, deg, fx, fy)
    q = move([(-18, 0), (16, 0)], cx, cy, deg, fx, fy)
    c = move([(8, -12)], cx, cy, deg, fx, fy)[0]
    d = move([(6, 14)], cx, cy, deg, fx, fy)[0]
    return poly(p, False) + line(q[0][0], q[0][1], q[1][0], q[1][1]) + ring(c[0], c[1], 5) + dot(d[0], d[1])
b = lab(150, 50, "(X)") + rect(190, 12, 80, 76) + stand(230, 50) + line(175, 100, 285, 100, True, BLUE) + tx(295, 100, "W", 11, "start", BLUE)
b += line(10, 118, 510, 118, True)
b += four_options(135, [lambda x, y: stand(x, y, 1, -1), lambda x, y: stand(x, y, -1, 1),
                        lambda x, y: stand(x, y, 1, 1, 180), lambda x, y: stand(x, y, 1, 1, 270)])
F38 = svg(520, 240, b)
add(MI, "Which answer figure is the water image of the figure (X)? (The line W is the water surface.)",
    ["1", "2", "3", "4"],
    "Why: a water image swaps top and bottom and keeps left and right. In (X) the upright is on the left, the top arm and the circle are above the middle bar, the dot below it. "
    "In the water image the upright stays on the left, the arm and the circle go to the bottom, and the dot goes to the top: figure (1). "
    "(2) is the mirror image (upright moved to the right), (3) is turned 180° (upright on the right too), (4) is turned 270°. "
    "Grew from: 2021 Q47 (water image of a figure) and the mirror-figure family (2021 Q48, 2025 Q8, Q39). Turned 180° is the usual trap: it swaps both ways.",
    k="fig", a=0, f=F38)

F39 = text_fig("TALCHER38", ["flipeach", "rev", "mirror", "water"])
add(MI, "Choose the correct mirror image of the word (X) when the mirror is placed on its right side (line M).",
    ["1", "2", "3", "4"],
    "Why: a mirror on the right reverses the order (the last character, 8, comes first, next to the mirror) and flips every character sideways. "
    "Figure (3) does both. (1) flips each letter but keeps the order, (2) reverses the order but does not flip the letters, (4) is the water image. "
    "Grew from: 2021 Q46 = 2018 Q42 (TARAIN1014A, asked twice) and 2025 Q36 (EFFECTIVE). T, A, H and 8 look the same in a mirror: judge by L, C, E, R and 3.",
    k="fig", a=2, f=F39)

# ---- Cubes, dice, nets (5)
add(CU, "One hundred and twenty five cubes of the same size are arranged in the form of a cube on a table. Then a column of five cubes is removed from each of the four corners. "
        "All the exposed faces of the rest of the solid (except the face touching the table) are coloured red. How many cubes have only one red face?",
    ["25", "40", "20", "15"],
    "Why: 105 cubes are left (125 − 4 × 5). Top layer: the middle 3 × 3 block has only its top face red: 9 cubes. "
    "Each of the four lower layers: on each side only the middle cube has one red face (the two beside it also touch the empty corner column, so they have two): 4 per layer, 4 × 4 = 16. "
    "Total 9 + 16 = 25. "
    "This exact question came in 2021 (Q5, with Q3 and Q4 on the same solid: 105 cubes left, 36 with no colour).",
    src="2021 Q5")

F41 = svg(440, 145, iso(120, 70, 42, "1", "3", "4") + lab(120, 132, "(i)") + iso(320, 70, 42, "4", "5", "1") + lab(320, 132, "(ii)"))
add(CU, "Two different positions of the same die are shown. If the face showing 3 is at the bottom, which number is on the top?",
    ["2", "5", "6", "4"],
    "Why: the number on top is the one opposite 3. In both pictures 1 and 4 are next to each other, so the edge where 1 meets 4 is seen twice. "
    "The third face at that edge's corner is 3 in picture (i) and 5 in picture (ii): they sit at the two ends of the same edge, so 3 and 5 are opposite. "
    "With 3 at the bottom, 5 is on top. (4 and 1 touch 3, so they cannot be opposite it; 2 and 6 cannot be placed from these pictures.) "
    "Grew from: 2025 Q9 and Q37 (number on top when a number is at the bottom) and 2021 Q40. Checked by trying every numbering of the die.",
    k="fig", a=1, f=F41)
add(CU, "A cube is painted red on two opposite faces, blue on two other opposite faces and green on the remaining two faces. It is then cut into 64 equal small cubes. "
        "How many small cubes have only red and green on them, and no blue?",
    ["8", "16", "12", "4"],
    "Why: 64 = 4 × 4 × 4. A small cube with exactly red and green sits on an edge where a red face meets a green face, but not at a corner (corners touch blue as well). "
    "Red and green meet along 4 edges, and each edge has 4 − 2 = 2 middle cubes: 4 × 2 = 8. (16 counts the corners as well.) "
    "Grew from: 2018 Q37 (cube painted in three colours, cut into 216) and 2025 Q21, Q45. Edges where two named colours meet: 4; middle cubes per edge: n − 2.")

NET = {(0, 0): "1", (1, 0): "2", (1, 1): "3", (2, 1): "4", (2, 2): "5", (3, 2): "6"}
def net_fig():
    s = 30; x0, y0 = 20, 12
    b = lab(10, 6, "(X)")
    for (c, r), t in NET.items():
        b += rect(x0 + c * s, y0 + r * s, s, s) + tx(x0 + c * s + s / 2, y0 + r * s + s / 2, t, 14)
    b += line(160, 8, 160, 112, True)
    for i, (t, l, r) in enumerate([("1", "2", "4"), ("1", "6", "2"), ("3", "2", "1"), ("3", "6", "5")]):
        cx = 215 + i * 85
        b += iso(cx, 58, 32, t, l, r) + lab(cx, 108, "(%d)" % (i + 1))
    return svg(540, 120, b)
add(CU, "The sheet (X) is folded to form a cube, with the numbers on the outside. Which of the cubes (1), (2), (3) and (4) can be formed?",
    ["1", "2", "3", "4"],
    "Why: in this 'staircase' net, faces two apart along a straight run are opposite: 1 is opposite 4, 2 is opposite 5, 3 is opposite 6. "
    "So (1) is out (1 and 4 cannot touch) and (4) is out (3 and 6 cannot touch). (2) and (3) both show three faces that do touch, so check the order round the corner: "
    "fold 2 and 3 up from the sheet and 1, 2, 3 meet at one corner; going round it from 3 you meet 2 and then 1, which is how (3) shows them (3 on top, 2 on the left, 1 on the right). "
    "(2) shows 1, 6, 2 the wrong way round (its mirror image). Answer (3). (Checked by folding the net in a 3-D script.) "
    "Grew from: 2018 Q30 and 2021 Q9 (which boxes can be formed from the sheet, asked twice in the same words). First strike out options with opposite faces together; then check the order round one corner.",
    k="fig", a=2, f=net_fig())
add(CU, "A cube is painted on all its faces and then cut into small cubes of equal size. If 96 small cubes have exactly one face painted, how many small cubes have no face painted?",
    ["64", "216", "125", "27"],
    "Why: cubes with exactly one painted face = 6(n − 2)², where n cubes lie along each edge. 6(n − 2)² = 96 gives (n − 2)² = 16, n = 6. "
    "Cubes with no paint = (n − 2)³ = 4³ = 64. (216 is the total, 6³.) "
    "Grew from: 2025 Q21 and Q45 (painted cube cut into small cubes) and 2021 Q4. The reverse question (from a count back to n) is the next angle. "
    "Remember: 3 faces 8, 2 faces 12(n − 2), 1 face 6(n − 2)², none (n − 2)³.")

# ---- Grouping and counting figures (5)
def nine_fig(draws):
    b = ""
    for i, fn in enumerate(draws):
        x = 15 + i * 56
        b += fn(x + 26, 46) + lab(x + 26, 90, str(i + 1))
    return svg(520, 104, b)
def arc_path(d): return '<path d="%s"/>' % d
G45 = [
    lambda x, y: ring(x, y, 20) + line(x - 16, y - 12, x + 16, y - 12),                                        # 1 circle + chord: 2
    lambda x, y: poly([(x - 17, y - 17), (x + 17, y - 17), (x + 17, y + 17), (x - 17, y + 17)]),              # 2 square: 1
    lambda x, y: poly([(x - 20, y + 17), (x + 20, y + 17), (x, y - 20)]) + line(x, y - 20, x - 7, y + 17) + line(x, y - 20, x + 7, y + 17),  # 3 triangle + 2 lines: 3
    lambda x, y: ngon(x, y, 20, 5),                                                                           # 4 pentagon: 1
    lambda x, y: poly([(x - 22, y - 13), (x + 22, y - 13), (x + 22, y + 13), (x - 22, y + 13)]) + line(x - 6, y - 13, x - 6, y + 13),  # 5 rectangle + 1 line: 2
    lambda x, y: ring(x, y, 20) + line(x - 18, y - 8, x + 18, y - 8) + line(x - 18, y + 8, x + 18, y + 8),    # 6 circle + 2 chords: 3
    lambda x, y: ngon(x, y, 20, 6, 0) + line(x - 20, y, x + 20, y),                                           # 7 hexagon + diagonal: 2
    lambda x, y: poly([(x - 19, y - 16), (x + 19, y - 16), (x, y + 18)]),                                     # 8 triangle: 1
    lambda x, y: poly([(x - 17, y - 17), (x + 17, y - 17), (x + 17, y + 17), (x - 17, y + 17)]) + line(x - 6, y - 17, x - 6, y + 17) + line(x + 6, y - 17, x + 6, y + 17),  # 9 square + 2 lines: 3
]
add(GR, "Group the nine figures into three classes on the basis of identical properties.",
    ["1, 6, 7; 2, 4, 8; 3, 5, 9", "2, 4, 5; 1, 7, 8; 3, 6, 9", "1, 5, 9; 2, 4, 8; 3, 6, 7", "1, 5, 7; 2, 4, 8; 3, 6, 9"],
    "Why: count the closed parts (regions) inside each figure. One part (a plain outline): 2, 4, 8. Two parts (one line across): 1, 5, 7. "
    "Three parts (two lines across): 3, 6, 9. Answer: 1, 5, 7; 2, 4, 8; 3, 6, 9. The outlines (circles, squares, triangles) do not split into threes, so they are not the rule. "
    "Grew from: 2025 Q11, Q22, Q23, Q46 (group nine figures, four times in 2025). Try in turn: sides, lines inside, regions, curved or straight, open or closed.",
    k="fig", a=3, f=nine_fig(G45))

b = ring(75, 70, 48) + ring(125, 70, 48) + ring(100, 112, 48)
F46 = svg(200, 172, b)
add(GR, "Three circles overlap as shown. What is the minimum number of colours needed to colour the parts inside the circles so that no two parts sharing a boundary line have the same colour?",
    ["2", "3", "4", "7"],
    "Why: there are 7 parts: three parts in one circle only, three in exactly two circles, and the middle part in all three. "
    "A part in one circle touches only parts in two circles; a part in two circles touches parts in one circle and the middle; the middle touches only parts in two circles. "
    "So colour 'one circle' and 'three circles' parts red and 'two circles' parts blue: no two neighbours match. 2 colours. "
    "(Parts that meet only at a point, where two circles cross, do not count. Any figure made only of whole circles needs just 2 colours.) "
    "Grew from: 2021 Q27 (minimum colours for a figure of rings and lines).",
    k="fig", a=0, f=F46)

def arrow_up(x, y, deg):
    return poly(move([(-5, 20), (-5, -4), (-14, -4), (0, -20), (14, -4), (5, -4), (5, 20)], x, y, deg))
def tri_up(x, y, deg): return poly(move([(-18, 15), (18, 15), (0, -18)], x, y, deg))
def chev_up(x, y, deg): return poly(move([(-18, 10), (0, -10), (18, 10)], x, y, deg), False) + poly(move([(-18, 20), (0, 0), (18, 20)], x, y, deg), False)
def house_up(x, y, deg): return poly(move([(-14, 18), (14, 18), (14, -2), (0, -18), (-14, -2)], x, y, deg))
UP, LEFT, DOWN = 0, -90, 180
G47 = [lambda x, y: arrow_up(x, y, UP), lambda x, y: tri_up(x, y, LEFT), lambda x, y: chev_up(x, y, DOWN),
       lambda x, y: arrow_up(x, y, LEFT), lambda x, y: tri_up(x, y, DOWN), lambda x, y: house_up(x, y, UP),
       lambda x, y: house_up(x, y, DOWN), lambda x, y: tri_up(x, y, UP), lambda x, y: chev_up(x, y, LEFT)]
add(GR, "Divide the nine figures into three groups of three, each group sharing one common property.",
    ["1, 4, 6; 2, 5, 8; 3, 7, 9", "1, 6, 8; 2, 4, 9; 3, 5, 7", "1, 6, 9; 2, 4, 8; 3, 5, 7", "1, 3, 8; 2, 4, 9; 5, 6, 7"],
    "Why: look at the way each figure points. Pointing up: 1, 6, 8. Pointing left: 2, 4, 9. Pointing down: 3, 5, 7. "
    "Answer: 1, 6, 8; 2, 4, 9; 3, 5, 7. The shapes (two arrows, three triangles, two chevrons, two house shapes) do not split into threes, so the shape is the trap. "
    "Grew from: 2025 Q11, Q22, Q23, Q46 (grouping figures). When the outlines do not group, look at direction, marks or lines inside.",
    k="fig", a=1, f=nine_fig(G47))

b = poly([(100, 12), (20, 152), (180, 152)]) + line(100, 12, 100, 152) + line(20, 152, 140, 82) + line(180, 152, 60, 82)
F48 = svg(200, 165, b)
add(GR, "How many triangles are there in the figure? (A triangle with its three medians: each line joins a corner to the middle of the opposite side.)",
    ["12", "16", "18", "6"],
    "Why: call the corners A, B, C, the middles of the sides D, E, F and the centre G. Count by size. "
    "One small part: the medians cut the triangle into 6 small triangles. Two small parts: AGB, BGC, CGA (a side of the big triangle with the centre), 3. "
    "Three small parts: each median cuts the whole triangle into two halves, 3 × 2 = 6. The whole triangle: 1. Total 6 + 3 + 6 + 1 = 16. "
    "(A computer count of every three-corner figure gives 16 as well.) "
    "Grew from: 2021 Q8 (number of triangles). Count by size, and write the corners of each triangle you find.",
    k="fig", a=1, f=F48)

b = rect(20, 15, 160, 80) + line(60, 15, 60, 95) + line(100, 15, 100, 95) + line(140, 15, 140, 95) + line(20, 55, 100, 55)
F49 = svg(200, 110, b)
add(GR, "How many rectangles (squares included) are there in the figure?",
    ["14", "10", "16", "18"],
    "Why: first ignore the short flat line. The strip has 5 standing lines, and any two of them make a rectangle of full height: 5 × 4 ÷ 2 = 10. "
    "Now the short flat line covers only the left half, where 3 standing lines meet it: any two of them make a rectangle above it and one below it: "
    "3 pairs × 2 = 6. Total 10 + 6 = 16 (7 of them are squares). "
    "(10 forgets the short line; 14 counts only one side of it.) "
    "Grew from: 2021 Q49 (rectangles in a diagram) and 2021 Q8, Q26, Q39 (counting figures). Rule: rectangles = (pairs of standing lines) × (pairs of flat lines), part by part.",
    k="fig", a=2, f=F49)

# ---- Embedded figures (1)
def sq_with(x, y, lines):
    b = rect(x, y, 80, 80)
    for (x1, y1, x2, y2) in lines: b += line(x + x1, y + y1, x + x2, y + y2)
    return b
b = lab(150, 48, "(X)") + poly([(190, 75), (230, 75), (210, 35)]) + line(210, 35, 210, 75)
b += line(10, 100, 510, 100, True)
emb = [[(0, 40, 80, 40), (40, 0, 40, 40), (20, 80, 40, 40), (40, 40, 60, 80)],
       [(0, 40, 80, 40), (40, 0, 40, 80), (20, 0, 40, 40), (40, 40, 60, 0)],
       [(0, 40, 80, 40), (40, 0, 40, 80), (0, 80, 40, 40), (40, 40, 80, 80)],
       [(0, 40, 80, 40), (40, 0, 40, 80), (20, 80, 40, 40), (40, 40, 60, 80)]]
for i, ls in enumerate(emb):
    x = 25 + i * 125
    b += sq_with(x, 118, ls) + lab(x + 40, 214, "(%d)" % (i + 1))
F50 = svg(520, 228, b)
add(EM, "Which answer figure contains the figure (X) as its part (same size, same way up)?",
    ["1", "2", "3", "4"],
    "Why: (X) is a triangle standing on its base, with a line from the top point straight down to the middle of the base. "
    "In (4) the triangle stands on the bottom edge of the square and the vertical line runs from its top point down to the base: (X) fits exactly. "
    "(1) has the triangle but the vertical line stops at the top point (no line inside the triangle). (2) has the triangle upside down. "
    "(3) has a wider, flatter triangle (base 80, not 40). "
    "Grew from: 2025 Q12 and Q13 (which figure contains (X)). Find the most special part of (X) first (here, the line inside), then check size and turn.",
    k="fig", a=3, f=F50)

# ================================================================ MATHS (50)
# ---- Arithmetic (24)
add(ARI, "A man travels 61 km in 9 hours, partly on foot at 4 km/h and partly on bicycle at 9 km/h. How far did he travel on foot?",
    ["16 km", "14 km", "17 km", "15 km"],
    "Why: let x km be on foot. x/4 + (61 − x)/9 = 9. Multiply by 36: 9x + 4(61 − x) = 324, so 5x = 80 and x = 16 km. "
    "Check: 16/4 = 4 h on foot, 45/9 = 5 h on the bicycle, 9 h in all. "
    "Grew from: 2018 Q62, 2021 Q62 and 2025 Q54, Q64 (speed, time and distance). Testing the options is quick: only 16 gives whole hours.",
    calc="80/5")
add(ARI, "Pipes A and B can fill a tank in 12 hours and 15 hours. Both are opened together, but because of a leak the tank takes 10 hours to fill. In how many hours can the leak alone empty the full tank?",
    ["20", "60", "30", "15"],
    "Why: A and B fill 1/12 + 1/15 = 9/60 = 3/20 an hour. With the leak only 1/10 = 2/20 fills. The leak empties 3/20 − 2/20 = 1/20 an hour: 20 hours. "
    "(60 uses only one pipe.) "
    "Grew from: 2025 Q74, Q91, Q97 (pipes and cisterns, three times in 2025). Take 60 units of tank: A 5, B 4, together 9, with the leak 6, so the leak takes 3 an hour: 60 ÷ 3 = 20.",
    calc="1/(1/12+1/15-1/10)")
add(ARI, "What is the angle between the hour hand and the minute hand of a clock at 5:36?",
    ["48°", "42°", "54°", "30°"],
    "Why: angle = |30H − 5.5M| = |30 × 5 − 5.5 × 36| = |150 − 198| = 48°. "
    "(The hour hand is not on the 5: in 36 minutes it has moved 18° past it.) "
    "Grew from: 2025 Q55 and Q69 (clocks). Formula: 30 × hours − 5.5 × minutes, take the positive value; if above 180, take 360 minus it.",
    calc="5.5*36-30*5")
add(ARI, "Simplify: (856 × 856 − 144 × 144) ÷ 712",
    ["1000", "712", "856", "1144"],
    "Why: a² − b² = (a + b)(a − b). (856 + 144)(856 − 144) ÷ 712 = 1000 × 712 ÷ 712 = 1000. "
    "Grew from: 2015, 2018 and 2021 Q55 (simplification by identities). Look for a² − b² or (a + b)² − (a − b)² before multiplying.",
    calc="(856*856-144*144)/712")
add(ARI, "A, B and C together can finish a piece of work in 6 days. A alone can finish it in 12 days and B alone in 18 days. In how many days can C alone finish it?",
    ["36", "24", "30", "18"],
    "Why: C's one-day work = 1/6 − 1/12 − 1/18 = (6 − 3 − 2)/36 = 1/36. So C alone takes 36 days. "
    "Grew from: 2025 Q53, Q73, Q77, Q83 (time and work, four times in 2025). Take the LCM as the work: 36 units; all three do 6 a day, A 3, B 2, so C 1: 36 days.",
    calc="1/(1/6-1/12-1/18)")
add(ARI, "What is the fourth proportional to 0.12, 0.21 and 8?",
    ["14", "12", "16", "10.5"],
    "Why: the fourth proportional x satisfies 0.12 : 0.21 = 8 : x, so x = 0.21 × 8 ÷ 0.12 = 1.68 ÷ 0.12 = 14. "
    "(Clear the decimals first: 12 : 21 = 4 : 7, and 4 : 7 = 8 : 14.) "
    "Grew from: 2018 Q68, 2021 Q68 and 2025 Q92 (ratio and proportion). Know the three: mean = √(ab), third = b²/a, fourth (of a, b, c) = bc/a.",
    calc="0.21*8/0.12")
add(ARI, "Rita read 3/8 of a book on the first day and 4/5 of the remaining pages on the second day. If 30 pages are still left, how many pages does the book have?",
    ["240", "200", "320", "160"],
    "Why: after day 1, 5/8 is left. Day 2 she reads 4/5 of 5/8 = 1/2 of the book. Left: 5/8 − 1/2 = 1/8 of the book = 30 pages, so the book has 240 pages. "
    "Grew from: 2025 Q51 and Q87 (fractions in word problems). The second fraction is always of what is left: left = (1 − 3/8)(1 − 4/5) = 5/8 × 1/5 = 1/8.",
    calc="30/((1-3/8)*(1-4/5))")
add(ARI, "A farmer has 20 hens, 12 goats, some camels and 6 keepers to look after them. If the total number of feet is 98 more than the number of heads, how many camels are there?",
    ["12", "10", "14", "9"],
    "Why: let there be c camels. Heads = 20 + 12 + c + 6 = 38 + c. Feet = 20 × 2 + 12 × 4 + 4c + 6 × 2 = 100 + 4c. "
    "Feet − heads = 62 + 3c = 98, so c = 12. "
    "Shortcut: each animal or person adds (feet − 1): hens 1, goats 3, camels 3, keepers 1: 20 + 36 + 6 = 62, and 98 − 62 = 36 = 3 × 12. "
    "Grew from: 2025 Q75 (hens, goats, camels and keepers: feet exceed heads), the same frame with new numbers.",
    calc="(98-62)/3")
add(ARI, "At what time between 4 and 5 o'clock will the hands of a clock be together?",
    ["21 9/11 minutes past 4", "20 minutes past 4", "21 7/11 minutes past 4", "22 2/11 minutes past 4"],
    "Why: at 4:00 the minute hand is 20 minute-spaces behind the hour hand. It gains 55 minute-spaces in 60 minutes, so it catches up in 20 × 60/55 = 240/11 = 21 9/11 minutes. "
    "So the hands are together at 21 9/11 minutes past 4. "
    "Grew from: 2025 Q55 and Q69 (clocks). Formula: between H and H + 1 the hands meet at 60H/11 minutes past H (5H × 12/11).",
    calc="240//11")
add(ARI, "In a 100 m race, A can give B a start of 10 m and C a start of 28 m. In the same race, how many metres of start can B give C?",
    ["20 m", "18 m", "22 m", "19 m"],
    "Why: when A runs 100 m, B runs 90 m and C runs 72 m. So B : C = 90 : 72 = 5 : 4. When B runs 100 m, C runs 80 m. B can give C 20 m. "
    "(18 m = 28 − 10 is the trap of subtracting the starts.) "
    "Grew from: 2025 Q60 and Q65 (races). Starts do not subtract: change them into a ratio of speeds first.",
    calc="100-100*72/90")
add(ARI, "Pipe A can fill a tank in 9 hours and pipe B can empty the full tank in 18 hours. Both are opened together on an empty tank, and after 6 hours pipe B is closed. In how many more hours will A fill the tank?",
    ["6", "4", "8", "3"],
    "Why: together they fill 1/9 − 1/18 = 1/18 an hour. In 6 hours: 6/18 = 1/3 of the tank. The rest, 2/3, A fills alone: 2/3 × 9 = 6 hours. "
    "Grew from: 2025 Q97 (close one pipe after some time) and Q74, Q91. An emptying pipe takes away; use 18 units of tank (A +2, B −1).",
    calc="(1-6*(1/9-1/18))*9")
add(ARI, "A clock gains 3 minutes every hour. It is set right at 6 a.m. When the clock shows 1 p.m. the same day, how many minutes has it gained?",
    ["20", "21", "18", "23"],
    "Why: in 60 true minutes the clock shows 63. From 6 a.m. to 1 p.m. it shows 7 hours = 420 minutes, so the true time passed is 420 × 60/63 = 400 minutes. "
    "Gain = 420 − 400 = 20 minutes (the true time is 12:40 p.m.). "
    "(21 = 7 × 3 is the trap: the clock ran for less than 7 true hours.) "
    "Grew from: 2025 Q55 (a clock that loses 16 minutes a day: the true time). Always convert the clock's time to true time by the ratio.",
    calc="420-420*60/63")
add(ARI, "Sita crosses a 900 m long bridge in 9 minutes and Gita crosses it in 10 minutes. By how many km/h is Sita's speed more than Gita's?",
    ["0.6 km/h", "1 km/h", "0.9 km/h", "6 km/h"],
    "Why: Sita: 900 m in 9 min = 100 m/min = 6 km/h. Gita: 900 m in 10 min = 90 m/min = 5.4 km/h. Difference 0.6 km/h. "
    "(m/min × 60/1000 = km/h. 6 km/h is Sita's own speed.) "
    "Grew from: 2025 Q54 and Q64 and 2021 Q62 (speed). Crossing a street or bridge in minutes is the next angle in the family.",
    calc="0.9/(9/60)-0.9/(10/60)")
add(ARI, "The speeds of A and B are in the ratio 4 : 5. A takes 15 minutes more than B to cover a distance. How long does B take?",
    ["1 hour", "1 hour 15 minutes", "45 minutes", "1 hour 30 minutes"],
    "Why: for the same distance, time is in the inverse ratio of speed: A : B = 5 : 4. The difference, 1 part, is 15 minutes. B takes 4 × 15 = 60 minutes = 1 hour (A takes 1 hour 15 minutes). "
    "Grew from: 2018 Q62, 2021 Q62 and 2025 Q64 (speed and time). Turn the speed ratio upside down to get the time ratio.",
    calc="4*15/60")
add(ARI, "What is the value of √1.5625 − √0.5625?",
    ["0.5", "1", "0.25", "0.75"],
    "Why: √1.5625 = 1.25 (because 125² = 15625, and four decimal places become two). √0.5625 = 0.75 (75² = 5625). 1.25 − 0.75 = 0.5. "
    "(1 = √1 is the trap of subtracting first: √(1.5625 − 0.5625) = √1 = 1, but roots cannot be subtracted inside.) "
    "Grew from: 2025 Q99 (square roots). Learn 25² = 625, 75² = 5625, 125² = 15625: they hide in decimals.",
    calc="math.sqrt(1.5625)-math.sqrt(0.5625)")
add(ARI, "A train 330 m long passes a man walking at 6 km/h towards it (in the opposite direction) in 18 seconds. What is the speed of the train?",
    ["60 km/h", "66 km/h", "72 km/h", "54 km/h"],
    "Why: relative speed = 330/18 m/s = 55/3 m/s = 55/3 × 18/5 = 66 km/h. The man walks towards the train, so the speeds add: train = 66 − 6 = 60 km/h. "
    "(66 km/h forgets to take away the man's speed; 72 adds it.) "
    "Grew from: 2025 Q59 and Q82 (trains). Towards each other: add the speeds; same direction: subtract.",
    calc="330/18*18/5-6")
add(ARI, "Express 0.3̄ + 0.4̄5̄ (0.333... + 0.454545...) as a fraction.",
    ["26/33", "79/99", "8/11", "39/50"],
    "Why: 0.3̄ = 3/9 = 1/3 = 33/99. 0.4̄5̄ = 45/99. Sum = 78/99 = 26/33. "
    "(79/99 adds the digits wrongly; 39/50 = 0.78 treats them as ending decimals.) "
    "Grew from: 2018 Q54, Q56 and 2021 Q54, Q56 (decimals and powers). A block of k recurring digits = that block over k nines.",
    calc="1/3+45/99")
add(ARI, "A sum of money amounts to Rs 9,800 in 5 years and to Rs 12,005 in 8 years at simple interest. What is the rate of interest per annum?",
    ["12%", "15%", "10%", "8%"],
    "Why: the interest for the 3 years between = 12,005 − 9,800 = 2,205, so one year's interest = 735. Interest for 5 years = 3,675, so the sum = 9,800 − 3,675 = 6,125. "
    "Rate = 735 × 100 ÷ 6,125 = 12%. "
    "Grew from: 2018 Q60, 2021 Q60 and 2025 Q78, Q90 (interest). Two amounts at simple interest: their difference is the interest for the years between.",
    calc="735*100/6125")
add(ARI, "Robert is travelling on his cycle and has calculated to reach point A at 2 P.M. if he travels at 10 kmph; he will reach there at 12 noon if he travels at 15 kmph. At what speed must he travel to reach A at 1 P.M.?",
    ["12 kmph", "8 kmph", "11 kmph", "14 kmph"],
    "Why: d/10 − d/15 = 2 hours, so d/30 = 2 and d = 60 km. At 10 kmph he takes 6 hours, so he starts at 8 a.m. To arrive at 1 P.M. he has 5 hours: 60 ÷ 5 = 12 kmph. "
    "(12.5 kmph, the average of 10 and 15, is the trap the examiner expects; it is not even offered.) "
    "This exact question came in 2025 (Q54).",
    calc="60/5", src="2025 Q54")
add(ARI, "What is the smallest 5-digit number that is exactly divisible by 47?",
    ["10011", "10034", "9964", "10058"],
    "Why: 10000 ÷ 47 = 212 remainder 36. So 47 × 212 = 9964 (only 4 digits). The next multiple is 9964 + 47 = 10011. "
    "Shortcut: smallest n-digit multiple = 10000 + (47 − remainder) = 10000 + 11 = 10011. "
    "Grew from: 2025 Q56 (least number to subtract for divisibility by 17) and Q70, Q71, Q100.",
    calc="47*213")
add(ARI, "A train running at 72 km/h crosses a platform in 30 seconds and a man standing on the platform in 18 seconds. What is the length of the platform?",
    ["240 m", "360 m", "600 m", "200 m"],
    "Why: 72 km/h = 20 m/s. Passing the man, the train covers its own length: 20 × 18 = 360 m. Passing the platform it covers train + platform: 20 × 30 = 600 m. "
    "Platform = 600 − 360 = 240 m. (360 m is the train.) "
    "Grew from: 2025 Q59 and Q82 (trains). Shortcut: platform = speed × (difference of the two times) = 20 × 12 = 240.",
    calc="20*(30-18)")
add(ARI, "If 2^(x + 3) × 4^(2x − 5) = 2^(3x + 7), what is the value of x?",
    ["7", "5", "4", "6"],
    "Why: write 4 as 2². 2^(x + 3) × 2^(4x − 10) = 2^(5x − 7). So 5x − 7 = 3x + 7, 2x = 14, x = 7. "
    "Grew from: 2025 Q76, Q80, Q86, Q93 (surds and indices). Bring every base to the same prime first.",
    calc="14/2")
add(ARI, "15 men working 8 hours a day can dig a pit in 12 days. How many men working 10 hours a day are needed to dig the same pit in 9 days?",
    ["16", "20", "18", "12"],
    "Why: the work is the same, so men × hours × days stays the same: 15 × 8 × 12 = M × 10 × 9. M = 1440 ÷ 90 = 16 men. "
    "Grew from: 2025 Q53, Q73, Q77, Q83 (time and work). Rule: M1 × H1 × D1 / W1 = M2 × H2 × D2 / W2.",
    calc="15*8*12/(10*9)")
add(ARI, "A student needs 36% of the maximum marks to pass. He gets 123 marks and fails by 57 marks. What are the maximum marks?",
    ["500", "480", "342", "520"],
    "Why: the pass mark is 123 + 57 = 180. 36% of the maximum = 180, so the maximum = 180 × 100 ÷ 36 = 500. "
    "(Taking 36% of 500 = 180 checks it; 342 forgets the 57 and works from 123 alone.) "
    "Grew from: 2025 Q58, Q66, Q94, Q96 (percentage, four times in 2025). 'Fails by' = add to his marks; 'passes by' = take away.",
    calc="(123+57)*100/36")

# ---- Algebra (12)
add(ALG, "The 4th term of an A.P. is 14 and its 12th term is 70. What is its 20th term?",
    ["126", "133", "119", "140"],
    "Why: from the 4th to the 12th term there are 8 steps: 8d = 70 − 14 = 56, so d = 7. From the 12th to the 20th term there are 8 more steps: 70 + 56 = 126. "
    "(a = 14 − 3 × 7 = −7, and −7 + 19 × 7 = 126.) "
    "Grew from: 2015 Q64, 2018 Q74, Q76 and 2021 Q74 (nth term from two terms: 2021 Q74 gave the 7th and 13th).",
    calc="70+8*7")
add(ALG, "The 6th term of an A.P. is 9. What is the sum of its first 11 terms?",
    ["99", "108", "90", "121"],
    "Why: the sum of 11 terms = 11/2 × (first + 11th term). The 6th term is exactly in the middle of the first 11 terms, so first + 11th = 2 × 9 = 18. "
    "Sum = 11/2 × 18 = 99. You do not need a or d. "
    "Grew from: 2018 Q77 and 2021 Q75-77 (sum of an A.P.). For an odd number of terms, sum = number of terms × middle term.",
    calc="11*9")
add(ALG, "If x : y = 3 : 4, what is the value of (5x − 2y) : (7x + 2y)?",
    ["7 : 29", "7 : 25", "1 : 4", "11 : 29"],
    "Why: put x = 3 and y = 4: 5x − 2y = 15 − 8 = 7; 7x + 2y = 21 + 8 = 29. Ratio 7 : 29. "
    "Grew from: 2018 Q67 and 2021 Q67 (ratio equations). For ratio questions, put in the numbers of the ratio directly.",
    calc="5*3-2*4")
add(ALG, "A = {x : x is a prime number less than 12}. How many subsets does A have?",
    ["32", "16", "31", "64"],
    "Why: A = {2, 3, 5, 7, 11} has 5 elements. A set of n elements has 2ⁿ subsets: 2⁵ = 32 (including the empty set and A itself). "
    "(31 is the number of proper subsets; 16 forgets 11 or counts 1 as prime.) "
    "Grew from: 2018 Q78, Q83 and 2021 Q78, Q83 (power set, 2ⁿ, asked twice). Note: 1 is not a prime number.",
    calc="2**5")
add(ALG, "For what value of k does the pair of equations 3x − 2y = 5 and 6x − ky = 10 have infinitely many solutions?",
    ["4", "2", "−4", "6"],
    "Why: infinitely many solutions need 3/6 = (−2)/(−k) = 5/10. All equal 1/2 when 2/k = 1/2, so k = 4. "
    "(−4 forgets that both y-terms carry a minus sign.) "
    "Grew from: 2018 Q71, Q73 and 2021 Q71, Q73 (pairs of linear equations). Unique: a-ratio ≠ b-ratio; none: equal but ≠ c-ratio; infinite: all three equal.",
    calc="4")
add(ALG, "Which term of the A.P. 21, 18, 15, ... is −81?",
    ["35th", "34th", "36th", "33rd"],
    "Why: a = 21, d = −3. 21 + (n − 1)(−3) = −81 gives (n − 1) × 3 = 102, n − 1 = 34, n = 35. "
    "(34th is the trap of forgetting the + 1.) "
    "Grew from: 2015 Q64, 2018 Q74, Q76 and 2021 Q74 (terms of an A.P.).",
    calc="(21+81)/3+1")
add(ALG, "If a₁/a₂ = b₁/b₂ = c₁/c₂ for the pair of linear equations a₁x + b₁y + c₁ = 0 and a₂x + b₂y + c₂ = 0, the lines drawn for them on a graph are:",
    ["Coincident", "Parallel", "Intersecting at one point", "Perpendicular"],
    "Why: when all three ratios are equal, one equation is a multiple of the other, so both describe the same line: the lines are coincident (lie one on the other). "
    "That gives infinitely many solutions (consistent and dependent). Equal a and b ratios with a different c ratio = parallel lines (2021 Q73); different a and b ratios = intersecting lines. "
    "Grew from: 2018 Q73 and 2021 Q73 (the three ratio conditions and their names).",
    nocalc=True)
add(ALG, "For every natural number n, n³ − n is always divisible by which largest number?",
    ["6", "3", "12", "24"],
    "Why: n³ − n = (n − 1)n(n + 1), the product of three numbers in a row. One of them is even and one is a multiple of 3, so 6 always divides it. "
    "It is not always divisible by 12 or 24: for n = 2 it is 6. So the largest is 6. "
    "Grew from: 2021 Q66 (6n² + 6n is always divisible by 12). Test the smallest case (n = 2) to rule out bigger answers.",
    calc="2**3-2")
add(ALG, "In a class of 75 students, 42 like Mathematics, 38 like Science and 9 like neither. How many students like both subjects?",
    ["14", "4", "9", "24"],
    "Why: students who like at least one = 75 − 9 = 66. n(M ∪ S) = n(M) + n(S) − n(M ∩ S): 66 = 42 + 38 − x, so x = 14. "
    "(Forgetting the 9 who like neither gives 42 + 38 − 75 = 5, not offered; 9 is the 'neither' number.) "
    "Grew from: 2018 Q78, Q83 and 2021 Q78, Q83 (sets). Take the 'neither' group away first.",
    calc="42+38-(75-9)")
add(ALG, "The discriminant of the quadratic equation 3x² − 5x + 3 = 0 is:",
    ["−11", "−5", "3", "−1"],
    "Why: discriminant = b² − 4ac = (−5)² − 4 × 3 × 3 = 25 − 36 = −11. It is negative, so the equation has no real roots. "
    "This exact question came in 2021 (Q72).",
    calc="(-5)**2-4*3*3", src="2021 Q72")
add(ALG, "If (a + b) : (a − b) = 9 : 5, what is (a² + b²) : (a² − b²)?",
    ["53 : 45", "45 : 53", "81 : 25", "7 : 2"],
    "Why: 5(a + b) = 9(a − b) gives 14b = 4a, so a : b = 7 : 2. Then a² + b² = 49 + 4 = 53 and a² − b² = 49 − 4 = 45. Ratio 53 : 45. "
    "(81 : 25 squares the given ratio; 7 : 2 stops at a : b.) "
    "Grew from: 2018 Q67 and 2021 Q67 (ratio equations). Shortcut: componendo-dividendo gives a : b = (9 + 5) : (9 − 5) = 14 : 4 = 7 : 2.",
    calc="7**2+2**2")
add(ALG, "For which values of k does the equation 4x² + kx + 1 = 0 have no real roots?",
    ["−4 < k < 4", "k > 4", "k < −4 or k > 4", "k = 4 or k = −4"],
    "Why: no real roots need a negative discriminant: k² − 4 × 4 × 1 < 0, so k² < 16, which means k lies between −4 and 4. "
    "(k = ±4 gives equal roots; k < −4 or k > 4 gives two real roots.) "
    "Grew from: 2015 Q65, 2018 Q72 and 2021 Q72 (the discriminant; the nature of roots is the next angle).",
    nocalc=True)

# ---- Mensuration (4)
add(MEN, "The total surface area of a cube is 294 cm². What is its volume?",
    ["343 cm³", "294 cm³", "216 cm³", "512 cm³"],
    "Why: a cube has 6 equal square faces: 6a² = 294, a² = 49, a = 7 cm. Volume = a³ = 343 cm³. "
    "Grew from: 2015 Q86, Q89, Q91, Q92 (solids: four questions in 2015). Lateral surface 4a², total 6a², diagonal a√3.",
    calc="7**3")
add(MEN, "The radius of a wheel is 21 cm. How many revolutions will it make in covering 264 m? (Take π = 22/7.)",
    ["200", "100", "400", "2000"],
    "Why: one revolution = circumference = 2πr = 2 × 22/7 × 21 = 132 cm. 264 m = 26,400 cm. Revolutions = 26,400 ÷ 132 = 200. "
    "(400 uses πr instead of 2πr; 2000 forgets a zero in the units.) "
    "Grew from: 2015 Q83, 2018 Q87, Q88 and 2021 Q87 (circles). Change metres to centimetres before dividing.",
    calc="26400/(2*22/7*21)")
add(MEN, "What is the area of the ring between two circles with the same centre and radii 10 cm and 4 cm? (Take π = 22/7.)",
    ["264 cm²", "132 cm²", "198 cm²", "352 cm²"],
    "Why: area of the ring = π(R² − r²) = 22/7 × (100 − 16) = 22/7 × 84 = 264 cm². "
    "(132 is half the answer; π(R − r)² = 22/7 × 36 ≈ 113 is the common wrong formula.) "
    "Grew from: 2015 Q83, 2018 Q87, Q88 and 2021 Q87 (circles). Ring = big circle minus small circle, never π(R − r)².",
    calc="22/7*(100-16)")
add(MEN, "The curved surface area of a right circular cylinder of height 14 cm is 88 cm². What is the diameter of its base? (Take π = 22/7.)",
    ["2 cm", "1 cm", "4 cm", "7 cm"],
    "Why: curved surface = 2πrh. 2 × 22/7 × r × 14 = 88, so 88r = 88 and r = 1 cm. Diameter = 2 cm. (1 cm is the radius: read what is asked.) "
    "Grew from: 2015 Q87, Q88 and 2021 Q88 (cone and cylinder). Curved surface 2πrh, total 2πr(h + r), volume πr²h.",
    calc="2*88/(2*22/7*14)")

# ---- Statistics and probability (10)
add(STP, "What is the standard deviation of the numbers 1, 2, 3, 4, 5, 6 and 7?",
    ["2", "4", "√2", "3"],
    "Why: the mean is 4. Squared deviations: 9, 4, 1, 0, 1, 4, 9, total 28. Variance = 28/7 = 4, so the standard deviation = √4 = 2. "
    "Shortcut: the variance of the first n natural numbers is (n² − 1)/12 = 48/12 = 4. (4 is the variance, not the standard deviation.) "
    "Grew from: 2018 Q99, Q100 and 2021 Q97, Q99 (dispersion).",
    calc="math.sqrt(28/7)")
add(STP, "The difference between the largest and the smallest values in a set of data is called its:",
    ["Range", "Class width", "Mode", "Frequency"],
    "Why: range = highest value − lowest value. The class width (or class size) is the difference between the limits of one class, the mode is the value that occurs most often, "
    "and the frequency is how many times a value occurs. "
    "Grew from: 2015 Q93 and Q94 (frequency and bar-graph basics).",
    nocalc=True)
add(STP, "A letter is chosen at random from the word ASSASSINATION. What is the probability that it is a vowel?",
    ["6/13", "7/13", "3/13", "6/7"],
    "Why: the word has 13 letters. Vowels: A three times, I twice, O once = 6. Probability = 6/13. (7/13 is the consonants; 6/7 divides vowels by consonants.) "
    "Grew from: 2018 Q89 and 2021 Q89 (a letter from a word). Count repeated letters each time they appear.",
    calc="6/13")
add(STP, "The mean marks of 30 boys in a class is 60 and the mean marks of 20 girls in the same class is 70. What is the mean marks of the whole class?",
    ["64", "65", "66", "62"],
    "Why: total = 30 × 60 + 20 × 70 = 1800 + 1400 = 3200. Mean = 3200 ÷ 50 = 64. (65 is the plain average of 60 and 70, which ignores the group sizes.) "
    "Grew from: 2018 Q96 and 2021 Q95, Q96, Q98 (mean).",
    calc="(30*60+20*70)/50")
add(STP, "A letter is chosen at random from the word PROBABILITY. What is the probability that it is either B or I?",
    ["4/11", "2/11", "2/9", "4/9"],
    "Why: PROBABILITY has 11 letters. B comes twice and I comes twice, so 4 favourable letters. Probability = 4/11. "
    "(2/9 counts only the different letters: P, R, O, B, A, I, L, T, Y = 9.) "
    "Grew from: 2018 Q89 and 2021 Q89 (letters of a word).",
    calc="4/11")
add(STP, "A batsman hits a boundary 6 times in the 30 balls he plays. Based on this, what is the probability that he does not hit a boundary on the next ball?",
    ["4/5", "1/5", "1/6", "5/6"],
    "Why: he hit a boundary on 6 of 30 balls, so P(boundary) = 6/30 = 1/5. P(not a boundary) = 1 − 1/5 = 4/5. (This is an empirical probability, from the record.) "
    "Grew from: 2018 Q79, Q90 and 2021 Q79, Q91 (p + q = 1 and the boundary question).",
    calc="1-6/30")
add(STP, "A card is drawn at random from a well-shuffled pack of 52 playing cards. What is the probability that it is a red number card (2 to 10)?",
    ["9/26", "5/13", "9/13", "1/2"],
    "Why: each suit has 9 number cards (2 to 10). The red suits are hearts and diamonds: 9 × 2 = 18 red number cards. Probability = 18/52 = 9/26. "
    "(5/13 = 20/52 counts the aces as number cards; an ace is not a number card here.) "
    "Grew from: 2015 Q100 (a card from a pack). Know the pack: 4 suits × 13; per suit 1 ace, 9 number cards, 3 face cards.",
    calc="18/52")
add(STP, "A bag contains 3 white and 5 black balls. Two balls are drawn at random together. What is the probability that one is white and the other is black?",
    ["15/28", "15/64", "3/8", "13/28"],
    "Why: ways to choose 2 from 8 = 8 × 7/2 = 28. Ways to choose 1 white and 1 black = 3 × 5 = 15. Probability = 15/28. "
    "(15/64 = 3/8 × 5/8 treats the first ball as put back and ignores the order.) "
    "Grew from: 2018 Q85, Q91, Q93 and 2021 Q84 (balls from a bag).",
    calc="15/28")
add(STP, "Two dice are thrown together. What is the probability that at least one of them shows a 6?",
    ["11/36", "1/3", "1/6", "5/18"],
    "Why: count the outcomes with no 6: 5 × 5 = 25. So outcomes with at least one 6 = 36 − 25 = 11. Probability = 11/36. "
    "(1/3 = 12/36 counts (6, 6) twice: 6 outcomes with a 6 on the first die plus 6 on the second.) "
    "Grew from: 2015 Q99, 2018 Q80, Q92 and 2021 Q92 (two dice). For 'at least one', count the opposite and subtract.",
    calc="1-25/36")
add(STP, "A number is chosen at random from 1 to 50. What is the probability that it is divisible by 4 but not by 8?",
    ["3/25", "6/25", "1/10", "7/50"],
    "Why: multiples of 4 up to 50: 12 (4 to 48). Multiples of 8: 6 (8 to 48); each of them is also a multiple of 4. So 12 − 6 = 6 numbers (4, 12, 20, 28, 36, 44). "
    "Probability = 6/50 = 3/25. (6/25 = 12/50 counts every multiple of 4.) "
    "Grew from: 2018 Q84 and 2021 Q81, Q85 (numbers chosen at random).",
    calc="(50//4-50//8)/50")

if __name__ == "__main__":
    import collections
    print(len(Q), collections.Counter(q["s"] for q in Q))
