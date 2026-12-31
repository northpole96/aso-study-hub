# Maths Mock 15 (1 Jan 2027): real exam level, 50 questions, 45 min.
# User: Mock 14 felt tougher than the papers, so this one follows how the papers really repeat:
# 15 old sums (2 word for word, 13 with new numbers), 30 known concepts asked another way, 5 concepts the papers have not asked.
# Plan drawn with draw.py maths --n 50 --seed 715631 (26 / 11 / 3 / 10). Exact past questions: 2025 Q60, 2025 Q82 (both drawn).
# v = O (old sum), K (known concept, new ask), N (concept not asked in 2015-2025). First option is right; the builder shuffles.

META = dict(
    paper="maths",
    title="ASO Maths Mock 15 (50 marks)",
    hub_title="Maths Mock 15 · real exam level · 50 marks",
    masthead="Maths M15",
    heading="Paper II (B) · Mathematics · Mock 15 · Real exam level",
    tagline="50 questions, 50 marks, at the <b>level of the real papers</b>.<br>15 old sums, 30 known concepts asked another way,<br>5 concepts the papers have not asked yet.",
    key="aso-maths-mock-2027-15",
    code="MA15",
    out="maths/mocks/mock-15.html",
    minutes=45,
    seed=20270101,
    order="given",
    weights_note="2021 and 2025 at full weight, 2015 and 2018 at half; 26 arithmetic, 11 algebra, 3 mensuration, 10 statistics and probability.",
    date="1 Jan 2027",
    draw="python3 scripts/draw.py maths --n 50 --seed 715631",
    intro=[
        "This paper is built the way the real papers repeat themselves. Fifteen questions are old sums: two past questions word for word and thirteen with new numbers. "
        "Thirty use a concept from the past papers but ask it another way. Five use a concept the four past papers have not asked. Each question is worth one mark and a wrong answer costs a quarter mark.",
        "The order is the real booklet's: arithmetic (26), algebra (11), mensuration (3), then statistics with probability (10). "
        "Many questions need only one or two steps, so take the direct ones quickly and keep the time for the longer sums. "
        "Press Copy answers at the end to get a report you can paste into the chat.",
    ],
)

Q = []
LEVEL = []
def add(v, s, q, o, e, k="one", n=False, c=False, a=None, **x):
    LEVEL.append(v)
    d = dict(s=s, q=q, o=o, e=e, k=k, n=n, c=c, a=a); d.update(x); Q.append(d)

A = "Arithmetic"
G = "Algebra"
M = "Mensuration"
S = "Statistics & Probability"

# ============================================================ ARITHMETIC (26)
add("O", A, "1/(4·7) + 1/(7·10) + 1/(10·13) + 1/(13·16) = ?",
    ["1/16", "3/16", "1/64", "1/4"],
    "The two numbers in each bottom differ by 3, so each term = ⅓ × (1/first − 1/second). The middle parts cancel: ⅓ × (1/4 − 1/16) = ⅓ × 3/16 = 1/16. "
    "Trap: 3/16 forgets the ⅓. Family: series of fractions (2018 Q51, 2021 Q51). Next: the same series starting from 1/(1·4).",
    calc="1/28+1/70+1/130+1/208")
add("K", A, "An article sold for Rs. 460 gives a gain of 15%. To gain 25%, it must be sold for:",
    ["Rs. 500", "Rs. 575", "Rs. 506", "Rs. 480"],
    "Rs. 460 is 115% of the cost, so the cost = 460 ÷ 1.15 = Rs. 400. For a 25% gain, sell at 125% of 400 = Rs. 500. "
    "Trap: Rs. 575 adds 25% to the old selling price; gain is always counted on the cost. Family: profit and loss (2015 Q79, 2018 Q59, 2021 Q59, 2025 Q72 and Q89). Next: a loss on the first sale and a gain on the second.",
    calc="460/1.15*1.25")
