# Reasoning Mock 06 (1 Jan 2027, user: "make another reasoning mock exam level"): 50 questions, drawn with
#   python3 .claude/skills/aso-mock/scripts/draw.py reasoning --n 50 --seed 638214
# Build: python3 .claude/skills/aso-mock/scripts/build.py src/tools/reasoning_mock6_questions.py
# First option is right unless a is given. lv: 1 = a past type (same or new numbers), 2 = known idea asked another way, 3 = idea not asked in 2018-2025.
import sys, math, datetime, contextlib, io
from collections import Counter
sys.path.insert(0, "/Users/v8/Desktop/ASO/src/tools")
with contextlib.redirect_stdout(io.StringIO()):
    from reasoning_mock5_questions import (svg, tx, rect, line, poly, dot, ring, lab, move, iso, ngon, INK, BLUE,
        consistent, opp_of, fold, ROTS, series_fig, many_fig, fillp, mword, nine, sq, tri, hexa, X_, dfig, order_of, hides, on, SQ, dr,
        SE, DI, CO, RA, AR, BR, AN, NV, MI, CU, GR, EM, F4)

META = dict(
    paper="reasoning",
    title="ASO Reasoning Mock 06",
    hub_title="Reasoning Mock 06 · Real exam level",
    masthead="Reasoning 06",
    heading="Paper II (A) · Reasoning and Mental Ability · Mock 06",
    tagline="50 new questions at the level<br>of the <b>real papers</b>.",
    key="aso-reasoning-mock-2027-6",
    code="RE06",
    out="reasoning/mocks/mock-6.html",
    minutes=45,
    seed=20270103,
    order="mixed",
    date="1 Jan 2027",
    draw="python3 scripts/draw.py reasoning --n 50 --seed 638214",
    intro=[
        "This is a second full Reasoning paper at the level of the real one, built like Mock 05: fifty questions in forty-five minutes, "
        "which is half of the ninety minutes you get for Paper II. Most questions need one or two steps, as in the 2021 and 2025 booklets. "
        "The topics were drawn by probability from the 2018, 2021 and 2025 papers, with 2018 at half weight.",
        "Twelve questions have figures, drawn in the style of the real booklets. Three are real past questions word for word: "
        "2021 Q2, 2025 Q3 and 2025 Q18. Many of the others are past questions with new numbers, words or figures, because this paper "
        "repeats its own types more than any other. Every answer names the past question it grew from.",
    ],
)
Q, LEVEL = [], []
def add(s, q, o, e, lv, k="one", n=False, c=False, a=None, **x):
    d = dict(s=s, q=q, o=o, e=e, k=k, n=n, c=c, a=a); d.update(x); Q.append(d); LEVEL.append(lv)
W = "One term in the following number series is wrong. Find out the wrong term.\n"

# ================================================================ Number series (5)
add(SE, W + "420, 342, 276, 222, 180, 148, 132",
    ["148", "180", "222", "132"],
    "Why: the gaps are 78, 66, 54, 42, and each gap is 12 less than the one before. So the next gaps are 30 and 18: 180 − 30 = 150 and 150 − 18 = 132. The term 148 should be 150. "
    "Check: the last term, 132, fits only if the term before it is 150. "
    "Grew from: 2021 Q32 (325, 259, 204, 160, 127, 105, 96: the gaps fall by 11). Write the gaps first.", 1)
add(SE, W + "2, 3, 6, 18, 108, 1946",
    ["1946", "108", "18", "6"],
    "Why: each term is the product of the two terms before it: 2 × 3 = 6, 3 × 6 = 18, 6 × 18 = 108, 18 × 108 = 1944. So 1946 should be 1944. "
    "Quick check: 18 × 108 must end in 4, because 8 × 8 = 64. "
    "Grew from: 2025 Q50 (2, 5, 10, 50, 500, 5000: the last term should be 25000). When a series grows very fast, try multiplying two terms.", 1)
_s = "4 5 7 2 5 6 3 5 1 8 5 9 6 5 5 2 7 5 3 6 5 4 2 5 1".split()
assert sum(_s[i] == "5" and int(_s[i-1]) % 2 == 0 and int(_s[i+1]) % 2 == 1 for i in range(1, len(_s) - 1)) == 4
add(SE, "In the following series, how many 5s are there which are immediately preceded by an even digit and immediately followed by an odd digit?\n" + " ".join(_s),
    ["4", "3", "5", "6"],
    "Why: look at the digit on each side of every 5. 4 5 7 (yes), 2 5 6 (no), 3 5 1 (no), 8 5 9 (yes), 6 5 5 (yes, because 5 is odd), 5 5 2 (no), 7 5 3 (no), 6 5 4 (no), 2 5 1 (yes). So there are 4. "
    "Trap: 3 misses 6 5 5, where the next digit is another 5. "
    "Grew from: 2018 Q3 (how many 4s are preceded by 7 but not followed by 3?).", 2)
add(SE, W + "2, 8, 18, 30, 50, 72",
    ["30", "18", "50", "72"],
    "Why: each term is twice a square: 2 × 1 = 2, 2 × 4 = 8, 2 × 9 = 18, 2 × 16 = 32, 2 × 25 = 50, 2 × 36 = 72. So 30 should be 32. "
    "Or use the gaps: 6, 10, 14, 18, 22. With 30, the gaps become 6, 10, 12, 20, 22. "
    "Grew from: 2021 Q30 = 2025 Q49 (1, 3, 12, 25, 48: three times the squares). That question came in both papers.", 2)
assert chr(64 + 25 - 12 + 9) == "V"
add(SE, "ABCDEFGHIJKLMNOPQRSTUVWXYZ\nWhich letter in this alphabet is the ninth letter to the right of the letter which is the twelfth letter to the left of the last but one letter of the alphabet?",
    ["V", "W", "D", "U"],
    "Why: read the question from the end. The last but one letter is Y, the 25th. Twelve to the left: 25 − 12 = 13, which is M. Nine to the right: 13 + 9 = 22, which is V. "
    "Trap: W starts from Z, not from Y. D goes left both times. "
    "Grew from: 2018 Q6 (eighth to the right of the letter that is tenth to the left of the last but one).", 1)

