# Paper II Mock 05 (22 Dec 2026): the whole of Paper II in one sitting, Reasoning Q1-50 then Maths Q51-100, 90 minutes.
# User: "make a 100 question math and reasoning mock, match the difficulty same as 2021 and 2025 level".
# So the plan is drawn from 2021 and 2025 only (2015 and 2018 weighted 0), and each question keeps to the steps of its past question.
# Plans: draw.py reasoning --n 50 --yw 2018=0,2021=1,2025=1 --seed 363518
#        draw.py maths --n 50 --yw 2015=0,2018=0,2021=1,2025=1 --seed 166113
# Build: python3 .claude/skills/aso-mock/scripts/build.py src/tools/paper2_mock5_questions.py
# First option is right unless a is given (figure questions fix their order with a). Maths questions carry calc.
import sys, math
sys.path.insert(0, "/Users/v8/Desktop/ASO/src/tools")
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import reasoning_mock1_questions as m1   # figure helpers only (its own Q list is not used)
    import paper2_mock2_questions as m2      # text-image helpers only
from reasoning_mock1_questions import (svg, tx, rect, line, poly, dot, ring, lab, move, rot, INK, BLUE, iso, four_options)
from paper2_mock2_questions import text_fig

RE_LABELS = ["Number series", "Direction sense", "Coding and decoding", "Number ranking", "Arithmetic reasoning",
             "Blood relations", "Analogy and classification", "Non-verbal series", "Mirror images", "Cubes and dice",
             "Grouping identical figures", "Embedded figures"]
MA_LABELS = ["Arithmetic", "Algebra", "Mensuration", "Statistics & Probability"]

META = dict(
    paper="reasoning",
    extra_labels=MA_LABELS,
    title="ASO Paper II Mock 05",
    hub_title="Paper II Mock 05 · Reasoning + Maths",
    masthead="Paper II · 05",
    heading="Paper II · Reasoning and Mathematics · Mock 05",
    tagline="100 questions in 90 minutes, set at the level<br>of the <b>2021 and 2025</b> papers.",
    key="aso-paper2-mock-2027-5",
    code="P205",
    out="reasoning/mocks/paper-ii-mock-5.html",
    minutes=90,
    seed=20261222,
    order="blocks",
    blocks=RE_LABELS + MA_LABELS,
    date="22 Dec 2026",
    draw="draw.py reasoning --n 50 --yw 2018=0,2021=1,2025=1 --seed 363518; draw.py maths --n 50 --yw 2015=0,2018=0,2021=1,2025=1 --seed 166113",
    weights_note="Both halves were drawn from the 2021 and 2025 papers only, at equal weight (2015 and 2018 were left out), and follow the official syllabus.",
    intro=[
        "This is the whole of Paper II as you will sit it on exam day: fifty Reasoning questions (Q1 to Q50) and then fifty "
        "Mathematics questions (Q51 to Q100), one hundred marks in ninety minutes, with a quarter mark taken off for each wrong "
        "answer. This time only the 2021 and 2025 papers were used to draw the plan, and each question takes about as many "
        "steps as the past question it grew from: mostly one or two steps, with a few longer ones.",
        "Fifteen Reasoning questions have figures: three figure series, three images, four dice, two grouping sets, "
        "two counting figures and an embedded figure. Five questions are real past questions word for word (Reasoning 2021 Q17, "
        "2021 Q28 and 2025 Q14; Maths 2025 Q66 and 2025 Q85), because Paper II repeats itself. Maths leans on arithmetic, as in 2025. "
        "Plan your time: about 40 minutes for Reasoning leaves 50 for Maths. Every answer shows the working and the shortcut.",
    ],
)

Q = []
def add(s, q, o, e, k="one", n=False, c=False, a=None, **x):
    d = dict(s=s, q=q, o=o, e=e, k=k, n=n, c=c, a=a); d.update(x); Q.append(d)

SE, DI, CO, RA, AR, BR, AN, NV, MI, CU, GR, EM = RE_LABELS
ARI, ALG, MEN, STP = MA_LABELS
GREY = "#a3a3a3"
def fillp(pts, col=GREY, stroke=False):
    return '<polygon points="%s" fill="%s"%s/>' % (" ".join("%g,%g" % p for p in pts), col, "" if stroke else ' stroke="none"')

# ================================================================ REASONING (50)
# ---- Number and alphabet series (4)
add(SE, "One term in the number series is wrong. Find out the wrong term.\n120, 99, 80, 63, 48, 34",
    ["34", "48", "63", "99"],
    "Why: each term is a square less 1: 11² − 1 = 120, 10² − 1 = 99, 9² − 1 = 80, 8² − 1 = 63, 7² − 1 = 48, 6² − 1 = 35. So 34 should be 35. "
    "Or look at the gaps: −21, −19, −17, −15, then −13 is due, but 48 to 34 is −14. "
    "Grew from: 2021 Q32 (325, 259, 204 ... 96, where the last term was wrong by a little). Always test the last term too.")
add(SE, "If the letters of the word BHUBANESWAR are arranged in the order of the English alphabet, how many letters will stay in the same place as before?",
    ["None", "One", "Two", "Three"],
    "Why: the word is B H U B A N E S W A R. In alphabet order it is A A B B E H N R S U W. "
    "Compare place by place: only the 4th letter (B) is the same in both. So one letter keeps its place. "
    "Grew from: 2021 Q25 (SEPTUAGENARIAN rearranged: how many letters change their places). Write one line under the other and tick the matches.",
    a=1)
add(SE, "In the following series one term is wrong. Find out the wrong term.\n2, 3, 7, 22, 89, 440, 2677",
    ["440", "89", "22", "2677"],
    "Why: multiply by 1, 2, 3, 4, 5, 6 and add 1 each time. 2 × 1 + 1 = 3, 3 × 2 + 1 = 7, 7 × 3 + 1 = 22, 22 × 4 + 1 = 89, 89 × 5 + 1 = 446, 446 × 6 + 1 = 2677. "
    "So 440 should be 446. "
    "Grew from: 2021 Q32 and 2025 Q48 to Q50 (find the wrong term). When the terms grow faster and faster, try × 1, × 2, × 3 with a small number added.")
add(SE, "Choose the appropriate number to complete the series:\n1, 8, 9, 64, 25, ?, 49",
    ["216", "36", "125", "196"],
    "Why: the numbers behind the terms are 1, 2, 3, 4, 5, 6, 7. Odd numbers are squared (1, 9, 25, 49) and even numbers are cubed (8, 64, ?). So ? = 6³ = 216. "
    "Trap: 36 is 6², but 6 is even and must be cubed. "
    "Grew from: 2025 Q15 (1, 4, 27, 16, ?, 36, 343: there the odd numbers were cubed and the even ones squared). Same idea, turned round.")

# ---- Direction sense (4)
add(DI, "A man is facing towards East. He turns through 135° clockwise, again through 180° clockwise, and then through 90° anticlockwise. In which direction is he facing now?",
    ["North-West", "North-East", "South-West", "South-East"],
    "Why: add the turns, clockwise as plus: 135 + 180 − 90 = 225° clockwise. East is 90° from North, and 90 + 225 = 315°, which is North-West. "
    "Step by step: East → South-West → North-East → North-West. Trap: North-East is where he faces before the last turn. "
    "Grew from: 2021 Q37 = 2025 Q29 (facing West, turns of 45°, 180° and 270°). Adding all the turns first saves time.")
add(DI, "The door of Lipsa's house faces the North. From the back side of her house she walks 30 m straight, turns left and walks 80 m, and then turns right and walks 30 m. How far and in which direction is she from the back of her house?",
    ["100 m, South-East", "100 m, South-West", "140 m, South-East", "110 m, East"],
    "Why: the door faces North, so the back faces South. She walks 30 m South. Left of South is East: 80 m East. Right of East is South: 30 m South. "
    "In all 60 m South and 80 m East: √(60² + 80²) = 100 m, South-East. "
    "Trap: 140 m adds 60 and 80; South-West comes from taking left of South as West. "
    "Grew from: 2021 Q36 (Aditya's house faces East and he starts from the back side).")
add(DI, "Gita walked 60 m towards the South. She turned to the right and walked 40 m, turned to the right again and walked 75 m. Finally, she turned to the left at an angle of 45°. In which direction was she moving finally?",
    ["North-West", "North-East", "South-West", "West"],
    "Why: South, then right = West, then right = North. From North, 45° to the left is North-West. The distances do not matter here. "
    "Trap: West would be a full 90° left turn. "
    "Grew from: 2025 Q41 (Ram walks 75 m, 25 m and 80 m, then turns 45° to the right). When only the direction is asked, skip the distances.")
add(DI, "Ajay turned 225° clockwise and then 90° anticlockwise. He is now facing South-East. Which direction was he facing at first?",
    ["North", "South", "West", "East"],
    "Why: the two turns together are 225 − 90 = 135° clockwise. To go back, turn 135° anticlockwise from South-East: South-East is 135° from North, and 135 − 135 = 0° = North. "
    "Check: North + 225° = South-West, then 90° anticlockwise = South-East. Correct. "
    "Trap: West comes from turning 135° clockwise again instead of back. "
    "Grew from: 2021 Q37 = 2025 Q29 (turns by degrees), asked backwards.")

# ---- Coding and decoding (7)
add(CO, "If ZIP = 198 and ZAP = 246, then how will you code VIP?",
    ["222", "174", "888", "990"],
    "Why: count the letters from the back (Z = 1, A = 26). ZIP: 1 + 18 + 11 = 30. Add the number of letters: 30 + 3 = 33. Multiply by 6: 198. "
    "ZAP: 1 + 26 + 11 = 38, + 3 = 41, × 6 = 246. VIP: 5 + 18 + 11 = 34, + 3 = 37, × 6 = 222. "
    "Shortcut: only the first letter differs between ZIP and VIP. V is worth 4 more than Z, and each point is worth 6 (from I to A: 8 points = 48). So 198 + 4 × 6 = 222.",
    src="2021 Q17")
add(CO, "In a certain code language, NOTEBOOK is written as ETONKOOB. How will HOSPITAL be written in that language?",
    ["PSOHLATI", "LATIPSOH", "PSOHLAIT", "OHPSTILA"],
    "Why: cut the word into two halves and write each half backwards. NOTE → ETON, BOOK → KOOB. "
    "HOSP → PSOH, ITAL → LATI. So HOSPITAL = PSOHLATI. "
    "Trap: LATIPSOH turns the whole word round; OHPSTILA swaps the letters in pairs. "
    "Grew from: 2025 Q2 (STRAIGHT → TSARGITH, letters swapped in pairs). With eight letters, look at pairs first and then at halves.")
