# Paper II Mock 03 (11 Dec 2026): the whole of Paper II in one sitting, Reasoning Q1-50 then Maths Q51-100, 90 minutes.
# User: "100 question math and reasoning combined mock".
# Plans: python3 .claude/skills/aso-mock/scripts/draw.py reasoning --n 50 --seed 781909
#        python3 .claude/skills/aso-mock/scripts/draw.py maths --n 50 --seed 679046
# Build: python3 .claude/skills/aso-mock/scripts/build.py src/tools/paper2_mock3_questions.py
# First option is right unless a is given (figure questions fix their order with a). Maths questions carry calc.
# Both dice were checked by a brute-force die solver; the triangle and square counts by a brute-force counter
# (see notes/page-log.md).
import sys, math
sys.path.insert(0, "/Users/v8/Desktop/ASO/src/tools")
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import reasoning_mock1_questions as m1   # figure helpers only (its own Q list is not used)
    import paper2_mock2_questions as m2      # text-image helpers only
from reasoning_mock1_questions import (svg, tx, rect, line, poly, dot, ring, lab, move, rot, INK, BLUE,
                                        iso, ngon, four_options)
from paper2_mock2_questions import text_fig

RE_LABELS = ["Number series", "Direction sense", "Coding and decoding", "Number ranking", "Arithmetic reasoning",
             "Blood relations", "Analogy and classification", "Non-verbal series", "Mirror images", "Cubes and dice",
             "Grouping identical figures", "Embedded figures"]
MA_LABELS = ["Arithmetic", "Algebra", "Mensuration", "Statistics & Probability"]

META = dict(
    paper="reasoning",
    extra_labels=MA_LABELS,
    title="ASO Paper II Mock 03",
    hub_title="Paper II Mock 03 · Reasoning + Maths",
    masthead="Paper II · 03",
    heading="Paper II · Reasoning and Mathematics · Mock 03",
    tagline="100 questions in 90 minutes, drawn by probability<br>from the <b>2015, 2018, 2021 and 2025</b> papers.",
    key="aso-paper2-mock-2027-3",
    code="P203",
    out="reasoning/mocks/paper-ii-mock-3.html",
    minutes=90,
    seed=20261211,
    order="blocks",
    blocks=RE_LABELS + MA_LABELS,
    date="11 Dec 2026",
    draw="draw.py reasoning --n 50 --seed 781909; draw.py maths --n 50 --seed 679046",
    weights_note="Reasoning: 50 questions drawn from the 2018, 2021 and 2025 papers (2021 and 2025 at full weight, 2018 at half). "
                 "Maths: 50 questions drawn from the 2015, 2018, 2021 and 2025 papers (2015 and 2018 at half). Both follow the official syllabus.",
    intro=[
        "This is the whole of Paper II as you will sit it on exam day: fifty Reasoning questions (Q1 to Q50) and then fifty "
        "Mathematics questions (Q51 to Q100), one hundred marks in ninety minutes, with a quarter mark taken off for each wrong "
        "answer. The two halves were drawn separately by probability from the past papers, so each half looks like one real "
        "paper: the topic counts, the question families and the styles follow how often the examiner has used them.",
        "Fifteen Reasoning questions have figures: two figure series, two mirror and two water images, two dice, a paper fold, "
        "two grouping sets, a colouring figure, two counting figures and an embedded figure. Five questions are real past "
        "questions word for word (Reasoning 2021 Q34, 2025 Q18 and 2021 Q40; Maths 2021 Q56 and 2021 Q73), because Paper II "
        "repeats itself. Plan your time: about 40 minutes for Reasoning leaves 50 for Maths. Every answer shows the working and the shortcut.",
    ],
)

Q = []
def add(s, q, o, e, k="one", n=False, c=False, a=None, **x):
    d = dict(s=s, q=q, o=o, e=e, k=k, n=n, c=c, a=a); d.update(x); Q.append(d)

SE, DI, CO, RA, AR, BR, AN, NV, MI, CU, GR, EM = RE_LABELS
ARI, ALG, MEN, STP = MA_LABELS
GREY = "#cfcfcf"

# ================================================================ REASONING (50)
# ---- Number and alphabet series (5)
add(SE, "In the arrangement below, how many symbols are there each of which is immediately preceded by a letter and immediately followed by a digit?\n"
        "R 4 # K 7 @ 2 M $ 9 E % 3 B 8 & J = 5 T * 1 P # Q 6 @ H",
    ["4", "3", "2", "5"],
    "Why: go along the row and stop at every symbol (# @ $ % & = *). Look at its left neighbour (must be a letter) and its right "
    "neighbour (must be a digit). M $ 9 yes; E % 3 yes; J = 5 yes; T * 1 yes. The others fail: 4 # K (digit before), 7 @ 2 (digit before), "
    "8 & J (digit before), P # Q (letter after), 6 @ H (digit before). So 4. "
    "Method: mark the symbols first, then test only those; never count in your head. "
    "Grew from: 2018 Q3 (how many 4s are preceded by 7 but not followed by 3). Next: the same row with 'preceded by a digit and followed by a letter' (3 here).")
add(SE, "How many pairs of letters are there in the word WONDERFUL which have as many letters between them in the word as in the English alphabet (counting both forward and backward)?",
    ["4", "3", "2", "5"],
    "Why: test every pair. A pair works when the gap in the word equals the gap in the alphabet. "
    "W and R: W is 23rd, R is 18th, gap 5; in the word W is 1st and R is 6th, gap 5. Yes. "
    "O and N: next to each other in both. Yes. O and U: 15th and 21st, gap 6; in the word 2nd and 8th, gap 6. Yes. "
    "D and E: next to each other in both. Yes. No other pair fits, so 4. "
    "Grew from: 2018 Q38 (pairs in CASTRAPHONE) and 2018 Q2 (pairs of digits in 421579368). Write the place number under each letter first; then the test is quick.")
add(SE, "Find the missing number in the series:\n3, 8, 24, 48, 120, 168, ?",
    ["288", "224", "242", "360"],
    "Why: each term is one less than the square of a prime number. 2² − 1 = 3, 3² − 1 = 8, 5² − 1 = 24, 7² − 1 = 48, 11² − 1 = 120, "
    "13² − 1 = 168, so next is 17² − 1 = 288. "
    "The gaps (5, 16, 24, 72, 48) make no order, so look at the terms themselves: +1 to each gives 4, 9, 25, 49, 121, 169, all squares of primes. "
    "Grew from: 2018 Q13-15 and 2025 Q15 (missing number). A new rule for your list: squares of primes, ±1.")
add(SE, "Find the wrong term in the series:\n5, 11, 23, 47, 96, 191, 383",
    ["96", "47", "191", "383"],
    "Why: each term is the one before it × 2 + 1. 5 × 2 + 1 = 11, 11 × 2 + 1 = 23, 23 × 2 + 1 = 47, 47 × 2 + 1 = 95, 95 × 2 + 1 = 191, 191 × 2 + 1 = 383. "
    "So 96 should be 95. Check: 96 × 2 + 1 = 193, not 191, so only 95 fits both sides. "
    "Grew from: 2021 Q32 and 2025 Q48-50 (find the wrong term, four times in two papers). When each term is about double the last, test '× 2 plus or minus a small number'.")
add(SE, "If all the odd digits are removed from the number given below, which digit will be fourth from the right end?\n5 8 2 7 4 3 6 9 1 4 8 5 2 7 6",
    ["4", "6", "8", "2"],
    "Why: remove 5, 7, 3, 9, 1, 5, 7 (the odd digits). What is left, in order: 8 2 4 6 4 8 2 6. "
    "From the right end: 6 (1st), 2 (2nd), 8 (3rd), 4 (4th). So 4. "
    "Trap: counting fourth from the left gives 6. "
    "Grew from: 2018 Q3 (counting in a digit string). Family: count digits with given neighbours, remove some digits and find a place, swap digit pairs.")

# ---- Direction sense (3)
add(DI, "Town P is 12 km to the west of town Q. Town R is 5 km to the north of Q, and town S is 10 km to the south of R. How far is S from P, and in which direction?",
    ["13 km, South-East", "13 km, North-East", "17 km, South-East", "7 km, South-West"],
    "Why: put Q at (0, 0), east and north positive. P = (−12, 0). R = (0, 5). S is 10 km south of R = (0, −5). "
    "From P to S: 12 km east and 5 km south. Distance = √(12² + 5²) = √169 = 13 km. East and south together = South-East. "
    "Grew from: 2025 Q17 (distance and direction after a walk) and 2025 Q41. The 5-12-13 and 6-8-10 triangles come again and again.")
add(DI, "Meera walks 20 m towards the North. She turns left and walks 15 m, turns left again and walks 20 m, and then turns right and walks 10 m. How far is she from her starting point, and in which direction?",
    ["25 m, West", "5 m, West", "25 m, East", "35 m, North-West"],
    "Why: left of North is West: 15 m west. Left of West is South: 20 m south, which cancels the first 20 m north. "
    "Right of South is West: 10 m more to the west. She is 15 + 10 = 25 m west of the start, on the same east-west line. "
    "Grew from: 2025 Q4, Q17 and Q41 (walks with turns). Draw the walk as you read it; one line per sentence.")
add(DI, "Rekha is facing North-East. She turns 90° anticlockwise and then 225° clockwise. In which direction is her right hand pointing now?",
    ["West", "East", "South", "North"],
    "Why: measure from North, clockwise positive. North-East = 45°. 45 − 90 = −45, that is 315° (North-West). 315 + 225 = 540, and 540 − 360 = 180° = South. "
    "She now faces South. Her right hand points 90° clockwise from where she faces: 180 + 90 = 270° = West. "
    "Trap: South is where she faces; East is her left hand. "
    "Grew from: 2021 Q37 = 2025 Q29 (turns of 45°, 180°, 270°, asked word for word twice). New twist: the hand, not the face.")

# ---- Coding and decoding (7)
add(CO, "In a certain code, BEAD is written as 4152. How is CAGE written in that code?",
    ["5713", "3175", "5731", "5317"],
    "Why: write the place of each letter in the alphabet and then reverse the order. B = 2, E = 5, A = 1, D = 4 gives 2 5 1 4; reversed = 4152. "
    "CAGE: C = 3, A = 1, G = 7, E = 5 gives 3 1 7 5; reversed = 5713. "
    "Trap: 3175 forgets to reverse. "
    "Grew from: 2021 Q17 and Q34, 2025 Q42 and Q43 (letters to numbers, four times). Family: sum of places, sum × 2, places side by side, reverse places (Z = 1).")
