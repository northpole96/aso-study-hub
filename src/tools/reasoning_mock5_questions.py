# Reasoning Mock 05 (1 Jan 2027, user: "make a reasoning mock at real exam level"): 50 questions, drawn with
#   python3 .claude/skills/aso-mock/scripts/draw.py reasoning --n 50 --seed 905127
# Build: python3 .claude/skills/aso-mock/scripts/build.py src/tools/reasoning_mock5_questions.py
# First option is right unless a is given. lv: 1 = a past sum (same or new numbers), 2 = known idea asked another way, 3 = idea not asked in 2018-2025.
import sys, math, itertools, datetime, contextlib, io
sys.path.insert(0, "/Users/v8/Desktop/ASO/src/tools")
with contextlib.redirect_stdout(io.StringIO()):
    from reasoning_mock1_questions import svg, tx, rect, line, poly, dot, ring, lab, move, iso, ngon, INK, BLUE
    from reasoning_mock3_questions import consistent, opposite, opp_of, fold, ROTS
    from paper2_mock1_questions import count_triangles
    from paper2_mock5_questions import series_fig, many_fig, fillp, GREY

META = dict(
    paper="reasoning",
    title="ASO Reasoning Mock 05",
    hub_title="Reasoning Mock 05 · Real exam level",
    masthead="Reasoning 05",
    heading="Paper II (A) · Reasoning and Mental Ability · Mock 05",
    tagline="50 questions at the level<br>of the <b>real papers</b>.",
    key="aso-reasoning-mock-2027-5",
    code="RE05",
    out="reasoning/mocks/mock-5.html",
    minutes=45,
    seed=20270101,
    order="mixed",
    date="1 Jan 2027",
    draw="python3 scripts/draw.py reasoning --n 50 --seed 905127",
    intro=[
        "This is a full Reasoning paper at the level of the real one: fifty questions in forty-five minutes, which is half "
        "of the ninety minutes you get for Paper II. Most questions need one or two steps, as in the 2021 and 2025 booklets. "
        "The topics were drawn by probability from the 2018, 2021 and 2025 papers, with 2018 at half weight.",
        "Fifteen questions have figures, drawn in the style of the real booklets. Three are real past questions word for word: "
        "2025 Q15, Q17 and Q33. Many of the others are past questions with new numbers, words or figures, because this paper "
        "repeats its own types more than any other. Every answer names the past question it grew from.",
    ],
)

Q, LEVEL = [], []
def add(s, q, o, e, lv, k="one", n=False, c=False, a=None, **x):
    d = dict(s=s, q=q, o=o, e=e, k=k, n=n, c=c, a=a); d.update(x); Q.append(d); LEVEL.append(lv)

SE, DI, CO, RA, AR, BR, AN, NV, MI, CU, GR, EM = ("Number series", "Direction sense", "Coding and decoding",
    "Number ranking", "Arithmetic reasoning", "Blood relations", "Analogy and classification", "Non-verbal series",
    "Mirror images", "Cubes and dice", "Grouping identical figures", "Embedded figures")
F4 = ["1", "2", "3", "4"]

# ================================================================ Number series (6)
add(SE, "Choose the appropriate number to complete the series:\n1, 4, 27, 16, ?, 36, 343",
    ["125", "25", "87", "120"],
    "Exact past question: 2025 Q15. Why: write 1, 2, 3, 4, 5, 6, 7. The odd numbers are cubed and the even numbers are squared: "
    "1³ = 1, 2² = 4, 3³ = 27, 4² = 16, 5³ = 125, 6² = 36, 7³ = 343. "
    "Trap: 25 squares the 5, but 5 is odd, so it must be cubed.", 1, src="2025 Q15")
add(SE, "Find the missing number in the series:\n6, 24, 60, 120, ?, 336",
    ["210", "180", "216", "240"],
    "Why: each term is a cube minus its own number: 2³ − 2 = 6, 3³ − 3 = 24, 4³ − 4 = 60, 5³ − 5 = 120, 6³ − 6 = 210, 7³ − 7 = 336. "
    "Trap: 216 is 6³ itself; do not forget to take away 6. "
    "Grew from: 2018 Q13 (4, 18, ?, 100, 180: a cube minus a square). When the terms sit close to cubes, write the cubes below them and look at the difference.", 2)
add(SE, "Find the missing number in the series:\n3, 50, 6, 45, 12, 40, 24, ?",
    ["35", "48", "30", "36"],
    "Why: two series are mixed. The 1st, 3rd, 5th and 7th terms are 3, 6, 12, 24 (doubled each time). The 2nd, 4th and 6th terms are 50, 45, 40 (5 less each time). "
    "The missing term is the 8th, so it belongs to the second series: 40 − 5 = 35. Trap: 48 continues the wrong series. "
    "Grew from: 2018 Q14 (3, 5, 5, 19, 7, 41, 9, ?: two series mixed). If the numbers jump up and down, read every second term.", 1)
add(SE, "One term in the following number series is wrong. Find out the wrong term.\n90, 84, 73, 57, 35, 10",
    ["35", "73", "57", "10"],
    "Why: the gaps are 6, 11, 16, and each gap is 5 more than the one before. So the next gaps are 21 and 26: 57 − 21 = 36 and 36 − 26 = 10. The term 35 should be 36. "
    "Check: the last term, 10, fits only if the term before it is 36. "
    "Grew from: 2021 Q31 (105, 85, 60, 30, 0, −45, −90) and 2021 Q32. Write the gaps first; one wrong term spoils two gaps next to each other.", 1)
_s = "6 8 5 6 8 1 9 8 6 6 8 3 8 6 8 5 4 6 8 8 2 6 5 8".split()
assert sum(_s[i] == "8" and _s[i-1] == "6" and _s[i+1] != "5" for i in range(1, len(_s) - 1)) == 3 and _s[-2] != "6"
add(SE, "In the following series, how many 8s are there which are immediately preceded by 6 but not immediately followed by 5?\n" + " ".join(_s),
    ["3", "2", "5", "4"],
    "Why: first find every 6 8 pair, then look at the next digit: 6 8 5 (no), 6 8 1 (yes), 6 8 3 (yes), 6 8 5 (no), 6 8 8 (yes). So there are 3. "
    "Trap: 5 counts all the 6 8 pairs and forgets the second condition. "
    "Grew from: 2018 Q3 (how many 4s are preceded by 7 but not followed by 3?). Mark the first condition, then cross out those that break the second.", 1)
add(SE, "One term in the following number series is wrong. Find out the wrong term.\n60, 62, 59, 63, 58, 65, 57",
    ["65", "59", "63", "57"],
    "Why: the steps are +2, −3, +4, −5, +6, −7. 60 + 2 = 62, 62 − 3 = 59, 59 + 4 = 63, 63 − 5 = 58, 58 + 6 = 64, 64 − 7 = 57. So 65 should be 64. "
    "Grew from: 2025 Q48 (125, 126, 124, 127, 123, 129: steps +1, −2, +3, −4, +5). In an up-and-down series the steps often grow by one each time.", 1)

