# Paper II Mock 04 (13 Dec 2026): the whole of Paper II in one sitting, Reasoning Q1-50 then Maths Q51-100, 90 minutes.
# User: "a combined 100 question reasoning and math mock".
# Plans: python3 .claude/skills/aso-mock/scripts/draw.py reasoning --n 50 --seed 129703
#        python3 .claude/skills/aso-mock/scripts/draw.py maths --n 50 --seed 561075
# Build: python3 .claude/skills/aso-mock/scripts/build.py src/tools/paper2_mock4_questions.py
# First option is right unless a is given (figure questions fix their order with a). Maths questions carry calc.
# The die (two common faces) was checked by a brute-force die solver; the cube counts, the symbol count and the
# rectangle count by brute force (see notes/page-log.md).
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
    title="ASO Paper II Mock 04",
    hub_title="Paper II Mock 04 · Reasoning + Maths",
    masthead="Paper II · 04",
    heading="Paper II · Reasoning and Mathematics · Mock 04",
    tagline="100 questions in 90 minutes, drawn by probability<br>from the <b>2015, 2018, 2021 and 2025</b> papers.",
    key="aso-paper2-mock-2027-4",
    code="P204",
    out="reasoning/mocks/paper-ii-mock-4.html",
    minutes=90,
    seed=20261213,
    order="blocks",
    blocks=RE_LABELS + MA_LABELS,
    date="13 Dec 2026",
    draw="draw.py reasoning --n 50 --seed 129703; draw.py maths --n 50 --seed 561075",
    weights_note="Reasoning: 50 questions drawn from the 2018, 2021 and 2025 papers (2021 and 2025 at full weight, 2018 at half). "
                 "Maths: 50 questions drawn from the 2015, 2018, 2021 and 2025 papers (2015 and 2018 at half). Both follow the official syllabus.",
    intro=[
        "This is the whole of Paper II as you will sit it on exam day: fifty Reasoning questions (Q1 to Q50) and then fifty "
        "Mathematics questions (Q51 to Q100), one hundred marks in ninety minutes, with a quarter mark taken off for each wrong "
        "answer. The two halves were drawn separately by probability from the past papers, so each half looks like one real "
        "paper: the topic counts, the question families and the styles follow how often the examiner has used them.",
        "Fourteen Reasoning questions have figures: two figure series, a mirror and a water image of letters, a mirror image of a figure, "
        "two dice, a paper fold, three grouping sets, two counting figures and an embedded figure. Five questions are real past "
        "questions word for word (Reasoning 2021 Q19, 2021 Q41 and 2025 Q45; Maths 2025 Q55 and 2025 Q76), because Paper II "
        "repeats itself. Plan your time: about 40 minutes for Reasoning leaves 50 for Maths. Every answer shows the working and the shortcut.",
    ],
)

Q = []
def add(s, q, o, e, k="one", n=False, c=False, a=None, **x):
    d = dict(s=s, q=q, o=o, e=e, k=k, n=n, c=c, a=a); d.update(x); Q.append(d)

SE, DI, CO, RA, AR, BR, AN, NV, MI, CU, GR, EM = RE_LABELS
ARI, ALG, MEN, STP = MA_LABELS
GREY = "#cfcfcf"
SHADE = "#a3a3a3"   # darker grey where the number of shaded parts is the rule
def fillp(pts): return '<polygon points="%s" fill="%s" stroke="none"/>' % (" ".join("%g,%g" % p for p in pts), SHADE)

# ================================================================ REASONING (50)
# ---- Number and alphabet series (5)
add(SE, "If the first half of the English alphabet (A to M) is written in the reverse order and the second half (N to Z) is left as it is, which letter will be fifth to the left of the eighteenth letter from the left end?",
    ["A", "M", "B", "W"],
    "Why: the new order is M L K J I H G F E D C B A N O P Q R S T U V W X Y Z. Fifth to the left of the 18th letter is the 18 − 5 = 13th letter from the left. "
    "The first 13 places hold the reversed half, so the 13th is its last letter: A. (The 18th itself is R.) "
    "Trap: M is the 13th letter of the normal alphabet; W is fifth to the right of R. "
    "Grew from: 2018 Q6 (eighth to the right of the tenth to the left) and 2018 Q25, Q50, 2021 Q25 (letters moved about). "
    "Shortcut: 'kth to the left of the nth' is simply the (n − k)th; then find that place in the new order.")
add(SE, "Find the missing number in the series:\n4, 7, 12, 14, 36, 21, 108, ?",
    ["28", "324", "27", "35"],
    "Why: two series are woven together. Places 1, 3, 5, 7: 4, 12, 36, 108 (× 3 each time). Places 2, 4, 6, 8: 7, 14, 21, ? (+ 7 each time), so ? = 28. "
    "Trap: 324 continues the × 3 series, but the missing term is in the even places. "
    "Grew from: 2018 Q14 (5, 5, 19, 7, 41, 9, ?: two series mixed). When the terms jump up and down, split odd and even places.")
add(SE, "Find the missing number in the series:\n6, 11, 21, 36, 56, ?",
    ["81", "76", "86", "91"],
    "Why: the gaps are 5, 10, 15, 20, so the next gap is 25: 56 + 25 = 81. "
    "The gaps themselves go up by 5 each time (differences of differences are equal). "
    "Grew from: 2018 Q13-15 and 2025 Q15 (missing number). When the gaps grow, write the gaps under the series and look at them as a new series.")
add(SE, "How many even digits are there in the arrangement below, each of which is immediately followed by an odd digit but not immediately preceded by an odd digit?\n"
        "2 5 8 4 3 6 1 9 4 7 2 8 5 6 6 3 1 4 9 0 2 7",
    ["5", "8", "4", "6"],
    "Why: first mark every even digit that has an odd digit just after it: there are 8 (2 5, 4 3, 6 1, 4 7, 8 5, 6 3, 4 9, 2 7). "
    "Now drop those with an odd digit just before them: 3 6 1, 9 4 7 and 1 4 9 go. "
    "Left: 2 5 at the start (nothing before it), 8 4 3, 2 8 5, 6 6 3 and 0 2 7 = 5. "
    "Trap: 8 forgets the 'not preceded' part. "
    "Grew from: 2018 Q3 (how many 4s are preceded by 7 but not followed by 3). Test one condition at a time and tick as you go.")
add(SE, "Find the wrong term in the series:\n4, 6, 10, 16, 25, 34, 46",
    ["25", "16", "34", "10"],
    "Why: the gaps should be 2, 4, 6, 8, 10, 12 (even numbers in order). 4, 6, 10, 16, 24, 34, 46. "
    "With 25 the gaps become 2, 4, 6, 9, 9, 12, which breaks the pattern; 24 fixes both gaps. "
    "Grew from: 2021 Q32 and 2025 Q48-50 (wrong term, four times in two papers). Find the term that spoils two gaps at once.")

# ---- Direction sense (3)
add(DI, "A man is facing North-West. He turns 270° clockwise, then 135° anticlockwise and then 180° clockwise. Which direction is he facing now?",
    ["West", "East", "South-West", "North"],
    "Why: count from North, clockwise positive. North-West = 315°. 315 + 270 = 585, and 585 − 360 = 225° (South-West). 225 − 135 = 90° (East). 90 + 180 = 270° = West. "
    "Shortcut: add up the turns first: +270 − 135 + 180 = +315, which is the same as 45° anticlockwise. 45° anticlockwise from North-West is West. "
    "Trap: East is where he faces before the last turn. "
    "Grew from: 2021 Q37 = 2025 Q29 (turns of 45°, 180°, 270°, asked word for word twice). New start and a 135° turn.")
add(DI, "Sunil walks 8 km towards the West. He turns right and walks 3 km, then turns right again and walks 12 km. In which direction, and how far, is his starting point from him now?",
    ["5 km, South-West", "5 km, North-East", "7 km, South-West", "4 km, South"],
    "Why: put the start at (0, 0). 8 km west: (−8, 0). Right of West is North: (−8, 3). Right of North is East, 12 km: (4, 3). "
    "He is 4 km east and 3 km north of the start, 5 km away (3-4-5 triangle). The question asks where the START is from HIM: 4 km west and 3 km south of him = South-West. "
    "Trap: North-East is where he is from the start. "
    "Grew from: 2025 Q17 and Q41 (distance and direction after a walk). Read the last line twice: 'from him' or 'from the start'.")
add(DI, "Ravi cycles some distance towards the East. He then turns left and cycles 5 km, then turns left again and cycles 9 km. "
        "He is now 13 km away from his starting point, towards the North-East of it. How far did he cycle towards the East at first?",
    ["21 km", "12 km", "3 km", "17 km"],
    "Why: after the first leg (x km east) he goes 5 km north, then 9 km west. He ends x − 9 km east and 5 km north of the start. "
    "Distance 13 km: (x − 9)² + 5² = 13², so x − 9 = 12 and x = 21 km. "
    "Trap: 12 km is only how far east he ends up; the 9 km back west must be added. "
    "Grew from: 2025 Q4 (ends 2 km east of start: how far north did he go?). Same frame, worked backwards, with the 5-12-13 triangle.")

# ---- Coding and decoding (6)
add(CO, "In a certain code language, 'sky is very blue' is written as 'ta ri po ne', 'blue sea is deep' as 'ka ne lu ta' and 'very deep river' as 'mo lu po'. "
        "What is the code for 'sky'?",
    ["ri", "ta", "po", "ne"],
    "Why: 'is' and 'blue' are in the first two sentences, and so are 'ta' and 'ne': these two codes belong to 'is' and 'blue'. "
    "'very' is in the first and third sentences, and so is 'po': very = po. Of the first sentence's codes (ta, ri, po, ne) only 'ri' is left for 'sky'. "
    "Grew from: 2018 Q17, 2021 Q15 and 2025 Q18, Q30 (coded sentences, every year). Match words that come twice with codes that come twice.")
add(CO, "In a certain code, SUN is written as 162 and BOAT as 152. How is RAIN written in that code?",
    ["168", "126", "42", "172"],
    "Why: add the places of the letters and multiply by the number of letters. SUN: 19 + 21 + 14 = 54, × 3 = 162. BOAT: 2 + 15 + 1 + 20 = 38, × 4 = 152. "
    "RAIN: 18 + 1 + 9 + 14 = 42, × 4 = 168. Trap: 126 multiplies by 3 (the multiplier is the number of letters, not always 3); 42 is the sum alone. "
    "Grew from: 2021 Q17 (ZIP = 198), 2025 Q42 (MOST = 134) and Q43 (letter sums). A three-letter and a four-letter example together show what the multiplier is.")
add(CO, "If A = 26, B = 25, C = 24 and so on up to Z = 1, then PEN = 46. What is INK?",
    ["47", "34", "40", "53"],
    "Why: in the reverse values a letter at place n is worth 27 − n. PEN: P = 11, E = 22, N = 13, total 46. "
    "INK: I = 27 − 9 = 18, N = 13, K = 27 − 11 = 16, total 47. Trap: 34 uses the normal values (9 + 14 + 11). "
    "Grew from: 2021 Q17 (ZIP = 198, letters counted from the back). Shortcut: reverse value = 27 − place.")
