# Maths Mock 05 (1 Dec 2026): fourth full Maths paper on the 2021 distribution (17 Arithmetic, 14 Algebra,
# 3 Mensuration, 16 Statistics and Probability). User: "set a math mock, follow question distribution of 2021
# pyq, moderate difficulty".
# Every question is a type that Maths Mock 02, 03 and 04 did not ask (indices, surds, remainders with HCF,
# election votes, successive discounts, two articles, partnership, average speed, boats, work and leak, ages,
# unit digit, pass marks, teacher in an average; factor and remainder theorem, double roots, x + 1/x,
# a³ + b³, A.P. term count, set union; ladder, hemisphere, cube; two children, 3C2/8C2, digit sum, coin and die,
# frequency-table mean and median, wrong-entry mean, variance, quartile, mode).
# Exact past questions (4): 2021 Q62, Q66, Q85, Q94. First option is right (the builder shuffles).

META = dict(
    paper="maths",
    title="ASO Maths Mock 05 (2021 pattern, moderate)",
    hub_title="Maths Mock 05 · 2021 pattern, moderate",
    masthead="Maths M05",
    heading="Paper II (B) · Mathematics · Mock 05",
    tagline="50 questions in the <b>2021 paper's mix</b>:<br>17 arithmetic, 14 algebra, 3 mensuration, 16 statistics and probability.<br>Moderate level, <b>new question types</b>.",
    key="aso-maths-mock-2027-5",
    code="MA05",
    out="ASO-Maths-Mock-2027-5.html",
    minutes=45,
    seed=20261202,
    order="given",
    weights_note="Topic counts copy the 2021 paper (17 arithmetic, 14 algebra, 3 mensuration, 16 statistics and probability). The 2025 mix is not used here.",
    date="1 Dec 2026",
    draw="hand-made on the 2021 booklet order (2021 split 17/14/3/16), fourth set after Maths Mock 02, 03 and 04, new question types",
    intro=[
        "This is the fourth full Maths paper on the 2021 plan, at the 2021 level: Class 10 ideas, one to three short steps, "
        "nothing that needs more than a minute and a half. The mix is the 2021 mix, so arithmetic and statistics with "
        "probability make up two thirds of the paper, algebra a little over a quarter and mensuration only three questions.",
        "Four questions are the real 2021 questions word for word (Q62, Q66, Q85, Q94). The other 46 are new and ask types "
        "that Mocks 02, 03 and 04 did not: indices and surds, remainders with the H.C.F., votes in an election, two "
        "successive discounts, two articles sold at the same price, partnership, average speed, boats, work with a leak, "
        "ages, unit digits, pass marks, the factor and remainder theorems, roots in a ratio, a table of frequencies, a "
        "wrong entry in a mean, the variance, the quartile and the mode. Every explanation names the 2021 slot it belongs "
        "to and the next type to expect. Press Copy answers at the end and paste the report into the chat for a redo set.",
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
add(A, "The value of (16)^(3/4) × (8)^(−2/3) is:",
    ["2", "8", "1/4", "4"],
    "16^(3/4) = (2⁴)^(3/4) = 2³ = 8. 8^(−2/3) = (2³)^(−2/3) = 2⁻² = 1/4. The product is 8 × 1/4 = 2. "
    "Trap: 8 forgets the second factor, and 1/4 forgets the first. Slot: Q54 and Q63 of 2021 (decimals and roots, the 'powers' family). "
    "Next: (125)^(2/3) ÷ (25)^(−1/2), or 3^(x+1) = 81.",
    calc="2")
add(A, "On rationalising the denominator, 1/(√7 − √6) becomes:",
    ["√7 + √6", "√7 − √6", "13", "1"],
    "Multiply the top and the bottom by the 'friend' (√7 + √6). The bottom becomes (√7)² − (√6)² = 7 − 6 = 1, so the answer is "
    "√7 + √6. Trap: √7 − √6 is the number you started with in the denominator. Slot: Q63 of 2021 (a root). "
    "Next: 1/(√5 + 2) − 1/(√5 − 2) or the value of √3 + 1/√3.",
    nocalc=True)
add(A, "A number leaves the remainder 29 when it is divided by 56. What is the remainder when the same number is divided by 8?",
    ["5", "29", "3", "7"],
    "Write the number as 56k + 29. Since 56 = 8 × 7 is a multiple of 8, the part 56k leaves no remainder with 8. So the remainder is that of 29 ÷ 8, which is 5 (29 = 3 × 8 + 5). "
    "Trap: 29 is bigger than the divisor 8, so it cannot be a remainder. Slot: Q52 of 2021 (number system). "
    "Next: the remainder by 7 (29 ÷ 7 leaves 1), or the same with 56 changed to 45 and the divisor 9.",
    calc="29%8")
add(A, "What percent of 2.5 km is 400 m?",
    ["16%", "160%", "6.25%", "1.6%"],
    "Put both in one unit: 2.5 km = 2500 m. Then 400 ÷ 2500 × 100 = 16%. "
    "Trap: 160% comes from using 2.5 m, and 6.25% from using 25 m. Slot: Q58 of 2021 (percentage). "
    "Next: what percent of 2 hours is 15 minutes (12.5%) or of Re. 1 is 35 paise.",
    calc="400/2500*100")
add(A, "A shopkeeper allows two successive discounts of 20% and 10% on an article. The single discount that is equal to these two is:",
    ["28%", "30%", "25%", "27%"],
    "Take the price as 100. After 20% off it is 80. After 10% off 80 it is 80 × 0.9 = 72. The discount is 100 − 72 = 28%. "
    "Trap: 30% is the plain sum. Never add successive percentages. Slot: Q57 and Q59 of 2021 (percentages). "
    "Next: a discount of 20% and then 20%, or two successive increases of 10%.",
    calc="100-100*0.8*0.9")
add(A, "A man sells two articles at Rs. 1,200 each. On one he gains 20% and on the other he loses 20%. His overall result is:",
    ["a loss of 4%", "no gain, no loss", "a gain of 4%", "a loss of 2%"],
    "The first cost 1200 ÷ 1.2 = 1000. The second cost 1200 ÷ 0.8 = 1500. Total cost = 2500 and total sale = 2400. "
    "Loss = 100, and 100 ÷ 2500 = 4%. Trap: 'no gain, no loss' feels right because 20% and 20% look equal, but the loss is taken on a bigger cost. "
    "Slot: Q59 of 2021 (profit and loss). Next: both sold at 10% gain and loss (loss = (10/10)% = 1%).",
    calc="100/2500*100")
add(A, "The average of five consecutive even numbers is 36. The largest of these numbers is:",
    ["40", "38", "42", "44"],
    "Five consecutive even numbers with the average 36 have 36 in the middle: 32, 34, 36, 38, 40. The largest is 40. "
    "Check: the total is 180 and 180 ÷ 5 = 36. Trap: 38 is the number just after the middle one. Slot: Q95 and Q98 of 2021 (average). "
    "Next: seven consecutive odd numbers with the average 21, or the smallest number.",
    calc="36+4")
add(A, "The ratio between the speeds of two trains is 7 : 8. If the second train runs 400 km in 4 hours, then the speed of the first train is:",
    ["87.5 km/h", "70 km/h", "75 km/h", "84 km/h"],
    "The second train goes 400 ÷ 4 = 100 km/h. The first is 7/8 of that: 100 × 7/8 = 87.5 km/h. "
    "Trap: 70 is 7 × 10, taking the ratio as the speed. This is the real 2021 Q62. Next: two trains crossing each other, or a train passing a platform.",
    src="2021 Q62", calc="100*7/8")
add(A, "If 3A = 4B = 6C, then A : B : C is:",
    ["4 : 3 : 2", "3 : 4 : 6", "2 : 3 : 4", "6 : 4 : 3"],
    "Let each equal the L.C.M. 12: 3A = 12 gives A = 4, 4B = 12 gives B = 3, and 6C = 12 gives C = 2. So A : B : C = 4 : 3 : 2. "
    "Trap: 3 : 4 : 6 is the numbers in front of the letters, which is the opposite ratio. Slot: Q67 of 2021 (ratio and proportion). "
    "Next: A : B = 2 : 3 and B : C = 4 : 5, then A : B : C.",
    nocalc=True)
add(A, "An article is sold for Rs. 450 at a gain of 12.5%. Its cost price is:",
    ["Rs. 400", "Rs. 393.75", "Rs. 450", "Rs. 506.25"],
    "Selling price = 112.5% of the cost price, so the cost price = 450 ÷ 1.125 = Rs. 400. "
    "Check: 12.5% of 400 is 50 and 400 + 50 = 450. Trap: Rs. 393.75 takes 12.5% off 450 (that is a different base). "
    "Slot: Q59 of 2021 (profit and loss). Next: the same with a loss of 12.5% (cost = 450 ÷ 0.875 = Rs. 514.29), or the gain when the cost and the sale price are given.",
    calc="450/1.125")
add(A, "A and B can do a piece of work in 6 days and 12 days respectively. They are paid Rs. 1,800 for the whole work, and they work together. B's share of the money is:",
    ["Rs. 600", "Rs. 900", "Rs. 1,200", "Rs. 300"],
    "The money is shared in the ratio of the work done each day. In a day A does 1/6 and B does 1/12, a ratio of 2 : 1. So A gets 2/3 and B gets 1/3 of Rs. 1,800. B's share = Rs. 600. "
    "Trap: Rs. 1,200 is A's share, and Rs. 900 divides equally. Slot: Q61 of 2021 (work). Next: three workers A, B and C, or one of them works fewer days.",
    calc="1800/3")
add(A, "The cost of 6 pens is Rs. 90. The cost of 4 dozen pens is:",
    ["Rs. 720", "Rs. 360", "Rs. 540", "Rs. 60"],
    "One pen costs 90 ÷ 6 = Rs. 15. 4 dozen = 48 pens, so the cost is 48 × 15 = Rs. 720. "
    "Trap: Rs. 360 uses 24 pens (2 dozen). Slot: Q58 of 2021 (a simple unit method). Next: the cost of 15 pens when 9 pens cost Rs. 117, or the number of pens bought for Rs. 405.",
    calc="48*90/6")
add(A, "The mean proportional between 4 and 25 is:",
    ["10", "14.5", "100", "20"],
    "The mean proportional x of a and b satisfies a : x = x : b, so x² = ab and x = √(4 × 25) = √100 = 10. "
    "Check: 4 : 10 = 10 : 25 (both are 2 : 5). Trap: 14.5 is the plain average, and 100 forgets the square root. Slot: Q68 of 2021 (proportion). "
    "Next: the third proportional to 6 and 18, and the fourth proportional to 5, 8 and 15, which were asked before.",
    calc="(4*25)**0.5")
add(A, "Rs. 1,560 is divided among three persons in the ratio 2 : 3 : 7. The largest share is:",
    ["Rs. 910", "Rs. 780", "Rs. 390", "Rs. 520"],
    "The parts add up to 2 + 3 + 7 = 12, so one part is 1560 ÷ 12 = Rs. 130. The largest share is 7 × 130 = Rs. 910. "
    "Trap: 130 × 3 = 390 is the middle share, and 520 is 4 parts. Slot: Q67 of 2021 (ratio). "
    "Next: the smallest share, or the difference between the largest and smallest.",
    calc="1560/12*7")
add(A, "The number of zeros at the end of the product 100 × 25 × 40 × 5 is:",
    ["5", "4", "3", "6"],
    "Multiply step by step: 100 × 25 = 2500, then × 40 = 100000, then × 5 = 500000. There are 5 zeros. "
    "Or count the pairs of factors 2 and 5: 100 = 2² × 5², 25 = 5², 40 = 2³ × 5 and 5 = 5, so there are six 5s but only five 2s, and the number of zeros is the smaller count, 5. "
    "Trap: 6 is the count of 5s, but every zero also needs a 2. Slot: Q52 of 2021 (number system). Next: the zeros at the end of 10 × 15 × 20 × 25.",
    calc="5")
add(A, "A student gets 40% of the total marks and fails by 20 marks. Another student gets 50% and passes by 40 marks. The total marks are:",
    ["600", "400", "500", "300"],
    "The pass mark is the same: 40% of the total + 20 = 50% of the total − 40. So 10% of the total = 60 and the total is 600. "
    "The pass mark is 260. Trap: 60 is 10% of the total, not the total. Slot: Q58 of 2021 (percentage). "
    "Next: a student who gets 35% fails by 15 marks and one who gets 40% passes by 10, or a third student's marks.",
    calc="60/0.1")
add(A, "The average age of 30 students in a class is 14 years. When the teacher's age is added, the average becomes 15 years. The age of the teacher is:",
    ["45 years", "44 years", "40 years", "35 years"],
    "The students' total age is 30 × 14 = 420. With the teacher, 31 people have a total of 31 × 15 = 465. The teacher is 465 − 420 = 45. "
    "Shortcut: the teacher raised the average of 31 persons by 1, so he is 15 + 30 × 1 = 45. Trap: 44 comes from 14 + 30. "
    "Slot: Q95 of 2021 (average, here in the arithmetic block). Next: a member leaves and the average falls.",
    calc="31*15-30*14")

# ============================================================ ALGEBRA (14)
add(G, "The roots of the equation 2x² − 7x + 3 = 0 are:",
    ["3 and 1/2", "−3 and −1/2", "3 and −1/2", "−3 and 1/2"],
    "Split the middle term: 2x² − 6x − x + 3 = 2x(x − 3) − 1(x − 3) = (2x − 1)(x − 3). So x = 1/2 or x = 3. "
    "Check: the sum 3 + 1/2 = 7/2 equals −b/a = 7/2 and the product 3/2 equals c/a. Trap: the sign change when the middle term is negative. "
    "Slot: Q64 and Q72 of 2021 (quadratics). Next: x² − 7x + 12 = 0 or the roots of 3x² − x − 2 = 0.",
    nocalc=True)
add(G, "The sum of the squares of two consecutive odd natural numbers is 130. The smaller number is:",
    ["7", "5", "9", "11"],
    "Let the numbers be n and n + 2. n² + (n + 2)² = 130 gives 2n² + 4n + 4 = 130, so n² + 2n − 63 = 0, which is (n + 9)(n − 7) = 0. n = 7 (positive). "
    "Check: 7² + 9² = 49 + 81 = 130. Trap: 9 is the larger number. Slot: Q64 of 2021 (a quadratic from a word problem). "
    "Next: the sum of squares of two consecutive even numbers is 100.",
    calc="7")
add(G, "If 2x + 3y = 12 and 3x + 2y = 13, then x + y is:",
    ["5", "25", "1", "6"],
    "Add the two equations: 5x + 5y = 25, so x + y = 5. (You do not need x and y separately: x = 3 and y = 2.) "
    "Trap: 25 is the total of the right sides, before dividing by 5. Slot: Q71 and Q73 of 2021 (a pair of linear equations). "
    "Next: subtract instead, which gives x − y = 1.",
    calc="5")
add(G, "The numerator of a fraction is 2 less than its denominator. If 1 is added to both, the fraction becomes 4/5. The fraction is:",
    ["7/9", "5/7", "3/5", "9/11"],
    "Let the fraction be (d − 2)/d. Adding 1 to both gives (d − 1)/(d + 1) = 4/5, so 5d − 5 = 4d + 4 and d = 9. The fraction is 7/9. "
    "Check: 8/10 = 4/5. Trap: 5/7 is a fraction of the same kind that gives 6/8 = 3/4. Slot: Q71 of 2021 (a linear pair in words). "
    "Next: a fraction that becomes 1/2 when 5 is taken from both, or two numbers whose sum and difference are given.",
    nocalc=True)
add(G, "The sum of the zeroes of the polynomial 3x² − 9x + 5 is:",
    ["3", "−3", "5/3", "9"],
    "For ax² + bx + c the sum of the zeroes is −b/a = 9/3 = 3 and the product is c/a = 5/3. "
    "Trap: −3 forgets the minus sign of −b, and 5/3 is the product. Slot: Q64 of 2021 (roots of a quadratic). "
    "Next: the zeroes of x² − 5x + 6 are 2 and 3, or the quadratic when the sum and product are given.",
    calc="9/3")
add(G, "If x = 2 is a root of the equation x² + kx − 10 = 0, then k is:",
    ["3", "−3", "7", "−7"],
    "If x = 2 is a root, it satisfies the equation: 4 + 2k − 10 = 0, so 2k = 6 and k = 3. The other root is −5, since the product of the roots is −10. "
    "Trap: −3 puts x = −2. Slot: Q64 and Q72 of 2021 (quadratics). Next: both roots are given and you find the equation.",
    calc="3")
add(G, "The sum of a positive number and its reciprocal is 10/3. The greater of the two such numbers is:",
    ["3", "1/3", "10", "3/10"],
    "Let the number be x. x + 1/x = 10/3, so 3x² − 10x + 3 = 0, which factorises as (3x − 1)(x − 3) = 0. So x = 3 or x = 1/3, and the greater is 3. "
    "Check: 3 + 1/3 = 10/3. Trap: 1/3 is the other number of the pair. Slot: Q64 of 2021 (a quadratic from a word problem). "
    "Next: the sum of a number and its reciprocal is 13/6, or 5/2.",
    calc="3")
add(G, "If x − y = 3 and xy = 10, then x² + y² is:",
    ["29", "19", "9", "49"],
    "(x − y)² = x² − 2xy + y², so x² + y² = (x − y)² + 2xy = 9 + 20 = 29. Check with x = 5 and y = 2: 25 + 4 = 29. "
    "Trap: 19 subtracts 2xy instead of adding. Slot: Q55 of 2021 (an identity). Next: (x + y)² when x² + y² and xy are given.",
    calc="9+20")
add(G, "The value of 51² − 49² is:",
    ["200", "100", "2", "2500"],
    "Use a² − b² = (a + b)(a − b) = (51 + 49)(51 − 49) = 100 × 2 = 200. Trap: 2 is only (a − b), and 100 only (a + b). "
    "Slot: Q55 of 2021 (an identity). Next: 8.75² − 1.25² or 103 × 97 (as 100² − 3²).",
    calc="51**2-49**2")
add(G, "The number of terms in the A.P. 7, 13, 19, …, 205 is:",
    ["34", "33", "35", "32"],
    "The common difference is 6. The number of terms n = (last − first) ÷ d + 1 = (205 − 7) ÷ 6 + 1 = 33 + 1 = 34. "
    "Trap: 33 forgets the + 1. Slot: Q74 to Q77 of 2021 (A.P.). Next: the number of terms of 3, 8, 13, … up to 253, or whether 100 is in the list.",
    calc="(205-7)/6+1")
add(G, "How many terms of the A.P. 3, 7, 11, … must be taken so that the sum is 300?",
    ["12", "10", "15", "25"],
    "a = 3 and d = 4. S = n/2 × [6 + 4(n − 1)] = n(2n + 1). Set n(2n + 1) = 300: 2n² + n − 300 = 0, which factorises as (n − 12)(2n + 25) = 0. n = 12. "
    "Check: the 12th term is 3 + 11 × 4 = 47, and 12 × (3 + 47) ÷ 2 = 300. Trap: 15 is a guess from 300 ÷ 20. Slot: Q75 and Q77 of 2021 (A.P.). "
    "Next: how many terms of 24, 21, 18, … give a sum of 78 (two answers, 4 and 13).",
    calc="12")
add(G, "If n(A) = 20, n(B) = 15 and n(A ∩ B) = 8, then n(A ∪ B) is:",
    ["27", "35", "43", "12"],
    "n(A ∪ B) = n(A) + n(B) − n(A ∩ B) = 20 + 15 − 8 = 27. The people in both are counted twice in 35, so we take them off once. "
    "Trap: 35 forgets the overlap. Slot: Q78 of 2021 (two sets). Next: the number in A only (12) or neither (when the total is given).",
    calc="20+15-8")
add(G, "If n is a natural number, then (6n² + 6n) is always divisible by:",
    ["6 and 12 only", "6 only", "12 only", "18 only"],
    "6n² + 6n = 6n(n + 1). The product n(n + 1) is of two consecutive numbers, so it is always even. So the whole is a multiple of 12, and "
    "so of 6 too. It is not always a multiple of 18 (n = 1 gives 12). This is the real 2021 Q66. Next: n³ − n, or 4n² + 4n.",
    src="2021 Q66", nocalc=True)
add(G, "The quadratic equation 2x² − 4x + 3 = 0 has:",
    ["no real roots", "two equal real roots", "two different real roots", "one root only, which is 3"],
    "The discriminant b² − 4ac = 16 − 24 = −8, which is below zero. A negative discriminant means no real roots. "
    "Trap: 'two different roots' is true only when the discriminant is above zero. Slot: Q72 of 2021 (the discriminant). "
    "Next: the value of k for which kx² + 6x + 1 = 0 has equal roots.",
    nocalc=True)

# ============================================================ MENSURATION (3)
add(M, "The total surface area of a cube is 150 cm². Its volume is:",
    ["125 cm³", "25 cm³", "150 cm³", "216 cm³"],
    "A cube has 6 faces, so 6a² = 150, a² = 25 and the side a = 5 cm. The volume is a³ = 125 cm³. "
    "Trap: 25 is the area of one face. Slot: Q87 and Q88 of 2021 (a solid). Next: the surface area when the volume is 64 cm³, or a cuboid.",
    calc="5**3")
add(M, "A ladder 10 m long leans against a wall and makes an angle of 60° with the ground. How high up the wall does it reach?",
    ["5√3 m", "5 m", "10√3 m", "10/√3 m"],
    "The ladder is the hypotenuse. The height on the wall is 10 × sin 60° = 10 × √3/2 = 5√3 m (about 8.66 m). The foot of the ladder is 10 × cos 60° = 5 m from the wall. "
    "Trap: 5 m is the distance on the ground. Slot: Q86 of 2021 (heights and distances). Next: a ladder at 45°, or the angle when the foot is 5 m away.",
    nocalc=True)
add(M, "The total surface area of a solid hemisphere of radius 7 cm is (π = 22/7):",
    ["462 cm²", "308 cm²", "154 cm²", "616 cm²"],
    "Total surface area of a hemisphere = curved surface 2πr² + flat top πr² = 3πr² = 3 × 22/7 × 49 = 462 cm². "
    "Trap: 308 is only the curved part, and 154 is only the flat top. Slot: Q87 and Q88 of 2021 (circle and solids). "
    "Next: the volume 2/3 πr³ of the same hemisphere (718.67 cm³).",
    calc="3*22/7*49")

# ============================================================ STATISTICS AND PROBABILITY (16)
add(S, "Two dice are thrown together. The probability that the product of the two numbers is 12 is:",
    ["1/9", "1/6", "1/12", "1/18"],
    "The pairs with product 12 are (2, 6), (6, 2), (3, 4) and (4, 3): 4 pairs out of 36. P = 4/36 = 1/9. "
    "Trap: 1/12 is 3 pairs, forgetting that (6, 2) and (2, 6) are different. Slot: Q92 of 2021 (dice). Next: product is 6 (also 4 pairs) or the sum is a multiple of 3.",
    calc="4/36")
add(S, "Two dice are thrown together. The probability of getting a sum of 8 or a doublet (the same number on both dice) is:",
    ["5/18", "11/36", "1/3", "1/4"],
    "A doublet: 6 pairs. A sum of 8: (2,6), (6,2), (3,5), (5,3), (4,4), which is 5 pairs. But (4, 4) is in both lists, so the total is 6 + 5 − 1 = 10. "
    "P = 10/36 = 5/18. Trap: 11/36 counts (4, 4) twice. Slot: Q92 of 2021 (dice). Next: a sum of 7 or a doublet (6 + 6 = 12 pairs, no overlap).",
    calc="10/36")
add(S, "A card is drawn from a well-shuffled pack of 52 cards. The probability that it is a black card or a queen is:",
    ["7/13", "15/26", "1/2", "29/52"],
    "Black cards: 26. Queens: 4. But two queens (spades and clubs) are black and are in both lists, so the number of cards = 26 + 4 − 2 = 28. P = 28/52 = 7/13. "
    "Trap: 15/26 is 30/52, which counts the two black queens twice. Slot: Q84 of 2021 (picking one from a group). Next: a red card or an ace (26 + 2 = 28 again).",
    calc="28/52")
add(S, "A bag has 12 balls. The probability of drawing a red ball is 1/3. If 6 more red balls are added to the bag, the probability of drawing a red ball becomes:",
    ["5/9", "1/2", "7/9", "2/3"],
    "Now there are 12 × 1/3 = 4 red balls. After adding 6 red ones there are 10 red balls out of 18. P = 10/18 = 5/9. "
    "Trap: 1/2 is 6/12, adding the new red balls but not the total. Slot: Q84 of 2021 (a bag). "
    "Next: 3 red balls are removed instead of added, or the number of blue balls when P(blue) is given.",
    calc="10/18")
add(S, "A family has two children. The probability that at least one of them is a girl is:",
    ["3/4", "1/2", "1/4", "2/3"],
    "The four equal cases are BB, BG, GB, GG. Only BB has no girl, so P(at least one girl) = 1 − 1/4 = 3/4. "
    "Trap: 1/2 treats BG and GB as one case, and 2/3 counts only three cases as 'BB, BG, GG'. Slot: Q90 of 2021 (coins, the same idea). "
    "Next: both are girls (1/4), or a family with three children.",
    calc="3/4")
add(S, "Two students are chosen at random from a group of 5 boys and 3 girls. The probability that both are girls is:",
    ["3/28", "3/8", "9/64", "1/4"],
    "Ways to choose 2 students out of 8 = 8C2 = 28. Ways to choose 2 girls out of 3 = 3C2 = 3. P = 3/28. "
    "Trap: 9/64 is (3/8) × (3/8), which is the answer when the first student is put back. Slot: Q84 and Q85 of 2021 (picking from a group). "
    "Next: one boy and one girl (5 × 3 = 15, P = 15/28).",
    calc="3/28")
add(S, "A two-digit number is chosen at random. The probability that the sum of its digits is 9 is:",
    ["1/10", "1/9", "1/5", "1/90"],
    "There are 90 two-digit numbers. Sum of digits 9: 18, 27, 36, 45, 54, 63, 72, 81, 90: nine numbers. P = 9/90 = 1/10. "
    "Trap: 1/9 would be right if there were 81 numbers, but 10 to 99 is 90 numbers. Slot: Q81 of 2021 (a number from a list). "
    "Next: the number is a multiple of 11 (9 numbers, 1/10) or a perfect square (6 numbers).",
    calc="9/90")
add(S, "A coin and a die are thrown together. The probability of getting a head and an even number is:",
    ["1/4", "1/2", "1/6", "1/12"],
    "Total outcomes = 2 × 6 = 12. Favourable: H with 2, H with 4, H with 6 = 3 outcomes. P = 3/12 = 1/4. "
    "Or multiply the separate chances: 1/2 × 1/2 = 1/4. Trap: 1/2 is only the chance of one of the two things. "
    "Slot: Q90 and Q92 of 2021 (coins and dice). Next: a tail and a prime number (1/2 × 1/2 = 1/4) or two coins and a die.",
    calc="3/12")
add(S, "If x is any number chosen from 1, 2, 3 and y is selected from the numbers 1, 4, 9, then P(xy < 9) = ?",
    ["5/9", "2/3", "7/9", "1/3"],
    "There are 9 pairs. xy is below 9 for (1,1), (1,4), (2,1), (2,4), (3,1): 5 pairs. P = 5/9. "
    "This is the real 2021 Q85. Next: xy is even, or x + y is more than 8.",
    src="2021 Q85", calc="5/9")
add(S, "What is the geometric mean of 4 and 16?",
    ["8", "2", "4", "6"],
    "The G.M. of two numbers is the square root of their product: √(4 × 16) = √64 = 8. "
    "This is the real 2021 Q94. Trap: 10 is the plain mean (4 + 16) ÷ 2 = 10, which is not asked. Next: the G.M. of 3 numbers (2, 4, 8 gives 4), or the G.M. of 2 and 18.",
    src="2021 Q94", calc="8")
add(S, "The values 1, 2, 3 and 4 have frequencies 3, 4, 2 and 1. The mean of the data is:",
    ["2.1", "2.5", "2", "1.9"],
    "Mean = Σ(f × x) ÷ Σf. The numerator = 1 × 3 + 2 × 4 + 3 × 2 + 4 × 1 = 3 + 8 + 6 + 4 = 21. The total frequency = 10. Mean = 21 ÷ 10 = 2.1. "
    "Trap: 2.5 is the plain mean of 1, 2, 3, 4 and ignores the frequencies. Slot: Q95 and Q98 of 2021 (mean). "
    "Next: the mean of a grouped table by the mid-points of the classes.",
    calc="21/10")
add(S, "The marks of 30 students are 10, 20, 30 and 40 with 5, 9, 10 and 6 students respectively. The median mark is:",
    ["30", "25", "20", "35"],
    "The total is 30, which is even, so the median is the average of the 15th and 16th marks. The running totals are 5, 14, 24, 30: the 15th and the 16th "
    "both fall in the group of 30 marks. So the median is (30 + 30) ÷ 2 = 30. Trap: 25 is the plain middle of the list of values 10, 20, 30, 40. "
    "Slot: Q100 of 2021 (median). Next: the median when the 15th and 16th fall in two different groups, or a grouped median.",
    calc="30")
add(S, "The mean of 10 numbers is 18. It was later found that the number 25 was copied as 52. The correct mean is:",
    ["15.3", "18", "20.7", "14.5"],
    "The wrong total = 10 × 18 = 180. The copy added 52 instead of 25, so the correct total = 180 − 52 + 25 = 153. The correct mean = 153 ÷ 10 = 15.3. "
    "Trap: 20.7 does the correction in the wrong direction. Slot: Q95 and Q96 of 2021 (mean). "
    "Next: two numbers copied wrongly, or one number is left out of the list.",
    calc="153/10")
add(S, "The variance of the first 11 natural numbers is:",
    ["10", "11", "120", "14"],
    "For the first n natural numbers, variance = (n² − 1) ÷ 12. For n = 11: (121 − 1) ÷ 12 = 10. "
    "Trap: 120 forgets to divide by 12. Slot: Q97 and Q99 of 2021 (spread of data). "
    "Next: n = 9 (variance 80 ÷ 12 = 20/3), or the standard deviation √10.",
    calc="(121-1)/12")
add(S, "The lower quartile (Q1) of the data 21, 4, 17, 9, 12, 6 is:",
    ["6", "9", "4", "12"],
    "Sort the data first: 4, 6, 9, 12, 17, 21. There are 6 values, so the lower half is 4, 6, 9 and Q1 is its middle value, 6. "
    "The upper quartile Q3 is the middle of 12, 17, 21, which is 17. Trap: 9 is the 3rd value, the top of the lower half, not its middle. "
    "Slot: Q100 of 2021 and Q100 of 2018 (quartile). Next: Q3 or the inter-quartile range (17 − 6 = 11).",
    calc="6")
add(S, "The mode of the data 3, 7, 4, 7, 5, 7, 4, 6, 4, 7 is:",
    ["7", "4", "5", "6"],
    "Count each value: 3 once, 4 three times, 5 once, 6 once, 7 four times. The value that occurs most often is 7. "
    "Trap: 4 is the next most common, and 5 is the middle. Slot: Q98 of 2018 (the mode). "
    "Next: the mode of a table of frequencies, or a data set with two modes.",
    calc="7")

assert len(Q) == 50, len(Q)
