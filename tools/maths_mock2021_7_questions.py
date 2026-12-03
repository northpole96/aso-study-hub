# Maths Mock 08 (3 Dec 2026): a standard full Maths paper on the 2021 distribution (17 Arithmetic, 14 Algebra,
# 3 Mensuration, 16 Statistics and Probability). User: "make a standard math mock, no need to carry over anything
# from previous". So no redo and no twins: 50 fresh questions, moderate level, in the 2021 booklet order.
# Exact past questions (5, none used as a repeat in Maths Mock 02 to 07): 2021 Q59, Q81, Q89, Q95, Q98.
# First option is the right one (the builder shuffles).

META = dict(
    paper="maths",
    title="ASO Maths Mock 08 (2021 pattern, 50 marks)",
    hub_title="Maths Mock 08 · 2021 pattern, 50 marks",
    masthead="Maths M08",
    heading="Paper II (B) · Mathematics · Mock 08",
    tagline="50 questions, 50 marks, in the <b>2021 paper's mix</b>:<br>17 arithmetic, 14 algebra, 3 mensuration, 16 statistics and probability.<br>Moderate level, <b>all new</b>.",
    key="aso-maths-mock-2027-8",
    code="MA08",
    out="ASO-Maths-Mock-2027-8.html",
    minutes=45,
    seed=20261205,
    order="given",
    weights_note="Topic counts copy the 2021 paper (17 arithmetic, 14 algebra, 3 mensuration, 16 statistics and probability). The 2025 mix is not used here.",
    date="3 Dec 2026",
    draw="hand-made on the 2021 booklet order (17/14/3/16), sixth set on the 2021 mix, nothing carried over from earlier mocks; five exact 2021 questions",
    intro=[
        "This is a standard full Maths paper on the 2021 plan, at the 2021 level: Class 10 ideas, one to three short steps, "
        "nothing that needs more than a minute and a half. The mix is the 2021 mix: arithmetic and statistics with probability "
        "make up two thirds of the paper, algebra a little over a quarter and mensuration only three questions. "
        "Each question is worth one mark and a wrong answer costs a quarter mark.",
        "Nothing is carried over from your earlier mocks. Five questions are real 2021 questions word for word (Q59, Q81, Q89, Q95, Q98) "
        "and the other 45 are new. Give each question about 50 seconds: if it needs more, mark it and come back. In the last five minutes, "
        "guess where you can cross out one option. Press Copy answers at the end to get a report you can paste into the chat.",
    ],
)

Q = []
def add(s, q, o, e, k="one", n=False, c=False, a=None, **x):
    d = dict(s=s, q=q, o=o, e=e, k=k, n=n, c=c, a=a); d.update(x); Q.append(d)

A = "Arithmetic"
G = "Algebra"
M = "Mensuration"
S = "Statistics & Probability"

# ============================================================ ARITHMETIC (17)
add(A, "√0.0729 = ?",
    ["0.27", "0.027", "2.7", "0.207"],
    "0.0729 = 729/10,000, and 729 = 27² and 10,000 = 100². So √0.0729 = 27/100 = 0.27. "
    "Check: 0.27 × 0.27 = 0.0729 ✓ (four decimal places from two plus two). Trap: 0.027 and 2.7 have the right digits but the point in the wrong place. "
    "Slot: Q63 of 2021 (roots of decimals). Next: √1.5625 (= 1.25) or √(0.0169 × 100).",
    calc="0.27")
add(A, "The H.C.F. of two numbers is 12 and their L.C.M. is 144. If one of the numbers is 48, the other number is:",
    ["36", "24", "72", "12"],
    "For two numbers, the product of the numbers = H.C.F. × L.C.M. So 48 × other = 12 × 144 = 1,728 and the other = 1,728 ÷ 48 = 36. "
    "Check: H.C.F. of 48 and 36 is 12 ✓ and their L.C.M. is 144 ✓. Trap: 72 is half of the L.C.M. and 12 is the H.C.F. itself. "
    "Slot: Q52 and Q53 of 2021 (H.C.F. and L.C.M.). Next: two numbers when their sum, H.C.F. and L.C.M. are given.",
    calc="12*144/48")
