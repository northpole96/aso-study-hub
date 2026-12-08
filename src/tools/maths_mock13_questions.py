# Maths Mock 13 (8 Dec 2026): full-syllabus Maths paper, 50 questions, 45 min.
# User: "now make a 50 question math mock, you know the drill".
# Plan drawn with draw.py maths --n 50 --seed 456810 (25 / 11 / 4 / 10).
# Exact past questions: 2021 Q97 (drawn) and 2018 Q99 (swapped in for the drawn 2021 Q99, which tests the same fact as 2021 Q97).
# Every other question is a past type with a twist, checked against all older sets before writing.
# First option is the right one unless a is set; the builder shuffles.

META = dict(
    paper="maths",
    title="ASO Maths Mock 13 (50 marks)",
    hub_title="Maths Mock 13 · 50 marks",
    masthead="Maths M13",
    heading="Paper II (B) · Mathematics · Mock 13",
    tagline="50 questions, 50 marks, drawn from the <b>2015, 2018, 2021 and 2025</b> papers.<br>Two past questions word for word,<br>the rest the <b>next variation</b> of a past type.",
    key="aso-maths-mock-2027-13",
    code="MA13",
    out="maths/mocks/mock-13.html",
    minutes=45,
    seed=20261208,
    order="given",
    weights_note="2021 and 2025 at full weight, 2015 and 2018 at half; 25 arithmetic, 11 algebra, 4 mensuration, 10 statistics and probability.",
    date="8 Dec 2026",
    draw="python3 scripts/draw.py maths --n 50 --seed 456810",
    intro=[
        "This paper follows the same blocks as the real booklet: arithmetic first, then algebra, mensuration and statistics with probability. "
        "The counts come from a fresh draw on the past papers (25, 11, 4 and 10). Each question is worth one mark and a wrong answer costs a quarter mark.",
        "Two questions are past questions word for word, because the examiner repeats. The other 48 are the next variation of a past type: "
        "a reversed unknown, an extra condition, or an angle no earlier mock has used (pasture rent, two clocks, a dead heat, CI minus SI for three years, "
        "the a³ + b³ + c³ identity, mean deviation). Give each question about 50 seconds. Press Copy answers at the end to get a report you can paste into the chat.",
    ],
)

Q = []
def add(s, q, o, e, k="one", n=False, c=False, a=None, **x):
    d = dict(s=s, q=q, o=o, e=e, k=k, n=n, c=c, a=a); d.update(x); Q.append(d)

A = "Arithmetic"
G = "Algebra"
M = "Mensuration"
S = "Statistics & Probability"

# ============================================================ ARITHMETIC (25)
add(A, "The value of (25³ + 35³ + 40³ − 3 × 25 × 35 × 40) ÷ (25² + 35² + 40² − 25 × 35 − 35 × 40 − 40 × 25) is:",
    ["100", "1", "35,000", "75"],
    "Use the identity a³ + b³ + c³ − 3abc = (a + b + c)(a² + b² + c² − ab − bc − ca). The top is the bottom times (a + b + c), "
    "so the value is a + b + c = 25 + 35 + 40 = 100. No long multiplication is needed. "
    "Trap: 1 cancels the brackets as if they were equal. Family: simplification by identities (2015 Q55, 2018 Q55, 2021 Q55 used [(a + b)² − (a − b)²] ÷ ab). "
    "Next: (a³ + b³) ÷ (a² − ab + b²) = a + b, or the same identity when a + b + c = 0 (then a³ + b³ + c³ = 3abc).",
    calc="(25**3+35**3+40**3-3*25*35*40)/(25**2+35**2+40**2-25*35-35*40-40*25)")
add(A, "A is twice as old as B was when A was as old as B is now. If the sum of their present ages is 63 years, the present age of A is:",
    ["36 years", "27 years", "42 years", "32 years"],
    "Let the present ages be A and B (A is older). A was as old as B is now A − B years ago; B's age then was B − (A − B) = 2B − A. "
    "So A = 2(2B − A), which gives 3A = 4B, that is A : B = 4 : 3. With A + B = 63: A = 63 × 4/7 = 36 and B = 27. "
    "Check: 9 years ago A was 27 (B's age now) and B was 18; twice 18 = 36 ✓. Trap: 27 is B. "
    "Family: ages (2025 Q52, Q85). Next: the same sentence with a difference of ages given instead of the sum.",
    calc="63*4/7")