add(CO, "In a certain code, PAINT is written as 74128, EXCEL as 93596 and ACCEPT as 455978. How is PIECE written in that code?",
    ["71959", "71595", "17959", "79159"],
    "Why: each letter has a fixed digit. From PAINT: P = 7, A = 4, I = 1, N = 2, T = 8. From EXCEL: E = 9, X = 3, C = 5, L = 6. ACCEPT checks: 4 5 5 9 7 8. "
    "PIECE = P I E C E = 7 1 9 5 9. "
    "Grew from: 2018 Q22 (ROSE = 6821, CHAIR = 73456: code SEARCH). Write a small table letter = digit before you build the new word.")
add(CO, "In a certain code, GIRL is written as TRIO. How is BOY written in that code?",
    ["YLB", "CPZ", "YMB", "ZLB"],
    "Why: each letter is replaced by its opposite letter (the pairs add up to 27: A-Z, B-Y, C-X ...). G (7) → T (20), I (9) → R (18), R → I, L (12) → O (15). "
    "BOY: B (2) → Y (25), O (15) → L (12), Y (25) → B (2): YLB. Trap: CPZ shifts each letter by +1. "
    "Grew from: 2021 Q21, Q35, Q44 and 2025 Q2 (letter-shift codes). Learn the opposite pairs: A-Z, E-V, I-R, M-N, O-L.")
add(CO, "If Z = 78 and CAT = 72, then what is the value of BOX?",
    ["123", "41", "120", "126"],
    "Why: Z is the 26th letter and 78 = 3 × 26, so every letter is worth three times its place. CAT = 3 × (3 + 1 + 20) = 72, which checks. "
    "BOX = 3 × (2 + 15 + 24) = 3 × 41 = 123. Trap: 41 forgets to multiply by 3. "
    "Grew from: 2025 Q43 (N = 28, ORE = 76) and Q42 (MOST = 134). Find the multiplier from the single letter first.")
# ---- Ranking, order and dictionary order (5)
add(RA, "If the following words are arranged in the order in which they appear in a dictionary, which word will be fourth?\nMention, Mentor, Menace, Memory, Merit",
    ["Mentor", "Mention", "Menace", "Merit"],
    "Why: compare letter by letter. MEM comes before MEN, and MEN before MER: Memory, then the three MEN words, then Merit. "
    "Among the MEN words: Menace (MENA) before MENT. Mention and Mentor share MENT; the fifth letters are I and O, so Mention comes first. "
    "Order: Memory, Menace, Mention, Mentor, Merit. Fourth = Mentor. "
    "Grew from: 2021 Q42 and 2025 Q16, Q26, Q28 (dictionary order, every year). Go to the first letter that differs.")
add(RA, "In a row of boys, Pratap is 15th from the left and Qasim is 22nd from the right. When they interchange their places, Pratap becomes 27th from the left. How many boys are there in the row?",
    ["48", "49", "47", "36"],
    "Why: after the swap Pratap stands where Qasim stood. That place is 27th from the left and (Qasim's old place) 22nd from the right. "
    "Total = 27 + 22 − 1 = 48. Trap: 49 forgets to take away the one boy counted twice; 36 = 15 + 22 − 1 uses the old places of two different boys. "
    "Grew from: 2025 Q31 (Aman and Gita swap places). Rule: one place counted from both ends gives left + right − 1.")
add(RA, "If the following surnames are arranged as in a telephone directory, which name will be fourth from the right end?\nSahoo, Samal, Sabat, Satapathy, Sahu",
    ["Sahoo", "Sahu", "Samal", "Sabat"],
    "Why: telephone-directory order is dictionary order. SAB, then SAH, then SAM, then SAT. The two SAH names: Sahoo (SAHO) before Sahu (SAHU) since O comes before U. "
    "Order from the left: Sabat, Sahoo, Sahu, Samal, Satapathy. Fourth from the right = second from the left = Sahoo. "
    "Trap: Samal is fourth from the left. "
    "Grew from: 2021 Q42 and 2025 Q28 (fourth from the right). With five words, fourth from the right is always second from the left.")
add(RA, "In a queue, Mohan is 15th from the front and Sohan is 21st from the back. Mohan is ahead of Sohan and there are 6 persons between them. How many persons are there in the queue?",
    ["42", "36", "41", "30"],
    "Why: Mohan is 15th from the front; 6 persons then Sohan, so Sohan is 15 + 6 + 1 = 22nd from the front. He is also 21st from the back. "
    "Total = 22 + 21 − 1 = 42. (Same as 15 + 6 + 21.) Trap: 36 = 15 + 21 forgets the 6 between them. "
    "Grew from: 2025 Q44 (Bhavuk 7th from left, Bhavan 16th from right, six between). 'Ahead of' tells you they do not overlap.")
add(RA, "In a row of 40 children, Anu is 13th from the left end and Binu is 17th from the right end. How many children are there between Anu and Binu?",
    ["10", "11", "9", "12"],
    "Why: Binu's place from the left = 40 − 17 + 1 = 24th. Anu is 13th. Children between them = 24 − 13 − 1 = 10. "
    "Trap: 11 forgets the − 1 (24 − 13 counts Binu as well). "
    "Grew from: 2025 Q31, Q32 and Q44 (places in a row). Turn both places into places from the same end first.")
# ---- Arithmetic reasoning (5)
add(AR, "A woman sold half of her mangoes and one more to the first customer, half of the rest and one more to the second customer, and half of the rest and one more to the third customer. "
        "She then had 2 mangoes left. How many mangoes did she have at first?",
    ["30", "28", "26", "34"],
    "Why: work backwards. Before the third customer: (2 + 1) × 2 = 6. Before the second: (6 + 1) × 2 = 14. Before the first: (14 + 1) × 2 = 30. "
    "Check forwards: 30 → gives 16, left 14 → gives 8, left 6 → gives 4, left 2. "
    "Trap: 26 subtracts the 1 instead of adding it when going backwards. "
    "Grew from: 2021 Q7 (the egg vendor sells half his eggs and half an egg). Going backwards: add back what was taken, then double.")
add(AR, "A patient has to take a tablet every 5 hours 20 minutes. He took the first tablet at 7:40 a.m. At what time will he take the fourth tablet?",
    ["11:40 p.m.", "6:20 p.m.", "1:00 a.m.", "9:00 p.m."],
    "Why: from the first to the fourth tablet there are 3 gaps, not 4. 3 × 5 h 20 min = 16 hours. 7:40 a.m. + 16 hours = 11:40 p.m. "
    "Trap: 6:20 p.m. is the third tablet (2 gaps); 1:00 a.m. counts 4 gaps. "
    "Grew from: 2021 Q24 (the doctor visits every 3 h 30 min). Rule: the nth event comes after n − 1 gaps.")
add(AR, "The average age of A, B and C is 30 years. The average age of A and B is 28 years, and that of B and C is 32 years. What is the age of B?",
    ["30 years", "28 years", "32 years", "26 years"],
    "Why: A + B + C = 3 × 30 = 90. A + B = 56, so C = 90 − 56 = 34. B + C = 64, so B = 64 − 34 = 30 years. "
    "Check: A = 56 − 30 = 26, and 26 + 30 + 34 = 90. "
    "Grew from: 2021 Q28 and 2025 Q33 (average age of A, B, C is 45 and of A, C, D is 51). Turn every average into a total first.")
add(AR, "A bag contains Rs 2,000 in notes of Rs 50 and Rs 100 only. If there are 28 notes in all, how many Rs 50 notes are there?",
    ["16", "12", "18", "20"],
    "Why: if all 28 were Rs 100 notes, the total would be Rs 2,800, which is Rs 800 too much. Each Rs 50 note in place of a Rs 100 note takes off Rs 50. "
    "800 ÷ 50 = 16 notes of Rs 50 (and 12 of Rs 100: 800 + 1,200 = 2,000). Trap: 12 is the number of Rs 100 notes. "
    "Grew from: 2018 Q16 (two kinds of tickets, two equations). The same trick works for heads and legs.")
add(AR, "A photograph 20 cm by 15 cm is pasted on a card so that a border 2.5 cm wide is left all round it. What is the area of the border?",
    ["200 cm²", "175 cm²", "150 cm²", "500 cm²"],
    "Why: the card is (20 + 5) by (15 + 5) = 25 × 20 = 500 cm². The photograph is 300 cm². Border = 500 − 300 = 200 cm². "
    "Trap: 175 cm² counts the four side strips (2 × 2.5 × (20 + 15)) but forgets the four corner squares (4 × 2.5 × 2.5 = 25); 500 cm² is the whole card. "
    "Grew from: 2018 Q29 (picture on an 8.5 × 10 inch sheet with a 1.5 inch margin all round). A border all round adds twice its width to each side.")
# ---- Blood relations (3)
add(BR, "A is the mother of B. B is the sister of C. D is the son of C. E is the wife of D. How is A related to E?",
    ["Husband's grandmother", "Mother-in-law", "Grandmother", "Aunt"],
    "Why: B and C are brother and sister (or sisters), so A is C's mother too. D is C's son, so A is D's grandmother. E is D's wife, so A is E's husband's grandmother. "
    "Trap: mother-in-law would be C (the husband's parent), not A. "
    "Grew from: 2018 Q11 (A is B's sister, C is B's mother, D is C's father ...). Draw the chain one line per sentence; mark the generation of each person.")
add(BR, "In a family of six persons A, B, C, D, E and F, there are two married couples. D is the grandmother of A and the mother of B. C is the wife of B and the mother of F. "
        "F is the granddaughter of E, and A is the brother of F. How many male members are there in the family?",
    ["3", "2", "4", "1"],
    "Why: C is B's wife, so B is male. D is the grandmother and the mother of B; the second couple must be D and E, so E is D's husband: male. "
    "A is the brother of F: male. F, C and D are female. Males: A, B, E = 3. "
    "Grew from: 2018 Q10 (six persons: two fathers, three brothers and a mother) and 2021 Q18-20 (family puzzle). List each person with a sex mark as you read.",
    a=0)
add(BR, "Directions: Rani and Shreshtha are a married couple having two daughters, Medha and Deepti. Deepti is married to Anurag who is the son of Garima and Tarun. "
        "Nidhi is the daughter of Anurag. Komal, who is Anurag's sister, is married to Harshit and has two sons, Aman and Prem. Prem is the grandson of Garima and Tarun.\n"
        "How is Komal related to Deepti?",
    ["Aunt", "Sister-in-law", "Sister", "None of these"],
    "Past question (2021 Q19), asked again. Why: Komal is Anurag's sister, and Anurag is Deepti's husband. The sister of one's husband is one's sister-in-law. "
    "The same 2021 set also asked: Aman and Nidhi are cousins (Q18), and Garima is Harshit's mother-in-law (Q20). "
    "Draw the tree: two families joined by the Deepti-Anurag marriage.",
    a=1, src="2021 Q19")