add(CO, "In a certain code, ACE is written as 15 and BAD is written as 8. How is FIG written in that code?",
    ["378", "22", "336", "384"],
    "Why: the code is the product of the letter places. ACE = 1 × 3 × 5 = 15. BAD = 2 × 1 × 4 = 8. "
    "FIG = 6 × 9 × 7 = 378. "
    "Trap: 22 is the sum (6 + 9 + 7); check both given words before you choose sum or product. "
    "Grew from: 2021 Q17 (ZIP = 198) and 2025 Q42 (MOST = 134), where the rule hides in the letter places.")
add(CO, "In a certain code, CROWD is written as 47215, BREAD as 97365 and NOSE as 0283. How is SWORD written in that code?",
    ["81275", "81257", "18275", "81725"],
    "Why: each letter keeps one digit, in the same place. From CROWD: C 4, R 7, O 2, W 1, D 5. From BREAD: B 9, E 3, A 6. From NOSE: N 0, S 8. "
    "SWORD = S 8, W 1, O 2, R 7, D 5 = 81275. "
    "Grew from: 2018 Q22 (ROSE = 6821, CHAIR = 73456, PREACH = 961473; code for SEARCH). Take each letter from the word where it is clearest.")
add(CO, "In a certain code language, \"GOAT\" is written as \"45\" and \"COAT\" is written as \"41\". How is \"BOAT\" written in that code language?",
    ["40", "41", "42", "43"],
    "Past question (2021 Q34), asked again. Why: add the letter places and add 2. GOAT: 7 + 15 + 1 + 20 = 43, plus 2 = 45. "
    "COAT: 39 + 2 = 41. BOAT: 2 + 15 + 1 + 20 = 38, plus 2 = 40. "
    "Shortcut: only the first letter changes. G to C is 4 places and the code drops 4; B is one place before C, so 41 − 1 = 40.",
    a=0, src="2021 Q34")
add(CO, "In a certain code, 'hot tea please' is written as '352', 'please send hot milk' as '8236' and 'send tea' as '58'. Which digit stands for 'tea'?",
    ["5", "2", "8", "3"],
    "Why: 'send tea' = 58, so send and tea are 5 and 8. 'send' is also in the second sentence (8236), which has 8 but not 5, so send = 8 and tea = 5. "
    "Check: 'hot tea please' = 352 has 5. (Then hot and please are 3 and 2, which we cannot split; milk = 6.) "
    "Grew from: 2018 Q17 ('134' = good and tasty) and 2021 Q15. Start with the shortest sentence.")
add(CO, "In a certain code language, 'ko ri ta' means 'buy good books', 'ta ne mo' means 'books are costly' and 'ri su ne' means 'good things are'. "
        "What is the code for 'costly things'?",
    ["mo su", "ne su", "ko mo", "ta su"],
    "Why: compare sentences two at a time. 1 and 2 share 'books' and 'ta', so books = ta. 1 and 3 share 'good' and 'ri', so good = ri. "
    "2 and 3 share 'are' and 'ne', so are = ne. What is left: buy = ko, costly = mo, things = su. 'costly things' = mo su. "
    "Grew from: 2021 Q15 and 2025 Q18, Q30 (coded sentences, three times). The common word and the common code always pair up.")
add(CO, "In a certain code language, 'cool drinks available here' is written as 'bhu man juk lop', 'available lost objects here' is written as 'gan bhu nut juk', "
        "'be cool search objects' is written as 'vax der man nut', and 'available drinks desert search' is written as 'but juk der lop'. "
        "How will 'lost drinks' be written in that language?",
    ["gan lop", "nut gan", "lop bhu", "juk gan"],
    "Past question (2025 Q18), asked again. Why: 'available' is in sentences 1, 2 and 4; the only code in all three is juk. "
    "'here' is in 1 and 2: bhu and juk are shared, juk is taken, so here = bhu. 'drinks' is in 1 and 4: shared lop and juk, so drinks = lop. "
    "'objects' (2 and 3) = nut. In sentence 2 the code left for 'lost' is gan. So 'lost drinks' = gan lop.",
    a=0, src="2025 Q18")

# ---- Ranking, order and dictionary order (5)
add(RA, "In a row of girls, Rita is 9th from the left end and Sita is 12th from the right end. There are 5 girls between Rita and Sita. "
        "What is the smallest possible number of girls in the row?",
    ["14", "26", "15", "20"],
    "Why: there are two cases. If Rita is to the left of Sita, the row is 9 + 5 + 12 = 26. "
    "If Sita is to the left of Rita, Sita stands 9 − 6 = 3rd from the left (five girls, 4th to 8th, stand between them). "
    "Sita is also 12th from the right, so the row has 3 + 12 − 1 = 14 girls. The smallest is 14. "
    "Grew from: 2025 Q3, Q31 and Q32 (rows, three times in 2025). When the question says 'smallest' or 'at least', look for the overlap case.")
add(RA, "Ravi ranked 11th from the top and 26th from the bottom among the students who passed a test. Six students failed and two did not take the test. "
        "How many students are there in the class?",
    ["44", "45", "42", "36"],
    "Why: students who passed = 11 + 26 − 1 = 36 (Ravi is counted in both ranks). Class = 36 + 6 failed + 2 absent = 44. "
    "Trap: 45 forgets to take away 1; 36 counts only those who passed. "
    "Grew from: 2025 Q3 (33rd from both ends). Rule: total = rank from one end + rank from the other end − 1.")
add(RA, "Arrange the following words in the order in which they would appear in a dictionary:\n1. Passage  2. Pastor  3. Passion  4. Pasture  5. Pastel",
    ["1, 3, 5, 2, 4", "1, 3, 2, 5, 4", "3, 1, 5, 2, 4", "1, 3, 5, 4, 2"],
    "Why: all begin with PAS. The fourth letter splits them: S (Passage, Passion) before T (Pastel, Pastor, Pasture). "
    "Passage before Passion (A before I at the fifth letter). Pastel, Pastor, Pasture: fifth letters E, O, U. "
    "Order: Passage, Passion, Pastel, Pastor, Pasture = 1, 3, 5, 2, 4. "
    "Grew from: 2025 Q16 and Q26 (dictionary order, twice in 2025). Go letter by letter; stop at the first letter that differs.")
add(RA, "If the following words are arranged in dictionary order, which word will come in the middle?\nGrateful, Gratitude, Gravity, Granite, Graphic",
    ["Grateful", "Gratitude", "Graphic", "Gravity"],
    "Why: all begin with GRA. Fourth letters: N (Granite), P (Graphic), T (Grateful, Gratitude), V (Gravity). "
    "Grateful before Gratitude (E before I at the fifth letter). Order: Granite, Graphic, Grateful, Gratitude, Gravity. "
    "The middle (third) word is Grateful. "
    "Grew from: 2021 Q42 and 2025 Q28 (which word comes fourth from the left). The examiner asks first, last, middle or fourth.")
add(RA, "In a row of 41 children facing North, Asha is 16th from the right end. How many places, and in which direction, must she move to stand exactly in the middle of the row?",
    ["5 places to the left", "5 places to the right", "6 places to the left", "4 places to the right"],
    "Why: the middle of 41 is the 21st place from either end. 16th from the right = 41 − 16 + 1 = 26th from the left. "
    "To reach the 21st place from the left she moves 26 − 21 = 5 places towards the left end. "
    "(Facing North, the left end is on her left.) Trap: '5 places to the right' forgets she was counted from the right. "
    "Grew from: 2025 Q32 (A, 13th from the right in a row of 26, moves three places left). Middle of n (odd) = (n + 1) ÷ 2.")

# ---- Arithmetic reasoning (5)
add(AR, "A father was 30 years old when his son was born. Six years from now, the father will be twice as old as his son. What is the son's present age?",
    ["24 years", "18 years", "30 years", "36 years"],
    "Why: the father is always 30 years older. In six years he is twice the son's age, so the 30-year gap equals the son's age then: the son will be 30. "
    "Today he is 30 − 6 = 24 (and the father 54). Check: in six years 60 and 30. "
    "Grew from: 2025 Q5 (A is 8 years younger than B; 4 years ago 1 : 2). Shortcut: when one is twice the other, the younger's age equals the gap.")
add(AR, "Five years ago, the average age of a husband and his wife at their marriage was 23 years. Today the average age of the husband, the wife and their child, "
        "born after the marriage, is 20 years. How old is the child now?",
    ["4 years", "5 years", "3 years", "6 years"],
    "Why: at the marriage the couple's total was 2 × 23 = 46; five years later it is 46 + 10 = 56. The family's total today is 3 × 20 = 60. Child = 60 − 56 = 4. "
    "Trap: 6 forgets that both adults grew five years older (46 + 5 = 51 would leave 9; 46 + 10 is right). "
    "Grew from: 2021 Q28 and 2025 Q33 (ages with averages). Add the years to every person in the group.")
add(AR, "A train left Bhubaneswar at 10:50 p.m. on Monday and reached New Delhi at 4:35 p.m. on Wednesday. How long did the journey take?",
    ["41 h 45 min", "42 h 15 min", "29 h 45 min", "41 h 15 min"],
    "Why: from 10:50 p.m. Monday to 10:50 p.m. Tuesday is 24 h. From 10:50 p.m. Tuesday to 4:35 p.m. Wednesday is 17 h 45 min "
    "(to midnight 1 h 10 min, then 16 h 35 min). Total 41 h 45 min. "
    "Trap: 29 h 45 min forgets the full day on Tuesday. "
    "Grew from: 2021 Q24 (a doctor visits every 3 h 30 min: time sums across the clock). Go to a full day first, then add the rest.")
add(AR, "A clock takes 7 seconds to strike 8 at 8 o'clock. How many seconds will it take to strike 12 at 12 o'clock?",
    ["11", "12", "10.5", "13"],
    "Why: time is taken by the gaps between strokes, not the strokes. 8 strokes have 7 gaps, so one gap = 1 second. "
    "12 strokes have 11 gaps = 11 seconds. Trap: 10.5 (= 7 × 12 ÷ 8) counts strokes instead of gaps. "
    "Grew from: 2021 Q6 and Q7 (word puzzles). The same idea: trees in a row, poles along a road, cuts in a log.")
add(AR, "If 1 January 2026 was a Thursday, what day of the week will 31 December 2028 be?",
    ["Sunday", "Saturday", "Monday", "Friday"],
    "Why: 2026 and 2027 are ordinary years, so 1 January moves one day each year: 2027 Friday, 2028 Saturday. 2028 is a leap year (366 days = 52 weeks + 2 days). "
    "31 December 2028 is 365 days after 1 January 2028 = 52 weeks + 1 day, so Saturday + 1 = Sunday. "
    "Rule: the last day of a year is the same weekday as its first day in an ordinary year, and one day later in a leap year. "
    "Grew from: 2021 Q12 (day of 31 January 2007) and 2025 Q14 (calendar of 2007 repeats in which year).")

