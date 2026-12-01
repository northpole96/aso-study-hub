# Maths Mock 04 (1 Dec 2026): third full Maths paper on the 2021 distribution (17 Arithmetic, 14 Algebra,
# 3 Mensuration, 16 Statistics and Probability). User: "same difficulty level of 2021 paper, follow the 2021
# distribution, not 2025, but ask different variations of the question commonly asked in the Indian competitive
# scene, not just change in numbers".
# Every question sits in a 2021 slot but is a different TYPE from the 2021 and the Mock 02/03 question of that slot
# (telescoping with roots, remainder-LCM, LCM of fractions, successive percent, loss-to-gain, half-yearly CI,
# men leaving, platform crossing, nested root, alligation, A.P. last-term, three in A.P., odds, two-card draw,
# replaced-man average, mode relation ...). Exact past questions (3): 2021 Q65, Q68, Q79.
# First option is right (the builder shuffles).

META = dict(
    paper="maths",
    title="ASO Maths Mock 04 (2021 pattern, new variations)",
    hub_title="Maths Mock 04 · 2021 pattern, new types",
    masthead="Maths M04",
    heading="Paper II (B) · Mathematics · Mock 04",
    tagline="50 questions in the <b>2021 paper's mix</b>:<br>17 arithmetic, 14 algebra, 3 mensuration, 16 statistics and probability.<br>New <b>question types</b>, not new numbers.",
    key="aso-maths-mock-2027-4",
    code="MA04",
    out="ASO-Maths-Mock-2027-4.html",
    minutes=45,
    seed=20261201,
    order="given",
    weights_note="Topic counts copy the 2021 paper (17 arithmetic, 14 algebra, 3 mensuration, 16 statistics and probability). The 2025 mix is not used here.",
    date="1 Dec 2026",
    draw="hand-made on the 2021 booklet order (2021 split 17/14/3/16), third set after Maths Mock 02 and 03, different question types",
    intro=[
        "This is the third full Maths paper on the 2021 plan, and the level is the 2021 level: Class 10 ideas, one or two steps, "
        "no tricks that need more than a minute. What changes is the type of question. Mocks 02 and 03 changed the numbers of "
        "each 2021 slot. Here every slot asks a different, commonly set question: a fraction series with square roots, a "
        "least number with a remainder, the LCM of fractions, a loss turned into a gain, half-yearly interest, men leaving a "
        "job, a train crossing a platform, an A.P. counted from the last term, two cards drawn without replacement, a replaced "
        "man in an average, the mode from the mean and median.",
        "Three questions are the real 2021 questions, word for word (Q65, Q68, Q79). The other 47 are new and do not repeat "
        "Mock 02 or 03. Every explanation names the 2021 slot it belongs to and the next type to expect. Press Copy answers "
        "at the end and paste the report into the chat for a redo set.",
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
add(A, "The value of 1 + 1/(1 + 1/(1 + 1/2)) is:",
    ["8/5", "5/3", "13/8", "3/5"],
    "Work from the inside out. 1 + 1/2 = 3/2. Then 1/(3/2) = 2/3, and 1 + 2/3 = 5/3. Then 1/(5/3) = 3/5, and 1 + 3/5 = 8/5. "
    "Trap: 5/3 stops one layer early, and 3/5 forgets the last 1 +. Slot: Q51 of 2021 (a sum of fractions, here a continued fraction). "
    "Next: 2 + 1/(2 + 1/(2 + 1/2)), or a product such as (1 − 1/2)(1 − 1/3)(1 − 1/4).",
    calc="8/5")
add(A, "What is the least number which leaves a remainder of 7 when divided by 8, 12 and 18?",
    ["79", "72", "85", "151"],
    "The L.C.M. of 8, 12 and 18 is 72. A number that leaves the same remainder 7 each time is 72k + 7. The least one is 72 + 7 = 79 "
    "(7 is smaller than each divisor, so this is allowed). Trap: 72 leaves remainder 0; 151 is the next number. "
    "Slot: Q52 of 2021 (smallest number divisible by two numbers). Next: greatest number that divides 60, 84 and 108 leaving the same remainder.",
    calc="72+7")
add(A, "What is the L.C.M. of 2/3, 4/9 and 5/6?",
    ["20/3", "10/9", "20/9", "40/3"],
    "L.C.M. of fractions = L.C.M. of the tops ÷ H.C.F. of the bottoms. Tops 2, 4, 5 have L.C.M. 20. Bottoms 3, 9, 6 have H.C.F. 3. "
    "So the answer is 20/3. Trap: 10/9 divides by the L.C.M. of the bottoms (18) instead of the H.C.F. Slot: Q53 of 2021 (H.C.F. of fractions). "
    "Next: the H.C.F. and L.C.M. of decimals, or the product of two numbers = H.C.F. × L.C.M.",
    calc="20/3")
add(A, "0.00081 ÷ 0.09 ÷ 0.3 = ?",
    ["0.03", "0.3", "0.003", "0.09"],
    "0.00081 ÷ 0.09 = 0.009 (move both points two places: 0.081 ÷ 9). Then 0.009 ÷ 0.3 = 0.03. "
    "Trap: 0.3 and 0.003 slip a decimal place. Slot: Q54 of 2021 (decimal product). Next: a mixed sum such as 0.6 × 0.6 + 0.8 × 0.8 or √0.0049.",
    calc="0.00081/0.09/0.3")
add(A, "(87 × 87 + 13 × 13 + 2 × 87 × 13) ÷ 50 = ?",
    ["200", "100", "20", "2"],
    "The top is a² + b² + 2ab = (a + b)² with a = 87 and b = 13. That is 100² = 10,000. Then 10,000 ÷ 50 = 200. "
    "Trap: 100 stops one step early. Slot: Q55 of 2021 (a long sum cut short by an identity). Next: (a − b)² with a minus sign, or a² − b² over (a − b).",
    calc="(87+13)**2/50")
add(A, "The value of 0.4666… (the digit 6 repeats for ever) as a fraction is:",
    ["7/15", "23/50", "46/99", "23/45"],
    "Let x = 0.4666… Then 10x = 4.666… and 100x = 46.666…. Subtract: 90x = 42, so x = 42/90 = 7/15. "
    "Shortcut: (all digits − the non-repeating digits) ÷ (9 for each repeating digit, 0 for each other digit) = (46 − 4)/90. "
    "Trap: 46/99 treats both digits as repeating. Slot: Q56 of 2021 (recurring decimals). Next: 0.1(bar 23) or 1.2(bar 3).",
    calc="7/15")
add(A, "The income of A is 25% more than the income of B. By what per cent is the income of B less than that of A?",
    ["20%", "25%", "15%", "30%"],
    "Let B = 100. Then A = 125. B is 25 less than A, so the fall is 25/125 × 100 = 20%. "
    "Trap: 25% repeats the rise as if it were the fall. Slot: Q57 of 2021 (numbers more than a third number). Next: A is 20% less than B, so B is what % more.",
    calc="20")
add(A, "A number is first increased by 20% and then decreased by 20%. The net change is:",
    ["4% decrease", "4% increase", "No change", "2% decrease"],
    "Take the number as 100. After +20% it is 120. After −20% of 120 (that is 24) it is 96. So the net change is a 4% decrease. "
    "Shortcut: for +x% then −x%, the change is always a fall of x²/100 per cent = 400/100 = 4. Slot: Q58 of 2021 (a percentage of a stock). "
    "Next: +20% then −10%, or a price rise followed by a cut in use.",
    calc="4")
add(A, "By selling an article for Rs. 540, a shopkeeper loses 10%. At what price should he sell it to gain 10%?",
    ["Rs. 660", "Rs. 594", "Rs. 600", "Rs. 649"],
    "Rs. 540 is 90% of the cost price, so the cost price is 540 ÷ 0.9 = Rs. 600. A 10% gain means 1.1 × 600 = Rs. 660. "
    "Trap: Rs. 594 takes 10% gain on 540, and Rs. 600 is just the cost price. Slot: Q59 of 2021 (profit and loss). "
    "Next: the same with a gain turned into a loss, or two articles sold at one gain and one loss.",
    calc="540/0.9*1.1")
add(A, "What is the compound interest on Rs. 10,000 for 1 year at 20% per annum, when the interest is added half-yearly?",
    ["Rs. 2,100", "Rs. 2,000", "Rs. 2,200", "Rs. 2,310"],
    "Half-yearly means the rate is halved (10%) and the periods are doubled (2). Amount = 10,000 × (1.1)² = Rs. 12,100. "
    "Interest = 12,100 − 10,000 = Rs. 2,100. Trap: Rs. 2,000 is simple interest; Rs. 2,200 would be 2 half-years of 10% on the first sum only. "
    "Slot: Q60 of 2021 (CI and SI). Next: quarterly interest, or the difference between half-yearly and yearly CI.",
    calc="10000*(1.1**2-1)")
add(A, "20 men can finish a piece of work in 15 days. After 6 days, 5 men leave. In how many more days will the remaining men finish the work?",
    ["12 days", "14 days", "15 days", "10 days"],
    "The whole work is 20 × 15 = 300 man-days. In 6 days, 20 × 6 = 120 man-days are done, so 180 are left. "
    "Now 15 men remain: 180 ÷ 15 = 12 more days. Trap: 15 days is the original time, and 10 days forgets that 5 men left. "
    "Slot: Q61 of 2021 (a worker leaves). Next: men added instead of leaving, or men and women together.",
    calc="(20*15-20*6)/15")
add(A, "A train 120 m long passes a pole in 6 seconds. How long will it take to cross a platform 280 m long?",
    ["20 seconds", "14 seconds", "24 seconds", "18 seconds"],
    "Speed = 120 ÷ 6 = 20 m/s. To cross the platform the train covers its own length plus the platform: 120 + 280 = 400 m. "
    "Time = 400 ÷ 20 = 20 seconds. Trap: 14 seconds forgets the train's own length. Slot: Q62 of 2021 (trains). "
    "Next: two trains crossing in opposite directions, or a man walking on the platform.",
    calc="(120+280)/(120/6)")
add(A, "The value of √(6 + √(6 + √(6 + …))) is:",
    ["3", "2", "4", "6"],
    "Call the whole thing x. Then x = √(6 + x), so x² = 6 + x, which is x² − x − 6 = 0, or (x − 3)(x + 2) = 0. x is positive, so x = 3. "
    "Quick check: √(6 + 3) = 3. Slot: Q63 of 2021 (square root). Next: √(12 + √(12 + …)) = 4, or √(20 + √(20 + …)) = 5.",
    calc="(1+(1+24)**.5)/2")
add(A, "In what ratio must rice at Rs. 40 per kg be mixed with rice at Rs. 55 per kg so that the mixture is worth Rs. 48 per kg?",
    ["7 : 8", "8 : 7", "1 : 1", "3 : 2"],
    "Alligation: the cheaper rice and the dearer rice are in the ratio (dearer − mean) : (mean − cheaper) = (55 − 48) : (48 − 40) = 7 : 8. "
    "Trap: 8 : 7 swaps the two. Check with 7 kg and 8 kg: cost 280 + 440 = 720 for 15 kg = Rs. 48 per kg. "
    "Slot: Q68-type ratio and mixture. Next: milk and water, or the mean price when the ratio is given.",
    nocalc=True)
add(A, "How many numbers from 1 to 300 are divisible by 4 or by 6?",
    ["100", "125", "75", "112"],
    "Multiples of 4: 300 ÷ 4 gives 75. Multiples of 6: 300 ÷ 6 gives 50. Multiples of both, that is of 12 (the L.C.M. of 4 and 6): 300 ÷ 12 gives 25. "
    "Divisible by 4 or 6: 75 + 50 − 25 = 100. Trap: 125 adds 75 and 50 and forgets the common multiples. "
    "Slot: Q82 of 2021 (counting multiples). Next: divisible by 4 but not by 6 (50), or by neither (200).",
    calc="300//4+300//6-300//12")
add(A, "A sum of money becomes 3 times itself in 12 years at simple interest. In how many years will it become 5 times itself?",
    ["24 years", "20 years", "30 years", "36 years"],
    "Becoming 3 times means the interest is 2 times the sum, earned in 12 years. So the interest is 1 time the sum in 6 years. "
    "To become 5 times, the interest must be 4 times the sum: 4 × 6 = 24 years. Trap: 20 years just scales 12 × 5/3. "
    "Slot: Q93-type number questions, with simple interest. Next: becomes 2 times in 8 years, in how many years 4 times.",
    calc="4*6")
add(A, "The present ages of A and B are in the ratio 5 : 3. After 6 years the ratio of their ages will be 7 : 5. What is the present age of A?",
    ["15 years", "25 years", "20 years", "30 years"],
    "Let the ages be 5x and 3x. Then (5x + 6)/(3x + 6) = 7/5. Cross-multiply: 25x + 30 = 21x + 42, so 4x = 12 and x = 3. "
    "A = 15 and B = 9. Check: after 6 years 21 and 15, and 21 : 15 = 7 : 5. Trap: 5x with the wrong x gives 25 or 30. "
    "Slot: a ratio word problem like Q57 and Q67. Next: the sum of the ages given, or ages a few years ago.",
    calc="15")

# ============================================================ ALGEBRA (14)
add(G, "If α and β are the roots of the equation x² − 5x + 6 = 0, then the value of α² + β² is:",
    ["13", "25", "11", "37"],
    "Sum α + β = 5 and product αβ = 6. Then α² + β² = (α + β)² − 2αβ = 25 − 12 = 13. Check: the roots are 2 and 3, and 4 + 9 = 13. "
    "Trap: 25 is the square of the sum alone. Slot: Q64 of 2021 (roots of a quadratic). Next: 1/α + 1/β = 5/6, or α − β.",
    calc="5**2-2*6")
add(G, "If for p ≠ 1, p^(5x+3) = 1 then x = ?",
    ["−3/5", "−2/5", "3/5", "2/5"],
    "A number other than 1 (and 0, −1) raised to a power gives 1 only if the power is 0. So 5x + 3 = 0 and x = −3/5.",
    src="2021 Q65", calc="-3/5")
add(G, "If (a + b) : (b + c) : (c + a) = 6 : 7 : 8 and a + b + c = 21, then the value of a is:",
    ["7", "5", "9", "6"],
    "Let the three sums be 6k, 7k and 8k. Adding them gives 2(a + b + c) = 21k, so 42 = 21k and k = 2. "
    "Then a + b = 12, b + c = 14, c + a = 16. a = (a + b + c) − (b + c) = 21 − 14 = 7. Check: b = 5, c = 9; 5 + 9 = 14 and 9 + 7 = 16. "
    "Slot: Q67 of 2021 (ratios and proportion). Next: ask b or c, or a + b + c unknown.",
    calc="21-14")
add(G, "The fourth proportional to 5, 8, 15 is:",
    ["24", "18", "21", "19"],
    "5 : 8 = 15 : x, so x = 8 × 15 ÷ 5 = 24.",
    src="2021 Q68", calc="8*15/5")
add(G, "If A = [[1, 2], [0, 3]] and B = [[2, 0], [1, 1]], then the product AB is:",
    ["[[4, 2], [3, 3]]", "[[2, 0], [0, 3]]", "[[2, 4], [1, 5]]", "[[4, 3], [2, 3]]"],
    "Row by column. First row of A with the columns of B: 1 × 2 + 2 × 1 = 4 and 1 × 0 + 2 × 1 = 2. Second row of A: 0 × 2 + 3 × 1 = 3 and 0 × 0 + 3 × 1 = 3. "
    "So AB = [[4, 2], [3, 3]]. Traps: [[2, 0], [0, 3]] multiplies place by place; [[2, 4], [1, 5]] is BA (the order matters); [[4, 3], [2, 3]] is the transpose. "
    "Slot: Q70 of 2021 (matrices). Next: AB against BA, or A² for a 2 × 2 matrix.",
    nocalc=True)
add(G, "For what value of x is the matrix [[2, 3], [x, 6]] singular (its determinant is zero)?",
    ["4", "2", "3", "6"],
    "Determinant = 2 × 6 − 3 × x = 12 − 3x. Put it equal to 0: x = 4. Trap: 2 comes from 12 ÷ 6. "
    "Slot: Q69 of 2021 (determinants). Next: the value of k for which two lines have no solution, found by the same cross-product.",
    calc="4")
add(G, "The sum of the digits of a two-digit number is 9. If the digits are interchanged, the number increases by 27. The number is:",
    ["36", "63", "27", "45"],
    "Let the number be 10a + b. Then a + b = 9. The new number is 10b + a, and (10b + a) − (10a + b) = 9(b − a) = 27, so b − a = 3. "
    "Adding: 2b = 12, so b = 6 and a = 3. The number is 36 (and 63 − 36 = 27). Trap: 63 is the interchanged number. "
    "Slot: Q71 of 2021 (a pair of linear equations), as a word problem. Next: a fraction that becomes 1/2 when 1 is added to both parts.",
    calc="36")
add(G, "For what positive value of k does the equation x² + kx + 9 = 0 have equal roots?",
    ["6", "3", "9", "12"],
    "Equal roots need the discriminant to be zero: k² − 4 × 1 × 9 = 0, so k² = 36 and k = ±6. The positive value is 6. "
    "Trap: 3 comes from dividing 9 by 3, and 12 from 4 × 3. Slot: Q72 of 2021 (discriminant). Next: the value of k for which kx² − 6x − 1 = 0 has real roots.",
    calc="6")
add(G, "The pair of equations 2x + 3y = 6 and 4x + 6y = 12 has:",
    ["Infinitely many solutions", "No solution", "Exactly one solution", "Exactly two solutions"],
    "Compare the ratios: 2/4 = 3/6 = 6/12 = 1/2. All three ratios are equal, so the two lines are the same line (coincident). "
    "Every point on the line is a solution: infinitely many. If the last ratio had been different the pair would have no solution. "
    "Slot: Q73 of 2021 (conditions on the ratios). Next: the same test with a letter k in one equation.",
    nocalc=True)
add(G, "If the 8th term of an A.P. is zero, then the ratio of its 38th term to its 18th term is:",
    ["3 : 1", "2 : 1", "1 : 3", "5 : 2"],
    "The 8th term is a + 7d = 0, so a = −7d. The 38th term is a + 37d = 30d. The 18th term is a + 17d = 10d. The ratio is 30d : 10d = 3 : 1. "
    "Trap: 1 : 3 turns the ratio upside down. Slot: Q74 of 2021 (terms of an A.P.). Next: the term that is zero when the 5th term is 3 times the 9th.",
    nocalc=True)
add(G, "What is the 20th term from the last term of the A.P. 3, 8, 13, …, 253?",
    ["158", "153", "163", "148"],
    "The A.P. has (253 − 3) ÷ 5 + 1 = 51 terms. Count from the last term with the common difference reversed: 253 − 19 × 5 = 253 − 95 = 158. "
    "Check: it is the 32nd term from the start, 3 + 31 × 5 = 158. Trap: 253 − 20 × 5 = 153 is the 21st from the last. "
    "Slot: Q75 of 2021 (a term of an A.P.). Next: the middle term, or the term that is 3 times another.",
    calc="253-19*5")
add(G, "Three numbers in A.P. have the sum 21 and the product 231. The largest of them is:",
    ["11", "13", "9", "15"],
    "Take the numbers as a − d, a, a + d. The sum is 3a = 21, so a = 7. The product is 7(49 − d²) = 231, so 49 − d² = 33 and d² = 16, d = 4. "
    "The numbers are 3, 7, 11. Trap: 9 and 15 use the wrong d. Slot: Q76 of 2021 (A.P. with conditions). Next: the sum of the squares of the three numbers.",
    calc="7+4")
add(G, "The sum of the first n odd natural numbers is 169. The value of n is:",
    ["13", "12", "14", "15"],
    "The sum of the first n odd numbers is n². So n² = 169 and n = 13. "
    "Check: 1 + 3 + 5 + … + 25 (13 terms) = 13 × (1 + 25)/2 = 169. Trap: 12 and 14 are the numbers next to it. "
    "Slot: Q77 of 2021 (sum of odd numbers). Next: the sum of the first n even numbers is n(n + 1).",
    calc="169**.5")
add(G, "Let A = {x : x is a prime number less than 12} and B = {x : x is an odd natural number less than 12}. How many elements are there in A ∩ B?",
    ["4", "5", "3", "6"],
    "A = {2, 3, 5, 7, 11} and B = {1, 3, 5, 7, 9, 11}. The common elements are 3, 5, 7 and 11, so n(A ∩ B) = 4. "
    "Trap: 5 counts the whole of A, but 2 is not odd. Slot: Q78 and Q83 of 2021 (sets). Next: n(A ∪ B) = 5 + 6 − 4 = 7.",
    calc="4")

# ============================================================ MENSURATION (3)
add(M, "A pole 15 m high casts a shadow 15√3 m long on the ground. The angle of elevation of the sun is:",
    ["30°", "60°", "45°", "15°"],
    "tan θ = height ÷ shadow = 15 ÷ 15√3 = 1/√3. So θ = 30°. Trap: 60° has tan 60° = √3, which would be the case if the shadow were 15/√3 m. "
    "Slot: Q86 of 2021 (heights and angle). Next: a ladder 10 m long leaning at 60°, or the angle when the shadow equals the height (45°).",
    calc="30")
add(M, "A wire in the shape of a circle of radius 21 cm is bent into the shape of a square. The side of the square is: (π = 22/7)",
    ["33 cm", "66 cm", "44 cm", "22 cm"],
    "The length of the wire is the circumference: 2πr = 2 × 22/7 × 21 = 132 cm. A square has 4 equal sides, so each is 132 ÷ 4 = 33 cm. "
    "Trap: 66 divides by 2, and 132 is the whole wire. Slot: Q87 of 2021 (circle and semicircle perimeter). Next: the wire is bent into a rectangle in the ratio 3 : 2.",
    calc="2*22/7*21/4")
add(M, "A solid metal sphere of radius 6 cm is melted and made into small spheres of radius 2 cm. How many small spheres are made?",
    ["27", "9", "12", "36"],
    "The volume stays the same. Number = (R/r)³ = (6/2)³ = 27. Trap: 9 uses the ratio of the surface areas, and 3 is just R/r. "
    "Slot: Q88 of 2021 (solid figures). Next: a cone melted into a cylinder, or a sphere recast into a wire of given length.",
    calc="(6/2)**3")

# ============================================================ STATISTICS & PROBABILITY (16)
add(S, "In a cricket match, a batsman hits a boundary 15 times out of 60 balls he plays. Find the probability that he didn't hit a boundary in next ball:",
    ["0.75", "0.15", "0.60", "0.18"],
    "P(boundary) = 15/60 = 0.25. P(no boundary) = 1 − 0.25 = 0.75.",
    src="2021 Q79", calc="0.75")
add(S, "What is the probability that a leap year has 53 Sundays or 53 Mondays?",
    ["3/7", "2/7", "4/7", "1/7"],
    "A leap year has 52 weeks and 2 extra days. The pair of extra days can be (Sun, Mon), (Mon, Tue), (Tue, Wed), (Wed, Thu), (Thu, Fri), "
    "(Fri, Sat) or (Sat, Sun): 7 equal pairs. A Sunday or Monday is in (Sat, Sun), (Sun, Mon) and (Mon, Tue): 3 pairs. Probability 3/7. "
    "Trap: 4/7 counts (Sun, Mon) twice. Slot: Q80 of 2021 (53 Sundays). Next: a leap year with 53 Fridays (2/7).",
    calc="3/7")
add(S, "A number is chosen at random from the numbers 1 to 40. The probability that it is a multiple of 3 or of 5 is:",
    ["19/40", "21/40", "13/40", "17/40"],
    "Multiples of 3: 13 (3 to 39). Multiples of 5: 8 (5 to 40). Multiples of both, that is of 15: 2 (15 and 30). "
    "Multiples of 3 or 5: 13 + 8 − 2 = 19. Probability 19/40. Trap: 21/40 forgets to subtract the common ones. "
    "Slot: Q81 of 2021 (a number from 1 to 25 is prime). Next: neither a multiple of 3 nor of 5 (21/40).",
    calc="19/40")
add(S, "A bag has 5 red and 3 blue balls. Two balls are drawn one after the other without replacement. The probability that both are red is:",
    ["5/14", "25/64", "5/28", "3/14"],
    "First ball red: 5/8. Now 4 red are left out of 7: 4/7. Both red = 5/8 × 4/7 = 20/56 = 5/14. "
    "Trap: 25/64 is the answer if the first ball is put back (with replacement). Slot: Q84 of 2021 (picking marbles). "
    "Next: one red and one blue (15/28), or the same with replacement.",
    calc="5/14")
add(S, "Two dice are thrown together. The probability that the sum of the two numbers is a prime number is:",
    ["5/12", "1/3", "7/18", "11/36"],
    "The sum can be 2, 3, 5, 7 or 11. Ways: sum 2 has 1, sum 3 has 2, sum 5 has 4, sum 7 has 6, sum 11 has 2. Total 15 out of 36. "
    "15/36 = 5/12. Trap: leaving out the sum 2 gives 14/36 = 7/18, and 11/36 is a plain guess. "
    "Slot: Q85 of 2021 (pairs of numbers). Next: the product is 12 (1/9), or the two numbers are equal (1/6).",
    calc="15/36")
add(S, "A letter is chosen at random from the word MISSISSIPPI. The probability that it is the letter P is:",
    ["2/11", "1/11", "4/11", "3/11"],
    "MISSISSIPPI has 11 letters: M once, I four times, S four times and P twice. P(P) = 2/11. "
    "Trap: 1/11 counts one P only; 4/11 is the answer for I or S. Slot: Q89 of 2021 (a letter from a word). Next: P(S or P) = 6/11.",
    calc="2/11")
add(S, "When three coins are tossed together, the probability of getting all heads or all tails is:",
    ["1/4", "1/8", "3/4", "1/2"],
    "There are 8 equally likely outcomes. All heads (HHH) and all tails (TTT) are 2 of them: 2/8 = 1/4. "
    "Trap: 1/8 counts only one of the two. Slot: Q90 of 2021 (tossing coins). Next: at most one head (1/2), or two coins with at least one tail (3/4).",
    calc="2/8")
add(S, "If P(A) = 1/2, P(B) = 1/3 and P(A and B) = 1/6, then P(A or B) is:",
    ["2/3", "5/6", "1/6", "1/2"],
    "P(A or B) = P(A) + P(B) − P(A and B) = 1/2 + 1/3 − 1/6 = 3/6 + 2/6 − 1/6 = 4/6 = 2/3. "
    "Trap: 5/6 adds the two and forgets to take away the overlap. (A and B are also independent here, since 1/2 × 1/3 = 1/6.) "
    "Slot: Q91 of 2021 (two events). Next: P(neither) = 1 − 2/3 = 1/3.",
    calc="1/2+1/3-1/6")
add(S, "A card is drawn at random from a well-shuffled pack of 52 cards. The probability that it is neither a heart nor a king is:",
    ["9/13", "10/13", "4/13", "3/4"],
    "Hearts: 13. Kings: 4. The king of hearts is in both, so hearts or kings = 13 + 4 − 1 = 16. Neither = 52 − 16 = 36, and 36/52 = 9/13. "
    "Trap: 10/13 = 40/52 takes away only 12 cards; 3/4 is the chance of a non-heart alone. "
    "Slot: Q92 of 2021 (a die thrown once). Next: a red card or a queen (28/52 = 7/13).",
    calc="36/52")
add(S, "The marks of a student in three papers carry weights 2, 3 and 5. He scores 70, 80 and 60 in them. His weighted mean mark is:",
    ["68", "70", "66", "72"],
    "Weighted mean = (2 × 70 + 3 × 80 + 5 × 60) ÷ (2 + 3 + 5) = (140 + 240 + 300) ÷ 10 = 68. "
    "Trap: 70 is the plain average of 70, 80 and 60 (that is 70). Slot: Q94 of 2021 (a mean of two numbers). Next: the weights as the number of students in each section.",
    calc="(2*70+3*80+5*60)/10")
add(S, "The average age of 8 men is increased by 2 years when one of them, aged 20 years, is replaced by a new man. The age of the new man is:",
    ["36 years", "28 years", "40 years", "32 years"],
    "The total age of the 8 men goes up by 8 × 2 = 16 years. The new man is 16 years older than the man he replaces: 20 + 16 = 36 years. "
    "Trap: 22 would be a rise of 2 for one man only. Slot: Q95 of 2021 (average of groups). Next: a man replaced and the average falls, or one man joins the group.",
    calc="20+8*2")
add(S, "The average of 11 results is 50. The average of the first six results is 49 and that of the last six is 52. The sixth result is:",
    ["56", "52", "60", "54"],
    "The sixth result is counted in both groups. Total of the first six: 6 × 49 = 294. Total of the last six: 6 × 52 = 312. Together 606. "
    "The 11 results total 11 × 50 = 550, so the sixth result = 606 − 550 = 56. Trap: the other options come from forgetting that the sixth is counted twice. "
    "Slot: Q96 of 2021 (averages of overlapping groups). Next: the average of 9 results with a 5-and-5 split.",
    calc="6*49+6*52-11*50")
add(S, "The mean of 15 numbers is 20. If every number is multiplied by 3 and then 4 is added to each, the mean of the new numbers is:",
    ["64", "60", "24", "80"],
    "When every number is multiplied by 3, the mean is also multiplied by 3: 60. When 4 is added to every number, the mean goes up by 4: 64. "
    "Trap: 60 forgets the 4; 24 adds 4 to the old mean only. Slot: Q97 and Q99 of 2021 (properties of the mean). Next: the same change on the median or on the sum of deviations.",
    calc="20*3+4")
add(S, "The mean of the first n natural numbers is 8. The value of n is:",
    ["15", "16", "14", "17"],
    "The mean of 1, 2, …, n is (n + 1)/2. So (n + 1)/2 = 8, n + 1 = 16 and n = 15. "
    "Trap: 16 takes the mean as n/2. Slot: Q98 of 2021 (mean of the first multiples). Next: the mean of the first n even numbers is n + 1.",
    calc="2*8-1")
add(S, "For a moderately skewed data set, the mean is 20 and the median is 18. The mode is about:",
    ["14", "16", "22", "12"],
    "The empirical relation is Mode = 3 × Median − 2 × Mean = 54 − 40 = 14. "
    "Trap: 22 reverses the signs: 3 × mean − 2 × median = 24. Slot: Q99 and Q100 of 2021 (mean, median). Next: the mean found from the mode and the median.",
    calc="3*18-2*20")
add(S, "Class intervals 0–10, 10–20, 20–30, 30–40 have frequencies 5, 8, 5 and 2. The mean of the grouped data is:",
    ["17", "20", "18", "15"],
    "Take the middle value of each class: 5, 15, 25, 35. Multiply by the frequency: 25, 120, 125, 70, which add to 340. The total frequency is 20. "
    "Mean = 340 ÷ 20 = 17. Trap: 20 is the plain middle of the whole range. Slot: Q100 of 2021 (grouped data). Next: the median of the same data (the class 10–20, median 16.25).",
    calc="340/20")