# ================================================================ Direction sense (3)
add(DI, "Sarat walks 30 m towards South. Then he turns left and walks 20 m. He turns left again and walks 45 m. Finally he turns right and walks 16 m. How far and in which direction is he from his starting point?",
    ["39 m North-east", "39 m South-east", "51 m North-east", "36 m East"],
    "Why: facing South, left is East: 20 m East. Facing East, left is North: 45 m North. Facing North, right is East: 16 m East. "
    "North and South: 45 − 30 = 15 m North. East: 20 + 16 = 36 m. Distance = √(15² + 36²) = √(225 + 1296) = √1521 = 39 m, to the North-east. "
    "Trap: 51 m adds 15 and 36. "
    "Grew from: 2021 Q14 (Rasik's five turns) and 2025 Q17 (distance and direction). Know the sets 3-4-5, 5-12-13 and their multiples: 15-36-39 is 5-12-13 three times.", 2)
assert (135 + 90 - 135 + 180) % 360 == 270
add(DI, "A woman is facing towards South-east and turns through 90° clockwise, then 135° anticlockwise and then 180° clockwise. In which direction is she facing now?",
    ["West", "East", "North-west", "South"],
    "Why: add the clockwise turns and take away the anticlockwise one: 90 − 135 + 180 = 135° clockwise. From South-east, 135° clockwise is three steps of 45°: South, South-west, West. "
    "Trap: East is where she stands before the last turn. "
    "Grew from: 2021 Q37 = 2025 Q29 (facing West, 45° and 180° clockwise, then 270° anticlockwise), asked in both papers.", 1)
add(DI, "Rita drove her scooter towards the east. Then she turned to the right and covered a distance of 3 km. Then she turned to the right again and covered a distance of 9 km. She found herself 3 km south of her starting point. How far did she drive towards the east?",
    ["9 km", "3 km", "6 km", "12 km"],
    "Why: facing East, right is South: 3 km. Facing South, right is West: 9 km. She ends exactly south of the start, so the 9 km West has cancelled the first drive to the East. That drive was 9 km. "
    "Trap: 6 km takes away 3 from 9, but the 3 km is in a different direction. "
    "Grew from: 2025 Q4 (Suraj on his bicycle ends 2 km east of his starting point).", 1)

# ================================================================ Coding and decoding (5)
add(CO, "In a certain code language, ‘256’ means ‘red ripe apples’; ‘683’ means ‘apples are sweet’ and ‘349’ means ‘sweet green grapes’. Which of the following digits stands for ‘are’?",
    ["8", "6", "3", "4"],
    "Why: 'apples' is in the first two sentences, and the common digit is 6. 'sweet' is in the last two, and the common digit is 3. The second sentence is 683. Take away 6 and 3; 8 is left for 'are'. "
    "Grew from: 2018 Q17 (‘134’ means ‘good and tasty’: the digit for ‘see’).", 1)
val = lambda w: sum(ord(c) - 64 for c in w)
assert val("LAMP") + 4 == 46 and val("ROAD") + 4 == 42 and val("PINK") + 4 == 54
add(CO, "In a certain code language, ‘LAMP’ is written as ‘46’ and ‘ROAD’ is written as ‘42’. How is ‘PINK’ written in that code language?",
    ["54", "50", "52", "46"],
    "Why: add the places of the letters in the alphabet. LAMP = 12 + 1 + 13 + 16 = 42, and the code is 46, so 4 is added. ROAD = 18 + 15 + 1 + 4 = 38, and 38 + 4 = 42 ✓. "
    "PINK = 16 + 9 + 14 + 11 = 50, and 50 + 4 = 54. Trap: 50 forgets the 4. "
    "Grew from: 2021 Q34 (GOAT = 45, COAT = 41, so BOAT = 40, where 2 is added). Find the plain sum first, then see what was added.", 1)
_m = dict(zip("LEMONBRAI", "725943816"))
enc = lambda w: "".join(_m[c] for c in w)
assert enc("LEMON") == "72594" and enc("BRAIN") == "38164" and enc("MARBLE") == "518372"
add(CO, "If LEMON is coded as 72594 and BRAIN is coded as 38164, what will be the code for MARBLE?",
    ["518372", "518327", "581372", "518732"],
    "Why: each letter has its own digit. From LEMON: L = 7, E = 2, M = 5, O = 9, N = 4. From BRAIN: B = 3, R = 8, A = 1, I = 6, N = 4. N is 4 in both words, so the rule is right. "
    "MARBLE = M 5, A 1, R 8, B 3, L 7, E 2 = 518372. "
    "Grew from: 2018 Q22 (ROSE, CHAIR and PREACH: the code for SEARCH). Work from left to right and cross out options after each letter.", 1)
add(CO, "In a certain code language, 'cool drinks available here' is written as 'bhu man juk lop', 'available lost objects here' is written as 'gan bhu nut juk', 'be cool search objects' is written as 'vax der man nut', and 'available drinks desert search' is written as 'but juk der lop'. How will 'lost drinks' be written in that language?",
    ["gan lop", "nut gan", "lop bhu", "juk gan"],
    "Exact past question: 2025 Q18. Why: 'objects' is common to the second and third sentences, and the common code is 'nut'. 'available' is in the first, second and fourth, and the code in all three is 'juk'. "
    "'here' is in the first two: the codes common to them are 'bhu' and 'juk', so here = bhu. In 'gan bhu nut juk' only 'gan' is left: lost = gan. "
    "'drinks' is in the first and fourth: the common codes are 'juk' and 'lop', so drinks = lop. Lost drinks = gan lop.", 1, src="2025 Q18")
