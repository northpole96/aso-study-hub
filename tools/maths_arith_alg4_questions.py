# Arithmetic & Algebra Mock 04 (29 Nov 2026): 50 questions, 45 min, only the 2018 and 2021 papers' families, at their
# own level. User: "use only questions from 2018 and 2021, same level question, make 50 arithmetic and algebra only mock".
# Hand-made on the Class 10 template slot by slot (a draw would pull in 2025-only families).
# Exact past questions (8): 2018 Q52, 2018 Q62, 2018 Q66, 2018 Q74, 2021 Q58, 2021 Q60, 2021 Q71, 2021 Q75
# ("None of these" options swapped for numbers in 2021 Q60 and Q75). Everything else is new and does not repeat
# Mock 01 to 03. First option is right (the builder shuffles). Order is given.

META = dict(
    paper="maths",
    title="ASO Arithmetic & Algebra Mock 04",
    hub_title="Arithmetic & Algebra Mock 04 · 2018-21 template",
    masthead="Ari+Alg M04",
    heading="Paper II (B) · Arithmetic and Algebra · Mock 04",
    tagline="50 questions from the <b>2018 and 2021 papers' families</b>,<br>at the same level as those papers.",
    key="aso-maths-arith-alg-4",
    code="AA04",
    out="ASO-Maths-Mock-Arithmetic-Algebra-4.html",
    minutes=45,
    seed=20261129,
    order="given",
    date="29 Nov 2026",
    draw="hand-made on the 2018 and 2021 Class 10 template (no draw)",
    intro=[
        "This mock uses only what the 2018 and 2021 maths papers asked: the fraction series, the least number divisible "
        "by a given number, the H.C.F. of fractions, decimal products, identities with big numbers, recurring "
        "decimals, percentages, profit and loss, CI minus SI, work, speed, and then roots, indices, ratios, matrices, "
        "linear pairs, the discriminant, the A.P. and sets. The level is the same as in those papers: short "
        "questions with one idea each.",
        "Eight questions are the real past questions, word for word (2018 Q52, Q62, Q66, Q74 and 2021 Q58, Q60, Q71, "
        "Q75). The other 42 are new questions of the same slot with fresh numbers. Press Copy answers at the end and "
        "paste the report into the chat for a redo set.",
    ],
)

Q = []
def add(s, q, o, e, k="one", n=False, c=False, a=None, **x):
    d = dict(s=s, q=q, o=o, e=e, k=k, n=n, c=c, a=a); d.update(x); Q.append(d)

A = "Arithmetic"
G = "Algebra"

# ================================================================ ARITHMETIC, pass 1

add(A, "1/(1·5) + 1/(5·9) + 1/(9·13) + 1/(13·17) = ?",
    ["4/17", "16/17", "1/17", "8/17"],
    "The gap between the two numbers is 4, so each term is ¼ × (1/a − 1/b). The sum telescopes: ¼ × (1 − 1/17) = "
    "¼ × 16/17 = 4/17. Trap: 16/17 forgets the ¼. Slot: Q51 of 2018 (gap 3) and 2021 (gap 2). Next: gap 5 or a start other than 1.",
    calc="4/17")

add(A, "What least number of five digits is exactly divisible by 41?",
    ["10004", "10045", "10041", "10025"],
    "10000 ÷ 41 leaves 25, so add 41 − 25 = 16. 10000 + 16 = 10004 = 41 × 244. Trap: 10045 is also a multiple "
    "(41 × 245) but not the least. Exact question: 2018 Q52. Next: the greatest 4-digit number divisible by a given number.",
    src="2018 Q52", calc="10004")

add(A, "The H.C.F. of 3/8, 9/16 and 15/32 is:",
    ["3/32", "3/8", "45/8", "1/32"],
    "H.C.F. of fractions = H.C.F. of the numerators ÷ L.C.M. of the denominators. H.C.F.(3, 9, 15) = 3 and "
    "L.C.M.(8, 16, 32) = 32. So 3/32. Trap: 45/8 is the L.C.M. of the numerators over the H.C.F. of the "
    "denominators, which is the L.C.M. of the fractions. Slot: Q53 of 2018 and 2021.",
    calc="3/32")