# ---- Blood relations (3)
add(BR, "Raju is the brother of Meena. Meena's daughter Gita has a brother named Sonu. How is Raju related to Sonu?",
    ["Maternal uncle", "Father", "Brother", "Cousin"],
    "Why: Gita is Meena's daughter and Sonu is Gita's brother, so Sonu is Meena's son. Raju is Meena's brother, so Raju is the brother of Sonu's mother: his maternal uncle. "
    "Grew from: 2018 Q8, Q11 and 2021 Q45 (chains of relations). Draw a small family tree: one line per sentence.")
add(BR, "Pointing to a woman in a photograph, Arun said, \"Her mother's only son is my father.\" How is the woman related to Arun?",
    ["Aunt (father's sister)", "Sister", "Mother", "Cousin"],
    "Why: her mother's only son is her brother. That brother is Arun's father. So the woman is the sister of Arun's father: his aunt. "
    "Trap: 'Mother' would need her husband, not her brother, to be his father. "
    "Grew from: 2018 Q9, Q12 and 2021 Q16 (pointing to a person, three times). Read the sentence from the end: 'my father' first.")
add(BR, "In a certain code, A $ B means A is the father of B; A # B means A is the daughter of B; and A @ B means A is the sister of B. "
        "If P # Q @ R $ S, how is P related to S?",
    ["Cousin", "Sister", "Niece", "Aunt"],
    "Why: read left to right. P # Q: P is the daughter of Q. Q @ R: Q is the sister of R. R $ S: R is the father of S. "
    "So Q is S's aunt (father's sister), and P, Q's daughter, is S's cousin. "
    "Grew from: the syllabus line on blood relations (coded relations have not come in the papers yet, but they are a standard form).")

# ---- Analogy and classification (5)
add(AN, "Choose the odd one out:\nMercury, Venus, Moon, Mars",
    ["Moon", "Mercury", "Venus", "Mars"],
    "Why: Mercury, Venus and Mars are planets that go round the Sun. The Moon is a satellite that goes round the Earth. "
    "Grew from: 2025 Q40 (Parrot, Bat, Crow, Sparrow) and 2021 Q22, Q23 (odd one out, every year). Name the class of the three first.")
add(AN, "Choose the odd number out:\n29, 37, 51, 43",
    ["51", "29", "37", "43"],
    "Why: 29, 37 and 43 are prime numbers. 51 = 3 × 17 is not. Quick test for 3: the digit sum 5 + 1 = 6 is divisible by 3. "
    "Grew from: 2018 Q24 and 2021 Q22-23 (odd one out). With numbers, test in turn: prime, square, cube, odd or even, digit sum.")
add(AN, "Ornithology : Birds :: Entomology : ?",
    ["Insects", "Words", "Fossils", "Plants"],
    "Why: ornithology is the study of birds; entomology is the study of insects. "
    "Trap: Words is etymology (the history of words), which looks like entomology. Fossils = palaeontology, plants = botany. "
    "Grew from: 2018 Q5 (Seismography : Earthquake :: Tachometer : ?) and 2025 Q24. Family: a study and its subject, an instrument and what it measures.")
add(AN, "Choose the odd one out:\nACE, FHJ, KMO, PRU",
    ["PRU", "ACE", "FHJ", "KMO"],
    "Why: in ACE, FHJ and KMO each letter is two places after the one before (A +2 C +2 E). In PRU: P +2 R, but R +3 U. So PRU is the odd one. "
    "(The right one would be PRT.) "
    "Grew from: 2018 Q24 and 2021 Q22-23 (odd one out). Letter groups: write the place numbers and look at the gaps.")
add(AN, "Cobbler : Leather :: Mason : ?",
    ["Stone", "Wood", "Cloth", "Iron"],
    "Why: a cobbler works with leather; a mason works with stone (and bricks). Wood goes with a carpenter, cloth with a tailor, iron with a blacksmith. "
    "Grew from: 2021 Q33 (Latex is to Rubber as Flax is to ?) and 2018 Q5. Family: worker and material, worker and tool, product and raw material.")

# ---- Non-verbal series (2), figures
def pie_cell(x, y, k):
    cx, cy, r = x + 35, y + 35, 26
    a1, a2 = math.radians(-90 + 45 * k), math.radians(-90 + 45 * (k + 1))
    p1 = (cx + r * math.cos(a1), cy + r * math.sin(a1)); p2 = (cx + r * math.cos(a2), cy + r * math.sin(a2))
    b = rect(x, y, 70, 70)
    b += '<path d="M%g %g L%.1f %.1f A%g %g 0 0 1 %.1f %.1f Z" fill="%s" stroke="none"/>' % (cx, cy, p1[0], p1[1], r, r, p2[0], p2[1], GREY)
    b += ring(cx, cy, r)
    for i in range(8):
        a = math.radians(-90 + 45 * i)
        b += line(cx, cy, round(cx + r * math.cos(a), 1), round(cy + r * math.sin(a), 1))
    return b
def nv_fig(cells_q, cells_a, cell):
    b = ""
    for i, args in enumerate(cells_q):
        x = 20 + i * 98
        b += cell(x, 22, *args) if args is not None else rect(x, 22, 70, 70) + tx(x + 35, 57, "?", 26)
    b += line(10, 112, 510, 112, True)
    for i, args in enumerate(cells_a):
        x = 30 + i * 125
        b += cell(x, 140, *args) + lab(x + 35, 228, "(%d)" % (i + 1))
    return svg(520, 240, b)
F34 = nv_fig([(0,), (1,), (3,), (6,), None], [(7,), (2,), (1,), (4,)], pie_cell)
add(NV, "Which answer figure will come in place of the question mark (?) in the series?",
    ["1", "2", "3", "4"],
    "Why: number the eight parts clockwise, starting with the part just right of the top line as 0. The grey part is at 0, then 1, then 3, then 6: it moves 1, then 2, then 3 places clockwise. "
    "Next it moves 4 places: 6 + 4 = 10, and 10 − 8 = 2. Place 2 is the part just below the line pointing right (3 o'clock) = figure (2). "
    "(1) moved only 1 place, (3) moved 3 places again, (4) moved backwards. "
    "Grew from: the five non-verbal series of 2025 (Q7, Q20, Q34, Q35). New twist: the step itself grows (1, 2, 3, 4).",
    k="fig", a=1, f=F34)

def hands_cell(x, y, sdeg, ldeg):
    cx, cy = x + 35, y + 35
    b = rect(x, y, 70, 70) + dot(cx, cy, 2.4)
    (sx, sy), = move([(0, -15)], cx, cy, sdeg)
    (lx, ly), = move([(0, -24)], cx, cy, ldeg)
    (rx, ry), = move([(0, -28)], cx, cy, ldeg)
    b += line(cx, cy, sx, sy) + dot(sx, sy, 3.4)
    b += line(cx, cy, lx, ly) + ring(rx, ry, 4)
    return b
F35 = nv_fig([(0, 90), (90, 45), (180, 0), (270, -45), None],
             [(0, -45), (180, -90), (0, -90), (90, -90)], hands_cell)
add(NV, "Find the figure that comes next in the series.",
    ["1", "2", "3", "4"],
    "Why: two hands move at different rates. The short hand (with the black dot) turns 90° clockwise each step: up, right, down, left, so next it points up again. "
    "The long hand (with the ring) turns 45° anticlockwise each step: right, up-right, up, up-left, so next it points straight left. "
    "Short hand up and long hand left = figure (3). (1) did not turn the long hand, (2) turned the short hand the wrong way, (4) has the short hand pointing right. "
    "Grew from: the five non-verbal series of 2025 (Q7, Q20, Q34, Q35). When two marks move, follow one at a time.",
    k="fig", a=2, f=F35)

# ---- Mirror and water images (4)
def shape_parts(parts, cx, cy, fx=1, fy=1, deg=0):
    """parts: list of ('poly', pts, closed) / ('ring', (x, y), r) / ('dot', (x, y), r) / ('fill', pts)."""
    b = ""
    for p in parts:
        if p[0] == "poly": b += poly(move(p[1], cx, cy, deg, fx, fy), p[2])
        elif p[0] == "fill": b += '<polygon points="%s" fill="%s"/>' % (" ".join("%g,%g" % q for q in move(p[1], cx, cy, deg, fx, fy)), GREY)
        elif p[0] == "ring": b += ring(*move([p[1]], cx, cy, deg, fx, fy)[0], p[2])
        elif p[0] == "dot": b += dot(*move([p[1]], cx, cy, deg, fx, fy)[0], p[2])
    return b
KEY = [("ring", (-20, -10), 8), ("poly", [(-12, -10), (26, -10)], False), ("poly", [(26, -10), (26, 4)], False),
       ("poly", [(15, -10), (15, -1)], False), ("dot", (-20, 14), 3.2)]
b = lab(150, 55, "(X)") + rect(190, 15, 80, 80) + shape_parts(KEY, 230, 55) + line(290, 10, 290, 100, True, BLUE) + tx(300, 55, "M", 11, "start", BLUE)
b += line(10, 115, 510, 115, True)
b += four_options(135, [lambda x, y: shape_parts(KEY, x, y, 1, -1), lambda x, y: shape_parts(KEY, x, y, 1, 1, 180),
                        lambda x, y: shape_parts(KEY, x, y, -1, 1), lambda x, y: shape_parts(KEY, x, y, 1, 1, 90)])
F36 = svg(520, 240, b)
add(MI, "Choose the correct mirror image of the figure (X) when the mirror is placed on its right side (line M).",
    ["1", "2", "3", "4"],
    "Why: a mirror on the right swaps left and right and keeps top and bottom. In (X) the ring is on the left with the dot below it, and the two teeth hang down on the right. "
    "In the image the ring and the dot go to the right (dot still below the ring), and the teeth hang down on the left, the longer tooth at the far left end: figure (3). "
    "(1) is the water image (teeth point up), (2) is the figure turned half round, (4) is turned a quarter round. "
    "Grew from: 2021 Q48 and 2025 Q8, Q39 (mirror image of a figure, three times). Check one part at a time: what is at the top, what is on the left.",
    k="fig", a=2, f=F36)

BOAT = [("poly", [(-26, 8), (26, 8), (16, 22), (-16, 22)], True), ("poly", [(-6, 8), (-6, -24)], False),
        ("poly", [(-6, -24), (14, -17), (-6, -10)], True), ("dot", (14, 15), 2.6)]