# ================================================================ Direction sense (3)
add(DI, "Patro walks 10 km towards North. From there he walks 6 km towards South. Then, he walks 3 km towards East. How far and in which direction is he with reference to his starting point?",
    ["5 km North-east", "5 km West", "7 km West", "7 km East"],
    "Exact past question: 2025 Q17. Why: 10 km North and 6 km South leave him 10 − 6 = 4 km to the North. Then 3 km East. "
    "Distance = √(4² + 3²) = √25 = 5 km, and he is to the North and to the East of the start: North-east. "
    "Trap: 7 km adds 4 and 3. The straight-line distance is always shorter than the walk.", 1, src="2025 Q17")
add(DI, "One morning after sunrise, Gopal was standing facing a pole. The shadow of the pole fell exactly to his left. To which direction was he facing?",
    ["North", "South", "East", "West"],
    "Why: in the morning the sun is in the East, so shadows fall towards the West. West is on his left. A person who faces North has West on the left. So he was facing North. "
    "Check with the other side: facing South, West is on the right. "
    "Grew from: 2018 Q23 (the shadow of the pole fell exactly to his right: he faced South).", 1)
add(DI, "One evening before sunset, Mohan was walking with his shadow falling straight in front of him. He then turned to the right, and after some time he turned 45° clockwise. In which direction was he walking finally?",
    ["South-west", "South-east", "North-east", "West"],
    "Why: in the evening the sun is in the West, so shadows fall towards the East. His shadow was in front of him, so he was walking East. "
    "A right turn from East takes him South. Then 45° clockwise from South is South-west. "
    "Trap: going anticlockwise from South gives South-east. "
    "Grew from: 2018 Q23 (shadow) joined to 2025 Q41 (a walk that ends with a 45° turn). Clockwise order: North, East, South, West.", 2)

# ================================================================ Coding and decoding (5)
add(CO, "In a certain code language, 'ripe mango sweet' is written as 'lo pi ra', 'mango is cheap' is written as 'ti ra ko', and 'this is good' is written as 'mu ti fe'. How will 'cheap' be written in that language?",
    ["ko", "ra", "ti", "pi"],
    "Why: 'mango' is in the first two sentences, and the code common to them is 'ra'. 'is' is in the last two sentences, and the code common to them is 'ti'. "
    "The second sentence is 'ti ra ko'. Take away 'ra' and 'ti'; 'ko' is left for 'cheap'. "
    "Grew from: 2025 Q30 (first of all, who is first, this is pale: the code for 'who').", 1)
add(CO, "In a certain code language, 'students read good books' is written as 've ra mi zo', 'good teachers help students' is written as 'mi ka ve du', 'read books every day' is written as 'zo ne ra hu', and 'teachers work every day' is written as 'hu ka ne ti'. How will 'help work' be written in that language?",
    ["du ti", "ka ti", "du hu", "ve ti"],
    "Why: 'teachers' is the only word common to the second and fourth sentences, so teachers = ka. "
    "'good' and 'students' are common to the first two sentences, so their codes are mi and ve. In 'mi ka ve du' only 'du' is left: help = du. "
    "'every' and 'day' are common to the last two sentences, so their codes are ne and hu. In 'hu ka ne ti' only 'ti' is left: work = ti. "
    "Grew from: 2025 Q18 (four coded sentences: 'lost drinks'). You need not know which of two codes is which; just cross both out.", 1)
def enc(w, m): return "".join(m[c] for c in w)
_m = dict(G="5", O="1", L="8", D="2", S="7", I="4", V="3", E="9", R="6")
assert enc("GOLD", _m) == "5182" and enc("SILVER", _m) == "748396" and enc("DRIVER", _m) == "264396"
add(CO, "If GOLD is coded as 5182 and SILVER is coded as 748396, what will be the code for DRIVER?",
    ["264396", "264936", "246396", "264369"],
    "Why: each letter has its own digit. From GOLD: G = 5, O = 1, L = 8, D = 2. From SILVER: S = 7, I = 4, L = 8, V = 3, E = 9, R = 6. "
    "The L is 8 in both words, so the rule is right. DRIVER = D 2, R 6, I 4, V 3, E 9, R 6 = 264396. "
    "Grew from: 2018 Q22 (ROSE = 6821, CHAIR = 73456 and PREACH = 961473: the code for SEARCH).", 1)
_m = dict(P="3", L="1", A="9", T="2", E="4", C="5", O="8", R="6", N="7")
assert enc("PLATE", _m) == "31924" and enc("CORN", _m) == "5867" and [w for w in ("CRATE", "TRACE", "CATER", "REACT") if enc(w, _m) == "56924"] == ["CRATE"]
add(CO, "If PLATE is coded as 31924 and CORN is coded as 5867, which word has the code 56924?",
    ["CRATE", "TRACE", "CATER", "REACT"],
    "Why: work backwards from digit to letter. PLATE gives 3 = P, 1 = L, 9 = A, 2 = T, 4 = E. CORN gives 5 = C, 8 = O, 6 = R, 7 = N. "
    "So 5, 6, 9, 2, 4 = C, R, A, T, E. All four options have the same letters, so only the order decides. "
    "Shortcut: the first two digits 5 and 6 give C, R, and only CRATE starts with CR. "
    "Grew from: 2018 Q22 (letters with fixed digits), asked from the other end.", 2)
def sw(w): return "".join(w[i+1] + chr(ord(w[i]) + 1) for i in range(0, len(w), 2))
assert sw("MOTHER") == "ONHURF" and sw("ANSWER") == "NBWTRF" and sw("GARDEN") == "AHDSNF" and sw("SILVER") == "ITVMRF"
add(CO, "In a certain code, GARDEN is written as AHDSNF. How will SILVER be written in that code?",
    ["ITVMRF", "ITVLRF", "TIVMRF", "IRVKRD"],
    "Why: cut the word into pairs: GA, RD, EN. Each pair is turned round, and the letter that goes to the second place moves one step forward. "
    "GA → A and G + 1 = H: AH. RD → DS. EN → NF. Now SI → IT, LV → VM, ER → RF. SILVER = ITVMRF. "
    "Trap: ITVLRF forgets to move L to M; TIVMRF does not turn the first pair round. "
    "Grew from: 2021 Q21 (MOTHER = ONHURF, so ANSWER = NBWTRF): the same rule.", 1)