add(A, "A 25% rise in the price of rice lets a man buy 2 kg less rice for Rs. 400. The new price of rice per kg is:",
    ["Rs. 50", "Rs. 40", "Rs. 45", "Rs. 60"],
    "Shortcut: at the new price, the 2 kg he loses is worth 25% of the money: 25% of 400 = Rs. 100. So the new price = 100 ÷ 2 = Rs. 50 a kg. "
    "Check: old price = 50 ÷ 1.25 = Rs. 40; Rs. 400 bought 10 kg before and 8 kg now, 2 kg less ✓. "
    "Trap: Rs. 40 is the old price. Family: percentage (2025 Q58, Q66, Q94, Q96). The common version is a price cut that buys more; "
    "this is the reverse. Next: a 20% cut that gives 5 kg more (then the money's 20% buys 5 kg at the new price).",
    calc="0.25*400/2")
add(A, "The two hands of a clock, the hour hand and the minute hand, make an angle at 9:12. The smaller angle between them is:",
    ["156°", "204°", "144°", "168°"],
    "Angle = |30H − 5.5M| = |30 × 9 − 5.5 × 12| = |270 − 66| = 204°. That is more than 180°, so the smaller angle is 360° − 204° = 156°. "
    "Trap: 204° is the reflex (larger) angle; 144° forgets that the hour hand moves (it moves 6° in 12 minutes). "
    "Family: clocks (2025 Q55, Q69). Next: at what time between 9 and 10 the hands are together (9:49 1/11).",
    calc="360-(30*9-5.5*12)")
add(A, "The least number of five digits which is exactly divisible by each of 12, 15 and 18 is:",
    ["10,080", "10,000", "10,020", "10,260"],
    "A number divisible by 12, 15 and 18 is a multiple of their L.C.M. = 180. The least five-digit number is 10,000; "
    "10,000 ÷ 180 = 55 remainder 100, so the next multiple is 180 × 56 = 10,080. "
    "Trap: 10,020 is divisible by 12 and 15 but not by 18 (10,020 ÷ 18 = 556.67). Family: number system (2025 Q56, Q70, Q71, Q100). "
    "Next: the greatest four-digit number divisible by them (9,900), or the same with a remainder left in each case.",
    calc="180*56")
add(A, "A, B and C rent a pasture for Rs. 4,500. A puts in 12 cows for 5 months, B puts in 15 cows for 4 months and C puts in 10 cows for 3 months. C's share of the rent is:",
    ["Rs. 900", "Rs. 1,125", "Rs. 1,500", "Rs. 1,800"],
    "Rent is shared in the ratio of cow-months (cows × months): A = 12 × 5 = 60, B = 15 × 4 = 60, C = 10 × 3 = 30. Ratio 60 : 60 : 30 = 2 : 2 : 1. "
    "C's share = 4,500 × 1/5 = Rs. 900. Trap: Rs. 1,125 shares by months only (3/12 of 4,500); Rs. 1,500 shares equally. "
    "Family: partnership (2025 Q63, Q81: money × months). The pasture is the same rule with cows in place of money. Next: a partner who joins after a few months.",
    calc="4500*30/150")
add(A, "If xᵃ = y, yᵇ = z and zᶜ = x, then the value of abc is:",
    ["1", "0", "−1", "3"],
    "Start from x and substitute back: x = zᶜ = (yᵇ)ᶜ = y^(bc) = (xᵃ)^(bc) = x^(abc). So x¹ = x^(abc), and the powers must be equal: abc = 1. "
    "Trap: 0 comes from adding the powers instead of multiplying them. Family: indices and surds (2025 Q76, Q80, Q86, Q93). "
    "Next: if 2ˣ = 3ʸ = 6⁻ᶻ, then 1/x + 1/y + 1/z = 0.",
    calc="1")
add(A, "Two clocks are set right at 12 noon. One gains 2 minutes every hour and the other loses 1 minute every hour. After how many hours will the two clocks show times that differ by exactly 1 hour?",
    ["20 hours", "30 hours", "60 hours", "24 hours"],
    "Every hour the first clock goes 2 minutes ahead and the second falls 1 minute behind, so the gap between them grows by 2 + 1 = 3 minutes an hour. "
    "A gap of 60 minutes needs 60 ÷ 3 = 20 hours. Trap: 60 hours uses only the losing clock; 30 hours uses only the gaining clock. "
    "Family: clocks that gain or lose (2025 Q55, Q69). Next: the true time when a clock that loses shows a given time.",
    calc="60/3")
add(A, "The least number that must be subtracted from 6,000 to make it a perfect square is:",
    ["71", "84", "29", "61"],
    "77² = 5,929 and 78² = 6,084. The largest square below 6,000 is 5,929, so subtract 6,000 − 5,929 = 71. "
    "Trap: 84 is the number to be added (6,084 − 6,000). Family: square roots (2025 Q99). "
    "Next: the least number to multiply or divide by to get a perfect square (use prime factors).",
    calc="6000-77**2")