# ---- Analogy and classification (6)
add(AN, "Select the set in which the numbers are related in the same way as the numbers of the set (7, 4, 66).",
    ["(9, 5, 112)", "(6, 2, 70)", "(8, 3, 100)", "(5, 4, 20)"],
    "Why: (7, 4, 66): 2 × (7² − 4²) = 2 × (49 − 16) = 2 × 33 = 66. (9, 5): 2 × (81 − 25) = 2 × 56 = 112. Yes. "
    "(6, 2) would give 64, (8, 3) would give 110, (5, 4) would give 18. "
    "Grew from: 2021 Q10 = Q43 (24, 10, 392) and 2025 Q25 (18, 6, 216). Try a × b, a² ± b², (a ± b)² and then a small multiplier.")
add(AN, "Choose the odd number out:\n91, 119, 133, 127",
    ["127", "91", "119", "133"],
    "Why: 91 = 7 × 13, 119 = 7 × 17, 133 = 7 × 19: all multiples of 7. 127 is a prime number. "
    "Trap: 91 looks prime but is 7 × 13. "
    "Grew from: 2018 Q24, 2021 Q22, Q23 and 2025 Q40 (odd one out). With numbers, test: prime, square, cube, multiple of 7, 11 or 13.")
add(AN, "These questions are based on the five words given below:\nODE ICE ANT EGO MAP\n"
        "If the first letter of each word is changed to the next letter in the English alphabet, how many of the words thus formed will have no vowel?",
    ["None", "One", "Two", "Three"],
    "Why: ODE → PDE (E), ICE → JCE (E), ANT → BNT (no vowel), EGO → FGO (O), MAP → NAP (A). Only BNT has no vowel: One. "
    "Trap: the first letters O, I, A, E were all vowels and they all become consonants, but the other letters keep a vowel in four words. "
    "Grew from: 2021 Q41 and 2025 Q27 (five three-letter words, same frame twice). Write the new words down; never do them in your head.",
    a=1)
add(AN, "Choose the odd one out:\nKonark, Lingaraj, Mukteswar, Hirakud",
    ["Hirakud", "Konark", "Lingaraj", "Mukteswar"],
    "Why: Konark (Sun Temple), Lingaraj and Mukteswar (both in Bhubaneswar) are temples of Odisha. Hirakud is a dam on the Mahanadi near Sambalpur. "
    "Grew from: 2018 Q24, 2021 Q22, Q23 and 2025 Q40 (odd one out). Odisha places are a likely next set.")
add(AN, "3 : 26 :: 5 : ?",
    ["124", "126", "25", "120"],
    "Why: 3³ − 1 = 27 − 1 = 26. So 5³ − 1 = 125 − 1 = 124. Trap: 126 = 5³ + 1. "
    "Grew from: 2018 Q40 (34 is related to 12 as 59 is related to ?) and 2021 Q10, 2025 Q25 (number sets). Check squares and cubes ± 1 first.")
add(AN, "Directions: These questions are based on five words given below:\nTHE MOD CPU RAM SHE\n"
        "If the third alphabet in each of the word is changed to the next alphabet in English alphabetical order, how many words thus formed have more than two vowel?",
    ["None", "One", "Two", "Three"],
    "Past question (2021 Q41), asked again. Why: THE → THF, MOD → MOE, CPU → CPV, RAM → RAN, SHE → SHF. Vowels: 0, 2 (O, E), 0, 1, 0. "
    "No word has more than two vowels: None. Trap: MOE has exactly two, not more than two. "
    "2025 Q27 used the same frame with LAP BUT CAR SON HID.",
    a=0, src="2021 Q41")

# ---- Non-verbal series (2), figures
def cell_box(x, y): return rect(x, y, 70, 70)
def arrow_cell(x, y, deg, fx=1):
    cx, cy = x + 35, y + 35
    pts = move([(0, 22), (0, -22)], cx, cy, deg, fx)
    head = move([(-7, -12), (0, -22), (7, -12)], cx, cy, deg, fx)
    d = move([(-10, 10)], cx, cy, deg, fx)[0]
    bar = move([(-8, 22), (8, 22)], cx, cy, deg, fx)
    return cell_box(x, y) + line(*pts[0], *pts[1]) + poly(head, False) + line(*bar[0], *bar[1]) + dot(d[0], d[1], 3.4)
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
F34 = series_fig([(0,), (135,), (270,), (45,), None], [(180, -1), (225,), (180,), (90,)], arrow_cell)
add(NV, "Which answer figure will come in place of the question mark (?) in the series?",
    ["1", "2", "3", "4"],
    "Why: the whole figure (the arrow with its dot and its bar) turns 135° clockwise each step: up, then down-right, then left, then up-right. "
    "Next: 45° + 135° = 180°, so the arrow points straight down, with the dot still on the arrow's left side: figure (3). "
    "(1) points down but is the mirror image (the dot is on the wrong side), (2) turned 180° from the last figure instead of 135°, (4) points right. "
    "Grew from: the five non-verbal series of 2025 (Q7, Q20, Q34, Q35). New twist: a turn of 135°, so the figure seems to jump about. Follow one mark (the dot) when it turns.",
    k="fig", a=2, f=F34)

def oct_cell(x, y, shaded):
    cx, cy = x + 35, y + 35
    B = [(cx, y), (x + 70, y), (x + 70, cy), (x + 70, y + 70), (cx, y + 70), (x, y + 70), (x, cy), (x, y)]
    b = ""
    for i in shaded: b += fillp([(cx, cy), B[i % 8], B[(i + 1) % 8]])
    b += cell_box(x, y) + line(x, y, x + 70, y + 70) + line(x + 70, y, x, y + 70) + line(cx, y, cx, y + 70) + line(x, cy, x + 70, cy)
    return b
F35 = series_fig([([0],), ([1, 2],), ([2, 3, 4],), ([3, 4, 5, 6],), None],
                 [([3, 4, 5, 6, 7],), ([4, 5, 6, 7, 0],), ([4, 5, 6, 7],), ([0, 1, 2, 3, 4],)], oct_cell)
add(NV, "Find the figure that comes next in the series.",
    ["1", "2", "3", "4"],
    "Why: two things change. The number of grey parts goes 1, 2, 3, 4, so next is 5. The first grey part moves one place clockwise each step "
    "(the part just right of the top line, then the next, and so on), and the grey block grows clockwise from it. "
    "Figure 4 starts at the fourth part; the next starts at the fifth part (just left of the bottom line) and runs clockwise for five parts, ending at the first part again: figure (2). "
    "(1) has five parts but starts one place too early, (3) has only four, (4) starts at the top again. "
    "Grew from: the five non-verbal series of 2025 (Q7, Q20, Q34, Q35). New rule: the shading count and its starting place change together.",
    k="fig", a=1, f=F35)

# ---- Mirror and water images (4)
add(MI, "A clock seen in a mirror shows the time 2:50. What will the actual time be 40 minutes later?",
    ["9:50", "9:10", "3:30", "10:30"],
    "Why: actual time = 11:60 − time in the mirror = 11:60 − 2:50 = 9:10. Forty minutes later it is 9:50. "
    "Trap: 9:10 is the actual time now; 3:30 adds 40 minutes to the mirror time. "
    "Grew from: 2018 Q46, Q47 and 2021 Q50 (clock in a mirror, three times). Shortcut: subtract from 11:60 (or from 23:60 for a 24-hour clock).")
F37 = text_fig("SAMBALPUR27", ["rev", "flipeach", "mirror", "water"])
add(MI, "Choose the correct mirror image of the group of characters (X) when the mirror is placed on the line M.",
    ["1", "2", "3", "4"],
    "Why: a mirror on the right reverses the order (7 comes first, S last) and flips every character sideways. Figure (3) does both. "
    "(1) reverses the order but does not flip the characters, (2) flips each character but keeps the order, (4) is the water image. "
    "Letters that look the same in a mirror: A H I M O T U V W X Y; here look at S, B, P, R, 2 and 7. "
    "Grew from: 2018 Q44, 2021 Q46 (TARAIN1014A, asked twice) and 2025 Q36 (EFFECTIVE).",
    k="fig", a=2, f=F37)

def shape_parts(parts, cx, cy, fx=1, fy=1, deg=0):
    b = ""
    for p in parts:
        if p[0] == "poly": b += poly(move(p[1], cx, cy, deg, fx, fy), p[2])
        elif p[0] == "fill": b += '<polygon points="%s" fill="%s"/>' % (" ".join("%g,%g" % q for q in move(p[1], cx, cy, deg, fx, fy)), GREY)
        elif p[0] == "ring": b += ring(*move([p[1]], cx, cy, deg, fx, fy)[0], p[2])
        elif p[0] == "dot": b += dot(*move([p[1]], cx, cy, deg, fx, fy)[0], p[2])
    return b
LAMP = [("poly", [(-22, 24), (16, 24)], False), ("poly", [(-14, 24), (-14, -14), (6, -26)], False),
        ("fill", [(6, -26), (22, -14), (10, -6)]), ("poly", [(6, -26), (22, -14), (10, -6)], True),
        ("ring", (8, 12), 5), ("dot", (-22, -22), 3)]
b = lab(150, 55, "(X)") + rect(190, 15, 80, 80) + shape_parts(LAMP, 230, 55) + line(290, 10, 290, 100, True, BLUE) + tx(300, 55, "M", 11, "start", BLUE)
b += line(10, 115, 510, 115, True)
b += four_options(135, [lambda x, y: shape_parts(LAMP, x, y, -1, 1), lambda x, y: shape_parts(LAMP, x, y, 1, -1),
                        lambda x, y: shape_parts(LAMP, x, y, 1, 1, 180), lambda x, y: shape_parts(LAMP, x, y, 1, 1, 90)])
F38 = svg(520, 240, b)
add(MI, "Choose the correct mirror image of the figure (X) when the mirror is placed on its right side (line M).",
    ["1", "2", "3", "4"],
    "Why: a mirror on the right swaps left and right and keeps top and bottom. In (X) the lamp stands on a base, its arm bends to the right, "
    "the grey shade is at the top right, the ring is at the lower right and the dot at the top left. "
    "In the image the arm bends to the left, the shade is at the top left, the ring at the lower left and the dot at the top right; the base stays at the bottom: figure (1). "
    "(2) is the water image (base at the top), (3) is turned half round, (4) is turned a quarter round. "
    "Grew from: 2021 Q48 and 2025 Q8, Q39 (mirror image of a figure, three times). Check one part at a time.",
    k="fig", a=0, f=F38)