# ================================================================ Number ranking (5)
def order_of(ws): return "(" + "), (".join(["I", "II", "III", "IV", "V"][ws.index(w)] for w in sorted(ws)) + ")"
_w = ["Impress", "Improve", "Impose", "Imprint", "Import"]
assert order_of(_w) == "(V), (III), (I), (IV), (II)"
add(RA, "Arrange the following words in the order in which they appear in an English Dictionary:\n(I) Impress (II) Improve (III) Impose (IV) Imprint (V) Import",
    ["(V), (III), (I), (IV), (II)", "(III), (V), (I), (IV), (II)", "(V), (III), (IV), (I), (II)", "(I), (IV), (II), (V), (III)"],
    "Why: all begin with IMP. The fourth letter is O in Import and Impose, and R in the other three, so those two come first. "
    "Import before Impose (R before S). Then Impress, Imprint, Improve (E, I, O). Order: Import, Impose, Impress, Imprint, Improve. "
    "Grew from: 2025 Q26 (Unimportant, Understand, Unnecessary…) and 2025 Q16. Cross out the common start, then sort by the first letter that differs.", 1)
_w = ["Panigrahi", "Panigrahy", "Pani", "Panda", "Pande"]
assert order_of(_w) == "(IV), (V), (III), (I), (II)"
add(RA, "Select the correct option that indicates the arrangement of the given surnames in the order in which they appear in a telephone directory:\n(I) Panigrahi (II) Panigrahy (III) Pani (IV) Panda (V) Pande",
    ["(IV), (V), (III), (I), (II)", "(III), (I), (II), (IV), (V)", "(IV), (V), (I), (II), (III)", "(V), (IV), (III), (I), (II)"],
    "Why: after PAN the next letter is D in Panda and Pande, and I in the others. D comes first. Panda before Pande (A before E). "
    "Pani is a part of Panigrahi, and the shorter name always comes first. Panigrahi before Panigrahy (I before Y). "
    "Order: Panda, Pande, Pani, Panigrahi, Panigrahy. Trap: putting Pani after the longer names. "
    "Grew from: 2021 Q1 (Krishanmurty, Krishnamurthy… in a telephone directory).", 1)
add(RA, "In a row, Puja is at the 12th position from the left and Rina is at the 17th position from the right. If they interchange their positions, Puja becomes 24th from the left. Now, what is the position of Rina from the right?",
    ["29th", "28th", "24th", "30th"],
    "Why: after the change Puja stands in Rina's old place, which is 24th from the left and 17th from the right. Total = 24 + 17 − 1 = 40. "
    "Rina now stands in Puja's old place, 12th from the left. From the right: 40 − 12 + 1 = 29th. "
    "Shortcut: Puja moved 24 − 12 = 12 places, so Rina moved 12 places the other way: 17 + 12 = 29. "
    "Grew from: 2025 Q31 (Aman and Gita interchange their positions).", 1)
add(RA, "In a row of 41 students facing North, Amar is 14th from the left end and Bimal is 12th from the right end. Chandan is standing exactly in the middle of Amar and Bimal. What is Chandan's position from the left end?",
    ["22nd", "21st", "20th", "16th"],
    "Why: bring both to the same side. Bimal from the left = 41 − 12 + 1 = 30th. The place in the middle of 14 and 30 is (14 + 30) ÷ 2 = 22. So Chandan is 22nd from the left. "
    "Check: 7 students stand between Amar and Chandan (15 to 21) and 7 between Chandan and Bimal (23 to 29). "
    "Trap: 21st is the middle of the whole row, not of the two boys. "
    "Grew from: 2021 Q38 and 2025 Q44 (two boys in a row and the boys between them). The middle place has not been asked yet.", 3)

# ================================================================ Arithmetic reasoning (5)
add(AR, "The average of the ages of three persons A, B and C is 45 years and the average age of A, C and D is 51 years. If the age of D is 56 years, what is the age of B?",
    ["38 years", "35 years", "36 years", "36.5 years"],
    "Exact past question: 2025 Q33. Why: A + B + C = 3 × 45 = 135. A + C + D = 3 × 51 = 153. So A + C = 153 − 56 = 97, and B = 135 − 97 = 38 years. "
    "Shortcut: D takes the place of B and the total rises by 153 − 135 = 18, so B = 56 − 18 = 38.", 1, src="2025 Q33")
assert 8 + 44 * 54 / 108 == 30
add(AR, "Ravi gets on the elevator at the 8th floor of a building and rides up at the rate of 44 floors per minute. At the same time, Salim gets on an elevator at the 62nd floor of the same building and rides down at the rate of 64 floors per minute. If they continue travelling at these rates, then at which floor will their paths cross?",
    ["30", "32", "35", "38"],
    "Why: they are 62 − 8 = 54 floors apart. They come closer by 44 + 64 = 108 floors a minute, so they meet after 54 ÷ 108 = ½ minute. "
    "In half a minute Ravi goes up 22 floors: 8 + 22 = 30th floor. Check: Salim comes down 32 floors: 62 − 32 = 30. "
    "Trap: 35 is the middle of 8 and 62, but the two speeds are not equal. "
    "Grew from: 2021 Q6 (David from the 11th floor and Albert from the 51st).", 1)
add(AR, "A machine cuts each long iron rod into 8 equal pieces. If it makes 56 cuts in a minute, how many rods does it cut in 10 minutes?",
    ["80", "70", "560", "72"],
    "Why: to get 8 pieces you need only 7 cuts. In 10 minutes the machine makes 56 × 10 = 560 cuts. Rods = 560 ÷ 7 = 80. "
    "Trap: 70 divides by 8. The last cut gives two pieces at once, so cuts = pieces − 1. "
    "Grew from: 2018 Q26 (a tailor cuts each roll into 10 pieces at 45 cuts a minute: how many rolls in 24 minutes?).", 1)
import calendar
assert [y for y in range(2025, 2060) if calendar.isleap(y) and datetime.date(y, 1, 1).weekday() == datetime.date(2024, 1, 1).weekday()] == [2052]
assert datetime.date(2028, 1, 1).strftime('%A') == 'Saturday' and datetime.date(2024, 1, 1).strftime('%A') == 'Monday'
add(AR, "The calendar for the year 2024 will be the same for the year:",
    ["2052", "2030", "2035", "2028"],
    "Why: 2024 is a leap year, so its calendar can fit only another leap year. That leaves 2028 and 2052. "
    "A leap year's calendar comes back after 28 years: 2024 + 28 = 2052. In 2028 the year starts five days later in the week (Saturday, not Monday). "
    "Grew from: 2025 Q14 (the calendar for 2007: 2018) and 2021 Q12. Rule: leap year, add 28. Ordinary year, add 6 or 11 and count the odd days to check.", 2)
assert datetime.date(1936, 4, 1).strftime("%A") == "Wednesday"
add(AR, "Odisha became a separate province on 1st April, 1936. What day of the week was it?",
    ["Wednesday", "Tuesday", "Thursday", "Monday"],
    "Why: count the odd days (days left over after full weeks). 1600 years have 0 odd days and the next 300 years have 1. "
    "From 1901 to 1935 there are 35 years with 8 leap years: 35 + 8 = 43 = 1 odd day (43 − 42). "
    "In 1936 (a leap year): January 31, February 29, March 31 and 1 day of April = 92 days = 1 odd day. "
    "Total 1 + 1 + 1 = 3 odd days. 0 is Sunday, 1 Monday, 2 Tuesday, 3 Wednesday. "
    "Trap: taking February as 28 days gives Tuesday. "
    "Grew from: 2021 Q12 (what day of the week was 31st January, 2007?).", 1)