rv = lambda w: sum(91 - ord(c) for c in w); vw = lambda w: sum(c in "AEIOU" for c in w)
assert [rv(w) * vw(w) for w in ("VIRTUE", "TRAGEDY", "PROFANE")] == [201, 218, 342]
add(CO, "In a certain code language, 'VIRTUE' is coded as '201' and 'TRAGEDY' is coded as '218'. How will 'PROFANE' be coded in that language?",
    ["342", "570", "432", "456"],
    "Exact past question: 2021 Q2. Why: give the letters reverse values (A = 26, B = 25 … Z = 1), add them, and multiply by the number of vowels. "
    "VIRTUE: 5 + 18 + 9 + 7 + 6 + 22 = 67, and 3 vowels: 67 × 3 = 201. TRAGEDY: 7 + 9 + 26 + 20 + 22 + 23 + 2 = 109, and 2 vowels: 109 × 2 = 218. "
    "PROFANE: 11 + 9 + 12 + 21 + 26 + 13 + 22 = 114, and 3 vowels: 114 × 3 = 342. "
    "This is the hardest code in the 2021 paper. Reverse value = 27 − the usual place.", 1, src="2021 Q2")

# ================================================================ Number ranking (5)
add(RA, "A class of boys is standing in only one row. A boy is at thirty-third position from both the ends in this sequence. How many boys are there in the class?",
    ["65", "64", "66", "69"],
    "Exact past question: 2025 Q3. Why: total = place from one end + place from the other end − 1 = 33 + 33 − 1 = 65. "
    "The boy himself is counted from both ends, so take away 1. Check: 32 boys on each side and the boy himself: 32 + 32 + 1 = 65. Trap: 66 forgets to take away 1.", 1, src="2025 Q3")
_w = ["Portion", "Portal", "Portrait", "Portable", "Porter"]
assert order_of(_w) == "(IV), (II), (V), (I), (III)"
add(RA, "Arrange the following words in the order in which they appear in an English Dictionary:\n(I) Portion (II) Portal (III) Portrait (IV) Portable (V) Porter",
    ["(IV), (II), (V), (I), (III)", "(II), (IV), (V), (I), (III)", "(IV), (II), (I), (V), (III)", "(IV), (V), (II), (I), (III)"],
    "Why: all begin with PORT. The fifth letter is A in Portable and Portal, E in Porter, I in Portion and R in Portrait. Portable comes before Portal (B before L). "
    "Order: Portable, Portal, Porter, Portion, Portrait. Trap: putting Portal first because it is shorter. The shorter word comes first only when it is fully inside the longer one. "
    "Grew from: 2025 Q16 (Radical, Radiate, Racket…) and 2025 Q26.", 1)
_w = ["Grant", "Grain", "Graph", "Grace", "Grand"]; assert sorted(_w) == ["Grace", "Grain", "Grand", "Grant", "Graph"]
add(RA, "If the following words are arranged as in an English Dictionary, which word will come immediately after GRAND?\nGrant, Grain, Graph, Grace, Grand",
    ["Grant", "Graph", "Grain", "Grace"],
    "Why: all begin with GRA. The fourth letter gives C (Grace), I (Grain), N (Grand, Grant) and P (Graph). Grand comes before Grant (D before T). "
    "Order: Grace, Grain, Grand, Grant, Graph. So Grant comes just after Grand. "
    "Grew from: 2021 Q42 and 2025 Q28 (one place in the dictionary order).", 2)
add(RA, "In a row of forty-five boys, R is 9th from the right end and W is 12th from the left end. How many boys are there between R and W?",
    ["24", "23", "25", "21"],
    "Why: the boys between = total − (9 + 12) = 45 − 21 = 24. R and the boys on his right are 9; W and the boys on his left are 12. All the others are between them. "
    "Trap: 21 is the sum of the two places. "
    "Grew from: 2021 Q38 (a row of thirty boys: R is 4th from the right, W is 10th from the left).", 1)
add(RA, "In a row of 40 persons facing North, B is 16th from the left side. After shifting B five places to the right, what is B's position from the right side?",
    ["20th", "21st", "19th", "25th"],
    "Why: five places to the right makes B 16 + 5 = 21st from the left. From the right: 40 − 21 + 1 = 20th. "
    "Traps: 21st is the place from the left; 19th forgets to add 1; 25th is B's old place from the right. "
    "Grew from: 2025 Q32 (a row of 26: A is 13th from the right and moves three places left).", 1)

# ================================================================ Arithmetic reasoning (6)
add(AR, "Three pens and two notebooks cost Rs. 95, but two pens and three notebooks cost Rs. 105. What is the total cost of one pen and one notebook?",
    ["Rs. 40", "Rs. 50", "Rs. 35", "Rs. 45"],
    "Why: add the two lines. 5 pens and 5 notebooks cost 95 + 105 = Rs. 200. So one pen and one notebook cost 200 ÷ 5 = Rs. 40. "
    "Check: a pen is Rs. 15 and a notebook Rs. 25: 45 + 50 = 95 ✓ and 30 + 75 = 105 ✓. "
    "Grew from: 2018 Q16 (bus tickets: 2 and 3 cost Rs. 77, 3 and 2 cost Rs. 73). When the numbers change places, add the two lines first.", 2)
assert datetime.date(1947, 8, 15).strftime("%A") == "Friday"
add(AR, "What day of the week was 15th August, 1947?",
    ["Friday", "Thursday", "Saturday", "Wednesday"],
    "Why: count the odd days (days left over after full weeks). 1600 years have 0 and the next 300 years have 1. "
    "From 1901 to 1946 there are 46 years with 11 leap years: 46 + 11 = 57 = 1 odd day. "
    "In 1947: 31 + 28 + 31 + 30 + 31 + 30 + 31 + 15 = 227 = 3 odd days. Total 1 + 1 + 3 = 5. 0 is Sunday, so 5 is Friday. "
    "Trap: 1947 is not a leap year, so February has 28 days. "
    "Grew from: 2021 Q12 (what day of the week was 31st January, 2007?).", 1)
add(AR, "In a field there are only cows and hens. The number of legs is 18 more than twice the number of heads. How many cows are there?",
    ["9", "18", "6", "12"],
    "Why: twice the heads gives 2 legs to every animal. That is right for the hens, but each cow has 2 legs more. The 18 extra legs belong to the cows: 18 ÷ 2 = 9 cows. "
    "Trap: 18 forgets to divide by 2. The number of hens cannot be found, and it is not needed. "
    "Grew from: 2021 Q11 (deer and peacocks: 80 heads and 200 legs).", 2)