add(A, "Rs. 3,900 is divided among A, B and C in the ratio 1/2 : 1/3 : 1/4. The share of B is:",
    ["Rs. 1,200", "Rs. 1,300", "Rs. 1,800", "Rs. 900"],
    "Clear the fractions with the L.C.M. of 2, 3, 4 = 12: 1/2 : 1/3 : 1/4 = 6 : 4 : 3, total 13 parts. One part = 3,900 ÷ 13 = 300. "
    "B = 4 × 300 = Rs. 1,200 (A = 1,800, C = 900). Trap: Rs. 1,300 divides equally. "
    "Family: ratio and proportion (2018 Q68, 2021 Q68, 2025 Q92). Next: A : B = 2 : 3 and B : C = 4 : 5, find A : B : C.",
    calc="3900*4/13")
add(A, "The H.C.F. of 210 and 55 can be written as 210 × 5 + 55y. The value of y is:",
    ["−19", "19", "−21", "−17"],
    "First find the H.C.F. by Euclid's division: 210 = 3 × 55 + 45; 55 = 1 × 45 + 10; 45 = 4 × 10 + 5; 10 = 2 × 5 + 0. The H.C.F. is 5. "
    "Then 5 = 1,050 + 55y, so 55y = −1,045 and y = −19. Trap: 19 drops the minus sign. "
    "Family: real numbers (2015 Q52, Q53, Q57, the NCERT Class 10 chapter). Next: show that every odd integer is of the form 4q + 1 or 4q + 3.",
    calc="(5-1050)/55")
add(A, "A runs 7/4 times as fast as B. In a race of 350 m, how much start should A give B so that the race ends in a dead heat (both reach the post together)?",
    ["150 m", "200 m", "100 m", "175 m"],
    "Speeds A : B = 7 : 4. In the time A runs 350 m, B runs 350 × 4/7 = 200 m. So B must start 350 − 200 = 150 m ahead. "
    "Trap: 200 m is the distance B runs, not the start. Family: races (2025 Q60, Q65). "
    "Next: A gives B a start and still wins by some seconds: find B's speed.",
    calc="350-350*4/7")
add(A, "Rs. 5,000 is invested at compound interest at 10% for the first year and 12% for the second year (interest added every year). The compound interest for the 2 years is:",
    ["Rs. 1,160", "Rs. 1,100", "Rs. 1,050", "Rs. 1,160.50"],
    "Amount after year 1 = 5,000 × 1.10 = 5,500. Amount after year 2 = 5,500 × 1.12 = 6,160. CI = 6,160 − 5,000 = Rs. 1,160. "
    "Trap: Rs. 1,100 is the simple interest (10% + 12% = 22% of 5,000); the extra Rs. 60 is 12% of the first year's Rs. 500 interest. Rs. 1,160.50 uses the average rate 11% for both years. "
    "Family: SI and CI (2018 Q60, 2021 Q60, 2025 Q78, Q90). Next: CI − SI for 2 years at one rate, P(r/100)².",
    calc="5000*1.1*1.12-5000")
add(A, "The value of 1,001 × 999 is:",
    ["999,999", "1,000,001", "998,001", "1,000,999"],
    "Write it as (1,000 + 1)(1,000 − 1) = 1,000² − 1² = 1,000,000 − 1 = 999,999. This is a² − b² used backwards. "
    "Trap: 1,000,001 adds the 1² instead of subtracting; 998,001 is 999². Family: simplification (2015 Q55, 2018 Q55, 2021 Q55). "
    "Next: 98 × 102 = 9,996, or 1,005² − 995² = 20,000.",
    calc="1001*999")
add(A, "One-fourth of a pole is in the mud, one-third of it is in the water and the remaining 10 m is above the water. The length of the pole is:",
    ["24 m", "30 m", "20 m", "36 m"],
    "Part in mud and water = 1/4 + 1/3 = 7/12. The part above water = 1 − 7/12 = 5/12, and that is 10 m. Length = 10 ÷ 5/12 = 24 m. "
    "Trap: 30 m uses 1/3 for the part above water. Family: fractions in word problems (2025 Q51, Q87). "
    "Next: spends 1/4, then 2/3 of the rest, left with a sum: find the whole.",
    calc="10/(1-1/4-1/3)")
add(A, "A and B start together from the same point on a circular track of 600 m and run in opposite directions at 5 m/s and 7 m/s. They will meet for the first time after:",
    ["50 seconds", "300 seconds", "100 seconds", "120 seconds"],
    "Running in opposite directions, they close the gap at 5 + 7 = 12 m/s. They meet when together they have covered one round: 600 ÷ 12 = 50 seconds. "
    "Trap: 300 seconds uses the difference 7 − 5 (that is for the same direction). Family: races and tracks (2025 Q60, Q65). "
    "Next: when they first meet again at the starting point (L.C.M. of their lap times).",
    calc="600/12")