add(A, "0.0045 × 0.024 is equal to:",
    ["1.08 × 10⁻⁴", "1.08 × 10⁻³", "1.08 × 10⁻⁵", "1.08 × 10⁻⁶"],
    "45 × 24 = 1080. The two numbers have 4 + 3 = 7 decimal places, so the product is 1080 × 10⁻⁷ = 0.000108 = "
    "1.08 × 10⁻⁴. Slot: Q54 of 2018 (0.04 × 0.0162) and 2021 (0.03 × 0.0165). Next: a decimal times a power of ten.",
    nocalc=True)

add(A, "(47³ + 53³) ÷ (47² − 47 × 53 + 53²) = ?",
    ["100", "6", "10", "2491"],
    "a³ + b³ = (a + b)(a² − ab + b²), so the division leaves a + b = 47 + 53 = 100. Do not multiply the big numbers. "
    "Slot: Q55 of 2018 and 2021 (identities with big numbers). Next: (a³ − b³) ÷ (a² + ab + b²) = a − b.",
    calc="100")

add(A, "0.(45) + 0.(72) = ? (a bar over two digits means that block repeats)",
    ["13/11", "117/100", "117/110", "9/10"],
    "A two-digit recurring block is the number over 99. 45/99 + 72/99 = 117/99 = 13/11. Trap: dividing by 100 "
    "gives 117/100. Slot: Q56 of 2018 and 2021 (recurring decimals). Next: three blocks, or a block minus a block.",
    calc="13/11")

add(A, "Two numbers are 25% more and 40% less than a third number. The ratio of the first to the second is:",
    ["25 : 12", "12 : 25", "5 : 3", "5 : 2"],
    "Let the third number be 100. The first is 125, the second is 60. 125 : 60 = 25 : 12. Slot: Q57 of 2018 and 2021 "
    "(two numbers more than a third). Next: both 'less than' or the ratio of second to first.",
    nocalc=True)

add(A, "A fruit seller had some oranges. He sells 30% oranges and still has 140 oranges. Originally he had:",
    ["200 oranges", "420 oranges", "140 oranges", "60 oranges"],
    "He still has 70% = 140, so 1% = 2 and the total is 200. Trap: 420 is 3 × 140. Exact question: 2021 Q58 "
    "(2018 Q58 had 40% sold and 420 left, answer 700).",
    src="2021 Q58", calc="200")

add(A, "60 pencils are bought for Rs. 150 and sold at Rs. 36 per dozen. The profit per cent is:",
    ["20%", "16⅔%", "25%", "30%"],
    "One dozen sells for 36, so 60 pencils (5 dozen) sell for 5 × 36 = Rs. 180. Profit = 180 − 150 = 30. "
    "30 ÷ 150 × 100 = 20%. Slot: Q59 of 2018 (oranges bought per 100, sold per dozen). Next: the loss version.",
    calc="20")

add(A, "The difference between Compound Interest and Simple Interest for 2 years at 5% per annum is Rs. 2.50. Find the sum:",
    ["Rs. 1000", "Rs. 500", "Rs. 1500", "Rs. 2000"],
    "For 2 years, CI − SI = P × (r/100)² = P × 0.0025. So P = 2.50 ÷ 0.0025 = Rs. 1000. Exact question: 2021 Q60 "
    "(its fourth option was 'None of these', replaced here by 2000).",
    src="2021 Q60", calc="1000")

add(A, "The difference between compound interest and simple interest on Rs. 2,500 for 2 years at 4% per annum is:",
    ["Rs. 4", "Rs. 8", "Rs. 2", "Rs. 40"],
    "CI − SI for 2 years = P × (r/100)² = 2500 × 0.0016 = Rs. 4. Trap: 40 comes from using r/10. Slot: Q60 of 2018 "
    "(Rs. 4,000, 10%, answer 40). Next: the 3-year difference.",
    calc="4")

add(A, "A and B can do a work in 12 days, B and C in 15 days, and A, B and C together in 10 days. In how many days can "
       "A and C together do the work?",
    ["20 days", "15 days", "12 days", "10 days"],
    "A + C = 2(A + B + C) − (A + B) − (B + C) = 2/10 − 1/12 − 1/15 = 12/60 − 5/60 − 4/60 = 3/60 = 1/20 a day. "
    "So 20 days. Trap: 12 days is the A + B time. Slot: Q61 of 2018 (8, 12 and 6 days).",
    calc="1/(2/10-1/12-1/15)")