add(CO, "In a certain code language, 'new year gift' is written as 'pa ri so', 'gift from friend' is written as 'so tu la', and 'friend of year' is written as 'la ke ri'. How will 'new' be written in that language?",
    ["pa", "ri", "so", "tu"],
    "Why: 'gift' is in the first and second sentences, and so is 'so': gift = so. 'year' is in the first and third, and so is 'ri': year = ri. "
    "In the first sentence only 'pa' is left, so new = pa. "
    "Grew from: 2025 Q30 ('first of all', 'who is first', 'this is pale': code for 'who'). Find the shared words first; the word left over gets the code left over.")
add(CO, "In a certain code language, 'clean water gives life' is written as 'ne do fa gi', 'life needs clean air' is written as 'gi su ne ta', 'fresh air and water' is written as 'ta do pe zu', and 'farmer needs fresh hope' is written as 'lo zu su vi'. How will 'air gives' be written in that language?",
    ["ta fa", "ta ne", "do fa", "su fa"],
    "Why: 'air' is in the second and third sentences, and the code they share is 'ta': air = ta. "
    "For 'gives', look at the first sentence: 'water' (first and third) = do; 'clean' and 'life' (first and second) take 'ne' and 'gi'. Only 'fa' is left: gives = fa. So 'ta fa'. "
    "Trap: 'do fa' is 'water gives'. We cannot tell which of 'ne' and 'gi' is 'clean', but we do not need to. "
    "Grew from: 2025 Q18 (four sentences: code for 'lost drinks').")
add(CO, "In a certain code language, MANGO is coded as 100 and ORANGE is coded as 180. How will BANANA be coded in that language?",
    ["99", "66", "33", "198"],
    "Why: add the places of the letters and multiply by the number of vowels. MANGO: 13 + 1 + 14 + 7 + 15 = 50, vowels A, O = 2, so 100. "
    "ORANGE: 15 + 18 + 1 + 14 + 7 + 5 = 60, vowels O, A, E = 3, so 180. BANANA: 2 + 1 + 14 + 1 + 14 + 1 = 33, vowels = 3, so 33 × 3 = 99. "
    "Trap: 33 forgets to multiply; 198 multiplies by the number of letters. "
    "Grew from: 2021 Q2 (VIRTUE = 201, TRAGEDY = 218: the sum times the number of vowels, with the letters counted from the back).")
add(CO, "If TABLE is written as 52817 and CHAIR is written as 94236, then how will CHARITABLE be written?",
    ["9426352817", "9426325817", "9423652817", "9426352871"],
    "Why: each letter has its own digit. T = 5, A = 2, B = 8, L = 1, E = 7; C = 9, H = 4, A = 2, I = 3, R = 6. "
    "C H A R I T A B L E = 9 4 2 6 3 5 2 8 1 7. A has the digit 2 in both words, which confirms the rule. "
    "Shortcut: CHARI is CHAIR with the last two letters swapped (94263), and then TABLE follows as it is (52817). "
    "Grew from: 2021 Q35 (TUTORIAL and DANCE give the code for EDUCATION) and 2018 Q22 (letters to digits).")
add(CO, "In a certain code, if H = 64 and BED = 45, then what is the value of FACE?",
    ["71", "15", "225", "61"],
    "Why: H is the 8th letter and 64 = 8², so each letter is worth the square of its place. BED = 2² + 5² + 4² = 4 + 25 + 16 = 45. Correct. "
    "FACE = 6² + 1² + 3² + 5² = 36 + 1 + 9 + 25 = 71. "
    "Trap: 15 adds the places only; 225 squares the total instead of each letter. "
    "Grew from: 2025 Q43 (N = 28 and ORE = 76, find PALE). The single letter gives the rule; the word checks it.")

# ---- Ranking, order and dictionary order (5)
add(RA, "In a row of 35 students facing North, Nita is 12th from the left end. Rohan is 8th to the right of Nita. What is Rohan's position from the right end?",
    ["16th", "15th", "20th", "17th"],
    "Why: Rohan is 12 + 8 = 20th from the left. From the right he is 35 − 20 + 1 = 16th. "
    "Trap: 20th is his place from the left; 15th forgets the + 1. "
    "Grew from: 2025 Q32 (row of 26, A is 13th from the right and moves three places left). Rule: place from one end = total − place from the other end + 1.")
add(RA, "Arrange the following words in the order in which they appear in an English dictionary:\n(I) Consist (II) Conserve (III) Console (IV) Conscious (V) Consent",
    ["(IV), (V), (II), (I), (III)", "(IV), (II), (V), (I), (III)", "(V), (IV), (II), (III), (I)", "(IV), (V), (II), (III), (I)"],
    "Why: all five begin with CONS, so look at the fifth letter: Conscious (C), Consent and Conserve (E), Consist (I), Console (O). "
    "Between Consent and Conserve the sixth letters are N and R, so Consent comes first. Order: Conscious, Consent, Conserve, Consist, Console. "
    "Grew from: 2025 Q16 (Radical, Radiate, Racket, Radius, Radar). Cross out the letters they share, then compare the next one.")
add(RA, "Select the option that shows the given surnames in the order in which they appear in a telephone directory:\n(I) Pattnaik (II) Patnayak (III) Pattanaik (IV) Patnaik (V) Patra",
    ["(IV), (II), (V), (III), (I)", "(II), (IV), (V), (III), (I)", "(IV), (II), (V), (I), (III)", "(IV), (II), (III), (I), (V)"],
    "Why: all begin with PAT. The fourth letters are N (Patnaik, Patnayak), R (Patra) and T (Pattanaik, Pattnaik), and N, R, T is the alphabet order. "
    "Patnaik and Patnayak share PATNA; then I comes before Y. Pattanaik (PATTA) comes before Pattnaik (PATTN). "
    "Order: Patnaik, Patnayak, Patra, Pattanaik, Pattnaik. "
    "Grew from: 2021 Q1 (five spellings of Krishnamurthy in a telephone directory).")
add(RA, "This question is based on the five words given below:\nBIG TOY AND OUR CUP\nIf the given words are arranged in the order in which they would appear in the English dictionary from left to right, which of the following will be the fourth from the right?",
    ["BIG", "OUR", "CUP", "AND"],
    "Why: the first letters are all different, so the order is AND, BIG, CUP, OUR, TOY. Fourth from the right is the second from the left: BIG. "
    "Trap: OUR is fourth from the left. "
    "Grew from: 2021 Q42 and 2025 Q28 (the same question with other words: fourth from the left, then fourth from the right). Read 'left' or 'right' twice.")
add(RA, "Seven persons P, Q, R, S, T, U and V have different heights. S is taller than only V. The number of persons taller than T is equal to the number of persons shorter than T. P is shorter than T. Q is taller than R but shorter than U. Who is the third tallest?",
    ["R", "Q", "U", "T"],
    "Why: 'S is taller than only V' puts V 7th and S 6th. As many above T as below puts T in the middle, 4th. P is shorter than T, so the only free place is 5th. "
    "The top three places are for U, Q and R, and U is taller than Q, who is taller than R. So R is third. Order: U, Q, R, T, P, S, V. "
    "Grew from: 2025 Q19 (seven persons of different heights: who is the shortest?). Draw seven blanks and fill the fixed places first.")

# ---- Arithmetic reasoning (5)
add(AR, "A nurse said, \"I check this patient after every 2 hours 45 minutes. I last checked him 50 minutes ago, and I shall check him next at 3:10 P.M.\" At what time did the nurse say this?",
    ["1:15 P.M.", "12:25 P.M.", "2:20 P.M.", "1:25 P.M."],
    "Why: the last check was 2 h 45 min before 3:10 P.M., which is 12:25 P.M. She spoke 50 minutes after that: 1:15 P.M. "
    "Trap: 12:25 P.M. is the time of the last check; 2:20 P.M. takes 50 minutes from the next check. "
    "Grew from: 2021 Q24 (the doctor goes every 3 hours 30 minutes). Go back to the last visit, then come forward.")
add(AR, "Seven years from now, Anamika will be as old as Malini was 4 years ago. Srinidhi was born 2 years ago. The average age of Anamika, Malini and Srinidhi 10 years from now will be 33 years. What is the present age of Anamika?",
    ["28 years", "30 years", "31 years", "29 years"],
    "Why: let Anamika be A. A + 7 = Malini − 4, so Malini = A + 11. Srinidhi is 2. Ten years from now the ages add up to 3 × 33 = 99, so today they add up to 99 − 30 = 69. "
    "A + (A + 11) + 2 = 69, so 2A = 56 and A = 28. "
    "Shortcut: take the ten years off all three persons first (− 30), then work with today's ages.",
    src="2021 Q28")
add(AR, "The ratio between the present ages of Ritu and Sonu is 5 : 7. If the ratio of their ages nine years after becomes 4 : 5, then the present age of Sonu is:",
    ["21 years", "15 years", "30 years", "28 years"],
    "Why: let the ages be 5x and 7x. (5x + 9) : (7x + 9) = 4 : 5, so 25x + 45 = 28x + 36, 3x = 9 and x = 3. Sonu = 7 × 3 = 21 years. "
    "Check: 15 + 9 = 24 and 21 + 9 = 30, and 24 : 30 = 4 : 5. "
    "Trap: 15 is Ritu's age; 30 is Sonu's age nine years later. "
    "Grew from: 2025 Q47 (ratio 3 : 5, after five years 13 : 20). You can also test the options: 21 must be a multiple of 7.")
add(AR, "Ravi is as much younger than Kamal as he is older than Sita. If the sum of the ages of Kamal and Sita is 54 years, what is the age of Ravi?",
    ["27 years", "18 years", "36 years", "Cannot be determined"],
    "Why: Kamal − Ravi = Ravi − Sita, so 2 × Ravi = Kamal + Sita = 54 and Ravi = 27 years. "
    "He is exactly in the middle of the two, so his age is their average. Trap: we cannot find Kamal's or Sita's age, but Ravi's age is fixed. "
    "Grew from: 2025 Q5, Q33 and Q47 and 2021 Q28 (ages, four times in two papers).")
