# Maths Mock 09 (4 Dec 2026): full Maths paper on the 2021 distribution (17 Arithmetic, 14 Algebra,
# 3 Mensuration, 16 Statistics and Probability). User: "make a 50 question math mock". Moderate level, all new,
# 2021 booklet order. Exact past questions: 2021 Q69, Q73, Q91, Q99. First option is the right one.

META = dict(
    paper="maths",
    title="ASO Maths Mock 09 (2021 pattern, 50 marks)",
    hub_title="Maths Mock 09 · 2021 pattern, 50 marks",
    masthead="Maths M09",
    heading="Paper II (B) · Mathematics · Mock 09",
    tagline="50 questions, 50 marks, in the <b>2021 paper's mix</b>:<br>17 arithmetic, 14 algebra, 3 mensuration, 16 statistics and probability.<br>Moderate level, <b>all new</b>.",
    key="aso-maths-mock-2027-9",
    code="MA09",
    out="ASO-Maths-Mock-2027-9.html",
    minutes=45,
    seed=20261204,
    order="given",
    weights_note="Topic counts copy the 2021 paper (17 arithmetic, 14 algebra, 3 mensuration, 16 statistics and probability).",
    date="4 Dec 2026",
    draw="hand-made on the 2021 booklet order (17/14/3/16), seventh set on the 2021 mix; four exact 2021 questions (Q69, Q73, Q91, Q99)",
    intro=[
        "This is a full Maths paper on the 2021 plan, at the 2021 level: Class 10 ideas and one to three short steps. "
        "Arithmetic and statistics with probability make up two thirds of the paper, algebra a little over a quarter and "
        "mensuration only three questions. Each question is worth one mark and a wrong answer costs a quarter mark.",
        "Four questions are real 2021 questions word for word (Q69, Q73, Q91, Q99); the other 46 are new. Give each question "
        "about 50 seconds: if it needs more, mark it and come back. In the last five minutes, guess where you can cross out "
        "one option. Press Copy answers at the end to get a report you can paste into the chat.",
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
add(A, "The value of (3.6 × 0.25) ÷ 0.045 is:",
    ["20", "2", "200", "0.2"],
    "3.6 × 0.25 = 0.9. Then 0.9 ÷ 0.045 = 900 ÷ 45 = 20. Trap: 2 and 200 have the same digits with the point misplaced. "
    "Slot: Q54 of 2021 (decimals). Next: (0.48 × 0.15) ÷ 0.012.",
    calc="20")
add(A, "The smallest number that is exactly divisible by 12, 18 and 30 is:",
    ["180", "90", "360", "540"],
    "Write each as primes: 12 = 2²·3, 18 = 2·3², 30 = 2·3·5. Take the highest power of every prime: 2² × 3² × 5 = 180. "
    "Check: 180 ÷ 12 = 15, ÷ 18 = 10, ÷ 30 = 6. Trap: 90 is not divisible by 12. Slot: Q52 of 2021 (L.C.M.). Next: the smallest number that leaves remainder 5 with all three (185).",
    calc="180")
add(A, "If 40% of A is equal to 25% of B, then A : B is:",
    ["5 : 8", "8 : 5", "2 : 5", "4 : 25"],
    "40% of A = 25% of B, so 0.4A = 0.25B. Then A/B = 0.25/0.4 = 25/40 = 5/8. "
    "Check: take A = 5, B = 8: 40% of 5 = 2 and 25% of 8 = 2 ✓. Trap: 8 : 5 turns the ratio upside down. "
    "Slot: percentage and ratio (Q58 type). Next: if A is 20% more than B, A : B (= 6 : 5).",
    nocalc=True)
add(A, 'If x% of 250 added to 40% of 150 gives 120, then x = ?',
    ['24', '16', '20', '30'],
    '40% of 150 = 60. So x% of 250 must be 120 − 60 = 60. Then x/100 × 250 = 60 and x = 24. Check: 24% of 250 = 60 ✓. Trap: 20 divides 60 by 3 by habit. Slot: Q58 type (percent of numbers). Next: what percent of 150 is 36 (24%).',
    calc='24')
add(A, 'A cyclist covers 15 km in 50 minutes. His speed in km/h is:',
    ['18', '15', '20', '12.5'],
    '50 minutes = 5/6 hour. Speed = 15 ÷ 5/6 = 15 × 6/5 = 18 km/h. Check: in 60 minutes he covers 15 × 60/50 = 18 km ✓. Trap: 15 forgets to change minutes into hours. Slot: Q62 type (speed, distance, time). Next: the time to cover 24 km at that speed (80 minutes).',
    calc='18')
add(A, "A trader buys an article for Rs. 800 and sells it for Rs. 920. His profit percent is:",
    ["15%", "12%", "13.04%", "20%"],
    "Profit = 920 − 800 = Rs. 120. Profit percent = 120/800 × 100 = 15%. "
    "Rule: profit and loss percent are always taken on the cost price. Trap: 13.04% divides by the selling price. "
    "Slot: Q56 type (profit and loss). Next: the selling price for 25% profit on Rs. 800 (Rs. 1,000).",
    calc="15")
add(A, 'A trader gains 10% by selling an article for Rs. 1,320. To gain 25%, he must sell it for:',
    ['Rs. 1,500', 'Rs. 1,650', 'Rs. 1,400', 'Rs. 1,485'],
    'Cost price = 1,320 × 100 ÷ 110 = Rs. 1,200. Selling price for 25% gain = 1,200 × 125/100 = Rs. 1,500. Trap: Rs. 1,650 takes 25% of the selling price instead of the cost. Slot: Q56 type (profit on cost price). Next: the loss percent if sold at Rs. 1,080 (10%).',
    calc='1500')
add(A, "The ages of A and B are in the ratio 4 : 5 and the sum of their ages is 45 years. A's age is:",
    ['20 years', '25 years', '18 years', '16 years'],
    "The ratio has 4 + 5 = 9 parts, so one part = 45 ÷ 9 = 5 years. A = 4 × 5 = 20 years and B = 25. Trap: 25 is B's age. Slot: Q61 type (ages by ratio). Next: the ratio of their ages after 5 years (5 : 6).",
    calc='20')
add(A, 'A can do 1/3 of a work in 5 days and B can do 2/5 of the work in 10 days. How many days will A alone take to finish the whole work?',
    ['15 days', '25 days', '12 days', '10 days'],
    "A does 1/3 of the work in 5 days, so the whole work takes 5 × 3 = 15 days. (B does 2/5 in 10 days, so B needs 25 days for all.) Trap: 25 is B's time. Slot: Q60 type (part of work). Next: together they need 15 × 25 ÷ 40 = 9⅜ days.",
    calc='15')
add(A, 'A car covers 180 km in 3 hours 45 minutes. Its speed is:',
    ['48 km/h', '45 km/h', '60 km/h', '50 km/h'],
    '3 hours 45 minutes = 3¾ hours = 15/4 hours. Speed = 180 ÷ 15/4 = 180 × 4/15 = 48 km/h. Trap: 45 is a wrong split of 3.45 hours; 60 uses 3 hours only. Slot: Q62 type (speed, distance, time). Next: the distance in 2 h 30 min at that speed (120 km).',
    calc='48')
add(A, "A boat's speed upstream is 6 km/h and downstream is 10 km/h. The speed of the stream is:",
    ['2 km/h', '4 km/h', '8 km/h', '16 km/h'],
    "Stream = (downstream − upstream) ÷ 2 = (10 − 6) ÷ 2 = 2 km/h. (The boat in still water = (10 + 6) ÷ 2 = 8.) Trap: 4 forgets to halve; 8 is the boat's own speed. Slot: Q62 type (boats and streams). Next: the time for 30 km downstream (3 h).",
    calc='2')
add(A, "A and B invest Rs. 6,000 and Rs. 9,000 in a business. At the end of the year the profit is Rs. 1,500. A's share of the profit is:",
    ['Rs. 600', 'Rs. 900', 'Rs. 750', 'Rs. 500'],
    "The investments are in the ratio 6,000 : 9,000 = 2 : 3 for the same time. A gets 2/5 of Rs. 1,500 = Rs. 600 and B gets Rs. 900. Trap: Rs. 900 is B's share. Slot: Q65 type (partnership). Next: B joins after 6 months, so the ratio changes.",
    calc='600')
add(A, 'At what rate per cent per year will Rs. 2,000 earn a simple interest of Rs. 360 in 3 years?',
    ['6%', '8%', '5%', '9%'],
    'R = SI × 100 ÷ (P × T) = 360 × 100 ÷ (2,000 × 3) = 36,000 ÷ 6,000 = 6%. Check: 6% of 2,000 = 120 a year, and 3 years give 360 ✓. Trap: 9% uses T = 2. Slot: Q60 type (interest). Next: the time when SI is Rs. 240 (2 years).',
    calc='6')
add(A, "The average age of 11 players of a team is 25 years. When the coach is included, the average becomes 26 years. The coach's age is:",
    ['37 years', '36 years', '26 years', '38 years'],
    'Total age of 11 players = 11 × 25 = 275. Total with the coach (12 persons) = 12 × 26 = 312. Coach = 312 − 275 = 37 years. Trap: 26 is the new average. Slot: Q64 type (averages by totals). Next: the average if the coach were replaced by a 13-year-old.',
    calc='37')
add(A, 'A sum of Rs. 3,000 amounts to Rs. 3,720 in 3 years at simple interest. The rate of interest per year is:',
    ['8%', '6%', '7%', '9%'],
    'Interest = 3,720 − 3,000 = Rs. 720. Rate = 720 × 100 ÷ (3,000 × 3) = 8%. Trap: the amount includes the principal, so subtract it first to get the interest. Slot: Q60 type (amount and interest). Next: the amount after 5 years (Rs. 4,200).',
    calc='8')
add(A, 'A shopkeeper buys 12 pens for Rs. 80 and sells 10 pens for Rs. 80. His gain percent is:',
    ['20%', '10%', '25%', '16.67%'],
    "The cost of one pen is 80/12 = Rs. 6.67 and the selling price of one pen is 80/10 = Rs. 8. Gain = 8 − 6.67 = Rs. 1.33, and 1.33/6.67 × 100 = 20%. Trap: 16.67% divides 2 by 12. Slot: Q56 type (profit on a number of articles). Next: sells 8 for the cost of 10 (25%).",
    calc='20')
add(A, '√50 + √18 − √8 = ?',
    ['6√2', '5√2', '7√2', '4√2'],
    'Take out squares: √50 = 5√2, √18 = 3√2 and √8 = 2√2. So 5√2 + 3√2 − 2√2 = 6√2. Trap: 7√2 forgets the minus sign. Slot: Q63 type (surds). Next: √75 − √12 = 3√3.',
    nocalc=True)

# ============================================================ ALGEBRA (14)
add(G, "If the determinant |x+y, y; 3−x, 3| = |2, −1; 0, 3|, then the value of x and y is:",
    ["3, −1", "−3, −1", "−3, 1", "3, 1"],
    "Left: 3(x + y) − y(3 − x) = 3x + xy. Right: 6. So x(3 + y) = 6. Only x = 3, y = −1 gives 3 × 2 = 6. "
    "Slot: Q69 of 2021, asked word for word. Next: the value of x when the determinant |x, 2; 3, 4| = 2 (x = 2).",
    src="2021 Q69", nocalc=True)
add(G, "If a pair of linear equations is given by a₁x + b₁y + c₁ = 0 and a₂x + b₂y + c₂ = 0 where a₁/a₂ = b₁/b₂ ≠ c₁/c₂ then:",
    ["The pair of linear equation is inconsistent", "The pair of linear equation is consistent", "The pair of linear equation is independent", "The pair of linear equation is dependent"],
    "Parallel lines. They never meet, so there is no solution: inconsistent. "
    "Slot: Q73 of 2021, asked word for word. Next: the condition a₁/a₂ = b₁/b₂ = c₁/c₂ (dependent: infinitely many solutions).",
    src="2021 Q73", nocalc=True)
add(G, 'The quadratic equation whose roots are 2 and −3 is:',
    ['x² + x − 6 = 0', 'x² − x − 6 = 0', 'x² + x + 6 = 0', 'x² − 5x − 6 = 0'],
    'Sum of roots = 2 + (−3) = −1 and product = −6. The equation is x² − (sum)x + product = x² + x − 6 = 0. Check: (x − 2)(x + 3) = x² + x − 6 ✓. Trap: x² − x − 6 has the roots 3 and −2. Slot: Q64 type (roots and coefficients). Next: the equation with roots 1/2 and 1/3.',
    nocalc=True)
add(G, "The roots of x² − 9x + k = 0 differ by 3. The value of k is:",
    ["18", "20", "15", "24"],
    "Let the roots be a and a + 3. Their sum is 2a + 3 = 9, so a = 3 and the roots are 3 and 6. The product k = 3 × 6 = 18. "
    "Check: x² − 9x + 18 = (x − 3)(x − 6) ✓. Trap: 20 comes from the roots 4 and 5, whose difference is 1. Slot: Q64 type. Next: the roots differ by 1 (k = 20).",
    calc="18")
add(G, 'If a² + b² = 34 and a + b = 8, then ab = ?',
    ['15', '30', '12', '20'],
    '(a + b)² = a² + b² + 2ab, so 64 = 34 + 2ab and 2ab = 30, so ab = 15. Check: a and b are 5 and 3, and 25 + 9 = 34 ✓. Trap: 30 is 2ab. Slot: Q55 type (identities). Next: (a − b)² = 34 − 30 = 4.',
    calc='15')
add(G, 'If 4^x = 8^(x−1), then x = ?',
    ['3', '2', '1', '6'],
    'Write both as powers of 2: 4^x = 2^(2x) and 8^(x−1) = 2^(3x−3). So 2x = 3x − 3 and x = 3. Check: 4³ = 64 and 8² = 64 ✓. Trap: 2 is the base-4 power. Slot: Q57 type (indices). Next: 9^x = 27^(x−2) (x = 6).',
    calc='3')
add(G, 'The value of 1³ + 2³ + (−3)³ is:',
    ['−18', '−12', '18', '12'],
    '1 + 8 − 27 = −18. Shortcut: the numbers 1, 2 and −3 add to 0, and when a + b + c = 0, a³ + b³ + c³ = 3abc = 3 × 1 × 2 × (−3) = −18 ✓. Trap: 18 loses the sign. Slot: Q55 type (identities). Next: a³ + b³ + c³ when a + b + c = 0 and abc = 5 (15).',
    calc='-18')
add(G, "If 3x + 2y = 12 and 5x − 2y = 4, then the value of xy is:",
    ["6", "8", "12", "4"],
    "Add the equations: 8x = 16, so x = 2. Then 6 + 2y = 12 and y = 3. So xy = 6. "
    "Check: 5 × 2 − 2 × 3 = 4 ✓. Trap: 8 is the value of 8x; read xy, not x + y (5). Slot: Q71 of 2021 (pair of linear equations). Next: the value of x² + y² (13).",
    calc="6")
add(G, "The sum of two numbers is 20 and the sum of their squares is 232. Their product is:",
    ["84", "168", "116", "42"],
    "(a + b)² = a² + b² + 2ab, so 400 = 232 + 2ab and 2ab = 168. So ab = 84. "
    "Check: the numbers are 14 and 6 (sum 20, squares 196 + 36 = 232 ✓). Trap: 168 is 2ab. Slot: Q55 type. Next: the difference of the numbers (8).",
    calc="84")
add(G, 'How many terms are there in the A.P. 7, 13, 19, ..., 205?',
    ['34', '33', '35', '32'],
    'a = 7 and d = 6. The last term 205 = 7 + 6(n − 1), so 6(n − 1) = 198 and n − 1 = 33, so n = 34. Check: the 34th term is 7 + 33 × 6 = 205 ✓. Trap: 33 forgets the +1. Slot: Q74 to Q76 type. Next: the sum of these terms (3,604).',
    calc='34')
add(G, "The 8th term of an A.P. is 20. The sum of its first 15 terms is:",
    ["300", "150", "320", "280"],
    "S₁₅ = 15/2 × (a + 15th term). The 8th term is the middle one of 15 terms, and the middle term is the average, so S₁₅ = 15 × 20 = 300. "
    "Check by the formula: a + 7d = 20, and S₁₅ = 15/2 (2a + 14d) = 15(a + 7d) = 300 ✓. Trap: 150 halves it. Slot: Q77 type (sum of A.P.). Next: the sum of 9 terms when the 5th term is 12 (108).",
    calc="300")
add(G, 'In a class of 40 students, 25 like tea, 20 like coffee and 10 like both. The number of students who like neither is:',
    ['5', '10', '15', '0'],
    'Tea or coffee = 25 + 20 − 10 = 35. Neither = 40 − 35 = 5. Trap: 0 forgets that the 10 who like both were counted twice. Slot: Q78 of 2021 (sets, union and intersection). Next: the students who like only tea (15).',
    calc='5')
add(G, "If A = |1, 2; 3, 4|, then the determinant of the matrix 2A is:",
    ["−8", "−4", "4", "8"],
    "|A| = 1 × 4 − 2 × 3 = −2. In a 2 × 2 matrix, multiplying by 2 multiplies every entry by 2, so the determinant is multiplied by 2² = 4: |2A| = 4 × (−2) = −8. "
    "Check: 2A = |2, 4; 6, 8| and 16 − 24 = −8 ✓. Trap: −4 only doubles the determinant. Slot: Q69 and Q70 of 2021 (matrices). Next: |3A| = −18.",
    calc="-8")
add(G, 'The sum of the roots of 2x² − 8x + 5 = 0 is:',
    ['4', '−4', '5/2', '8'],
    'For ax² + bx + c = 0 the sum of the roots is −b/a = 8/2 = 4, and the product is c/a = 5/2. Trap: −4 forgets that −b is +8; 5/2 is the product. Slot: Q64 type (roots and coefficients). Next: the equation has real roots because 64 − 40 = 24 > 0.',
    calc='4')

# ============================================================ MENSURATION (3)
add(M, 'The volume of a cone of radius 3 cm and height 7 cm is (take π = 22/7):',
    ['66 cm³', '198 cm³', '132 cm³', '22 cm³'],
    'Volume = ⅓πr²h = ⅓ × 22/7 × 9 × 7 = 66 cm³. Trap: 198 forgets the ⅓ (that is the cylinder). Slot: Q85 to Q87 type (solids). Next: the volume of a hemisphere of radius 3 (56.57 ≈ 396/7).',
    calc='66')
add(M, "The ratio of the volumes of two spheres whose radii are in the ratio 2 : 3 is:",
    ["8 : 27", "4 : 9", "2 : 3", "6 : 9"],
    "Volume goes with the cube of the radius, so the ratio is 2³ : 3³ = 8 : 27. Trap: 4 : 9 is the ratio of surface areas (the square). "
    "Slot: Q86 type (sphere). Next: the ratio of their surface areas (4 : 9).",
    nocalc=True)
add(M, "The diagonal of a square is 10 cm. Its area is:",
    ["50 cm²", "100 cm²", "25 cm²", "70.7 cm²"],
    "For a square, area = diagonal² ÷ 2 = 100 ÷ 2 = 50 cm². Check: the side is 10/√2, and its square is 100/2 = 50 ✓. "
    "Trap: 100 forgets the ÷ 2. Slot: Q87 type (plane figures). Next: the diagonal of a square of side 6 cm (6√2).",
    calc="50")

# ============================================================ STATISTICS AND PROBABILITY (16)
add(S, "A and B are two independent events such that P(A ∪ B′) = 0.8, and P(A) = 0.3, then P(B) = ?",
    ["2/7", "2/3", "3/8", "1/8"],
    "For independent events: P(A ∪ B′) = 0.3 + 0.7 × P(B′) = 0.8. So P(B′) = 5/7 and P(B) = 2/7. "
    "Slot: Q91 of 2021, asked word for word. Next: P(A′ ∪ B) when P(A) = 0.4 and P(B) = 0.5.",
    src="2021 Q91", calc="2/7")
add(S, "Find out the algebraic sum of deviation of a set of P values from their mean:",
    ["0", "P − 1", "P", "P + 1"],
    "Always 0. The mean is the balancing point, so deviations above it cancel those below it. "
    "Slot: Q99 of 2021, asked word for word. Next: the sum of squares of deviations (it is least about the mean, and never negative).",
    src="2021 Q99", nocalc=True)
add(S, "The mean of 5 numbers is 20. When one number is removed, the mean of the remaining four becomes 18. The number removed is:",
    ["28", "38", "18", "22"],
    "Total of five = 5 × 20 = 100. Total of four = 4 × 18 = 72. The number removed = 100 − 72 = 28. "
    "Trap: 38 is 20 + 18; 18 repeats the new mean. Slot: Q95 of 2021 (averages by totals). Next: the number added to raise a mean of 10 over 6 numbers to 12 (22).",
    calc="28")
add(S, 'The median of the data 4, 8, 15, 21, 10, 6 is:',
    ['9', '10', '12.5', '8'],
    'Sort: 4, 6, 8, 10, 15, 21. There are 6 values, so the median is the mean of the 3rd and 4th: (8 + 10) ÷ 2 = 9. Trap: 12.5 is the mean of the unsorted middle pair (15 and 10). Slot: Q100 type (median). Next: the median after adding the value 30 (10).',
    calc='9')
add(S, 'The mean of the four numbers 3, 5, x and 9 is 6. The value of x is:',
    ['7', '6', '8', '5'],
    'Total = 4 × 6 = 24. The known numbers add to 17, so x = 24 − 17 = 7. Check: (3 + 5 + 7 + 9) ÷ 4 = 6 ✓. Trap: 6 repeats the mean. Slot: Q95 type (mean). Next: the median of the four numbers (6).',
    calc='7')
add(S, "The range of the data 14, 9, 21, 17, 5 is:",
    ["16", "21", "5", "13"],
    "Range = greatest value − smallest value = 21 − 5 = 16. Trap: 21 and 5 are the ends, not the range. "
    "Slot: Q96 type (measures of spread). Next: the range after adding 30 to the data (still 16, if the new value is not an extreme).",
    calc="16")
add(S, 'One card is drawn from a well-shuffled pack of 52 cards. The probability that it is a black card or a king is:',
    ['7/13', '1/2', '15/26', '4/13'],
    'Black cards: 26. Kings: 4, of which 2 are black and already counted. So the cards = 26 + 4 − 2 = 28. P = 28/52 = 7/13. Trap: 15/26 counts all 4 kings on top of the 26. Slot: Q84 and Q92 type (cards). Next: a red card or a queen.',
    calc='7/13')
add(S, 'A coin is tossed four times. The probability of getting exactly two heads is:',
    ['3/8', '1/4', '1/2', '5/16'],
    'There are 2⁴ = 16 equally likely outcomes. The outcomes with exactly two heads number 4C2 = 6 (HHTT, HTHT, HTTH, THHT, THTH, TTHH). P = 6/16 = 3/8. Trap: 1/4 counts only 4 outcomes. Slot: Q84 type (coins). Next: at least one head (15/16).',
    calc='3/8')
add(S, "A bag has 5 red, 3 blue and 2 green balls. One ball is drawn at random. The probability that it is not blue is:",
    ["7/10", "3/10", "1/2", "3/7"],
    "Total = 10 balls. Not blue = 5 + 2 = 7. P = 7/10. Shortcut: 1 − 3/10. Trap: 3/10 is the chance of blue. "
    "Slot: Q84 of 2021 (marbles in a bag). Next: P(red or green) = 7/10.",
    calc="7/10")
add(S, 'Two dice are thrown together. The probability that the numbers on them differ by 2 is:',
    ['2/9', '1/6', '5/18', '1/9'],
    'The pairs: (1, 3), (3, 1), (2, 4), (4, 2), (3, 5), (5, 3), (4, 6), (6, 4) = 8 outcomes of 36. P = 8/36 = 2/9. Trap: 1/6 is the chance of a doublet (equal numbers). Slot: Q92 type (dice). Next: the numbers differ by 1 (10/36 = 5/18).',
    calc='2/9')
add(S, 'A die is thrown once. The probability of getting a number greater than 4 or less than 3 is:',
    ['2/3', '1/3', '1/2', '5/6'],
    'Numbers greater than 4: 5 and 6. Numbers less than 3: 1 and 2. Together 4 numbers, so P = 4/6 = 2/3. Trap: 1/3 counts only one of the two groups. Slot: Q92 of 2021 (one die). Next: a number that is neither (3 and 4: 1/3).',
    calc='2/3')
add(S, 'A ticket is drawn at random from 20 tickets numbered 1 to 20. The probability that its number is a multiple of 4 is:',
    ['1/4', '1/5', '3/10', '1/2'],
    'Multiples of 4 up to 20: 4, 8, 12, 16, 20 = 5 numbers. P = 5/20 = 1/4. Trap: 1/5 counts only 4 multiples (it stops at 16). Slot: Q92 type (numbers). Next: not a multiple of 4 (3/4).',
    calc='1/4')
add(S, "The mean of the data x: 2, 4, 6 with frequencies f: 3, 4, 3 respectively is:",
    ["4", "3.5", "4.5", "12"],
    "Mean = Σfx ÷ Σf = (2×3 + 4×4 + 6×3) ÷ (3 + 4 + 3) = (6 + 16 + 18) ÷ 10 = 40 ÷ 10 = 4. "
    "Trap: 12 is the plain sum of 2 + 4 + 6, which ignores the frequencies. Slot: Q100 type (mean from a table). Next: the mean when the frequencies are 1, 4, 5 (4.8).",
    calc="4")
add(S, "The mean of a data set is 30 and its standard deviation is 6. The coefficient of variation is:",
    ["20%", "5%", "180%", "36%"],
    "Coefficient of variation = (standard deviation ÷ mean) × 100 = 6/30 × 100 = 20%. "
    "Trap: 5% turns the fraction upside down. Slot: Q96 type (measures of spread). Next: which of two sets is more consistent (the one with the smaller CV).",
    calc="20")
add(S, 'If 5 is added to every one of a set of observations, the standard deviation of the set:',
    ['remains the same', 'increases by 5', 'becomes 5 times', 'becomes 0'],
    'Standard deviation measures how far the values spread from their mean. Adding 5 to every value moves the mean by 5 as well, so every deviation stays the same and the SD is unchanged. (Multiplying by 5 would multiply the SD by 5.) Slot: Q96 type (spread). Next: the SD after multiplying every value by 3.',
    nocalc=True)
add(S, 'A two-digit number is chosen at random. The probability that it is a multiple of 11 is:',
    ['1/10', '1/9', '1/11', '2/15'],
    'Two-digit numbers run from 10 to 99: 90 numbers. Multiples of 11 among them: 11, 22, ..., 99 = 9 numbers. P = 9/90 = 1/10. Trap: 1/9 divides by 81 or counts 10 numbers. Slot: Q92 type (numbers). Next: a multiple of 7 (13/90).',
    calc='1/10')
