# Maths Mock 03 (30 Nov 2026): second full Maths paper on the 2021 distribution (17 Arithmetic, 14 Algebra,
# 3 Mensuration, 16 Statistics and Probability). User: "give me another math set same thing based on 2021 distribution not 25".
# Hand-made slot by slot on the 2021 booklet order; each question is the neighbour of a 2021 slot (new numbers or a new ask),
# none repeats Maths Mock 02. Exact past questions (5): 2021 Q53, Q74, Q86, Q92, Q97. First option is right (builder shuffles).

META = dict(
    paper="maths",
    title="ASO Maths Mock 03 (2021 pattern)",
    hub_title="Maths Mock 03 · 2021 pattern",
    masthead="Maths M03",
    heading="Paper II (B) · Mathematics · Mock 03",
    tagline="50 questions in the <b>2021 paper's mix</b>:<br>17 arithmetic, 14 algebra, 3 mensuration, 16 statistics and probability.",
    key="aso-maths-mock-2027-3",
    code="MA03",
    out="ASO-Maths-Mock-2027-3.html",
    minutes=45,
    seed=20261130,
    order="given",
    weights_note="Topic counts copy the 2021 paper (17 arithmetic, 14 algebra, 3 mensuration, 16 statistics and probability). The 2025 mix is not used here.",
    date="30 Nov 2026",
    draw="hand-made on the 2021 booklet order (2021 split 17/14/3/16), a second set after Maths Mock 02",
    intro=[
        "This is the second full Maths paper on the 2021 plan. The 2021 paper opened with fractions, percentages and "
        "interest, moved to quadratics, linear pairs, the A.P. and sets, then asked a few heights and circles, and "
        "ended with a long block of probability and averages. Each question here sits in one of those slots, with new "
        "numbers or a new twist, so you meet the next question the examiner could ask.",
        "Five questions are the real 2021 questions, word for word (Q53, Q74, Q86, Q92, Q97). The other 45 are new "
        "and do not repeat Maths Mock 02. Press Copy answers at the end and paste the report into the chat for a redo set.",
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
add(A, "1/(1·2) + 1/(2·3) + 1/(3·4) + … + 1/(9·10) = ?",
    ["9/10", "10/11", "1/10", "11/10"],
    "Each term is 1/n − 1/(n+1), so the sum telescopes: 1 − 1/10 = 9/10. Trap: 10/11 comes from stopping one term late. "
    "Slot: Q51 of 2021 (gap 2). Next: gap 3 or 4, or a sum of 100 terms.", calc="9/10")
add(A, "What is the smallest 4-digit number exactly divisible by both 8 and 12?",
    ["1008", "1002", "1020", "1032"],
    "L.C.M. of 8 and 12 is 24. 1000 ÷ 24 leaves a remainder, and 24 × 42 = 1008 is the first multiple above 1000. "
    "Trap: 1002 and 1020 are divisible by 6, not by 24. Slot: Q52 of 2021 (smallest 3-digit). Mock 02 asked the greatest 3-digit number.", calc="1008")
add(A, "What is the H.C.F. of 1/5, 2/7 and 3/11?",
    ["1/385", "6", "1/35", "5/77"],
    "H.C.F. of fractions = H.C.F. of the tops ÷ L.C.M. of the bottoms = 1 ÷ (5 × 7 × 11) = 1/385. Trap: 6 is the L.C.M. of the tops.",
    src="2021 Q53", calc="1/385")
add(A, "0.025 × 0.0048 is equal to:",
    ["1.2 × 10⁻⁴", "1.2 × 10⁻³", "1.2 × 10⁻⁵", "1.2 × 10⁻⁶"],
    "25 × 48 = 1200. Count the decimal places: 3 + 4 = 7, so the product is 1200 × 10⁻⁷ = 0.00012 = 1.2 × 10⁻⁴. Slot: Q54 of 2021.",
    nocalc=True)
add(A, "[(0.75)³ + (0.25)³] ÷ [(0.75)² − 0.75 × 0.25 + (0.25)²] = ?",
    ["1", "0.5", "0.75", "1.5"],
    "Use a³ + b³ = (a + b)(a² − ab + b²). The bracket cancels and what is left is a + b = 0.75 + 0.25 = 1. "
    "Slot: Q55 of 2021 (identity); Mock 02 used the cubes with a minus sign.", calc="1")
add(A, "0.(18) + 0.(27) = ? (a bar over two digits means the block repeats)",
    ["5/11", "9/20", "45/100", "4/9"],
    "0.(18) = 18/99 and 0.(27) = 27/99. Add: 45/99 = 5/11. Trap: 45/100 treats the repeating decimals as ordinary ones. Slot: Q56 of 2021.",
    calc="5/11")
add(A, "Two numbers are 20% and 50% more than a third number. The ratio of the first number to the second is:",
    ["4 : 5", "5 : 4", "2 : 5", "6 : 5"],
    "Let the third number be 100. The two numbers are 120 and 150. The ratio is 120 : 150 = 4 : 5. Slot: Q57 of 2021.", nocalc=True)
add(A, "A fruit seller sold 25% of his apples on Monday and 20% of the rest on Tuesday. He still has 180 apples. How many apples did he have at first?",
    ["300", "400", "330", "225"],
    "After Monday 75% is left, after Tuesday 80% of that: 0.75 × 0.8 = 0.6 of the apples = 180. Total = 180 ÷ 0.6 = 300. "
    "Trap: 400 comes from taking off 45% in one step (180 ÷ 0.45). Slot: Q58 of 2021 with a second step.", calc="300")
add(A, "15 lemons are bought for Rs. 12 and 12 lemons are sold for Rs. 15. The gain per cent is:",
    ["56.25%", "25%", "36%", "56%"],
    "Cost of one lemon = 12/15 = Rs. 0.80. Selling price of one = 15/12 = Rs. 1.25. Gain = 0.45 ÷ 0.80 = 56.25%. "
    "Trap: 25% is just 15 − 12 ÷ 12. Slot: Q59 of 2021.", calc="56.25")
add(A, "The difference between compound interest and simple interest on Rs. 5,000 for 2 years is Rs. 8. The rate per cent per annum is:",
    ["4%", "2%", "8%", "16%"],
    "For 2 years, CI − SI = P × (r/100)². So 8 = 5000 × (r/100)², (r/100)² = 0.0016, r/100 = 0.04, r = 4%. "
    "Slot: Q60 of 2021 (it asked for the sum; here the rate is missing).", calc="4")
add(A, "A can finish a work in 24 days and B in 16 days. B works for 6 days and leaves. In how many days can A finish the rest?",
    ["15 days", "12 days", "9 days", "18 days"],
    "B does 6/16 = 3/8 of the work. 5/8 is left. A does the whole work in 24 days, so 5/8 takes 24 × 5/8 = 15 days. Slot: Q61 of 2021.",
    calc="15")
add(A, "The ratio between the speeds of two trains is 4 : 5. If the second train runs 450 km in 5 hours, the speed of the first train is:",
    ["72 km/h", "112.5 km/h", "70 km/h", "75 km/h"],
    "Second train: 450 ÷ 5 = 90 km/h. First train: 90 × 4/5 = 72 km/h. Trap: 112.5 multiplies by 5/4, the wrong way round. Slot: Q62 of 2021.",
    calc="72")
add(A, "√3.0625 = ?",
    ["1.75", "1.65", "1.85", "1.55"],
    "1.75 × 1.75 = 3.0625. Shortcut: 175² = 30625 and 3.0625 has 4 decimal places, so the root has 2. Slot: Q63 of 2021.", calc="1.75")
add(A, "How many natural numbers between 100 and 300 are exactly divisible by 9?",
    ["22", "21", "23", "20"],
    "The first multiple above 100 is 108 (9 × 12). The last below 300 is 297 (9 × 33). Count = 33 − 12 + 1 = 22. "
    "Trap: 21 is the difference 33 − 12 without the +1. Slot: Q82 of 2021.", calc="22")
add(A, "What is the sum of two consecutive even numbers, the difference of whose squares is 68?",
    ["34", "36", "32", "68"],
    "For consecutive even numbers n and n + 2, the difference of squares is 4n + 4 = 68, so n = 16. The numbers are 16 and 18, sum 34. "
    "Quick check: the difference of squares = 2 × (the sum), so the sum is 68 ÷ 2 = 34. Slot: Q93 of 2021; Mock 02 used odd numbers.", calc="34")
add(A, "The third proportional to 6 and 18 is:",
    ["54", "27", "36", "108"],
    "If a, b, c are in proportion a : b = b : c, then c = b² ÷ a = 18 × 18 ÷ 6 = 54. Trap: 36 is the mean proportional-style 6 × 6. "
    "Slot: Q68 of 2021 (it asked for the fourth proportional).", calc="54")
add(A, "A sum of money doubles itself in 8 years at simple interest. The rate per cent per annum is:",
    ["12.5%", "8%", "10%", "15%"],
    "The interest in 8 years equals the sum itself, so 100 = 8 × r and r = 100 ÷ 8 = 12.5%. Trap: 8% is just the number of years. "
    "Slot: simple interest of Q51-63 (Mock 02 gave the amount and asked the rate).", calc="12.5")
# ============================================================ ALGEBRA (14)
add(G, "If α and β are the roots of a quadratic equation such that α + β = 9 and α − β = 1, then the equation is:",
    ["x² − 9x + 20 = 0", "x² + 9x + 20 = 0", "x² − 9x − 20 = 0", "x² − 9x + 18 = 0"],
    "Add and subtract: α = 5, β = 4. Sum 9, product 20, so x² − 9x + 20 = 0. Trap: the signs. The middle term is minus the sum. "
    "Slot: Q64 of 2021.", nocalc=True)
add(G, "If p ≠ 1 and p^(4x + 5) = 1, then x = ?",
    ["−5/4", "5/4", "−4/5", "4/5"],
    "A number other than 1 (or 0, −1) raised to a power gives 1 only when the power is 0. So 4x + 5 = 0 and x = −5/4. Slot: Q65 of 2021.",
    calc="-5/4")
add(G, "For every natural number n, the expression 4n² + 4n is always divisible by:",
    ["4 and 8 only", "4 only", "16 only", "12 only"],
    "4n² + 4n = 4n(n + 1). The product n(n + 1) is always even, so the expression is a multiple of 8, and so also of 4. "
    "It is not always a multiple of 16 (n = 1 gives 8) or 12. Slot: Q66 of 2021 (6n² + 6n).", nocalc=True)
add(G, "If x/3 = y/5, then (2x + y) : (x + 3y) = ?",
    ["11 : 18", "18 : 11", "6 : 15", "3 : 5"],
    "Put x = 3k and y = 5k. Then 2x + y = 11k and x + 3y = 18k. The ratio is 11 : 18. Slot: Q67 of 2021.", nocalc=True)
add(G, "If the determinant |x, 4; 3, x| = |3, 2; 1, 2|, then the value of x is:",
    ["4 or −4", "2 or −2", "8 or −8", "√12 only"],
    "Left: x·x − 4·3 = x² − 12. Right: 3·2 − 2·1 = 4. So x² − 12 = 4, x² = 16 and x = 4 or −4. Slot: Q69 of 2021.", nocalc=True)
add(G, "If A = [[1, 2], [3, 4]] and B = [[0, 1], [−1, 2]], then 2A + 3B is:",
    ["[[2, 7], [3, 14]]", "[[2, 1], [9, 2]]", "[[2, 7], [9, 14]]", "[[3, 5], [2, 6]]"],
    "2A = [[2, 4], [6, 8]] and 3B = [[0, 3], [−3, 6]]. Add each place: [[2, 7], [3, 14]]. Trap: the second row first place is 6 − 3 = 3, not 6 + 3. "
    "Slot: Q70 of 2021.", nocalc=True)
add(G, "For what value of k does the pair 2x + 3y = 7 and (k − 1)x + (k + 2)y = 3k have infinitely many solutions?",
    ["7", "5", "3", "−7"],
    "Infinitely many solutions need 2/(k − 1) = 3/(k + 2) = 7/(3k). From the first two: 2(k + 2) = 3(k − 1), so k = 7. "
    "Check the last ratio: 7/21 = 1/3, and 2/6 = 3/9 = 1/3. Slot: Q71 of 2021 (it asked for no solution).", calc="7")
add(G, "The discriminant of the quadratic equation 4x² − 6x + 3 = 0 is:",
    ["−12", "12", "84", "−84"],
    "b² − 4ac = 36 − 4 × 4 × 3 = 36 − 48 = −12. Negative, so no real roots. Trap: 84 adds 36 and 48. Slot: Q72 of 2021.", calc="-12")
add(G, "If a₁/a₂ = b₁/b₂ = c₁/c₂ for the pair a₁x + b₁y + c₁ = 0 and a₂x + b₂y + c₂ = 0, then the pair is:",
    ["consistent and dependent", "inconsistent", "independent, with one solution", "inconsistent and independent"],
    "All three ratios equal means the two lines are the same line, so there are infinitely many solutions: consistent and dependent. "
    "Memory line: ratios of x and y differ = one solution; first two equal, third different = none; all three equal = infinite. Slot: Q73 of 2021.",
    nocalc=True)
add(G, "If the 7th and 13th terms of an A. P. be 34 and 64 respectively, then its 18th term is:",
    ["89", "87", "88", "100"],
    "6d = 64 − 34 = 30, so d = 5. a = 34 − 6 × 5 = 4. The 18th term = 4 + 17 × 5 = 89.", src="2021 Q74", calc="89")
add(G, "If the sum of n terms of an A. P. is 4n² + 3n, then which of its terms is 119?",
    ["15th", "14th", "16th", "30th"],
    "The nth term = Sₙ − Sₙ₋₁ = 8n − 1. Put 8n − 1 = 119, so n = 15. Slot: Q75 of 2021.", calc="15")
add(G, "If the sum of n terms of an A. P. is 4n² − n, then its 10th term is:",
    ["75", "71", "79", "39"],
    "S₁₀ = 400 − 10 = 390 and S₉ = 324 − 9 = 315. The 10th term = 390 − 315 = 75. (Or: nth term = 8n − 5, at n = 10 that is 75.) "
    "Trap: 39 is S₁₀ ÷ 10. Slot: Q76 of 2021.", calc="75")
add(G, "What is the sum of all multiples of 4 between 10 and 100?",
    ["1188", "1200", "1152", "1210"],
    "The multiples are 12, 16, …, 96. Count = (96 − 12) ÷ 4 + 1 = 22. Sum = 22 × (12 + 96) ÷ 2 = 1188. Slot: Q77 of 2021.", calc="1188")
add(G, "What is the number of proper subsets of a set that has 4 elements?",
    ["15", "16", "8", "14"],
    "A set of n elements has 2ⁿ subsets. For n = 4 that is 16. A proper subset leaves out the set itself, so 16 − 1 = 15. "
    "Trap: 16 is the number of all subsets. Slot: Q83 of 2021 (power set).", calc="15")
# ============================================================ MENSURATION (3)
add(M, "If the angle of elevation of the top of tower from a point 20m away from the foot is 45°, then find height of the tower:",
    ["20m", "40m", "30m", "25m"],
    "At 45°, tan 45° = 1, so the height equals the distance: 20 m.", src="2021 Q86", nocalc=True)
add(M, "The radius of the base of a cylinder is 7 cm and its height is 10 cm. Its total surface area is (π = 22/7):",
    ["748 cm²", "440 cm²", "308 cm²", "1540 cm²"],
    "Total surface area = 2πr(r + h) = 2 × 22/7 × 7 × 17 = 44 × 17 = 748 cm². Trap: 440 is the curved part only. Slot: Q88 of 2021 (cone).",
    calc="748")
add(M, "A cone and a cylinder have the same base and the same height. The ratio of the volume of the cone to that of the cylinder is:",
    ["1 : 3", "1 : 2", "2 : 3", "3 : 1"],
    "Cone: ⅓πr²h. Cylinder: πr²h. The ratio is 1 : 3. A good fact to remember: three cones fill one cylinder. Slot: Q88 of 2021 (cone and base).",
    nocalc=True)
# ============================================================ PROBABILITY AND STATISTICS (16)
add(S, "A shooter hits the target 21 times in 30 shots. The probability that he misses the target in the next shot is:",
    ["0.3", "0.7", "0.21", "0.9"],
    "P(hit) = 21/30 = 0.7. P(miss) = 1 − 0.7 = 0.3. Trap: 0.7 is the chance of a hit. Slot: Q79 of 2021 (boundaries).", calc="0.3")
add(S, "Find the probability that a leap year has 53 Sundays.",
    ["2/7", "1/7", "5/7", "3/7"],
    "366 days = 52 weeks + 2 extra days. The two days can be (Sun, Mon), (Mon, Tue), …, (Sat, Sun): 7 pairs, 2 of which contain a Sunday. "
    "Probability 2/7. Slot: Q80 of 2021 (non-leap year = 1/7).", calc="2/7")
add(S, "If a number is selected from the numbers 1 to 50, then the probability that it is a perfect square is:",
    ["7/50", "3/25", "1/5", "4/25"],
    "The squares up to 50 are 1, 4, 9, 16, 25, 36, 49: seven numbers. Probability 7/50. Slot: Q81 of 2021 (primes).", calc="7/50")
add(S, "A bag contains 4 red, 5 blue and 3 yellow balls. If a ball is picked at random, the probability of not getting a yellow ball is:",
    ["3/4", "1/4", "5/12", "1/3"],
    "Total 12. Not yellow = 4 + 5 = 9. Probability 9/12 = 3/4. Trap: 1/4 is the chance of yellow. Slot: Q84 of 2021.", calc="3/4")
add(S, "If x is chosen from the numbers 1, 2, 3, 4 and y from 2, 3, then the probability that xy > 6 is:",
    ["3/8", "1/2", "5/8", "1/4"],
    "There are 4 × 2 = 8 pairs. The products are 2, 3, 4, 6, 6, 9, 8, 12. More than 6 (not equal to 6): 9, 8, 12, three pairs. 3/8. "
    "Trap: counting 6 gives 5/8. Slot: Q85 of 2021.", calc="3/8")
add(S, "A single letter is drawn at random from the word \"EDUCATION\". The probability that it is a vowel is:",
    ["5/9", "4/9", "1/2", "1/3"],
    "EDUCATION has 9 letters. Vowels: E, U, A, I, O = 5. Probability 5/9. Slot: Q89 of 2021 (ASPIRATION).", calc="5/9")
add(S, "If 3 coins are tossed once, then what is the probability of getting at least 2 heads?",
    ["1/2", "3/8", "7/8", "1/4"],
    "Eight outcomes in all. Exactly 2 heads: 3 ways. Exactly 3 heads: 1 way. At least 2 heads: 4 of 8 = 1/2. Slot: Q90 of 2021 (4 coins, exactly 2 heads).",
    calc="1/2")
add(S, "A and B are two independent events with P(A) = 0.3 and P(B) = 0.6. Then the probability that neither A nor B happens is:",
    ["0.28", "0.18", "0.72", "0.1"],
    "For independent events, A′ and B′ are also independent. P(A′) = 0.7, P(B′) = 0.4, so P(A′ ∩ B′) = 0.28. "
    "Trap: 0.1 is 1 − 0.9 (adding the two chances). Slot: Q91 of 2021.", calc="0.28")
add(S, "Find the probability of getting a number greater than 3 in rolling of a dice once:",
    ["1/2", "1/3", "1/4", "1/5"],
    "The numbers greater than 3 are 4, 5, 6: three of the six outcomes. 3/6 = 1/2.", src="2021 Q92", calc="1/2")
add(S, "What is the geometric mean of 5 and 20?",
    ["10", "12.5", "15", "100"],
    "G.M. of two numbers = √(a × b) = √100 = 10. Trap: 12.5 is the arithmetic mean. Slot: Q94 of 2021.", calc="10")
add(S, "The average of 40 numbers is 15. The average of the first 25 of them is 14 and that of the next 14 is 16. The last number is:",
    ["26", "30", "24", "16"],
    "Total = 40 × 15 = 600. First 25: 350. Next 14: 224. Last number = 600 − 350 − 224 = 26. Slot: Q95 of 2021.", calc="26")
add(S, "The average of two numbers A and B is 15, that of B and C is 18 and of C and A is 17. What is the value of B?",
    ["16", "14", "20", "15"],
    "A + B = 30, B + C = 36, C + A = 34. Adding: 2(A + B + C) = 100, so A + B + C = 50. B = 50 − (C + A) = 50 − 34 = 16. "
    "Slot: Q96 of 2021 (it asked for A).", calc="16")
add(S, "Find the sum of deviations of the variate values 3, 4, 6, 7, 8 and 14 from their mean:",
    ["0", "3", "4", "6"],
    "The sum of deviations from the mean is always 0, whatever the numbers. Mean here is 7 and 3−7, 4−7, 6−7, 7−7, 8−7, 14−7 add to 0.",
    src="2021 Q97", calc="0")
add(S, "What is the mean of the first 8 multiples of 6?",
    ["27", "24", "30", "21"],
    "The multiples are 6, 12, …, 48. Sum = 6 × (1 + 2 + … + 8) = 6 × 36 = 216. Mean = 216 ÷ 8 = 27. (Or the average of the first and last: (6 + 48) ÷ 2 = 27.) "
    "Slot: Q98 of 2021.", calc="27")
add(S, "The median of the numbers 12, 7, 3, 15, 9, 20 is:",
    ["10.5", "9", "12", "11"],
    "First arrange in order: 3, 7, 9, 12, 15, 20. There are 6 numbers (even), so the median is the average of the 3rd and 4th: (9 + 12) ÷ 2 = 10.5. "
    "Trap: 9 and 12 are the two middle numbers; with an even count you average them. Slot: the mean and median block (Q94-100); Mock 02 used an odd count.",
    calc="10.5")
add(S, "Find the median of the following data: Class interval 0–10, 10–20, 20–30, 30–40, 40–50 with frequency 6, 14, 40, 30, 10.",
    ["27.5", "25", "30", "35"],
    "Total frequency N = 100, so N/2 = 50. Running totals: 6, 20, 60. The median class is 20–30 (cf before it = 20, f = 40). "
    "Median = 20 + (50 − 20) ÷ 40 × 10 = 27.5. Slot: Q100 of 2021.", calc="20+(50-20)/40*10")