add(AR, "The calendar for the year 2007 will be the same for the year:",
    ["2018", "2014", "2016", "2017"],
    "Why: the calendar repeats when the extra days add up to a multiple of 7 and both years are of the same kind (leap or not). An ordinary year moves the day by 1, a leap year by 2. "
    "From 2007: 2007 (1), 2008 (2), 2009 (1), 2010 (1), 2011 (1), 2012 (2), 2013 (1), 2014 (1), 2015 (1), 2016 (2), 2017 (1). Total 14 = 2 weeks, so 2018 has the same calendar. "
    "Trap: after 2012 the total is 8 and after 2013 it is 9, so 2013 and 2014 do not match. "
    "Rule: a year just before a leap year repeats after 11 years.",
    src="2025 Q14")

# ---- Blood relations (2)
add(BR, "Pointing to a man, Savita said, \"He is the son of my husband's grandfather's only child.\" How is the man related to Savita if he is not the husband of Savita?",
    ["Brother-in-law", "Son", "Father-in-law", "Cousin"],
    "Why: the husband's grandfather's only child is one of the husband's parents. A son of that parent is either the husband himself or his brother. "
    "He is not the husband, so he is the husband's brother: Savita's brother-in-law. "
    "Trap: 'father-in-law' could be the only child, not the only child's son. "
    "Grew from: 2021 Q16 ('She is the daughter of my wife's grandmother's only child': sister-in-law). Same frame from the wife's side.")
add(BR, "Suresh is the only son of Latika's brother Mohan's sister. How is Suresh related to Latika?",
    ["Son or Nephew", "Son", "Nephew", "Cousin"],
    "Why: Mohan's sister may be Latika herself, or another sister of theirs. If she is Latika, Suresh is her son; if she is another sister, Suresh is her nephew. "
    "The words do not decide it, so both are possible: son or nephew. "
    "Trap: 'Son' takes for granted that Latika is Mohan's only sister. "
    "Grew from: 2021 Q45 (Nandini is the only daughter of Madan's sister Sangita's brother: niece or daughter).")

# ---- Analogy and classification (6)
add(AN, "How many meaningful English words can be formed with the letters O, L, F and W, using each letter only once in each word?",
    ["One", "Two", "Three", "Four"],
    "Why: the words are FLOW, WOLF and FOWL: three. "
    "Method: fix the vowel first. With O third: FLOW. With O second: WOLF, FOWL. No common word begins or ends with O here. "
    "Grew from: 2018 Q39 (how many words from E, S, R, O). Other sets to know: RING and GRIN; TEAM, MEAT, MATE and TAME; WORD (only one).",
    a=2)
add(AN, "Which of the following words cannot be formed using the letters of the word ADMINISTRATION? (Use a letter only as many times as it comes in the word.)",
    ["DOMINATION", "SANITATION", "TRADITION", "IMITATION"],
    "Why: ADMINISTRATION has A 2, I 3, N 2, T 2 and one each of D, M, S, R, O. DOMINATION needs O twice, but there is only one O. "
    "SANITATION (A 2, N 2, T 2, I 2, S, O), TRADITION (T 2, I 2, R, A, D, O, N) and IMITATION (I 3, T 2, M, A, O, N) can all be formed. "
    "Grew from: 2018 Q39 (making words from letters). Every option uses only letters that are present, so the trick is to count the repeated ones.")
add(AN, "Find the odd one out:",
    ["Flute", "Violin", "Sitar", "Guitar"],
    "Why: violin, sitar and guitar are string instruments: the sound comes from strings. The flute is a wind instrument: you blow into it. "
    "Grew from: 2021 Q22, Q23 and 2025 Q40 (parrot, bat, crow, sparrow). Ask what three of them share, not what makes one of them special.")
add(AN, "In the following question, select the related word from the given alternatives:\nHepatitis : Liver :: Arthritis : ?",
    ["Joints", "Muscles", "Kidneys", "Skin"],
    "Why: hepatitis is a swelling of the liver, and arthritis is a swelling of the joints (the places where two bones meet). "
    "Trap: arthritis hurts near muscles, but it is a disease of the joints. "
    "Grew from: 2025 Q24 (Tuberculosis : Lungs :: Typhoid : Intestine). Others to know: goitre and thyroid gland, pneumonia and lungs, meningitis and the covering of the brain, rickets and bones.")
add(AN, "This question is based on the five words given below:\nBIG TOY AND OUR CUP\nIf the third alphabet in each of the words is changed to the next alphabet in the English alphabetical order, how many words thus formed will have two vowels?",
    ["None", "One", "Two", "Three"],
    "Why: BIG → BIH (1 vowel), TOY → TOZ (1), AND → ANE (A, E: 2), OUR → OUS (O, U: 2), CUP → CUQ (1). Two words have two vowels. "
    "Trap: D changes into the vowel E, so AND gains a vowel. "
    "Grew from: 2021 Q41 and 2025 Q27 (five three-letter words, one letter changed; the same frame in both papers).",
    a=2)
add(AN, "The letters of a word are mixed up and numbered as given below:\nC-1, N-2, E-3, L-4, P-5, I-6\nWhich order of the numbers gives a meaningful word?",
    ["5, 3, 2, 1, 6, 4", "5, 3, 2, 6, 1, 4", "1, 6, 2, 3, 5, 4", "5, 6, 2, 3, 1, 4"],
    "Why: 5, 3, 2, 1, 6, 4 gives P, E, N, C, I, L = PENCIL. The others give PENICL, CINEPL and PINECL, which are not words. "
    "Shortcut: do not hunt for the word first; put the letters into each option and read them. "
    "Grew from: 2018 Q39 (words from given letters).")

# ---- Non-verbal series (3), figures
def series_fig(cells_q, cells_a, cell):
    b = ""
    for i, args in enumerate(cells_q):
        x = 20 + i * 98
        b += cell(x, 22, *args) if args is not None else rect(x, 22, 70, 70) + tx(x + 35, 57, "?", 26)
    b += line(10, 112, 510, 112, True)
    for i, args in enumerate(cells_a):
        x = 30 + i * 125
        b += cell(x, 140, *args) + lab(x + 35, 228, "(%d)" % (i + 1))
    return svg(520, 240, b)

def bar_cell(x, y, side, shape):
    cx, cy = x + 35, y + 35
    b = rect(x, y, 70, 70)
    p = [(cx, y, cx, y + 14), (x + 70, cy, x + 56, cy), (cx, y + 70, cx, y + 56), (x, cy, x + 14, cy)][side]
    b += line(*p) + dot({0: cx, 1: x + 56, 2: cx, 3: x + 14}[side], {0: y + 14, 1: cy, 2: y + 56, 3: cy}[side], 3)
    if shape == "t": b += poly([(cx, cy - 11), (cx + 12, cy + 9), (cx - 12, cy + 9)])
    if shape == "c": b += ring(cx, cy, 11)
    if shape == "s": b += rect(cx - 10, cy - 10, 20, 20)
    return b
F34 = series_fig([(0, "t"), (1, "c"), (2, "s"), (3, "t"), None], [(0, "s"), (1, "c"), (0, "t"), (0, "c")], bar_cell)
add(NV, "Find the missing figure in the series from the given answer figures.",
    ["1", "2", "3", "4"],
    "Why: two things change. The short line with the dot moves clockwise from side to side: top, right, bottom, left, so next it is at the top again. "
    "The shape inside goes triangle, circle, square, triangle, so next it is a circle. Line at the top with a circle inside = figure (4). "
    "(1) has a square, (2) has the line on the right, (3) repeats the triangle. "
    "Grew from: the figure series of 2025 (Q6, Q7, Q20, Q34, Q35). One part repeats after four steps and the other after three: follow each part alone.",
    k="fig", a=3, f=F34)

def col_cell(x, y, order):
    b = rect(x, y, 70, 70); cx = x + 35
    for i, s in enumerate(order):
        cy = y + 14 + i * 21
        if s == "o": b += ring(cx, cy, 7)
        if s == "x": b += line(cx - 6, cy - 6, cx + 6, cy + 6) + line(cx - 6, cy + 6, cx + 6, cy - 6)
        if s == "t": b += fillp([(cx, cy - 7), (cx + 8, cy + 6), (cx - 8, cy + 6)], INK)
    return b
F35 = series_fig([("oxt",), ("tox",), ("xto",), ("oxt",), None], [("xto",), ("tox",), ("oxt",), ("txo",)], col_cell)
add(NV, "Which answer figure will come in place of the question mark (?) in the series?",
    ["1", "2", "3", "4"],
    "Why: at each step the lowest mark goes to the top and the other two move down one place. "
    "Figure 4 has, from the top, circle, cross, black triangle. The triangle goes to the top: triangle, circle, cross = figure (2). "
    "(1) has gone two steps, (3) is figure 4 again, (4) has the circle and the cross in the wrong order. "
    "Grew from: the figure series of 2025 (Q6, Q7, Q20, Q34, Q35). When the same marks come in every box, watch which one jumps.",
    k="fig", a=1, f=F35)

def flag_cell(x, y, deg, black, fx=1):
    cx, cy = x + 35, y + 35
    pole = move([(0, 24), (0, -24)], cx, cy, deg, fx)
    pen = move([(0, -24), (17, -15), (0, -6)], cx, cy, deg, fx)
    b = rect(x, y, 70, 70) + line(*pole[0], *pole[1])
    return b + (fillp(pen, INK, True) if black else poly(pen))
F36 = series_fig([(0, 1), (45, 0), (90, 1), (135, 0), None], [(180, 0), (135, 1), (180, 1), (180, 1, -1)], flag_cell)
add(NV, "Find the figure that will come next in the series.",
    ["1", "2", "3", "4"],
    "Why: the flag turns 45° clockwise at each step (up, up-right, right, down-right), so next its top points straight down. "
    "The flag cloth is black, white, black, white, so next it is black. When the pole is turned half round, the cloth, which was on the right, comes to the left: figure (3). "
    "(1) is white, (2) has not turned, (4) has the cloth on the wrong side (it is a mirror image). "
    "Grew from: the figure series of 2025 (Q6, Q7, Q20, Q34, Q35). Turning never makes a mirror image: check the side of the cloth.",
    k="fig", a=2, f=F36)

# ---- Mirror and water images (4)
F37 = text_fig("KEONJHAR36", ["water", "mirror", "rev", "flipeach"])
add(MI, "Choose the alternative which closely resembles the mirror image of the given combination (X). (The mirror is on the line M.)",
    ["1", "2", "3", "4"],
    "Why: a mirror on the right reverses the order (6 comes first, K last) and flips every character sideways. Figure (2) does both. "
    "(1) is the water image, (3) reverses the order but does not flip the characters, (4) flips the characters but keeps the order. "
    "O and H and A look the same when flipped, so judge by K, E, J, R, 3 and 6. "
    "Grew from: 2021 Q46 (TARAIN1014A) and 2025 Q36 (EFFECTIVE).",
    k="fig", a=1, f=F37)
