# Maths Mock 02 (30 Nov 2026): the first full Maths paper (50 questions, 45 min) that follows the 2021 distribution
# (17 Arithmetic, 14 Algebra, 3 Mensuration, 16 Statistics and Probability), not the 2025 Aggarwal-style paper.
# User: "make a set of mock math, question distribution should be based on 2021 and not 2025".
# Hand-made slot by slot on the 2021 booklet order (Q51-63 arithmetic, Q64-78 algebra and sets, Q79-85 and 89-92
# probability, Q86-88 mensuration and heights, Q94-100 statistics). Draw reference:
# draw.py maths --n 50 --yw 2018=0.5,2021=1,2025=0 --seed 612047 (topic split 16/15/5/14; counts set to the 2021 split).
# Exact past questions (5): 2021 Q80, Q87, Q90, Q96, Q100. First option is right (the builder shuffles).

META = dict(
    paper="maths",
    title="ASO Maths Mock 02 (2021 pattern)",
    hub_title="Maths Mock 02 · 2021 pattern",
    masthead="Maths M02",
    heading="Paper II (B) · Mathematics · Mock 02",
    tagline="50 questions in the <b>2021 paper's mix</b>:<br>17 arithmetic, 14 algebra, 3 mensuration, 16 statistics and probability.",
    key="aso-maths-mock-2027-2",
    code="MA02",
    out="ASO-Maths-Mock-2027-2.html",
    minutes=45,
    seed=20261130,
    order="given",
    weights_note="Topic counts copy the 2021 paper (17 arithmetic, 14 algebra, 3 mensuration, 16 statistics and probability). The 2025 mix is not used here.",
    date="30 Nov 2026",
    draw="hand-made on the 2021 booklet order (2021 split 17/14/3/16; draw.py maths --yw 2018=0.5,2021=1,2025=0 --seed 612047 as reference)",
    intro=[
        "The 2025 maths paper was almost all arithmetic (46 of 50). The 2021 paper was different: it followed a Class 10 "
        "template, with arithmetic, algebra, a little mensuration and a large block of probability and statistics. This "
        "mock copies the 2021 mix and its order: fractions, percentages and interest first, then quadratics, linear "
        "pairs, the A.P. and sets, then the heights and circles, then probability and averages.",
        "Five questions are the real 2021 questions, word for word (Q80, Q87, Q90, Q96, Q100). The rest are new "
        "questions of the same slot with fresh numbers and a small twist. Press Copy answers at the end and paste the "
        "report into the chat for a redo set.",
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

add(A, "1/(3·5) + 1/(5·7) + 1/(7·9) + 1/(9·11) + 1/(11·13) = ?",
    ["5/39", "10/39", "2/13", "10/143"],
    "The gap between the two numbers is 2, so each term is ½ × (1/a − 1/b). The sum telescopes: "
    "½ × (1/3 − 1/13) = ½ × 10/39 = 5/39. Trap: 10/39 forgets the ½. Slot: Q51 of 2021. Next: gap 3 or 4.",
    calc="5/39")

add(A, "What is the greatest 3-digit number exactly divisible by both 12 and 18?",
    ["972", "990", "996", "954"],
    "L.C.M. of 12 and 18 is 36. 999 ÷ 36 gives 27 with a remainder, so the number is 36 × 27 = 972. Trap: 990 is "
    "divisible by 18 but not by 12; 996 by 12 but not by 18. Slot: Q52 of 2021 (smallest 3-digit number). Next: smallest 4-digit.",
    calc="972")

add(A, "The H.C.F. of 4/5, 6/7 and 8/9 is:",
    ["2/315", "2/9", "24/315", "315/2"],
    "H.C.F. of fractions = H.C.F. of the numerators ÷ L.C.M. of the denominators. H.C.F.(4, 6, 8) = 2 and "
    "L.C.M.(5, 7, 9) = 315. So 2/315. Trap: 24/315 uses the L.C.M. of the numerators. Slot: Q53 of 2021.",
    calc="2/315")

add(A, "0.04 × 0.0125 is equal to:",
    ["0.0005", "0.005", "0.00005", "0.05"],
    "4 × 125 = 500. The decimal places are 2 + 4 = 6, so 500 × 10⁻⁶ = 0.0005 = 5 × 10⁻⁴. Slot: Q54 of 2021 "
    "(0.03 × 0.0165). Next: a power of ten times a decimal.",
    calc="0.0005")

add(A, "(76³ − 24³) ÷ (76² + 76 × 24 + 24²) = ?",
    ["52", "100", "48", "1824"],
    "a³ − b³ = (a − b)(a² + ab + b²), so the division leaves a − b = 76 − 24 = 52. Do not cube the big numbers. "
    "Trap: 100 is a + b, the answer to the plus-form. Slot: Q55 of 2021 (the (a + b)² − (a − b)² form gives 4ab).",
    calc="52")

add(A, "0.(45) + 0.(36) = ? (a bar over two digits means that block repeats)",
    ["9/11", "81/100", "8/9", "81/99.9"],
    "A two-digit recurring block is the number over 99. 45/99 + 36/99 = 81/99 = 9/11. Trap: 81/100 divides "
    "by 100. Slot: Q56 of 2021 (0.68 + 0.73 recurring). Next: three-digit blocks over 999.",
    calc="9/11")

add(A, "Two numbers are 25% and 50% more than a third number. The ratio of the first number to the second is:",
    ["5 : 6", "6 : 5", "3 : 4", "4 : 5"],
    "Let the third number be 100. The first is 125, the second is 150. 125 : 150 = 5 : 6. Slot: Q57 of 2021. "
    "Next: one 'more' and one 'less'.",
    nocalc=True)

add(A, "A shopkeeper sold 35% of his marbles and still has 273 marbles. How many marbles did he have at first?",
    ["420", "390", "840", "955"],
    "He still has 65% = 273, so 1% = 4.2 and the total is 420. Trap: 273 × 1.35 is wrong because 35% is of the "
    "original number, not of what is left. Slot: Q58 of 2021 (oranges, 30% sold, 140 left).",
    calc="273/0.65")

add(A, "12 mangoes are bought for Rs. 10 and 10 mangoes are sold for Rs. 12. The gain per cent is:",
    ["44%", "20%", "22%", "40%"],
    "Cost of one: 10/12. Sale price of one: 12/10. Gain = (12/10) ÷ (10/12) − 1 = 144/100 − 1 = 44%. Trap: 20% "
    "(only the Rs. 2 difference over Rs. 10). Slot: Q59 of 2021 (11 for 10 and 10 for 11, answer 21%).",
    calc="44")

add(A, "The difference between compound interest and simple interest on Rs. 8,000 for 2 years at 5% per annum is:",
    ["Rs. 20", "Rs. 40", "Rs. 10", "Rs. 400"],
    "CI − SI for 2 years = P × (r/100)² = 8000 × 0.0025 = Rs. 20. Trap: 400 is the simple interest of one year. "
    "Slot: Q60 of 2021 (find the sum from the difference). Next: the 3-year difference.",
    calc="8000*0.0025")

add(A, "A can do a piece of work in 12 days and B in 20 days. They work together for 4 days and then A leaves. B finishes the rest in:",
    ["9⅓ days", "8 days", "10 days", "12 days"],
    "Together in one day: 1/12 + 1/20 = 8/60 = 2/15. In 4 days: 8/15. Left: 7/15. B alone: 20 × 7/15 = 28/3 = 9⅓ days. "
    "Slot: Q61 of 2021 (B leaves after 10 days). Next: three workers.",
    nocalc=True)

add(A, "The speeds of two trains are in the ratio 3 : 4. The first train runs 240 km in 5 hours. The speed of the second train is:",
    ["64 km/h", "48 km/h", "60 km/h", "80 km/h"],
    "First train: 240 ÷ 5 = 48 km/h. Second = 48 × 4/3 = 64 km/h. Trap: 48 is the speed of the first train. "
    "Slot: Q62 of 2021 (7 : 8, second train known). Next: the time taken for a fixed distance.",
    calc="48*4/3")

add(A, "√2.0164 = ?",
    ["1.42", "1.32", "1.52", "1.44"],
    "1.42 × 1.42 = 2.0164. Check by the last digit: a square ending in 4 comes from a number ending in 2 or 8. "
    "Slot: Q63 of 2021 (√1.5625 = 1.25). Next: the square root of a decimal like 0.0169.",
    calc="1.42")

add(A, "How many natural numbers between 40 and 200 are exactly divisible by 7?",
    ["23", "22", "24", "21"],
    "The multiples are 42, 49, …, 196. Count = (196 − 42) ÷ 7 + 1 = 22 + 1 = 23. Trap: 22 forgets the +1. "
    "Slot: Q82 of 2021 (multiples of 6 between 23 and 100). Next: numbers divisible by two numbers at once.",
    calc="(196-42)//7+1")

add(A, "What is the sum of two consecutive odd numbers, the difference of whose squares is 56?",
    ["28", "26", "30", "56"],
    "Let the numbers be n and n + 2. (n + 2)² − n² = 4n + 4 = 56, so n = 13. The numbers are 13 and 15. Sum 28. "
    "Shortcut: the difference of squares = 2 × the sum, so the sum = 56 ÷ 2 = 28. "
    "Slot: Q93 of 2021 (consecutive even numbers, 84, answer 42).",
    calc="56/2")

add(A, "A vessel holds 40 litres of milk and water in the ratio 7 : 1. How much water must be added to make the ratio 5 : 1?",
    ["2 litres", "5 litres", "3 litres", "1 litre"],
    "Milk = 35 L and water = 5 L. For 5 : 1 the water must be 35 ÷ 5 = 7 L, so add 2 L. Trap: 5 L is the "
    "water already there. Slot: Q67-Q68 ratio and proportion in the 2021 template. Next: milk added instead.",
    calc="35/5-5")

add(A, "Rs. 1500 becomes Rs. 1860 in 4 years at simple interest. The rate per cent per annum is:",
    ["6%", "8%", "7%", "5%"],
    "Interest = 1860 − 1500 = 360. Rate = 360 × 100 ÷ (1500 × 4) = 6%. Trap: 8% from dividing by 3 years. "
    "Slot: simple interest, the first half of Q60 of 2021. Next: the time instead of the rate.",
    calc="360*100/(1500*4)")

# ============================================================ ALGEBRA (14)

add(G, "If α and β are the roots of a quadratic equation such that α + β = 14 and α − β = 4, then the equation is:",
    ["x² − 14x + 45 = 0", "x² + 14x + 45 = 0", "x² − 14x − 45 = 0", "x² − 14x + 40 = 0"],
    "α = 9 and β = 5. Sum 14, product 45, so x² − 14x + 45 = 0. Slot: Q64 of 2021 (sum 12, difference 4).",
    nocalc=True)

add(G, "If p ≠ 1 and p^(3x − 4) = 1, then x = ?",
    ["4/3", "3/4", "−4/3", "1/3"],
    "A number other than 1 gives 1 only when the power is 0 (for p > 0). 3x − 4 = 0, so x = 4/3. "
    "Slot: Q65 of 2021 (p^(5x + 3) = 1).",
    calc="4/3")

add(G, "If n is a natural number, then n³ − n is always divisible by:",
    ["6", "12", "9", "8"],
    "n³ − n = (n − 1) n (n + 1), the product of three consecutive numbers. One of them is a multiple of 3 and at "
    "least one is even, so it is always a multiple of 6. It is not always a multiple of 12 (n = 2 gives 6). "
    "Slot: Q66 of 2021 (6n² + 6n).",
    calc="6")

add(G, "If x/7 = y/4, then (x + y) : (x − y) = ?",
    ["11 : 3", "3 : 11", "7 : 4", "10 : 6"],
    "Put x = 7k and y = 4k. Then (7k + 4k) : (7k − 4k) = 11k : 3k = 11 : 3. Slot: Q67 of 2021 "
    "(x/5 = y/9, then (x + 5) : (y + 9)).",
    nocalc=True)

add(G, "If M = [[2, −1], [0, 3]] and N = [[1, 4], [−2, 0]], then 3M − N is:",
    ["[[5, −7], [2, 9]]", "[[7, −7], [−2, 9]]", "[[5, 1], [−2, 9]]", "[[5, −7], [−2, 9]]"],
    "3M = [[6, −3], [0, 9]]. Subtract each place of N: 6 − 1 = 5, −3 − 4 = −7, 0 − (−2) = 2, 9 − 0 = 9. "
    "So [[5, −7], [2, 9]]. Trap: the third option adds N and the last one slips on the sign of −2. "
    "Slot: Q70 of 2021 (2M + N).",
    nocalc=True)

add(G, "If the determinant |x, 3; 2, x − 1| = |3, 0; 1, 2|, then x = ?",
    ["4 or −3", "3 or −4", "6 or −2", "4 only"],
    "Left side: x(x − 1) − 6. Right side: 3 × 2 − 0 × 1 = 6. So x² − x − 12 = 0, (x − 4)(x + 3) = 0. "
    "Slot: Q69 of 2021 (determinants on both sides).",
    nocalc=True)

add(G, "For what value of k does the pair 3x + ky = 7 and 6x + 8y = 11 have no solution?",
    ["4", "−4", "2", "16"],
    "No solution needs 3/6 = k/8, but not equal to 7/11. So k = 4, and 7/11 is not 1/2, so it holds. "
    "Slot: Q71 of 2021 (αx + y = 3 and 2x − 3y = 5).",
    calc="4")

add(G, "The discriminant of the quadratic equation 5x² − 4x + 2 = 0 is:",
    ["−24", "−16", "56", "24"],
    "b² − 4ac = 16 − 4 × 5 × 2 = 16 − 40 = −24. A negative discriminant means no real roots. "
    "Slot: Q72 of 2021 (3x² − 5x + 3, answer −11).",
    calc="16-40")

add(G, "If a₁/a₂ ≠ b₁/b₂ for a pair of linear equations a₁x + b₁y + c₁ = 0 and a₂x + b₂y + c₂ = 0, then the pair is:",
    ["consistent and has one solution", "inconsistent", "dependent", "consistent with infinitely many solutions"],
    "When the ratios of the x and y numbers differ, the two lines cross at one point. So there is exactly one solution: the "
    "pair is consistent and independent. Slot: Q73 of 2021 (a₁/a₂ = b₁/b₂ ≠ c₁/c₂ is inconsistent).",
    nocalc=True)

add(G, "If the 5th and 11th terms of an A.P. are 22 and 46, then its 20th term is:",
    ["82", "78", "86", "80"],
    "6d = 46 − 22 = 24, so d = 4. a = 22 − 4 × 4 = 6. The 20th term = 6 + 19 × 4 = 82. Slot: Q74 of 2021 "
    "(7th and 13th terms, 18th term).",
    calc="6+19*4")

add(G, "If the sum of n terms of an A.P. is 3n² + 2n, then which of its terms is 125?",
    ["21st", "20th", "22nd", "42nd"],
    "nth term = Sₙ − Sₙ₋₁ = 6n − 1. 6n − 1 = 125 gives n = 21. Slot: Q75 of 2021 (3n² + 5n and 164).",
    calc="21")

add(G, "If the sum of n terms of an A.P. is 5n² − n, then its common difference is:",
    ["10", "4", "5", "14"],
    "S₁ = 4 (the 1st term). S₂ = 20 − 2 = 18, so the 2nd term is 14. d = 14 − 4 = 10. Shortcut: if Sₙ = pn² + qn, "
    "then d = 2p = 10. Slot: Q76 of 2021 (3n² + n, first term).",
    calc="2*5")

add(G, "What is the sum of all odd numbers between 10 and 90?",
    ["2000", "2025", "1960", "2040"],
    "The odd numbers are 11, 13, …, 89: (89 − 11) ÷ 2 + 1 = 40 terms. Sum = 40 × (11 + 89) ÷ 2 = 2000. "
    "Trap: miscounting the terms (39 or 41) gives 1960 or 2040. Slot: Q77 of 2021 (odd numbers between 2 and 100).",
    calc="40*(11+89)/2")

add(G, "In a class of 60 students, 35 play cricket, 28 play hockey and 10 play both. How many play neither game?",
    ["7", "17", "3", "10"],
    "At least one game: 35 + 28 − 10 = 53. Neither = 60 − 53 = 7. Trap: 17 forgets to remove the overlap. "
    "Slot: Q78 of 2021 (Hindi only and English).",
    calc="60-(35+28-10)")

# ============================================================ MENSURATION (3)

add(M, "If a circle and a semi-circle have the same radius of 14 cm, then the ratio of their perimeters is:",
    ["11 : 9", "5 : 1", "6 : 7", "12 : 9"],
    "Circle: 2πr = 88 cm. Semicircle: πr + 2r = 44 + 28 = 72 cm. 88 : 72 = 11 : 9. Trap: the semicircle's "
    "perimeter includes the straight diameter. Exact question: 2021 Q87.",
    src="2021 Q87", nocalc=True)

add(M, "If the angle of elevation of the top of a tower from a point 20 m away from its foot is 60°, then the height of the tower is:",
    ["20√3 m", "20 m", "10√3 m", "20/√3 m"],
    "tan 60° = height ÷ distance, so height = 20 × √3 = 20√3 m. At 45° the height equals the distance (2021 Q86); "
    "at 30° it is 20/√3. Slot: Q86 of 2021.",
    nocalc=True)

add(M, "The radius of the base of a cone is 7 cm and its height is 24 cm. Its curved surface area is (π = 22/7):",
    ["550 cm²", "528 cm²", "154 cm²", "704 cm²"],
    "Slant height = √(7² + 24²) = √625 = 25 cm. Curved area = πrl = 22/7 × 7 × 25 = 550 cm². Trap: 528 uses the "
    "height 24 in place of the slant height. Slot: Q88 of 2021 (cone with height twice the radius).",
    calc="22/7*7*25")

# ============================================================ PROBABILITY AND STATISTICS (16)

add(S, "A bowler takes a wicket 12 times in 60 balls. The probability that he does not take a wicket on the next ball is:",
    ["0.8", "0.2", "0.12", "0.48"],
    "P(wicket) = 12/60 = 0.2. P(no wicket) = 1 − 0.2 = 0.8. Slot: Q79 of 2021 (boundary 15 in 60, answer 0.75).",
    calc="0.8")

add(S, "Find the probability that a non-leap year has 53 Sundays.",
    ["1/7", "2/7", "5/7", "6/7"],
    "365 days = 52 weeks + 1 extra day. That day must be a Sunday: 1/7. Exact question: 2021 Q80 (a leap year has two "
    "extra days, so 2/7).",
    src="2021 Q80", calc="1/7")

add(S, "If a number is selected from the numbers 1 to 30, then the probability that it is a prime number is:",
    ["1/3", "3/10", "11/30", "2/5"],
    "Primes up to 30: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29 = 10 numbers. 10/30 = 1/3. Trap: 11/30 counts 1 as a prime. "
    "Slot: Q81 of 2021 (1 to 25, answer 9/25).",
    calc="1/3")

add(S, "A bag contains 5 red, 3 white and 2 black balls. If a ball is picked at random, the probability of not getting a black ball is:",
    ["4/5", "1/5", "1/2", "3/10"],
    "Not black = 8 of 10 balls = 4/5. Trap: 1/5 is the probability of black. Slot: Q84 of 2021 (marbles, not orange).",
    calc="0.8")

add(S, "If x is chosen from the numbers 1, 2, 3 and y from 2, 3, 4, then the probability that xy is even is:",
    ["7/9", "5/9", "2/9", "4/9"],
    "There are 9 pairs. xy is odd only when both are odd: x = 1 or 3 and y = 3, so 2 pairs. Even = 9 − 2 = 7, so 7/9. "
    "Slot: Q85 of 2021 (xy < 9 from 1, 2, 3 and 1, 4, 9).",
    calc="7/9")

add(S, "A single letter is drawn at random from the word 'MATHEMATICS'. The probability that it is a vowel is:",
    ["4/11", "5/11", "3/11", "1/2"],
    "The word has 11 letters. Vowels: A, E, A, I = 4. Probability 4/11. Trap: counting 5 vowels by adding a U or O. "
    "Slot: Q89 of 2021 (ASPIRATION).",
    calc="4/11")

add(S, "If 4 coins are tossed once, then what is the probability of getting exactly 2 heads?",
    ["3/8", "1/2", "5/8", "7/8"],
    "Ways to get 2 heads: 4C2 = 6 out of 2⁴ = 16 outcomes. 6/16 = 3/8. Exact question: 2021 Q90.",
    src="2021 Q90", calc="3/8")

add(S, "A and B are two independent events with P(A) = 0.4 and P(A ∪ B) = 0.7. Then P(B) = ?",
    ["1/2", "3/10", "3/4", "2/3"],
    "For independent events P(A ∪ B) = P(A) + P(B) − P(A)P(B). 0.7 = 0.4 + p − 0.4p, so 0.6p = 0.3 and p = 0.5. "
    "Trap: 0.3 comes from 0.7 − 0.4, which ignores the overlap. Slot: Q91 of 2021 (P(A ∪ B′)).",
    calc="0.5")

add(S, "Two dice are thrown together. The probability that the sum of the numbers is 9 is:",
    ["1/9", "1/6", "5/36", "1/12"],
    "Pairs with sum 9: (3,6), (4,5), (5,4), (6,3) = 4 out of 36 = 1/9. Trap: 5/36 is the chance of sum 8. "
    "Slot: Q92 of 2021 (one die, more than 3). Next: sum 7 or the chance of a double.",
    calc="1/9")

add(S, "One card is drawn at random from a well-shuffled pack of 52 cards. The probability that it is a king or a queen is:",
    ["2/13", "1/13", "4/13", "1/26"],
    "4 kings + 4 queens = 8 cards. 8/52 = 2/13. Trap: 1/13 is just one rank. Slot: Q92 of 2021 (a die) moved to cards. "
    "Next: a red face card, 6/52.",
    calc="2/13")

add(S, "What is the geometric mean of 2 and 18?",
    ["6", "10", "9", "36"],
    "G.M. = √(2 × 18) = √36 = 6. Trap: 10 is the arithmetic mean. Slot: Q94 of 2021 (4 and 16, answer 8).",
    calc="6")

add(S, "The average of 25 numbers is 14. The average of the first 15 of them is 12 and that of the next 9 is 16. The last number is:",
    ["26", "20", "36", "14"],
    "Total = 25 × 14 = 350. First 15: 180. Next 9: 144. Last = 350 − 324 = 26. Slot: Q95 of 2021 (30 numbers, 11 and 10).",
    calc="350-180-144")

add(S, "The average of two numbers A and B is 20, that of B and C is 19 and of C and A is 21. What is the value of A?",
    ["22", "20", "24", "18"],
    "A + B = 40, B + C = 38, C + A = 42. Adding: 2(A + B + C) = 120, so A + B + C = 60. A = 60 − 38 = 22. "
    "Exact question: 2021 Q96.",
    src="2021 Q96", calc="22")

add(S, "What is the mean of the first 6 multiples of 5?",
    ["17.5", "15", "20", "16.5"],
    "The multiples are 5, 10, 15, 20, 25, 30. Sum = 105. Mean = 105 ÷ 6 = 17.5. Shortcut: 5 × (1 + 6)/2 = 17.5. "
    "Slot: Q98 of 2021 (first 5 multiples of 7, answer 21).",
    calc="105/6")

add(S, "The median of the numbers 3, 9, 4, 12, 7, 15, 1 is:",
    ["7", "9", "4", "6"],
    "Arrange in order: 1, 3, 4, 7, 9, 12, 15. There are 7 numbers, so the median is the 4th: 7. Trap: picking the middle number without sorting "
    "gives 12. Slot: Q100 of 2021 family, ungrouped data.",
    calc="7")

add(S, "The median of the following data: Class interval 0–10, 10–20, 20–30, 30–40, 40–50 with frequency 8, 16, 36, 34, 6.",
    ["27.22", "24", "50", "36"],
    "Total frequency = 100, so N/2 = 50. Running totals: 8, 24, 60, so the median class is 20–30. Median = 20 + (50 − 24) ÷ "
    "36 × 10 = 27.22. Exact question: 2021 Q100.",
    src="2021 Q100", nocalc=True)