add("K", A, "The present ages of a mother and her son are in the ratio 7 : 3 and add up to 50 years. After 5 years the ratio of their ages will be:",
    ["2 : 1", "7 : 3", "12 : 8", "5 : 2"],
    "The ratio has 7 + 3 = 10 parts, so one part = 5 years. The ages are 35 and 15. After 5 years they are 40 and 20, which is 2 : 1. "
    "Trap: 12 : 8 adds 5 to the ratio numbers, not to the ages. Family: ages (2025 Q52 and Q85). Next: the ratio some years ago.",
    nocalc=True)
add("K", A, "√0.0049 + √0.81 = ?",
    ["0.97", "0.16", "1.6", "0.907"],
    "√0.0049 = 0.07, because 0.07 × 0.07 = 0.0049. √0.81 = 0.9. The sum is 0.07 + 0.9 = 0.97. "
    "Rule: the root has half as many decimal places as the number (4 places become 2). Trap: 1.6 takes the first root as 0.7. Family: square roots (2025 Q99). Next: √0.0009 + √0.25 (0.53).",
    calc="0.0049**0.5+0.81**0.5")
add("O", A, "A and B can do a work in 12 days, and B and C can do it in 20 days. A, B and C together finish it in 10 days. A and C together will do it in:",
    ["15 days", "30 days", "16 days", "8 days"],
    "B's work in a day = (A + B) + (B + C) − (A + B + C) = 1/12 + 1/20 − 1/10 = (5 + 3 − 6)/60 = 1/30. "
    "A and C together = 1/10 − 1/30 = 2/30 = 1/15, so 15 days. Trap: 30 days is B working alone. Family: time and work (2015 Q56 and Q77, 2018 Q61, 2021 Q61, 2025 Q53 and Q73). Next: A alone or C alone from the same facts.",
    calc="1/(1/10-(1/12+1/20-1/10))")
add("N", A, "The digit in the units place of 3⁴⁷ is:",
    ["7", "3", "9", "1"],
    "The last digits of the powers of 3 repeat in a round of four: 3, 9, 7, 1. Divide the power by 4: 47 = 4 × 11 + 3, remainder 3. So take the third digit in the round, which is 7. "
    "The four past papers have not asked a units digit yet, but it belongs to number system, which came in every paper. Next: the units digit of a product such as 2¹⁵ × 7²⁰.",
    calc="3**47-10*(3**47//10)")
add("O", A, "In a caravan there are 60 hens, 35 goats and 6 camels with some keepers. If the total number of feet is 197 more than the number of heads, the number of keepers is:",
    ["14", "13", "28", "18"],
    "Let there be k keepers. Feet = 60 × 2 + 35 × 4 + 6 × 4 + 2k = 284 + 2k. Heads = 60 + 35 + 6 + k = 101 + k. "
    "Feet − heads = 183 + k = 197, so k = 14. Trap: 28 is the number of the keepers' feet. Family: heads and legs (2025 Q75). Next: the keepers given, find the camels.",
    calc="197-(284-101)")
add("K", A, "A man spends 35% of his income on rent and 40% on food, and saves the remaining Rs. 4,500. His income is:",
    ["Rs. 18,000", "Rs. 6,000", "Rs. 15,000", "Rs. 22,500"],
    "He spends 35 + 40 = 75%, so he saves 25%. 25% of the income = 4,500, so the income = 4,500 × 4 = Rs. 18,000. "
    "Trap: Rs. 6,000 treats 4,500 as 75% of the income. Family: percentage (2015 Q60, 2018 Q57 and Q58, 2021 Q57 and Q58, 2025 Q57 and Q58). Next: 40% of the remainder on food, not 40% of the income.",
    calc="4500/0.25")
add("O", A, "In a km race, A beats B by 28 metres in 7 seconds. Find A's time over the course.",
    ["4 min 3 sec.", "6 min 3 sec.", "8 min 2 sec.", "5 min 6 sec."],
    "When A finishes, B is 28 m behind and needs 7 seconds more. So B's speed = 28 ÷ 7 = 4 m/s. B takes 1,000 ÷ 4 = 250 seconds. A takes 7 seconds less: 243 seconds = 4 min 3 sec. "
    "Trap: 250 seconds (4 min 10 sec) is B's time. Next: A's speed, or the time of B.",
    nocalc=True, src="2025 Q60")