add(A, "The value of (4.2 × 0.03) ÷ 0.007 is:",
    ["18", "1.8", "180", "0.18"],
    "Multiply the top first: 4.2 × 0.03 = 0.126. Then 0.126 ÷ 0.007 = 126 ÷ 7 = 18. "
    "Quick way to place the point: 4.2 × 3 = 12.6, so with two decimal places 0.126; dividing by 0.007 moves the point three places the other way. "
    "Trap: 1.8 and 180 are the same digits with the point in the wrong place. Slot: Q54 of 2021 (decimals). Next: 0.0144 ÷ 0.012, or 0.6 × 0.06 × 0.006.",
    calc="4.2*0.03/0.007")
add(A, "The value of (7.5² − 2.5²) ÷ 5 is:",
    ["10", "50", "6.25", "12.5"],
    "The top is a difference of squares: 7.5² − 2.5² = (7.5 − 2.5)(7.5 + 2.5) = 5 × 10 = 50. Then 50 ÷ 5 = 10. "
    "Check by hand: 56.25 − 6.25 = 50 ✓. Trap: 50 forgets the final division. Slot: Q55 of 2021 (an identity with decimals). "
    "Next: (6.4² − 3.6²) ÷ 2.8, or a sum of squares such as 8.5² + 1.5² + 2 × 8.5 × 1.5.",
    calc="(7.5**2-2.5**2)/5")
add(A, "The recurring decimal 0.4545... (45 repeating) is equal to the fraction:",
    ["5/11", "9/20", "4/9", "45/100"],
    "Let x = 0.4545... Two digits repeat, so multiply by 100: 100x = 45.4545.... Subtract: 99x = 45, so x = 45/99 = 5/11. "
    "Check: 5 ÷ 11 = 0.4545... ✓. Trap: 45/100 is 0.45 exactly, with nothing repeating. Slot: Q56 of 2021 (recurring decimals). "
    "Next: 0.1666... (one digit not repeating), or the sum of two recurring decimals.",
    calc="5/11")
add(A, "In an election between two candidates, one candidate got 45% of the votes and lost by 1,200 votes. The total number of votes cast was:",
    ["12,000", "10,000", "13,200", "24,000"],
    "The winner got 100 − 45 = 55%. The gap is 55 − 45 = 10% of the votes, and 10% = 1,200. So the total = 1,200 ÷ 0.10 = 12,000. "
    "Trap: 24,000 takes 5% as the gap. Slot: Q58 of 2021 (percent of a total). Next: the number of votes the winner got (6,600).",
    calc="1200/0.10")
add(A, "11 oranges are bought for Rs. 10 and 10 oranges for Rs. 11. What is the gain in percentage?",
    ["21%", "10%", "11%", "20%"],
    "Work with the same number of oranges. Cost of 1 orange = 10/11 rupees. Selling price of 1 orange = 11/10 rupees. Gain % = (11/10 − 10/11) ÷ (10/11) × 100 = (121 − 100)/100 × 100 = 21%. "
    "Check with 110 oranges: cost = 100 and selling price = 121, so the gain is 21 on 100. Trap: 10% is the difference in the rupee figures (11 − 10) taken as a percent. "
    "Slot: Q59 of 2021, asked word for word. Next: 8 articles bought for Rs. 9 and 9 sold for Rs. 8.",
    src="2021 Q59", calc="21")
add(A, "A trader sells two articles at Rs. 1,200 each. On one he gains 20% and on the other he loses 20%. His net loss in rupees is:",
    ["Rs. 100", "Rs. 0", "Rs. 120", "Rs. 240"],
    "Gain 20%: cost = 1,200 ÷ 1.2 = Rs. 1,000. Loss 20%: cost = 1,200 ÷ 0.8 = Rs. 1,500. Total cost = Rs. 2,500 and total selling price = Rs. 2,400. Net loss = Rs. 100 (which is 4%). "
    "Trap: 'no loss, no gain' feels right because the percents are equal, but the loss is on a larger cost price. Slot: Q59 of 2021 (profit and loss). "
    "Next: the same with a gain and a loss of 10% (a loss of 1%).",
    calc="2500-2400")
add(A, "At what rate percent per annum will a sum of money double itself in 8 years at simple interest?",
    ["12.5%", "8%", "10%", "15%"],
    "If the sum doubles, the interest is equal to the sum. So P = P × R × 8 ÷ 100 and R = 100 ÷ 8 = 12.5%. "
    "Trap: 8% mixes up the rate and the time. Slot: Q60 of 2021 (interest). Next: in how many years will a sum become three times at 10% per annum (20 years).",
    calc="100/8")