add(A, "A can finish a work in 20 days and B in 30 days. B works for 12 days and then leaves. In how many days will A "
       "finish the remaining work?",
    ["12 days", "8 days", "14 days", "10 days"],
    "B does 12/30 = 2/5 of the work, so 3/5 is left. A does the whole work in 20 days, so 3/5 of it takes "
    "20 × 3/5 = 12 days. Trap: 8 days is the time for 2/5. Slot: Q61 of 2021 (A 18 days, B 15 days).",
    calc="20*(1-12/30)")

add(A, "A man crosses a 600 m long street in 5 min. His speed in km per hour is:",
    ["7.2", "3.6", "8.4", "10"],
    "600 m in 300 s = 2 m/s. Multiply by 18/5: 2 × 3.6 = 7.2 km/h. Exact question: 2018 Q62.",
    src="2018 Q62", calc="7.2")

add(A, "The ratio of the speeds of two trains is 3 : 4. If the first train covers 270 km in 3 hours, what is the "
       "speed of the second train?",
    ["120 km/h", "67.5 km/h", "90 km/h", "112.5 km/h"],
    "First train: 270 ÷ 3 = 90 km/h. Second = 90 × 4/3 = 120 km/h. Trap: 67.5 uses 3/4 the wrong way round. "
    "Slot: Q62 of 2021 (7 : 8 with the second train given). Next: time taken for a given distance.",
    calc="90*4/3")

add(A, "The value of √0.5625 is:",
    ["0.75", "0.075", "0.85", "0.65"],
    "0.5625 = 5625/10000 and √5625 = 75, √10000 = 100, so the root is 0.75. Check: 0.75 × 0.75 = 0.5625. "
    "Trap: 0.075 has the wrong decimal place (a root of a 4-place decimal has 2 places). Slot: Q63 of 2021 (√1.5625).",
    calc="0.75")

add(A, "(216)^(1/3) × (16)^(3/4) = ?",
    ["48", "36", "54", "24"],
    "216^(1/3) = 6 because 6³ = 216. 16^(3/4) = (16^(1/4))³ = 2³ = 8. Product = 6 × 8 = 48. "
    "Slot: Q63 of 2018 (64^(1/3) × ∛32768). Next: a negative power such as 16^(−3/4) = 1/8.",
    calc="48")

# ================================================================ ARITHMETIC, pass 2

add(A, "1/(3·6) + 1/(6·9) + 1/(9·12) + 1/(12·15) = ?",
    ["4/45", "4/15", "1/15", "2/45"],
    "The gap is 3, so each term is ⅓ × (1/a − 1/b). Sum = ⅓ × (1/3 − 1/15) = ⅓ × 4/15 = 4/45. Trap: 4/15 forgets "
    "the ⅓. Slot: Q51 of 2018 and 2021, a start other than 1.",
    calc="4/45")

add(A, "Determine the smallest 3-digit number which is exactly divisible by 8 and 14:",
    ["112", "56", "168", "126"],
    "A number divisible by both is a multiple of L.C.M.(8, 14) = 56. The multiples are 56, 112, 168. 56 has only two "
    "digits, so the smallest 3-digit one is 112. Trap: 126 is a multiple of 14 only. Slot: Q52 of 2021 (6 and 12, "
    "answer 108).",
    calc="112")

add(A, "What is the H.C.F. of 2/5, 4/15 and 6/25?",
    ["2/75", "12/5", "2/5", "1/75"],
    "H.C.F. of the numerators (2, 4, 6) = 2. L.C.M. of the denominators (5, 15, 25) = 75. So the H.C.F. is 2/75. "
    "Trap: 12/5 is the L.C.M. of the fractions (12 ÷ 5). Slot: Q53 of 2021 (1/5, 2/7, 3/11).",
    calc="2/75")

add(A, "0.25 × 0.0036 is equal to:",
    ["0.0009", "0.009", "0.00009", "0.09"],
    "25 × 36 = 900. Decimal places: 2 + 4 = 6. So the product is 900 × 10⁻⁶ = 0.0009. Slot: Q54 of 2021 (0.03 × 0.0165).",
    calc="0.0009")

add(A, "(873² − 127²) ÷ (873 − 127) = ?",
    ["1000", "746", "100", "1746"],
    "a² − b² = (a + b)(a − b), so the division leaves a + b = 873 + 127 = 1000. Trap: 746 is the denominator itself. "
    "Slot: Q55 of 2018 and 2021 (identities with big numbers).",
    calc="1000")