add("K", A, "Two numbers are in the ratio 5 : 8 and their L.C.M. is 240. Their H.C.F. is:",
    ["6", "40", "30", "13"],
    "Let the H.C.F. be h. The numbers are 5h and 8h, and since 5 and 8 have no common factor, the L.C.M. = 5 × 8 × h = 40h. 40h = 240 gives h = 6 (numbers 30 and 48). "
    "Trap: 40 is 5 × 8; 30 is the smaller number. Family: H.C.F. and L.C.M. (2015 Q51 and Q58, 2018 Q53 and Q82, 2021 Q52 and Q53, 2025 Q61 and Q79). Next: the H.C.F. given, find the L.C.M.",
    calc="240/40")
add("K", A, "Which of the following fractions gives a terminating decimal (a decimal that ends)?",
    ["7/80", "5/12", "4/21", "11/30"],
    "A fraction in lowest terms gives a decimal that ends only when its bottom number has no prime factor except 2 and 5. 80 = 2⁴ × 5, so 7/80 = 0.0875 ends. "
    "12, 21 and 30 all have the factor 3, so those decimals go on for ever. Family: real numbers (2015 Q52 and Q53). Next: after how many places the decimal ends.",
    nocalc=True)
add("K", A, "A runs 300 m in 48 seconds and B runs it in 60 seconds. In a 300 m race A beats B by:",
    ["60 m", "12 m", "75 m", "48 m"],
    "A finishes in 48 seconds. B's speed = 300 ÷ 60 = 5 m/s, so in 48 seconds B runs 240 m. A wins by 300 − 240 = 60 m. "
    "Shortcut: B still has 12 seconds to run, at 5 m/s: 12 × 5 = 60 m. Trap: 12 is the gap in seconds, not metres. Family: races (2025 Q60 and Q65). Next: how much start makes it a dead heat (60 m).",
    calc="300-300/60*48")
add("O", A, "A train 220 m long is running with a speed of 59 kmph. In what time will it pass a man who is running at 7 kmph in the direction opposite to that in which the train is going?",
    ["12 sec.", "15 sec.", "18 sec.", "14 sec."],
    "Opposite directions, so add the speeds: 59 + 7 = 66 km/h = 66 × 5/18 = 55/3 m/s. The train must cover its own length: 220 ÷ (55/3) = 12 seconds. "
    "Trap: 59 − 7 = 52 km/h is for the same direction. Next: the man runs in the same direction as the train.",
    calc="220/(66*5/18)", src="2025 Q82")
add("K", A, "A puts Rs. 6,000 in a business for 8 months. B puts in Rs. 4,000. If both get equal shares of the profit, B's money was used for:",
    ["12 months", "10 months", "8 months", "6 months"],
    "Profit is shared by money × months. Equal shares mean equal products: 6,000 × 8 = 4,000 × m, so m = 48,000 ÷ 4,000 = 12 months. "
    "Less money must stay longer. Family: partnership (2025 Q63 and Q81). Next: the shares are in the ratio 2 : 3 in place of equal.",
    calc="6000*8/4000")
add("K", A, "√72 + √32 = ?",
    ["10√2", "√104", "14√2", "20√2"],
    "√72 = √(36 × 2) = 6√2 and √32 = √(16 × 2) = 4√2. The sum is 10√2. "
    "Trap: √104 adds the numbers under the roots, which is never allowed. Family: surds and indices (2015 Q54, 2018 Q63 and Q65, 2021 Q63, 2025 Q76 and Q80). Next: √72 ÷ √32 (3/2).",
    nocalc=True)
add("O", A, "[(623 + 248)² − (623 − 248)²] ÷ (623 × 248) = ?",
    ["4", "2", "871", "375"],
    "(a + b)² − (a − b)² = 4ab for any two numbers. Divide by ab and only 4 is left. No multiplication is needed. "
    "Trap: 871 is a + b and 375 is a − b. Family: simplification (2015 Q55, 2018 Q55, 2021 Q55). Next: [(a + b)² + (a − b)²] ÷ (a² + b²) = 2.",
    calc="((623+248)**2-(623-248)**2)/(623*248)")