F39 = text_fig("BALASORE19", ["mirror", "revwater", "rot180", "water"], water=True)
add(MI, "Choose the correct water image of the group of characters (X). (The line W is the water surface.)",
    ["1", "2", "3", "4"],
    "Why: a water image turns every character upside down and keeps the order from left to right (B first, 9 last). Figure (4) does exactly that. "
    "(1) is the mirror image, (2) turns the characters upside down but also reverses the order, (3) is the group turned half round. "
    "B, E and O look almost the same in water, so judge by A, L, S, R, 1 and 9. "
    "Grew from: 2018 Q44, 2021 Q46, 2025 Q36 (images of letter groups) and 2021 Q47 (water image).",
    k="fig", a=3, f=F39)

# ---- Cubes, dice, paper folding (5)
F40 = svg(520, 135, iso(170, 62, 40, "6", "2", "4") + lab(170, 124, "I") + iso(350, 62, 40, "4", "3", "6") + lab(350, 124, "II"))
add(CU, "Two positions of the same die are shown. Which number is on the face opposite 2?",
    ["3", "1", "5", "6"],
    "Why: both positions show 6 and 4. Only two faces touch both 6 and 4 (the two ends of the edge where 6 and 4 meet), and those two faces are opposite each other. "
    "The third faces seen are 2 (in I) and 3 (in II), so 2 and 3 are opposite. "
    "Rule: when two positions share two faces, the two faces left over are opposite. "
    "Grew from: 2021 Q40 (three positions: opposite 2) and 2025 Q9, Q37 (two positions).",
    f=F40)
F41 = svg(520, 135, "".join(iso(75 + i * 123, 62, 36, *v) + lab(75 + i * 123, 124, "(%d)" % (i + 1))
                            for i, v in enumerate([("1", "2", "3"), ("6", "4", "5"), ("3", "5", "2"), ("4", "1", "2")])))
add(CU, "The opposite faces of a die always add up to 7. Which of the following positions is NOT possible for this die?",
    ["1", "2", "3", "4"],
    "Why: faces that add to 7 (1 and 6, 2 and 5, 3 and 4) are opposite, so they can never be seen together. "
    "(3) shows 5 and 2 side by side; 5 + 2 = 7, so this view is impossible. "
    "(1) 1, 2, 3; (2) 6, 4, 5; (4) 4, 1, 2: no two of them add to 7. "
    "Grew from: 2018 Q36 (which adjacency is true for a die with given opposites) and 2025 Q9, Q37. Learn the standard pairs: 1-6, 2-5, 3-4.",
    k="fig", a=2, f=F41)
add(CU, "A cube of side 125 cm is painted red on all the faces and then cut into smaller cubes of sides 25 cm each. Find the number of smaller cubes having atleast two faces painted.",
    ["44", "48", "36", "52"],
    "Past question (2025 Q45), asked again. Why: 125 ÷ 25 = 5 cubes along each edge. At least two faces = three faces (the 8 corners) + exactly two faces "
    "(the edge cubes without corners: 12 edges × (5 − 2) = 36). 8 + 36 = 44. "
    "Trap: 36 counts only the two-face cubes. Rules for n along an edge: 3 faces = 8, 2 faces = 12(n − 2), 1 face = 6(n − 2)², none = (n − 2)³.",
    src="2025 Q45")
def fold_fig():
    s = 0.62
    def P(ox, oy, x, y): return (ox + x * s, oy + y * s)
    b = ""
    o1 = (22, 18)   # step 1: whole square; top half folds down over the bottom half
    b += fillp([P(*o1, 0, 0), P(*o1, 100, 0), P(*o1, 100, 50), P(*o1, 0, 50)])
    b += rect(o1[0], o1[1], 62, 62) + line(*P(*o1, 0, 50), *P(*o1, 100, 50), True)
    b += tx(110, 50, "→", 18)
    o2 = (140, 18)  # step 2: bottom half; left half folds over the right half
    b += fillp([P(*o2, 0, 50), P(*o2, 50, 50), P(*o2, 50, 100), P(*o2, 0, 100)])
    b += rect(*P(*o2, 0, 50), 62, 31) + line(*P(*o2, 50, 50), *P(*o2, 50, 100), True)
    b += tx(228, 50, "→", 18)
    o3 = (258, 18)  # step 3: bottom-right quarter with two holes
    b += rect(*P(*o3, 50, 50), 31, 31) + ring(*P(*o3, 58, 58), 3) + ring(*P(*o3, 92, 92), 3)
    b += lab(53, 98, "1") + lab(171, 98, "2") + lab(304, 98, "3")
    b += line(10, 115, 510, 115, True)
    opts = [[(42, 42), (58, 42), (42, 58), (58, 58), (8, 8), (92, 8), (8, 92), (92, 92)],
            [(42, 42), (58, 42), (42, 58), (58, 58)],
            [(42, 42), (58, 58), (8, 8), (92, 92)],
            [(42, 42), (58, 42), (42, 58), (58, 58), (8, 92), (92, 92)]]
    order = [2, 0, 3, 1]
    for i, k in enumerate(order):
        x = 35 + i * 125
        b += rect(x, 132, 70, 70)
        for hx, hy in opts[k]: b += ring(x + hx * 0.7, 132 + hy * 0.7, 3)
        b += lab(x + 35, 220, "(%d)" % (i + 1))
    return svg(520, 232, b)
add(CU, "A square sheet of paper is folded in half from top to bottom (step 1; the grey part folds over), then folded in half again from left to right (step 2), "
        "and two holes are punched through all the layers as shown (step 3). How will the sheet look when it is opened?",
    ["1", "2", "3", "4"],
    "Why: two folds make four layers, so each punch makes four holes: 2 × 4 = 8 holes. "
    "The hole near the corner where the two folds meet opens into four holes close together round the centre of the sheet. "
    "The hole near the open corner opens into four holes, one near each corner of the sheet. So: four round the centre and four at the corners = figure (2). "
    "(1) has only four of the eight holes in pairs, (3) has six, (4) has only the four centre holes. "
    "Grew from: 2018 Q35 (unfold a folded and cut paper). Count the layers first: holes punched × layers = holes when opened.",
    k="fig", a=1, f=fold_fig())
add(CU, "A cube is painted on all its faces except the bottom face. It is then cut into 64 equal small cubes. How many small cubes have exactly two faces painted?",
    ["20", "24", "16", "28"],
    "Why: 64 = 4 × 4 × 4. Two painted faces come in two places. (a) The four top edges, without their corners: 4 × 2 = 8 cubes (top + one side). "
    "(b) The four upright edges, below the top corner: 3 cubes each = 12 (two sides). The bottom cubes of these edges still have two sides painted; only the bottom is bare. "
    "8 + 12 = 20. Trap: 24 is the answer when all six faces are painted (12 edges × 2); then the bottom edges would count too. "
    "Grew from: 2021 Q4, Q5 and 2025 Q21, Q45 (painted cubes, every year). Twist: one face left unpainted changes every count.")
# ---- Grouping and counting figures (5)
b = rect(20, 60, 100, 100) + poly([(20, 60), (70, 10), (120, 60)], False) + line(20, 60, 120, 160) + line(120, 60, 20, 160) + line(70, 10, 70, 160)
F45 = svg(140, 170, b)
add(GR, "What is the minimum number of straight lines needed to draw the figure? (A square with both its diagonals, a roof on top, and a line from the top of the roof straight down to the middle of the bottom side.)",
    ["9", "8", "10", "7"],
    "Why: count the lines, not the pieces. The square: 4 sides. The roof: 2 slanting lines. The two diagonals of the square: 2. "
    "The line from the top of the roof down to the middle of the bottom side passes through the centre of the square, so it is one straight line, not two. Total 4 + 2 + 2 + 1 = 9. "
    "Trap: 10 counts the middle line as two pieces (above and below the centre). "
    "Grew from: 2021 Q8, Q26, Q39, Q49 (counting in figures). Straight lines are the 'next angle' of the counting family.",
    k="fig", a=0, f=F45)

def nine_fig(draws):
    b = ""
    for i, fn in enumerate(draws):
        x = 15 + i * 56
        b += fn(x + 26, 46) + lab(x + 26, 90, str(i + 1))
    return svg(520, 104, b)
G46 = [
    lambda x, y: poly([(x - 18, y - 4), (x - 4, y - 20), (x + 20, y - 10), (x + 14, y + 18), (x - 14, y + 16)]),          # 1 pentagon
    lambda x, y: poly([(x - 20, y + 18), (x + 20, y + 18), (x - 4, y - 20)]) + line(x - 4, y - 20, x + 2, y + 18),         # 2 triangle + line
    lambda x, y: poly([(x, y - 22), (x + 14, y - 4), (x, y + 22), (x - 14, y - 4)]),                                      # 3 kite
    lambda x, y: poly([(x - 20, y - 16), (x + 20, y - 4), (x - 8, y + 20)]),                                             # 4 triangle
    lambda x, y: poly([(x - 20, y), (x - 8, y - 20), (x + 14, y - 16), (x + 20, y + 8), (x - 4, y + 20)]) + line(x - 20, y, x + 20, y + 8),  # 5 pentagon + line
    lambda x, y: poly([(x - 20, y + 16), (x + 20, y + 16), (x + 10, y - 16), (x - 14, y - 16)]) + line(x - 14, y - 16, x + 20, y + 16),     # 6 trapezium + line
    lambda x, y: poly([(x - 18, y - 18), (x + 18, y - 12), (x + 12, y + 18), (x - 20, y + 10)]),                          # 7 four sides
    lambda x, y: poly([(x - 16, y + 20), (x + 16, y + 20), (x + 16, y - 4), (x, y - 20), (x - 16, y - 4)]),               # 8 house (5)
    lambda x, y: poly([(x - 22, y + 10), (x + 22, y + 10), (x + 6, y - 8)]),                                             # 9 flat triangle
]
add(GR, "Group the nine figures into three classes on the basis of identical properties.",
    ["2, 5, 6; 1, 4, 9; 3, 7, 8", "2, 4, 9; 3, 6, 7; 1, 5, 8", "2, 4, 6; 3, 7, 9; 1, 5, 8", "1, 2, 4; 3, 6, 9; 5, 7, 8"],
    "Why: count the sides of the outer outline (a line drawn inside does not change it). Three sides: 2, 4, 9. Four sides: 3, 6, 7. Five sides: 1, 5, 8. "
    "The lines inside 2, 5 and 6 are there to mislead: they fall in three different classes. "
    "Grew from: 2025 Q10, Q11, Q23, Q46 (group nine figures). The number of sides is the first thing to test.",
    k="fig", a=1, f=nine_fig(G46))

def strip_fig():
    # rectangle 0..3 wide, 0..2 tall (unit 40); verticals at 1 and 2 full height; horizontal at 1 over the left two columns only
    u, ox, oy = 40, 20, 15
    P = lambda x, y: (ox + x * u, oy + y * u)
    b = rect(ox, oy, 3 * u, 2 * u) + line(*P(1, 0), *P(1, 2)) + line(*P(2, 0), *P(2, 2)) + line(*P(0, 1), *P(2, 1))
    return svg(160, 100, b)