add(A, "12 men working 8 hours a day can finish a piece of work in 9 days. In how many days will 6 men working 12 hours a day finish the same work?",
    ["12 days", "9 days", "6 days", "18 days"],
    "The work is measured in man-hours: 12 × 8 × 9 = 864. The second group does 6 × 12 = 72 man-hours a day. Days = 864 ÷ 72 = 12. "
    "Trap: 18 days only halves the men and forgets that they work longer each day. Slot: Q61 of 2021 (work). "
    "Next: how many men are needed to finish the work in 6 days working 9 hours a day.",
    calc="12*8*9/(6*12)")
add(A, "A train 150 m long crosses a pole in 6 seconds. The time it takes to cross a bridge 350 m long is:",
    ["20 seconds", "14 seconds", "6 seconds", "24 seconds"],
    "Speed = 150 ÷ 6 = 25 m/s. To cross the bridge the train must travel its own length plus the bridge: 150 + 350 = 500 m. Time = 500 ÷ 25 = 20 seconds. "
    "Trap: 14 seconds uses only the bridge length (350 ÷ 25). Slot: Q62 of 2021 (speed and time). Next: the speed of a train that crosses a 200 m platform in 20 seconds.",
    calc="(150+350)/(150/6)")
add(A, "Three numbers are in the ratio 1 : 2 : 3 and the sum of their squares is 504. The largest number is:",
    ["18", "12", "6", "24"],
    "Let the numbers be k, 2k and 3k. Their squares add to k² + 4k² + 9k² = 14k² = 504, so k² = 36 and k = 6. The numbers are 6, 12 and 18, and the largest is 18. "
    "Check: 36 + 144 + 324 = 504 ✓. Trap: 6 is k, the smallest number. Slot: Q67 of 2021 (ratio and proportion). Next: the sum of the numbers (= 36).",
    calc="3*6")
add(A, "The value of √(7 + 4√3) is:",
    ["2 + √3", "2 − √3", "4 + √3", "7 + √3"],
    "Try to write 7 + 4√3 as a perfect square (a + b)² = a² + b² + 2ab. Take 4√3 = 2 × 2 × √3, so a = 2 and b = √3. Then a² + b² = 4 + 3 = 7 ✓. "
    "So 7 + 4√3 = (2 + √3)², and its square root is 2 + √3. Trap: 2 − √3 is smaller than 1; the root of a number bigger than 7 must be bigger than 2. "
    "Slot: Q63 of 2021 (roots and surds). Next: √(11 − 6√2) = 3 − √2, or √(6 + 2√5).",
    nocalc=True)
add(A, "If 2^(x + 3) − 2^(x + 1) = 192, then x = ?",
    ["5", "4", "6", "3"],
    "Take 2^(x + 1) common: 2^(x + 1) × (2² − 1) = 192, so 2^(x + 1) × 3 = 192 and 2^(x + 1) = 64 = 2⁶. So x + 1 = 6 and x = 5. "
    "Check: 2⁸ − 2⁶ = 256 − 64 = 192 ✓. Trap: 6 is x + 1, not x. Slot: Q65 of 2021 (indices). Next: 3^(x + 2) + 3^x = 90 (x = 2).",
    calc="5")
add(A, "For every natural number n, the number n³ − n is always divisible by:",
    ["6", "8", "12", "9"],
    "n³ − n = n(n − 1)(n + 1), which is the product of three consecutive numbers. Among any three in a row, one is a multiple of 3 and at least one is even, so the product is divisible by 2 × 3 = 6. "
    "Check: for n = 2 the value is 6, which is not divisible by 8, 12 or 9, so only 6 works for every n. Slot: Q66 of 2021 (6n² + 6n is divisible by 12; the same idea). "
    "Next: n² + n is always even, or n(n + 1)(n + 2) is divisible by 6.",
    nocalc=True)