add(MI, "A clock seen through a mirror shows twenty minutes to eight. What is the correct time shown by the clock?",
    ["4:20", "4:40", "5:20", "8:20"],
    "Why: twenty minutes to eight is 7:40. Correct time = 11:60 − 7:40 = 4:20. "
    "Check: the mirror time and the real time always add up to 12 hours: 7:40 + 4:20 = 12:00. "
    "Trap: 4:40 subtracts the hours and keeps the minutes; 8:20 changes only the minute hand. "
    "Grew from: 2021 Q50 (a mirror shows quarter past three: 8:45).")
F39 = text_fig("GANJAM2745", ["mirror", "rot180", "water", "revwater"], water=True)
add(MI, "Choose the correct water image of the given combination (X). (The line W is the surface of the water.)",
    ["1", "2", "3", "4"],
    "Why: water turns every character upside down but keeps the order from left to right (G first, 5 last). Figure (3) does that. "
    "(1) is the mirror image, (2) is the group turned half round (order reversed too), (4) turns the characters upside down but reverses the order. "
    "Judge by the first character: only a figure that begins with G can be a water image. "
    "Grew from: 2021 Q46, Q47 and 2025 Q36 (mirror and water images).",
    k="fig", a=2, f=F39)
def boat(cx, cy, fx=1, fy=1, deg=0):
    M = lambda pts: move(pts, cx, cy, deg, fx, fy)
    b = poly(M([(-22, -22), (-22, 22), (22, 22)]), False)
    b += fillp(M([(-22, 22), (-22, 6), (-6, 22)]), GREY) + poly(M([(-22, 22), (-22, 6), (-6, 22)]))
    b += line(*M([(-22, -22)])[0], *M([(4, -4)])[0])
    r = M([(14, -14)])[0]; b += ring(r[0], r[1], 7)
    d = M([(12, 10)])[0]; b += dot(d[0], d[1], 3)
    return b
b = lab(150, 55, "(X)") + rect(190, 15, 80, 80) + boat(230, 55) + line(290, 10, 290, 100, True, BLUE) + tx(300, 55, "M", 11, "start", BLUE)
b += line(10, 115, 510, 115, True)
b += four_options(135, [lambda x, y: boat(x, y, 1, -1), lambda x, y: boat(x, y, 1, 1, 180),
                        lambda x, y: boat(x, y, 1, 1, 90), lambda x, y: boat(x, y, -1, 1)])
F40 = svg(520, 240, b)
add(MI, "Select the mirror image of the following figure (X) when the mirror is placed on the line M.",
    ["1", "2", "3", "4"],
    "Why: a side mirror swaps left and right and keeps top and bottom. In (X) the upright line and the grey corner are on the left, and the circle is at the top right. "
    "In the image the upright line and the grey corner are on the right, the grey corner is still at the bottom, and the circle is at the top left: figure (4). "
    "(1) is the water image (grey corner at the top), (2) is turned half round, (3) is turned a quarter round, which puts the circle at the bottom right. "
    "Grew from: 2021 Q48 and 2025 Q8, Q39 (mirror image of a figure).",
    k="fig", a=3, f=F40)

# ---- Cubes and dice (5)
def dice_fig(views):
    n = len(views); gap = 170 if n == 2 else 150; x0 = 260 - gap * (n - 1) / 2
    return svg(520, 135, "".join(iso(x0 + i * gap, 62, 40, *map(str, v)) + lab(x0 + i * gap, 124, "I" * (i + 1)) for i, v in enumerate(views)))
D41 = [(4, 2, 5), (1, 3, 2)]
add(CU, "Two different positions of the same dice are shown. Which number will be at the top if 6 is at the bottom?",
    ["2", "1", "4", "5"],
    "Why: the face 2 is seen in both positions. It touches 4 and 5 in position I, and 1 and 3 in position II. So 1, 3, 4 and 5 are its four neighbours, "
    "and the only number left, 6, must be opposite 2. With 6 at the bottom, 2 is at the top. "
    "Grew from: 2025 Q9 (two positions: which number is at the top if 6 is at the bottom?). Here 6 is not even seen, but you do not need to see it. "
    "Rule: a face with four known neighbours has the fifth number opposite it.",
    f=dice_fig(D41))
D42 = [(3, 1, 5), (3, 5, 2), (6, 5, 1)]
add(CU, "Three positions of a dice are given. Find out which number is found opposite the number 5 in the given dice.",
    ["4", "6", "1", "2"],
    "Why: 5 is seen in all three positions. Its neighbours are 3 and 1 (I), 3 and 2 (II), 6 and 1 (III): that makes 1, 2, 3 and 6. The number left is 4, so 4 is opposite 5. "
    "(The other pairs are 1 opposite 2, and 3 opposite 6.) "
    "Grew from: 2021 Q40 (three positions: which number is opposite 2?). Write the neighbours of the number you are asked about; the one missing is the answer.",
    f=dice_fig(D42))
add(CU, "A cube of side 28 cm is painted green on all the faces and then cut into smaller cubes of side 4 cm each. Find the number of smaller cubes that have only one face painted.",
    ["150", "125", "60", "216"],
    "Why: 28 ÷ 4 = 7 cubes along each edge. Cubes with only one painted face lie inside each face, away from the edges: (7 − 2)² = 25 on each face, and 6 × 25 = 150. "
    "Trap: 125 = 5³ is the number with no paint; 60 = 12 × 5 is the number with two painted faces; 216 = 6 × 6² takes away one row instead of two. "
    "Grew from: 2025 Q21 (18 cm cube cut into 3 cm cubes: two faces painted) and 2025 Q45. Divide first to get n, then use 6(n − 2)².")
F44 = svg(520, 135, iso(260, 66, 46, "3", "1", "5"))
add(CU, "The numbers on the opposite faces of a dice always add up to 7. Three faces of the dice are seen in the figure. What is the sum of the numbers on the three faces that are not seen?",
    ["12", "9", "14", "10"],
    "Why: all six faces add up to 3 × 7 = 21. The faces seen add up to 3 + 1 + 5 = 9. So the hidden ones add up to 21 − 9 = 12. "
    "Check: opposite 3 is 4, opposite 1 is 6, opposite 5 is 2, and 4 + 6 + 2 = 12. Trap: 9 is the sum of the faces you can see. "
    "Grew from: 2021 Q40 and 2025 Q9, Q37 (opposite faces of a dice).",
    f=F44)
def net45():
    s, x, y = 34, 175, 10
    cells = {(0, 0): "1", (1, 0): "2", (2, 0): "3", (2, 1): "4", (3, 1): "5", (4, 1): "6"}
    return svg(520, 90, "".join(rect(x + c * s, y + r * s, s, s) + tx(x + c * s + s / 2, y + r * s + s / 2, t, 15) for (c, r), t in cells.items()))
add(CU, "The sheet of paper shown in the figure is folded to form a dice. Which number will be opposite the number 2?",
    ["5", "4", "6", "3"],
    "Why: in a straight run of three squares the two ends are opposite, so 1 is opposite 3, and 4 is opposite 6. Only 2 and 5 are left, so they are opposite each other. "
    "Trap: 4 looks opposite 2 because it is two steps away, but the path turns a corner at 3. Only a straight run counts. "
    "Grew from: 2018 Q30 = 2021 Q9 (the box made from a sheet of paper) and 2025 Q9, Q37 (opposite faces). This sheet, three and three in a step, is one of the 11 shapes that fold into a cube.",
    f=net45())

# ---- Grouping and counting figures (4)
def many_fig(draws, step=56):
    n = len(draws); x0 = (520 - step * n) / 2
    return svg(520, 104, "".join(fn(x0 + i * step + step / 2, 46) + lab(x0 + i * step + step / 2, 90, str(i + 1)) for i, fn in enumerate(draws)))
sq = lambda x, y, r: rect(x - r, y - r, 2 * r, 2 * r)
tri = lambda x, y, r: poly([(x, y - r), (x + r, y + r * .8), (x - r, y + r * .8)])
rh = lambda x, y, r: poly([(x, y - r), (x + r, y), (x, y + r), (x - r, y)])
G46 = [
    lambda x, y: ring(x, y, 20) + ring(x, y, 9),                                                        # 1 same inside
    lambda x, y: sq(x, y, 18) + line(x - 18, y, x + 18, y) + line(x, y - 18, x, y + 18),                 # 2 two crossing lines
    lambda x, y: ring(x, y + 5, 14) + line(x, y - 9, x, y - 24),                                         # 3 line outside
    lambda x, y: tri(x, y, 21) + tri(x, y + 4, 8),                                                       # 4 same inside
    lambda x, y: sq(x, y + 5, 13) + line(x, y - 8, x, y - 24),                                           # 5 line outside
    lambda x, y: rh(x, y, 22) + line(x - 22, y, x + 22, y) + line(x, y - 22, x, y + 22),                 # 6 crossing lines
    lambda x, y: sq(x, y, 18) + sq(x, y, 8),                                                             # 7 same inside
    lambda x, y: ring(x, y, 20) + line(x - 14.1, y - 14.1, x + 14.1, y + 14.1) + line(x + 14.1, y - 14.1, x - 14.1, y + 14.1),  # 8 crossing
    lambda x, y: poly([(x, y - 6), (x + 17, y + 20), (x - 17, y + 20)]) + line(x, y - 6, x, y - 24),     # 9 line outside
]
add(GR, "Group the given figures into three classes using each figure only once.",
    ["1, 3, 8; 2, 5, 7; 4, 6, 9", "1, 4, 7; 2, 6, 8; 3, 5, 9", "1, 4, 7; 2, 5, 8; 3, 6, 9", "1, 7, 8; 2, 6, 9; 3, 4, 5"],
    "Why: 1, 4 and 7 have a smaller figure of the same shape inside (circle in circle, triangle in triangle, square in square). "
    "2, 6 and 8 are cut into four parts by two crossing lines. 3, 5 and 9 have a line standing outside, on the top. Answer: 1, 4, 7; 2, 6, 8; 3, 5, 9. "
    "Trap: option (A) puts all the circles together and all the squares together, but the last three (triangle, rhombus, triangle) are not one shape. "
    "Grew from: 2025 Q10, Q11, Q23, Q46 (nine figures, three classes). Look at what is added to the shape, not at the shape.",
    k="fig", a=1, f=many_fig(G46))