add(GR, "How many rectangles (squares included) are there in the figure?",
    ["10", "12", "15", "18"],
    "Why: the figure has four upright lines (the two sides and two inside lines, all full height) and a line across the middle that runs only under the left two columns. "
    "Full-height rectangles: choose any two of the four upright lines: 6. "
    "Half-height rectangles (top row or bottom row): they need the middle line under them, so they can use only the first three upright lines: 3 in the top row and 3 in the bottom row = 6. "
    "Total 6 + 6 = 12. Trap: 18 treats the middle line as if it ran right across (6 + 6 + 6). "
    "Grew from: 2021 Q49 (rectangles in a diagram). Method: count the pairs of upright lines for each band of height.",
    k="fig", a=1, f=strip_fig())

def sectors(cx, cy, r, n, shaded, start=-90):
    b = ""
    for i in shaded:
        a1, a2 = math.radians(start + 360 / n * i), math.radians(start + 360 / n * (i + 1))
        b += '<path d="M%g %g L%.1f %.1f A%g %g 0 0 1 %.1f %.1f Z" fill="%s" stroke="none"/>' % (
            cx, cy, cx + r * math.cos(a1), cy + r * math.sin(a1), r, r, cx + r * math.cos(a2), cy + r * math.sin(a2), SHADE)
    b += ring(cx, cy, r)
    for i in range(n):
        a = math.radians(start + 360 / n * i)
        b += line(cx, cy, round(cx + r * math.cos(a), 1), round(cy + r * math.sin(a), 1))
    return b
def sq_quarters(cx, cy, shaded):
    q = [(cx - 18, cy - 18), (cx, cy - 18), (cx, cy), (cx - 18, cy)]
    b = "".join(fillp([(x, y), (x + 18, y), (x + 18, y + 18), (x, y + 18)]) for x, y in [q[i] for i in shaded])
    return b + rect(cx - 18, cy - 18, 36, 36) + line(cx, cy - 18, cx, cy + 18) + line(cx - 18, cy, cx + 18, cy)
def sq_diag(cx, cy, shaded):
    T, R_, B_, L = [(cx - 18, cy - 18), (cx + 18, cy - 18)], [(cx + 18, cy - 18), (cx + 18, cy + 18)], [(cx + 18, cy + 18), (cx - 18, cy + 18)], [(cx - 18, cy + 18), (cx - 18, cy - 18)]
    b = "".join(fillp([(cx, cy)] + e) for e in [[T, R_, B_, L][i] for i in shaded])
    return b + rect(cx - 18, cy - 18, 36, 36) + line(cx - 18, cy - 18, cx + 18, cy + 18) + line(cx + 18, cy - 18, cx - 18, cy + 18)
def sq_strips(cx, cy, shaded):
    b = "".join(fillp([(cx - 18 + 9 * i, cy - 18), (cx - 9 + 9 * i, cy - 18), (cx - 9 + 9 * i, cy + 18), (cx - 18 + 9 * i, cy + 18)]) for i in shaded)
    return b + rect(cx - 18, cy - 18, 36, 36) + "".join(line(cx - 18 + 9 * i, cy - 18, cx - 18 + 9 * i, cy + 18) for i in (1, 2, 3))
def hexa(cx, cy, shaded):
    V = [(round(cx + 20 * math.cos(math.radians(-90 + 60 * i)), 1), round(cy + 20 * math.sin(math.radians(-90 + 60 * i)), 1)) for i in range(6)]
    b = "".join(fillp([(cx, cy), V[i], V[(i + 1) % 6]]) for i in shaded)
    return b + poly(V) + "".join(line(cx, cy, *v) for v in V)
G48 = [
    lambda x, y: sectors(x, y, 20, 4, [0, 2]),     # 1 circle, 2 shaded
    lambda x, y: sq_quarters(x, y, [1]),            # 2 square, 1
    lambda x, y: hexa(x, y, [0, 1, 3]),             # 3 hexagon, 3
    lambda x, y: sectors(x, y, 20, 6, [1, 2, 4]),  # 4 circle, 3
    lambda x, y: sq_diag(x, y, [0, 1]),             # 5 square, 2
    lambda x, y: sectors(x, y, 20, 2, [1]),        # 6 circle, 1
    lambda x, y: sq_strips(x, y, [0, 1, 3]),        # 7 square, 3
    lambda x, y: hexa(x, y, [4]),                   # 8 hexagon, 1
    lambda x, y: sectors(x, y, 20, 8, [2, 6]),     # 9 circle, 2
]
add(GR, "Divide the nine figures into three groups of three, each group sharing one common property.",
    ["1, 4, 6; 2, 5, 7; 3, 8, 9", "2, 6, 9; 1, 5, 8; 3, 4, 7", "2, 6, 8; 1, 5, 9; 3, 4, 7", "1, 3, 6; 2, 8, 9; 4, 5, 7"],
    "Why: the shapes do not split into threes (four circles, three squares, two hexagons), so look at the shading. "
    "Count the grey parts in each figure: one grey part in 2, 6, 8; two grey parts in 1, 5, 9; three grey parts in 3, 4, 7. "
    "Do not compare how much of the figure is grey (half of 1 is grey, but only a quarter of 9): count the parts. "
    "Grew from: 2025 Q10, Q11, Q23, Q46 (group nine figures, five questions in 2025). New rule: the number of shaded parts.",
    k="fig", a=2, f=nine_fig(G48))

G49 = [
    lambda x, y: ring(x, y, 18),                                                                                   # 1 one piece
    lambda x, y: rect(x - 20, y - 8, 14, 14) + rect(x + 4, y - 8, 14, 14),                                        # 2 two squares apart
    lambda x, y: dot(x - 14, y + 10, 3.5) + dot(x, y - 12, 3.5) + dot(x + 14, y + 10, 3.5),                        # 3 three dots
    lambda x, y: rect(x - 20, y - 6, 20, 20) + ring(x + 10, y + 4, 10),                                            # 4 square touching circle
    lambda x, y: line(x - 18, y - 18, x + 18, y + 18) + line(x + 18, y - 18, x - 18, y + 18),                      # 5 cross (one piece)
    lambda x, y: line(x - 18, y - 10, x + 18, y - 10) + line(x - 18, y + 10, x + 18, y + 10),                      # 6 two parallel lines
    lambda x, y: rect(x - 20, y - 20, 40, 40) + ring(x, y, 9),                                                     # 7 circle inside square, apart
    lambda x, y: line(x - 18, y - 16, x - 18, y + 16) + line(x, y - 16, x, y + 16) + line(x + 18, y - 16, x + 18, y + 16),  # 8 three lines
    lambda x, y: poly([(x - 20, y + 16), (x - 4, y + 16), (x - 12, y + 2)]) + ring(x + 12, y + 8, 7) + dot(x, y - 14, 3.5),  # 9 three pieces
]
add(GR, "Group the nine figures into three classes on the basis of identical properties.",
    ["1, 4, 7; 2, 5, 6; 3, 8, 9", "1, 5, 7; 2, 4, 6; 3, 8, 9", "1, 4, 5; 2, 3, 6; 7, 8, 9", "1, 4, 5; 2, 6, 7; 3, 8, 9"],
    "Why: count the separate pieces in each figure (parts that touch or cross make one piece). "
    "One piece: 1 (circle), 4 (a square and a circle touching), 5 (two lines crossing). "
    "Two pieces: 2 (two squares apart), 6 (two lines that never meet), 7 (a circle inside a square, not touching). "
    "Three pieces: 3 (three dots), 8 (three lines), 9 (a triangle, a circle and a dot). Answer: 1, 4, 5; 2, 6, 7; 3, 8, 9. "
    "Trap: 7 looks like one figure, but the circle does not touch the square. "
    "Grew from: 2025 Q10, Q11, Q23, Q46 (grouping). New rule: the number of separate pieces.",
    k="fig", a=3, f=nine_fig(G49))

# ---- Embedded figures (1)
def em_opt(x, y, kind):
    s = 80
    if kind == "diag":   return rect(x, y, s, s) + line(x, y + s, x + s, y)
    if kind == "right":  return rect(x, y, s, s) + line(x, y + s, x + s, y) + line(x + s / 2, y, x + s / 2, y + s) + line(x, y + s / 2, x + s, y + s / 2)
    if kind == "wrong":  return rect(x, y, s, s) + line(x, y, x + s, y + s) + line(x, y + s / 2, x + s, y + s / 2)
    if kind == "tri":    return poly([(x, y), (x, y + s), (x + s, y + s)]) + line(x, y + s / 2, x + s / 2, y + s / 2)
b = lab(150, 50, "(X)") + poly([(200, 70), (240, 70), (240, 30)])
b += line(10, 92, 510, 92, True)
for i, kind in enumerate(["diag", "wrong", "tri", "right"]):
    x = 25 + i * 125
    b += em_opt(x, 108, kind) + lab(x + 40, 204, "(%d)" % (i + 1))
F50 = svg(520, 215, b)
add(EM, "Which answer figure contains the figure (X) as its part (same size, same way up)?",
    ["1", "2", "3", "4"],
    "Why: (X) is a right-angled triangle with the right angle at the bottom right; its two short sides are half the width of the answer squares, and the long side slopes up to the right. "
    "In (4) the two middle lines cut the square into four quarters, and the diagonal from bottom left to top right cuts the bottom-left quarter into two: "
    "its lower half is exactly (X) (the top-right quarter hides a second copy). "
    "(1) has the same slope but the triangles are twice as big. (2) and (3) have half-size triangles, but the long side slopes down to the right (they are mirror images of (X)). "
    "Grew from: 2025 Q12 and Q13 (which figure hides (X), twice in 2025). Check size, then the way the figure faces.",
    k="fig", a=3, f=F50)

# ================================================================ MATHEMATICS (50)
# ---- Arithmetic (26)
add(ARI, "A farm has 40 hens, 25 goats, 12 cows and some farm workers. The total number of feet is 196 more than the total number of heads. How many workers are there?",
    ["45", "39", "51", "37"],
    "Why: feet = 40 × 2 + 25 × 4 + 12 × 4 + 2k = 228 + 2k. Heads = 40 + 25 + 12 + k = 77 + k. "
    "(228 + 2k) − (77 + k) = 196, so 151 + k = 196 and k = 45. "
    "Shortcut: each animal or person adds (feet − 1) to the gap: hens 1, goats and cows 3, workers 1. 40 + 75 + 36 + k = 196 gives k = 45. "
    "Grew from: 2025 Q75 (hens, goats, camels and keepers: feet exceed heads by 224).",
    calc="196-(40*1+25*3+12*3)")