add(A, "The third proportional to 4 and 6 is:",
    ["9", "8", "12", "3"],
    "If a, b and c are in continued proportion, a : b = b : c, so c = b² ÷ a = 36 ÷ 4 = 9. "
    "Check: 4 : 6 = 6 : 9 because both are 2 : 3 ✓. Trap: 8 is the fourth proportional of 4, 6 and 12 mixed up with this one, and 3 is 6 ÷ 2. "
    "Slot: Q68 of 2021 (proportion; the fourth proportional was asked). Next: the mean proportional between 4 and 9 (= 6).",
    calc="36/4")
add(A, "A man walks to his office at 5 km/h and reaches 12 minutes late. If he walks at 6 km/h he reaches exactly on time. The distance of the office is:",
    ["6 km", "5 km", "7.2 km", "12 km"],
    "Let the distance be d km. Time at 5 km/h minus time at 6 km/h = 12 minutes = 1/5 hour. So d/5 − d/6 = 1/5, which is d/30 = 1/5, so d = 6 km. "
    "Check: 6/5 hour = 72 minutes and 6/6 = 60 minutes, and the gap is 12 minutes ✓. Trap: 12 km takes the 12 minutes as 12. "
    "Slot: Q62 of 2021 (speed and time). Next: the same when he is 10 minutes late at one speed and 5 minutes early at the other.",
    calc="6")

# ============================================================ ALGEBRA (14)
add(G, "If the sum of the roots of the equation 2x² − (k + 1)x + 6 = 0 is 5, then k = ?",
    ["9", "10", "5", "−11"],
    "For ax² + bx + c = 0 the sum of the roots is −b/a. Here −b/a = (k + 1)/2. Set it equal to 5: k + 1 = 10 and k = 9. "
    "Check: the equation becomes 2x² − 10x + 6 = 0, with roots adding to 10/2 = 5 ✓. Trap: 10 is k + 1, not k. Slot: Q64 of 2021 (quadratics from roots). "
    "Next: the product of the roots is 3, so the roots are not asked directly; or the sum equal to the product.",
    calc="9")
add(G, "The roots of the equation 2x² − 6x + 5 = 0 are:",
    ["not real", "real and equal", "real and distinct", "rational and distinct"],
    "The discriminant is b² − 4ac = 36 − 40 = −4. A negative discriminant means the equation has no real roots. "
    "Trap: 'real and distinct' needs D > 0, and 'real and equal' needs D = 0. Slot: Q72 of 2021 (discriminant). "
    "Next: the value of k for which kx² − 6x + 9 = 0 has equal roots (k = 1).",
    nocalc=True)
add(G, "If 2x + y = 11 and x − y = 1, then x² + y² = ?",
    ["25", "17", "13", "5"],
    "Add the two equations: 3x = 12, so x = 4. Then y = x − 1 = 3. So x² + y² = 16 + 9 = 25. "
    "Check: 2 × 4 + 3 = 11 ✓. Trap: 17 is 16 + 1, which takes y = 1. Slot: Q71 of 2021 (a pair of linear equations). Next: the value of xy (= 12).",
    calc="16+9")
add(G, "For what value of a does the pair of equations ax + 6y = 5 and 4x + 3y = 7 not have a unique solution?",
    ["8", "4", "2", "12"],
    "A pair has no unique solution when a₁/a₂ = b₁/b₂. Here a/4 = 6/3 = 2, so a = 8. "
    "Check: with a = 8 the first equation is 8x + 6y = 5, which is parallel to 8x + 6y = 14 (twice the second), and 5 ≠ 14, so there is no solution at all. Trap: 2 is the ratio 6/3, not a. "
    "Slot: Q71 and Q73 of 2021 (kinds of solutions). Next: the value of a for which the pair has exactly one solution (any a other than 8).",
    calc="8")
add(G, "The 10th term of an A.P. is 52, and its 17th term is 20 more than its 13th term. The first term is:",
    ["7", "5", "3", "9"],
    "The 17th term minus the 13th term = 4 steps = 4d = 20, so d = 5. The 10th term is a + 9d = 52, so a = 52 − 45 = 7. "
    "Check: the terms are 7, 12, 17, ..., and the 10th is 7 + 45 = 52 ✓. Trap: 5 is the common difference. Slot: Q74 to Q76 of 2021 (A.P. terms). "
    "Next: the 18th term of this A.P. (= 92).",
    calc="52-9*5")