add(A, "A sum is lent at simple interest at 5% per annum for the first 2 years, 8% per annum for the next 3 years and 10% per annum after that. The total interest at the end of 8 years is Rs. 3,200. The sum is:",
    ["Rs. 5,000", "Rs. 4,000", "Rs. 6,400", "Rs. 4,800"],
    "Add up the rate-years: 5 × 2 + 8 × 3 + 10 × 3 = 10 + 24 + 30 = 64% of the sum. So 0.64 × P = 3,200 and P = Rs. 5,000. "
    "Trap: Rs. 4,000 takes 10% for all 8 years (80%); Rs. 6,400 takes 10% for only 5 years. Family: SI and CI (2018 Q60, 2021 Q60, 2025 Q78, Q90). "
    "Next: the rate is raised by 2% after the sum is known: find the new amount.",
    calc="3200/0.64")
add(A, "A man spends 75% of his income. His income goes up by 20% and his expenditure goes up by 10%. His savings go up by:",
    ["50%", "30%", "10%", "40%"],
    "Take income = 100. Spending = 75, saving = 25. New income = 120, new spending = 75 × 1.1 = 82.5, new saving = 120 − 82.5 = 37.5. "
    "Rise in saving = 12.5 on 25 = 50%. Trap: 10% (= 20% − 10%) treats percentages as if they subtract. "
    "Family: percentage (2025 Q58, Q66, Q94, Q96). Next: savings stay the same: find how much spending must go up.",
    calc="((120-82.5)-25)/25*100")
add(A, "A train passes two persons walking in the same direction as the train at 3 km/h and 5 km/h in 10 seconds and 11 seconds respectively. The speed of the train is:",
    ["25 km/h", "27 km/h", "23 km/h", "30 km/h"],
    "Let the speed be v km/h. The train's length is the same both times: (v − 3) × 10 = (v − 5) × 11 (the 5/18 cancels on both sides). "
    "10v − 30 = 11v − 55, so v = 25 km/h. Length = 22 × 5/18 × 10 = 61.1 m. "
    "Trap: 27 km/h adds the speeds (that is for people walking towards the train). Family: trains (2025 Q59, Q82). Next: the length of the train from the same data.",
    calc="(5*11-3*10)/(11-10)")
add(A, "A and B can do a work in 10 days, B and C in 12 days, and C and A in 15 days. C alone can do it in:",
    ["40 days", "24 days", "60 days", "30 days"],
    "Add the three pairs: 2(A + B + C) = 1/10 + 1/12 + 1/15 = (6 + 5 + 4)/60 = 1/4, so A + B + C = 1/8 a day. "
    "C = (A + B + C) − (A + B) = 1/8 − 1/10 = 1/40, so C alone takes 40 days. Trap: 24 days is A alone (1/8 − 1/12 = 1/24). "
    "Family: time and work (2025 Q53, Q73, Q77, Q83). Next: all three together (8 days).",
    calc="1/((1/10+1/12+1/15)/2-1/10)")
add(A, "A car covers a distance in 8 hours. If its speed is increased by one-third, the time it saves on the same distance is:",
    ["2 hours", "6 hours", "2 hours 40 minutes", "4 hours"],
    "If the speed becomes 4/3 of the old speed, the time becomes 3/4 of the old time (speed and time go opposite ways for a fixed distance): 8 × 3/4 = 6 hours. "
    "Time saved = 8 − 6 = 2 hours. Trap: 2 hours 40 minutes takes one-third off the time (8/3); 6 hours is the new time, not the saving. "
    "Family: speed and time (2018 Q62, 2021 Q62, 2025 Q54, Q64). Next: a train goes 20% slower and is 30 minutes late: its usual time.",
    calc="8-8*3/4")
add(A, "Which of the following pairs can NOT be the H.C.F. and L.C.M. of two numbers?",
    ["H.C.F. 16, L.C.M. 136", "H.C.F. 12, L.C.M. 72", "H.C.F. 15, L.C.M. 90", "H.C.F. 18, L.C.M. 108"],
    "The H.C.F. always divides the L.C.M. exactly. 72 ÷ 12 = 6, 90 ÷ 15 = 6, 108 ÷ 18 = 6, but 136 ÷ 16 = 8.5, so 16 and 136 can not be the H.C.F. and L.C.M. of any two numbers. "
    "Family: real numbers (2015 Q52, Q53, Q57) and H.C.F./L.C.M. (2021 Q53). Rule pair to remember: H.C.F. × L.C.M. = product of the two numbers. "
    "Next: the L.C.M. from the product and the H.C.F.",
    nocalc=True)