def star(x, y, n, balls=False, start=-90, r=20):
    b = ""
    for i in range(n):
        a = math.radians(start + 360 / n * i); ex, ey = round(x + r * math.cos(a), 1), round(y + r * math.sin(a), 1)
        b += line(x, y, ex, ey) + (dot(ex, ey, 3.2) if balls else "")
    return b
G47 = [
    lambda x, y: star(x, y, 4, True, -45),
    lambda x, y: star(x, y, 3, False, 90),
    lambda x, y: star(x, y, 5, True),
    lambda x, y: star(x, y, 5, False, 90),
    lambda x, y: star(x, y, 3, True, -90),
    lambda x, y: star(x, y, 4, False, -90),
]
add(GR, "Group the given figures into three classes using each figure only once.",
    ["1, 3; 2, 6; 4, 5", "1, 5; 2, 4; 3, 6", "1, 6; 2, 3; 4, 5", "1, 6; 2, 5; 3, 4"],
    "Why: count the lines that meet at the centre. Four lines: 1 and 6. Three lines: 2 and 5. Five lines: 3 and 4. Answer: 1, 6; 2, 5; 3, 4. "
    "Trap: the black balls at the ends (figures 1, 3 and 5) make only two sets, so they cannot be the rule. "
    "Grew from: 2025 Q22 (six figures in three classes of two). Six figures means three pairs, so look for something that comes in three kinds.",
    k="fig", a=3, f=many_fig(G47, 78))

# stack of cubes: H[row][col], row 0 = back-left side, heights fall towards the viewer so every column top is seen
STACK = [[3, 2, 2], [2, 2, 1], [1, 1, 0]]
def stack_fig(H, s=26, ox=260, oy=88):
    h = s * 0.866
    def P(i, j, z): return (round(ox + (j - i) * h, 1), round(oy + (i + j) * s / 2 - z * s, 1))   # i towards front-left, j towards front-right
    b = ""
    for i in range(len(H)):
        for j in range(len(H[0])):
            for z in range(H[i][j]):
                top = [P(i, j, z + 1), P(i, j + 1, z + 1), P(i + 1, j + 1, z + 1), P(i + 1, j, z + 1)]
                left = [P(i + 1, j, z + 1), P(i + 1, j + 1, z + 1), P(i + 1, j + 1, z), P(i + 1, j, z)]
                right = [P(i + 1, j + 1, z + 1), P(i, j + 1, z + 1), P(i, j + 1, z), P(i + 1, j + 1, z)]
                for f, col in ((top, "#fff"), (left, "#e4e4e4"), (right, "#f4f4f4")): b += fillp(f, col, True)
    return svg(520, 185, b)
add(GR, "How many cubes are there in the figure? (The cubes are of equal size, and every cube rests on the floor or on another cube.)",
    ["12", "13", "14", "15"],
    "Why: count column by column, not cube by cube. The back row has columns of 3, 2 and 2 cubes = 7. The middle row has 2, 2 and 1 = 5. The front row has 1 and 1 = 2. Total 7 + 5 + 2 = 14. "
    "Trap: some cubes cannot be seen because others stand in front of them, but they must be there to hold up the cubes above. "
    "Grew from: 2021 Q39 (how many cubes are there in the figure: a stack in steps). Write the height on the top of each column and add.",
    k="fig", a=2, f=stack_fig(STACK))

def tri_nest():
    A, B, C = (110, 8), (205, 168), (15, 168)
    mid = lambda p, q: ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    D, E, F = mid(A, B), mid(B, C), mid(C, A); G, H, I = mid(D, E), mid(E, F), mid(F, D)
    return svg(220, 176, poly([A, B, C]) + poly([D, E, F]) + poly([G, H, I]))
add(GR, "How many triangles are there in the given figure?",
    ["7", "8", "9", "13"],
    "Why: count layer by layer. The big triangle: 1. The lines joining the middles of its sides cut it into 4 triangles: three at the corners and one in the centre. "
    "The centre one is cut in the same way into 4 smaller triangles. Total 1 + 4 + 4 = 9. "
    "Trap: 13 cuts a corner triangle as well; 7 counts only the smallest parts that are not cut (3 + 4). "
    "Grew from: 2021 Q8 (number of triangles in the figure). Each new triangle drawn inside in this way adds 4, so the count goes 1, 5, 9, 13.",
    k="fig", a=2, f=tri_nest())

# ---- Embedded figures (1)
R3 = math.sqrt(3) / 2
def tg(ox, oy, s, pts): return [(round(ox + x * s, 1), round(oy - y * s * R3, 1)) for x, y in pts]
def em_x(ox, oy, s=34):
    p = tg(ox, oy, s, [(0, 0), (2, 0), (1.5, 1), (.5, 1), (1, 0)])
    return poly(p[:4]) + line(*p[4], *p[2]) + line(*p[4], *p[3])
def em_a(x):   # upside-down triangle cut into four
    p = tg(x + 6, 172, 34, [(0, 2), (2, 2), (1, 0), (1, 2), (1.5, 1), (.5, 1)])
    return poly(p[:3]) + poly(p[3:])
def em_b(x):   # hexagon with two diagonals only
    c = tg(x + 6, 142, 34, [(1, 0)])[0]; p = tg(x + 6, 142, 34, [(2, 0), (1.5, 1), (.5, 1), (0, 0), (.5, -1), (1.5, -1)])
    return poly(p) + line(*p[0], *p[3]) + line(*p[1], *p[4])
def em_c(x):   # hexagon with all three diagonals
    p = tg(x + 6, 142, 34, [(2, 0), (1.5, 1), (.5, 1), (0, 0), (.5, -1), (1.5, -1)])
    return poly(p) + line(*p[0], *p[3]) + line(*p[1], *p[4]) + line(*p[2], *p[5])
def em_d(x):   # square with both diagonals and a middle line
    return rect(x + 6, 108, 68, 68) + line(x + 6, 108, x + 74, 176) + line(x + 74, 108, x + 6, 176) + line(x + 6, 142, x + 74, 142)
b = lab(180, 50, "(X)") + em_x(225, 66) + line(10, 88, 510, 88, True)
for i, fn in enumerate([em_a, em_b, em_c, em_d]):
    x = 25 + i * 125; b += fn(x) + lab(x + 40, 200, "(%d)" % (i + 1))
F50 = svg(520, 212, b)
add(EM, "Figure (X) is hidden in one of the four figures (1), (2), (3) and (4), in the same size and the same position. Find the figure which contains figure (X) as its part.",
    ["1", "2", "3", "4"],
    "Why: (X) is made of three equal triangles side by side: point up, point down, point up, with the long side at the bottom. "
    "In (3) all three long lines cross at the centre, and the upper half of the figure is exactly (X). "
    "(1) also has three such triangles in a row, but its long side is at the top, so (X) would be upside down. (2) has one slanting line missing, so the middle triangle is not closed. "
    "In (4) the triangles are of a different shape. "
    "Grew from: 2025 Q12 and Q13 (which figure contains (X) as its part?). Check the number of lines at one point first.",
    k="fig", a=2, f=F50)

# ================================================================ MATHEMATICS (50)
# ---- Arithmetic (32)
add(ARI, "If 30% of 70 is greater than 45% of a number by 3, then the number is:",
    ["40", "45", "54", "36"],
    "Why: 30% of 70 = 21. So 45% of the number = 21 − 3 = 18, and the number = 18 ÷ 0.45 = 40. "
    "Trap: adding 3 instead of taking it away gives 24 ÷ 0.45, which is not a whole number. "
    "Grew from: 2025 Q57 (15% of 40 is greater than 25% of a number by 2). 'Greater by 3' means take 3 away before you divide.",
    calc="(0.3*70-3)/0.45")
add(ARI, "A flock has 60 sheep and 3 dogs along with some shepherds. If the total number of feet is 196 more than the total number of heads, find the number of shepherds.",
    ["7", "14", "4", "9"],
    "Why: feet = 63 × 4 + 2k = 252 + 2k. Heads = 63 + k. The difference is 189 + k = 196, so k = 7. "
    "Shortcut: each animal with four feet gives 3 extra feet (63 × 3 = 189), and each man gives 1 extra. 196 − 189 = 7. "
    "Grew from: 2025 Q75 (50 hens, 45 goats, 8 camels and some keepers).",
    calc="196-63*3")
add(ARI, "A train 180 metres long is running at a speed of 62 kmph. In what time will it pass a man who is running at 8 kmph in the same direction as the train?",
    ["12 sec.", "9 sec.", "15 sec.", "10 sec."],
    "Why: they move the same way, so subtract the speeds: 62 − 8 = 54 kmph = 54 × 5/18 = 15 m/s. Time = 180 ÷ 15 = 12 seconds. "
    "Trap: adding the speeds (70 kmph) gives about 9 seconds, which is for a man running towards the train. "
    "Grew from: 2025 Q82 and Q59 (a man moving in the opposite direction). Same direction: subtract. Opposite: add.",
    calc="180/((62-8)*5/18)")
add(ARI, "If (4 + √5) ÷ (9 + 4√5) = a + b√5, then:",
    ["a = 16, b = −7", "a = 16, b = 7", "a = −16, b = 7", "a = 56, b = −7"],
    "Why: multiply the top and the bottom by (9 − 4√5). Bottom: 81 − 80 = 1. Top: 4 × 9 − 16√5 + 9√5 − 4 × 5 = 36 − 7√5 − 20 = 16 − 7√5. So a = 16 and b = −7. "
    "Trap: a = 56 adds the 20 instead of taking it away (√5 × −4√5 = −20). "
    "Grew from: 2025 Q93 ((5 + 2√3) ÷ (7 + 4√3)). These sums are built so that the bottom becomes 1.",
    calc="4*9-4*5")
add(ARI, "A watch which gains uniformly is 4 minutes slow at 10 a.m. on Monday and is 6 minutes fast at 12 noon on the following Monday. When was it correct?",
    ["6 a.m. on Thursday", "10 a.m. on Thursday", "6 p.m. on Wednesday", "6 a.m. on Friday"],
    "Why: from 10 a.m. on Monday to 12 noon on the next Monday is 7 days and 2 hours = 170 hours. In that time the watch gains 4 + 6 = 10 minutes. "
    "It is correct when it has gained 4 minutes: 170 × 4 ÷ 10 = 68 hours = 2 days and 20 hours. Monday 10 a.m. + 2 days 20 hours = Thursday 6 a.m. "
    "Trap: 10 a.m. on Thursday counts three full days. "
    "Grew from: 2025 Q69 (2 minutes slow on Monday, 4 min 48 sec fast on the next Monday). Add the slow and the fast minutes to get the whole gain.",
    calc="(10+170*4/10)-72")