# ================================================================ Blood relations (3)
add(BR, "Pointing to a woman, Manoj said, “The only daughter of her father is the mother of my wife.” How is the woman related to Manoj?",
    ["Mother-in-law", "Sister-in-law", "Wife", "Aunt"],
    "Why: the woman is a daughter of her father, and he has only one daughter. So 'the only daughter of her father' is the woman herself. She is the mother of Manoj's wife, that is, his mother-in-law. "
    "Trap: looking for a second woman in the sentence. "
    "Grew from: 2021 Q16 (the daughter of my wife's grandmother's only child) and 2018 Q9. When you hear 'only', ask first whether it is the same person.", 2)
add(BR, "Introducing a man, Anita said, “His wife is the only daughter of my father.” How is the man related to Anita?",
    ["Husband", "Brother", "Brother-in-law", "Father"],
    "Why: the only daughter of Anita's father is Anita herself. So the man's wife is Anita, and the man is her husband. "
    "Trap: 'Brother-in-law' would be right only if Anita had a sister, but 'only daughter' rules that out. "
    "Grew from: 2018 Q12 (a woman introduces a man) and 2021 Q16.", 2)
add(BR, "There are six members A, B, C, D, E and F in a family. A and B are a married couple, A being the man. D is the only son of C, who is the brother of A. E is the sister of D. B is the daughter-in-law of F, whose husband has died. How is F related to C?",
    ["Mother", "Sister", "Aunt", "Mother-in-law"],
    "Why: B is the wife of A and the daughter-in-law of F, so F is a parent of A. F had a husband, so F is a woman: A's mother. C is A's brother, so F is C's mother too. "
    "Trap: 'Mother-in-law' is F's relation to B, not to C. D and E (C's children) are not needed here. "
    "Grew from: 2018 Q10 (six persons A to F: who is the mother?) and 2021 Q18–20 (family puzzle). Draw the couple first, then add the others.", 2)

# ================================================================ Analogy and classification (6)
_r = lambda a, b: 2 * (a - b) ** 2
assert _r(24, 10) == 392 and _r(16, 9) == 98 and _r(20, 14) == 72 and all(_r(a, b) != c for a, b, c in ((17, 9, 120), (22, 12, 190), (15, 6, 160)))
add(AN, "Select the option in which the numbers are related in the same way as are the numbers of the following set, (16, 9, 98):",
    ["(20, 14, 72)", "(17, 9, 120)", "(22, 12, 190)", "(15, 6, 160)"],
    "Why: 16 − 9 = 7, 7² = 49, and 49 × 2 = 98. So the rule is: square the difference and double it. "
    "20 − 14 = 6, 36 × 2 = 72: yes. The others should be 8² × 2 = 128, 10² × 2 = 200 and 9² × 2 = 162. "
    "Grew from: 2021 Q10 (24, 10, 392), printed twice in that paper: 14² × 2 = 392. The same rule here.", 1)
add(AN, "47 is related to 28 in the same way as 86 is related to:",
    ["48", "14", "68", "42"],
    "Why: multiply the two digits: 4 × 7 = 28. So 8 × 6 = 48. "
    "Trap: 14 adds the digits; 68 only turns them round. "
    "Grew from: 2018 Q40 (34 is related to 12 as 59 is related to 45). With a two-digit number, try the sum and the product of the digits first.", 1)
add(AN, "How many meaningful English words can be formed with the letters A, M, L and P, using each letter only once in each word?",
    ["One", "Two", "Three", "Four"],
    "Why: LAMP and PALM. No other order of these four letters gives a common English word. So the answer is two. "
    "Method: fix one letter at the start and try the rest: L (LAMP), P (PALM), M (none), A (none). "
    "Grew from: 2018 Q39 (how many words from E, S, R, O?).", 1, a=1)
from collections import Counter
def can(w, src): return not (Counter(w) - Counter(src))
assert [w for w in ("PATENTED", "TRAPPED", "TEMPERED", "MARKED") if can(w, "DEPARTMENT")] == ["PATENTED"]
add(AN, "Which of the following words can be formed from the letters of the word DEPARTMENT? (Use a letter only as many times as it comes in the word.)",
    ["PATENTED", "TRAPPED", "TEMPERED", "MARKED"],
    "Why: DEPARTMENT has D, E, E, P, A, R, T, T, M, N. PATENTED needs P, A, T, E, N, T, E, D: two T's and two E's, and both are there. "
    "TRAPPED needs two P's, TEMPERED needs three E's, and MARKED needs a K. "
    "Grew from: 2018 Q39 (words from given letters). Look first for letters that are missing, then for letters used twice.", 2)
_w = "CONFIDENTIAL"; assert [_w[i - 1] for i in (4, 6, 8, 10)] == list("FDNI")
add(AN, "If only one meaningful English word can be made with the fourth, sixth, eighth and tenth letters of the word CONFIDENTIAL, using each letter once, which will be the last letter of that word?",
    ["D", "I", "N", "F"],
    "Why: number the letters: C1 O2 N3 F4 I5 D6 E7 N8 T9 I10 A11 L12. The letters are F, D, N and I. They make only FIND. Its last letter is D. "
    "Trap: I is the last letter you picked out, but the question asks for the last letter of the new word. "
    "Grew from: 2018 Q39 (word formation) and 2018 Q25 (letters of a word by position). The two ideas together have not been asked yet.", 3)
W5 = ["PEN", "SUM", "OAT", "JUG", "FIX"]
_n = [w[0] + chr(ord(w[1]) + 1) + w[2] for w in W5]
assert _n == ["PFN", "SVM", "OBT", "JVG", "FJX"] and sum(not set(w) & set("AEIOU") for w in _n) == 4 and sorted(W5)[-4] == "JUG"
_five = "This question is based on the five words given below:\nPEN SUM OAT JUG FIX\n"
add(AN, _five + "If the second alphabet in each of the words is changed to the next alphabet in the English alphabetical order, how many words having no vowels will be formed?",
    ["Two", "Three", "Four", "Five"],
    "Why: PEN → PFN, SUM → SVM, OAT → OBT, JUG → JVG, FIX → FJX. Only OBT still has a vowel (O at the start). So four words have no vowel. "
    "Trap: Five forgets that OAT begins with a vowel. "
    "Grew from: 2025 Q27 (LAP BUT CAR SON HID) and 2021 Q41: the same frame in both papers.", 1, a=2, g="w5")