add(A, "A boat goes 30 km upstream and comes back downstream in 4 hours 30 minutes in all. The speed of the boat in still water is 15 km/h. The speed of the stream is:",
    ["5 km/h", "3 km/h", "4 km/h", "2.5 km/h"],
    "Let the stream be s. 30/(15 − s) + 30/(15 + s) = 4.5. The left side is 30 × 30/(225 − s²) = 900/(225 − s²). So 225 − s² = 900 ÷ 4.5 = 200, s² = 25 and s = 5 km/h. "
    "Check: 30/10 + 30/20 = 3 + 1.5 = 4.5 hours ✓. Trap: 4 km/h comes from 60 ÷ 15. "
    "Family: boats and streams (2015 Q66: 1 hour more upstream than downstream). Next: the downstream and upstream speeds from two trips.",
    calc="(225-900/4.5)**0.5")
add(A, "A fruit seller buys 20 kg of apples at Rs. 40 per kg. 4 kg of them rot and are thrown away. To make a profit of 20% on his whole outlay, he must sell the rest at:",
    ["Rs. 60 per kg", "Rs. 48 per kg", "Rs. 50 per kg", "Rs. 56 per kg"],
    "Cost = 20 × 40 = Rs. 800. A 20% profit needs a selling price of 800 × 1.2 = Rs. 960. Only 20 − 4 = 16 kg are left to sell: 960 ÷ 16 = Rs. 60 per kg. "
    "Trap: Rs. 48 adds 20% to the price per kg and forgets the rotten 4 kg; Rs. 50 is the break-even price (800 ÷ 16). "
    "Family: profit and loss (2018 Q59, 2021 Q59, 2025 Q72, Q89). Next: two articles sold at the same price, one at a gain and one at a loss.",
    calc="800*1.2/16")
add(A, "The L.C.M. of two numbers is 12 times their H.C.F. The sum of the H.C.F. and the L.C.M. is 403. If one number is 93, the other number is:",
    ["124", "186", "62", "155"],
    "Let H.C.F. = h. Then L.C.M. = 12h and h + 12h = 13h = 403, so h = 31 and L.C.M. = 372. "
    "Other number = H.C.F. × L.C.M. ÷ 93 = 31 × 372 ÷ 93 = 124. Check: H.C.F.(93, 124) = 31 ✓. "
    "Trap: 186 is 2 × 93. Family: H.C.F. and L.C.M. (2021 Q53, 2025 Q61, Q79, Q84). Next: two numbers from their ratio and H.C.F.",
    calc="31*372/93")

# ============================================================ ALGEBRA (11)
add(G, "The number 50 is divided into two parts such that the sum of their reciprocals is 1/12. The larger part is:",
    ["30", "25", "35", "40"],
    "Let the parts be x and 50 − x. 1/x + 1/(50 − x) = 50 ÷ [x(50 − x)] = 1/12, so x(50 − x) = 600, x² − 50x + 600 = 0, (x − 20)(x − 30) = 0. "
    "The parts are 20 and 30; the larger is 30. Trap: 25 halves 50. Family: word equations (2015 Q69, 2025 Q62, Q98). Next: two numbers with a given sum and product.",
    calc="30")
add(G, "If A is the matrix [[1, 2], [3, 4]] (each inner bracket is a row), then the element in the second row and first column of A² is:",
    ["15", "9", "22", "10"],
    "A² = A × A. The (2, 1) element = (row 2 of A) · (column 1 of A) = 3 × 1 + 4 × 3 = 3 + 12 = 15. "
    "In full, A² = [[7, 10], [15, 22]]. Trap: 9 squares the element 3 itself; 22 is the (2, 2) element. "
    "Family: matrices and determinants (2018 Q69, Q70, 2021 Q69, Q70). Next: |A²| = |A|² = (−2)² = 4.",
    calc="3*1+4*3")
add(G, "If α and β are the zeroes of the polynomial 2x² − 7x + 3, then the value of α²β + αβ² is:",
    ["21/4", "7/2", "3/2", "−21/4"],
    "α²β + αβ² = αβ(α + β). For ax² + bx + c: α + β = −b/a = 7/2 and αβ = c/a = 3/2. So the value = 3/2 × 7/2 = 21/4. "
    "(The zeroes are 3 and 1/2: 9 × 1/2 + 3 × 1/4 = 21/4 ✓.) Trap: −21/4 takes α + β = b/a. "
    "Family: polynomials (2015 Q71, Q72, Q73). Next: 1/α + 1/β = (α + β)/αβ = 7/3.",
    calc="3/2*7/2")