b = lab(150, 50, "(X)") + rect(190, 8, 80, 80) + shape_parts(BOAT, 230, 46) + line(175, 98, 285, 98, True, BLUE) + tx(295, 98, "W", 11, "start", BLUE)
b += line(10, 115, 510, 115, True)
b += four_options(135, [lambda x, y: shape_parts(BOAT, x, y, -1, 1), lambda x, y: shape_parts(BOAT, x, y, 1, -1),
                        lambda x, y: shape_parts(BOAT, x, y, 1, 1, 180), lambda x, y: shape_parts(BOAT, x, y, -1, 1, 90)])
F37 = svg(520, 240, b)
add(MI, "Which answer figure is the water image of the figure (X)? (The line W is the water surface.)",
    ["1", "2", "3", "4"],
    "Why: a water image swaps top and bottom and keeps left and right. In (X) the boat sits at the bottom with the mast going up, the flag points right, "
    "and the dot on the hull is on the right. In the water image the boat is at the top, the mast goes down, the flag still points right "
    "and the dot is still on the right: figure (2). "
    "(1) is the mirror image (flag points left), (3) is the boat turned half round (flag points left, dot on the left), (4) is turned and flipped. "
    "Grew from: 2021 Q47 (water image of a figure). Rule: left stays left, top becomes bottom.",
    k="fig", a=1, f=F37)

FRAME = [("poly", [(-30, -30), (30, -30), (30, 30), (-30, 30)], True), ("fill", [(-30, -30), (-30, -14), (-16, -22)]),
         ("poly", [(-30, -30), (-30, -14), (-16, -22)], True), ("poly", [(30, -30), (2, -2)], False), ("ring", (16, 18), 6),
         ("dot", (-16, 16), 3.2)]
b = lab(150, 55, "(X)") + shape_parts(FRAME, 230, 55) + line(290, 10, 290, 100, True, BLUE) + tx(300, 55, "M", 11, "start", BLUE)
b += line(10, 115, 510, 115, True)
def frame_opt(row_y, draws, gap=125, x0=25):
    out = ""
    for i, fn in enumerate(draws):
        x = x0 + i * gap
        out += fn(x + 40, row_y + 40) + lab(x + 40, row_y + 96, "(%d)" % (i + 1))
    return out
b += frame_opt(135, [lambda x, y: shape_parts(FRAME, x, y, -1, 1), lambda x, y: shape_parts(FRAME, x, y, 1, -1),
                     lambda x, y: shape_parts(FRAME, x, y, 1, 1, 90), lambda x, y: shape_parts(FRAME, x, y, 1, 1, 180)])
F38 = svg(520, 245, b)
add(MI, "If a mirror is placed on the line M, which of the answer figures is the right image of the figure (X)?",
    ["1", "2", "3", "4"],
    "Why: the mirror on the right swaps left and right only. In (X) the grey triangle is at the top-left corner pointing right, the line runs from the top-right corner to the centre, "
    "the ring is at the bottom right and the dot at the bottom left. In the image: grey triangle at the top-right corner pointing left, line from the top-left corner, "
    "ring at the bottom left, dot at the bottom right: figure (1). "
    "(2) is the water image (triangle at the bottom), (3) is turned a quarter round, (4) is turned half round. "
    "Grew from: 2021 Q48 and 2025 Q8, Q39 (mirror image of a figure). With a box figure, follow the corners one by one.",
    k="fig", a=0, f=F38)

F39 = text_fig("JEYPORE53", ["revwater", "mirror", "rot180", "water"], water=True)
add(MI, "Choose the correct water image of the group of characters (X). (The line W is the water surface.)",
    ["1", "2", "3", "4"],
    "Why: a water image turns every character upside down and keeps the order from left to right: J first, 3 last. Figure (4) does exactly that. "
    "(1) also turns the characters upside down but reverses their order, (2) is the mirror image (order reversed, each character flipped sideways), "
    "(3) is the group turned half round. "
    "Letters that look the same in water: B C D E H I K O X (E, O and the 3 here barely change, so look at J, Y, P and R). "
    "Grew from: 2021 Q47 and the TARAIN1014A mirror string (2018 Q42 = 2021 Q46).",
    k="fig", a=3, f=F39)

# ---- Cubes, dice, paper folding (5)
add(CU, "A pencil has six long flat faces (it is a hexagonal prism) and two flat ends. What is the minimum number of colours needed to paint all its eight faces "
        "so that no two faces that share an edge have the same colour?",
    ["3", "2", "4", "8"],
    "Why: the six long faces go round in a ring of six, each touching the two next to it. An even ring needs only two colours, used in turn (red, blue, red, blue, red, blue). "
    "Each end touches all six long faces, so it needs a third colour; the two ends do not touch each other, so both can take that third colour. Total 3. "
    "(A pentagonal prism needs 4: a ring of five cannot be done in two colours.) "
    "Grew from: 2025 Q38 (minimum colours for a cube: 3). Rule: a ring of even length takes 2 colours, an odd ring 3.")
add(CU, "A wooden cube is painted on only three of its faces, the three that meet at one corner. It is then cut into 64 equal small cubes. How many small cubes have no paint on them?",
    ["27", "8", "36", "37"],
    "Why: 64 = 4 × 4 × 4. The painted faces are three layers that meet at one corner, say the top, the front and the right. "
    "Take away the top layer, the front layer and the right layer: 4 − 1 = 3 cubes remain along each edge. 3 × 3 × 3 = 27 unpainted. "
    "Trap: 8 = 2 × 2 × 2 is the answer when all six faces are painted; 37 is the number of painted cubes. "
    "Grew from: 2021 Q4, Q5 and 2025 Q21, Q45 (painted cubes, all three years). Twist: only some faces painted.")

b = ""
for i, (t, l, r) in enumerate([("6", "1", "4"), ("5", "3", "6"), ("4", "1", "2")]):
    cx = 120 + i * 140
    b += iso(cx, 62, 38, t, l, r) + lab(cx, 122, ["I", "II", "III"][i])
F42 = svg(520, 135, b)
add(CU, "Three positions of a dice are given. Find out which number is found opposite the number 2 in the given cube?",
    ["6", "5", "3", "1"],
    "Past question (2021 Q40), asked again. Why: faces seen together are neighbours. 6 is seen with 1 and 4 (I) and with 5 and 3 (II): four neighbours. "
    "So 6 can be opposite only the face it is never seen with: 2. Check with III: 2 is seen with 4 and 1, never with 6. "
    "Shortcut: a face seen next to four different faces is opposite the fifth.",
    f=F42, src="2021 Q40")

def ln(p, q, dash=False): return line(round(p[0], 1), round(p[1], 1), round(q[0], 1), round(q[1], 1), dash)
def fold_fig():
    s = 0.62
    def P(ox, oy, x, y): return (ox + x * s, oy + y * s)
    b = ""
    o1 = (22, 18)   # step 1: whole square, fold along the diagonal (grey part folds over)
    b += '<polygon points="%g,%g %g,%g %g,%g" fill="%s" stroke="none"/>' % (*P(*o1, 0, 0), *P(*o1, 100, 0), *P(*o1, 100, 100), GREY)
    b += rect(o1[0], o1[1], 62, 62) + ln(P(*o1, 0, 0), P(*o1, 100, 100), True)
    b += tx(110, 50, "→", 18)
    o2 = (140, 18)  # step 2: triangle, fold along the line from the right-angle corner to the middle of the long side
    b += '<polygon points="%g,%g %g,%g %g,%g" fill="%s" stroke="none"/>' % (*P(*o2, 50, 50), *P(*o2, 100, 100), *P(*o2, 0, 100), GREY)
    b += poly([P(*o2, 0, 0), P(*o2, 0, 100), P(*o2, 100, 100)]) + ln(P(*o2, 0, 100), P(*o2, 50, 50), True)
    b += tx(228, 50, "→", 18)
    o3 = (258, 18)  # step 3: small triangle with one hole
    b += poly([P(*o3, 0, 0), P(*o3, 0, 100), P(*o3, 50, 50)]) + ring(*P(*o3, 15, 50), 3.5)
    b += lab(52, 98, "1") + lab(170, 98, "2") + lab(276, 98, "3")
    b += line(10, 115, 510, 115, True)
    opts = [[(15, 50), (85, 50)], [(20, 20), (80, 20), (20, 80), (80, 80)],
            [(15, 50), (50, 85), (50, 15), (85, 50)], [(15, 50), (50, 15), (50, 85)]]
    for i, holes in enumerate(opts):
        x = 35 + i * 125
        b += rect(x, 132, 70, 70)
        for hx, hy in holes: b += ring(x + hx * 0.7, 132 + hy * 0.7, 3.5)
        b += lab(x + 35, 220, "(%d)" % (i + 1))
    return svg(520, 232, b)
add(CU, "A square sheet of paper is folded along its diagonal (step 1; the grey part is folded over), then folded again along the dotted line (step 2), "
        "and a hole is punched through all the layers (step 3). How will the sheet look when it is opened?",
    ["1", "2", "3", "4"],
    "Why: two folds make four layers, so one punch makes four holes. Open it one fold at a time. Undo step 2: the hole near the middle of the left side "
    "gets a twin reflected across the dotted line, near the middle of the bottom side. Undo step 1: both holes get twins reflected across the diagonal, "
    "near the middle of the top side and of the right side. So there is one hole near the middle of each side: figure (3). "
    "(1) and (4) have too few holes; (2) puts the holes at the corners. "
    "Grew from: 2018 Q35 (unfold a folded and cut paper). Count layers first: that tells you how many holes.",
    k="fig", a=2, f=fold_fig())

PIPS = {1: [(.5, .5)], 2: [(.25, .25), (.75, .75)], 3: [(.25, .25), (.5, .5), (.75, .75)],
        4: [(.27, .27), (.73, .27), (.27, .73), (.73, .73)], 5: [(.25, .25), (.75, .25), (.5, .5), (.25, .75), (.75, .75)],
        6: [(.27, .2), (.27, .5), (.27, .8), (.73, .2), (.73, .5), (.73, .8)]}
def pip_cube(cx, cy, s, top, left, right):
    h = s * 0.866
    T, RT, C, LT = (cx, cy - s), (cx + h, cy - s / 2), (cx, cy), (cx - h, cy - s / 2)
    B, RB, LB = (cx, cy + s), (cx + h, cy + s / 2), (cx - h, cy + s / 2)
    b = poly([T, RT, C, LT]) + poly([LT, C, B, LB]) + poly([C, RT, RB, B])
    for n, (O, U, V) in ((top, (LT, T, C)), (left, (LT, C, LB)), (right, (C, RT, B))):
        u = (U[0] - O[0], U[1] - O[1]); v = (V[0] - O[0], V[1] - O[1])
        for a, c in PIPS[n]:
            b += dot(O[0] + a * u[0] + c * v[0], O[1] + a * u[1] + c * v[1], 2.8)
    return b