add(RA, _five + "If the given words are arranged in the order as they would appear in the English dictionary from left to right, which of the following will be the fourth from the right?",
    ["JUG", "OAT", "PEN", "FIX"],
    "Why: the order is FIX, JUG, OAT, PEN, SUM. From the right: SUM 1st, PEN 2nd, OAT 3rd, JUG 4th. "
    "Shortcut: with five words, the fourth from the right is the second from the left. Trap: PEN is the fourth from the left. "
    "Grew from: 2025 Q28 and 2021 Q42 (the same five words in dictionary order).", 1, g="w5")

# ================================================================ Non-verbal series (2)
def cellA(x, y, c, n):           # dot in corner c (0 TL, 1 TR, 2 BR, 3 BL), n upright strokes in the middle
    b = rect(x, y, 70, 70); px, py = [(11, 11), (59, 11), (59, 59), (11, 59)][c]
    b += dot(x + px, y + py, 4.5)
    for i in range(n): b += line(x + 35 + (i - (n - 1) / 2) * 7, y + 24, x + 35 + (i - (n - 1) / 2) * 7, y + 46)
    return b
add(NV, "Find the missing figure in the series from the given answer figures.", F4,
    "Why: two things change. The black dot goes clockwise from corner to corner: top left, top right, bottom right, bottom left, so next it is at the top left again. "
    "The lines in the middle grow by one each time: 1, 2, 3, 4, so next there are 5. Dot at the top left with 5 lines = figure (3). "
    "(1) has only 4 lines, (2) and (4) have the dot in the wrong corner. "
    "Grew from: 2025 Q34 (marks added one by one) and 2025 Q35 (a mark that moves). Follow one part at a time and cross out options.",
    2, k="fig", a=2, f=series_fig([(0, 1), (1, 2), (2, 3), (3, 4), None], [(0, 4), (1, 5), (0, 5), (3, 5)], cellA))
def cellB(x, y, deg, side):      # square turned by deg, black corner starts top left; small ring outside at side (deg, 0 = right)
    cx, cy = x + 35, y + 35; r = 17
    M = lambda p: move(p, cx, cy, deg)
    b = rect(x, y, 70, 70) + fillp(M([(-r, -r), (-r + 13, -r), (-r + 13, -r + 13), (-r, -r + 13)]), INK, True) + poly(M([(-r, -r), (r, -r), (r, r), (-r, r)]))
    a = math.radians(side); return b + ring(round(cx + 29.5 * math.cos(a), 1), round(cy + 29.5 * math.sin(a), 1), 3.4)
add(NV, "Which answer figure will come in place of the question mark (?) in the series?", F4,
    "Why: the square turns 45° clockwise at each step, so its black corner goes top left, top, top right, right, and next bottom right. "
    "The small circle outside goes 90° anticlockwise each time: right, top, left, bottom, and next right again. Black corner at the bottom right and circle on the right = figure (2). "
    "(1) has the circle on the left, (3) has the black corner at the bottom left, (4) has it at the top right. "
    "Grew from: 2025 Q6 (a turning square with a black corner and circles outside).",
    1, k="fig", a=1, f=series_fig([(0, 0), (45, 270), (90, 180), (135, 90), None], [(180, 180), (180, 0), (270, 0), (90, 0)], cellB))

# ================================================================ Mirror images (3)
add(MI, "A clock seen through a mirror shows ten minutes past ten. What is the correct time shown by the clock?",
    ["1:50", "2:50", "1:10", "2:10"],
    "Why: correct time = 11:60 − 10:10 = 1:50. Check: the two times add up to 12 hours: 10:10 + 1:50 = 12:00. "
    "Trap: 2:50 comes from 12 − 10 = 2 and 60 − 10 = 50, which counts one hour too many. "
    "Grew from: 2021 Q50 (a mirror shows quarter past three: 8:45) and 2018 Q46, Q47.", 1)
def frame(cx, cy, fx=1, fy=1, deg=0):
    M = lambda p: move(p, cx, cy, deg, fx, fy)
    def L(a, b): p = M([a, b]); return line(*p[0], *p[1])
    b = poly(M([(-34, -34), (34, -34), (34, 34), (-34, 34)]))
    b += L((-24, 24), (22, -22)) + poly(M([(10, -22), (22, -22), (22, -10)]), False)           # arrow up to the right
    for t in (-14, -4, 6): b += L((t, -t), (t, -t - 9))                                            # small hairs on one side
    b += poly(M([(-34, -34), (-14, -34), (-34, -14)])) + L((-28, -34), (-34, -28)) + L((-21, -34), (-34, -21))  # hatched corner
    d = M([(22, 22)])[0]; return b + dot(d[0], d[1], 4)
def fourfig(draws, top, label="W", size=42):
    b = lab(170, 46, "(X)") + top(245, 46)
    b += line(195, 92, 295, 92, False, BLUE) + tx(306, 92, label, 11, "start", BLUE) if label == "W" else line(295, 6, 295, 88, False, BLUE) + tx(304, 46, label, 11, "start", BLUE)
    b += line(10, 108, 510, 108, True)
    for i, fn in enumerate(draws): b += fn(75 + i * 123, 155) + lab(75 + i * 123, 206, "(%d)" % (i + 1))
    return svg(520, 218, b)
add(MI, "Choose the correct water image of the question figure (X) from the given answer figures. (The line W is the surface of the water.)", F4,
    "Why: water turns a figure upside down but keeps left and right. In (X) the striped corner is at the top left and the black dot is at the bottom right. "
    "In the water image the striped corner goes to the bottom left and the dot to the top right, and the arrow points down to the right: figure (4). "
    "(1) is the mirror image (left and right changed), (2) is turned half round, (3) is turned a quarter round. "
    "Grew from: 2021 Q47 (water image of a box with an arrow and striped corners). Check one corner first; it usually removes two options.",
    1, k="fig", a=3, f=fourfig([lambda x, y: frame(x, y, -1, 1), lambda x, y: frame(x, y, 1, 1, 180), lambda x, y: frame(x, y, 1, 1, 90), lambda x, y: frame(x, y, 1, -1)], frame))
def mword(w, x0, y, flip=True, st=15, size=20):      # mirror image of w: order reversed, each letter flipped
    b = ""
    for i, ch in enumerate(reversed(w)):
        x = x0 + i * st
        b += '<g transform="translate(%g,%g)%s">%s</g>' % (x, y, " scale(-1,1)" if flip else "", tx(0, 0, ch, size))
    return b