add(ARI, "A man bought a cycle and a radio for Rs. 5000. He sold the cycle at a gain of 15% and the radio at a loss of 10%, thereby gaining 5% on the whole. Find the cost of the cycle.",
    ["Rs. 3000", "Rs. 2000", "Rs. 2500", "Rs. 3500"],
    "Why: let the cycle cost x. Gain on the cycle − loss on the radio = whole gain: 0.15x − 0.10(5000 − x) = 250. So 0.25x = 750 and x = 3000. "
    "Shortcut: cross the differences: (5 + 10) : (15 − 5) = 15 : 10 = 3 : 2, so the cycle cost 3/5 of 5000. Trap: Rs. 2000 is the cost of the radio. "
    "Grew from: 2025 Q89 (the horse and the carriage for Rs. 3000).",
    calc="(0.05*5000+0.10*5000)/0.25")
add(ARI, "0.05 × 0.0128 is equal to:",
    ["6.4 × 10⁻⁴", "6.4 × 10⁻³", "6.4 × 10⁻⁵", "6.4 × 10⁻⁶"],
    "Why: 5 × 128 = 640. There are 2 + 4 = 6 decimal places, so the product is 0.000640 = 6.4 × 10⁻⁴. "
    "Trap: 640 ends in a zero, and forgetting it moves the point by one place (10⁻⁵). "
    "Grew from: 2021 Q54 (0.03 × 0.0165 = 4.95 × 10⁻⁴). Count the places from the point to the first non-zero digit: that is the power.",
    calc="0.05*0.0128*10**4")
add(ARI, "1/(2·7) + 1/(7·12) + 1/(12·17) + 1/(17·22) = ?",
    ["1/11", "5/11", "2/11", "5/22"],
    "Why: the two numbers in each bottom differ by 5, so each term = 1/5 × (1/a − 1/b). Everything in the middle cancels: 1/5 × (1/2 − 1/22) = 1/5 × 10/22 = 1/11. "
    "Trap: 5/11 forgets the 1/5. "
    "Grew from: 2021 Q51 (1/(1·3) + 1/(3·5) + 1/(5·7) + 1/(7·9) = 4/9). Shortcut: number of terms ÷ (first number × last number) = 4 ÷ (2 × 22) = 1/11.",
    calc="1/14+1/84+1/204+1/374")
add(ARI, "A can finish a work in 24 days and B can do the same work in 16 days. B worked for 10 days and left the job. In how many days will A alone finish the remaining work?",
    ["9 days", "6 days", "15 days", "8 days"],
    "Why: B did 10/16 = 5/8 of the work. 3/8 is left. A does it in 3/8 × 24 = 9 days. "
    "Trap: 15 days is the time A needs for the part that B did (5/8 of 24); 6 days is what B himself still needed. "
    "Grew from: 2021 Q61 (18 days, 15 days, B worked for 10 days).",
    calc="(1-10/16)*24")
add(ARI, "If √(1 + 56/169) = 1 + x/13, then the value of x is:",
    ["2", "1", "4", "15"],
    "Why: 1 + 56/169 = 225/169, and its square root is 15/13. 15/13 = 1 + 2/13, so x = 2. "
    "Trap: 15 is the top of 15/13, but the 1 must be taken away first. "
    "Grew from: 2025 Q86 (√(1 + 55/729) = 1 + x/27, x = 1). Add the 1 inside the root before you take the root.",
    calc="(math.sqrt(1+56/169)-1)*13")
add(ARI, "What number must be added to each of the numbers 7, 16, 43 and 79 so that the resulting numbers are in proportion?",
    ["5", "3", "9", "2"],
    "Why: (7 + x) ÷ (16 + x) = (43 + x) ÷ (79 + x). Cross multiply: 553 + 86x = 688 + 59x, so 27x = 135 and x = 5. "
    "Check: 12, 21, 48, 84, and 12 : 21 = 4 : 7 = 48 : 84. "
    "Shortcut: put the options in; only 5 gives equal ratios. "
    "Grew from: 2021 Q68 (the fourth proportional to 5, 8, 15).",
    calc="(16*43-7*79)/((7+79)-(16+43))")
add(ARI, "The average marks of 30 students of a class is 52. The average marks of the 18 boys in the class is 50. Then the average marks of the girls is:",
    ["55", "54", "53", "56"],
    "Why: total = 30 × 52 = 1560. Boys = 18 × 50 = 900. The 12 girls have 1560 − 900 = 660 marks, and 660 ÷ 12 = 55. "
    "Shortcut: the boys are 18 × 2 = 36 marks short of the average. The 12 girls make it up: 36 ÷ 12 = 3 above 52 = 55. "
    "Trap: 54 takes the average as the simple middle of the two groups, but the groups are not equal. "
    "Grew from: 2025 Q68 (16 boys and the remaining 8 boys of a class).",
    calc="(30*52-18*50)/12")
add(ARI, "The value of 2 + 1/(3 + 1/(1 + 1/4)) is:",
    ["43/19", "33/19", "19/43", "47/19"],
    "Why: work from the inside. 1 + 1/4 = 5/4, and 1 ÷ 5/4 = 4/5. Then 3 + 4/5 = 19/5, and 1 ÷ 19/5 = 5/19. Then 2 + 5/19 = 43/19. "
    "Trap: 19/43 is the answer turned upside down. "
    "Grew from: 2021 Q51 (sums of fractions). Start at the lowest line and turn the fraction over at every step.",
    calc="2+1/(3+1/(1+1/4))")
add(ARI, "In a km race, A beats B by 30 metres or 9 seconds. Find A's time over the course.",
    ["4 min 51 sec.", "5 min.", "4 min 30 sec.", "5 min 9 sec."],
    "Why: B needs 9 seconds for the last 30 m, so B runs 30 ÷ 9 = 10/3 m/s and takes 1000 ÷ 10/3 = 300 seconds. A takes 9 seconds less: 291 seconds = 4 min 51 sec. "
    "Trap: 5 minutes is B's time. "
    "Grew from: 2025 Q60 (A beats B by 28 metres in 7 seconds). Find the loser's time first, then subtract.",
    nocalc=True)
add(ARI, "What least number must be added to 2360 to obtain a number which is completely divisible by 19?",
    ["15", "4", "19", "9"],
    "Why: 2360 = 19 × 124 + 4. The remainder is 4, so add 19 − 4 = 15: 2375 = 19 × 125. "
    "Trap: 4 is the number to be subtracted, not added. "
    "Grew from: 2025 Q56 (the least number to be subtracted from 1672 for 17). To subtract, use the remainder; to add, use divisor − remainder.",
    calc="19-2360%19")
add(ARI, "If each side of a square is increased by 25%, find the percentage change in its area.",
    ["56.25%", "55.28%", "57.25%", "58.36%"],
    "Why: the new side is 1.25 times the old one, so the new area is 1.25² = 1.5625 times the old area: 56.25% more. "
    "Shortcut: a + b + ab/100 = 25 + 25 + 6.25 = 56.25. 2021 Q63 also needs 1.25² = 1.5625 (√1.5625), so keep it in mind.",
    calc="(1.25**2-1)*100", src="2025 Q66")
add(ARI, "A pump can fill a tank in 4 hours. Because of a leak in the tank, it took 4 hours 48 minutes to fill the tank. If the tank is full, how much time will the leak take to empty it?",
    ["24 hours", "20 hours", "28 hours", "48 hours"],
    "Why: 4 hours 48 minutes = 4⅘ hours = 24/5 hours. With the leak the pump fills 5/24 in an hour; without it, 1/4 = 6/24. The leak empties 6/24 − 5/24 = 1/24 in an hour, so it needs 24 hours. "
    "Shortcut: time of leak = (4 × 4.8) ÷ (4.8 − 4) = 19.2 ÷ 0.8 = 24. "
    "Grew from: 2025 Q74 (3 hours becomes 3½ hours: 21 hours).",
    calc="1/(1/4-1/4.8)")
add(ARI, "Two years ago, a mother was five times as old as her daughter. Four years hence, the mother's age will exceed her daughter's age by 28 years. The ratio of the present ages of the mother and her daughter is:",
    ["37 : 9", "35 : 7", "5 : 1", "41 : 13"],
    "Why: the gap between two ages never changes, so it is 28 today and it was 28 two years ago. Then the mother was 5 times the daughter, so 4 parts = 28 and one part = 7. "
    "Two years ago they were 35 and 7; now they are 37 and 9. Ratio 37 : 9. "
    "Trap: 35 : 7 is the ratio two years ago (= 5 : 1); 41 : 13 is the ratio four years hence. "
    "Grew from: 2025 Q52 (Promila and her daughter Sakshi). The words 'four years hence' are only there to mislead.",
    nocalc=True)
add(ARI, "A sum of Rs. 1200 amounts to Rs. 1488 in 3 years at simple interest. If the interest rate is increased by 4%, it would amount to how much?",
    ["Rs. 1632", "Rs. 1536", "Rs. 1592", "Rs. 1680"],
    "Why: interest = 288 in 3 years, so 96 a year, which is 8% of 1200. The new rate is 12%: interest = 1200 × 12 × 3 ÷ 100 = 432. Amount = 1632. "
    "Shortcut: 4% more for 3 years is 12% of 1200 = 144 more. 1488 + 144 = 1632. Trap: Rs. 1536 adds the 4% for one year only. "
    "Grew from: 2025 Q78 (Rs. 800 becomes Rs. 920 in 3 years; the rate goes up by 3%).",
    calc="1488+1200*0.04*3")
add(ARI, "There are rabbits and pigeons in a zoo. By counting heads they are 90. The number of their legs is 224. How many pigeons are there?",
    ["68", "22", "46", "72"],
    "Why: if all 90 were pigeons there would be 180 legs. There are 224 − 180 = 44 extra legs, and each rabbit gives 2 extra. So there are 22 rabbits and 90 − 22 = 68 pigeons. "
    "Trap: 22 is the number of rabbits. "
    "Grew from: 2021 Q11 (deer and peacocks, 80 heads and 200 legs). Shortcut: four-legged animals = legs ÷ 2 − heads = 112 − 90 = 22.",
    calc="90-(224/2-90)")