add(A, "Two numbers are 25% and 60% more than a third number. The ratio of the first to the second is:",
    ["25 : 32", "32 : 25", "5 : 8", "5 : 12"],
    "Third number 100: the numbers are 125 and 160. 125 : 160 = 25 : 32. Trap: 5 : 8 is a ratio of 25 : 40 (the "
    "percentages themselves). Slot: Q57 of 2021 (20% and 40%).",
    nocalc=True)

add(A, "A shopkeeper sells 28% of his sugar bags and still has 360 bags. How many bags did he have at first?",
    ["500", "450", "400", "600"],
    "He has 72% left, so 72% = 360 and 1% = 5. The total is 500. Trap: 450 adds 28% of 360 to 360. Slot: Q58 of 2018 "
    "and 2021 (40% sold, 420 left; 30% sold, 140 left).",
    calc="360/0.72")

add(A, "12 oranges are bought for Rs. 10 and 10 oranges are sold for Rs. 12. What is the gain per cent?",
    ["44%", "20%", "40%", "24%"],
    "Cost of one orange = 10/12, selling price of one = 12/10. Gain = (12/10) ÷ (10/12) − 1 = 144/100 − 1 = 44%. "
    "Trap: 20% is the difference of 12 and 10 on 10. Slot: Q59 of 2021 (11 and 10, answer 21%).",
    calc="((12/10)/(10/12)-1)*100")

add(A, "How many natural numbers are there between 50 and 250 which are exactly divisible by 9?",
    ["22", "21", "23", "20"],
    "The first multiple of 9 above 50 is 54 and the last below 250 is 243. Count = (243 − 54) ÷ 9 + 1 = 21 + 1 = 22. "
    "Trap: 21 forgets the +1. Slot: Q82 of 2018 (between 40 and 200 by 7) and 2021 (between 23 and 100 by 6).",
    calc="(243-54)/9+1")

add(A, "The least number which should be added to 3150 so that the sum is exactly divisible by 8, 12 and 15 is:",
    ["90", "30", "60", "120"],
    "L.C.M.(8, 12, 15) = 120. 3150 ÷ 120 gives 26 and remainder 30. Add 120 − 30 = 90 (3150 + 90 = 3240 = 120 × 27). "
    "Trap: 30 is the remainder, not the number to add. Slot: Q82 of 2018 (2497 and 5, 6, 4, 3, answer 23).",
    calc="120-3150%120")

add(A, "What is the sum of two consecutive even numbers, the difference of whose squares is 108?",
    ["54", "52", "56", "27"],
    "(n + 2)² − n² = 4n + 4 = 108, so n = 26. The numbers are 26 and 28 and the sum is 54. Shortcut: the difference "
    "of squares of consecutive even numbers is 2 × their sum, so the sum is 108 ÷ 2 = 54. Trap: 27 is half of 54. "
    "Slot: Q93 of 2021 (84, answer 42).",
    calc="108/2")

add(A, "The average of 50 numbers is 18. The average of the first 30 of them is 16 and that of the next 19 is 20. "
       "The last number is:",
    ["40", "36", "44", "38"],
    "Total = 50 × 18 = 900. First 30: 30 × 16 = 480. Next 19: 19 × 20 = 380. Last = 900 − 480 − 380 = 40. Trap: "
    "the groups must add up to 49 numbers, so one number is left. Slot: Q95 of 2021 (30, 12, 20 and 9).",
    calc="900-480-380")

add(A, "The average of two numbers A and B is 25, that of B and C is 27 and that of C and A is 32. What is the "
       "value of A?",
    ["30", "28", "32", "26"],
    "A + B = 50, B + C = 54, C + A = 64. Adding: 2(A + B + C) = 168, so A + B + C = 84. A = 84 − 54 = 30. Trap: 32 is "
    "the average of C and A. Slot: Q96 of 2021 (20, 19, 21, answer 22).",
    calc="84-54")

# ================================================================ ALGEBRA

add(G, "If α and β are the roots of a quadratic equation such that α + β = 18 and α − β = 4, then the equation is:",
    ["x² − 18x + 77 = 0", "x² + 18x + 77 = 0", "x² − 18x + 72 = 0", "x² − 14x + 77 = 0"],
    "Add and subtract: α = 11 and β = 7. Sum 18, product 77. The equation is x² − (sum)x + product = 0, "
    "that is x² − 18x + 77 = 0. Trap: x² + 18x + 77 flips the sign of the middle term. Slot: Q64 of 2018 and 2021.",
    nocalc=True)