F44 = svg(520, 135, pip_cube(170, 62, 40, 2, 1, 3) + lab(170, 124, "I") + pip_cube(350, 62, 40, 6, 2, 5) + lab(350, 124, "II"))
add(CU, "Two positions of the same die are shown. When the face with two dots is at the bottom, how many dots are on the top face?",
    ["4", "6", "5", "1"],
    "Why: the top face is the one opposite two dots. In I, two dots are seen next to one dot and three dots. In II, two dots are seen next to six dots and five dots. "
    "So two dots touch 1, 3, 5 and 6, and the only face it can be opposite is four dots. "
    "Note: this die is not a 'standard' one (opposite faces do not add to 7), so work from the pictures, not from the rule. "
    "Grew from: 2018 Q28 (dots on the face opposite four dots) and 2025 Q9, Q37 (top face when a number is at the bottom).",
    f=F44)

# ---- Grouping and counting figures (5)
def nine_fig(draws):
    b = ""
    for i, fn in enumerate(draws):
        x = 15 + i * 56
        b += fn(x + 26, 46) + lab(x + 26, 90, str(i + 1))
    return svg(520, 104, b)
G45 = [
    lambda x, y: poly([(x - 12, y + 20), (x + 12, y + 20), (x, y - 22)]),                                    # 1 tall triangle, apex up (V)
    lambda x, y: poly([(x - 20, y + 14), (x + 8, y + 14), (x + 20, y - 14), (x - 8, y - 14)]),                # 2 parallelogram (none)
    lambda x, y: poly([(x - 20, y - 12), (x + 4, y - 12), (x + 20, y), (x + 4, y + 12), (x - 20, y + 12)]),   # 3 house pointing right (H)
    lambda x, y: poly([(x - 14, y - 20), (x + 14, y - 9), (x + 14, y + 9), (x - 14, y + 20)]),               # 4 trapezium on its side (H)
    lambda x, y: poly([(x - 14, y + 20), (x + 14, y + 20), (x + 14, y - 4), (x, y - 20), (x - 14, y - 4)]),  # 5 house, roof up (V)
    lambda x, y: poly([(x - 20, y + 18), (x + 22, y + 18), (x - 10, y - 18)]),                                 # 6 scalene triangle (none)
    lambda x, y: poly([(x - 20, y + 14), (x + 20, y + 14), (x + 9, y - 14), (x - 9, y - 14)]),                # 7 trapezium, wide side down (V)
    lambda x, y: poly([(x - 20, y - 14), (x + 8, y - 20), (x + 20, y + 16), (x - 14, y + 8)]),                # 8 uneven four-sided (none)
    lambda x, y: poly([(x - 20, y - 12), (x + 22, y), (x - 20, y + 12)]),                                     # 9 tall triangle pointing right (H)
]
add(GR, "Group the nine figures into three classes on the basis of identical properties.",
    ["1, 6, 9; 2, 4, 7; 3, 5, 8", "1, 5, 9; 3, 4, 7; 2, 6, 8", "1, 5, 7; 3, 4, 9; 2, 6, 8", "1, 4, 7; 3, 5, 9; 2, 6, 8"],
    "Why: the shapes do not split into threes by their sides (there are three triangles but four four-sided figures and two five-sided), so look at symmetry. "
    "A standing (up-down) line of symmetry only: 1, 5, 7 (tall triangle, house, trapezium standing upright). "
    "A lying (left-right) line of symmetry only: 3, 4, 9 (the same kinds of shapes turned on their side). "
    "No line of symmetry at all: 2, 6, 8 (parallelogram, uneven triangle, uneven four-sided figure). Answer: 1, 5, 7; 3, 4, 9; 2, 6, 8. "
    "Grew from: 2025 Q10, Q11, Q23, Q46 (group nine figures). Try in turn: sides, lines inside, regions, curved or straight, open or closed, symmetry.",
    k="fig", a=2, f=nine_fig(G45))

def path(d): return '<path d="%s"/>' % d
G46 = [
    lambda x, y: ring(x, y, 19),                                                                              # 1 closed
    lambda x, y: path("M%g %g A19 19 0 1 0 %g %g" % (x + 13, y - 14, x + 13, y + 14)),                        # 2 open arc
    lambda x, y: path("M%g %g C%g %g %g %g %g %g C%g %g %g %g %g %g C%g %g %g %g %g %g C%g %g %g %g %g %g Z" % (
        x, y, x + 8, y - 14, x + 22, y - 14, x + 22, y, x + 22, y + 14, x + 8, y + 14, x, y,
        x - 8, y - 14, x - 22, y - 14, x - 22, y, x - 22, y + 14, x - 8, y + 14, x, y)),                       # 3 figure of eight (crossing)
    lambda x, y: poly([(x - 22, y + 12), (x - 8, y - 14), (x + 6, y + 12), (x + 20, y - 14)], False),         # 4 zig-zag (open)
    lambda x, y: poly([(x, y - 22), (x + 16, y), (x, y + 22), (x - 16, y)]),                                  # 5 rhombus (closed)
    lambda x, y: poly([(x - 20, y - 16), (x + 20, y + 16), (x + 20, y - 16), (x - 20, y + 16)]),              # 6 bow-tie (crossing)
    lambda x, y: poly([(round(x + 22 * math.cos(math.radians(-90 + 144 * i)), 1), round(y + 22 * math.sin(math.radians(-90 + 144 * i)), 1)) for i in range(5)]),  # 7 star (crossing)
    lambda x, y: path("M%g %g L%g %g A18 18 0 0 0 %g %g Z" % (x - 8, y - 18, x - 8, y + 18, x - 8, y - 18)),   # 8 D shape (closed)
    lambda x, y: poly([(x - 16, y - 18), (x - 16, y + 16), (x + 16, y + 16), (x + 16, y - 18)], False),       # 9 cup (open)
]
add(GR, "Divide the nine figures into three groups of three, each group sharing one common property.",
    ["1, 5, 8; 2, 4, 9; 3, 6, 7", "1, 2, 3; 4, 6, 7; 5, 8, 9", "1, 5, 6; 2, 4, 9; 3, 7, 8", "1, 3, 8; 2, 4, 9; 5, 6, 7"],
    "Why: look at how each figure is drawn. Closed, with no line crossing another: 1, 5, 8 (circle, rhombus, D shape). "
    "Open, with free ends: 2, 4, 9 (arc, zig-zag, cup). Closed, with lines crossing each other: 3, 6, 7 (figure of eight, bow-tie, star). "
    "Answer: 1, 5, 8; 2, 4, 9; 3, 6, 7. The curved and straight figures are mixed in every group, so 'curved or straight' is not the rule here. "
    "Grew from: 2025 Q10, Q11, Q23, Q46 (group nine figures, five questions in 2025). Open or closed is one of the first things to test.",
    k="fig", a=0, f=nine_fig(G46))

b = rect(20, 15, 200, 100) + line(20, 15, 220, 115) + line(220, 15, 20, 115) + line(120, 15, 120, 115)
b += tx(14, 12, "A", 11) + tx(226, 12, "B", 11) + tx(226, 122, "C", 11) + tx(14, 122, "D", 11)
F47 = svg(240, 130, b)
add(GR, "How many triangles are there in the figure? (A rectangle ABCD with both its diagonals and a line joining the middles of AB and DC.)",
    ["12", "8", "10", "14"],
    "Why: call the middles of AB and DC E and F, and the centre O (where all three inside lines meet). Count by size. "
    "Smallest: AEO, EBO, DFO, FCO on the long sides, and BOC, AOD on the short sides: 6. "
    "Two small ones joined: AOB (AEO + EBO) and DOC (DFO + FCO): 2. "
    "Half the rectangle, cut by a diagonal: ABC, BCD, CDA, DAB: 4. Total 6 + 2 + 4 = 12. "
    "Grew from: 2021 Q8 (number of triangles) and 2021 Q49 (rectangles). Name the points and list the triangles; never count by eye.",
    k="fig", a=0, f=F47)

b = ""
cx, cy, R, r0 = 100, 75, 62, 16
b += ring(cx, cy, R) + ring(cx, cy, r0)
for i in range(5):
    a = math.radians(-90 + 72 * i)
    b += line(round(cx + r0 * math.cos(a), 1), round(cy + r0 * math.sin(a), 1), round(cx + R * math.cos(a), 1), round(cy + R * math.sin(a), 1))
F48 = svg(200, 150, b)
add(GR, "A wheel has a small hub in the middle and five spokes that divide the rest of the wheel into five parts. "
        "What is the minimum number of colours needed to colour the hub and the five parts so that no two parts sharing a boundary line have the same colour?",
    ["4", "3", "5", "2"],
    "Why: the five outer parts go round in a ring, each touching the two next to it. A ring of five (an odd number) cannot be coloured with two colours "
    "taking turns (the fifth part would touch the first in the same colour), so the ring needs 3. "
    "The hub touches all five parts, so it needs a fourth colour. Total 4. "
    "(With six spokes the ring would need only 2, and the total would be 3.) "
    "Grew from: 2021 Q27 (minimum colours so that no two neighbours match). Rule: odd ring 3, even ring 2, plus one for a part touching the whole ring.",
    k="fig", a=0, f=F48)

b = rect(20, 15, 120, 120) + line(80, 15, 80, 135) + line(20, 75, 140, 75)
b += poly([(80, 15), (140, 75), (80, 135), (20, 75)]) + rect(50, 45, 60, 60)
F49 = svg(160, 150, b)
add(GR, "How many squares are there in the figure?",
    ["11", "10", "9", "7"],
    "Why: count by size. The big outer square: 1. The four quarters made by the two middle lines: 4. "
    "The tilted square (the diamond joining the middles of the sides): 1. The middle square inside the diamond: 1. "
    "The two middle lines cut that middle square into four small squares: 4. Total 1 + 4 + 1 + 1 + 4 = 11. "
    "Trap: 7 forgets the four small squares in the middle; 10 misses the diamond. "
    "Grew from: 2021 Q8, Q26, Q49 (counting triangles, rhombuses, rectangles). List by size, largest first.",
    k="fig", a=0, f=F49)