add("K", A, "A pipe can fill a tank in 20 hours and another pipe can empty it in 30 hours. Both are opened when the tank is empty. In how many hours will one-third of the tank be full?",
    ["20 hours", "60 hours", "10 hours", "12 hours"],
    "In one hour the tank gains 1/20 − 1/30 = 1/60. The full tank takes 60 hours, so one-third takes 60 ÷ 3 = 20 hours. "
    "Trap: 60 hours is for the whole tank; 12 hours adds the two rates as if both pipes were filling. Family: pipes and cisterns (2025 Q74 and Q91). Next: the emptying pipe is closed after some hours.",
    calc="(1/3)/(1/20-1/30)")
add("O", A, "The fourth proportional to 6, 14, 15 is:",
    ["35", "23", "30", "42"],
    "Four numbers are in proportion when 6 : 14 = 15 : x. So x = 14 × 15 ÷ 6 = 210 ÷ 6 = 35. "
    "Trap: 23 adds the gap (14 − 6 = 8) to 15. Family: ratio and proportion (2018 Q68, 2021 Q68, 2025 Q92). Next: the third proportional to 6 and 12 (24).",
    calc="14*15/6")
add("K", A, "A car covers a distance in 4 hours at 45 km/h. To cover the same distance in 3 hours, its speed must be:",
    ["60 km/h", "50 km/h", "55 km/h", "75 km/h"],
    "Distance = 45 × 4 = 180 km. New speed = 180 ÷ 3 = 60 km/h. "
    "The same distance in less time needs a higher speed: 45 × 4/3 = 60. Family: speed and time (2018 Q62, 2021 Q62, 2025 Q54 and Q64). Next: by what per cent must the speed go up (33⅓%).",
    calc="45*4/3")
add("K", A, "In a 200 m race A runs at 5 m/s and beats B by 40 m. By how many seconds does A beat B?",
    ["10 seconds", "8 seconds", "40 seconds", "12 seconds"],
    "A takes 200 ÷ 5 = 40 seconds. In 40 seconds B runs 200 − 40 = 160 m, so B's speed is 4 m/s. B needs 40 ÷ 4 = 10 seconds more to finish. "
    "Trap: 8 seconds divides the 40 m by A's speed; use B's speed, because B is the one still running. Family: races (2025 Q60 and Q65). Next: B's time for the race (50 seconds).",
    calc="40/(160/40)")
add("K", A, "A man drives to his office at 40 km/h and is 15 minutes late. At 60 km/h he is 15 minutes early. The distance to his office is:",
    ["60 km", "50 km", "30 km", "120 km"],
    "The gap between the two times is 15 + 15 = 30 minutes = ½ hour. d/40 − d/60 = d/120, so d/120 = ½ and d = 60 km. "
    "Check: 60 km takes 90 minutes at 40 km/h and 60 minutes at 60 km/h ✓. Trap: 30 km uses only 15 minutes as the gap. Family: speed and time (2018 Q62, 2021 Q62, 2025 Q54 and Q64). Next: the speed that brings him exactly on time (48 km/h).",
    calc="0.5/(1/40-1/60)")
add("K", A, "70% of a number is 90 more than 40% of the same number. The number is:",
    ["300", "270", "225", "360"],
    "The difference is 70% − 40% = 30% of the number. 30% of the number = 90, so the number = 90 × 100 ÷ 30 = 300. "
    "Check: 210 − 120 = 90 ✓. Trap: 225 takes 90 as 40% of the number. Family: percentage (2015 Q60, 2018 Q57 and Q58, 2021 Q57 and Q58, 2025 Q57 and Q58). Next: two different numbers whose percentages are equal.",
    calc="90/0.3")