WD = "SAMBAL2036"
b = lab(40, 24, "(X)") + "".join(tx(95 + i * 15, 24, ch, 20) for i, ch in enumerate(WD)) + line(248, 8, 248, 40, False, BLUE) + tx(256, 24, "M", 11, "start", BLUE) + line(10, 50, 310, 50, True)
for i, (w, fl) in enumerate([("SABMAL2036", 1), (WD, 1), (WD, 0), ("SAMBAL2306", 1)]): b += lab(40, 74 + i * 34, "(%d)" % (i + 1)) + mword(w, 95, 74 + i * 34, fl)
add(MI, "Choose the alternative which closely resembles the mirror image of the given combination (X). (The mirror is on the line M.)", F4,
    "Why: in a mirror the order is reversed (6 first, S last) and every letter and number is flipped sideways. Read each option from right to left: it must say S, A, M, B, A, L, 2, 0, 3, 6. "
    "Only figure (2) does. In (1) B and M have changed places. In (3) the order is reversed but the letters are not flipped. In (4) the 0 and the 3 have changed places. "
    "Grew from: 2021 Q46 = 2018 Q42 (TARAIN1014A) and 2025 Q36 (EFFECTIVE). The wrong options there also change the order of two letters.",
    1, k="fig", a=1, f=svg(320, 196, b))

# ================================================================ Cubes and dice (5)
def dfig(views):
    n = len(views); gap = 150 if n == 3 else 170; x0 = 260 - gap * (n - 1) / 2
    return svg(520, 135, "".join(iso(x0 + i * gap, 62, 40, *map(str, v)) + lab(x0 + i * gap, 124, "I" * (i + 1)) for i, v in enumerate(views)))
V1 = [(3, 6, 2), (5, 4, 6)]
assert len(consistent(V1)) == 24 and opp_of(V1, 2) == {5} and opp_of(V1, 6) == {1} and opp_of(V1, 3) == {4}
add(CU, "Two different positions of the same dice are shown. Which number will be at the top if 2 is at the bottom?",
    ["5", "4", "1", "3"],
    "Why: 6 is seen in both positions. Its neighbours are 3 and 2 (I) and 5 and 4 (II), so 1 is opposite 6. "
    "Now look straight at the face 6 and go round it clockwise. In I, 3 is above 6 and 2 is on its right: 3, then 2. In II, 4 is on the left of 6 and 5 is above it: 4, then 5. "
    "So the ring round 6 is 3, 2, 4, 5. In the ring, every second number is opposite: 3 and 4, 2 and 5. With 2 at the bottom, 5 is at the top. "
    "Grew from: 2025 Q9 (two positions with one number common: which is at the top if 6 is at the bottom?).", 1, f=dfig(V1))
V2 = [(6, 2, 3), (1, 6, 3), (4, 2, 6)]
assert len(consistent(V2)) == 24 and opp_of(V2, 6) == {5} and opp_of(V2, 3) == {4} and opp_of(V2, 1) == {2}
add(CU, "Three positions of a dice are given. Find out which number is found opposite the number 6 in the given dice.",
    ["5", "4", "2", "1"],
    "Why: 6 is seen in all three positions. Its neighbours are 2 and 3 (I), 1 and 3 (II), 4 and 2 (III): that makes 1, 2, 3 and 4. The only number left is 5, so 5 is opposite 6. "
    "Trap: 1 and 4 are also seen beside 6, so they cannot be opposite it. "
    "Grew from: 2021 Q40 (three positions: which number is opposite 2?). List the neighbours of the number asked; the missing one is the answer.", 1, f=dfig(V2))
V3 = [(4, 1, 5), (4, 5, 3)]
assert opp_of(V3, 1) == {3}
add(CU, "Two rotated positions of a dice are given below. Which number will be at the top if 3 is at the bottom?",
    ["1", "5", "2", "6"],
    "Why: 4 is on the top both times, so the dice was only turned round on the table. The 5 moved from the right side to the front, so the face 1 moved from the front to the left side, which we cannot see. "
    "In II, 3 is on the right and 1 is on the left. Left and right are opposite, so 3 is opposite 1. With 3 at the bottom, 1 is at the top. "
    "Trap: 5 is next to 3 in II, so it cannot be opposite it. "
    "Grew from: 2025 Q37 (two rotated positions: which number is at the top if 3 is at the bottom?). If two numbers are common, the two that are left are opposite: here 1 and 3.", 1, f=dfig(V3))
_keep = [(x, y, z) for x in range(4) for y in range(4) for z in range(4) if not (x in (0, 3) and y in (0, 3))]
def _faces(c):
    x, y, z = c; s = set(_keep)
    return sum((x+a, y+b_, z+d) not in s for a, b_, d in ((1,0,0), (-1,0,0), (0,1,0), (0,-1,0), (0,0,1)))      # the bottom is not painted
assert len(_keep) == 48 and sum(_faces(c) == 0 for c in _keep) == 12
add(CU, "Sixty four cubes of the same size are arranged in the form of a cube on a table. Then a column of four cubes is removed from each of the four corners. All the exposed faces of the rest of the solid (except the face touching the table) are coloured red. How many cubes do not have any coloured face?",
    ["12", "16", "8", "24"],
    "Why: seen from above, each layer is 4 × 4 = 16 cubes. Four corners go, so 12 are left: 8 on the outside and 4 in the middle. "
    "The 8 outside ones always show a side, so they are coloured. The 4 in the middle are coloured only in the top layer. The bottom face is not painted, so the 4 middle cubes of the other three layers have no colour: 4 × 3 = 12. "
    "Trap: 16 forgets that the top is painted; 8 treats the bottom as painted too. "
    "Grew from: 2021 Q3–5 (125 cubes with the corner columns removed: 36 cubes without colour).", 1)
NET = {(1, 0): "P", (0, 1): "R", (1, 1): "Q", (2, 1): "S", (1, 2): "T", (1, 3): "U"}
_ok = set()
for c in NET:
    a3 = fold(NET, c); _ok |= {a3, a3[1:] + a3[:1], a3[2:] + a3[:2]}
def _corners():
    """all 24 (top, front-left, front-right) views of the folded net"""
    T, S, E = fold(NET, (1, 1)); op = dict(P="T", T="P", Q="U", U="Q", R="S", S="R")
    die = dict(T=T, S=S, E=E, B=op[T], N=op[S], W=op[E]); return {(die[g["T"]], die[g["S"]], die[g["E"]]) for g in ROTS}
_all = _corners(); assert _ok <= _all and len(_all) == 24
BX = [("P", "Q", "S"), ("R", "P", "T"), ("U", "Q", "R"), ("T", "U", "S")]
assert [b_ in _all for b_ in BX] == [True, False, False, True]
b = lab(150, 74, "(X)") + "".join(rect(200 + c * 32, 8 + r * 32, 32, 32) + tx(216 + c * 32, 24 + r * 32, t_, 15) for (c, r), t_ in NET.items()) + line(10, 148, 510, 148, True)
for i, v in enumerate(BX): b += iso(75 + i * 123, 200, 36, *v) + lab(75 + i * 123, 254, "(%d)" % (i + 1))
add(CU, "Choose the boxes that can be formed from the given sheet of paper (X). (The letters stay on the outside. Do not mind which way up a letter is.)",
    ["1 and 2", "1 and 4", "2 and 3", "1, 3 and 4"],
    "Why: in a straight line, squares with one square between them are opposite: R and S, P and T, Q and U. Opposite faces can never be seen together. "
    "Box 2 shows P with T, and box 3 shows U with Q, so both are wrong. Box 1 (P, Q, S) and box 4 (T, U, S) have no opposite pair, and folding shows that their faces come in the right order. So 1 and 4. "
    "Grew from: 2018 Q30 = 2021 Q9 (the boxes formed from a sheet of paper, the same words in both papers). Write the three opposite pairs first.",
    1, k="fig", a=1, f=svg(520, 266, b))