add(ARI, "By selling toffees at 18 for a rupee, a man loses 10%. How many for a rupee must he sell to gain 35%?",
    ["12", "10", "15", "27"],
    "Why: at 18 for a rupee he gets 90% of the cost. To get 135% of the cost he must charge 135/90 = 1½ times as much for each toffee. So a rupee must buy 18 ÷ 1½ = 12 toffees. "
    "Trap: 27 = 18 × 1½ goes the wrong way: a higher price means fewer toffees for a rupee. "
    "Grew from: 2025 Q72 (bought at 3 for a rupee; sell how many for a rupee to gain 50%?). Rule: number × selling percentage stays the same: 18 × 90 = 12 × 135.",
    calc="18*90/135")
add(ARI, "A starts a business with Rs. 4500 and after 4 months, B joins with A as his partner. After a year, the profit is divided in the ratio 3 : 4. What is B's contribution in the capital?",
    ["Rs. 9,000", "Rs. 6,000", "Rs. 8,000", "Rs. 7,500"],
    "Why: A's money works for 12 months: 4500 × 12 = 54,000. B's works for 8 months: 8x. 54,000 : 8x = 3 : 4, so 8x = 72,000 and x = 9,000. "
    "Trap: Rs. 6,000 forgets the months (4500 × 4 ÷ 3). "
    "Grew from: 2025 Q81 (Rs. 3500, B joins after 5 months, ratio 2 : 3). Profit is shared by money × months.",
    calc="4500*12*4/3/8")
add(ARI, "Robin is travelling on his cycle. If he travels at 9 kmph he will reach point P at 5 P.M., and if he travels at 18 kmph he will reach there at 3 P.M. At what speed must he travel to reach P at 4 P.M.?",
    ["12 kmph", "13.5 kmph", "14 kmph", "15 kmph"],
    "Why: the distance d gives d/9 − d/18 = 2 hours, so d/18 = 2 and d = 36 km. At 9 kmph he needs 4 hours, so he starts at 1 P.M. To arrive at 4 P.M. he has 3 hours: 36 ÷ 3 = 12 kmph. "
    "Trap: 13.5 kmph is the simple middle of 9 and 18. "
    "Grew from: 2025 Q54 (10 kmph and 15 kmph, 2 P.M. and 12 noon). Shortcut: when the wanted time is halfway, the speed is 2 × 9 × 18 ÷ (9 + 18) = 12.",
    calc="2*9*18/(9+18)")
add(ARI, "0.47 (recurring) + 0.85 (recurring) = ? (In both numbers the bar is over the two digits.)",
    ["1.3 (recurring)", "1.32 (recurring)", "1.23 (recurring)", "None of these"],
    "Why: 0.47 recurring = 47/99 and 0.85 recurring = 85/99. The sum is 132/99 = 4/3 = 1.333..., which is 1.3 with the bar over 3. "
    "Trap: 1.32 recurring adds only the digits (47 + 85 = 132). The carry from the next pair also comes in: 32 + 1 = 33. "
    "Grew from: 2021 Q56 (0.68 recurring + 0.73 recurring = 1.42 recurring). Always change to a fraction over 99 first.",
    nocalc=True)
add(ARI, "Three farmers rented a pasture. A grazed 16 cows for 5 months, B 12 cows for 7 months and C 18 cows for 6 months. If B's share of rent is Rs. 2100, find the total rent of the field.",
    ["Rs. 6800", "Rs. 6300", "Rs. 7200", "Rs. 6500"],
    "Why: cow-months: A = 16 × 5 = 80, B = 12 × 7 = 84, C = 18 × 6 = 108. Total 272. B's 84 parts are Rs. 2100, so one part is Rs. 25, and the total is 272 × 25 = Rs. 6800. "
    "Trap: Rs. 6300 is just three times B's share. "
    "Grew from: 2025 Q63 (four milkmen; A's share is Rs. 720). Shares go by cows × months.",
    calc="2100/84*(80+84+108)")
add(ARI, "Two pipes A and B can fill a tank in 45 min. and 60 min. respectively. If both the pipes are opened simultaneously, after how much time should B be closed so that the tank is full in 36 minutes?",
    ["12 minutes", "9 minutes", "15 minutes", "18 minutes"],
    "Why: A stays open for all 36 minutes and fills 36/45 = 4/5 of the tank. B must fill the other 1/5, at 1/60 a minute: 60 ÷ 5 = 12 minutes. "
    "Trap: 9 minutes is 1/5 of A's time. "
    "Grew from: 2025 Q97 (24 min and 32 min; full in 18 minutes). Start with the pipe that is never closed.",
    calc="(1-36/45)*60")
add(ARI, "In a 200 m race, A runs at 9 km per hour. If A gives B a start of 8 m and still beats him by 16 seconds, what is the speed of B?",
    ["7.2 km/hr", "7.5 km/hr", "8.64 km/hr", "6.4 km/hr"],
    "Why: A's speed is 9 × 5/18 = 2.5 m/s, so A takes 200 ÷ 2.5 = 80 seconds. B runs 200 − 8 = 192 m in 80 + 16 = 96 seconds = 2 m/s = 7.2 km/hr. "
    "Trap: 7.5 km/hr forgets the start (200 m in 96 s); 8.64 km/hr forgets the 16 seconds (192 m in 80 s). "
    "Grew from: 2025 Q65 (100 m race, 8 km per hour, a start of 4 m, 15 seconds).",
    calc="192/96*18/5")
add(ARI, "If 4 men or 10 boys can do a piece of work in 15 days, working 6 hours a day, how many days will it take to complete a piece of work twice as large with 6 men and 5 boys working together for 5 hours a day?",
    ["18", "9", "15", "20"],
    "Why: 10 boys = 4 men, so 5 boys = 2 men, and 6 men + 5 boys = 8 men. One work = 4 × 15 × 6 = 360 man-hours; twice as large = 720. "
    "8 men working 5 hours do 40 man-hours a day: 720 ÷ 40 = 18 days. "
    "Trap: 9 forgets that the work is twice as large. "
    "Grew from: 2025 Q83 (3 men or 6 boys, 10 days, 7 hours a day). Change the boys into men before anything else.",
    calc="2*4*15*6/(8*5)")
add(ARI, "Four different electronic devices make a beep after every 20 minutes, 40 minutes, 1 hour and 1 hour 10 minutes respectively. All the devices beeped together at 8 a.m. They will again beep together at:",
    ["10 p.m.", "8 p.m.", "3 p.m.", "12 midnight"],
    "Why: in minutes the gaps are 20, 40, 60 and 70. L.C.M. = 840 minutes = 14 hours. 8 a.m. + 14 hours = 10 p.m. "
    "Trap: 3 p.m. is 7 hours later (420 minutes), but 420 is not a multiple of 40. "
    "Grew from: 2025 Q61 (30 minutes, 1 hour, 1½ hours and 1 hour 45 minutes). Turn every time into minutes, then take the L.C.M.",
    calc="8+840/60-12")
add(ARI, "The sum of the ages of 5 children born at the intervals of 3 years each is 50 years. Then the age of the youngest child is:",
    ["4 years", "8 years", "10 years", "None of these"],
    "Why: the ages are x, x + 3, x + 6, x + 9 and x + 12. The sum is 5x + 30 = 50, so x = 4. "
    "Shortcut: with equal gaps the middle child has the average age: 50 ÷ 5 = 10. The youngest is two gaps below: 10 − 6 = 4. "
    "Trap: 10 is the age of the middle child.",
    calc="50/5-6", src="2025 Q85")
add(ARI, "A clock is set right at 6 a.m. on Monday. The clock loses 12 minutes in 24 hours. What will be the true time when the clock indicates 5 a.m. on Saturday?",
    ["6 a.m.", "4 a.m.", "5:48 a.m.", "7 a.m."],
    "Why: from Monday 6 a.m. to Saturday 5 a.m. the clock shows 5 days less 1 hour = 119 hours. In 24 true hours it shows only 23 h 48 min = 23.8 hours. "
    "True time passed = 119 × 24 ÷ 23.8 = 120 hours = 5 full days, so it is really 6 a.m. on Saturday. "
    "Trap: a slow clock is behind the true time, so 4 a.m. is on the wrong side. "
    "Grew from: 2025 Q55 (set right at 5 a.m., loses 16 minutes in 24 hours, shows 10 p.m. on the 4th day). Quick check: 5 days × 12 minutes = 1 hour behind.",
    calc="6+119*24/23.8-120")
add(ARI, "A number was divided successively in order by 5, 6 and 7. The remainders were respectively 3, 4 and 5. If the last quotient was 1, the number is:",
    ["383", "378", "213", "348"],
    "Why: go backwards. Before dividing by 7: 7 × 1 + 5 = 12. Before dividing by 6: 6 × 12 + 4 = 76. Before dividing by 5: 5 × 76 + 3 = 383. "
    "Check: 383 ÷ 5 = 76 remainder 3; 76 ÷ 6 = 12 remainder 4; 12 ÷ 7 = 1 remainder 5. "
    "Trap: 213 = 5 × 6 × 7 + 3 uses the last quotient but only one remainder. "
    "Grew from: 2025 Q70 (divided successively by 4, 5 and 6; remainders 2, 3 and 4). In the exam you can also test each option.",
    calc="((1*7+5)*6+4)*5+3")

# ---- Algebra (8)
add(ALG, "For what value of k do the equations kx + 4y = 5 and 3x − 6y = 2 have no solution?",
    ["−2", "2", "−9/2", "−1/2"],
    "Why: there is no solution when k/3 = 4/(−6) and this is not equal to 5/2. k/3 = −2/3, so k = −2. And −2/3 ≠ 5/2, so the lines are parallel. "
    "Trap: 2 forgets the minus sign of −6y. "
    "Grew from: 2021 Q71 (αx + y = 3 and 2x − 3y = 5 have no solution). Rule: a₁/a₂ = b₁/b₂ ≠ c₁/c₂.",
    calc="3*4/(-6)")
add(ALG, "In a group of 360 students, 290 students can speak Odia and 150 can speak English. If every student can speak at least one of the two languages, what is the number of students who can speak Odia only?",
    ["210", "80", "290", "140"],
    "Why: both = 290 + 150 − 360 = 80. Odia only = 290 − 80 = 210. "
    "Shortcut: those who do not speak English speak only Odia: 360 − 150 = 210. "
    "Trap: 80 is the number who speak both. "
    "Grew from: 2021 Q78 (500 students, 475 Hindi, 200 English).",
    calc="360-150")