add(G, "The sum of the first 16 terms of an A.P. whose first term is 4 and common difference is 5 is:",
    ["664", "332", "1,328", "680"],
    "S₁₆ = 16/2 × [2 × 4 + 15 × 5] = 8 × [8 + 75] = 8 × 83 = 664. "
    "Check by the last term: the 16th term is 4 + 75 = 79, and 16/2 × (4 + 79) = 664 ✓. Trap: 1,328 forgets the ÷ 2. "
    "Slot: Q75 of 2021 (sum of n terms). Next: the sum from the 5th to the 10th term, or the first term when the sum is given.",
    calc="16/2*(2*4+15*5)")
add(G, "Which term of the A.P. 3, 8, 13, 18, ... is 78?",
    ["16th", "15th", "17th", "14th"],
    "Here a = 3 and d = 5. The n-th term is 3 + (n − 1) × 5 = 78, so (n − 1) × 5 = 75, n − 1 = 15 and n = 16. "
    "Check: the 16th term is 3 + 15 × 5 = 78 ✓. Trap: 15th forgets the '+ 1'. Slot: Q74 to Q76 of 2021 (A.P.). Next: is 100 a term of this A.P.? (No: 97 is not a multiple of 5.)",
    calc="(78-3)/5+1")
add(G, "In a class of 60 students, 35 like cricket, 28 like football and 8 like neither. The number of students who like both games is:",
    ["11", "19", "27", "7"],
    "Those who like at least one game = 60 − 8 = 52. Add the two groups and take away the overlap that was counted twice: 35 + 28 − both = 52, so both = 63 − 52 = 11. "
    "Check: cricket only = 24, football only = 17, both = 11 and neither = 8, which adds to 60 ✓. Trap: 7 forgets those who like neither (63 − 56). "
    "Slot: Q78 of 2021 (sets). Next: the number who like cricket only (24).",
    calc="35+28-52")
add(G, "In a group of 500 students, 300 can speak Odia and 250 can speak Hindi. Every student speaks at least one of the two languages. The number of students who can speak Odia only is:",
    ["250", "200", "50", "300"],
    "Students who speak Hindi (with or without Odia) = 250. So those who speak Odia only = 500 − 250 = 250. "
    "Check: both = 300 + 250 − 500 = 50, so Odia only = 300 − 50 = 250 ✓. Trap: 200 is Hindi-only (250 − 50) mixed up with Odia-only. Slot: Q78 of 2021 (Hindi only). "
    "Next: the number of students who speak both (50).",
    calc="500-250")
add(G, "If x + 1/x = 5, then x² + 1/x² = ?",
    ["23", "25", "27", "21"],
    "Square both sides: (x + 1/x)² = x² + 2 + 1/x² = 25. So x² + 1/x² = 25 − 2 = 23. "
    "Trap: 25 forgets to take away the 2. Slot: Q55 of 2021 (identities). Next: x³ + 1/x³ = (x + 1/x)³ − 3(x + 1/x) = 125 − 15 = 110.",
    calc="25-2")
add(G, "If the determinant |2, x; 3, 5| equals 4, then x = ?",
    ["2", "−2", "14/3", "6"],
    "For |a, b; c, d| the value is ad − bc. Here 2 × 5 − x × 3 = 10 − 3x. Set it equal to 4: 3x = 6, so x = 2. "
    "Trap: 14/3 comes from 10 + 4 = 3x with the sign wrong. Slot: Q69 of 2021 (determinants). Next: the value of x for which |x, 2; 3, 4| = 10.",
    calc="(10-4)/3")
add(G, "If 9^(x − 1) = 27^(x − 2), then x = ?",
    ["4", "3", "2", "6"],
    "Write both sides with base 3: 9 = 3² and 27 = 3³. So 3^(2(x − 1)) = 3^(3(x − 2)). The powers are equal: 2x − 2 = 3x − 6, so x = 4. "
    "Check: 9³ = 729 and 27² = 729 ✓. Trap: 6 comes from solving 2x = 3x − 6 after forgetting the −2. Slot: Q65 of 2021 (indices). Next: 4^(x + 1) = 8^(x − 1) (x = 5).",
    calc="4")