add(G, "A number is as much greater than 36 as it is less than 86. The number is:",
    ["61", "50", "25", "66"],
    "Let it be x. x − 36 = 86 − x, so 2x = 122 and x = 61. It is the number exactly midway: (36 + 86) ÷ 2. "
    "Trap: 50 is the difference 86 − 36; 25 is half of it. Family: word equations (2015 Q69, 2025 Q62, Q98). Next: a number whose 7 times less 15 equals twice it plus 10 (x = 5).",
    calc="(36+86)/2")
add(G, "The pair of equations 3x + 2y = 5 and 6x + 4y = 9, drawn as graphs, gives:",
    ["Parallel lines (no solution)", "Coincident lines (infinitely many solutions)", "Intersecting lines (exactly one solution)", "Perpendicular lines (exactly one solution)"],
    "Compare the ratios: a₁/a₂ = 3/6 = 1/2, b₁/b₂ = 2/4 = 1/2, c₁/c₂ = 5/9. The first two are equal but not equal to the third, so the lines are parallel and the pair has no solution (it is inconsistent). "
    "Rules: a₁/a₂ ≠ b₁/b₂: intersecting, one solution (consistent). All three equal: coincident, infinitely many (dependent). "
    "Family: linear pairs (2018 Q71, Q73, 2021 Q71, Q73). Next: the value of k that makes the lines coincident.",
    nocalc=True)
add(G, "In an A.P. whose common difference is not zero, the sum of the first 10 terms is equal to the sum of the first 15 terms. The sum of the first 25 terms is:",
    ["0", "25", "Equal to the sum of the first 10 terms", "Twice the sum of the first 10 terms"],
    "S₁₀ = S₁₅ means the 11th to 15th terms add to 0. Those five terms have the 13th term in the middle, so 5 × a₁₃ = 0 and a₁₃ = 0. "
    "In 25 terms the 13th term is the middle term, so S₂₅ = 25 × a₁₃ = 0. Check with Sₙ = n/2[2a + (n − 1)d]: S₁₀ = S₁₅ gives 2a + 24d = 0, and S₂₅ = 25/2 × (2a + 24d) = 0 ✓. "
    "General rule: if Sₚ = S_q, then S₍ₚ₊q₎ = 0. Family: A.P. sums (2018 Q77, 2021 Q75, Q76, Q77). Next: S₁₁ from the 6th term (11 × a₆).",
    calc="0")
add(G, "Three numbers are in A.P. Their sum is 18 and the sum of their squares is 158. The largest of them is:",
    ["11", "10", "12", "9"],
    "Take the numbers as a − d, a, a + d. Sum = 3a = 18, so a = 6. Sum of squares = 3a² + 2d² = 108 + 2d² = 158, so d² = 25 and d = 5. "
    "The numbers are 1, 6, 11; the largest is 11. Trap: 10 takes d = 4. "
    "Family: A.P. terms (2015 Q64, 2018 Q74, Q76, 2021 Q74). Next: three numbers in A.P. with a given sum and product.",
    calc="6+5")
add(G, "The discriminant of the quadratic equation √3x² + 10x + 7√3 = 0 is:",
    ["16", "184", "−16", "58"],
    "D = b² − 4ac = 10² − 4 × √3 × 7√3 = 100 − 4 × 21 = 100 − 84 = 16. Since D > 0 and is a perfect square, the roots are real and different. "
    "Trap: 184 adds 84 instead of subtracting; 58 uses 4 × 7 × 3/2. Family: discriminant (2015 Q65, 2018 Q72, 2021 Q72 asked it for whole-number coefficients). "
    "Next: the roots themselves (−√3 and −7/√3).",
    calc="100-4*3*7")
add(G, "The 7th term of an A.P. is 34 and its 15th term is 74. The 25th term of the A.P. is:",
    ["124", "129", "119", "134"],
    "a + 6d = 34 and a + 14d = 74. Subtract: 8d = 40, so d = 5 and a = 34 − 30 = 4. The 25th term = a + 24d = 4 + 120 = 124. "
    "Shortcut: from the 15th term go 10 steps on: 74 + 10 × 5 = 124. Trap: 129 takes 25 × 5 + 4. "
    "Family: A.P. terms (2015 Q64, 2018 Q74, Q76, 2021 Q74). Next: which term of the A.P. is 199 (the 40th).",
    calc="4+24*5")
add(G, "In a group of 60 people, 35 drink tea, 30 drink coffee and 10 drink neither. The number of people who drink tea only (not coffee) is:",
    ["20", "15", "25", "5"],
    "People who drink at least one = 60 − 10 = 50. Both = n(T) + n(C) − n(T ∪ C) = 35 + 30 − 50 = 15. Tea only = 35 − 15 = 20. "
    "Trap: 15 is the number who drink both; 25 is 35 − 10. Family: sets (2018 Q78, Q83, 2021 Q78, Q83). Next: coffee only (15) or exactly one of the two (35).",
    calc="35-(35+30-50)")