add("N", A, "In what ratio must tea worth Rs. 180 per kg be mixed with tea worth Rs. 240 per kg so that the mixture is worth Rs. 200 per kg?",
    ["2 : 1", "1 : 2", "3 : 4", "3 : 1"],
    "Cross the differences: cheap : dear = (240 − 200) : (200 − 180) = 40 : 20 = 2 : 1. "
    "Check: 2 kg at 180 and 1 kg at 240 cost 600 for 3 kg, which is Rs. 200 a kg ✓. The mean 200 is nearer to 180, so more of the cheap tea is needed. "
    "Trap: 1 : 2 turns the ratio around. The four past papers have not asked a mixture sum yet, but it is a common arithmetic chapter. Next: how many kg of one kind to add to a given weight of the other.",
    nocalc=True)
add("K", A, "(0.86 × 0.86 − 0.14 × 0.14) ÷ 0.72 = ?",
    ["1", "0.72", "0.1", "1.72"],
    "Use a² − b² = (a + b)(a − b): (0.86 + 0.14)(0.86 − 0.14) = 1 × 0.72. Divide by 0.72 and the answer is 1. "
    "Trap: 0.72 stops before the division. Family: simplification (2015 Q55, 2018 Q55, 2021 Q55). Next: the same with a + b in the bottom.",
    calc="(0.86**2-0.14**2)/0.72")
add("K", A, "The compound interest on Rs. 6,000 for 2 years at 10% per annum is:",
    ["Rs. 1,260", "Rs. 1,200", "Rs. 1,320", "Rs. 660"],
    "Year 1: 10% of 6,000 = 600. Year 2: 10% of 6,600 = 660. Total = Rs. 1,260. "
    "Trap: Rs. 1,200 is the simple interest. The extra Rs. 60 is the interest on the first year's interest (10% of 600). Family: interest (2015 Q78, 2018 Q60, 2021 Q60, 2025 Q78 and Q90). Next: the amount after 2 years (Rs. 7,260).",
    calc="6000*(1.1**2-1)")
add("K", A, "0.00042 ÷ 0.07 is equal to:",
    ["6 × 10⁻³", "6 × 10⁻²", "6 × 10⁻⁴", "6 × 10⁻⁵"],
    "Move the decimal point two places in both numbers: 0.042 ÷ 7 = 0.006 = 6 × 10⁻³. "
    "Check: 0.006 × 0.07 = 0.00042 ✓. Trap: a wrong count of zeros gives the other powers. Family: decimals (2018 Q54 and Q56, 2021 Q54 and Q56). Next: 0.00042 × 0.07 in the same form (2.94 × 10⁻⁵).",
    nocalc=True)

# ============================================================ ALGEBRA (11)
add("O", G, "If α and β are the roots of a quadratic equation such that α + β = 16 and α − β = 6, then the equation is:",
    ["x² − 16x + 55 = 0", "x² + 16x + 55 = 0", "x² − 16x − 55 = 0", "x² − 16x + 96 = 0"],
    "Add the two: 2α = 22, so α = 11 and β = 5. The product is 55. Equation: x² − (sum)x + product = x² − 16x + 55 = 0. "
    "Trap: 96 is 16 × 6, not the product of the roots; the sign of the sum changes in the equation. Family: roots of a quadratic (2015 Q67 and Q70, 2018 Q64, 2021 Q64). Next: the sum and the product are given directly.",
    nocalc=True)
add("N", G, "If x + 1/x = 4, then the value of x² + 1/x² is:",
    ["14", "16", "18", "12"],
    "Square both sides: x² + 2 + 1/x² = 16, because 2 × x × 1/x = 2. So x² + 1/x² = 16 − 2 = 14. "
    "Trap: 16 forgets the middle 2, and 18 adds it. The four past papers have not asked this identity yet, but it is a very common algebra question. Next: x³ + 1/x³ = 4³ − 3 × 4 = 52.",
    calc="4**2-2")
add("K", G, "The product of any three consecutive natural numbers is always divisible by:",
    ["6", "9", "12", "8"],
    "Among three numbers in a row, at least one is even and exactly one is a multiple of 3. So the product is always divisible by 2 × 3 = 6. "
    "Test with the smallest case: 1 × 2 × 3 = 6, which is not divisible by 8, 9 or 12. Testing small numbers is the quickest way. Family: divisibility of expressions (2021 Q66). Next: n² + n is always divisible by 2.",
    nocalc=True)