assert "".join(map(str, range(1, 101))).count("0") == 11
add(AR, "If you write down all the numbers from 1 to 100, then how many times do you write 0?",
    ["11", "10", "9", "20"],
    "Why: 10, 20, 30, 40, 50, 60, 70, 80 and 90 have one zero each: 9. 100 has two zeros. Total 9 + 2 = 11. "
    "Trap: 20 is right for the digits 2 to 9, but 0 is never written in the tens place. 1 is written 21 times. "
    "Grew from: 2018 Q7 (how many times do you write 3? 20 times).", 2)
add(AR, "The ratio between the present ages of A and B is 4 : 7. If the ratio of their ages six years after becomes 5 : 8, then the present age of B is:",
    ["42 years", "24 years", "48 years", "35 years"],
    "Why: let the ages be 4x and 7x. (4x + 6) ÷ (7x + 6) = 5 ÷ 8, so 32x + 48 = 35x + 30, 3x = 18 and x = 6. B = 7 × 6 = 42 years. "
    "Check: 24 and 42 now; 30 and 48 after six years, which is 5 : 8 ✓. "
    "Shortcut: both ratios have a gap of 3 parts, so 1 part is the same in both. A went from 4 to 5 parts in 6 years: 1 part = 6 years. "
    "Traps: 24 is A's age; 48 is B's age after six years. "
    "Grew from: 2025 Q47 (3 : 5 becomes 13 : 20 after five years).", 1)
_cal = lambda y: datetime.date(y, 1, 1).weekday()
assert [y for y in range(2028, 2040) if _cal(y) == _cal(2027) and y % 4] == [2038]
add(AR, "The calendar for the year 2027 will be the same for the year",
    ["2038", "2033", "2034", "2037"],
    "Why: go on adding odd days (1 for an ordinary year, 2 for a leap year) until the total is a multiple of 7. From 2027 to 2037 there are 11 years with 3 leap years (2028, 2032, 2036): 11 + 3 = 14, a multiple of 7. So 2038 starts on the same day as 2027, a Friday, and both are ordinary years. "
    "Trap: 2033 adds 6 years, but there are two leap years in between: 6 + 2 = 8 odd days. "
    "Grew from: 2025 Q14 (the calendar for 2007: 2018, also 11 years later).", 1)

# ================================================================ Blood relations (3)
add(BR, "A man introduces a woman as the daughter of the sister of his father. How is the woman related to the man?",
    ["Cousin", "Niece", "Sister", "Aunt"],
    "Why: go from the end. His father's sister is his aunt. The daughter of his aunt is his cousin. "
    "Trap: 'Aunt' stops one step early; 'Niece' would be the daughter of his own brother or sister. "
    "Grew from: 2018 Q12 (a woman introduces a man as the son of the brother of her mother: cousin).", 1)
add(BR, "A is B's brother. C is B's father. D is C's sister. E is D's mother. Then how is A related to E?",
    ["Grandson", "Son", "Nephew", "Grandfather"],
    "Why: A and B are children of C. D is C's sister, so D's mother E is also C's mother. A is the son of E's son: her grandson. "
    "Traps: 'Nephew' is A's relation to D, not to E; 'Grandfather' turns the question round. "
    "Grew from: 2018 Q11 (A is B's sister, C is B's mother, D is C's father, E is D's mother: granddaughter).", 1)
add(BR, "If ‘P + Q’ means ‘P is the father of Q’, ‘P − Q’ means ‘P is the wife of Q’ and ‘P × Q’ means ‘P is the brother of Q’, then what does ‘A − B + C × D’ show?",
    ["A is the mother of D", "A is the aunt of D", "A is the sister of D", "A is the grandmother of D"],
    "Why: read one sign at a time. A − B: A is the wife of B. B + C: B is the father of C, so A is the mother of C. C × D: C is the brother of D, so D is also a child of B and A. A is the mother of D. "
    "The signs are only short names for relations; do not add or subtract. "
    "Grew from: the relation chains of 2018 Q8 and Q11. Relations written as signs have not been asked yet, so this is a likely next step.", 3)

# ================================================================ Analogy and classification (6)
assert 15*4*2 == 120 and 13*5*2 == 130 and all(a*b*2 != c for a, b, c in ((12, 7, 148), (9, 8, 134), (16, 3, 86)))
add(AN, "Select the option in which the numbers are related in the same way as are the numbers of the following set, (15, 4, 120):",
    ["(13, 5, 130)", "(12, 7, 148)", "(9, 8, 134)", "(16, 3, 86)"],
    "Why: 15 × 4 = 60 and 60 × 2 = 120. So the rule is: multiply the first two numbers and double the answer. 13 × 5 = 65 and 65 × 2 = 130: yes. "
    "The others should be 168, 144 and 96. "
    "Grew from: 2025 Q25 (18, 6, 216), where 18 × 6 × 2 = 216. Try the product first, then see what it is multiplied by.", 1)
add(AN, "Find the odd one out:", ["Frog", "Turtle", "Crocodile", "Lizard"],
    "Why: a frog is an amphibian: its young ones live in water and breathe with gills, and the grown frog breathes with lungs and skin. Turtle, crocodile and lizard are reptiles, with dry scaly skin. "
    "Trap: lizard looks odd because it lives on land, but the class of animal is the better rule. "
    "Grew from: 2025 Q40 (Parrot, Bat, Crow, Sparrow: the bat is a mammal) and 2021 Q23.", 1)
add(AN, "Speedometer : Speed :: Odometer : ?", ["Distance", "Smell", "Direction", "Time"],
    "Why: a speedometer shows how fast a vehicle moves. An odometer shows the distance it has covered (the total kilometres on the dashboard). "
    "Trap: 'Smell' mixes it up with odour. "
    "Grew from: 2018 Q5 (Seismography : Earthquake :: Tachometer : Rotational speed). Likely next: anemometer (wind speed), altimeter (height), fathometer (depth of the sea).", 1)