add(G, "A is a matrix of order 2 × 3 and B is a matrix of order 3 × 4. The order of the product AB is:",
    ["2 × 4", "3 × 3", "4 × 2", "AB cannot be formed"],
    "AB can be formed when the number of columns of A equals the number of rows of B (3 = 3 ✓). The product takes the rows of A and the columns of B: 2 × 4. "
    "BA cannot be formed (B has 4 columns but A has 2 rows). Trap: 3 × 3 takes the matching middle numbers. "
    "Family: matrices (2018 Q69, Q70, 2021 Q69, Q70). Next: the number of elements in a matrix of order m × n (mn).",
    nocalc=True)

# ============================================================ MENSURATION (4)
add(M, "The area of a rhombus is 96 cm² and one of its diagonals is 16 cm. The perimeter of the rhombus is:",
    ["40 cm", "48 cm", "56 cm", "28 cm"],
    "Area = ½ × d₁ × d₂, so 96 = ½ × 16 × d₂ and d₂ = 12 cm. The diagonals bisect each other at right angles, so a side = √(8² + 6²) = √100 = 10 cm. "
    "Perimeter = 4 × 10 = 40 cm. Trap: 56 cm adds the diagonals and doubles. Family: area and perimeter (2015 Q80, Q84). Next: the area of a trapezium.",
    calc="4*((16/2)**2+(12/2)**2)**0.5")
add(M, "A hemispherical bowl has an inner radius of 21 cm. How much water can it hold? (Take π = 22/7; 1 litre = 1,000 cm³.)",
    ["19.404 litres", "38.808 litres", "9.702 litres", "29.106 litres"],
    "Volume of a hemisphere = (2/3)πr³ = 2/3 × 22/7 × 21 × 21 × 21 = 19,404 cm³ = 19.404 litres. "
    "Trap: 38.808 litres is the full sphere (4/3)πr³. Family: solids (2015 Q86, Q89, Q91, Q92). Next: the curved surface area of the bowl, 2πr² = 2,772 cm².",
    calc="2/3*22/7*21**3/1000")
add(M, "From a point on the ground, the angle of elevation of the top of a tower is 30°. On walking 40 m towards the tower, the angle of elevation becomes 60°. The height of the tower is:",
    ["20√3 m", "40√3 m", "10√3 m", "40 m"],
    "Let the height be h and the nearer distance x. tan 60° = h/x gives x = h/√3. tan 30° = h/(x + 40) gives x + 40 = h√3. "
    "Subtract: 40 = h√3 − h/√3 = 2h/√3, so h = 20√3 m (about 34.64 m). Shortcut: when the angles are 30° and 60°, the height is always (√3/2) × the walk = 20√3."
    "Trap: 40√3 m uses only the 30° triangle. Family: heights and distances (2021 Q86). Next: the distance of the tower from the second point (20 m).",
    nocalc=True)
add(M, "The difference between the circumference and the diameter of a circle is 30 cm. The radius of the circle is (take π = 22/7):",
    ["7 cm", "14 cm", "3.5 cm", "10.5 cm"],
    "2πr − 2r = 30, so 2r(22/7 − 1) = 30, that is 2r × 15/7 = 30, so r = 7 cm. "
    "Trap: 14 cm is the diameter. Family: circles (2015 Q83, 2018 Q87, Q88, 2021 Q87). Next: the circumference exceeds the radius by 37 cm (then r = 7 too).",
    calc="30/(2*(22/7-1))")

# ============================================================ STATISTICS & PROBABILITY (10)
add(S, "Find the sum of deviations of the variate values 3, 4, 6, 7, 8 and 14 from their mean?",
    ["0", "3", "4", "6"],
    "The sum of the deviations of any set of values from their mean is always 0. "
    "Here the mean is 42 ÷ 6 = 7, and the deviations −4, −3, −1, 0, 1, 7 add to 0. The examiner asked it again in general form (2021 Q99: for P values, the sum is 0).",
    calc="0", src="2021 Q97")
add(S, "In a histogram, the area of each rectangle is proportional to:",
    ["The frequency of its class", "The class mark of its class", "The upper limit of its class", "The cumulative frequency up to that class"],
    "A histogram has rectangles drawn on the class intervals with no gaps. The area (width × height) of each rectangle stands for the frequency of that class; "
    "when the classes are of equal width the heights also show the frequencies. A bar graph is different: its bars have equal width and gaps, and only the height matters. "
    "Family: data basics (2015 Q93, Q94). Next: the class mark of 10–20 (15) or the class size.",
    nocalc=True)