add("K", G, "If a : b = 5 : 3, then (a² + b²) : (a² − b²) = ?",
    ["17 : 8", "8 : 2", "25 : 9", "8 : 17"],
    "Put a = 5 and b = 3: a² + b² = 25 + 9 = 34 and a² − b² = 25 − 9 = 16. 34 : 16 = 17 : 8. "
    "Trap: 8 : 2 is (a + b) : (a − b), without the squares. Family: ratio equations (2018 Q67, 2021 Q67). Next: (3a + 2b) : (3a − 2b) with the same ratio (7 : 3).",
    nocalc=True)
add("O", G, "When x³ + x² − kx + 9 is divided by x − 2, the remainder is k. The value of k is:",
    ["7", "21", "3", "10.5"],
    "The remainder on dividing by x − 2 is the value at x = 2: 8 + 4 − 2k + 9 = 21 − 2k. This equals k, so 3k = 21 and k = 7. "
    "Trap: 21 stops one step early; 10.5 takes the remainder as 0. Family: remainder theorem (2015 Q74 and Q75, 2018 Q66). Next: x − 2 is a factor, so the remainder is 0.",
    calc="21/3")
add("O", G, "The discriminant of the quadratic equation 5x² − 3x + 2 = 0 is:",
    ["−31", "49", "31", "−37"],
    "Discriminant = b² − 4ac = (−3)² − 4 × 5 × 2 = 9 − 40 = −31. It is negative, so the roots are not real. "
    "Trap: 49 adds 40 in place of subtracting it. Family: discriminant (2015 Q65, 2018 Q72, 2021 Q72). Next: the nature of the roots of the same equation.",
    calc="9-40")
add("O", G, "If the 4th and 9th terms of an A.P. are 19 and 44 respectively, then its 16th term is:",
    ["79", "84", "74", "80"],
    "From the 4th term to the 9th there are 5 steps: 5d = 44 − 19 = 25, so d = 5. The 16th term is 7 steps after the 9th: 44 + 7 × 5 = 79. "
    "You do not need the first term. Trap: 84 counts 8 steps. Family: terms of an A.P. (2015 Q63 and Q64, 2018 Q74 and Q76, 2021 Q74). Next: which term of the same A.P. is 104 (the 21st).",
    calc="44+7*5")
add("K", G, "For what value of k does the equation 3x² − 12x + k = 0 have equal roots?",
    ["12", "36", "4", "48"],
    "Equal roots mean b² − 4ac = 0: 144 − 12k = 0, so k = 12. "
    "Check: 3x² − 12x + 12 = 3(x − 2)², with both roots 2 ✓. Trap: 36 forgets to divide by a = 3. Family: discriminant (2015 Q65, 2018 Q72, 2021 Q72). Next: real and unequal roots need k less than 12.",
    calc="144/12")
add("K", G, "If the determinant |k, 6; 2, 4| is zero, then the value of k is (each pair of numbers is one row):",
    ["3", "12", "−3", "48"],
    "Determinant = k × 4 − 6 × 2 = 4k − 12. Put it equal to 0: 4k = 12 and k = 3. "
    "When the determinant is zero, one row is a multiple of the other: (3, 6) is 1½ times (2, 4). Trap: 12 forgets to divide by 4. Family: matrices and determinants (2018 Q69 and Q70, 2021 Q69 and Q70). Next: the determinant equals some other number.",
    calc="12/4")
add("K", G, "If one root of the equation x² − 13x + k = 0 is 4, then the other root is:",
    ["9", "36", "−9", "17"],
    "The sum of the roots = 13 (the middle number with its sign changed). So the other root = 13 − 4 = 9. "
    "There is no need to find k first. Trap: 36 is the value of k (4 × 9). Family: roots of a quadratic (2015 Q67 and Q70, 2018 Q64, 2021 Q64). Next: find k from the same facts.",
    calc="13-4")