add(AN, "Find the odd one out:", ["196", "27", "125", "216"],
    "Why: 27 = 3³, 125 = 5³ and 216 = 6³ are cubes. 196 = 14² is a square, but not a cube. "
    "Trap: looking only at odd and even numbers gives two and two (27, 125 and 196, 216), so that rule does not work. "
    "Grew from: the odd-one-out questions of 2018 Q24, 2021 Q22 and 2025 Q40, here with numbers. Likely next: one prime number among others.", 2)
W5 = ["TEN", "HOP", "ARK", "GUM", "BID"]
_n = [chr(ord(w[0]) + 1) + w[1:] for w in W5]
assert _n == ["UEN", "IOP", "BRK", "HUM", "CID"] and sum(sum(c in "AEIOU" for c in w) > 1 for w in _n) == 2
add(AN, "This question is based on the five words given below:\nTEN HOP ARK GUM BID\nIf the first alphabet in each of the words is changed to the next alphabet in the English alphabetical order, how many words thus formed will have more than one vowel?",
    ["None", "One", "Two", "Three"],
    "Why: TEN → UEN, HOP → IOP, ARK → BRK, GUM → HUM, BID → CID. UEN has U and E; IOP has I and O. The others have one vowel or none. So two words. "
    "Look for T and H first: the letters just after them, U and I, are vowels. "
    "Grew from: 2021 Q41 (THE MOD CPU RAM SHE: change a letter, then count the vowels) and 2025 Q27.", 1, a=2)
add(AN, "Arrange the words given below in a meaningful sequence:\n(i) Examination (ii) Advertisement (iii) Appointment (iv) Application (v) Interview",
    ["(ii), (iv), (i), (v), (iii)", "(iv), (ii), (i), (v), (iii)", "(ii), (iv), (v), (iii), (i)", "(ii), (i), (iv), (v), (iii)"],
    "Why: a job is first advertised, then people apply, then they write the examination, then those who pass come for the interview, and at last they are appointed. "
    "Trap: 'Application' cannot come before 'Advertisement', because nobody knows about the post yet. "
    "Grew from: 2018 Q1 (Arrival, Introduction, Presentation, Discussion, Recommendation). Fix the first and the last word, then check the options.", 1)

# ================================================================ Non-verbal series (2)
def cellA(x, y, deg, black):
    cx, cy = x + 35, y + 35
    p = move([(0, -20)], cx, cy, deg)[0]; q = move([(0, 14)], cx, cy, deg)[0]
    return rect(x, y, 70, 70) + line(*q, *p) + (dot(*p, 6) if black else '<circle cx="%g" cy="%g" r="6" fill="#fff"/>' % p)
add(NV, "Find the missing figure in the series from the given answer figures.", F4,
    "Why: two things change. The pin turns 45° clockwise at each step: up, up-right, right, down-right, so next it points down. "
    "Its round head is black, white, black, white, so next it is black. Pin down with a black head = figure (2). "
    "(1) has a white head, (3) has turned one step too far, (4) has not turned. "
    "Grew from: 2025 Q7 (a mark that changes by turns) and 2025 Q35 (a mark that moves round).",
    2, k="fig", a=1, f=series_fig([(0, 1), (45, 0), (90, 1), (135, 0), None], [(180, 0), (180, 1), (225, 1), (135, 1)], cellA))
def cellB(x, y, n, c):
    px, py = [(9, 9), (61, 9), (61, 61), (9, 61)][c]
    return rect(x, y, 70, 70) + ngon(x + 35, y + 35, 20, n, -90 if n != 4 else -45) + dot(x + px, y + py, 4)
add(NV, "Which answer figure will come in place of the question mark (?) in the series?", F4,
    "Why: the shape in the middle gets one more side each time: 3, 4, 5, 6, so next it has 7 sides. "
    "The black dot goes anticlockwise from corner to corner: top left, bottom left, bottom right, top right, and next top left again. Seven sides with the dot at the top left = figure (3). "
    "(1) has the dot at the bottom left, (2) still has 6 sides, (4) has 8 sides. "
    "Grew from: 2025 Q34 (something added at each step) and 2025 Q35 (a mark that moves).",
    2, k="fig", a=2, f=series_fig([(3, 0), (4, 3), (5, 2), (6, 1), None], [(7, 3), (6, 0), (7, 0), (8, 0)], cellB))

# ================================================================ Mirror images (4)
WD = "CUTTACK1948"
b = lab(40, 24, "(X)") + "".join(tx(95 + i * 15, 24, ch, 20) for i, ch in enumerate(WD)) + line(263, 8, 263, 40, False, BLUE) + tx(271, 24, "M", 11, "start", BLUE) + line(10, 50, 310, 50, True)
for i, (w, fl) in enumerate([(WD, 0), ("CUTTCAK1948", 1), (WD, 1), ("CUTTACK1984", 1)]): b += lab(40, 74 + i * 34, "(%d)" % (i + 1)) + mword(w, 95, 74 + i * 34, fl)
add(MI, "Choose the alternative which closely resembles the mirror image of the given combination (X). (The mirror is on the line M.)", F4,
    "Why: in a mirror the order is reversed (8 first, C last) and every letter and number is flipped sideways. Read each option from right to left: it must say C, U, T, T, A, C, K, 1, 9, 4, 8. "
    "Only figure (3) does. In (1) the order is reversed but the letters are not flipped. In (2) the second C and the A have changed places. In (4) the 4 and the 8 have changed places. "
    "Grew from: 2021 Q46 = 2018 Q42 (TARAIN1014A) and 2018 Q43 (1965INDOPAK).",
    1, k="fig", a=2, f=svg(320, 196, b))
add(MI, "A clock seen through a mirror shows twenty-five minutes past seven. What is the correct time shown by the clock?",
    ["4:35", "5:35", "4:25", "7:35"],
    "Why: correct time = 11:60 − 7:25 = 4:35. Check: the two times add up to 12 hours: 7:25 + 4:35 = 12:00. "
    "Trap: 5:35 takes 7 from 12 and 25 from 60, which counts one hour too many. "
    "Grew from: 2021 Q50 (a mirror shows quarter past three: 8:45).", 1)