# ================================================================ Grouping and counting figures (6)
TR = [((0, 0), (4, 0)), ((0, 2), (4, 2)), ((0, 0), (0, 2)), ((2, 0), (2, 2)), ((4, 0), (4, 2)),
      ((0, 0), (2, 2)), ((2, 0), (0, 2)), ((2, 0), (4, 2)), ((4, 0), (2, 2))]
assert count_triangles(TR) == 18
def sfig(segs, w, h, s, ox=10, oy=10): return svg(w, h, "".join(line(ox + s * a, oy + s * b_, ox + s * c, oy + s * d) for (a, b_), (c, d) in segs))
add(GR, "How many triangles are there in the given figure?", ["16", "18", "20", "14"],
    "Why: the figure is two squares side by side, each with both diagonals. One such square has 8 triangles: 4 small ones, and 4 made of two small ones (half of the square). Two squares give 16. "
    "Now look for triangles that use both squares: the slanting lines that meet at the middle of the top side make one large triangle on the bottom side, and those that meet at the middle of the bottom side make one on the top side. 16 + 2 = 18. "
    "Trap: 16 forgets the two large triangles. "
    "Grew from: 2021 Q8 and 2018 Q27 (number of triangles in the figure). Count inside each part first, then across the parts.",
    2, k="fig", a=1, f=sfig(TR, 260, 140, 60))
RC = [((0, 0), (6, 0)), ((0, 1), (6, 1)), ((0, 2), (6, 2)), ((0, 3), (6, 3)), ((0, 0), (0, 3)), ((6, 0), (6, 3)),
      ((2, 0), (2, 1)), ((4, 0), (4, 1)), ((2, 2), (2, 3)), ((4, 2), (4, 3))]
def count_rect(segs):
    X = sorted({p[0] for s in segs for p in s}); Y = sorted({p[1] for s in segs for p in s})
    def cov(a, b_):
        u = [s for s in segs if (s[0][1] == s[1][1] == a[1] == b_[1] and s[0][0] <= a[0] and s[1][0] >= b_[0]) or (s[0][0] == s[1][0] == a[0] == b_[0] and s[0][1] <= a[1] and s[1][1] >= b_[1])]
        return bool(u)
    return sum(cov((x1, y1), (x2, y1)) and cov((x1, y2), (x2, y2)) and cov((x1, y1), (x1, y2)) and cov((x2, y1), (x2, y2))
               for x1, x2 in itertools.combinations(X, 2) for y1, y2 in itertools.combinations(Y, 2))
assert count_rect(RC) == 16
add(GR, "How many rectangles are there in the given diagram?", ["13", "15", "16", "18"],
    "Why: count row by row. The top row has 3 boxes: 3 single + 2 double + 1 triple = 6. The bottom row is the same: 6. The middle row is one rectangle: 1. "
    "Now join full rows: top + middle, middle + bottom, and all three: 3. Total 6 + 6 + 1 + 3 = 16. "
    "Trap: 13 forgets the rectangles that cover two or three rows. Boxes of the top row cannot join boxes of the bottom row, because the middle row has no upright lines. "
    "Grew from: 2021 Q49 (how many rectangles are there in the diagram?) and 2018 Q31.",
    2, k="fig", a=2, f=sfig([((a * .55, b_), (c * .55, d)) for (a, b_), (c, d) in RC], 220, 155, 45))
def rp(i, j, s=32): return (round(24 + 44 + i * s - j * s * .5, 1), round(12 + j * s * .866, 1))
assert sum((5 - k_ + 1) * (3 - k_ + 1) for k_ in (1, 2, 3)) == 26
add(GR, "How many rhombuses are there in the figure? (All the small ones are equal rhombuses.)", ["15", "23", "26", "28"],
    "Why: a rhombus has four equal sides, so count by size. The figure has 5 small rhombuses in a row and 3 rows. Size 1: 5 × 3 = 15. Size 2 (2 by 2): 4 × 2 = 8. Size 3 (3 by 3): 3 × 1 = 3. Total 15 + 8 + 3 = 26. "
    "Trap: 23 forgets the three large ones. A 2 by 1 piece is not a rhombus, because its sides are not equal. "
    "Grew from: 2021 Q26 (how many rhombuses are in the figure?). Each time the size grows by one, both numbers fall by one.",
    1, k="fig", a=2, f=svg(252, 108, "".join(line(*rp(0, j), *rp(5, j)) for j in range(4)) + "".join(line(*rp(i, 0), *rp(i, 3)) for i in range(6))))