add(G, "A taxi charges a fixed amount plus a fixed rate for every km. The fare for 10 km is Rs. 105 and for 15 km is Rs. 155. The fare for 25 km is:",
    ["Rs. 255", "Rs. 205", "Rs. 275", "Rs. 230"],
    "The extra 5 km cost 155 − 105 = Rs. 50, so the rate is Rs. 10 per km. The fixed charge = 105 − 10 × 10 = Rs. 5. For 25 km: 5 + 25 × 10 = Rs. 255. "
    "Trap: Rs. 205 is the fare for 20 km (155 + 50), not 25 km. Slot: Q71 of 2021 (a linear pair in words). Next: the distance for a fare of Rs. 305.",
    calc="5+25*10")
add(G, "The sum of the first n terms of an A.P. is 2n² + 3n. The 10th term of the A.P. is:",
    ["41", "230", "39", "43"],
    "The n-th term = Sₙ − Sₙ₋₁. S₁₀ = 2 × 100 + 30 = 230 and S₉ = 2 × 81 + 27 = 189. So the 10th term = 230 − 189 = 41. "
    "Check: the first term is S₁ = 5 and the common difference is 4, so the 10th term is 5 + 9 × 4 = 41 ✓. Trap: 230 is the sum of 10 terms, not the 10th term. "
    "Slot: Q75 and Q76 of 2021 (sum of n terms to the n-th term). Next: the common difference (= 4) or the first term (= 5).",
    calc="230-189")
# ============================================================ MENSURATION (3)
add(M, "The angle of elevation of the top of a pole from a point 20 m away from its foot is 60°. The height of the pole is:",
    ["20√3 m", "20 m", "10√3 m", "20/√3 m"],
    "In the right triangle, tan 60° = height ÷ distance, so height = 20 × tan 60° = 20 × √3 = 20√3 m (about 34.6 m). "
    "Trap: 20/√3 m is the height for an angle of 30° (tan 30° = 1/√3), so it mixes up tan 30° and tan 60°. Slot: Q86 of 2021 (heights and angles). "
    "Next: the length of the shadow when the sun's elevation is 45°.",
    nocalc=True)
add(M, "The perimeter of a semicircular park of radius 7 m (including the straight edge) is (take π = 22/7):",
    ["36 m", "22 m", "44 m", "29 m"],
    "The curved part is half of the circle: π r = 22/7 × 7 = 22 m. The straight edge is the diameter = 14 m. Total = 22 + 14 = 36 m. "
    "Trap: 22 m is only the curved part, and 44 m is the whole circle. Slot: Q87 of 2021 (circle and semicircle). "
    "Next: the area of the park (77 m²), or the cost of fencing it.",
    calc="22/7*7+14")
add(M, "A cylindrical tank has a radius of 7 m and a height of 5 m. Its capacity in litres is (take π = 22/7; 1 m³ = 1,000 litres):",
    ["7,70,000", "77,000", "1,54,000", "3,85,000"],
    "Volume = π r² h = 22/7 × 7 × 7 × 5 = 770 m³. Each m³ is 1,000 litres, so the capacity = 770 × 1,000 = 7,70,000 litres. "
    "Trap: 77,000 slips a zero, and 1,54,000 is 22/7 × 49 (the base area) × 1,000. Slot: Q88 of 2021 (volume). Next: the curved surface area of the tank (220 m²).",
    calc="22/7*49*5*1000")

# ============================================================ STATISTICS AND PROBABILITY (16)
add(S, "If a number is selected from the numbers 1 to 25, then find the probability that it is a prime number:",
    ["9/25", "8/25", "10/25", "11/25"],
    "The prime numbers up to 25 are 2, 3, 5, 7, 11, 13, 17, 19 and 23: nine of them. The probability is 9/25. "
    "Trap: 1 is not a prime, and 2 is the only even prime; leaving out 2 gives 8/25. Slot: Q81 of 2021, asked word for word. "
    "Next: a number from 1 to 30 (10 primes) or a number that is neither prime nor composite.",
    src="2021 Q81", calc="9/25")
add(S, "Two coins are tossed together. The probability of getting at most one head is:",
    ["3/4", "1/4", "1/2", "2/3"],
    "The 4 outcomes are HH, HT, TH, TT. At most one head means 0 or 1 head: HT, TH, TT, which is 3 outcomes. The probability is 3/4. "
    "Trap: 1/4 is the chance of two heads (HH only), and 1/2 is the chance of exactly one head. Slot: Q90 of 2021 (coins). Next: at least one head (3/4 as well), or two heads (1/4).",
    calc="3/4")