add(ARI, "A man crosses a bridge 750 m long in 3 minutes 45 seconds. If he increases his speed by 20%, what will his speed be?",
    ["14.4 km/h", "12 km/h", "13.2 km/h", "15 km/h"],
    "Why: 3 min 45 s = 225 s. Speed = 750 ÷ 225 = 10/3 m/s = 10/3 × 18/5 = 12 km/h. 20% more: 12 × 1.2 = 14.4 km/h. "
    "Trap: 12 km/h is his speed before the increase. "
    "Grew from: 2018 Q62, 2021 Q62 and 2025 Q54, Q64 (speed and time). m/s to km/h: × 18/5.",
    calc="750/225*18/5*1.2")
add(ARI, "Four bells begin to toll together at 9 a.m. and then toll at intervals of 9, 12, 15 and 18 seconds. How many times will they toll together in 45 minutes, including the first time at 9 a.m.?",
    ["16", "15", "17", "14"],
    "Why: they toll together every L.C.M.(9, 12, 15, 18) = 180 seconds = 3 minutes. In 45 minutes there are 45 ÷ 3 = 15 gaps. "
    "Counting the toll at 9 a.m. as well: 15 + 1 = 16. Trap: 15 leaves out the first toll. "
    "Grew from: 2018 Q53, 2021 Q53 and 2025 Q61, Q79, Q84 (H.C.F. and L.C.M.). 'Together again' means L.C.M.",
    calc="45*60/180+1")
add(ARI, "24 men working 9 hours a day can build a wall 160 m long in 15 days. In how many days can 30 men working 6 hours a day build a wall 200 m long?",
    ["22.5", "18", "20", "24"],
    "Why: men × hours × days ÷ work stays the same. 24 × 9 × 15 ÷ 160 = 30 × 6 × D ÷ 200. "
    "Left side: 3240 ÷ 160 = 20.25. So 180D = 20.25 × 200 = 4050 and D = 22.5 days. "
    "Grew from: 2025 Q77 (15 men, 9 hours, 16 days). Formula: M1H1D1/W1 = M2H2D2/W2. More work and fewer hours both push the days up.",
    calc="24*9*15*200/(160*30*6)")
add(ARI, "Ten years ago, A was three times as old as B. Ten years from now, A will be twice as old as B. What is A's present age?",
    ["70 years", "60 years", "50 years", "80 years"],
    "Why: A − 10 = 3(B − 10), so A = 3B − 20. A + 10 = 2(B + 10), so A = 2B + 10. "
    "3B − 20 = 2B + 10 gives B = 30 and A = 70 years. Check: 10 years ago 60 and 20 (3 times); 10 years on 80 and 40 (2 times). "
    "Trap: 60 is A's age ten years ago, 80 his age ten years from now. "
    "Grew from: 2025 Q52 and Q85 (ages). Write one equation per time.",
    calc="70")
add(ARI, "A clock is set right at 5 a.m. The clock loses 16 minutes in 24 hours. What will be the true time when the clock indicates 10 p.m. on 4th day?",
    ["9 p.m.", "15 p.m.", "11 p.m.", "13 p.m."],
    "Past question (2025 Q55), asked again. Why: from 5 a.m. on day 1 to 10 p.m. on day 4 the clock shows 3 days 17 hours = 89 hours. "
    "In 24 true hours the clock shows 24 h − 16 min = 23 h 44 min = 356/15 hours. True time = 89 × 24 ÷ (356/15) = 90 hours. "
    "90 hours after 5 a.m. on day 1 is 11 p.m. on day 4. (The options '15 p.m.' and '13 p.m.' are printed as in the paper and cannot be times.) "
    "Rule: a slow clock shows less than the true time, so the true time is later than the clock.",
    a=2, nocalc=True, src="2025 Q55")
add(ARI, "Pipes A and B can fill a tank in 10 hours and 15 hours. Pipe C can empty the full tank in 12 hours. All three are opened at 8 a.m. when the tank is empty, and pipe C is closed at 12 noon. "
         "At what time will the tank be full?",
    ["4 p.m.", "8 p.m.", "2 p.m.", "6 p.m."],
    "Why: with all three open the tank gains 1/10 + 1/15 − 1/12 = (6 + 4 − 5)/60 = 1/12 an hour. In 4 hours (8 a.m. to noon) it is 4/12 = 1/3 full. "
    "Then A and B fill 1/10 + 1/15 = 1/6 an hour, so the other 2/3 takes 4 hours: full at 4 p.m. "
    "Trap: 8 p.m. is when it would be full if C were never closed (12 hours). "
    "Grew from: 2025 Q74, Q91 and Q97 (pipes, three questions in 2025). Take the L.C.M. (60) as the tank: A fills 6, B 4, C empties 5 an hour.",
    nocalc=True)
add(ARI, "A, B and C rent a pasture. A puts in 12 cows for 4 months, B 15 cows for 6 months and C 18 cows for 3 months. If the rent is Rs 9,600, how much must B pay?",
    ["Rs 4,500", "Rs 3,200", "Rs 2,400", "Rs 2,700"],
    "Why: share by cow-months. A 12 × 4 = 48, B 15 × 6 = 90, C 18 × 3 = 54. Total 192. B pays 90/192 × 9,600 = 90 × 50 = Rs 4,500. "
    "Trap: Rs 3,200 splits the rent equally. A pays 2,400 and C 2,700. "
    "Grew from: 2025 Q63 and Q81 (partnership: money × months). Same rule: cows × months.",
    calc="90/192*9600")
add(ARI, "What is the least number by which 1176 must be multiplied to make it a perfect square?",
    ["2", "3", "6", "7"],
    "Why: 1176 = 2 × 2 × 2 × 3 × 7 × 7 = 2³ × 3 × 7². In a perfect square every prime comes an even number of times. 2 is short of one more 2, and 3 of one more 3. "
    "Multiply by 2 × 3 = 6: 1176 × 6 = 7056 = 84². Trap: 2 or 3 alone fixes only one prime. "
    "Grew from: 2025 Q99 (square roots). Method: break the number into primes and pair them.",
    a=2, calc="6")
add(ARI, "If (1/5)^(3y) = 0.008, then the value of (0.25)^y is:",
    ["0.26", "0.24", "0.27", "0.25"],
    "Past question (2025 Q76), asked again. Why: 0.008 = 8/1000 = 1/125 = (1/5)³. So 3y = 3 and y = 1. (0.25)¹ = 0.25. "
    "Method: write both sides with the same base, then compare the powers.",
    a=3, calc="0.25", src="2025 Q76")
add(ARI, "What is the least five-digit number that is exactly divisible by 456?",
    ["10032", "10012", "10456", "9576"],
    "Why: the least five-digit number is 10000. 10000 ÷ 456 = 21 remainder 424. So add 456 − 424 = 32: 10000 + 32 = 10032 = 456 × 22. "
    "Trap: 9576 = 456 × 21 has only four digits. "
    "Grew from: 2025 Q56 (least number to subtract for divisibility by 17), Q70 and Q100. Rule: least n-digit multiple = smallest n-digit number + (divisor − remainder).",
    calc="456*22")
add(ARI, "A reduction of 25% in the price of rice enables a person to buy 5 kg more for Rs 1,200. What was the original price of rice per kg?",
    ["Rs 80", "Rs 60", "Rs 75", "Rs 64"],
    "Why: 25% of Rs 1,200 = Rs 300 is saved, and it buys the extra 5 kg at the new price. New price = 300 ÷ 5 = Rs 60 per kg. "
    "That is 75% of the old price, so the old price = 60 ÷ 0.75 = Rs 80 per kg. "
    "Trap: Rs 60 is the reduced price. "
    "Grew from: 2018 Q57, 2021 Q57 and 2025 Q57, Q58, Q94 (percentage). Shortcut: reduced price = (cut % × money) ÷ extra quantity.",
    calc="(0.25*1200/5)/0.75")
add(ARI, "What is the compound interest on Rs 8,000 for 1 year at 10% per annum, compounded half-yearly?",
    ["Rs 820", "Rs 800", "Rs 840", "Rs 410"],
    "Why: half-yearly means a rate of 10 ÷ 2 = 5% for each of 1 × 2 = 2 half-years. Amount = 8000 × 1.05 × 1.05 = 8,820. CI = Rs 820. "
    "Trap: Rs 800 is the simple interest (or yearly compounding). "
    "Grew from: 2018 Q60, 2021 Q60 (CI − SI) and 2025 Q78, Q90 (interest). Half-yearly: halve the rate, double the periods.",
    calc="8000*1.05**2-8000")
add(ARI, "After how many places of decimals will the decimal expansion of 17/1600 terminate?",
    ["3", "4", "5", "6"],
    "Why: 1600 = 2⁶ × 5². Multiply top and bottom by 5⁴ to make 10⁶: 17/1600 = 17 × 625/1,000,000 = 10625/1,000,000 = 0.010625. Six decimal places. "
    "Rule: a fraction in lowest terms terminates when its denominator is 2^m × 5^n, and it stops after the larger of m and n places (here 6). "
    "Grew from: 2015 Q52, Q53 and Q57 (real numbers: Euclid, irrational numbers, decimal expansions).",
    a=3, calc="6")
add(ARI, "A runs 7/4 times as fast as B. If A gives B a start of 300 m, how far must the winning post be from A's start so that A and B reach it at the same time?",
    ["700 m", "400 m", "525 m", "1000 m"],
    "Why: A's speed : B's speed = 7 : 4. In the same time A runs 7 parts while B runs 4 parts, so A gains 3 parts. "
    "The start is 300 m = 3 parts, so 1 part = 100 m and A runs 7 × 100 = 700 m. "
    "Trap: 400 m is the distance B runs. "
    "Grew from: 2025 Q60 and Q65 (races: beats by x m, start of x m). A dead heat means both finish together.",
    calc="300/3*7")
add(ARI, "By selling 36 oranges for a rupee, a man loses 20%. How many oranges for a rupee should he sell to gain 20%?",
    ["24", "30", "20", "28"],
    "Why: at a 20% loss he gets 80% of the cost. To gain 20% he needs 120%. The selling price per orange must go up in the ratio 120 : 80 = 3 : 2, "
    "so for the same rupee he gives 2/3 as many oranges: 36 × 2/3 = 24. "
    "Trap: 30 thinks only of 20% less oranges. "
    "Grew from: 2018 Q59, 2021 Q59 and 2025 Q72, Q89 (profit and loss). Rule: number for a rupee × (100 ± %) stays the same.",
    calc="36*80/120")
add(ARI, "If (5 + 2√3)/(7 + 4√3) = a + b√3, where a and b are rational numbers, then the values of a and b are:",
    ["a = 11, b = −6", "a = 11, b = 6", "a = −11, b = 6", "a = 1, b = −6"],
    "Why: multiply top and bottom by 7 − 4√3. Bottom: 49 − 48 = 1. Top: (5 + 2√3)(7 − 4√3) = 35 − 20√3 + 14√3 − 24 = 11 − 6√3. So a = 11, b = −6. "
    "Grew from: 2018 Q63, Q65, 2021 Q63 and 2025 Q80, Q86 (surds). Rationalise with the conjugate; (7 + 4√3)(7 − 4√3) = 1.",
    nocalc=True)