add(G, "The roots of a quadratic equation are 3 and −5. The equation is:",
    ["x² + 2x − 15 = 0", "x² − 2x − 15 = 0", "x² + 2x + 15 = 0", "x² − 2x + 15 = 0"],
    "Sum = 3 + (−5) = −2 and product = 3 × (−5) = −15. Equation: x² − (sum)x + product = x² + 2x − 15 = 0. "
    "Trap: x² − 2x − 15 uses the sum with the wrong sign. Slot: Q64 (roots to equation).",
    nocalc=True)

add(G, "If p ≠ 1 and p^(3x − 5) = 1, then x = ?",
    ["5/3", "−5/3", "3/5", "0"],
    "A number other than 1 (and not 0) raised to a power gives 1 only when the power is 0. So 3x − 5 = 0 and x = 5/3. "
    "Slot: Q65 of 2021 (p^(5x + 3) = 1, x = −3/5). Next: p^(x² − 4) = 1 gives x = ±2.",
    calc="5/3")

add(G, "When x³ + 3x² − kx + 4 is divided by x − 2, the remainder is k. The value of k is:",
    ["8", "2", "4", "6"],
    "By the remainder theorem put x = 2: 8 + 12 − 2k + 4 = k, so 24 = 3k and k = 8. Exact question: 2018 Q66.",
    src="2018 Q66", calc="8")

add(G, "The largest number that always divides n³ − n, for every natural number n greater than 1, is:",
    ["6", "12", "18", "24"],
    "n³ − n = (n − 1) × n × (n + 1), the product of three numbers in a row. One of them is even and one is a "
    "multiple of 3, so 6 always divides it. For n = 2 the value is 6, so nothing bigger works for all n. Slot: Q66 "
    "of 2021 (6n² + 6n is divisible by 12 and 6).",
    calc="6")

add(G, "If x/7 = y/4, then (x + 7) : (y + 4) = ?",
    ["7 : 4", "4 : 7", "11 : 7", "49 : 16"],
    "Put x = 7k and y = 4k. Then (7k + 7) : (4k + 4) = 7(k + 1) : 4(k + 1) = 7 : 4. Slot: Q67 of 2021 (x/5 = y/9, "
    "answer 5 : 9).",
    nocalc=True)

add(G, "If (3x + 2y) : (2x − y) = 4 : 1, then x : y is:",
    ["6 : 5", "5 : 6", "4 : 1", "2 : 3"],
    "Cross-multiply: 3x + 2y = 4(2x − y) = 8x − 4y. So 6y = 5x and x : y = 6 : 5. Trap: 5 : 6 is the same answer "
    "upside down. Slot: Q67 of 2018 (2x + 5y : 5x − 7y = 5 : 3).",
    nocalc=True)

add(G, "If M = [[3, −1], [0, 2]] and N = [[−2, 1], [4, 0]] (each inner bracket is a row), then 2M − 3N is:",
    ["[[12, −5], [−12, 4]]", "[[0, 1], [12, 4]]", "[[12, −5], [12, 4]]", "[[12, −1], [−12, 4]]"],
    "2M = [[6, −2], [0, 4]] and 3N = [[−6, 3], [12, 0]]. Subtract entry by entry: [[6 + 6, −2 − 3], [0 − 12, 4 − 0]] = "
    "[[12, −5], [−12, 4]]. Trap: the second option is 2M + 3N. Slot: Q70 of 2018 (M + 2N) and 2021 (2M + N).",
    nocalc=True)

add(G, "The value of the determinant |3  −2 ; 5  4| (a b ; c d means ad − bc) is:",
    ["22", "2", "−22", "10"],
    "ad − bc = 3 × 4 − (−2) × 5 = 12 + 10 = 22. Trap: 2 forgets that −2 × 5 is −10 and subtracting it adds. "
    "Slot: Q69 of 2018 and 2021 (determinants).",
    calc="22")

add(G, "For what value of α does the equations αx + y = 3, 2x − 3y = 5 has no solution?",
    ["−2/3", "3/4", "1/5", "3/5"],
    "No solution when α/2 = 1/(−3), but 1/(−3) is not equal to 3/5. So α = −2/3. Exact question: 2021 Q71.",
    src="2021 Q71", calc="-2/3")

add(G, "For what value of m does the pair of equations 3x + my = 9 and 6x + 8y = 5 have no solution?",
    ["4", "2", "8", "16"],
    "No solution means a₁/a₂ = b₁/b₂ ≠ c₁/c₂. 3/6 = m/8 gives m = 4, and c₁/c₂ = 9/5 is not ½, so the lines are "
    "parallel. Trap: m = 4 would give infinite solutions only if 9/5 were also ½. Slot: Q71 of 2018 and 2021.",
    calc="4")

