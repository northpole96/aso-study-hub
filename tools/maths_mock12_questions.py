# Maths Mock 12 (6 Dec 2026): full-syllabus Maths paper, 50 questions, 45 min.
# User: "50 question math mock, same type as the pyq questions of 3 years, no direct questions, similar level or a bit
# higher, and the variations that get commonly asked in similar difficulty exams".
# Plan drawn with draw.py maths --n 50 --yw 2018=0.5,2021=1,2025=1 --seed 612026 (25 / 11 / 4 / 10).
# No exact past repeats (the drawn 2025 Q64 and Q80 repeats were swapped for new angles of the same family, on the user's word).
# First option is the right one; the builder shuffles.

META = dict(
    paper="maths",
    title="ASO Maths Mock 12 (50 marks)",
    hub_title="Maths Mock 12 · 50 marks, new variations",
    masthead="Maths M12",
    heading="Paper II (B) · Mathematics · Mock 12",
    tagline="50 questions, 50 marks, drawn from the <b>2018, 2021 and 2025</b> papers.<br>No past question word for word:<br>every one is the <b>next variation</b> of a past type.",
    key="aso-maths-mock-2027-12",
    code="MA12",
    out="ASO-Maths-Mock-2027-12.html",
    minutes=45,
    seed=20261206,
    order="given",
    weights_note="2021 and 2025 at full weight, 2018 at half; 25 arithmetic, 11 algebra, 4 mensuration, 10 statistics and probability.",
    date="6 Dec 2026",
    draw="python3 scripts/draw.py maths --n 50 --yw 2018=0.5,2021=1,2025=1 --seed 612026",
    intro=[
        "This paper follows the same blocks as the real booklet: arithmetic first, then algebra, mensuration and statistics with probability. "
        "The counts come from a draw on the 2018, 2021 and 2025 papers (25, 11, 4 and 10). Each question is worth one mark and a wrong answer costs a quarter mark.",
        "No question is a past question word for word. Each one is the next variation of a past type: a different unknown, an extra condition, "
        "or the version that other exams ask most often. Level is the same as the real paper or a little higher. Give each question about 50 seconds, "
        "mark the hard ones and come back. Press Copy answers at the end to get a report you can paste into the chat.",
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
add(A, "The value of (3.6 × 0.48 × 2.50) ÷ (0.12 × 0.09 × 0.5) is:",
    ["800", "80", "8,000", "0.8"],
    "Top: 3.6 × 0.48 × 2.5 = 4.32. Bottom: 0.12 × 0.09 × 0.5 = 0.0054. Divide: 4.32 ÷ 0.0054 = 4,320 ÷ 5.4 = 800. "
    "Check by whole numbers: 36 × 48 × 25 = 43,200 with 4 decimal places, and 12 × 9 × 5 = 540 with 5 decimal places, so the value is 43,200 ÷ 540 × 10 = 800. Trap: a slipped decimal point (80 or 8,000). "
    "Family: decimals (2018 Q54, 2021 Q54). Next: roots and powers of decimals.",
    calc="3.6*0.48*2.5/(0.12*0.09*0.5)")
add(A, "In 12 hours, the number of times the minute hand and the hour hand of a clock coincide (are together) is:",
    ["11", "12", "10", "22"],
    "In every hour the minute hand gains one lap on the hour hand, but the first meeting after 12:00 is a little past 1:05. In 12 hours the minute hand gains 11 laps, so the hands coincide 11 times (the 12th meeting is the 12:00 that starts the next round). "
    "In 24 hours it is 22 times. Trap: 12 counts both the start and the end. Family: clocks (2025 Q55, Q69). Next: the hands are opposite (also 11 times in 12 hours).",
    calc="11")
add(A, "The speeds of two cars are in the ratio 5 : 7. The first car covers 300 km in 6 hours. The time the second car takes to cover 350 km is:",
    ["5 hours", "6 hours", "7 hours", "4 hours"],
    "First car: 300 ÷ 6 = 50 km/h. The second is 7/5 of that: 50 × 7/5 = 70 km/h. Time for 350 km = 350 ÷ 70 = 5 hours. "
    "Trap: 7 hours uses the speed ratio on the time (time goes the other way). Family: speed and time (2018 Q62, 2021 Q62, 2025 Q54, Q64). Next: a train passing a pole at the same speeds.",
    calc="350/70")
add(A, "A boat takes 3 hours to go 30 km upstream and 2 hours to go the same 30 km downstream. The speed of the stream is:",
    ["2.5 km/h", "5 km/h", "12.5 km/h", "7.5 km/h"],
    "Upstream speed = 30 ÷ 3 = 10 km/h. Downstream speed = 30 ÷ 2 = 15 km/h. Stream = ½ × (15 − 10) = 2.5 km/h (and the boat in still water = ½ × (15 + 10) = 12.5 km/h). "
    "Trap: 12.5 is the boat's own speed; 5 forgets the ½. Family: boats and streams (2015 Q66). Next: the boat's speed from the same data.",
    calc="(30/2-30/3)/2")
add(A, "The value of √(11 + 6√2) is:",
    ["3 + √2", "2 + 3√2", "6 + √2", "√11 + √6"],
    "Try to write 11 + 6√2 as (a + b)² = a² + b² + 2ab. We need a² + b² = 11 and 2ab = 6√2. Take a = 3 and b = √2: 9 + 2 = 11 and 2 × 3 × √2 = 6√2 ✓. So the root is 3 + √2. "
    "Check: (3 + √2)² = 9 + 6√2 + 2 = 11 + 6√2 ✓. Trap: √11 + √6 does not square back to the number. Family: surds (2025 Q76, Q80, Q86, Q93). Next: √(7 − 4√3) = 2 − √3.",
    nocalc=True)
add(A, "An inlet pipe can fill a tank in 8 hours and an outlet pipe can empty it in 12 hours. The tank is half full. If both pipes are opened together, the tank will be full in:",
    ["12 hours", "24 hours", "6 hours", "8 hours"],
    "Net rate = 1/8 − 1/12 = 3/24 − 2/24 = 1/24 of the tank an hour. Only half the tank remains to be filled: ½ ÷ 1/24 = 12 hours. "
    "Trap: 24 hours is the time for a whole tank. Family: pipes and cisterns (2025 Q74, Q91, Q97). Next: the tank is a quarter full.",
    calc="0.5/(1/8-1/12)")
add(A, "The value of 0.333… + 0.777… (the digits 3 and 7 repeat for ever) is:",
    ["10/9", "1", "11/9", "9/10"],
    "0.333… = 3/9 = 1/3 and 0.777… = 7/9. Sum = 3/9 + 7/9 = 10/9. A pure recurring digit over 9 is the whole trick. "
    "Trap: 1 comes from 0.333… + 0.666…. Family: recurring decimals (2018 Q56, 2021 Q56). Next: two repeating digits over 99, such as 0.3636….",
    calc="10/9")
add(A, "A tank is 1/3 full. After 25 litres are added it becomes 3/4 full. The capacity of the tank is:",
    ["60 litres", "75 litres", "100 litres", "45 litres"],
    "The 25 litres fill the gap from 1/3 to 3/4. 3/4 − 1/3 = 9/12 − 4/12 = 5/12 of the tank. So 5/12 of the capacity = 25 litres and capacity = 25 × 12/5 = 60 litres. "
    "Trap: 75 litres is 3 × 25 (it takes 3/4 as 25 litres). Family: fraction word problems (2025 Q51, Q87). Next: pages left to read.",
    calc="25*12/5")
add(A, "1/3 + 1/15 + 1/35 + 1/63 = ?",
    ["4/9", "8/9", "1/9", "2/9"],
    "The denominators are 1 × 3, 3 × 5, 5 × 7, 7 × 9. Each term 1/(a(a + 2)) = ½(1/a − 1/(a + 2)). The sum is ½ × (1 − 1/9) = ½ × 8/9 = 4/9. "
    "Trap: 8/9 forgets the ½. Family: telescoping series (2018 Q51, 2021 Q51). Next: the same series with the denominators not shown as products.",
    calc="4/9")
add(A, "(587² − 413²) ÷ 174 = ?",
    ["1000", "100", "174", "10000"],
    "Use a² − b² = (a + b)(a − b). 587 + 413 = 1,000 and 587 − 413 = 174. So the value is 1,000 × 174 ÷ 174 = 1,000. "
    "Trap: squaring the numbers wastes minutes. Family: simplification with identities (2015 Q55, 2018 Q55, 2021 Q55). Next: (a² − b²) ÷ (a + b) = a − b.",
    calc="1000")
add(A, "A bag contains 30 coins, some of Re 1 and the rest of 50 paise. Their total value is Rs. 22. The number of 50-paise coins is:",
    ["16", "14", "8", "20"],
    "If all 30 were Re 1 coins the value would be Rs. 30. The shortfall of Rs. 8 comes from 50-paise coins, each Rs. 0.50 less than a rupee coin. So 8 ÷ 0.5 = 16 coins of 50 paise (and 14 of Re 1). "
    "Check: 14 + 16 × 0.5 = 22 ✓. Trap: 14 is the number of rupee coins. Family: heads and legs, the same two-type idea (2025 Q75). Next: three kinds of coin.",
    calc="(30-22)/0.5")
add(A, "Which of the following is an irrational number?",
    ["(√2 + √3)²", "(2 + √3)(2 − √3)", "√3 × √12", "√(9/16)"],
    "(√2 + √3)² = 2 + 3 + 2√6 = 5 + 2√6, which is irrational because √6 is not a perfect square root. (2 + √3)(2 − √3) = 4 − 3 = 1. √3 × √12 = √36 = 6. √(9/16) = 3/4. "
    "The other three are rational. Trap: every option has a root sign, but only one root survives. Family: real numbers (2015 Q52, Q53, Q57). Next: 5 − √3 is irrational.",
    nocalc=True)
add(A, "The HCF of 2³ × 3² × 5 and 2² × 3³ × 7 is:",
    ["36", "72", "108", "12"],
    "HCF takes each common prime with its smaller power. 2: smaller power is 2² . 3: smaller power is 3². 5 and 7 are not common. HCF = 2² × 3² = 4 × 9 = 36. "
    "(The LCM takes the larger powers: 2³ × 3³ × 5 × 7.) Trap: 72 and 108 take the larger power of 2 or 3. Family: HCF and LCM (2021 Q53, 2025 Q61, Q79, Q84). Next: the LCM of the same two numbers (7,560).",
    calc="2**2*3**2")
add(A, "The value of (0.04)^(−3/2) is:",
    ["125", "0.008", "8", "25"],
    "0.04 = (0.2)², so (0.04)^(−3/2) = (0.2)^(2 × −3/2) = (0.2)^(−3) = (1/0.2)³ = 5³ = 125. "
    "Trap: 0.008 is (0.2)³ (a missed negative sign). Family: indices and decimals (2018 Q54, 2021 Q54). Next: (0.0016)^(−1/4): since 0.0016 = (0.2)⁴, the answer is 5.",
    calc="0.04**(-1.5)")
add(A, "Two persons start from A and B, 120 km apart, at the same time and walk towards each other at 20 km/h and 30 km/h. They meet at a distance from A of:",
    ["48 km", "72 km", "60 km", "50 km"],
    "They close the gap at 20 + 30 = 50 km/h, so they meet after 120 ÷ 50 = 2.4 hours. The first person walks 20 × 2.4 = 48 km from A. "
    "Check: the other walks 30 × 2.4 = 72 km, and 48 + 72 = 120 ✓. Trap: 72 km is the distance from B. Family: speed and time, relative speed (2025 Q54, Q64). Next: they walk in the same direction.",
    calc="20*120/50")
add(A, "A sum amounts to Rs. 1,260 in 2 years and to Rs. 1,350 in 3 years at simple interest. The sum is:",
    ["Rs. 1,080", "Rs. 1,000", "Rs. 1,170", "Rs. 900"],
    "The third year added 1,350 − 1,260 = Rs. 90, so simple interest is Rs. 90 every year. In 2 years the interest is Rs. 180, so the sum = 1,260 − 180 = Rs. 1,080. "
    "The rate is 90 ÷ 1,080 = 8⅓ % a year. Trap: Rs. 1,170 subtracts only one year of interest. Family: simple interest (2018 Q60, 2021 Q60, 2025 Q78, Q90). Next: the same with compound interest.",
    calc="1260-180")
add(A, "The population of a town is 50,000. It increases by 20% in the first year and then decreases by 10% in the second year. The population at the end of two years is:",
    ["54,000", "55,000", "56,000", "52,000"],
    "After the first year: 50,000 × 120/100 = 60,000. After the second year: 60,000 × 90/100 = 54,000. "
    "Trap: 20 − 10 = +10% gives 55,000, but the 10% falls on the larger base. Family: percentage (2025 Q58, Q66, Q94, Q96). Next: the population before the change, given the final one.",
    calc="50000*1.2*0.9")
add(A, "A zoo has rabbits and pigeons. Together they have 35 heads and 94 legs. The number of rabbits is:",
    ["12", "23", "10", "15"],
    "If all 35 were pigeons there would be 70 legs. The extra 94 − 70 = 24 legs come from rabbits, each adding 2 legs more. Rabbits = 24 ÷ 2 = 12 (pigeons 23). "
    "Check: 12 × 4 + 23 × 2 = 48 + 46 = 94 ✓. Trap: 23 is the number of pigeons. Family: heads and legs (2025 Q75). Next: the legs exceed twice the heads by n.",
    calc="(94-70)/2")
add(A, "The sum of the ages of five children born at intervals of 3 years each is 50 years. The age of the eldest child is:",
    ["16 years", "4 years", "14 years", "18 years"],
    "Let the youngest be a. The ages are a, a + 3, a + 6, a + 9, a + 12. Sum = 5a + 30 = 50, so a = 4 and the eldest is 4 + 12 = 16. "
    "Check: 4 + 7 + 10 + 13 + 16 = 50 ✓. Trap: 4 is the youngest. Family: ages (2025 Q52, Q85). Next: the age of the middle child.",
    calc="4+12")
add(A, "The least number which must be added to 1,000 to make it a perfect square is:",
    ["24", "25", "23", "31"],
    "31² = 961 and 32² = 1,024. 1,000 lies between them, so the next perfect square is 1,024. 1,024 − 1,000 = 24. "
    "Trap: 31 is the root of the square below. Family: number system (2025 Q56, Q70, Q71, Q100). Next: the least number to subtract from 1,000 to get a perfect square (39).",
    calc="32**2-1000")
add(A, "A and B can do a piece of work in 12 days, B and C in 15 days, C and A in 20 days. A, B and C together can finish it in:",
    ["10 days", "9 days", "8 days", "12 days"],
    "Add the three daily rates: 2 × (A + B + C) = 1/12 + 1/15 + 1/20 = 5/60 + 4/60 + 3/60 = 12/60 = 1/5. So A + B + C = 1/10 a day and they finish in 10 days. "
    "Trap: 12/60 is the sum of two of each, so it must be halved. Family: time and work (2025 Q53, Q73, Q77, Q83). Next: A alone (1/10 − 1/15 = 1/30).",
    calc="1/((1/12+1/15+1/20)/2)")
add(A, "By selling 36 metres of cloth, a trader gains the selling price of 6 metres. His gain percent is:",
    ["20%", "16⅔%", "25%", "6%"],
    "Let the selling price be Re 1 a metre. Selling 36 metres brings Rs. 36. The gain is the selling price of 6 metres = Rs. 6. So the cost = 36 − 6 = Rs. 30. "
    "Gain % = 6 ÷ 30 × 100 = 20%. "
    "Trap: 16⅔% divides the gain by the selling price (6 ÷ 36). Family: profit and loss (2018 Q59, 2021 Q59, 2025 Q72, Q89). Next: the gain is the selling price of 5 articles out of 20.",
    nocalc=True)
add(A, "A pipe is 3 times as fast as another pipe. Together they can fill a tank in 36 minutes. The slower pipe alone will fill the tank in:",
    ["144 minutes", "108 minutes", "48 minutes", "72 minutes"],
    "Let the slow pipe fill 1 part a minute; the fast one fills 3. Together 4 parts a minute fill the tank in 36 minutes, so the tank holds 144 parts. "
    "The slow pipe alone: 144 ÷ 1 = 144 minutes (the fast one: 48 minutes). Trap: 48 is the faster pipe's time. "
    "Family: pipes and cisterns (2025 Q74, Q91, Q97). Next: the faster pipe's time given the slower's.",
    calc="36*4")
add(A, "The smallest number by which 1,800 must be multiplied so that the product is a perfect cube is:",
    ["15", "30", "45", "60"],
    "Prime factors: 1,800 = 2³ × 3² × 5². In a cube every prime must appear 3, 6, 9… times. 2 appears 3 times (fine). 3 appears twice, so one more 3 is needed. 5 appears twice, so one more 5 is needed. "
    "Multiply by 3 × 5 = 15. Check: 1,800 × 15 = 27,000 = 30³ ✓. Trap: 30 or 60 bring in 2 again. Family: number system (2025 Q56, Q70, Q71, Q100). Next: the smallest number to divide by to get a perfect square.",
    calc="15")
add(A, "A mother is 30 years older than her daughter. After 5 years the mother will be 4 times as old as the daughter. The present age of the daughter is:",
    ["5 years", "10 years", "6 years", "8 years"],
    "Let the daughter be d, the mother d + 30. After 5 years: d + 35 = 4(d + 5) = 4d + 20. So 3d = 15 and d = 5. The mother is 35. "
    "Check: after 5 years 40 and 10, and 40 = 4 × 10 ✓. Trap: 10 is the daughter's age after 5 years. Family: ages (2025 Q52, Q85). Next: the ages 5 years ago.",
    calc="5")
# ============================================================ ALGEBRA (11)
add(G, "The polynomial p(x) = x² + (a + 1)x + b has zeroes 2 and −3. Then the value of a + b is:",
    ["−6", "6", "−5", "0"],
    "p(x) = (x − 2)(x + 3) = x² + x − 6. Compare with x² + (a + 1)x + b: a + 1 = 1 gives a = 0 and b = −6. So a + b = −6. "
    "Check with the rules: sum of zeroes = −1 = −(a + 1) ✓, product = −6 = b ✓. Trap: 6 loses the sign of b. "
    "Family: polynomials and zeroes (2015 Q71-73). Next: the zeroes of a polynomial given its factors.",
    calc="0-6")
add(G, "If the sum of the zeroes of the polynomial kx² + 2x + 3k is equal to their product, then k is:",
    ["−2/3", "2/3", "3/2", "−3/2"],
    "For kx² + 2x + 3k: sum of zeroes = −2/k and product = 3k/k = 3. Put them equal: −2/k = 3, so k = −2/3. "
    "Check: for k = −2/3 the sum is −2 ÷ (−2/3) = 3 and the product is 3 ✓. Trap: 2/3 loses the minus sign of −b/a. "
    "Family: polynomials, sum and product (2015 Q71-73, 2018 Q64, 2021 Q64). Next: the sum equal to twice the product.",
    calc="-2/3")
add(G, "If 2[3, x; y, 1] + [1, 0; −3, 2] = [7, 8; 3, 4], then the value of x² + y² is:",
    ["25", "7", "13", "5"],
    "Multiply the first matrix by 2: [6, 2x; 2y, 2]. Add: [7, 2x; 2y − 3, 4]. Equal entries: 2x = 8, so x = 4. 2y − 3 = 3, so y = 3. x² + y² = 16 + 9 = 25. "
    "Trap: 7 is x + y. Family: matrices (2018 Q69, 2021 Q69). Next: a matrix X with 2X + N = M.",
    calc="4**2+3**2")
add(G, "A and B are 2 × 2 matrices with |A| = 3 and |B| = −4. The value of |3AB| is:",
    ["−108", "−12", "−36", "108"],
    "For matrices of the same order, |AB| = |A| × |B| = 3 × (−4) = −12. For a 2 × 2 matrix, multiplying by 3 multiplies each row by 3, so the determinant is multiplied by 3² = 9. |3AB| = 9 × (−12) = −108. "
    "Trap: −36 multiplies by 3 only once. Family: determinants (2018 Q70, 2021 Q70). Next: |A⁻¹| = 1/3.",
    calc="9*3*(-4)")
add(G, "Three numbers are inserted between 4 and 20 so that the five numbers are in A.P. The sum of the three inserted numbers is:",
    ["36", "24", "48", "12"],
    "The first term is 4 and the fifth term is 20, so 4d = 16 and d = 4. The numbers are 4, 8, 12, 16, 20. The inserted ones are 8, 12 and 16, and their sum is 36. "
    "Shortcut: the three numbers have the middle term 12 (the average of 4 and 20), so the sum is 3 × 12 = 36. Trap: 48 is 4 × 12, using four inserted numbers by mistake. "
    "Family: A.P. sum and terms (2018 Q77, 2021 Q75-77). Next: insert four numbers between 4 and 24.",
    calc="8+12+16")
add(G, "A matrix has 12 elements. The number of possible orders it can have is:",
    ["6", "4", "12", "3"],
    "An order m × n needs m × n = 12. Pairs: 1 × 12, 12 × 1, 2 × 6, 6 × 2, 3 × 4, 4 × 3. That is 6 orders. "
    "Trap: 3 or 4 count only the pairs with m less than n (m × n and n × m are different orders). Family: matrices (2018 Q69, 2021 Q69). Next: the order of a product AB.",
    calc="6")
add(G, "x varies directly as y. When x = 15, y = 6. The value of y when x = 25 is:",
    ["10", "3.6", "12", "15"],
    "Direct variation means x/y is constant. 15/6 = 25/y, so y = 25 × 6 ÷ 15 = 10. "
    "Check: 15/6 = 2.5 and 25/10 = 2.5 ✓. Trap: 3.6 comes from treating it as inverse variation (15 × 6 ÷ 25). "
    "Family: ratio and proportion (2018 Q67, 2021 Q67). Next: the same with inverse variation.",
    calc="25*6/15")
add(G, "The number of two-digit numbers which are divisible by 3 is:",
    ["30", "29", "33", "31"],
    "The two-digit multiples of 3 are 12, 15, …, 99, an A.P. with a = 12, d = 3, last term 99. n = (99 − 12) ÷ 3 + 1 = 29 + 1 = 30. "
    "Trap: 29 forgets the +1 (the fence-post error) and 33 counts 3, 6, 9 as well. Family: A.P. terms (2018 Q74, Q76, 2021 Q74). Next: two-digit numbers divisible by 4 (22).",
    calc="(99-12)/3+1")
add(G, "The 5th term of an A.P. is 12 and its 12th term is 5. Its 17th term is:",
    ["0", "−1", "1", "−5"],
    "From the 5th to the 12th term there are 7 steps and the term falls by 7, so d = −1. The 17th term is 5 steps after the 12th: 5 + 5 × (−1) = 0. "
    "Check: a = 12 + 4 = 16 and 16 + 16 × (−1) = 0 ✓. (If the p-th term is q and the q-th term is p, the (p + q)-th term is 0.) Trap: 1 uses 6 steps. "
    "Family: A.P. terms (2018 Q74, Q76, 2021 Q74). Next: which term is zero.",
    calc="0")
add(G, "If A = {x : x is a multiple of 4 and x < 30}, then the number of subsets of A is:",
    ["128", "64", "256", "127"],
    "Multiples of 4 below 30: 4, 8, 12, 16, 20, 24, 28, which is 7 elements. A set of n elements has 2ⁿ subsets, so 2⁷ = 128. "
    "Trap: 127 is the number of proper subsets and 256 counts 0 as a multiple. Family: sets and power set (2018 Q78, Q83, 2021 Q78, Q83). Next: the number of proper subsets.",
    calc="2**7")
add(G, "The values of k for which the equation x² + 2(k + 2)x + 9k = 0 has equal roots are:",
    ["1 and 4", "−1 and −4", "2 and 3", "1 and −4"],
    "Equal roots need the discriminant b² − 4ac = 0. Here b = 2(k + 2), a = 1, c = 9k. So 4(k + 2)² − 36k = 0, which gives (k + 2)² = 9k. "
    "k² + 4k + 4 = 9k, so k² − 5k + 4 = 0 and (k − 1)(k − 4) = 0: k = 1 or 4. Check k = 1: x² + 6x + 9 = (x + 3)² ✓. "
    "Trap: dropping the 2 in b = 2(k + 2). Family: discriminant (2018 Q72, 2021 Q72). Next: the nature of the roots for a given k.",
    nocalc=True)

# ============================================================ MENSURATION (4)

# ============================================================ MENSURATION (4)
add(M, "A solid metal cone of height 18 cm is melted and recast into a solid cylinder of the same radius as the base of the cone. The height of the cylinder is:",
    ["6 cm", "9 cm", "18 cm", "54 cm"],
    "Volume of cone = ⅓πr²h = ⅓πr² × 18 = 6πr². Volume of cylinder = πr²H. Melting keeps the volume: πr²H = 6πr², so H = 6 cm. "
    "Trap: 54 multiplies by 3 instead of dividing. Family: cone and cylinder (2015 Q87, Q88, 2021 Q88). Next: the same with a sphere melted into a cone.",
    calc="18/3")
add(M, "The edge of a cube is increased by 50%. The surface area of the cube increases by:",
    ["125%", "50%", "100%", "225%"],
    "Let the edge be 10. Surface area = 6 × 100 = 600. New edge 15, surface area 6 × 225 = 1,350. Increase = 750 ÷ 600 = 125%. "
    "Short way: areas go with the square: 1.5² = 2.25, an increase of 125%. Trap: 225% is the new area as a percentage of the old, not the increase. "
    "Family: solids (2015 Q86, Q89, Q91, Q92). Next: the volume goes up by 237.5% (1.5³ = 3.375).",
    calc="125")
add(M, "The length of the arc of a sector of angle 72° in a circle of radius 35 cm is (take π = 22/7):",
    ["44 cm", "22 cm", "88 cm", "154 cm"],
    "Arc length = (θ/360) × 2πr = (72/360) × 2 × 22/7 × 35 = (1/5) × 220 = 44 cm. "
    "Trap: 22 uses the radius in place of the diameter (πr) and 88 doubles it. Family: circle (2015 Q83, 2018 Q87, Q88, 2021 Q87). Next: the area of that sector (770 cm²).",
    calc="2*22/7*35*72/360")
add(M, "A circular park of radius 21 m has a path 7 m wide running around the inside of its boundary. The area of the path is (take π = 22/7):",
    ["770 m²", "1,386 m²", "616 m²", "1,078 m²"],
    "The inner circle (without the path) has radius 21 − 7 = 14 m. Area of the path = π(21² − 14²) = 22/7 × (441 − 196) = 22/7 × 245 = 770 m². "
    "Trap: 1,078 is the path if it went outside (radius 28 outside). Family: circle (2015 Q83, 2018 Q87, Q88, 2021 Q87). Next: the cost of laying the path at a rate per m².",
    calc="22/7*(21**2-14**2)")

# ============================================================ STATISTICS AND PROBABILITY (10)
add(S, "Two dice are thrown together. The probability that the product of the two numbers is a perfect square is:",
    ["2/9", "1/6", "1/9", "5/36"],
    "Pairs with a perfect-square product: (1,1), (1,4), (4,1), (2,2), (3,3), (4,4), (5,5), (6,6). That is 8 out of 36, so the probability is 8/36 = 2/9. "
    "Trap: counting only the doublets gives 6/36 = 1/6. Family: dice (2015 Q99, 2018 Q80, Q92, 2021 Q92). Next: the product is a multiple of 6.",
    calc="8/36")
add(S, "The frequency table of a data set is given. Value x: 10, 20, 30, 40, 50. Frequency f: 4, 8, 5, 9, 4. The difference between the mode and the median is:",
    ["10", "0", "20", "5"],
    "Total frequency = 30. The median is the average of the 15th and 16th values. Cumulative frequencies: 4, 12, 17, … so the 15th and 16th both lie in x = 30: median 30. "
    "The highest frequency is 9, at x = 40: mode 40. Difference = 40 − 30 = 10. Trap: taking the highest value of f (9) as the mode. "
    "Family: median and mode (2015 Q95, 2018 Q97, Q98, 2021 Q100). Next: median of grouped data.",
    calc="40-30")
add(S, "A letter is chosen at random from the letters of the word INDEPENDENCE. The probability that it is N or D is:",
    ["5/12", "1/3", "1/2", "7/12"],
    "INDEPENDENCE has 12 letters: I, N, D, E, P, E, N, D, E, N, C, E. N comes 3 times and D comes 2 times, so N or D = 5 letters. Probability = 5/12. "
    "Trap: 1/3 is the probability of E (4 letters). Family: probability with letters (2018 Q89, 2021 Q89). Next: the letter is not E (8/12).",
    calc="5/12")
add(S, "If the geometric mean of 4 and x is 6, then the value of x is:",
    ["9", "8", "12", "36"],
    "GM of two numbers = √(4 × x) = 6, so 4x = 36 and x = 9. "
    "Check: √(4 × 9) = 6 ✓. Trap: 8 is the answer if 6 is treated as the arithmetic mean (4 + x = 12). Family: means and GM (2018 Q94, 2021 Q94). Next: GM of 3, 3², …, 3ⁿ.",
    calc="36/4")
add(S, "The mean of the marks of 40 students was found to be 45. Later it was found that the mark 64 had been copied wrongly as 46. The correct mean is:",
    ["45.45", "45.18", "44.55", "46"],
    "Wrong total = 40 × 45 = 1,800. The correction adds 64 − 46 = 18, so the right total is 1,818. Correct mean = 1,818 ÷ 40 = 45.45. "
    "Trap: 45.18 adds the 18 to the mean instead of dividing it by 40. Family: mean (2018 Q96, 2021 Q95, Q96, Q98). Next: a mark left out of the list.",
    calc="(40*45+18)/40")
add(S, "A hits a target with probability 3/4 and B hits it with probability 2/3. Each fires once, independently. The probability that exactly one of them hits is:",
    ["5/12", "1/2", "1/12", "11/12"],
    "A hits and B misses: 3/4 × 1/3 = 3/12. A misses and B hits: 1/4 × 2/3 = 2/12. Exactly one hits = 5/12. "
    "Trap: 11/12 is at least one (1 − 1/12) and 1/2 is the sum 3/4 + 2/3 − 1 slip. Family: probability basics, independent events (2018 Q79, Q90, 2021 Q79, Q91). Next: at least one hits.",
    calc="5/12")
add(S, "A number is chosen at random from the two-digit numbers (10 to 99). The probability that it is divisible by 7 is:",
    ["13/90", "14/90", "1/7", "12/90"],
    "Two-digit multiples of 7: 14, 21, …, 98. Count = 98 ÷ 7 − 1 = 14 − 1 = 13 (7 itself is one digit). Total two-digit numbers = 90. Probability = 13/90. "
    "Trap: 14/90 counts 7. Family: probability with numbers (2018 Q84, 2021 Q81, Q85). Next: divisible by 5 (18/90 = 1/5).",
    calc="13/90")
add(S, "A number is chosen at random from the numbers 1 to 25. The probability that it is a prime number or a multiple of 5 is:",
    ["13/25", "9/25", "14/25", "1/2"],
    "Primes up to 25: 2, 3, 5, 7, 11, 13, 17, 19, 23 = 9. Multiples of 5: 5, 10, 15, 20, 25 = 5. The number 5 is in both, so the union = 9 + 5 − 1 = 13. Probability = 13/25. "
    "Trap: 14/25 counts 5 twice. Family: probability with numbers (2018 Q84, 2021 Q81, Q85). Next: a prime that is not a multiple of 5.",
    calc="13/25")
add(S, "Two cards are drawn one after the other, without replacement, from a well-shuffled pack of 52 cards. The probability that both are aces is:",
    ["1/221", "1/169", "1/13", "4/663"],
    "First ace: 4/52. Second ace, with 3 aces left in 51 cards: 3/51. Both: 4/52 × 3/51 = 12/2,652 = 1/221. "
    "Trap: 1/169 (= 1/13 × 1/13) forgets that the first card is not put back. Family: cards (2015 Q100) and without replacement. Next: both cards are red.",
    calc="1/221")
add(S, "Four coins are tossed together. The probability of getting at least 3 heads is:",
    ["5/16", "1/4", "3/8", "1/16"],
    "Total outcomes = 2⁴ = 16. Exactly 3 heads: 4 ways. Exactly 4 heads: 1 way. At least 3 heads = 5 ways. Probability = 5/16. "
    "Trap: 1/4 counts only the 3-head case. Family: coins (2018 Q81, 2021 Q90). Next: exactly two heads (6/16) or at most one head.",
    calc="5/16")