add(ARI, "0.00045 × 0.012 written in standard form is:",
    ["5.4 × 10⁻⁶", "5.4 × 10⁻⁵", "5.4 × 10⁻⁷", "54 × 10⁻⁵"],
    "Why: 0.00045 = 4.5 × 10⁻⁴ and 0.012 = 1.2 × 10⁻². 4.5 × 1.2 = 5.4 and 10⁻⁴ × 10⁻² = 10⁻⁶. So 5.4 × 10⁻⁶. "
    "Trap: 54 × 10⁻⁵ is not standard form (the number before × must be between 1 and 10) and is also the wrong value. "
    "Grew from: 2018 Q54 and 2021 Q54 (product of decimals in standard form). Count decimal places: 5 + 3 = 8; 45 × 12 = 540 → 0.0000054.",
    nocalc=True)
add(ARI, "The decimal 0.23333... (the 3 recurring) written as a fraction in its lowest terms is:",
    ["7/30", "23/99", "23/90", "2/9"],
    "Why: let x = 0.2333... Then 10x = 2.333... and 100x = 23.333... Subtract: 90x = 21, so x = 21/90 = 7/30. "
    "Shortcut for one repeating digit after one fixed digit: (23 − 2)/90. Trap: 23/99 treats both digits as repeating. "
    "Grew from: 2021 Q56 (0.68 + 0.73 recurring) and 2018 Q56. Next: 0.1666... = 1/6.",
    calc="7/30")
add(ARI, "Simplify: 1 + 1/(1 + 1/(1 + 1/2))",
    ["8/5", "5/3", "3/2", "13/8"],
    "Why: work from the bottom. 1 + 1/2 = 3/2. 1/(3/2) = 2/3, so 1 + 2/3 = 5/3. 1/(5/3) = 3/5, so 1 + 3/5 = 8/5. "
    "Trap: 5/3 stops one step early. "
    "Grew from: 2018 Q51 and 2021 Q51 (fraction series, the first question of the Maths paper both years). Nested fractions: always start at the bottom.",
    calc="1+1/(1+1/(1+1/2))")
add(ARI, "The present ages of A and B are in the ratio 5 : 7. Six years hence the ratio of their ages will be 3 : 4. What was B's age 6 years ago?",
    ["36 years", "42 years", "48 years", "24 years"],
    "Why: (5x + 6)/(7x + 6) = 3/4 gives 20x + 24 = 21x + 18, so x = 6. A is 30 and B is 42 now. Six years ago B was 36. "
    "Check: in 6 years 36 : 48 = 3 : 4. Trap: 42 is B's present age. "
    "Grew from: Reasoning 2025 Q47 (ratio 3 : 5 now, 13 : 20 later) and Maths 2025 Q52, Q85 (ages). Twist: the question asks for a past age.",
    calc="7*6-6")
add(ARI, "At what time between 5 and 6 o'clock will the hands of a clock be together?",
    ["27 3/11 minutes past 5", "25 minutes past 5", "27 minutes past 5", "28 2/11 minutes past 5"],
    "Why: at 5 o'clock the hour hand is 25 minute-spaces ahead. The minute hand gains 55 spaces in 60 minutes. "
    "Time to gain 25 spaces = 25 × 60/55 = 300/11 = 27 3/11 minutes. So 27 3/11 minutes past 5. "
    "Trap: 25 minutes forgets that the hour hand also moves. "
    "Grew from: 2025 Q55 and Q69 (clocks). Rule: hands together between h and h + 1 at 5h × 12/11 minutes past h.",
    nocalc=True)
add(ARI, "A sum of money amounts to Rs 7,200 in 5 years at 4% per annum simple interest. What would it amount to in 3 years if the rate were 2% higher?",
    ["Rs 7,080", "Rs 6,720", "Rs 7,200", "Rs 7,560"],
    "Why: in 5 years at 4% the interest is 20% of the sum, so the sum × 1.2 = 7,200 and the sum = Rs 6,000. "
    "At 6% for 3 years the interest is 18%: 6,000 × 1.18 = Rs 7,080. "
    "Trap: Rs 6,720 keeps 4% (6,000 × 1.12). "
    "Grew from: 2015 Q78 and 2025 Q78, Q90 (interest). Find the principal first, then use the new rate.",
    calc="7200/1.2*1.18")
add(ARI, "Simplify: [(469 + 174)² − (469 − 174)²] ÷ (469 × 174)",
    ["4", "2", "295", "643"],
    "Why: (a + b)² − (a − b)² = 4ab. So the expression is 4ab ÷ ab = 4, whatever a and b are. "
    "Grew from: 2015 Q55, 2018 Q55 and 2021 Q55 (identities, the same slot every year). Spot the identity; never square 643.",
    calc="((469+174)**2-(469-174)**2)/(469*174)")
add(ARI, "Three containers hold 391 litres, 425 litres and 527 litres of oil. What is the capacity of the largest measure that can measure the oil of each container an exact number of times?",
    ["17 litres", "23 litres", "31 litres", "1 litre"],
    "Why: the largest common measure is the H.C.F. 391 = 17 × 23, 425 = 17 × 25, 527 = 17 × 31. H.C.F. = 17 litres. "
    "Trap: 23 and 31 divide only one of them. "
    "Grew from: 2015 Q51, 2018 Q53 and 2025 Q61, Q84 (H.C.F. and L.C.M.). 'Largest measure' = H.C.F.; 'least number divisible by' = L.C.M.",
    calc="17")
add(ARI, "Two numbers are 25% and 40% less than a third number. What per cent of the first number is the second number?",
    ["80%", "85%", "125%", "60%"],
    "Why: take the third number as 100. The two numbers are 75 and 60. 60 ÷ 75 × 100 = 80%. "
    "Trap: 85% is 100 − (40 − 25); 125% is the first as a per cent of the second. "
    "Grew from: 2018 Q57, 2021 Q57 and 2025 Q57, Q58, Q94 (percentage). Take 100 as the base whenever a question gives only percentages.",
    calc="60/75*100")
# ---- Algebra (9)
add(ALG, "If (x + 1) is a factor of the polynomial 2x³ + ax² + 2bx + 1, and 2a − 3b = 4, what are the values of a and b?",
    ["a = 5, b = 2", "a = 2, b = 5", "a = −5, b = −2", "a = 1, b = 0"],
    "Why: (x + 1) is a factor, so p(−1) = 0: −2 + a − 2b + 1 = 0, that is a − 2b = 1. With 2a − 3b = 4: a = 1 + 2b, so 2 + 4b − 3b = 4 and b = 2, a = 5. "
    "Check: 2(5) − 3(2) = 4. Trap: a = 1, b = 0 fits the first equation only. "
    "Grew from: 2015 Q74, Q75 and 2018 Q66 (remainder and factor theorem). Factor (x − c) means p(c) = 0.",
    nocalc=True)
add(ALG, "What is the sum of all the odd numbers between 2 and 100?",
    ["2499", "2500", "2401", "2450"],
    "Why: the odd numbers between 2 and 100 are 3, 5, 7, ..., 99. Number of terms = (99 − 3)/2 + 1 = 49. Sum = 49/2 × (3 + 99) = 49 × 51 = 2499. "
    "Trap: 2500 is 1 + 3 + ... + 99 (it includes 1, which is not between 2 and 100). "
    "Grew from: 2018 Q74-77 and 2021 Q74-77 (A.P., three or four questions every year). Sum of the first n odd numbers is n²; take off what is outside the range.",
    calc="49*51")
add(ALG, "What is the discriminant of the quadratic equation √3 x² + 2√2 x − 2√3 = 0?",
    ["32", "16", "−16", "8"],
    "Why: D = b² − 4ac = (2√2)² − 4 × √3 × (−2√3) = 8 + 24 = 32. "
    "Trap: −16 forgets that c is negative (8 − 24). Since D > 0 the roots are real and unequal. "
    "Grew from: 2018 Q72 and 2021 Q72 (discriminant, asked twice). Square the surd terms carefully: (2√2)² = 8, √3 × √3 = 3.",
    calc="(2*2**0.5)**2-4*3**0.5*(-2*3**0.5)")
add(ALG, "How many terms of the A.P. 54, 51, 48, ... must be taken so that their sum is 513?",
    ["18 or 19", "18 only", "19 only", "17 or 20"],
    "Why: Sₙ = n/2 × [2 × 54 + (n − 1)(−3)] = n/2 × (111 − 3n) = 513. So n(111 − 3n) = 1026, 3n² − 111n + 1026 = 0, n² − 37n + 342 = 0 = (n − 18)(n − 19). "
    "n = 18 or 19. Both are right: the 19th term is 54 − 18 × 3 = 0, so adding it does not change the sum. "
    "Grew from: 2018 Q77 and 2021 Q76 (A.P. sums). When an A.P. reaches zero, two values of n can give the same sum.",
    nocalc=True)
add(ALG, "The 7th term of an A.P. is 32 and its 13th term is 62. What is its 20th term?",
    ["97", "102", "92", "100"],
    "Why: from the 7th to the 13th term there are 6 gaps: 6d = 62 − 32 = 30, so d = 5. First term a = 32 − 6 × 5 = 2. "
    "20th term = 2 + 19 × 5 = 97. Trap: 102 uses 20 gaps instead of 19. "
    "Grew from: 2015 Q63, Q64, 2018 Q74, Q76 and 2021 Q74 (terms of an A.P.). Shortcut: from the 13th to the 20th is 7 more gaps: 62 + 35 = 97.",
    calc="62+7*5")
add(ALG, "For what values of k does the equation (k + 4)x² + (k + 1)x + 1 = 0 have equal roots?",
    ["k = 5 or k = −3", "k = −5 or k = 3", "k = 5 only", "k = 3 or k = −3"],
    "Why: equal roots when b² − 4ac = 0. (k + 1)² − 4(k + 4) = 0 gives k² + 2k + 1 − 4k − 16 = 0, that is k² − 2k − 15 = 0 = (k − 5)(k + 3). "
    "So k = 5 or k = −3 (both keep k + 4 ≠ 0). Check k = 5: 9x² + 6x + 1 = (3x + 1)². "
    "Grew from: 2015 Q65, 2018 Q72 and 2021 Q72 (discriminant). For equal roots, D = 0.",
    nocalc=True)
add(ALG, "If α and β are two numbers such that α + β = 8 and α − β = 2, the quadratic equation whose roots are α and β is:",
    ["x² − 8x + 15 = 0", "x² + 8x + 15 = 0", "x² − 8x + 16 = 0", "x² − 2x + 15 = 0"],
    "Why: α = 5 and β = 3. Sum 8, product 15. The equation is x² − (sum)x + product = 0: x² − 8x + 15 = 0. "
    "Trap: x² + 8x + 15 has roots −5 and −3. "
    "Grew from: 2018 Q64 and 2021 Q64 (α and β). Equation from roots: x² − (α + β)x + αβ = 0.",
    nocalc=True)