# ---- Embedded figures (1)
def tri_up(x, y, cut):      # triangle base 60, height 60, top at (x, y); vertical median; flat line at depth cut (0..60) across
    b = poly([(x, y), (x - 30, y + 60), (x + 30, y + 60)]) + line(x, y, x, y + 60)
    if cut: b += line(x - cut / 2, y + cut, x + cut / 2, y + cut)
    return b
def tri_down(x, y, cut):
    b = poly([(x - 30, y), (x + 30, y), (x, y + 60)]) + line(x, y, x, y + 60)
    w = (60 - cut) / 2
    b += line(x - w, y + cut, x + w, y + cut)
    return b
b = lab(150, 48, "(X)") + poly([(190, 63), (250, 63), (235, 33), (205, 33)])
b += line(10, 90, 510, 90, True)
opts = [lambda x, y: tri_up(x, y, 40), lambda x, y: tri_down(x, y, 30),
        lambda x, y: poly([(x, y), (x - 30, y + 60), (x + 30, y + 60)]) + line(x, y, x, y + 60) + line(x - 15, y + 30, x, y + 30),
        lambda x, y: tri_up(x, y, 30)]
for i, fn in enumerate(opts):
    x = 65 + i * 125
    b += fn(x, 108) + lab(x, 188, "(%d)" % (i + 1))
F50 = svg(520, 200, b)
add(EM, "Which answer figure contains the figure (X) as its part (same size, same way up)?",
    ["1", "2", "3", "4"],
    "Why: (X) is a trapezium with the long side (60) at the bottom, the short side (30) at the top, and a height of 30. "
    "In (4) the flat line cuts the triangle halfway down, where it is 30 wide: the lower part is exactly (X), with the middle line running through it. "
    "In (1) the flat line is lower, so the trapezium below it is too flat. In (2) the triangle is upside down, so its trapezium has the long side at the top. "
    "In (3) the flat line stops at the middle line, so there is no full top side. "
    "Grew from: 2025 Q12 and Q13 (which figure hides (X), twice in 2025). Match size and the way the figure faces, not only the shape.",
    k="fig", a=3, f=F50)

# ================================================================ MATHEMATICS (50)
# ---- Arithmetic (26)
add(ARI, "A contractor undertook to build a road 6 km long in 150 days and employed 70 men. After 50 days he found that only 1.5 km of the road had been built. "
         "How many more men must he employ to finish the work on time?",
    ["35", "105", "70", "30"],
    "Why: 70 men in 50 days built 1.5 km, that is 3,500 man-days for 1.5 km. The rest, 4.5 km, needs 3 × 3,500 = 10,500 man-days in the 100 days left: "
    "10,500 ÷ 100 = 105 men. He has 70, so 35 more. Trap: 105 is the total, not the extra men. "
    "Grew from: 2025 Q53, Q73, Q77, Q83 (time and work, four times in 2025). Work = men × days; compare work done with work left.",
    calc="4.5*70*50/1.5/100-70")
add(ARI, "2 men and 3 boys can do a piece of work in 10 days, while 3 men and 2 boys can do it in 8 days. In how many days can 2 men and 1 boy do it?",
    ["12½", "10", "15", "11"],
    "Why: the work is the same, so 10(2m + 3b) = 8(3m + 2b): 20m + 30b = 24m + 16b, 14b = 4m, so 1 man = 3.5 boys. "
    "Work = 10 × (7 + 3) = 100 boy-days. 2 men and 1 boy = 7 + 1 = 8 boys. Days = 100 ÷ 8 = 12½. "
    "Grew from: 2025 Q53 and Q73 (time and work). Turn everyone into one kind of worker first.",
    calc="100/8")
add(ARI, "A can do a piece of work in 12 days. He works alone for 4 days; then B joins him and together they finish the rest in 5 days. In how many days can B alone do the whole work?",
    ["20", "12", "15", "30"],
    "Why: in 4 days A does 4/12 = 1/3, so 2/3 is left. A and B together do 2/3 in 5 days, that is 2/15 a day. B = 2/15 − 1/12 = (8 − 5)/60 = 1/20. B alone: 20 days. "
    "Grew from: 2025 Q77 and Q83 (work shared by people). Next: B leaves before the end (the same steps, backwards).",
    calc="1/(2/15-1/12)")
add(ARI, "A shopkeeper marks his goods above the cost price. He allows a discount of 10% and still gains 17%. By what per cent above the cost price did he mark his goods?",
    ["30%", "27%", "17%", "20%"],
    "Why: take the cost as 100. He sells at 117. That is 90% of the marked price, so marked price = 117 ÷ 0.9 = 130: 30% above cost. "
    "Trap: 27% simply adds 17 and 10. "
    "Grew from: 2025 Q72 and Q89 (profit and loss) and 2021 Q59. Rule: S.P. = M.P. × (1 − discount%) = C.P. × (1 + gain%).",
    calc="117/0.9-100")
add(ARI, "If the five-digit number 653xy is divisible by 80, what is the value of x + y?",
    ["6", "4", "2", "8"],
    "Why: 80 = 16 × 5, and a number divisible by 80 ends in 0, so y = 0. Then 653x0 ÷ 10 = 653x must be divisible by 8, "
    "so the last three digits 53x must be divisible by 8: only 536 works (536 = 8 × 67). x = 6, and x + y = 6. "
    "Grew from: 2025 Q56, Q70, Q100 (number system, the biggest arithmetic family of 2025). The book form asks 653xy by 90 (x + y = 4): know both.",
    calc="6+0")
add(ARI, "When a number is divided by 36, the remainder is 19. What will be the remainder when the same number is divided by 12?",
    ["7", "19", "3", "1"],
    "Why: the number is 36k + 19. 36k is a multiple of 12, so only 19 matters: 19 = 12 + 7, remainder 7. "
    "This works because 12 divides 36. Trap: 19 cannot be a remainder for 12. "
    "Grew from: 2025 Q70 and Q100 (remainders). Rule: if the second divisor is a factor of the first, divide the first remainder again.",
    calc="19%12")
add(ARI, "What least number must be subtracted from 1936 so that the result, when divided by 9, 10 and 15, leaves the same remainder 7 in each case?",
    ["39", "46", "7", "29"],
    "Why: the result must be (a multiple of L.C.M.(9, 10, 15) = 90) + 7. 1936 − 7 = 1929, and 1929 = 90 × 21 + 39. Taking away 39 gives 1897 = 90 × 21 + 7. "
    "Check: 1897 ÷ 9 = 210 rem 7, ÷ 10 = 189 rem 7, ÷ 15 = 126 rem 7. Trap: 46 = 39 + 7 also takes the remainder away. "
    "Grew from: 2025 Q56, Q79 and Q84 (least number to subtract, L.C.M. with remainders): two families in one question.",
    calc="(1936-7)%90")
add(ARI, "What is the remainder when 2³¹ is divided by 5?",
    ["1", "2", "3", "4"],
    "Why: powers of 2 leave remainders 2, 4, 3, 1 when divided by 5, and then repeat (2⁴ = 16 leaves 1). 31 = 4 × 7 + 3, so 2³¹ leaves the same as 2³ = 8, that is 3. "
    "Grew from: 2025 Q100 and Q71 (number system). The same cycle gives unit digits: 2, 4, 8, 6.",
    calc="(2**31)%5", a=2)
add(ARI, "What is the H.C.F. of 9/10, 12/25, 18/35 and 21/40?",
    ["3/1400", "3/5", "252/5", "1/1400"],
    "Why: H.C.F. of fractions = H.C.F. of the numerators ÷ L.C.M. of the denominators. H.C.F.(9, 12, 18, 21) = 3. L.C.M.(10, 25, 35, 40) = 1400. Answer 3/1400. "
    "Trap: 252/5 is the L.C.M. the other way round (L.C.M. of numerators 252 ÷ H.C.F. of denominators 5). "
    "Grew from: 2021 Q53 and 2025 Q61, Q79, Q84 (H.C.F. and L.C.M., four times). Remember the cross: H.C.F. on top for H.C.F.",
    calc="3/1400")
add(ARI, "Two numbers are in the ratio 15 : 11 and their H.C.F. is 13. What is the sum of the two numbers?",
    ["338", "26", "312", "364"],
    "Why: the numbers are 15 × 13 = 195 and 11 × 13 = 143 (15 and 11 share no factor, so 13 is the whole H.C.F.). Sum = 338. "
    "Shortcut: (15 + 11) × 13 = 338. "
    "Grew from: 2021 Q53 and 2025 Q61, Q79 (H.C.F. and L.C.M.). Next: their L.C.M. = 15 × 11 × 13 = 2145.",
    calc="(15+11)*13")
add(ARI, "In a 200 m race, A beats B by 35 m or by 7 seconds. What is A's time for the race?",
    ["33 seconds", "40 seconds", "35 seconds", "28 seconds"],
    "Why: B runs the last 35 m in 7 seconds, so B's speed = 5 m/s and B's time for 200 m = 40 s. A finishes 7 seconds earlier: 33 s. "
    "Trap: 40 s is B's time. "
    "Grew from: 2025 Q60 and Q65 (races). Rule: the 'metres or seconds' gap gives the loser's speed.",
    calc="200/(35/7)-7")
add(ARI, "Two runners start together from the same point on a circular track 360 m long and run in opposite directions at 7 m/s and 5 m/s. After how many seconds will they first meet?",
    ["30", "180", "60", "36"],
    "Why: running towards each other, together they cover 7 + 5 = 12 m every second. They meet when together they have covered one full round: 360 ÷ 12 = 30 s. "
    "Trap: 180 s uses the difference (2 m/s), which is for the same direction. "
    "Grew from: 2025 Q60 and Q65 (races) and 2025 Q54 (speed). Opposite directions: add speeds; same direction: subtract.",
    calc="360/12")
add(ARI, "A runs 400 m in 80 seconds and B runs it in 100 seconds. If they start together, how far behind A is B when A finishes the race?",
    ["80 m", "20 m", "100 m", "64 m"],
    "Why: B's speed = 400 ÷ 100 = 4 m/s. In A's 80 seconds B runs 4 × 80 = 320 m. B is 400 − 320 = 80 m behind. A beats B by 80 m (or by 20 seconds). "
    "Trap: 20 is the gap in seconds, not metres. "
    "Grew from: 2025 Q60 and Q65 (races: beat by metres or seconds).",
    calc="400-400/100*80")
add(ARI, "A man has some hens and some cows. The total number of heads is 48 and the total number of feet is 140. How many hens are there?",
    ["26", "22", "24", "28"],
    "Why: if all 48 were hens there would be 96 feet. The extra 140 − 96 = 44 feet come from cows, 2 extra each: 22 cows. Hens = 48 − 22 = 26. "
    "Trap: 22 is the number of cows. "
    "Grew from: 2025 Q75 (hens, goats, camels and keepers: feet more than heads by n).",
    calc="48-(140-96)/2")