add(S, "Four coins are tossed together. The probability of getting at least one head and at least one tail is:",
    ["7/8", "3/4", "15/16", "1/2"],
    "Total outcomes = 2⁴ = 16. The only outcomes without both a head and a tail are HHHH and TTTT. So the favourable outcomes = 16 − 2 = 14 and the probability = 14/16 = 7/8. "
    "Trap: 15/16 removes only one of the two. Family: coins (2018 Q81, 2021 Q90). Next: exactly 2 heads with 4 coins (6/16 = 3/8).",
    calc="14/16")
add(S, "A coin is tossed three times. The probability that heads and tails come alternately (no two same results one after the other) is:",
    ["1/4", "1/8", "1/2", "3/8"],
    "There are 2³ = 8 outcomes. Alternating ones: HTH and THT, 2 outcomes. Probability = 2/8 = 1/4. "
    "Trap: 1/8 counts only HTH. Family: coins (2018 Q81, 2021 Q90). Next: the first toss is a head and the last is a tail (2/8 = 1/4).",
    calc="2/8")
add(S, "The probability of an event E is 0.05 less than the probability of 'not E'. The probability of E is:",
    ["0.475", "0.525", "0.45", "0.5"],
    "P(E) + P(not E) = 1. Let P(E) = p; then P(not E) = p + 0.05. So 2p + 0.05 = 1 and p = 0.475. "
    "Trap: 0.525 is P(not E). Family: probability basics, p + q = 1 (2018 Q79, Q90, 2021 Q79, Q91). Next: P(E) is 3 times P(not E): P(E) = 3/4.",
    calc="0.95/2")
add(S, "The geometric mean of the numbers 2, 2², 2³, …, 2⁹ is:",
    ["32", "16", "64", "512"],
    "G.M. of n numbers = (product)^(1/n). Product = 2^(1 + 2 + … + 9) = 2⁴⁵. G.M. = (2⁴⁵)^(1/9) = 2⁵ = 32. "
    "Short rule: the G.M. of 2¹, …, 2ⁿ is 2 to the average of the powers, (n + 1)/2. Trap: 512 = 2⁹ is the last number. "
    "Family: G.M. (2018 Q94 asked 3, 3², …, 3ⁿ; 2021 Q94 asked 4 and 16). Next: the G.M. of 4, 8 and 16 (8).",
    calc="2**5")
add(S, "The mean deviation about the mean of the data 2, 4, 6, 8, 10 is:",
    ["2.4", "0", "2.8", "3"],
    "Mean = 30 ÷ 5 = 6. Absolute deviations |x − 6|: 4, 2, 0, 2, 4; their sum is 12. Mean deviation = 12 ÷ 5 = 2.4. "
    "Trap: 0 is the plain sum of deviations (signs kept), which is always 0. That is why the mean deviation uses absolute values. "
    "Family: dispersion (2018 Q99, Q100, 2021 Q97, Q99). Next: the variance of the same data (8).",
    calc="12/5")
add(S, "For two positive numbers, the arithmetic mean is 10 and the geometric mean is 8. Their harmonic mean is:",
    ["6.4", "9", "5.6", "8"],
    "For two positive numbers, A.M. × H.M. = (G.M.)². So H.M. = 64 ÷ 10 = 6.4. (The numbers are 4 and 16: A.M. 10, G.M. 8, H.M. 2 × 4 × 16 ÷ 20 = 6.4 ✓.) "
    "Always A.M. ≥ G.M. ≥ H.M. Trap: 9 takes the average of 10 and 8. Family: means and G.M. (2018 Q94, 2021 Q94). Next: the two numbers from their A.M. and G.M.",
    calc="64/10")
add(S, "The arithmetic mean of two numbers is 6.5 and their geometric mean is 6. The larger number is:",
    ["9", "8", "12", "6"],
    "a + b = 2 × 6.5 = 13 and ab = 6² = 36. The numbers are the roots of x² − 13x + 36 = 0, that is (x − 4)(x − 9) = 0: 4 and 9. The larger is 9. "
    "Trap: 12 halves 36 wrongly as 3 × 12. Family: means and G.M. (2018 Q94, 2021 Q94). Next: the G.M. of the two numbers 3 and 27 (9).",
    calc="9")
add(S, "The variance of the first n natural numbers is:",
    ["(n² − 1)/12", "(n² − 1)/6", "(n² + 1)/6", "(n² + 1)/12"],
    "For 1, 2, …, n: mean = (n + 1)/2 and the mean of the squares = (n + 1)(2n + 1)/6. "
    "Variance = (n + 1)(2n + 1)/6 − (n + 1)²/4 = (n + 1)(n − 1)/12 = (n² − 1)/12. For n = 5: (25 − 1)/12 = 2 ✓ (1, 2, 3, 4, 5 has variance 2). "
    "Its standard deviation is √[(n² − 1)/12].",
    nocalc=True, src="2018 Q99")