add("K", G, "If A = [[2, 1], [3, 4]] and B = [[1, 5], [0, 2]] and A + X = B, then the matrix X is (each inner bracket is one row):",
    ["[[−1, 4], [−3, −2]]", "[[1, −4], [3, 2]]", "[[3, 6], [3, 6]]", "[[−1, 4], [3, −2]]"],
    "X = B − A. Subtract place by place: 1 − 2 = −1, 5 − 1 = 4, 0 − 3 = −3, 2 − 4 = −2. So X = [[−1, 4], [−3, −2]]. "
    "Trap: [[1, −4], [3, 2]] is A − B, with every sign reversed; [[3, 6], [3, 6]] is A + B. Family: matrices and determinants (2018 Q69 and Q70, 2021 Q69 and Q70). Next: 2A + X = B.",
    nocalc=True)

# ============================================================ MENSURATION (3)
add("K", M, "The top of a tower 50√3 m high is seen from a boat at an angle of elevation of 60°. The distance of the boat from the foot of the tower is:",
    ["50 m", "150 m", "100 m", "25√3 m"],
    "tan 60° = height ÷ distance, so √3 = 50√3 ÷ d and d = 50 m. "
    "Trap: 150 m multiplies by √3; 100 m is the slant distance from the boat to the top. Family: heights and distances (2021 Q86). Next: the angle is 30° (then the distance is 150 m).",
    calc="50")
add("O", M, "A solid metal cylinder of radius 12 cm and height 18 cm is melted and recast into spheres of radius 3 cm. The number of spheres is:",
    ["72", "96", "54", "24"],
    "Melting does not change the volume. Cylinder = π × 12 × 12 × 18 = 2,592π. One sphere = 4/3 × π × 3³ = 36π. Number = 2,592 ÷ 36 = 72. "
    "Trap: 96 takes the sphere as πr³ (27π); keep the 4/3. Family: melting and recasting (2015 Q90, 2018 Q86). Next: cones in place of spheres.",
    calc="12*12*18/36")
add("K", M, "A solid sphere of radius 5 cm is melted and made into a solid cone of base radius 5 cm. The height of the cone is:",
    ["20 cm", "15 cm", "10 cm", "5 cm"],
    "Volumes are equal: 4/3 πr³ = 1/3 πr²h. With the same radius this becomes h = 4r = 4 × 5 = 20 cm. "
    "Trap: 10 cm is the diameter of the sphere; 15 cm forgets that 4/3 ÷ 1/3 is 4, not 3. Family: melting and recasting (2015 Q90, 2018 Q86). Next: the sphere made into a cylinder of the same radius (h = 4r/3).",
    calc="4*5")

# ============================================================ STATISTICS & PROBABILITY (10)
add("O", S, "An urn has 6 white, 8 red and 10 black marbles, well mixed. The probability of drawing a white or a red marble is:",
    ["7/12", "5/12", "1/4", "1/3"],
    "White or red = 6 + 8 = 14 marbles out of 24. 14/24 = 7/12. Quick check: not black = 1 − 10/24 = 14/24 ✓. "
    "Trap: 5/12 is black; 1/4 is white only and 1/3 is red only. Family: balls in a bag (2015 Q98, 2018 Q85 and Q91, 2021 Q84). Next: neither white nor red.",
    calc="14/24")
add("N", S, "The mean of a set of data is 25 and its standard deviation is 4. The coefficient of variation is:",
    ["16%", "6.25%", "29%", "100%"],
    "Coefficient of variation = (standard deviation ÷ mean) × 100 = 4 ÷ 25 × 100 = 16%. It tells how spread out the data are compared with their mean, so two different sets can be compared. "
    "Trap: 6.25 is 25 ÷ 4, the wrong way round. The four past papers have not asked this term yet, but they ask variance and deviations. Next: which of two batsmen is more steady (the one with the smaller coefficient).",
    calc="4/25*100")
add("O", S, "The average of 25 numbers is 20. The average of the first 14 of them is 18 and that of the next 10 is 22. The last number is:",
    ["28", "20", "30", "24"],
    "Total of all = 25 × 20 = 500. First 14 = 14 × 18 = 252. Next 10 = 10 × 22 = 220. Last number = 500 − 252 − 220 = 28. "
    "Work with totals, never with averages of averages. Family: mean (2018 Q95 and Q96, 2021 Q95 and Q96). Next: the two groups share one number, so their totals add up to more than the whole.",
    calc="25*20-14*18-10*22")