add(ARI, "0.0036 × 0.00025 written in standard form is:",
    ["9 × 10⁻⁷", "9 × 10⁻⁶", "9 × 10⁻⁸", "0.9 × 10⁻⁷"],
    "Why: 36 × 25 = 900. Decimal places: 4 + 5 = 9. So the product is 900 × 10⁻⁹ = 9 × 10⁻⁷. "
    "(0.9 × 10⁻⁷ is not in standard form and is ten times too small.) "
    "Grew from: 2018 Q54, 2021 Q54 (decimals and powers). Count decimal places, multiply as whole numbers, then fix the point.",
    nocalc=True)
add(ARI, "0.68 (recurring) + 0.73 (recurring) = ?  (The bar is over both digits: 0.6̄8̄ + 0.7̄3̄.)",
    ["1.4̄2̄ (1.4242...)", "1.4̄1̄ (1.4141...)", "0.1̄4̄1̄ (0.141141...)", "None of these"],
    "Past question (2021 Q56), asked again. Why: a two-digit block under a bar is that block over 99. 0.6̄8̄ = 68/99 and 0.7̄3̄ = 73/99. "
    "Sum = 141/99 = 1 + 42/99 = 1.4242... = 1.4̄2̄. "
    "Trap: 1.41 adds the decimals as if they stopped (0.68 + 0.73).",
    nocalc=True, src="2021 Q56")
add(ARI, "The H.C.F. of 65 and 117 can be written in the form 65m − 117. What is the value of m?",
    ["1", "2", "3", "4"],
    "Why: by Euclid's division, 117 = 65 × 1 + 52, 65 = 52 × 1 + 13, 52 = 13 × 4. H.C.F. = 13. "
    "65m − 117 = 13 gives 65m = 130, m = 2. "
    "Grew from: 2015 Q52, Q53, Q57 (real numbers: Euclid's lemma, H.C.F. × L.C.M., irrational numbers).",
    calc="(13+117)/65", a=1)
add(ARI, "The average of seven consecutive natural numbers is 33. What is the largest of these numbers?",
    ["36", "33", "39", "37"],
    "Why: for consecutive numbers the average is the middle one, so 33 is the 4th of seven. The numbers are 30, 31, 32, 33, 34, 35, 36. Largest 36. "
    "Grew from: 2025 Q68 (averages). For consecutive even or odd numbers the middle is still the average; the steps are 2.",
    calc="33+3")
add(ARI, "A man gave 1/4 of his money to his wife and 1/3 of the remaining to his son. He then gave Rs 6,000 to his daughter and was left with Rs 9,000. How much money did he have at first?",
    ["Rs 30,000", "Rs 24,000", "Rs 36,000", "Rs 27,000"],
    "Why: after the wife, 3/4 is left. The son takes 1/3 of that = 1/4 of the whole, leaving 3/4 − 1/4 = 1/2. "
    "Half the money = 6,000 + 9,000 = 15,000, so the whole = Rs 30,000. "
    "Grew from: 2025 Q51 and Q87 (fractions of what is left). Trap: 1/3 is of the remainder, not of the whole.",
    calc="(6000+9000)*2")
add(ARI, "What is the compound interest on Rs 16,000 for 6 months at 20% per annum, compounded quarterly?",
    ["Rs 1,640", "Rs 1,600", "Rs 1,680", "Rs 3,200"],
    "Why: quarterly means the rate is 20 ÷ 4 = 5% for each quarter, and 6 months = 2 quarters. Amount = 16,000 × 1.05 × 1.05 = 17,640. C.I. = 1,640. "
    "Trap: 1,600 is simple interest. "
    "Grew from: 2025 Q78, Q90 and 2018/2021 Q60 (interest). Half-yearly: halve the rate, double the time; quarterly: quarter the rate, four times the time.",
    calc="16000*1.05**2-16000")
add(ARI, "A starts a business with Rs 45,000. After 3 months B joins him with Rs 60,000. If the profit at the end of the year is Rs 35,000, what is B's share?",
    ["Rs 17,500", "Rs 20,000", "Rs 15,000", "Rs 21,000"],
    "Why: share by money × months. A: 45,000 × 12 = 5,40,000. B: 60,000 × 9 = 5,40,000. Equal, so each gets 35,000 ÷ 2 = 17,500. "
    "Trap: 20,000 shares by money only (45 : 60 = 3 : 4). "
    "Grew from: 2025 Q63 and Q81 (partnership: a partner joining later).",
    calc="35000/2")
add(ARI, "In a school, the number of girls is 4 times the number of boys. Which of the following can be the total number of students?",
    ["45", "42", "44", "46"],
    "Why: if there are b boys, there are 4b girls, so the total is 5b: a multiple of 5. Only 45 is a multiple of 5 (9 boys, 36 girls). "
    "Grew from: 2025 Q92 (ratio and proportion) and 2018/2021 Q68 (proportionals). Rule: total of a ratio a : b is always a multiple of a + b.",
    nocalc=True)
add(ARI, "Simplify: (387 × 387 × 387 + 113 × 113 × 113) ÷ (387 × 387 − 387 × 113 + 113 × 113)",
    ["500", "274", "400", "600"],
    "Why: a³ + b³ = (a + b)(a² − ab + b²). So the expression is a + b = 387 + 113 = 500. "
    "Trap: 274 is a − b (that would be for a³ − b³ over a² + ab + b²). "
    "Grew from: 2015 Q55, 2018 Q55 and 2021 Q55 (identities with big numbers). Look for the identity before you multiply.",
    calc="(387**3+113**3)/(387**2-387*113+113**2)")
add(ARI, "A man goes up a hill at 30 km/h and comes down the same road at 45 km/h. What is his average speed for the whole journey?",
    ["36 km/h", "37.5 km/h", "40 km/h", "35 km/h"],
    "Why: for the same distance both ways, average speed = 2ab ÷ (a + b) = 2 × 30 × 45 ÷ 75 = 36 km/h. "
    "Trap: 37.5 is the plain average of 30 and 45; he spends longer on the slow part, so the true average is lower. "
    "Grew from: 2025 Q54 and Q64 (speed and time) and 2018/2021 Q62.",
    calc="2*30*45/75")
add(ARI, "Find the value of 1/(3 × 7) + 1/(7 × 11) + 1/(11 × 15) + ... + 1/(39 × 43).",
    ["10/129", "40/129", "10/43", "1/129"],
    "Why: each term 1/(a(a + 4)) = (1/4)(1/a − 1/(a + 4)). Adding them, the middle parts cancel: (1/4)(1/3 − 1/43) = (1/4)(40/129) = 10/129. "
    "Trap: 40/129 forgets the 1/4 in front. "
    "Grew from: 2018 Q51 and 2021 Q51 (telescoping sums, the first question of both papers). Gap 4 means divide by 4.",
    calc="(1/4)*(1/3-1/43)")
add(ARI, "If x = 3 + 2√2, what is the value of x² + 1/x²?",
    ["34", "36", "6", "17"],
    "Why: 1/x = 1/(3 + 2√2) = (3 − 2√2)/(9 − 8) = 3 − 2√2. So x + 1/x = 6, and x² + 1/x² = (x + 1/x)² − 2 = 36 − 2 = 34. "
    "Trap: 36 forgets to take away 2. "
    "Grew from: 2025 Q76, Q80, Q86, Q93 (surds and indices, four times in 2025). Rationalise first; the √2 parts cancel.",
    calc="(3+2*2**0.5)**2+(3+2*2**0.5)**-2")

# ---- Algebra (10)
add(ALG, "For what value of k are 2k + 1, 13 and 5k − 3 three consecutive terms of an A.P.?",
    ["4", "3", "5", "2"],
    "Why: in an A.P. the middle term is the average of its neighbours: 2 × 13 = (2k + 1) + (5k − 3). So 26 = 7k − 2, k = 4. "
    "Check: the terms are 9, 13, 17, common difference 4. "
    "Grew from: 2018 Q75 (which list is an A.P.). Rule: a, b, c are in A.P. when 2b = a + c.",
    calc="28/7")
add(ALG, "How many two-digit numbers are divisible by 7?",
    ["13", "14", "12", "15"],
    "Why: the two-digit multiples of 7 run 14, 21, ..., 98, an A.P. with a = 14 and d = 7. 98 = 14 + (n − 1) × 7 gives n − 1 = 12, n = 13. "
    "Trap: 14 counts 7 too, which has one digit. "
    "Grew from: 2015 Q64, 2018 Q74, Q76 and 2021 Q74 (terms of an A.P.). Shortcut: 98 ÷ 7 − 1 = 13.",
    calc="(98-14)/7+1")
add(ALG, "If the determinant |2x 5; 8 x| (first row 2x, 5; second row 8, x) is equal to the determinant |6 −2; 7 3|, what is the value of x?",
    ["±6", "±4", "±3", "6 only"],
    "Why: left = 2x × x − 5 × 8 = 2x² − 40. Right = 6 × 3 − (−2) × 7 = 18 + 14 = 32. So 2x² = 72, x² = 36, x = ±6. "
    "Trap: '6 only' forgets the negative root; ±4 comes from 18 − 14 (a sign slip). "
    "Grew from: 2018 Q69-70 and 2021 Q69-70 (matrices and determinants, the same slots in both papers).",
    nocalc=True)
add(ALG, "If set A has 3 elements and set B has 6 elements, what is the least possible number of elements in A ∪ B?",
    ["6", "9", "3", "18"],
    "Why: A ∪ B is smallest when A lies inside B, so all of A's elements are already in B: n(A ∪ B) = 6. "
    "It is largest (9) when A and B have nothing in common. 18 = 3 × 6 is the number of pairs in A × B. "
    "Grew from: 2018 Q78, Q83 and 2021 Q78, Q83 (sets, the same slots in both papers). Rule: n(A ∪ B) = n(A) + n(B) − n(A ∩ B).",
    calc="6")
add(ALG, "How many terms of the A.P. 9, 17, 25, ... must be taken to give a sum of 636?",
    ["12", "11", "13", "10"],
    "Why: Sₙ = (n/2)(2a + (n − 1)d) = (n/2)(18 + 8n − 8) = n(4n + 5). n(4n + 5) = 636. Try n = 12: 12 × 53 = 636. Yes. "
    "Grew from: 2021 Q75, Q76, Q77 and 2018 Q77 (sum of an A.P.). In the exam, put the options into Sₙ.",
    calc="12*(4*12+5)/53")