add(MI, "Find the mirror image when the exact time shown in a clock was 12:20.",
    ["11:40", "12:40", "11:20", "10:40"],
    "Why: 12:20 is more than 11:60, so use 23:60: 23:60 − 12:20 = 11:40. "
    "Or think of 12:20 as 0:20, twenty minutes after 12. In the mirror it becomes twenty minutes before 12: 11:40. "
    "Trap: 12:40 turns only the minutes. "
    "Grew from: 2018 Q46 (8:40 gives 3:20) and Q47 (6:07 gives 5:53). Times between 12 and 1 need 23:60.", 2)
def wword(w, x0, y, fx, fy):
    s = w if fx > 0 else w[::-1]
    return "".join('<g transform="translate(%g,%g) scale(%d,%d)">%s</g>' % (x0 + i * 16, y, fx, fy, tx(0, 0, ch, 20)) for i, ch in enumerate(s))
WW = "FRAGILE74"
b = lab(40, 24, "(X)") + wword(WW, 95, 24, 1, 1) + line(80, 42, 240, 42, False, BLUE) + tx(250, 42, "W", 11, "start", BLUE) + line(10, 56, 310, 56, True)
for i, (w, fx, fy) in enumerate([(WW, 1, -1), (WW, -1, 1), (WW, -1, -1), ("FRAGLIE74", 1, -1)]): b += lab(40, 80 + i * 34, "(%d)" % (i + 1)) + wword(w, 95, 80 + i * 34, fx, fy)
add(MI, "Choose the correct water image of the given combination (X). (The line W is the surface of the water.)", F4,
    "Why: water turns every letter upside down, but the order from left to right stays the same. So F is still first and 4 is still last, and each letter stands on its head: figure (1). "
    "(2) is the mirror image: the order is reversed and the letters are flipped sideways. (3) is the combination turned half round. In (4) the I and the L have changed places. "
    "Grew from: 2021 Q47 (the water image of a figure). Water: top and bottom change. Mirror at the side: left and right change.",
    2, k="fig", a=0, f=svg(320, 202, b))

# ================================================================ Cubes and dice (5)
NET = {(1, 0): "E", (0, 1): "A", (1, 1): "B", (2, 1): "C", (3, 1): "D", (2, 2): "F"}
T_, S_, E_ = fold(NET, (1, 1)); _op = dict(A="C", C="A", B="D", D="B", E="F", F="E")
_die = dict(T=T_, S=S_, E=E_, B=_op[T_], N=_op[S_], W=_op[E_])
_all = {(_die[g["T"]], _die[g["S"]], _die[g["E"]]) for g in ROTS}
for c_ in NET: assert fold(NET, c_) in _all
def legal(t, l, r): return (t, l, r) if (t, l, r) in _all else (t, r, l)
BX = [legal("E", "B", "C"), ("A", "E", "C"), legal("D", "F", "A"), ("E", "D", "F")]
assert [v in _all for v in BX] == [True, False, True, False]
b = lab(130, 58, "(X)") + "".join(rect(190 + c * 32, 8 + r * 32, 32, 32) + tx(206 + c * 32, 24 + r * 32, t_, 15) for (c, r), t_ in NET.items()) + line(10, 118, 510, 118, True)
for i, v in enumerate(BX): b += iso(75 + i * 123, 170, 36, *v) + lab(75 + i * 123, 224, "(%d)" % (i + 1))
add(CU, "Choose the boxes that can be formed from the given sheet of paper (X). (The letters stay on the outside. Do not mind which way up a letter is.)",
    ["1 and 2", "2 and 4", "1 and 3", "1, 3 and 4"],
    "Why: in the row A, B, C, D, squares with one square between them are opposite: A and C, B and D. The two squares left, E above and F below, are opposite each other. Opposite faces can never be seen together. "
    "Box 2 shows A with C, and box 4 shows E with F, so both are wrong. Boxes 1 and 3 have no opposite pair, and folding shows that their faces come in the right order. So 1 and 3. "
    "Grew from: 2018 Q30 = 2021 Q9 (the boxes formed from a sheet of paper). Write the three opposite pairs first.",
    1, k="fig", a=2, f=svg(520, 236, b))
add(CU, "A die is numbered from 1 to 6 in different ways. If 1 is opposite to 4 and 3 is opposite to 6, then:",
    ["2 is adjacent to 1 and 6", "2 is adjacent to 3 and 5", "5 is adjacent to 2 and 4", "1 is adjacent to 3 and 4"],
    "Why: the two numbers left are 2 and 5, so they are opposite each other. Adjacent means side by side. 2 is next to every number except 5, so it is adjacent to 1 and 6. "
    "The others each put an opposite pair side by side: 2 and 5, 5 and 2, 1 and 4. "
    "Grew from: 2018 Q36 (1 opposite 5 and 2 opposite 3). First find the third pair; then every statement is easy to test.", 1)
_D = dict(T=1, B=4, S=2, N=6, E=3, W=5)
def view(top, s):
    return next((_D[g["T"]], _D[g["S"]], _D[g["E"]]) for g in ROTS if _D[g["T"]] == top and {_D[g["T"]], _D[g["S"]], _D[g["E"]]} == s)
V2 = [view(1, {1, 2, 3}), view(6, {1, 5, 6}), view(5, {2, 4, 5})]
assert consistent(V2) and opp_of(V2, 1) == {4}
add(CU, "Three positions of a dice are given. Find out which number is found opposite the number 1 in the given dice.",
    ["4", "5", "6", "3"],
    "Why: 1 is seen in positions I and II. Its neighbours are 2 and 3 in I, and 5 and 6 in II. That makes 2, 3, 5 and 6. The only number left is 4, so 4 is opposite 1. "
    "Position III shows 4 with 2 and 5, without 1, which agrees. "
    "Grew from: 2021 Q40 (three positions: which number is opposite 2?). Use only the positions where the number asked can be seen.", 1, f=dfig(V2))