add(ALG, "If α and β are the roots of 3x² − 5x + 2 = 0, what is the value of α² + β²?",
    ["13/9", "25/9", "19/9", "37/9"],
    "Why: α + β = 5/3 and αβ = 2/3. α² + β² = (α + β)² − 2αβ = 25/9 − 4/3 = 25/9 − 12/9 = 13/9. "
    "(The roots are 1 and 2/3: 1 + 4/9 = 13/9.) Trap: 25/9 forgets to take away 2αβ; 19/9 takes away only αβ. "
    "Grew from: 2015 Q67, Q70, 2018 Q64 and 2021 Q64 (sum and product of roots). Rule: α² + β² = (α + β)² − 2αβ.",
    calc="(5/3)**2-2*(2/3)")
add(ALG, "If 9^(x + 2) = 27^(2x − 3), what is the value of x?",
    ["13/4", "5/4", "13/8", "4"],
    "Why: write both sides as powers of 3. 9^(x + 2) = 3^(2x + 4) and 27^(2x − 3) = 3^(6x − 9). Equal bases, so 2x + 4 = 6x − 9 and 4x = 13: x = 13/4. "
    "Grew from: 2021 Q65 and 2025 Q67 (equations in powers). Make the bases equal, then compare the powers.",
    calc="13/4")

# ---- Mensuration (4)
add(MEN, "The curved surface area of a right circular cylinder is 1320 cm² and the radius of its base is 14 cm. What is its height? (Take π = 22/7.)",
    ["15 cm", "30 cm", "7.5 cm", "10 cm"],
    "Why: curved surface = 2πrh. 2 × 22/7 × 14 × h = 1320, so 88h = 1320 and h = 15 cm. "
    "Trap: 30 cm uses πrh (forgets the 2). "
    "Grew from: 2015 Q87, Q88 and 2021 Q88 (cone and cylinder). Curved surface 2πrh; total 2πr(r + h).",
    calc="1320/(2*22/7*14)")
add(MEN, "A hemispherical bowl has an inner diameter of 21 cm. How many litres of water can it hold? (Take π = 22/7.)",
    ["2.4255 litres", "4.851 litres", "19.404 litres", "1.21275 litres"],
    "Why: radius = 10.5 cm. Volume of a hemisphere = (2/3)πr³ = 2/3 × 22/7 × 10.5 × 10.5 × 10.5 = 2425.5 cm³. 1 litre = 1000 cm³, so 2.4255 litres. "
    "Trap: 19.404 litres uses 21 cm as the radius; 4.851 litres is a full sphere. "
    "Grew from: 2015 Q86, Q89, Q91, Q92 (cuboid, hemisphere, cube). Read diameter or radius carefully; 1000 cm³ = 1 litre.",
    calc="2/3*22/7*10.5**3/1000")
add(MEN, "A solid cylinder of radius 6 cm and height 15 cm is melted and made into solid spheres of radius 3 cm each. How many spheres are made?",
    ["15", "10", "20", "12"],
    "Why: cylinder = π × 36 × 15 = 540π. One sphere = (4/3)π × 27 = 36π. Number = 540π ÷ 36π = 15. "
    "Grew from: 2015 Q90 and 2018 Q86 (melt and recast). π cancels; the total volume stays the same.",
    calc="36*15/(4/3*27)")
add(MEN, "The wheel of a car has a diameter of 56 cm. If the wheel makes 500 revolutions per minute, what is the speed of the car?",
    ["52.8 km/h", "26.4 km/h", "105.6 km/h", "48 km/h"],
    "Why: one revolution = circumference = πd = 22/7 × 56 = 176 cm. In one minute: 176 × 500 = 88,000 cm = 0.88 km. In one hour: 0.88 × 60 = 52.8 km/h. "
    "Trap: 26.4 km/h uses the radius (πr) for one turn. "
    "Grew from: 2015 Q82, Q83, 2018 Q87, Q88 and 2021 Q87 (circles). Distance in one turn = πd.",
    calc="22/7*56*500*60/100000")

# ---- Statistics and probability (11)
add(STP, "A and B are independent events with P(A) = 0.2 and P(B) = 0.25. What is P(A ∪ B)?",
    ["0.4", "0.45", "0.05", "0.6"],
    "Why: for independent events P(A ∩ B) = 0.2 × 0.25 = 0.05. P(A ∪ B) = 0.2 + 0.25 − 0.05 = 0.4. "
    "Trap: 0.45 forgets to take away the overlap; 0.05 is P(A ∩ B); 0.6 is P(neither) = 0.8 × 0.75. "
    "Grew from: 2018 Q79 and 2021 Q79 (p + q = 1, events). Check: 1 − P(neither) = 1 − 0.6 = 0.4.",
    calc="0.2+0.25-0.05")
add(STP, "Two dice are thrown together. What is the probability that the total is more than 9?",
    ["1/6", "5/36", "1/12", "1/4"],
    "Why: totals 10, 11, 12. Total 10: (4, 6), (5, 5), (6, 4) = 3. Total 11: (5, 6), (6, 5) = 2. Total 12: (6, 6) = 1. 6 out of 36 = 1/6. "
    "Trap: 1/12 counts only 11 and 12 (more than 10). "
    "Grew from: 2015 Q99, 2018 Q80, Q92 and 2021 Q92 (two dice). 'More than 9' does not include 9.",
    calc="6/36")
add(STP, "A die is thrown 500 times and the number 6 comes up 90 times. Based on these trials, what is the probability of NOT getting a 6?",
    ["41/50", "9/50", "5/6", "1/6"],
    "Why: not a 6 on 500 − 90 = 410 throws. Empirical probability = 410/500 = 41/50. "
    "Trap: 5/6 is the theoretical probability, not the one from the trials; 9/50 is the probability of a 6. "
    "Grew from: 2018 Q90 and 2021 Q91 (empirical probability). P(not E) = 1 − P(E).",
    calc="410/500")
add(STP, "A drawer has 6 red socks and 4 blue socks. Two socks are taken out at random. What is the probability that both are of the same colour?",
    ["7/15", "8/15", "1/2", "2/5"],
    "Why: ways to choose 2 from 10 = 45. Both red: 6C2 = 15. Both blue: 4C2 = 6. Same colour = 21. 21/45 = 7/15. "
    "Trap: 8/15 is the chance of two different colours (24/45). "
    "Grew from: 2015 Q98, 2018 Q85, Q91, Q93 and 2021 Q84 (bags). 'Same colour' = both red or both blue: add.",
    calc="21/45")
add(STP, "A letter is chosen at random from the letters of the word ASPIRATION. What is the probability that it is a vowel?",
    ["1/2", "2/5", "3/10", "3/5"],
    "Why: ASPIRATION has 10 letters: A, S, P, I, R, A, T, I, O, N. Vowels: A, I, A, I, O = 5. Probability 5/10 = 1/2. "
    "Trap: 3/10 counts the different vowels (A, I, O) instead of the letters. "
    "Grew from: 2018 Q89 and 2021 Q89 (a letter from a word). Here every letter of the word is a card, repeats included.",
    calc="5/10")
add(STP, "A number is chosen at random from 1 to 50. What is the probability that it is an even number or a multiple of 5?",
    ["3/5", "7/10", "1/2", "2/5"],
    "Why: even numbers: 25. Multiples of 5: 10. Both (multiples of 10): 5. Even or multiple of 5 = 25 + 10 − 5 = 30. 30/50 = 3/5. "
    "Trap: 7/10 = 35/50 counts the multiples of 10 twice. "
    "Grew from: 2018 Q84, 2021 Q81 and Q85 (numbers). 'Or' means add, then take away the overlap.",
    calc="30/50")
add(STP, "A card is drawn at random from a well-shuffled pack of 52 cards. What is the probability that it is a black card but not an ace?",
    ["6/13", "1/2", "12/13", "7/13"],
    "Why: there are 26 black cards; 2 of them are aces (spades and clubs). Black but not an ace: 24. 24/52 = 6/13. "
    "Trap: 1/2 forgets to take out the aces; 12/13 is 'not an ace'. "
    "Grew from: 2015 Q100 (a club, a king, a red card from a pack). A pack: 4 suits × 13; 26 red, 26 black; 4 aces, 12 face cards.",
    calc="24/52")
add(STP, "What is the geometric mean of 3, 9, 27, 81 and 243?",
    ["27", "81", "9", "72.6"],
    "Why: G.M. of five numbers = fifth root of their product. Product = 3¹ × 3² × 3³ × 3⁴ × 3⁵ = 3¹⁵. Fifth root = 3³ = 27. "
    "Trap: 72.6 is the arithmetic mean (363 ÷ 5). For numbers in G.P. the G.M. of an odd count is the middle term. "
    "Grew from: 2018 Q94 and 2021 Q94 (G.M., the same slot twice). Next: G.M. of 3, 3², ..., 3ⁿ = 3^((n + 1)/2).",
    calc="(3**15)**(1/5)")
add(STP, "In a class of 40 students, the 25 boys have an average mark of 62 and the 15 girls have an average mark of 70. What is the average mark of the whole class?",
    ["65", "66", "64", "63"],
    "Why: total = 25 × 62 + 15 × 70 = 1550 + 1050 = 2600. Average = 2600 ÷ 40 = 65. "
    "Trap: 66 is the plain average of 62 and 70; it ignores that there are more boys. "
    "Grew from: 2018 Q96 and 2021 Q95, Q96, Q98 (mean). Weighted mean: total of totals ÷ total count.",
    calc="(25*62+15*70)/40")
add(STP, "What is the lower quartile (Q₁) of the data: 3, 7, 8, 10, 12, 15, 18, 20, 22, 25, 30?",
    ["8", "7", "15", "10"],
    "Why: the data are already in order and n = 11. Q₁ is the ((n + 1)/4)th value = 3rd value = 8. "
    "(The median is the 6th value, 15, and Q₃ the 9th value, 22.) Trap: 15 is the median. "
    "Grew from: 2018 Q99, Q100 and 2021 Q97, Q99 (dispersion). Q₁ = (n + 1)/4th, median (n + 1)/2th, Q₃ 3(n + 1)/4th value.",
    calc="8")
add(STP, "Find the median of the following data.\nClass: 10-20, 20-30, 30-40, 40-50, 50-60\nFrequency: 5, 10, 20, 8, 7",
    ["35", "34", "36", "40"],
    "Why: N = 50, N/2 = 25. Cumulative frequencies: 5, 15, 35, 43, 50. The 25th value lies in 30-40 (the median class). "
    "Median = l + (N/2 − cf)/f × h = 30 + (25 − 15)/20 × 10 = 30 + 5 = 35. "
    "Grew from: 2015 Q95, 2018 Q97, Q98 and 2021 Q100 (median and mode). l = lower limit, cf = cumulative frequency before the class, f = its frequency, h = class width.",
    calc="30+(25-15)/20*10")