add(ALG, "What is the nature of the roots of the quadratic equation 2x² − 6x + 7 = 0?",
    ["No real roots", "Two equal real roots", "Two distinct real roots", "Two distinct rational roots"],
    "Why: discriminant D = b² − 4ac = 36 − 4 × 2 × 7 = 36 − 56 = −20. D is negative, so there are no real roots. "
    "Rule: D > 0 two distinct real roots (rational if D is a perfect square), D = 0 two equal roots, D < 0 no real roots. "
    "Grew from: 2015 Q65, 2018 Q72 and 2021 Q72 (discriminant, the same slot twice).",
    nocalc=True)
add(ALG, "If a pair of linear equations is given by a₁x + b₁y + c₁ = 0 and a₂x + b₂y + c₂ = 0 where a₁/a₂ = b₁/b₂ ≠ c₁/c₂ then:",
    ["The pair of linear equation is inconsistent", "The pair of linear equation is consistent",
     "The pair of linear equation is independent", "The pair of linear equation is dependent"],
    "Past question (2021 Q73), asked again. Why: equal ratios of x and y but not of the constants mean parallel lines. "
    "They never meet, so there is no solution: inconsistent. "
    "Family: a₁/a₂ ≠ b₁/b₂ one solution (consistent, lines cross); all three equal, infinitely many (dependent, lines coincide).",
    nocalc=True, src="2021 Q73")
add(ALG, "For which values of k does the pair of equations kx + 2y = 5 and 3x + y = 1 have a unique solution?",
    ["k ≠ 6", "k = 6", "k ≠ 3", "k = 3/2"],
    "Why: a unique solution needs a₁/a₂ ≠ b₁/b₂: k/3 ≠ 2/1, so k ≠ 6. (At k = 6 the lines are parallel: 6/3 = 2/1 but 5/1 ≠ 2, so no solution.) "
    "Grew from: 2018 Q71, Q73 and 2021 Q71, Q73 (pairs of linear equations, the same slots in both papers).",
    nocalc=True)
add(ALG, "If 3^(x − 1) + 3^(x + 1) = 90, what is the value of x?",
    ["3", "2", "4", "9"],
    "Why: take 3^(x − 1) out: 3^(x − 1)(1 + 9) = 90, so 3^(x − 1) = 9 = 3², x − 1 = 2, x = 3. "
    "Check: 3² + 3⁴ = 9 + 81 = 90. "
    "Grew from: 2021 Q65 and 2025 Q67 (equations with powers). Take the smallest power out as a common factor.",
    calc="3")
add(ALG, "If n is an odd natural number, then n² − 1 is always divisible by which largest number?",
    ["8", "16", "6", "3"],
    "Why: n² − 1 = (n − 1)(n + 1), the product of two even numbers next to each other; one of them is a multiple of 4, so the product is a multiple of 8. "
    "Check: n = 3 gives 8, so no number larger than 8 can always divide it (and 16 fails). "
    "Grew from: 2021 Q66 (6n² + 6n always divisible by 12). Test the smallest case: it caps the answer.",
    nocalc=True)

# ---- Mensuration (3)
add(MEN, "If the height of a cone is doubled and the radius of its base is halved, its volume becomes:",
    ["Half of the original", "Double the original", "The same as the original", "One-fourth of the original"],
    "Why: V = (1/3)πr²h. New volume = (1/3)π(r/2)²(2h) = (1/3)πr²h × (1/4) × 2 = V/2. The radius counts twice (it is squared), the height once. "
    "Grew from: 2015 Q87, Q88 and 2021 Q88 (cone and cylinder). Next: the same change in a cylinder (also half).",
    nocalc=True)
add(MEN, "A cone of height 24 cm and base radius 6 cm is melted and recast into a solid sphere. What is the radius of the sphere?",
    ["6 cm", "12 cm", "8 cm", "3 cm"],
    "Why: the volume stays the same. Cone = (1/3)π × 36 × 24 = 288π. Sphere = (4/3)πr³ = 288π gives r³ = 216, r = 6 cm. "
    "Grew from: 2015 Q90 and 2018 Q86 (melt and recast). π cancels: never put in 22/7.",
    calc="(288*3/4)**(1/3)")
add(MEN, "What is the total surface area of a cuboid 10 cm long, 8 cm wide and 5 cm high?",
    ["340 cm²", "400 cm²", "170 cm²", "260 cm²"],
    "Why: T.S.A. = 2(lb + bh + hl) = 2(80 + 40 + 50) = 2 × 170 = 340 cm². "
    "Trap: 170 forgets the 2 (each face has a twin opposite it); 400 is the volume. "
    "Grew from: 2015 Q86, Q89, Q91, Q92 (cuboid and cube, four questions in 2015).",
    calc="2*(10*8+8*5+5*10)")

# ---- Statistics and probability (11)
add(STP, "The mean of 5, 9, x, 13, 7 and 11 is 10. What is the value of x?",
    ["15", "10", "9", "12"],
    "Why: six numbers with mean 10 add up to 60. 5 + 9 + 13 + 7 + 11 = 45, so x = 60 − 45 = 15. "
    "Grew from: 2018 Q96 and 2021 Q95, Q96, Q98 (mean, three questions in 2021). Mean × count = total.",
    calc="60-45")
add(STP, "The mean of six numbers is 8. When a seventh number is added, the mean of the seven numbers becomes 9. What is the seventh number?",
    ["15", "9", "17", "1"],
    "Why: total of six = 6 × 8 = 48. Total of seven = 7 × 9 = 63. Seventh number = 63 − 48 = 15. "
    "Grew from: 2021 Q95, Q96 and Q98 (mean). Always work with totals: mean × count.",
    calc="7*9-6*8")
add(STP, "Three coins are tossed together. What is the probability that heads and tails come alternately (HTH or THT)?",
    ["1/4", "1/8", "3/8", "1/2"],
    "Why: 2³ = 8 equally likely outcomes. Alternating: HTH and THT, 2 of them. 2/8 = 1/4. "
    "Trap: 3/8 is 'exactly two heads' (HHT, HTH, THH). "
    "Grew from: 2018 Q81 and 2021 Q90 (coins). List all eight outcomes when in doubt: HHH, HHT, HTH, HTT, THH, THT, TTH, TTT.",
    calc="2/8")
add(STP, "What is the probability that a non-leap year, chosen at random, has 53 Sundays or 53 Mondays?",
    ["2/7", "1/7", "3/7", "4/7"],
    "Why: 365 days = 52 weeks + 1 extra day. That one day is a Sunday (1 case in 7) or a Monday (1 case in 7), and it cannot be both. 1/7 + 1/7 = 2/7. "
    "Trap: 3/7 is the answer for a leap year (two extra days: Sat-Sun, Sun-Mon, Mon-Tue). "
    "Grew from: 2021 Q80 (53 Sundays).",
    calc="2/7")
add(STP, "What is the sum of the deviations of the numbers 4, 7, 9, 12 and 18 from their mean?",
    ["0", "10", "50", "1"],
    "Why: the mean is 50 ÷ 5 = 10. Deviations: −6, −3, −1, +2, +8. Their sum is 0. This is true for every set of numbers: the mean is the balance point. "
    "Grew from: 2018 Q99, Q100 and 2021 Q97, Q99 (dispersion). Sum of deviations from the mean is always 0; the sum of their squares is the smallest possible.",
    calc="(4+7+9+12+18)-5*10")
add(STP, "A letter of the English alphabet is chosen at random. What is the probability that it is one of the letters of the word BHUBANESWAR?",
    ["9/26", "11/26", "5/13", "7/26"],
    "Why: count the different letters in BHUBANESWAR: B, H, U, A, N, E, S, W, R = 9 (B and A come twice but count once). Probability 9/26. "
    "Trap: 11/26 counts all 11 letters, repeats included. "
    "Grew from: 2018 Q89 and 2021 Q89 (a letter from a word). Twist: here the letter comes from the alphabet, so repeats do not count.",
    calc="9/26")
add(STP, "Marks of 25 students: 10 marks (3 students), 20 marks (9 students), 30 marks (5 students), 40 marks (6 students), 50 marks (2 students). What is the median mark?",
    ["30", "20", "25", "40"],
    "Why: 25 students, so the median is the 13th mark. Running totals: 3 (10 marks), 12 (20 marks), 17 (30 marks). The 13th student is in the 30 group. Median = 30. "
    "Trap: 20 is the mode (the mark most students got). "
    "Grew from: 2015 Q95, 2018 Q97, Q98 and 2021 Q100 (median and mode).",
    calc="30")
add(STP, "The arithmetic mean of two positive numbers is 10 and their geometric mean is 8. What is the larger number?",
    ["16", "12", "18", "4"],
    "Why: A.M. 10 means a + b = 20. G.M. 8 means ab = 64. Two numbers with sum 20 and product 64: 16 and 4. The larger is 16. "
    "Grew from: 2018 Q94 and 2021 Q94 (G.M., the same slot twice). G.M. of a and b = √(ab); it is never more than the A.M.",
    calc="16")
add(STP, "Two dice are thrown together. What is the probability that the number on the first die is greater than the number on the second?",
    ["5/12", "1/2", "7/12", "1/6"],
    "Why: of the 36 outcomes, 6 are doublets. The other 30 split evenly: first greater in 15, second greater in 15. 15/36 = 5/12. "
    "Trap: 1/2 forgets the doublets; 7/12 is 'first greater or equal' (21/36). "
    "Grew from: 2015 Q99, 2018 Q80, Q92 and 2021 Q92 (two dice).",
    calc="15/36")
add(STP, "A coin is tossed 200 times and heads comes up 112 times. What is the empirical probability of getting a tail?",
    ["11/25", "14/25", "1/2", "88/112"],
    "Why: tails came 200 − 112 = 88 times. Empirical probability = 88/200 = 11/25. "
    "Trap: 1/2 is the theoretical probability, not the one from the trials. "
    "Grew from: 2018 Q79, Q90 and 2021 Q79, Q91 (p + q = 1, probability from trials).",
    calc="88/200")
add(STP, "Two dice are thrown together. What is the probability of getting a doublet or a total of 4?",
    ["2/9", "1/4", "1/6", "5/18"],
    "Why: doublets: (1,1) to (6,6) = 6. Total 4: (1, 3), (2, 2), (3, 1) = 3, but (2, 2) is already a doublet. 6 + 3 − 1 = 8. 8/36 = 2/9. "
    "Trap: 1/4 = 9/36 counts (2, 2) twice. "
    "Grew from: 2015 Q99, 2018 Q80 and 2021 Q92 (two dice). 'Or' means add, then take away the overlap.",
    calc="8/36")