add(G, "The discriminant of the quadratic equation 5x² − 6x + 2 = 0 is:",
    ["−4", "4", "76", "−76"],
    "b² − 4ac = 36 − 4 × 5 × 2 = 36 − 40 = −4. Trap: 76 adds 36 and 40. Slot: Q72 of 2018 (2x² − 4x + 3 = 0) and "
    "2021 (3x² − 5x + 3 = 0). Next: k for equal roots (D = 0).",
    calc="-4")

add(G, "A pair of linear equations a₁x + b₁y + c₁ = 0 and a₂x + b₂y + c₂ = 0 has exactly one solution when:",
    ["a₁/a₂ ≠ b₁/b₂", "a₁/a₂ = b₁/b₂ ≠ c₁/c₂", "a₁/a₂ = b₁/b₂ = c₁/c₂", "a₁/b₁ = a₂/b₂ = c₁/c₂"],
    "Different slopes (a₁/a₂ ≠ b₁/b₂) mean the lines cross at one point. Equal a and b ratios with a different "
    "c ratio is parallel (no solution); all three equal is the same line (infinitely many). Slot: Q73 of 2018 "
    "(a₁/a₂ ≠ b₁/b₂) and 2021 (parallel case).",
    nocalc=True, a=0)

add(G, "In an A.P. the 5th and 8th terms are 11 and 17 respectively. The 15th term is:",
    ["31", "41", "45", "47"],
    "3d = 17 − 11 = 6, so d = 2. First term = 11 − 4 × 2 = 3. 15th term = 3 + 14 × 2 = 31. Exact question: 2018 Q74.",
    src="2018 Q74", a=0, calc="31")

add(G, "If the 4th and 10th terms of an A.P. are 9 and 27 respectively, then its 20th term is:",
    ["57", "60", "54", "63"],
    "6d = 27 − 9 = 18, so d = 3. First term = 9 − 3 × 3 = 0. 20th term = 0 + 19 × 3 = 57. Trap: 60 is 20 × 3. "
    "Slot: Q74 of 2021 (7th and 13th terms) and 2018.",
    calc="57")

add(G, "If the sum of n terms of an A. P. is 3n² + 5n then which of its terms is 164?",
    ["27th", "26th", "30th", "28th"],
    "The nth term = Sₙ − Sₙ₋₁ = (3n² + 5n) − (3(n−1)² + 5(n−1)) = 6n + 2. 6n + 2 = 164 gives n = 27. Exact question: "
    "2021 Q75 (its third option was 'None of these', replaced here by 28th).",
    src="2021 Q75", calc="27")

add(G, "What is the sum of all even numbers between 1 and 51?",
    ["650", "676", "625", "600"],
    "The numbers are 2, 4, …, 50: an A.P. with 25 terms. Sum = 25 × (2 + 50) ÷ 2 = 25 × 26 = 650. Trap: 676 = 26² "
    "wrongly counts 26 terms. Slot: Q77 of 2021 (all odd terms between 2 and 100) and 2018.",
    calc="25*26")

add(G, "If the sum of n terms of an A.P. is n² + 2n, then its 10th term is:",
    ["21", "120", "19", "23"],
    "S₁₀ = 100 + 20 = 120 and S₉ = 81 + 18 = 99. The 10th term = 120 − 99 = 21. Trap: 120 is the sum, not the "
    "term. Slot: Q75 and Q76 (terms from Sₙ).",
    calc="21")

add(G, "In a class of 60 students, 35 like tea and 40 like coffee. Every student likes at least one of them. How many like both?",
    ["15", "5", "25", "20"],
    "n(T ∪ C) = 60, so n(both) = 35 + 40 − 60 = 15. Trap: 5 is only 40 − 35, the difference of the two groups. "
    "Slot: Q78 of 2018 (programmers 20 + 30 − 5) and 2021.",
    calc="35+40-60")

add(G, "A set has 6 elements. The number of its proper subsets is:",
    ["63", "64", "32", "36"],
    "A set with n elements has 2ⁿ subsets, here 2⁶ = 64. A proper subset is any subset except the set itself, so "
    "64 − 1 = 63. Trap: 64 counts the set itself. Slot: Q83 of 2018 and 2021 (power set has 2ⁿ elements).",
    calc="63")