add("K", S, "The mean of 8, 11, x, 16 and 20 is 14. The value of x is:",
    ["15", "14", "13", "17"],
    "Total = 5 × 14 = 70. The known numbers add up to 8 + 11 + 16 + 20 = 55. So x = 70 − 55 = 15. "
    "Trap: 14 only repeats the mean. Family: mean (2018 Q95 and Q96, 2021 Q95 and Q96). Next: the mean when x is taken out (55 ÷ 4 = 13.75).",
    calc="70-55")
add("K", S, "A number is chosen at random from 1 to 50. The probability that it is a multiple of 6 is:",
    ["4/25", "3/25", "9/50", "1/6"],
    "Multiples of 6 up to 50: 6, 12, 18, 24, 30, 36, 42, 48. That is 8 numbers. 8/50 = 4/25. "
    "Trap: 1/6 looks right, but 50 is not a multiple of 6, so count the numbers. Family: probability with numbers (2018 Q84, 2021 Q81 and Q85). Next: a multiple of both 2 and 3 is the same question in other words.",
    calc="8/50")
add("N", S, "The harmonic mean of 3 and 6 is:",
    ["4", "4.5", "3√2", "2"],
    "For two numbers, harmonic mean = 2ab ÷ (a + b) = 2 × 3 × 6 ÷ 9 = 36 ÷ 9 = 4. "
    "Trap: 4.5 is the arithmetic mean and 3√2 is the geometric mean. Always A.M. ≥ G.M. ≥ H.M. "
    "The past papers asked the geometric mean (2018 Q94, 2021 Q94) but not the harmonic mean, so it may come next. Next: the average speed for equal distances is also the harmonic mean of the two speeds.",
    calc="36/9")
add("K", S, "The numbers 8, 11, x + 1, x + 5, 22 and 25 are in rising order. If their median is 17, then x is:",
    ["14", "17", "11", "16"],
    "There are 6 numbers, so the median is the average of the 3rd and 4th: (x + 1 + x + 5) ÷ 2 = x + 3. x + 3 = 17 gives x = 14. "
    "Check: 8, 11, 15, 19, 22, 25, and (15 + 19) ÷ 2 = 17 ✓. Trap: 16 takes only the 3rd number as the median. Family: median and mode (2015 Q95, 2018 Q97 and Q98, 2021 Q100). Next: an odd count, where the middle number alone is the median.",
    calc="17-3")
add("O", S, "A single letter is chosen at random from the word COMMUNICATION. The probability that it is a vowel is:",
    ["6/13", "5/13", "7/13", "4/13"],
    "COMMUNICATION has 13 letters. The vowels are O, U, I, A, I, O: 6 letters. Probability = 6/13. "
    "Trap: 4/13 counts O, U, I and A once each; repeated letters count every time. Family: letters of a word (2018 Q89, 2021 Q89). Next: the probability of getting M (2/13).",
    calc="6/13")
add("K", S, "A bag has 18 balls. The probability of drawing a red ball is 2/9. The number of balls that are not red is:",
    ["14", "4", "7", "16"],
    "Red balls = 2/9 of 18 = 4. Not red = 18 − 4 = 14. Or directly: P(not red) = 7/9, and 7/9 of 18 = 14. "
    "Trap: 4 is the number of red balls. Family: balls in a bag (2015 Q98, 2018 Q85 and Q91, 2021 Q84). Next: how many red balls to add to make the probability 1/2 (10).",
    calc="18*7/9")
add("K", S, "The variance of a set of numbers is 9. If every number is multiplied by 2, the new variance is:",
    ["36", "18", "9", "81"],
    "Multiplying every number by 2 makes the standard deviation 2 times: 3 becomes 6. Variance is its square: 6² = 36. "
    "Short rule: the variance is multiplied by 2² = 4. Trap: 18 multiplies the variance only by 2. Family: dispersion (2018 Q99 and Q100, 2021 Q97 and Q99). Next: 5 is added to every number (the variance does not change).",
    calc="9*4")