add(CU, "A cube of side 24 cm is painted green on all the faces and then cut into smaller cubes of sides 4 cm each. Find the number of smaller cubes that have no face painted.",
    ["64", "96", "48", "125"],
    "Why: 24 ÷ 4 = 6, so there are 6 small cubes along each edge. Take away the painted outer layer: one cube goes from each end, so 6 − 2 = 4 are left each way. 4 × 4 × 4 = 64. "
    "Traps: 96 is the number with one face painted (6 × 16); 48 is the number with two (12 × 4); 125 takes away only one layer instead of two. "
    "Grew from: 2025 Q21 (18 cm cube cut into 3 cm cubes: only two faces painted). For n along an edge: three faces 8, two faces 12(n − 2), one face 6(n − 2)², none (n − 2)³.", 1)
assert (24//4 - 2)**3 == 64 and sum(x in (0, 3) and y in (0, 3) for x in range(4) for y in range(4) for z in range(4)) == 16
add(CU, "A cube is painted red on two opposite faces, blue on two other opposite faces and green on the remaining two faces. It is then cut into 64 smaller cubes of equal size. How many smaller cubes have at least one red face and one blue face?",
    ["16", "8", "24", "32"],
    "Why: 64 = 4 × 4 × 4, so there are 4 small cubes along each edge. A small cube has both red and blue only if it is on an edge where a red face meets a blue face. There are 4 such edges, and no two of them meet. 4 × 4 = 16. "
    "Trap: 8 leaves out the corner cubes, which also have a green face; the question says 'at least'. "
    "Grew from: 2018 Q37 (a cube painted in three colours and cut into 216 cubes) and 2025 Q45.", 2)

# ================================================================ Grouping and counting figures (5)
H = [[3, 3, 2], [3, 2, 1], [2, 1, 1]]; assert sum(map(sum, H)) == 18
def stack(H, ox, oy, s=26):
    h = s * .866; P = lambda i, j, k: (round(ox + (i - j) * h, 1), round(oy + (i + j) * s / 2 - k * s, 1)); b = ""
    for i in range(3):
        for j in range(3):
            for k in range(H[i][j]):
                for f_ in ([P(i, j, k+1), P(i+1, j, k+1), P(i+1, j+1, k+1), P(i, j+1, k+1)], [P(i, j+1, k+1), P(i+1, j+1, k+1), P(i+1, j+1, k), P(i, j+1, k)], [P(i+1, j, k+1), P(i+1, j+1, k+1), P(i+1, j+1, k), P(i+1, j, k)]):
                    b += fillp(f_, "#fff", True)
    return b
add(GR, "How many cubes are there in the figure? (There are no gaps behind or below the cubes you see.)", ["15", "16", "18", "20"],
    "Why: count layer by layer. The bottom layer has 3 × 3 = 9 cubes. Six of the columns have a second cube: 6. Three of them have a third cube: 3. Total 9 + 6 + 3 = 18. "
    "Or count by columns from the back: 3 + 3 + 2, then 3 + 2 + 1, then 2 + 1 + 1 = 8 + 6 + 4 = 18. "
    "Trap: a cube on top always has cubes below it, even when you cannot see them. "
    "Grew from: 2021 Q39 (how many cubes are there in the figure?) and 2018 Q32.",
    1, k="fig", a=2, f=svg(180, 176, stack(H, 90, 88)))
R_ = lambda x, y, r, d: line(x, y, *move([(0, -r)], x, y, d)[0])
G1 = [lambda x, y: ring(x, y, 26) + line(x - 26, y, x + 26, y),
      lambda x, y: sq(x, y, 24) + line(x - 8, y - 24, x - 8, y + 24) + line(x + 8, y - 24, x + 8, y + 24),
      lambda x, y: ring(x, y, 26) + line(x - 26, y, x + 26, y) + line(x, y - 26, x, y + 26),
      lambda x, y: sq(x, y, 24) + X_(x, y, 24),
      lambda x, y: sq(x, y, 24) + line(x - 24, y + 24, x + 24, y - 24),
      lambda x, y: ring(x, y, 26) + R_(x, y, 26, 0) + R_(x, y, 26, 120) + R_(x, y, 26, 240),
      lambda x, y: tri(x, y, 27) + line(x, y - 27, x - 9, y + 21.6) + line(x, y - 27, x + 9, y + 21.6),
      lambda x, y: hexa(x, y, 28) + line(x - 28, y, x + 28, y),
      lambda x, y: rect(x - 30, y - 17, 60, 34) + "".join(line(x + d, y - 17, x + d, y + 17) for d in (-15, 0, 15))]
add(GR, "Group the given figures into three classes using each figure only once.",
    ["1, 3, 6; 2, 4, 5; 7, 8, 9", "1, 5, 8; 2, 6, 7; 3, 4, 9", "1, 5, 8; 2, 7, 9; 3, 4, 6", "1, 6, 8; 2, 5, 7; 3, 4, 9"],
    "Why: count the parts in each figure. 1, 5 and 8 are cut into 2 parts, 2, 6 and 7 into 3 parts, 3, 4 and 9 into 4 parts. "
    "Trap: option (A) goes by the outer shape. 1, 3, 6 are circles and 2, 4, 5 are squares, but 7, 8 and 9 are a triangle, a hexagon and a rectangle, so they make no class. "
    "Grew from: 2025 Q11 and Q23 (nine figures in three classes). A rule must fit all three classes.",
    1, k="fig", a=1, f=nine(G1))
half = lambda x, y, r: '<path d="M%g %g A%g %g 0 0 1 %g %g Z"/>' % (x - r, y + 10, r, r, x + r, y + 10)
wave = lambda x, y: '<path d="M%g %g q13 -26 26 0 t26 0"/>' % (x - 26, y)
G2 = [lambda x, y: ring(x, y, 26) + ring(x, y, 12), lambda x, y: sq(x, y, 24) + line(x - 24, y, x + 24, y),
      lambda x, y: half(x, y, 26), lambda x, y: tri(x, y, 26) + tri(x, y + 3, 11), lambda x, y: wave(x, y),
      lambda x, y: sq(x, y, 24) + ring(x, y, 13), lambda x, y: ring(x - 9, y, 17) + ring(x + 9, y, 17),
      lambda x, y: ring(x, y, 25) + tri(x, y, 12), lambda x, y: ngon(x, y, 27, 5)]
add(GR, "Group the given figures into three classes using each figure only once.",
    ["1, 4, 6; 2, 3, 5; 7, 8, 9", "1, 3, 5; 2, 4, 9; 6, 7, 8", "1, 7, 8; 2, 4, 6; 3, 5, 9", "1, 5, 7; 2, 4, 9; 3, 6, 8"],
    "Why: look at the kind of lines. 1, 5 and 7 have only curved lines. 2, 4 and 9 have only straight lines. 3, 6 and 8 have both: 3 is a half circle with a straight base, 6 is a circle in a square, 8 is a triangle in a circle. "
    "Trap: option (B) puts the half circle with the curved figures and forgets its straight base. "
    "Grew from: 2025 Q10 and Q46 (nine figures in three classes). If the number of sides does not work, try straight and curved.",
    2, k="fig", a=3, f=nine(G2))
bc = lambda x, y: '<circle cx="%g" cy="%g" r="20" fill="%s"/>' % (x, y, INK)
G3 = [lambda x, y: ring(x, y, 20),
      lambda x, y: fillp([(x, y - 19), (x + 19, y - 19), (x + 19, y + 19), (x, y + 19)], INK) + sq(x, y, 19),
      lambda x, y: fillp([(x, y - 21), (x + 21, y + 17), (x - 21, y + 17)], INK, True),
      lambda x, y: '<path d="M%g %g A20 20 0 0 1 %g %g Z" fill="%s"/>' % (x, y - 20, x, y + 20, INK) + ring(x, y, 20),
      lambda x, y: sq(x, y, 19), bc]
add(GR, "Group the given figures into three classes using each figure only once.",
    ["1, 4; 2, 5; 3, 6", "1, 5; 2, 3; 4, 6", "1, 5; 2, 4; 3, 6", "1, 6; 2, 4; 3, 5"],
    "Why: look at the shading, not the shape. 1 and 5 are fully white. 2 and 4 are half black. 3 and 6 are fully black. "
    "Trap: option (A) puts circles together (1, 4) and squares together (2, 5), but 3 is a triangle and 6 is a circle, so the last class fails. "
    "Grew from: 2025 Q22 (six figures in three classes of two).",
    2, k="fig", a=2, f=many_fig(G3, 78))
PL = lambda *runs: (lambda x, y: "".join(poly([(x + p, y + q) for p, q in r], False) for r in runs))
G4 = [PL([(-20, -22), (20, -22), (-20, 22), (20, 22)]), PL([(-20, -22), (0, 22), (20, -22)]), PL([(-22, 22), (-22, -22), (0, 8), (22, -22), (22, 22)]),
      PL([(-20, -22), (-20, 22), (20, 22), (20, -22)]), PL([(-16, -22), (-16, 22), (18, 22)]), PL([(18, -22), (-16, -22), (-16, 22), (18, 22)], [(-16, 0), (12, 0)]),
      PL([(-22, -20), (22, -20)], [(0, -20), (0, 22)]), PL([(-26, -20), (-13, 20), (0, -14), (13, 20), (26, -20)]), PL([(-20, 22), (-20, -22), (20, 22), (20, -22)])]
add(GR, "Group the given figures into three classes using each figure only once.",
    ["1, 4, 9; 2, 5, 7; 3, 6, 8", "1, 2, 9; 4, 5, 7; 3, 6, 8", "1, 4, 6; 2, 5, 7; 3, 8, 9", "1, 7, 9; 2, 4, 5; 3, 6, 8"],
    "Why: count the straight lines in each figure. 2, 5 and 7 have 2 lines. 1, 4 and 9 have 3 lines. 3, 6 and 8 have 4 lines. "
    "Trap: option (C) changes 6 and 9. Figure 9 looks like figure 3, but it has one line less. "
    "Grew from: 2025 Q11 and Q22 (figures in classes). When the figures are open, count the lines.",
    2, k="fig", a=0, f=nine(G4))

# ================================================================ Embedded figures (1)
XP = [((0, 4), (2, 0)), ((2, 0), (4, 4)), ((1, 2), (3, 2))]
OP = [SQ + [((0, 4), (2, 0)), ((2, 0), (4, 4)), ((0, 3), (4, 3)), ((2, 0), (2, 4))],
      SQ + [((0, 2), (4, 2)), ((0, 0), (2, 4)), ((2, 4), (4, 0)), ((2, 0), (2, 4))],
      SQ + [((0, 2), (4, 2)), ((0, 4), (2, 0)), ((0, 0), (4, 4)), ((2, 0), (2, 4))],
      SQ + [((0, 2), (4, 2)), ((0, 4), (2, 0)), ((2, 0), (4, 4)), ((0, 0), (4, 4))]]
def hid(segs): return all(any(on((a + (c-a)*t/40, b_ + (d-b_)*t/40), s) for s in segs) for (a, b_), (c, d) in XP for t in range(41))
assert [hid(o) for o in OP] == [False, False, False, True]
b = lab(190, 46, "(X)") + dr(XP, 224, 10) + line(10, 98, 510, 98, True)
for i, o in enumerate(OP): b += dr(o, 39 + i * 123, 114) + lab(75 + i * 123, 206, "(%d)" % (i + 1))
add(EM, "You are given a figure (X) followed by four alternative figures (1), (2), (3) and (4), such that figure (X) is embedded in one of them. Find the alternative figure which contains figure (X) as its part.", F4,
    "Why: (X) looks like the letter A: two slanting lines from the middle of the top to the bottom corners, and a level line half way down. "
    "(4) has all three. In (1) the level line is too low. In (2) the slanting lines meet at the bottom, so the A is upside down. In (3) the right slanting line starts from the top left corner, not from the middle of the top. "
    "Grew from: 2025 Q12 and Q13 (figure (X) is embedded in one of them). Ignore the square, because every option has it.",
    1, k="fig", a=3, f=svg(520, 218, b))

assert len(Q) == 50 == len(LEVEL)
if __name__ == "__main__": print(Counter(LEVEL), Counter(q["s"] for q in Q), "figs", sum(bool(q.get("f")) for q in Q))