add(S, "A card is drawn at random from a well-shuffled pack of 52 cards. The probability that it is a red face card (king, queen or jack) is:",
    ["3/26", "3/13", "1/13", "1/26"],
    "The face cards are king, queen and jack in each of 4 suits: 12 in all, and half of them (the hearts and the diamonds) are red: 6. The probability is 6/52 = 3/26. "
    "Trap: 3/13 counts all the 12 face cards; 1/26 is the chance of a red king. Slot: Q81 and Q92 of 2021 (cards). Next: a black card that is not a face card.",
    calc="6/52")
add(S, "A bag contains 4 red balls and 3 white balls. Two balls are drawn one after another without putting the first back. The probability that both are white is:",
    ["1/7", "9/49", "2/7", "3/7"],
    "The first ball is white with probability 3/7. If it is not put back, 2 white balls are left out of 6, so the second is white with probability 2/6. "
    "Both white = 3/7 × 2/6 = 6/42 = 1/7. Trap: 9/49 is the answer with replacement (3/7 × 3/7). Slot: Q85 of 2021 (two selections). "
    "Next: one red and one white (4/7).",
    calc="1/7")
add(S, "A and B are two independent events with P(A) = 0.4 and P(B) = 0.3. The probability that exactly one of them happens is:",
    ["0.46", "0.12", "0.58", "0.7"],
    "Exactly one happens means A only or B only. A only = 0.4 × (1 − 0.3) = 0.28. B only = (1 − 0.4) × 0.3 = 0.18. Add: 0.28 + 0.18 = 0.46. "
    "Trap: 0.7 is P(A) + P(B), which counts the case when both happen twice. And 0.58 is P(A or B) = 0.4 + 0.3 − 0.12. Slot: Q91 of 2021 (probability of events). "
    "Next: the probability that neither happens (0.42).",
    calc="0.4*0.7+0.6*0.3")
add(S, "A single letter is drawn at random from the word \"ASPIRATION\", the probability that it is a vowel is:",
    ["1/2", "2/5", "3/5", "3/10"],
    "ASPIRATION has 10 letters: A, S, P, I, R, A, T, I, O, N. The vowels are A, I, A, I, O, which is 5 letters (repeats count). The probability is 5/10 = 1/2. "
    "Trap: 3/10 counts the different vowels only once (A, I, O), but each letter of the word is a separate chance. Slot: Q89 of 2021, asked word for word. "
    "Next: a consonant from the word EDUCATION, or the probability of the letter A.",
    src="2021 Q89", calc="5/10")
add(S, "Two dice are thrown together. The probability that the sum of the two numbers is greater than 9 is:",
    ["1/6", "1/12", "1/9", "5/36"],
    "The sums above 9 are 10, 11 and 12. Sum 10: (4,6), (5,5), (6,4). Sum 11: (5,6), (6,5). Sum 12: (6,6). That is 3 + 2 + 1 = 6 outcomes out of 36. 6/36 = 1/6. "
    "Trap: 5/36 forgets one of the pairs (the sum 10 has three pairs, not two), and 1/12 counts only 3 pairs. Slot: Q80 to Q92 of 2021 (dice). "
    "Next: the sum is less than 5 (6/36 = 1/6 again) or the sum is a multiple of 4.",
    calc="6/36")
add(S, "A number is chosen at random from the numbers 1 to 30. The probability that it is a multiple of 4 or of 6 is:",
    ["1/3", "2/5", "1/2", "4/15"],
    "Multiples of 4 up to 30: 4, 8, 12, 16, 20, 24, 28, which is 7. Multiples of 6: 6, 12, 18, 24, 30, which is 5. The numbers 12 and 24 are in both lists, so take them away once: 7 + 5 − 2 = 10. "
    "The probability is 10/30 = 1/3. Trap: 2/5 (= 12/30) does not take away the common multiples. Slot: Q81 of 2021 (counting favourable cases). "
    "Next: a multiple of both 4 and 6 (= multiple of 12, 2/30 = 1/15).",
    calc="10/30")
add(S, "A die is rolled once. The probability that the number is a prime or an even number is:",
    ["5/6", "2/3", "1/2", "1/6"],
    "Primes on a die: 2, 3, 5. Even numbers: 2, 4, 6. Combine and count 2 only once: {2, 3, 4, 5, 6}, which is 5 numbers. The probability is 5/6. "
    "Trap: 1 is the only number left out; 6/6 would add 3 + 3 and count the 2 twice. Slot: Q92 of 2021 (a die). Next: a number that is neither prime nor even (1/6).",
    calc="5/6")
