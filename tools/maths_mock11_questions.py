# Maths Mock 11 (5 Dec 2026): full-syllabus Maths paper, 50 questions, 45 min. User: "make a 50 question mock across
# the syllabus, same difficulty as 2021 and 2025, with the variations that get commonly asked". Composition agreed in
# chat: 25 Arithmetic, 11 Algebra, 5 Mensuration, 9 Statistics & Probability; every family of the map has a slot
# (divisibility 2, recurring decimals 2, partnership, mixtures, boats, averages, circle, coins, combinations...).
# Exact past questions: 2021 Q52, 2025 Q56, 2025 Q66, 2025 Q68. First option is the right one.

META = dict(
    paper="maths",
    title="ASO Maths Mock 11 (full syllabus, 50 marks)",
    hub_title="Maths Mock 11 · full syllabus, 50 marks",
    masthead="Maths M11",
    heading="Paper II (B) · Mathematics · Mock 11",
    tagline="50 questions, 50 marks, across the <b>whole syllabus</b>:<br>25 arithmetic, 11 algebra, 5 mensuration, 9 statistics and probability.<br>2021 and 2025 level, the <b>commonly asked variations</b>.",
    key="aso-maths-mock-2027-11",
    code="MA11",
    out="ASO-Maths-Mock-2027-11.html",
    minutes=45,
    seed=20261205,
    order="given",
    weights_note="Mix of the 2021 and 2025 papers (2018 at half weight): every family of the map has at least one slot.",
    date="5 Dec 2026",
    draw="hand-made from the family map (draw.py maths --n 50 --yw 2018=0.5,2021=1,2025=1 --seed 5122026 gave 25/11/4/10; counts reset by hand so that every family is asked once); four exact past questions (2021 Q52, 2025 Q56, 2025 Q66, 2025 Q68)",
    intro=[
        "This paper covers the whole Maths syllabus in one sitting. Arithmetic has 25 questions: divisibility, recurring decimals, "
        "HCF and LCM, remainders, work and pipes, speed, trains, boats, percentage, profit and loss, interest, partnership, mixtures, "
        "averages, ratio, ages, clocks, surds, indices and series. Algebra has 11, mensuration 5 and statistics with probability 9. "
        "Each question is worth one mark and a wrong answer costs a quarter mark.",
        "Four questions are real past questions word for word (2021 Q52, 2025 Q56, 2025 Q66, 2025 Q68). The others are the variations "
        "that come most often in competitive papers. Give each question about 50 seconds. Mark the hard ones and come back. "
        "Press Copy answers at the end to get a report you can paste into the chat.",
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
add(A, "1/(1·4) + 1/(4·7) + 1/(7·10) + 1/(10·13) = ?",
    ["4/13", "12/13", "3/13", "1/13"],
    "Each term 1/(a(a + 3)) = ⅓ × (1/a − 1/(a + 3)). The middle parts cancel: ⅓ × (1 − 1/13) = ⅓ × 12/13 = 4/13. "
    "Trap: 12/13 forgets the ⅓. Slot: 2018 and 2021 Q51 (telescoping series, here with gap 3). Next: 1/(n(n + 1)) sums.",
    calc="4/13")
add(A, "If the number 35x24 is divisible by 9, then the digit x is:",
    ["4", "3", "5", "6"],
    "A number is divisible by 9 when its digit sum is divisible by 9. 3 + 5 + x + 2 + 4 = 14 + x. The next multiple of 9 is 18, so x = 4. "
    "Check: 35424 ÷ 9 = 3936 ✓. Trap: 5 gives a digit sum of 19. Slot: divisibility rules. Next: the same number made divisible by 11.",
    calc="4")
add(A, "The smallest 3-digit number which is exactly divisible by 6 and 12 is:",
    ["108", "96", "84", "120"],
    "The LCM of 6 and 12 is 12. The smallest 3-digit multiple of 12 is 12 × 9 = 108. Trap: 96 is a multiple of 12 but has only two digits. "
    "Asked word for word in 2021 as Q52. Next: the greatest 3-digit number divisible by both (996).",
    src="2021 Q52", calc="108")
add(A, "The digit that must replace a in the number 7a4291 to make it divisible by 11 is:",
    ["6", "5", "7", "3"],
    "Add the digits at odd places from the right: 1 + 2 + a. Add the digits at even places: 9 + 4 + 7 = 20. The difference (3 + a) − 20 must be 0 or a multiple of 11. "
    "For a = 6 it is −11 ✓. Check: 764291 ÷ 11 = 69481 ✓. Trap: a = 5 gives −12. Slot: divisibility by 11. Next: the smallest number to add to make a given number divisible by 11.",
    calc="6")
add(A, "The fraction equal to the recurring decimal 0.4666… (that is 0.46 with the 6 repeating) is:",
    ["7/15", "47/100", "23/45", "14/33"],
    "Let x = 0.4666… Then 10x = 4.666… and 100x = 46.666… Subtract: 100x − 10x = 42, so x = 42/90 = 7/15. "
    "Trap: 47/100 treats it as a finite decimal. Slot: recurring decimals. Next: 0.2 followed by repeating 3.",
    calc="7/15")
add(A, "What is the least number that must be subtracted from 1672 so that the result is completely divisible by 17?",
    ["6", "7", "8", "4"],
    "17 × 98 = 1666 and 1672 − 1666 = 6, so the remainder is 6. Subtract 6. "
    "Asked word for word in 2025 as Q56. Next: the least number to add to make it divisible (11).",
    src="2025 Q56", calc="6")
add(A, "The value of 0.222… + 0.1818… (both decimals recurring) is:",
    ["40/99", "4/9", "20/99", "22/45"],
    "0.222… = 2/9 and 0.1818… = 18/99 = 2/11. The sum is 2/9 + 2/11 = (22 + 18)/99 = 40/99. "
    "Check: 0.2222 + 0.1818 = 0.4040 and 40/99 = 0.4040… ✓. Trap: 4/9 adds the tops and bottoms wrongly. Slot: recurring decimals. Next: 0.7 recurring minus 0.3 recurring (4/9).",
    calc="40/99")
add(A, "A can do a piece of work in 10 days. B is 25% more efficient than A. B alone can finish the same work in:",
    ["8 days", "12.5 days", "7.5 days", "6 days"],
    "A does 1/10 of the work a day. B is 25% more efficient, so B does 1/10 × 5/4 = 1/8 of the work a day. B needs 8 days. "
    "Check: efficiency and time are opposite: 5 : 4 in speed means 4 : 5 in days, and 10 × 4/5 = 8 ✓. Trap: 12.5 days is 10 × 5/4, which is the wrong way round. Slot: Q53 and Q73 type (efficiency). Next: A and B together (40/9 days).",
    calc="8")
add(A, "Two pipes can fill a tank in 15 hours and 20 hours. A third pipe can empty it in 30 hours. All three are opened together. The empty tank is full in:",
    ["12 hours", "10 hours", "15 hours", "8 hours"],
    "In one hour the three pipes do 1/15 + 1/20 − 1/30 = (4 + 3 − 2)/60 = 5/60 = 1/12 of the tank. So the tank fills in 12 hours. "
    "Trap: 10 hours forgets that the third pipe empties the tank. Slot: Q74, Q91 and Q97 type (pipes). Next: the third pipe is closed after 6 hours.",
    calc="12")
add(A, "A man covers a certain distance at 40 km/h. If his speed were 10 km/h more, he would take 2 hours less. The distance is:",
    ["400 km", "350 km", "450 km", "500 km"],
    "Distance d: d/40 − d/50 = 2. The left side is d × (5 − 4)/200 = d/200, so d = 400 km. "
    "Check: 400/40 = 10 h and 400/50 = 8 h, a gap of 2 h ✓. Trap: 20 km comes from 10 × 2, the speed gap times the time gap. Slot: Q54 and Q64 type (more speed, less time). Next: the original time (10 hours).",
    calc="400")
add(A, "A 150 m long train crosses a 250 m long platform in 20 seconds. The speed of the train is:",
    ["72 km/h", "54 km/h", "90 km/h", "60 km/h"],
    "To cross the platform the train covers its own length plus the platform: 150 + 250 = 400 m in 20 s. Speed = 20 m/s = 20 × 18/5 = 72 km/h. "
    "Trap: 150 m in 20 s gives 27 km/h. Slot: Q59 and Q82 type (trains). Next: the time to pass a man walking towards it.",
    calc="72")
add(A, "A boat goes 12 km/h in still water and the stream flows at 3 km/h. The boat goes 45 km downstream and returns. The total time is:",
    ["8 hours", "7 hours", "9 hours", "6 hours"],
    "Downstream speed = 12 + 3 = 15 km/h, so 45 km takes 3 h. Upstream speed = 12 − 3 = 9 km/h, so 45 km takes 5 h. Total 3 + 5 = 8 hours. "
    "Trap: 7 hours uses the still-water speed for both ways (90 ÷ 12 = 7.5). Slot: boats and streams. Next: the stream speed from the two times.",
    calc="8")
add(A, "If each side of a square is increased by 25%, find the percentage change in its area.",
    ["56.25%", "55.28%", "57.25%", "58.36%"],
    "New side = 1.25 times the old. New area = 1.25² = 1.5625 times the old, a rise of 56.25%. "
    "Asked word for word in 2025 as Q66. Next: the side decreased by 20% (area down 36%).",
    src="2025 Q66", calc="56.25")
add(A, "If 20% of A = 30% of B = 40% of C, then A : B : C is:",
    ["6 : 4 : 3", "2 : 3 : 4", "3 : 4 : 6", "4 : 3 : 2"],
    "Let each be k. Then A = 5k, B = 10k/3 and C = 5k/2. Multiply by 6/k: A : B : C = 30 : 20 : 15 = 6 : 4 : 3. "
    "Check: 20% of 6 = 1.2, 30% of 4 = 1.2, 40% of 3 = 1.2 ✓. Trap: 2 : 3 : 4 is the order of the percents, which gives the opposite ratio. Slot: Q58 and Q94 type (equal percents). Next: A : B when 25% of A = 40% of B (8 : 5).",
    nocalc=True)
add(A, "A dishonest shopkeeper sells at the cost price but uses a weight of 900 g in place of 1 kg. His gain percent is:",
    ["11.11%", "10%", "9%", "12.5%"],
    "For 900 g of goods he takes the price of 1,000 g. So on a cost of 900 he earns 1,000, a gain of 100. Gain % = 100/900 × 100 = 11.11%. "
    "Trap: 10% takes the 100 g gain on 1,000 g instead of on the 900 g he pays for. Slot: Q56 type (profit and loss). Next: a 800 g weight for 1 kg (25%).",
    calc="11.11")
add(A, "A sum of money at simple interest doubles itself in 5 years. In how many years will it become three times itself?",
    ["10 years", "15 years", "7.5 years", "12 years"],
    "The sum doubles, so the interest in 5 years equals the principal. Interest per year = P/5. To become 3P the interest must be 2P, which takes 2P ÷ (P/5) = 10 years. "
    "Trap: 15 counts the 5 years three times. Slot: Q60 and Q90 type (simple interest). Next: the rate per cent (20%).",
    calc="10")
add(A, "On a certain sum, the simple interest for 2 years at 8% a year is Rs. 400. The compound interest on the same sum at the same rate for 2 years is:",
    ["Rs. 416", "Rs. 400", "Rs. 432", "Rs. 408"],
    "SI = P × 8 × 2 ÷ 100 = 400, so P = Rs. 2,500. CI = 2,500 × (1.08² − 1) = 2,500 × 0.1664 = Rs. 416. "
    "Check: CI − SI = Rs. 16 = P × (8/100)² = 2,500 × 0.0064 ✓. Trap: Rs. 400 is the SI. Slot: Q60 type (CI and SI). Next: the CI − SI for 3 years.",
    calc="416")
add(A, "A invests Rs. 5,000 for 12 months and B invests Rs. 8,000 for 9 months. They earn a profit of Rs. 5,500. A's share is:",
    ["Rs. 2,500", "Rs. 3,000", "Rs. 2,750", "Rs. 2,200"],
    "Profit is shared in the ratio of money × time: A = 5,000 × 12 = 60,000 and B = 8,000 × 9 = 72,000. The ratio is 60 : 72 = 5 : 6. A gets 5/11 × 5,500 = Rs. 2,500. "
    "Trap: 5,000 : 8,000 ignores the months and gives Rs. 2,115. Slot: partnership. Next: B joins after 4 months.",
    calc="2500")
add(A, "How many kg of sugar at Rs. 42 per kg must be mixed with 20 kg of sugar at Rs. 30 per kg so that the mixture is worth Rs. 34 per kg?",
    ["10 kg", "40 kg", "20 kg", "15 kg"],
    "Alligation: dearer : cheaper = (34 − 30) : (42 − 34) = 4 : 8 = 1 : 2. The cheaper sugar is 20 kg, so the dearer sugar is 10 kg. "
    "Check: 20 × 30 + 10 × 42 = 1,020 for 30 kg, which is Rs. 34 a kg ✓. Trap: 40 kg turns the ratio the wrong way. Slot: mixtures and alligation. Next: milk and water mixtures.",
    calc="10")
add(A, "The average weight of 16 boys in a class is 50.25 kg and that of the remaining 8 boys is 45.15 kg. The average weight of all the boys in the class is:",
    ["48.55 kg", "47.55 kg", "48 kg", "49.25 kg"],
    "Total weight = 16 × 50.25 + 8 × 45.15 = 804 + 361.2 = 1165.2 kg. Number of boys = 24. Average = 1165.2 ÷ 24 = 48.55 kg. "
    "Asked word for word in 2025 as Q68. Next: a new boy joins and the average changes.",
    src="2025 Q68", calc="48.55")
add(A, "The mean proportional between 0.4 and 0.9 is:",
    ["0.6", "0.65", "0.36", "0.06"],
    "The mean proportional of a and b is √(a × b). Here √(0.4 × 0.9) = √0.36 = 0.6. "
    "Trap: 0.65 is the average of the two numbers. Slot: Q68 and Q92 type (proportion). Next: the fourth proportional to 4, 9, 12 (27).",
    calc="0.6")
add(A, "Four years ago the age of A was three times the age of B. If the sum of their present ages is 40 years, the present age of A is:",
    ["28 years", "30 years", "32 years", "26 years"],
    "Let B's present age be b, so A's is 40 − b. Four years ago: 40 − b − 4 = 3(b − 4), so 36 − b = 3b − 12 and 4b = 48, b = 12. A = 28. "
    "Check: four years ago A was 24 and B was 8, and 24 = 3 × 8 ✓. Trap: 12 is B's age. Slot: Q52 and Q85 type (ages). Next: the ratio of their ages after 8 years.",
    calc="28")
add(A, "A clock loses 5 minutes in every hour. It is set right at 7 a.m. What is the true time when the clock shows 6 p.m.?",
    ["7 p.m.", "6:55 p.m.", "7:55 p.m.", "8 p.m."],
    "In every true hour the clock shows only 55 minutes. From 7 a.m. to 6 p.m. the clock shows 11 hours = 660 minutes. True time = 660 × 60/55 = 720 minutes = 12 hours later, so 7 p.m. "
    "Trap: 6:55 p.m. adds the lost 5 minutes only once. Slot: Q55 and Q69 type (clocks). Next: when the clock is right again.",
    nocalc=True)
add(A, "If (5 + 2√3)/(7 + 4√3) = a + b√3, then the value of b is:",
    ["−6", "6", "11", "−11"],
    "Multiply top and bottom by (7 − 4√3): the bottom is 49 − 48 = 1. The top is (5 + 2√3)(7 − 4√3) = 35 − 20√3 + 14√3 − 24 = 11 − 6√3. So a = 11 and b = −6. "
    "Trap: 6 loses the minus sign. Slot: Q76 and Q86 type (rationalising). Next: the value of a + b (5).",
    calc="-6")
add(A, "The value of (2^(n+4) − 2 × 2^n) ÷ (2 × 2^(n+3)) is:",
    ["7/8", "1/8", "7/4", "5/8"],
    "Take 2ⁿ common. Top: 2ⁿ × (16 − 2) = 14 × 2ⁿ. Bottom: 2 × 2ⁿ × 8 = 16 × 2ⁿ. The ratio is 14/16 = 7/8, whatever n is. "
    "Trap: 1/8 cancels the wrong term. Slot: Q80 and Q93 type (laws of indices). Next: the same with 3ⁿ.",
    calc="7/8")

# ============================================================ ALGEBRA (11)
add(G, "The roots of the equation 3x² − kx + 12 = 0 are equal. The value of k is:",
    ["±12", "12", "±6", "±24"],
    "Equal roots need the discriminant b² − 4ac = 0. Here k² − 4 × 3 × 12 = k² − 144 = 0, so k = ±12. "
    "Trap: 12 forgets the negative root. Slot: Q72 type (discriminant). Next: the nature of the roots of x² + 4x + 5.",
    calc="12")
add(G, "If α and β are the roots of x² − 6x + 4 = 0, then the value of α² + β² is:",
    ["28", "20", "36", "32"],
    "α + β = 6 and αβ = 4. Then α² + β² = (α + β)² − 2αβ = 36 − 8 = 28. "
    "Trap: 32 adds 2αβ instead of taking it away. Slot: Q64 type (sum and product of roots). Next: α − β (2√5).",
    calc="28")
add(G, "The remainder when 2x³ − 3x² + x + 5 is divided by (2x − 1) is:",
    ["5", "11", "4", "7"],
    "Put 2x − 1 = 0, so x = 1/2. The remainder is 2 × 1/8 − 3 × 1/4 + 1/2 + 5 = 0.25 − 0.75 + 0.5 + 5 = 5. "
    "Trap: 11 is the value at x = 2. Slot: Q66 type (remainder theorem). Next: the value of k when (2x − 1) is a factor.",
    calc="2*(1/2)**3-3*(1/2)**2+1/2+5")
add(G, "The line 2x + 3y = 12 meets the two axes. The area of the triangle formed by the line and the axes is:",
    ["12 square units", "24 square units", "6 square units", "10 square units"],
    "Put y = 0: x = 6. Put x = 0: y = 4. The triangle has base 6 and height 4, so area = ½ × 6 × 4 = 12 square units. "
    "Trap: 24 forgets the ½. Slot: Q71 to Q73 type (linear equations in two variables). Next: the point where the line meets 3x − y = 5.",
    calc="0.5*6*4")
add(G, "The ratio of two numbers is 3 : 4. If 6 is added to each of them the ratio becomes 4 : 5. The larger number is:",
    ["24", "18", "30", "36"],
    "Let the numbers be 3k and 4k. Then (3k + 6)/(4k + 6) = 4/5, so 15k + 30 = 16k + 24 and k = 6. The numbers are 18 and 24. "
    "Check: 24/30 = 4/5 ✓. Trap: 18 is the smaller number. Slot: Q67 type (ratio equations). Next: the sum of the two numbers (42).",
    calc="24")
add(G, "Which of the following lists of numbers forms an A.P.?",
    ["√2, √8, √18, √32", "1/2, 1/3, 1/4, 1/5", "1, 4, 9, 16", "2, 4, 8, 16"],
    "Simplify: √2, 2√2, 3√2, 4√2. The gap is √2 every time, so it is an A.P. The others have gaps that change: −1/6, −1/12, … then 3, 5, 7, … then 2, 4, 8, …. "
    "Slot: Q74 type (which list is an A.P.). Next: a list of squares of odd numbers.",
    nocalc=True)
add(G, "The 5th term of an A.P. is 19 and the 9th term is 35. The 15th term is:",
    ["59", "55", "63", "51"],
    "a + 4d = 19 and a + 8d = 35. Subtract: 4d = 16, so d = 4 and a = 3. The 15th term is 3 + 14 × 4 = 59. "
    "Check: the 9th term is 3 + 8 × 4 = 35 ✓. Trap: 63 is the 16th term. Slot: Q74 to Q77 type (n-th term from two terms). Next: which term is 99 (25th).",
    calc="59")
add(G, "The sum of all natural numbers between 100 and 200 that are divisible by 9 is:",
    ["1,683", "1,584", "1,782", "1,638"],
    "The numbers are 108, 117, …, 198. Number of terms = (198 − 108)/9 + 1 = 11. Sum = 11/2 × (108 + 198) = 11 × 153 = 1,683. "
    "Trap: 1,782 uses 99 as a first term. Slot: Q75 to Q77 type (sum of an A.P.). Next: numbers divisible by both 6 and 9.",
    calc="11*153")
add(G, "If n(A) = 20, n(B) = 30 and n(A ∪ B) = 45, then n(A − B) is:",
    ["15", "5", "25", "10"],
    "n(A ∩ B) = n(A) + n(B) − n(A ∪ B) = 20 + 30 − 45 = 5. The part of A outside B is n(A) − n(A ∩ B) = 20 − 5 = 15. "
    "Trap: 5 is n(A ∩ B). Slot: Q78 and Q83 type (sets). Next: n(B − A) (25).",
    calc="20-5")
add(G, "The value of x for which the determinant |x, 3; 2x, 5| equals 8 is:",
    ["−8", "8", "2", "−2"],
    "The determinant is x × 5 − 3 × 2x = 5x − 6x = −x. Set −x = 8, so x = −8. "
    "Trap: 8 loses the minus sign. Slot: Q69 and Q70 type (value of a determinant). Next: when the matrix [[x, 3], [2x, 5]] is singular (x = 0).",
    calc="-8")
add(G, "If 5^(2x − 1) = 125^(x − 3), then x = ?",
    ["8", "4", "10", "6"],
    "Write 125 = 5³, so 125^(x − 3) = 5^(3x − 9). The bases are equal, so the powers are equal: 2x − 1 = 3x − 9 and x = 8. "
    "Check: 5¹⁵ on the left and 5¹⁵ on the right ✓. Trap: 4 comes from forgetting to multiply the −3 by 3. Slot: Q65 and Q67 type (indices equations). Next: 4^x = 8^(x − 1).",
    calc="8")

# ============================================================ MENSURATION (5)
add(M, "The area of a regular hexagon of side 4 cm is:",
    ["24√3 cm²", "16√3 cm²", "48√3 cm²", "12√3 cm²"],
    "A regular hexagon is made of 6 equilateral triangles. Each has area (√3/4) × 4² = 4√3. So the hexagon has 6 × 4√3 = 24√3 cm². "
    "Trap: 16√3 is only four of the six triangles, and 4√3 is one triangle. Slot: Q80 and Q84 type of 2015 (area of figures). Next: the perimeter of the hexagon (24 cm).",
    nocalc=True)
add(M, "Two tangents are drawn to a circle from a point 13 cm from the centre. The radius is 5 cm. The length of each tangent is:",
    ["12 cm", "8 cm", "10 cm", "18 cm"],
    "A tangent is at right angles to the radius at the touching point. So tangent² + 5² = 13², tangent² = 169 − 25 = 144 and the tangent = 12 cm. "
    "Trap: 8 subtracts 13 − 5. Slot: circle and tangents (2015 geometry block). Next: the angle between the two tangents.",
    calc="math.sqrt(13**2-5**2)")
add(M, "A cylindrical tank has a base diameter of 14 m and a height of 5 m. Its volume is: (take π = 22/7)",
    ["770 m³", "308 m³", "1,540 m³", "616 m³"],
    "Radius = 7 m. Volume = π r² h = 22/7 × 7 × 7 × 5 = 770 m³. "
    "Trap: 1,540 m³ uses the diameter 14 in place of the radius for one factor. Slot: Q87 and Q88 type (cone and cylinder). Next: the curved surface area (220 m²).",
    calc="22/7*7*7*5")
add(M, "Three metal cubes of edges 3 cm, 4 cm and 5 cm are melted and made into one cube. The edge of the new cube is:",
    ["6 cm", "5 cm", "7 cm", "12 cm"],
    "The volume stays the same: 27 + 64 + 125 = 216 cm³. The edge is the cube root of 216, which is 6 cm. "
    "Trap: 12 is 3 + 4 + 5. Slot: Q86 type (melting and recasting). Next: the surface area of the new cube (216 cm²).",
    calc="216**(1/3)")
add(M, "A kite flies at the end of a straight string 100 m long. The string makes an angle of 30° with the level ground. The height of the kite above the ground is:",
    ["50 m", "50√3 m", "100 m", "25 m"],
    "In the right triangle the string is the hypotenuse. Height = 100 × sin 30° = 100 × ½ = 50 m. "
    "Trap: 50√3 m is the ground distance, 100 × cos 30°. Slot: Q86 type (heights and distances). Next: a ladder 10 m long at 60° with the ground.",
    calc="100*math.sin(math.pi/6)")

# ============================================================ STATISTICS & PROBABILITY (9)
add(S, "Two dice are thrown together. The probability that the sum of the numbers is a multiple of 4 is:",
    ["1/4", "1/3", "5/18", "1/6"],
    "Sums that are multiples of 4: 4 (3 ways), 8 (5 ways) and 12 (1 way). That is 9 of 36 outcomes, so the probability is 9/36 = 1/4. "
    "Trap: 1/3 counts a sum of 6 or 9 as well. Slot: Q80 and Q92 type (two dice). Next: a sum of 9 (1/9).",
    calc="1/4")
add(S, "Three coins are tossed once. The probability of getting at most one head is:",
    ["1/2", "3/8", "1/4", "7/8"],
    "There are 8 outcomes. At most one head means no head (TTT) or exactly one head (HTT, THT, TTH): 4 outcomes. 4/8 = 1/2. "
    "Trap: 3/8 counts only the one-head cases. Slot: coin probability. Next: at least one tail (7/8).",
    calc="1/2")
add(S, "Two cards are drawn together from a well-shuffled pack of 52 cards. The probability that both are kings is:",
    ["1/221", "1/169", "1/26", "2/221"],
    "Ways to pick 2 of 52 cards = 52 × 51 ÷ 2 = 1,326. Ways to pick 2 of the 4 kings = 4 × 3 ÷ 2 = 6. Probability = 6/1,326 = 1/221. "
    "Trap: 1/169 is (1/13)², which puts the first card back before the second. Slot: probability with cards. Next: one king and one queen (8/663).",
    calc="1/221")
add(S, "A box has 6 good and 4 defective bulbs. Two bulbs are picked together at random. The probability that both are good is:",
    ["1/3", "3/5", "9/25", "1/2"],
    "Ways to pick 2 of 10 bulbs = 10 × 9 ÷ 2 = 45. Ways to pick 2 of 6 good bulbs = 6 × 5 ÷ 2 = 15. Probability = 15/45 = 1/3. "
    "Trap: 9/25 puts the first bulb back before the second. Slot: Q84 type (objects in a bag). Next: one good and one defective (8/15).",
    calc="1/3")
add(S, "A letter is chosen at random from the word SECONDARY. The probability that it is a vowel is:",
    ["1/3", "4/9", "2/9", "5/9"],
    "SECONDARY has 9 letters. The vowels are E, O, A, which is 3. The probability is 3/9 = 1/3. "
    "Trap: 4/9 counts Y as a vowel too. Slot: Q89 type (letters of a word). Next: a consonant from EDUCATION (4/9).",
    calc="1/3")
add(S, "A number is chosen at random from the numbers 1 to 40. The probability that it is a perfect square or a perfect cube is:",
    ["1/5", "9/40", "3/20", "1/4"],
    "Squares: 1, 4, 9, 16, 25, 36 is 6 numbers. Cubes: 1, 8, 27 is 3 numbers. The number 1 is in both, so remove one: 6 + 3 − 1 = 8. Probability = 8/40 = 1/5. "
    "Trap: 9/40 counts 1 twice. Slot: Q85 type (numbers chosen). Next: a prime number from 1 to 40 (3/10).",
    calc="1/5")
add(S, "The median of the data 7, 3, 12, 9, 5, 14, 10, 8 is:",
    ["8.5", "9", "8", "9.5"],
    "Arrange in order: 3, 5, 7, 8, 9, 10, 12, 14. There are 8 values, so the median is the mean of the 4th and 5th: (8 + 9)/2 = 8.5. "
    "Trap: 9 is the 5th value alone and 8 the 4th. Slot: Q97 and Q100 type (median). Next: the median of an odd number of values.",
    calc="8.5")
add(S, "The geometric mean of 3, 9 and 27 is:",
    ["9", "13", "27", "6"],
    "GM = (3 × 9 × 27)^(1/3) = 729^(1/3) = 9. Check: 3, 9, 27 are 3¹, 3², 3³, so the GM is 3² = 9, the middle one. "
    "Trap: 13 is the arithmetic mean, (3 + 9 + 27) ÷ 3. Slot: Q94 type (geometric mean). Next: the GM of 4 and 16 (8).",
    calc="9")
add(S, "The variance of the first 7 natural numbers 1, 2, 3, 4, 5, 6, 7 is:",
    ["4", "2", "7", "3.5"],
    "For the first n natural numbers the variance is (n² − 1)/12. For n = 7 it is (49 − 1)/12 = 4. "
    "Check: the mean is 4 and the squared deviations are 9, 4, 1, 0, 1, 4, 9, which add to 28. 28 ÷ 7 = 4 ✓. Trap: 2 is the standard deviation. Slot: Q99 and Q100 type (dispersion). Next: the standard deviation (2).",
    calc="(7**2-1)/12")