sq = lambda x, y, r: rect(x - r, y - r, 2 * r, 2 * r)
tri = lambda x, y, r: poly([(x, y - r), (x + r, y + r * .8), (x - r, y + r * .8)])
hexa = lambda x, y, r: ngon(x, y, r, 6, 0)
X_ = lambda x, y, r: line(x - r, y - r, x + r, y + r) + line(x - r, y + r, x + r, y - r)
def nine(draws): return svg(520, 196, "".join(fn(80 + (i % 5) * 90 + (45 if i > 4 else 0), 42 + (i // 5) * 96) + lab(80 + (i % 5) * 90 + (45 if i > 4 else 0), 84 + (i // 5) * 96, str(i + 1)) for i, fn in enumerate(draws)))
G1 = [lambda x, y: ring(x, y, 26) + sq(x, y, 11), lambda x, y: hexa(x, y, 28) + ring(x, y, 12), lambda x, y: sq(x, y, 25) + tri(x, y + 1, 13),
      lambda x, y: sq(x, y, 25) + ring(x, y, 13), lambda x, y: ring(x, y, 26) + tri(x, y, 13), lambda x, y: hexa(x, y, 28) + line(x - 14, y - 24.2, x + 14, y + 24.2) + line(x - 14, y + 24.2, x + 14, y - 24.2),
      lambda x, y: ring(x, y, 26) + ring(x, y, 11), lambda x, y: sq(x, y, 25) + X_(x, y, 25), lambda x, y: hexa(x, y, 28) + tri(x, y, 13)]
add(GR, "Group the given figures into three classes using each figure only once.",
    ["2, 4, 7; 3, 5, 9; 1, 6, 8", "1, 5, 7; 2, 6, 9; 3, 4, 8", "1, 5, 7; 2, 4, 6; 3, 8, 9", "1, 7, 8; 2, 6, 9; 3, 4, 5"],
    "Why: look at the outer shape. 1, 5 and 7 are circles outside, 2, 6 and 9 are six-sided figures outside, 3, 4 and 8 are squares outside. "
    "Trap: option (A) goes by the inner shape. Circles inside (2, 4, 7) and triangles inside (3, 5, 9) look right, but 1, 6 and 8 do not go together: 1 has a square inside, and the other two have crossed lines. A rule must fit all three classes. "
    "Grew from: 2025 Q46 (nine figures classed by their outer shape).",
    1, k="fig", a=1, f=nine(G1))
G2 = [lambda x, y: ring(x - 12, y, 12) + ring(x + 12, y, 12), lambda x, y: tri(x - 9, y, 17) + tri(x + 9, y, 17), lambda x, y: sq(x - 17, y, 11) + ring(x + 17, y, 11),
      lambda x, y: ring(x - 9, y, 16) + ring(x + 9, y, 16), lambda x, y: tri(x - 18, y, 12) + tri(x + 18, y, 12), lambda x, y: sq(x - 11, y - 11, 11) + sq(x + 11, y + 11, 11),
      lambda x, y: sq(x - 7, y, 15) + ring(x + 11, y, 14), lambda x, y: ring(x - 18, y, 11) + ring(x + 18, y, 11), lambda x, y: tri(x - 14, y, 14) + tri(x + 14, y, 14)]
add(GR, "Group the given figures into three classes using each figure only once.",
    ["1, 4, 8; 2, 5, 9; 3, 6, 7", "1, 6, 9; 2, 4, 7; 3, 5, 8", "1, 6, 8; 2, 4, 7; 3, 5, 9", "1, 3, 8; 2, 5, 9; 4, 6, 7"],
    "Why: every figure has two shapes, so look at how they stand. 1, 6 and 9: the two shapes touch at one point. 2, 4 and 7: they cut across each other. 3, 5 and 8: they stand apart. "
    "Trap: option (A) goes by the kind of shape. 1, 4, 8 are circles and 2, 5, 9 are triangles, but 3, 6 and 7 are not alike (6 has two squares, 3 and 7 have a square and a circle). "
    "Grew from: 2025 Q23 (nine figures classed by how a line meets a shape).",
    2, k="fig", a=1, f=nine(G2))
Ls = [(-22, -22), (-4, -22), (-4, 4), (22, 4), (22, 22), (-22, 22)]
Ts = [(-22, -22), (22, -22), (22, -6), (8, -6), (8, 22), (-8, 22), (-8, -6), (-22, -6)]
As = [(-24, -8), (2, -8), (2, -20), (24, 0), (2, 20), (2, 8), (-24, 8)]
sh = lambda P, d: (lambda x, y: poly(move(P, x, y, d)))
G3 = [sh(Ts, 0), sh(Ls, 0), sh(As, 0), sh(Ls, 180), sh(As, 270), sh(Ts, 90)]
add(GR, "Group the given figures into three classes using each figure only once.",
    ["1, 6; 2, 4; 3, 5", "1, 5; 2, 4; 3, 6", "1, 6; 2, 3; 4, 5", "1, 2; 3, 5; 4, 6"],
    "Why: each class is one shape in two positions. 1 and 6 are the T shape (6 is turned a quarter round). 2 and 4 are the L shape (4 is turned half round). 3 and 5 are the arrow (5 points up). "
    "Trap: 1 and 5 both stand upright, but the shapes are different. "
    "Grew from: 2025 Q22 (six figures in three classes of two; there too, one shape is turned round). Count the corners if you are in doubt: T has 8, the arrow 7 and L 6.",
    1, k="fig", a=0, f=many_fig(G3, 78))

# ================================================================ Embedded figures (1)
SQ = [((0, 0), (4, 0)), ((4, 0), (4, 4)), ((4, 4), (0, 4)), ((0, 4), (0, 0))]
MID = [((2, 0), (2, 4)), ((0, 2), (4, 2))]
INN = [((1, 1), (3, 1)), ((3, 1), (3, 3)), ((3, 3), (1, 3)), ((1, 3), (1, 1))]
DIA = [((2, 0), (4, 2)), ((4, 2), (2, 4)), ((2, 4), (0, 2)), ((0, 2), (2, 0))]
XP = [((0, 0), (0, 4)), ((0, 4), (2, 2)), ((2, 2), (4, 4)), ((4, 4), (4, 0))]
OP = [SQ + MID + DIA + [((0, 0), (4, 4))],
      SQ + MID + INN + [((0, 0), (2, 2)), ((2, 2), (4, 0))],
      SQ + MID + [((0, 4), (2, 1)), ((2, 1), (4, 4)), ((0, 0), (2, 1)), ((2, 1), (4, 0))],
      SQ + MID + INN + [((0, 0), (4, 4)), ((4, 0), (0, 4))]]
def on(p, s):
    (x1, y1), (x2, y2) = s
    return abs((x2-x1)*(p[1]-y1) - (y2-y1)*(p[0]-x1)) < 1e-9 and min(x1,x2)-1e-9 <= p[0] <= max(x1,x2)+1e-9 and min(y1,y2)-1e-9 <= p[1] <= max(y1,y2)+1e-9
def hides(segs): return all(any(on((a + (c-a)*t/40, b_ + (d-b_)*t/40), s) for s in segs) for (a, b_), (c, d) in XP for t in range(41))
assert [hides(o) for o in OP] == [False, False, False, True]
def dr(segs, x, y, s=18): return "".join(line(x + s*a, y + s*b_, x + s*c, y + s*d) for (a, b_), (c, d) in segs)
b = lab(190, 46, "(X)") + dr(XP, 224, 10) + line(10, 98, 510, 98, True)
for i, o in enumerate(OP): b += dr(o, 39 + i * 123, 114) + lab(75 + i * 123, 206, "(%d)" % (i + 1))
add(EM, "You are given a figure (X) followed by four alternative figures (1), (2), (3) and (4), such that figure (X) is embedded in one of them. Find the alternative figure which contains figure (X) as its part.", F4,
    "Why: (X) needs the left side, the right side, and two slanting lines that go from the bottom corners up to the exact centre. Every option has the two sides, so check only the slanting lines. "
    "In (4) both diagonals are drawn, so the two lower halves are there. (1) has the line to the bottom right corner but not the one to the bottom left. (2) has only the upper halves. In (3) the lines from the bottom corners meet above the centre. "
    "Grew from: 2025 Q12 and Q13 (figure (X) is embedded in one of them). Find the unusual lines of (X) first and ignore the lines that every option has.",
    1, k="fig", a=3, f=svg(520, 218, b))

assert len(Q) == 50 == len(LEVEL)
if __name__ == "__main__": print(Counter(LEVEL), Counter(q["s"] for q in Q), sum(q["k"] == "fig" or "f" in q for q in Q))