add(ALG, "If α and β are the roots of a quadratic equation such that α + β = −3 and α − β = 7, then the equation is:",
    ["x² + 3x − 10 = 0", "x² − 3x − 10 = 0", "x² + 3x + 10 = 0", "x² − 3x + 10 = 0"],
    "Why: add the two: 2α = 4, so α = 2 and β = −5. The product is −10. The equation is x² − (sum)x + product = 0: x² + 3x − 10 = 0. "
    "Trap: x² − 3x − 10 = 0 puts the sum in with its own sign. The sum changes its sign, the product does not. "
    "Grew from: 2021 Q64 (α + β = 12 and α − β = 4), now with a negative root.",
    nocalc=True)
add(ALG, "If 3^(2x − 1) = 27^(x − 2), then x = ?",
    ["5", "1", "−5", "7"],
    "Why: write both sides with the base 3: 27 = 3³, so the right side is 3^(3x − 6). Equal bases mean equal powers: 2x − 1 = 3x − 6, so x = 5. "
    "Check: 3⁹ = 27³. Trap: 1 comes from writing 3x − 2 instead of 3x − 6 (the 3 multiplies both parts). "
    "Grew from: 2021 Q65 (p^(5x + 3) = 1) and 2025 Q80 (2^x × 8^(1/5) = 2^(1/5)).",
    calc="6-1")
add(ALG, "If M and N are 2 × 2 matrices with\nM = [2, −1; 0, 4] and N = [1, 3; −2, 5]\n(the first row is written before the semicolon and the second row after it), then 3M − N is:",
    ["[5, −6; 2, 7]", "[5, 0; −2, 7]", "[5, −6; −2, 7]", "[7, −6; 2, 17]"],
    "Why: 3M = [6, −3; 0, 12]. Take away N place by place: 6 − 1 = 5, −3 − 3 = −6, 0 − (−2) = 2, 12 − 5 = 7. So [5, −6; 2, 7]. "
    "Trap: −2 in the second row forgets that taking away −2 means adding 2. "
    "Grew from: 2021 Q70 (2M + N of two matrices). Multiply every entry first, then subtract entry by entry.",
    nocalc=True)
add(ALG, "If the power set of a set A has 128 elements, then the number of elements in the set A is:",
    ["7", "64", "6", "8"],
    "Why: a set with n elements has 2ⁿ subsets, and the power set is the set of all these subsets. 128 = 2⁷, so n = 7. "
    "Trap: 64 halves 128 instead of finding the power. "
    "Grew from: 2021 Q83 (a set has 5 elements: how many in its power set?), asked backwards. Powers of 2: 32, 64, 128, 256 are 2⁵, 2⁶, 2⁷, 2⁸.",
    calc="math.log2(128)")
add(ALG, "If the 5th and 12th terms of an A.P. are 23 and 58 respectively, then its 20th term is:",
    ["98", "93", "103", "96"],
    "Why: from the 5th to the 12th term there are 7 steps: 7d = 58 − 23 = 35, so d = 5. The 20th term is 8 steps after the 12th: 58 + 8 × 5 = 98. "
    "You do not need the first term (it is 3). Trap: 93 takes 7 steps and 103 takes 9. "
    "Grew from: 2021 Q74 (7th and 13th terms are 34 and 64; find the 18th).",
    calc="58+8*(58-23)/7")
add(ALG, "If the sum of n terms of an A.P. is 2n² + 7n, then which of its terms is 85?",
    ["20th", "19th", "21st", "None of these"],
    "Why: nth term = (sum of n terms) − (sum of n − 1 terms) = 4n + 5. 4n + 5 = 85 gives n = 20. "
    "Shortcut: for a sum an² + bn, the nth term is 2an + (b − a) = 4n + 5. Check: the first term is 9 = 2 + 7. "
    "Grew from: 2021 Q75 (the sum is 3n² + 5n; which term is 164?).",
    calc="(85-5)/4")

# ---- Mensuration (2)
add(MEN, "If a circle and a quadrant (a quarter of a circle) have the same radius of 14 cm, then the ratio of their perimeters is:",
    ["44 : 25", "4 : 1", "11 : 9", "44 : 11"],
    "Why: circle: 2 × 22/7 × 14 = 88 cm. Quadrant: a quarter of that curve (22 cm) + two radii (28 cm) = 50 cm. 88 : 50 = 44 : 25. "
    "Trap: 4 : 1 forgets the two straight sides; 11 : 9 is the answer for a semicircle. "
    "Grew from: 2021 Q87 (a circle and a semicircle of radius 14 cm: 11 : 9). The perimeter of a piece always includes its straight edges.",
    nocalc=True)
add(MEN, "If the angle of elevation of the top of a tower from a point 27√3 m away from its foot is 30°, then find the height of the tower:",
    ["27 m", "81 m", "9 m", "54 m"],
    "Why: tan 30° = height ÷ distance. Height = 27√3 × 1/√3 = 27 m. "
    "Trap: 81 m uses tan 60° = √3 (27 × 3). "
    "Grew from: 2021 Q86 (20 m away, 45°: height 20 m). Learn: tan 30° = 1/√3, tan 45° = 1, tan 60° = √3. At 30° the tower is lower than the distance.",
    calc="27*math.sqrt(3)*math.tan(math.pi/6)")

# ---- Statistics and Probability (8)
add(STP, "The geometric mean of 4, 6 and 9 is:",
    ["6", "6⅓", "36", "7.2"],
    "Why: the geometric mean of three numbers is the cube root of their product: 4 × 6 × 9 = 216, and the cube root of 216 is 6. "
    "Trap: 6⅓ is the ordinary average (19 ÷ 3). "
    "Grew from: 2021 Q94 (geometric mean). The numbers 4, 6, 9 are in G.P. (each × 1½), so the middle one is the geometric mean.",
    calc="216**(1/3)")
add(STP, "The following observations are arranged in ascending order:\n11, 14, 17, x, x + 4, 29, 33, 36\nIf the median is 24, then the value of x is:",
    ["22", "24", "20", "26"],
    "Why: there are 8 observations, so the median is the average of the 4th and 5th: (x + x + 4) ÷ 2 = x + 2. x + 2 = 24, so x = 22. "
    "Check: 17, 22, 26, 29 are in order. Trap: 24 takes x itself as the median; 26 is the 5th observation. "
    "Grew from: 2021 Q100 (median). With an even count, average the two middle values.",
    calc="24-2")
add(STP, "What is the geometric mean of 5, 5², 5³, 5⁴ and 5⁵?",
    ["125", "25", "625", "781"],
    "Why: multiply the five numbers: the powers add up to 1 + 2 + 3 + 4 + 5 = 15, so the product is 5¹⁵. The 5th root is 5³ = 125. "
    "Shortcut: the numbers are in G.P., so the middle one (the 3rd) is the geometric mean: 5³ = 125. Trap: 781 is the ordinary average (3905 ÷ 5). "
    "Grew from: 2018 Q94 (3, 3², 3³, ..., 3ⁿ) and 2021 Q94 (the geometric mean of 4 and 16).",
    calc="5**(15/5)")
add(STP, "A single letter is drawn at random from the word \"INDEPENDENCE\". The probability that it is a consonant is:",
    ["7/12", "5/12", "1/2", "7/11"],
    "Why: the word has 12 letters: I N D E P E N D E N C E. The vowels are I and four E's = 5. The consonants are N 3, D 2, P 1, C 1 = 7. Probability 7/12. "
    "Trap: 5/12 is the probability of a vowel. Count repeated letters every time they come. "
    "Grew from: 2021 Q89 (a vowel from ASPIRATION).",
    calc="7/12")
add(STP, "A and B are two independent events such that P(A ∪ B) = 0.6 and P(A) = 0.2, then P(B) = ?",
    ["0.5", "0.4", "0.8", "0.3"],
    "Why: for independent events P(A ∪ B) = P(A) + P(B) − P(A) × P(B). 0.6 = 0.2 + b − 0.2b, so 0.8b = 0.4 and b = 0.5. "
    "Trap: 0.4 = 0.6 − 0.2 forgets the common part. "
    "Grew from: 2021 Q91 (independent events, P(A ∪ B′) = 0.8 and P(A) = 0.3). Shortcut: P(neither) = 0.4 = 0.8 × P(not B), so P(not B) = 0.5.",
    calc="(0.6-0.2)/(1-0.2)")
add(STP, "The mean of 6 numbers is 15. If one number is excluded, the mean of the remaining numbers becomes 13. The excluded number is:",
    ["25", "28", "17", "23"],
    "Why: the total of six numbers is 6 × 15 = 90. The total of the remaining five is 5 × 13 = 65. The excluded number is 90 − 65 = 25. "
    "Shortcut: old mean + (fall in the mean × numbers left) = 15 + 2 × 5 = 25. "
    "Grew from: 2021 Q95, Q96 and Q98 (questions on the mean). Totals first, always.",
    calc="6*15-5*13")
add(STP, "In how many ways can a cricket eleven be chosen out of a batch of 14 players if the captain must always be included?",
    ["286", "364", "78", "1001"],
    "Why: the captain is already in, so choose 10 more from the other 13: 13C10 = 13C3 = (13 × 12 × 11) ÷ 6 = 286. "
    "Trap: 364 = 14C11 has no condition; 78 = 13C11 leaves the captain out. "
    "Grew from: 2025 Q88 (an eleven out of 15 players: 1365). 'Always included' takes one away from both numbers.",
    calc="13*12*11/6")
add(STP, "The median of the following data is:\nClass interval: 0–10, 10–20, 20–30, 30–40, 40–50\nFrequency: 6, 14, 25, 10, 5",
    ["24", "25", "26.4", "20"],
    "Why: the total is 60, so N/2 = 30. The running totals are 6, 20, 45: the 30th value is in the class 20–30. "
    "Median = 20 + (30 − 20) ÷ 25 × 10 = 20 + 4 = 24. "
    "Trap: 25 is just the middle of the class; 26.4 subtracts 14 (one frequency) instead of the running total 20. "
    "Grew from: 2021 Q100 (the same five classes with frequencies 8, 16, 36, 34, 6). Formula: l + (N/2 − cf) ÷ f × h.",
    calc="20+(30-20)/25*10")