add(S, "The mean of the five observations x, x + 2, x + 4, x + 6 and x + 8 is 11. Then x = ?",
    ["7", "9", "3", "11"],
    "Add the five numbers: 5x + (2 + 4 + 6 + 8) = 5x + 20. The mean is (5x + 20) ÷ 5 = x + 4. So x + 4 = 11 and x = 7. "
    "Check: 7, 9, 11, 13, 15 have the mean 11 ✓ (the middle value in an evenly spaced list). Trap: 11 is the mean, which is the middle term, not the first. "
    "Slot: Q94 to Q97 of 2021 (mean). Next: the median of the same numbers (also 11).",
    calc="11-4")
add(S, "The median of the data 7, 3, 12, 9, 5, 15, 11, 4 is:",
    ["8", "9", "7", "7.5"],
    "First arrange in order: 3, 4, 5, 7, 9, 11, 12, 15. There are 8 numbers (an even count), so the median is the average of the 4th and 5th: (7 + 9) ÷ 2 = 8. "
    "Trap: taking the 4th or the 5th value alone (7 or 9) forgets the average; and the numbers must be sorted first. Slot: Q100 of 2021 (median, ungrouped in this form). "
    "Next: the median after adding the number 20 to the data (then the 5th value, 9).",
    calc="(7+9)/2")
add(S, "The range of the data 12, 7, 25, 18, 3, 30 is:",
    ["27", "33", "17", "30"],
    "Range = highest value − lowest value = 30 − 3 = 27. "
    "Trap: 33 adds them; 30 is the highest value only. Slot: Q94 to Q100 of 2021 (data and spread). Next: the range after removing the highest value (22).",
    calc="30-3")
add(S, "In a grouped data of 50 observations, the median class is 20–30. The cumulative frequency of the class before it is 15 and the frequency of the median class is 20. The median is:",
    ["25", "20", "30", "27.5"],
    "Use median = l + [(N/2 − cf) ÷ f] × h. Here l = 20, N/2 = 25, cf = 15, f = 20 and h = 10. Median = 20 + [(25 − 15) ÷ 20] × 10 = 20 + 5 = 25. "
    "Trap: 20 is only the lower limit of the class. Slot: Q100 of 2021 (median of a grouped table). Next: the same with N = 60, or finding the median class first.",
    calc="20+(25-15)/20*10")
add(S, "The mean of the first six even natural numbers is:",
    ["7", "6", "12", "6.5"],
    "The numbers are 2, 4, 6, 8, 10, 12. Their sum is 42 and the mean is 42 ÷ 6 = 7. "
    "Shortcut: the mean of the first n even numbers is n + 1 = 7. Trap: 6 is the number of terms, and 12 is the last term. Slot: Q98 of 2021 (mean of the first few terms). "
    "Next: the mean of the first 10 odd numbers (= 10).",
    calc="42/6")
add(S, "What is the mean of 1st 5 multiples of 7?",
    ["21", "35", "14", "28"],
    "The first five multiples of 7 are 7, 14, 21, 28 and 35. Their sum is 105 and the mean is 105 ÷ 5 = 21. "
    "Shortcut: for evenly spaced numbers the mean is the middle one (the 3rd), which is 21. Trap: 35 is the last multiple, and 28 is the 4th. "
    "Slot: Q98 of 2021, asked word for word. Next: the mean of the first 6 multiples of 5 (= 17.5).",
    src="2021 Q98", calc="105/5")
add(S, "The average of 30 numbers is 12. The average of the first 20 of them is 11 and that of the next 9 is 10. The last number is:",
    ["50", "40", "60", "30"],
    "Use totals. The sum of all 30 = 30 × 12 = 360. The first 20 add up to 20 × 11 = 220 and the next 9 to 9 × 10 = 90. The last number = 360 − 220 − 90 = 50. "
    "Trap: 30 averages the three groups' means without using the group sizes. Slot: Q95 of 2021, asked word for word. Next: the average of two numbers left out, or the 11th number of 21 numbers.",
    src="2021 Q95", calc="360-220-90")
