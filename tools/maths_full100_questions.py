# Maths Mock 10 (4 Dec 2026): a 100-question Maths paper covering every family of the syllabus (Arithmetic, Algebra,
# Mensuration, Statistics and Probability). User: "100 question math mock, cover every type of question from the syllabus,
# variation, questions that might come, commonly asked in similar-difficulty exams, do research". Plan: drawn with
# draw.py maths --n 100 --seed 4120261 (53/20/7/20), then counts set by hand to 57/20/8/15 so that every family in the
# map appears at least once, plus divisibility rules, recurring decimals, calendar, alligation, unit digit and boats.
# Exact past questions: 2021 Q93, 2025 Q57, 2021 Q67, 2021 Q87. First option is the right one.

META = dict(
    paper="maths",
    title="ASO Maths Mock 10 (full syllabus, 100 marks)",
    hub_title="Maths Mock 10 · full syllabus, 100 questions",
    masthead="Maths M10",
    heading="Paper II (B) · Mathematics · Mock 10",
    tagline="100 questions, <b>every family of the syllabus</b>:<br>57 arithmetic, 20 algebra, 8 mensuration, 15 statistics and probability.<br>Easy, moderate and a few hard, <b>all new</b> except four exact past questions.",
    key="aso-maths-mock-2027-10",
    code="MA10",
    out="ASO-Maths-Mock-2027-10.html",
    minutes=90,
    seed=4120261,
    order="given",
    weights_note="Plan drawn by draw.py maths --n 100 --seed 4120261, counts then set by hand so that every family of the map is asked at least once.",
    date="4 Dec 2026",
    draw="draw.py maths --n 100 --seed 4120261 (53/20/7/20), set by hand to 57/20/8/15 for full family coverage; four exact past questions (2021 Q93, 2025 Q57, 2021 Q67, 2021 Q87)",
    intro=[
        "This is a full-syllabus Maths paper of 100 questions. It is built from every question family that the 2015, 2018, 2021 and 2025 papers "
        "asked, and it also covers the standard types that this kind of Class 10 level exam is known for: divisibility rules, recurring decimals, "
        "remainders, successive discounts, alligation, calendar and clocks, boats and streams, probability, grouped data and quartiles. "
        "Each question is worth one mark and a wrong answer costs a quarter mark.",
        "Some questions are easy, most are moderate and a few take two or three steps, like the 2025 paper. Four questions are real past questions "
        "word for word (2021 Q93, 2021 Q67, 2021 Q87 and 2025 Q57). Give each question about 50 seconds. If it needs more, mark it and come back. "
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

# ============================================================ ARITHMETIC (57)
# --- number system: divisibility, remainders, recurring decimals, roots
add(A, "If the five-digit number 5678x is divisible by 9, then the digit x is:",
    ["1", "3", "7", "0"],
    "A number is divisible by 9 when the sum of its digits is divisible by 9. The digits 5 + 6 + 7 + 8 = 26, and 26 + x must be a multiple of 9. The next multiple of 9 after 26 is 27, so x = 1. Check: 56781 ÷ 9 = 6309 ✓. Trap: x = 0 gives 26, which is not a multiple of 9. Family: number system (divisibility, 2025 Q100). Next: 4x72 divisible by 3 and 9 together.",
    calc="1")
add(A, "If the number 47x32 is divisible by 11, then the digit x is:",
    ["4", "7", "0", "9"],
    "Rule for 11: take the digits from the right, add the 1st, 3rd, 5th and subtract the 2nd and 4th. The result must be 0 or a multiple of 11. Here (2 + x + 4) − (3 + 7) = x − 4. For x − 4 to be 0, x = 4. Check: 47432 ÷ 11 = 4312 ✓. Trap: 7 comes from adding all the digits. Family: number system (divisibility by 11). Next: 8x419 divisible by 11.",
    calc="4")
add(A, "The least number which, when divided by 12, 16 and 18, leaves a remainder of 3 in each case, is:",
    ["147", "144", "150", "435"],
    "The number is a multiple of the L.C.M. plus 3. L.C.M. of 12, 16 and 18: 12 = 2²·3, 16 = 2⁴, 18 = 2·3², so L.C.M. = 2⁴ × 3² = 144. The least number = 144 + 3 = 147. Trap: 144 itself is divisible, with remainder 0. Family: number system (least number with the same remainder, 2025 Q70 and 2018 Q82). Next: the greatest four-digit number that leaves remainder 3 with 12, 16 and 18 (9,987).",
    calc="147")
add(A, "A number when divided successively by 4 and 5 leaves remainders 1 and 4 respectively. When it is divided by 20 the remainder will be:",
    ["17", "9", "13", "1"],
    "Let the quotient after dividing by 4 and then by 5 be q. The number = 4 × (5q + 4) + 1 = 20q + 17. So the remainder on division by 20 is 17. Check with q = 0: 17 ÷ 4 = 4 remainder 1, then 4 ÷ 5 = 0 remainder 4 ✓. Trap: adding the remainders gives 5. Family: number system (successive division, 2025 Q70). Next: divide by 3 and 7 with remainders 2 and 5.",
    calc="17")
add(A, "The least number that must be subtracted from 1,672 so that the result is exactly divisible by 17 is:",
    ["6", "11", "4", "9"],
    "Divide: 17 × 98 = 1,666 and 1,672 − 1,666 = 6, so the remainder is 6. Subtracting the remainder gives a multiple of 17. Trap: 11 is 17 − 6, which is the number to add. Family: number system (least number to subtract, 2025 Q56). Next: the least number to add to 1,672 to make it divisible by 17 (11).",
    calc="6")
add(A, "The smallest number that must be added to 3,500 to make it a perfect square is:",
    ["100", "19", "81", "64"],
    "59² = 3,481 is below 3,500 and 60² = 3,600 is above it. So the next perfect square is 3,600 and the number to add is 3,600 − 3,500 = 100. Trap: 19 is 3,500 − 3,481, which is what you subtract. Family: square roots (2025 Q99). Next: the least number to subtract from 3,500 to get a perfect square (19).",
    calc="100")
add(A, "0.4666... (that is, 0.4 followed by endless 6s) written as a fraction in the simplest form is:",
    ["7/15", "14/30", "47/99", "23/50"],
    "Let x = 0.4666... Then 10x = 4.666... and 100x = 46.666... Subtract: 100x − 10x = 46.666... − 4.666... = 42, so 90x = 42 and x = 42/90 = 7/15. Check: 7 ÷ 15 = 0.4666... ✓. Trap: 47/99 treats 47 as the repeating block. Family: recurring decimals (2018 Q56, 2021 Q56). Next: 0.1(35) with the bar over two digits.",
    nocalc=True)
add(A, "The value of 0.272727... + 0.363636... (both repeating) is:",
    ["7/11", "0.63", "63/100", "9/11"],
    "A two-digit repeating block ab becomes ab/99. So 0.2727... = 27/99 = 3/11 and 0.3636... = 36/99 = 4/11. Their sum is 7/11 = 0.6363... Trap: 0.63 and 63/100 stop the decimal. Family: recurring decimals (2021 Q56, 2018 Q56). Next: 0.(63) + 0.(37) + 0.(80).",
    nocalc=True)
add(A, "The unit digit of 7⁴⁵ is:",
    ["7", "1", "9", "3"],
    "Powers of 7 end in 7, 9, 3, 1 and then repeat every 4 powers. 45 ÷ 4 leaves remainder 1, so 7⁴⁵ ends like 7¹, which is 7. Trap: 1 is the digit of 7⁴ and 7⁴⁴. Family: number system (cyclic last digits). Next: the unit digit of 3²⁰²⁶ (9).",
    calc="7")
add(A, "What is the sum of two consecutive even numbers, the difference of whose squares is 84?",
    ["42", "34", "38", "46"],
    "(n + 2)² − n² = 4n + 4 = 84, so n = 20. The numbers are 20 and 22 and their sum is 42. Slot: 2021 Q93 and 2025 Q71, asked word for word. Next: three consecutive odd numbers whose sum is 69 (21, 23, 25).",
    src="2021 Q93", calc="42")
# --- HCF and LCM
add(A, 'The greatest number that divides 60, 84 and 108 and leaves the same remainder in each case is:',
    ['24', '12', '36', '48'],
    'When the same remainder is left, the number divides the differences between the numbers. 84 − 60 = 24 and 108 − 84 = 24. The greatest number that divides 24 and 24 is 24. Check: 60 = 2 × 24 + 12, 84 = 3 × 24 + 12 and 108 = 4 × 24 + 12 ✓. Trap: 12 is the remainder, not the divisor. Family: H.C.F. (same remainder). Next: the same for 91, 133 and 175 (42).',
    calc='24')
add(A, 'The H.C.F. of 4/9, 10/27 and 16/45 is:',
    ['2/135', '2/9', '40/3', '4/135'],
    'H.C.F. of fractions = H.C.F. of the numerators ÷ L.C.M. of the denominators. H.C.F. of 4, 10, 16 is 2. L.C.M. of 9, 27, 45 is 135 (27 = 3³ and 45 = 3² × 5). So the H.C.F. is 2/135. Trap: 40/3 is the L.C.M. of the top over the H.C.F. of the bottom (the L.C.M. rule). Family: H.C.F. of fractions (2018 Q53, 2021 Q53). Next: the L.C.M. of the same three fractions (80/9).',
    nocalc=True)
add(A, "Three bells ring at intervals of 12, 15 and 20 minutes. They ring together at 8:00 a.m. At what time will they next ring together?",
    ["9:00 a.m.", "8:30 a.m.", "8:45 a.m.", "10:00 a.m."],
    "They ring together after the L.C.M. of 12, 15 and 20 minutes. 12 = 2²·3, 15 = 3·5, 20 = 2²·5, so L.C.M. = 2² × 3 × 5 = 60 minutes. 8:00 a.m. + 60 minutes = 9:00 a.m. Trap: 30 minutes is the L.C.M. of 10 and 15, which are not the intervals. Family: L.C.M. (together again, 2025 Q61). Next: how many times they ring together in 6 hours.",
    nocalc=True)
add(A, "The biggest tape that can measure exactly 3 m 60 cm, 5 m 40 cm and 7 m 20 cm is:",
    ["180 cm", "90 cm", "120 cm", "360 cm"],
    "Change to centimetres: 360, 540 and 720. The biggest measure is the H.C.F. 360 = 2³·3²·5, 540 = 2²·3³·5, 720 = 2⁴·3²·5, and the common part is 2² × 3² × 5 = 180. Trap: 360 divides the first length only. Family: H.C.F. (largest measure, 2025 Q84). Next: how many such tapes fit each length (2, 3 and 4).",
    calc="180")
add(A, "The ratio of two numbers is 3 : 4 and their L.C.M. is 48. The sum of the two numbers is:",
    ["28", "21", "56", "35"],
    "Let the numbers be 3x and 4x. Their L.C.M. is 12x (3 and 4 have no common factor), so 12x = 48 and x = 4. The numbers are 12 and 16, and their sum is 28. Trap: 48 is the L.C.M. itself. Family: H.C.F. and L.C.M. (numbers from a ratio, 2025 Q79). Next: the same with H.C.F. 6 and ratio 3 : 4.",
    calc="28")
add(A, "If the H.C.F. of 96 and 404 is 4, then their L.C.M. is:",
    ["9,696", "38,784", "2,424", "4,848"],
    "For two numbers, the product = H.C.F. × L.C.M. So L.C.M. = (96 × 404) ÷ 4 = 38,784 ÷ 4 = 9,696. Trap: 38,784 is the product. Family: real numbers (2015: H.C.F. × L.C.M. = product). Next: Euclid's division on 404 and 96.",
    calc="9696")
# --- series and simplification
add(A, '1/(1·3) + 1/(3·5) + 1/(5·7) + ... + 1/(19·21) = ?',
    ['10/21', '20/21', '1/21', '9/21'],
    'Each term is 1/2 × (1/a − 1/b), because the gap is 2. The sum telescopes: 1/2 × (1 − 1/21) = 1/2 × 20/21 = 10/21. Trap: 20/21 forgets the 1/2. Family: series of fractions (2021 Q51 had the same pattern up to 7·9). Next: the gap-4 series 1/(1·5) + 1/(5·9) + ... .',
    calc='10/21')
add(A, 'The value of 12 + 18 ÷ 3 of 2 is:',
    ['15', '18', '14', '21'],
    "In BODMAS, 'of' is worked out first: 3 of 2 = 3 × 2 = 6. Then division: 18 ÷ 6 = 3. Then addition: 12 + 3 = 15. Trap: 18 comes from doing 18 ÷ 3 = 6 first, then 6 × 2 = 12 and 12 + 6 = 18; 'of' must be solved before the division. Family: simplification (BODMAS). Next: 20 − 12 ÷ 4 of 3 (19).",
    calc='15')
add(A, 'The cube root of 0.000125 is:',
    ['0.05', '0.5', '0.005', '0.025'],
    '0.000125 = 125/1,000,000. The cube root of 125 is 5 and the cube root of 1,000,000 is 100. So the cube root = 5/100 = 0.05. Check: 0.05 × 0.05 × 0.05 = 0.000125 ✓. Trap: 0.5 and 0.005 misplace the point. Family: square and cube roots of decimals (2018 Q63). Next: the square root of 0.000169 (0.013).',
    calc='0.05')
add(A, "If x = 3 + 2√2, then x + 1/x is:",
    ["6", "6√2", "3", "2√2"],
    "1/x = 1/(3 + 2√2) = (3 − 2√2)/(9 − 8) = 3 − 2√2. So x + 1/x = (3 + 2√2) + (3 − 2√2) = 6. Trap: 6√2 comes from adding the root parts instead of cancelling them. Family: surds and rationalising (2025 Q93, 2018 Q65). Next: x − 1/x (4√2).",
    calc="6")
add(A, "In standard form, the product (2.4 × 10⁻³) × (5 × 10⁻²) is:",
    ["1.2 × 10⁻⁴", "12 × 10⁻⁵", "1.2 × 10⁻⁵", "1.2 × 10⁻⁶"],
    "Multiply the numbers: 2.4 × 5 = 12. Add the powers: 10⁻³ × 10⁻² = 10⁻⁵. So the product is 12 × 10⁻⁵. Standard form needs one digit before the point, so 12 × 10⁻⁵ = 1.2 × 10⁻⁴. Trap: 12 × 10⁻⁵ is correct in value but is not in standard form. Family: decimals and powers (6.48 × 10⁻⁴, 2021). Next: (6.48 × 10⁻⁴) ÷ (1.2 × 10⁻²).",
    nocalc=True)
add(A, "If 1/(√7 − √6) is simplified, the result is:",
    ["√7 + √6", "√7 − √6", "13", "1"],
    "Multiply top and bottom by (√7 + √6): (√7 + √6) / (7 − 6) = √7 + √6. Check: √7 ≈ 2.646 and √6 ≈ 2.449, so 1/0.197 ≈ 5.09 and √7 + √6 ≈ 5.095 ✓. Trap: 13 is 7 + 6. Family: surds (rationalising). Next: 1/(√3 + √2) + 1/(√3 − √2) = 2√3.",
    nocalc=True)
add(A, "The value of the expression [(7.5)² − (2.5)²] ÷ (7.5 + 2.5) is:",
    ["5", "10", "50", "2.5"],
    "Use a² − b² = (a + b)(a − b). So the expression is (a + b)(a − b) ÷ (a + b) = a − b = 7.5 − 2.5 = 5. Trap: 50 is the value of the top alone. Family: simplification (2018 Q55 pattern). Next: [(489 + 375)² − (489 − 375)²] ÷ (489 × 375) = 4.",
    calc="5")
# --- percentage, profit and loss, interest
add(A, "If 15% of 40 is greater than 25% of a number by 2, then the number is:",
    ["16", "10", "40", "32"],
    "15% of 40 = 6. So 25% of the number = 6 − 2 = 4, and the number = 4 × 4 = 16. Check: 25% of 16 = 4 and 6 − 4 = 2 ✓. Trap: 32 comes from adding the 2 instead of subtracting it (6 + 2 = 8, then × 4). Slot: 2025 Q57, asked word for word. Next: 15% of 40 is less than 25% of a number by 2 (32).",
    src="2025 Q57", calc="16")
add(A, "In an examination, 40% of the students failed in Maths, 30% failed in English and 15% failed in both. The percentage of students who passed in both subjects is:",
    ["45%", "55%", "30%", "70%"],
    "Failed in at least one = 40 + 30 − 15 = 55%. Passed in both = 100 − 55 = 45%. Trap: 55% is the number who failed in at least one subject. Family: percentage (overlap of two groups). Next: the percentage who failed only in Maths (25%).",
    calc="45")
add(A, "The price of a television is first raised by 20% and then reduced by 25%. The net change in the price is:",
    ["10% decrease", "5% decrease", "5% increase", "no change"],
    "Take the price as 100. After the rise: 120. After a 25% cut: 120 × 0.75 = 90. The price falls from 100 to 90, a 10% decrease. Shortcut: 20 − 25 − (20 × 25)/100 = −10. Trap: simply adding +20 and −25 gives −5. Family: percentage (successive changes). Next: +25% then −20% (no change).",
    nocalc=True)
add(A, 'A man sells an article at a loss of 5%. If he had sold it for Rs. 90 more, he would have gained 5%. The cost price of the article is:',
    ['Rs. 900', 'Rs. 450', 'Rs. 1,800', 'Rs. 950'],
    'The difference between a 5% gain and a 5% loss is 10% of the cost price. So 10% of the cost = Rs. 90 and the cost = Rs. 900. Check: the first selling price is 855 and the second is 945, and 945 − 855 = 90 ✓. Trap: Rs. 450 takes the 90 as 20%. Family: profit and loss (two selling prices). Next: the selling price at the loss (Rs. 855).',
    calc='900')
add(A, "If the cost price of 15 tables is equal to the selling price of 12 tables, the gain percent is:",
    ["25%", "20%", "30%", "15%"],
    "Let the cost of one table be 1. Then 12 tables are sold for 15, so one table sells for 15/12 = 1.25. Gain = 0.25 on a cost of 1, which is 25%. Trap: 20% divides the 3 tables gained by 15. Family: profit and loss (2025 Q72, toffees). Next: the cost price of 20 pens equals the selling price of 16 pens (25%).",
    calc="25")
add(A, "The simple interest on a sum for 3 years at 5% per year is Rs. 1,350. The compound interest on the same sum for 2 years at the same rate is:",
    ["Rs. 922.50", "Rs. 900", "Rs. 945", "Rs. 1,000"],
    "Principal = SI × 100 ÷ (R × T) = 1,350 × 100 ÷ 15 = Rs. 9,000. CI for 2 years = 9,000 × [(1.05)² − 1] = 9,000 × 0.1025 = Rs. 922.50. Trap: Rs. 900 is the simple interest for 2 years. Family: SI and CI (2018 Q60, 2021 Q60). Next: the difference between CI and SI for the 2 years (Rs. 22.50).",
    calc="922.5")
add(A, "A sum of Rs. 1,600 amounts to Rs. 1,936 in 2 years at compound interest. The rate of interest per year is:",
    ["10%", "11%", "12%", "9%"],
    "1,936 ÷ 1,600 = 1.21 = (1 + r/100)². So 1 + r/100 = 1.1 and r = 10%. Check: 1,600 × 1.1 × 1.1 = 1,936 ✓. Trap: dividing the interest 336 by 2 years and 1,600 gives 10.5%. Family: compound interest (rate from the amount). Next: the amount after 3 years (Rs. 2,129.60).",
    calc="10")
add(A, "A sum of Rs. 800 amounts to Rs. 920 in 3 years at simple interest. If the interest rate is increased by 3%, it would amount to how much?",
    ["Rs. 992", "Rs. 1,040", "Rs. 960", "Rs. 1,000"],
    "Interest = 920 − 800 = Rs. 120 in 3 years, so the rate = 120 × 100 ÷ (800 × 3) = 5%. At 8%: SI = 800 × 8 × 3 ÷ 100 = Rs. 192. Amount = 800 + 192 = Rs. 992. Trap: the 3% is extra on the rate, so find the old rate (5%) first; guessing from the amount gives Rs. 960. Family: SI (2025 Q78). Next: the time at which the amount is Rs. 1,000.",
    calc="992")
add(A, "A sum of money put at simple interest for 3 years would have fetched Rs. 360 more if the rate were 2% higher. The sum is:",
    ["Rs. 6,000", "Rs. 3,600", "Rs. 7,200", "Rs. 4,500"],
    "Extra interest = P × 2 × 3 ÷ 100 = 360, so 6P/100 = 360 and P = 6,000. Trap: Rs. 3,600 divides 360 by 10 by habit. Family: SI (2025 Q90). Next: the same with a gain of Rs. 90 for 3% more in 2 years.",
    calc="6000")
# --- ages, ratio, averages, partnership, mixtures, fractions
add(A, "Five years hence, a father will be three times as old as his son. Five years ago he was seven times as old as his son. The present age of the son is:",
    ["10 years", "12 years", "15 years", "8 years"],
    "Let the son be s and the father f. Five years hence: f + 5 = 3(s + 5), so f = 3s + 10. Five years ago: f − 5 = 7(s − 5), so f = 7s − 30. Equate: 3s + 10 = 7s − 30, so 4s = 40 and s = 10. Then f = 40. Check: in 5 years 45 = 3 × 15 ✓; 5 years ago 35 = 7 × 5 ✓. Trap: 12 mixes up the two conditions. Family: ages (2025 Q52). Next: the father's present age (40).",
    calc="10")
add(A, 'The fourth proportional to 4, 9 and 12 is:',
    ['27', '3', '16', '108'],
    'The fourth proportional x satisfies 4 : 9 = 12 : x. So x = 9 × 12 ÷ 4 = 27. Check: 4 × 27 = 108 = 9 × 12 ✓. Trap: 16 is the third proportional of 9 and 12 mixed up with the 4. Family: ratio and proportion (fourth proportional, 2018 Q68, 2021 Q68). Next: the third proportional to 9 and 12 (16).',
    calc='27')
add(A, "If the ratio of income to expenditure of a man is 5 : 4 and he saves Rs. 4,000 a year, his income for the year is:",
    ["Rs. 20,000", "Rs. 16,000", "Rs. 36,000", "Rs. 25,000"],
    "Income : expenditure = 5 : 4, so savings = 5 − 4 = 1 part = Rs. 4,000. Income = 5 parts = Rs. 20,000. Trap: Rs. 16,000 is the expenditure. Family: ratio and proportion (parts and savings). Next: the expenditure when savings are Rs. 6,000 (Rs. 24,000).",
    calc="20000")
add(A, "The average of three numbers x, x + 2 and x + 4 is 15. The value of x is:",
    ["13", "11", "15", "9"],
    "The three numbers are evenly spaced, so their average is the middle one, x + 2 = 15 and x = 13. Check: 13 + 15 + 17 = 45 and 45 ÷ 3 = 15 ✓. Trap: 15 is the middle number, not the first. Family: averages (2025 Q68, 2021 Q95). Next: the average of 5 consecutive numbers whose smallest is 13.",
    calc="13")
add(A, "A starts a business with Rs. 5,000. B joins him after 6 months with Rs. 8,000. At the end of the year the profit is Rs. 9,000. A's share of the profit is:",
    ["Rs. 5,000", "Rs. 4,000", "Rs. 4,500", "Rs. 6,000"],
    "A's money × time = 5,000 × 12 = 60,000. B's = 8,000 × 6 = 48,000. The ratio is 60 : 48 = 5 : 4. A's share = 5/9 × 9,000 = Rs. 5,000. Trap: Rs. 4,500 splits the profit equally. Family: partnership (2025 Q81, a partner joining later). Next: B's share (Rs. 4,000).",
    calc="5000")
add(A, "In what ratio must rice costing Rs. 36 per kg be mixed with rice costing Rs. 48 per kg so that the mixture is worth Rs. 40 per kg?",
    ["2 : 1", "1 : 2", "3 : 2", "4 : 3"],
    "Alligation: the cheaper rice goes in the ratio of (dearer − mean) to (mean − cheaper) = (48 − 40) : (40 − 36) = 8 : 4 = 2 : 1. Check: 2 kg × 36 + 1 kg × 48 = 120 for 3 kg, which is Rs. 40 per kg ✓. Trap: 1 : 2 reverses the ratio. Family: mixtures and alligation (in R. S. Aggarwal, not yet asked). Next: the same for milk and water.",
    nocalc=True)
add(A, "A tank is 3/5 full. When 30 litres are taken out, it is 2/5 full. The capacity of the tank is:",
    ["150 litres", "75 litres", "100 litres", "60 litres"],
    "The 30 litres taken out are 3/5 − 2/5 = 1/5 of the tank. So the capacity = 30 × 5 = 150 litres. Trap: 75 takes the 30 litres as 2/5. Family: fractions in word problems (2025 Q51). Next: the quantity of water in the tank at the start (90 litres).",
    calc="150")
add(A, "Ram spends 1/3 of his salary on rent and then 1/4 of the remainder on food. He is left with Rs. 3,000. His salary is:",
    ["Rs. 6,000", "Rs. 4,500", "Rs. 9,000", "Rs. 5,000"],
    "After rent he has 2/3 of the salary. Food takes 1/4 of that, which is 1/6 of the salary. What is left: 2/3 − 1/6 = 1/2 of the salary. So the salary = 3,000 × 2 = Rs. 6,000. Trap: Rs. 4,500 takes 1/4 of the whole salary for food. Family: fractions (2025 Q51, a boy reading a book). Next: what he spent on food (Rs. 1,000).",
    calc="6000")
add(A, "In a farm there are hens and goats. The total number of heads is 50 and the total number of legs is 140. The number of goats is:",
    ["20", "30", "25", "15"],
    "Suppose all 50 animals were hens: legs = 100. The extra 40 legs come from goats, each goat adding 2 more legs than a hen. So goats = 40 ÷ 2 = 20 and hens = 30. Check: 30 × 2 + 20 × 4 = 140 ✓. Trap: 30 is the number of hens. Family: heads and legs (2025 Q75). Next: hens, goats and camels with keepers.",
    calc="20")
# --- time and work, pipes
add(A, "A and B can do a piece of work in 10 days and 15 days respectively. They work together for 3 days and then A leaves. In how many more days will B finish the work?",
    ["7.5 days", "6 days", "9 days", "5 days"],
    "A + B do 1/10 + 1/15 = 1/6 of the work in a day. In 3 days they finish 3/6 = 1/2. The other half is done by B alone: 1/2 ÷ (1/15) = 7.5 days. Trap: 6 treats the remaining half as the work of A and B together. Family: time and work (2018 Q61, 2025 Q83). Next: the days if B had left instead (5).",
    calc="7.5")
add(A, "A can do a piece of work in 15 days and B in 20 days. With the help of C they finish it in 5 days. C alone can do it in:",
    ["12 days", "60 days", "10 days", "15 days"],
    "In one day, A + B + C do 1/5. A + B do 1/15 + 1/20 = 7/60. So C does 1/5 − 7/60 = 12/60 − 7/60 = 5/60 = 1/12. C alone needs 12 days. Trap: 60 is the L.C.M., not the answer. Family: time and work (pair and trio, 2018 Q61). Next: A and C together (about 6.67 days).",
    calc="12")
add(A, "2 men or 4 boys can finish a piece of work in 12 days. How many days will 4 men and 4 boys take to finish the same work?",
    ["4 days", "6 days", "3 days", "8 days"],
    "2 men = 4 boys, so 1 man = 2 boys. Then 4 men + 4 boys = 8 boys + 4 boys = 12 boys. 4 boys take 12 days, so 12 boys take 12 × 4 ÷ 12 = 4 days. Trap: 6 days treats 4 men + 4 boys as 8 boys. Family: time and work (men and boys, 2025 Q83). Next: the days taken by 1 man alone (24).",
    calc="4")
add(A, 'A can do a piece of work in 12 days, B in 18 days and C in 36 days. Working together, they will finish the work in:',
    ['6 days', '9 days', '5 days', '8 days'],
    'In one day: 1/12 + 1/18 + 1/36 = 3/36 + 2/36 + 1/36 = 6/36 = 1/6. So they finish in 6 days. Trap: 9 days is a guess from the three times; always add the work done in one day. Family: time and work (three workers). Next: the work left after 2 days (2/3).',
    calc='6')
add(A, "8 men working 9 hours a day can build a wall in 20 days. How many days will 12 men working 6 hours a day take to build the same wall?",
    ["20 days", "15 days", "30 days", "25 days"],
    "Total work = men × hours × days = 8 × 9 × 20 = 1,440 man-hours. 12 men working 6 hours do 72 man-hours a day, so they need 1,440 ÷ 72 = 20 days. Trap: 15 days uses only the men ratio 8/12. Family: time and work (men-hours-days, 2025 Q77). Next: 10 men working 8 hours a day (18 days).",
    calc="20")
add(A, "A fort has food for 30 men for 40 days. After 10 days, 10 men leave the fort. For how many more days will the food last for the remaining men?",
    ["45 days", "30 days", "60 days", "40 days"],
    "Total food = 30 × 40 = 1,200 man-days. In 10 days 30 men eat 300 man-days, leaving 900. The remaining 20 men eat it in 900 ÷ 20 = 45 days. Trap: 60 divides the original 1,200 by 20. Family: chain rule (2025 Q95). Next: 20 more men join after 10 days (18 days).",
    calc="45")
add(A, "A pipe can fill a tank in 12 hours and another pipe can fill it in 15 hours. A waste pipe can empty the full tank in 20 hours. If all three are opened together, the tank will be filled in:",
    ["10 hours", "20/3 hours", "12 hours", "9 hours"],
    "In one hour: 1/12 + 1/15 − 1/20 = 5/60 + 4/60 − 3/60 = 6/60 = 1/10. So the tank fills in 10 hours. Trap: 20/3 hours (6.67 h) is the time if the waste pipe were closed. Family: pipes and cisterns (2025 Q91, Q97). Next: how long the waste pipe alone takes to empty a half-full tank (10 hours).",
    calc="10")
add(A, "A pump fills a tank in 6 hours. Because of a leak, it takes 8 hours to fill it. If the tank is full, the leak alone will empty it in:",
    ["24 hours", "14 hours", "48 hours", "2 hours"],
    "Pump alone: 1/6 per hour. With the leak: 1/8 per hour. So the leak removes 1/6 − 1/8 = 4/24 − 3/24 = 1/24 per hour. It empties the tank in 24 hours. Trap: 14 hours adds 6 + 8. Family: pipes (leak, 2025 Q74). Next: the time with the leak if the pump fills in 3 hours and the tank empties in 12.",
    calc="24")
# --- speed, trains, races, boats
add(A, "A train covers 300 km at a certain speed. If its speed were 10 km/h more, the journey would take 1 hour less. The original speed of the train is:",
    ["50 km/h", "40 km/h", "60 km/h", "45 km/h"],
    "Original time 300/x and new time 300/(x + 10). The difference is 1 hour: 300/x − 300/(x + 10) = 1. So 3,000 = x(x + 10), i.e. x² + 10x − 3,000 = 0, and (x − 50)(x + 60) = 0, so x = 50. Check: 300/50 = 6 hours and 300/60 = 5 hours ✓. Trap: 60 km/h is the new speed. Family: speed, time and distance (2025 Q64). Next: the original time (6 hours).",
    calc="50")
add(A, "Two trains, 120 m and 180 m long, run in opposite directions on parallel tracks at 54 km/h and 36 km/h. The time they take to cross each other is:",
    ["12 seconds", "60 seconds", "10 seconds", "15 seconds"],
    "For opposite directions the speeds add: 54 + 36 = 90 km/h = 90 × 5/18 = 25 m/s. Distance to cover = 120 + 180 = 300 m. Time = 300 ÷ 25 = 12 seconds. Trap: 60 seconds uses the difference of the speeds, which is right only for the same direction. Family: trains (two trains, 2025 Q59, Q82). Next: the same trains in the same direction (60 seconds).",
    calc="12")
add(A, "A train 200 m long runs at 72 km/h. A man runs in the same direction at 8 km/h. The time the train takes to pass the man is:",
    ["11.25 seconds", "10 seconds", "9 seconds", "12.5 seconds"],
    "For the same direction, subtract the speeds: 72 − 8 = 64 km/h = 64 × 5/18 = 160/9 m/s. Time = 200 ÷ (160/9) = 200 × 9/160 = 11.25 seconds. Trap: 10 seconds is the time to pass a standing man (200 m at 20 m/s). Family: trains (passing a man, 2025 Q59 and Q82). Next: the man runs towards the train.",
    calc="11.25")
add(A, "In a 200 m race, A beats B by 20 m and A beats C by 38 m. In a 500 m race, B will beat C by:",
    ["50 m", "18 m", "45 m", "90 m"],
    "When A runs 200 m, B runs 180 m and C runs 162 m. So B : C = 180 : 162 = 10 : 9. In a 500 m race, when B runs 500 m, C runs 500 × 9/10 = 450 m. B beats C by 50 m. Trap: 18 m is the gap in the 200 m race. Family: races (2025 Q60, Q65). Next: C's speed if B runs at 10 m/s.",
    calc="50")
add(A, "A man rows 15 km upstream in 5 hours and 21 km downstream in 3 hours. His speed in still water is:",
    ["5 km/h", "3 km/h", "7 km/h", "2 km/h"],
    "Upstream speed = 15 ÷ 5 = 3 km/h. Downstream speed = 21 ÷ 3 = 7 km/h. Speed in still water = (7 + 3) ÷ 2 = 5 km/h and the stream speed = (7 − 3) ÷ 2 = 2 km/h. Trap: 2 km/h is the stream. Family: boats and streams (2015 Q66). Next: the time for 10 km upstream (about 3.3 hours).",
    calc="5")
add(A, "A man walking at 5/6 of his usual speed reaches his office 12 minutes late. His usual time to reach the office is:",
    ["60 minutes", "50 minutes", "72 minutes", "48 minutes"],
    "Speed is 5/6 of the usual, so the time is 6/5 of the usual. The extra time is 6/5 − 1 = 1/5 of the usual time. So 1/5 of the usual time = 12 minutes and the usual time = 60 minutes. Trap: 72 minutes is the new time. Family: speed and time (late and early, 2025 Q54). Next: the usual speed if the distance is 6 km (6 km/h).",
    calc="60")
add(A, "The angle between the hour hand and the minute hand of a clock at 4:30 is:",
    ["45°", "30°", "60°", "75°"],
    "At 4:30 the minute hand is on 6, which is 180° from 12. The hour hand moves 30° per hour and 0.5° per minute: 4 × 30 + 30 × 0.5 = 135°. The angle = 180 − 135 = 45°. Trap: 30° ignores the hour hand's movement during the half hour. Family: clocks (angle, 2025 Q55 and Q69). Next: the angle at 3:40 (130°).",
    calc="45")
add(A, "If today is Tuesday, what day of the week will it be 100 days from today?",
    ["Thursday", "Wednesday", "Friday", "Tuesday"],
    "A week has 7 days. 100 ÷ 7 = 14 weeks and 2 days left over (7 × 14 = 98). Tuesday + 2 days = Thursday. Trap: Wednesday counts only 1 extra day. Family: calendar (day of the week, a standard type in similar exams; not asked yet). Next: the day on 26 January 2027 if 26 January 2026 was a Monday (Tuesday).",
    nocalc=True)

# ============================================================ ALGEBRA (20)
add(G, "If x/5 = y/9 then (x + 5) : (y + 9) = ?",
    ["5 : 9", "3 : 5", "13 : 8", "9 : 5"],
    "Put x = 5k and y = 9k. Then (5k + 5) : (9k + 9) = 5(k + 1) : 9(k + 1) = 5 : 9. Slot: 2021 Q67, asked word for word (a ratio kept by adding the same part). Next: (2x + 5y) : (5x − 7y) = 5 : 3 gives x : y (2018 Q67).",
    src="2021 Q67", nocalc=True)
add(G, 'The roots of a quadratic equation are α and β with α + β = 14 and α − β = 4. The equation is:',
    ['x² − 14x + 45 = 0', 'x² − 14x + 49 = 0', 'x² + 14x + 45 = 0', 'x² − 4x + 45 = 0'],
    'Add and subtract: 2α = 18, so α = 9 and β = 5. Sum = 14 and product = 45. The equation is x² − 14x + 45 = 0. Check: (x − 9)(x − 5) ✓. Trap: 49 is (sum/2)², which would need equal roots. Family: quadratic roots (2018 Q64). Next: the equation whose roots are 1/9 and 1/5.',
    nocalc=True)
add(G, "The discriminant of the quadratic equation √2x² + 7x + 5√2 = 0 is:",
    ["9", "49", "89", "−9"],
    "D = b² − 4ac = 49 − 4 × √2 × 5√2 = 49 − 4 × 10 = 9. Since D > 0 and a perfect square, the roots are real and distinct (and rational here). Trap: 49 forgets 4ac. Family: discriminant (2018 Q72, 2021 Q72). Next: the nature of the roots of 2x² − 4x + 3 = 0 (D = −8, none real).",
    calc="9")
add(G, "If α and β are the roots of x² − 5x + 6 = 0, then 1/α + 1/β is:",
    ["5/6", "6/5", "1/6", "−5/6"],
    "α + β = 5 and αβ = 6. So 1/α + 1/β = (α + β)/(αβ) = 5/6. Check: the roots are 2 and 3, and 1/2 + 1/3 = 5/6 ✓. Trap: 6/5 turns the fraction over. Family: quadratic roots (sum and product). Next: α² + β² (13).",
    calc="5/6")
add(G, "The value of k for which the pair of equations kx + 3y = k − 3 and 12x + ky = k has infinitely many solutions is:",
    ["6", "−6", "3", "12"],
    "Infinitely many solutions need a₁/a₂ = b₁/b₂ = c₁/c₂, that is k/12 = 3/k = (k − 3)/k. From k/12 = 3/k: k² = 36 and k = ±6. From 3/k = (k − 3)/k: k − 3 = 3 and k = 6. Only k = 6 satisfies all three. Check: 6/12 = 3/6 = 3/6 = 1/2 ✓. Trap: −6 satisfies only the first equality. Family: linear pairs (2018 Q71, Q73). Next: the value of k for no solution (k = −6).",
    calc="6")
add(G, "A fraction becomes 1/3 when 1 is subtracted from its numerator, and it becomes 1/4 when 8 is added to its denominator. The fraction is:",
    ["5/12", "1/3", "4/9", "6/13"],
    "Let the fraction be x/y. First condition: (x − 1)/y = 1/3, so y = 3x − 3. Second: x/(y + 8) = 1/4, so y + 8 = 4x and y = 4x − 8. Equate: 3x − 3 = 4x − 8, so x = 5 and y = 12. Check: 4/12 = 1/3 ✓ and 5/20 = 1/4 ✓. Trap: 1/3 is the value after the first change. Family: linear equations in two variables (fraction problems). Next: the sum of the digits of a two-digit number.",
    nocalc=True)
add(G, "The 3rd term of an A.P. is 12 and its 7th term is 28. The 10th term is:",
    ["40", "36", "44", "38"],
    "The 7th term minus the 3rd term = 4d = 16, so d = 4. Then a + 2d = 12 gives a = 4. The 10th term = a + 9d = 4 + 36 = 40. Check: the terms are 4, 8, 12, 16, 20, 24, 28 ✓. Trap: 36 uses d = 4 from the 9th term. Family: A.P. terms (2018 Q74). Next: the sum of the first 10 terms (220).",
    calc="40")
add(G, "Three numbers in A.P. have the sum 21 and the product 336. The largest of them is:",
    ["8", "7", "9", "6"],
    "Let the numbers be a − d, a and a + d. The sum is 3a = 21, so a = 7. The product 7(49 − d²) = 336 gives 49 − d² = 48 and d = ±1. The numbers are 6, 7, 8 and the largest is 8. Check: 6 × 7 × 8 = 336 ✓. Trap: 7 is the middle term. Family: A.P. terms (2018 Q76, three numbers). Next: the same with sum 15 and product 105 (3, 5, 7).",
    calc="8")
add(G, "The sum of the first n terms of an A.P. is Sₙ = 3n² + n. The common difference is:",
    ["6", "4", "3", "10"],
    "S₁ = 3 + 1 = 4, so the first term is 4. S₂ = 12 + 2 = 14, so the second term = 14 − 4 = 10. The common difference = 10 − 4 = 6. Trap: 4 is the first term and 10 is the second term. Family: A.P. sum (first term from Sₙ). Next: the 10th term (a₁₀ = S₁₀ − S₉ = 310 − 252 = 58).",
    calc="6")
add(G, "The sum of all multiples of 3 between 10 and 100 is:",
    ["1,665", "1,683", "1,584", "1,815"],
    "The multiples are 12, 15, ..., 99. The number of terms = (99 − 12)/3 + 1 = 30. The sum = 30/2 × (12 + 99) = 15 × 111 = 1,665. Trap: the other options come from counting 29, 31 or 33 terms instead of 30. Family: A.P. sum (2018 Q77, 2025 Q71-type). Next: the sum of odd numbers between 2 and 100 (2,499).",
    calc="1665")
add(G, "Which of the following lists of numbers is in A.P.?",
    ["5, 2, −1, −4, ...", "1, 4, 9, 16, ...", "3, 6, 12, 24, ...", "1, 1/2, 1/3, 1/4, ..."],
    "In an A.P. the difference between neighbours is the same. 5, 2, −1, −4 has a constant difference of −3. In 1, 4, 9, 16 the differences are 3, 5, 7. In 3, 6, 12, 24 they are 3, 6, 12 (a G.P., with a common ratio of 2). In 1, 1/2, 1/3, 1/4 they are −1/2, −1/6, −1/12. Trap: 3, 6, 12, 24 doubles each time, but that is a G.P. Family: A.P. identify (2018 Q75).",
    nocalc=True)
add(G, "If M = |2, 1; 0, 3| and N = |1, −1; 2, 0|, then 3M − N is:",
    ["|5, 4; −2, 9|", "|7, 2; 2, 9|", "|5, 2; −2, 9|", "|5, 4; 2, 9|"],
    "3M = |6, 3; 0, 9|. Subtract N entry by entry: 6 − 1 = 5, 3 − (−1) = 4, 0 − 2 = −2, 9 − 0 = 9. So 3M − N = |5, 4; −2, 9|. Trap: |7, 2; 2, 9| is 3M + N. Family: matrices (2021 Q70, 2018 Q70). Next: 2M + 3N.",
    a=None, nocalc=True)
add(G, "If the determinant |x, 2; 3, 4| = |2, 1; 0, 3|, then the value of x is:",
    ["3", "−3", "6", "3/2"],
    "Right side: 2 × 3 − 1 × 0 = 6. Left side: 4x − 6. So 4x − 6 = 6, 4x = 12 and x = 3. Check: |3, 2; 3, 4| = 12 − 6 = 6 ✓. Trap: 6 is the value of the determinant. Family: determinants (2018 Q69, 2021 Q69). Next: two unknowns in one determinant.",
    calc="3")
add(G, "The value of the determinant |5, 3; 4, 2| is:",
    ["−2", "2", "22", "−22"],
    "For |a, b; c, d| the value is ad − bc = 5 × 2 − 3 × 4 = 10 − 12 = −2. Trap: 2 swaps the order of subtraction; 22 adds the products. Family: determinants. Next: |x + 1, 3; 2, x − 1| = 0.",
    calc="-2")
add(G, "A set has 4 elements. The number of its proper subsets is:",
    ["15", "16", "8", "14"],
    "The number of subsets of a set of n elements is 2ⁿ = 2⁴ = 16. A proper subset is any subset except the set itself, so 16 − 1 = 15. (The empty set counts as a proper subset.) Trap: 16 is the size of the power set. Family: sets (power set, 2018 Q83, 2021 Q83). Next: the number of subsets that have exactly 2 elements (6).",
    calc="15")
add(G, "If n(A ∪ B) = 70, n(A) = 45 and n(B) = 40, then the number of elements in A only (that is, A but not B) is:",
    ["30", "15", "25", "40"],
    "n(A ∩ B) = n(A) + n(B) − n(A ∪ B) = 45 + 40 − 70 = 15. Elements in A only = n(A) − n(A ∩ B) = 45 − 15 = 30. Trap: 15 is the overlap. Family: sets (2018 Q78, 2021 Q78). Next: the number in B only (25).",
    calc="30")
add(G, "If (x − 1) is a factor of x³ − 4x² + kx − 2, then the value of k is:",
    ["5", "−5", "3", "1"],
    "If (x − 1) is a factor, the polynomial is zero at x = 1: 1 − 4 + k − 2 = 0, so k − 5 = 0 and k = 5. Trap: −5 slips a sign. Family: remainder and factor theorem (2018 Q66). Next: the remainder when 2x³ − 3x² + 5x − 7 is divided by x − 2 (7).",
    calc="5")
add(G, "If 2ˣ × 4ˣ = 64, then x = ?",
    ["2", "6", "3/2", "1"],
    "4ˣ = 2²ˣ, so 2ˣ × 2²ˣ = 2³ˣ = 64 = 2⁶. So 3x = 6 and x = 2. Check: 2² × 4² = 4 × 16 = 64 ✓. Trap: 6 is the total exponent 3x, not x. Family: indices and equations (2025 Q80, p^(5x+3) = 1 in 2018). Next: 3ˣ × 9ˣ = 243 (x = 5/3).",
    calc="2")
add(G, 'For every natural number n, the number 6n² + 6n is always divisible by:',
    ['12', '18', '24', '36'],
    '6n² + 6n = 6n(n + 1). Among two consecutive numbers n and n + 1 one is even, so n(n + 1) is a multiple of 2 and 6n(n + 1) is a multiple of 12. Check: n = 1 gives 12, n = 2 gives 36 and n = 3 gives 72; the common divisor is 12. Trap: 18, 24 and 36 divide only some values. Family: divisibility in algebra (6n² + 6n is divisible by 12). Next: n³ − n is always divisible by 6.',
    nocalc=True)
add(G, "If α and β are the zeroes of the polynomial x² − 3x − 10, then α² + β² is:",
    ["29", "9", "−11", "49"],
    "α + β = 3 and αβ = −10. So α² + β² = (α + β)² − 2αβ = 9 + 20 = 29. Check: the zeroes are 5 and −2 and 25 + 4 = 29 ✓. Trap: 9 is only the square of the sum. Family: polynomials (2015 Q71-73, zeroes). Next: the polynomial whose zeroes are α + 1 and β + 1.",
    calc="29")

# ============================================================ MENSURATION (8)
add(M, "A wheel has a diameter of 70 cm. How many complete revolutions will it make in covering 1.76 km? (take π = 22/7)",
    ["800", "80", "8,000", "400"],
    "Circumference = π × d = 22/7 × 70 = 220 cm. Distance = 1.76 km = 1,76,000 cm. Revolutions = 1,76,000 ÷ 220 = 800. Trap: 400 uses the radius as the diameter. Family: circle (wheel, 2018 Q87). Next: the distance covered in 500 revolutions (1.1 km).",
    calc="800")
add(M, "If a circle and a semi-circle have the same radius as 14 cm, then the ratio of their perimeters is:",
    ["11 : 9", "5 : 1", "6 : 7", "12 : 9"],
    "Circle: 2πr = 88 cm. Semicircle: πr + 2r = 44 + 28 = 72 cm. 88 : 72 = 11 : 9. Slot: 2021 Q87, asked word for word. Next: the ratio of their areas (2 : 1).",
    src="2021 Q87", nocalc=True)
add(M, "The area of a sector of a circle of radius 14 cm with a central angle of 90° is (take π = 22/7):",
    ["154 cm²", "616 cm²", "77 cm²", "44 cm²"],
    "A sector with angle θ has area θ/360 × πr². Here 90/360 = 1/4, so the area = 1/4 × 22/7 × 14 × 14 = 154 cm². Trap: 616 is the whole circle and 44 is the arc length. Family: circle (sector and segment, 2018 Q88). Next: the length of that arc (22 cm).",
    calc="154")
add(M, "A solid metal cone of radius 6 cm and height 8 cm is melted and recast into small spheres of radius 2 cm. The number of spheres is:",
    ["9", "12", "6", "18"],
    "Volume of the cone = 1/3 π × 6² × 8 = 96π. Volume of one sphere = 4/3 π × 2³ = 32π/3. Number = 96π ÷ (32π/3) = 9. Trap: 18 uses the volume of a cylinder. Family: volume recast (2018 Q86, cylinder into spheres). Next: how many cones of radius 2 and height 3 can be made from a sphere of radius 3 (9).",
    calc="9")
add(M, 'From a point 30 m away from the foot of a tower, the angle of elevation of the top of the tower is 30°. The height of the tower is:',
    ['10√3 m', '30√3 m', '15 m', '30 m'],
    'tan 30° = height ÷ distance, so height = 30 × tan 30° = 30 × 1/√3 = 10√3 m (about 17.3 m). Trap: 30√3 uses tan 60°. Family: heights and distances. Next: the same tower from the point at 60° (10√3 ÷ √3 = 10 m away).',
    nocalc=True)
add(M, 'The sides of a triangle are 9 cm, 12 cm and 15 cm. Its area is:',
    ['54 cm²', '108 cm²', '90 cm²', '67.5 cm²'],
    "9² + 12² = 81 + 144 = 225 = 15², so the triangle is right-angled and the area is 1/2 × 9 × 12 = 54 cm². Heron's formula agrees: s = 18 and √(18 × 9 × 6 × 3) = 54. Trap: 108 forgets the 1/2. Family: area of a triangle (Heron, 2015). Next: the height on the side 15 cm (7.2 cm).",
    calc='54')
add(M, "The length of the longest pole that can be kept in a room 12 m long, 9 m wide and 8 m high is:",
    ["17 m", "15 m", "29 m", "13 m"],
    "The longest pole is the diagonal of the room: √(l² + b² + h²) = √(144 + 81 + 64) = √289 = 17 m. Trap: 15 m is only the diagonal of the floor (√(144 + 81)). Family: solids (cuboid, 2015). Next: the total surface area of the room (2 × (108 + 96 + 72) = 552 m²).",
    calc="17")
add(M, "Two tangents PA and PB are drawn to a circle with centre O from an external point P. If ∠APB = 80°, then ∠AOB is:",
    ["100°", "80°", "90°", "110°"],
    "The radius is perpendicular to the tangent at the touching point, so ∠OAP = ∠OBP = 90°. In the quadrilateral OAPB, the angles add to 360°: ∠AOB = 360° − 90° − 90° − 80° = 100°. Trap: 80° confuses the two angles. Family: geometry facts (tangents, 2015). Next: the length of the tangent PA if OP = 13 and OA = 5 (12).",
    nocalc=True)

# ============================================================ STATISTICS AND PROBABILITY (15)
add(S, "Two dice are thrown together. The probability that the sum of the numbers is less than 4 is:",
    ["1/12", "1/6", "1/9", "1/18"],
    "A sum less than 4 means 2 or 3: (1, 1), (1, 2), (2, 1), so 3 outcomes out of 36. P = 3/36 = 1/12. Trap: 1/6 counts 6 outcomes. Family: dice (2018 Q80, Q92). Next: the sum is more than 9 (6/36 = 1/6).",
    calc="1/12")
add(S, "Three coins are tossed together. The probability of getting exactly one head is:",
    ["3/8", "1/8", "1/2", "7/8"],
    "There are 2³ = 8 outcomes. Exactly one head: HTT, THT, TTH = 3 outcomes. P = 3/8. Trap: 1/8 counts one outcome (like all tails). Family: coins (2018 Q81). Next: at most one head (4/8 = 1/2).",
    calc="3/8")
add(S, "A bag contains 4 red and 3 blue balls. Two balls are drawn together at random. The probability that both have the same colour is:",
    ["3/7", "4/7", "2/7", "1/3"],
    "Total ways to pick 2 of 7: 7C2 = 21. Both red: 4C2 = 6. Both blue: 3C2 = 3. Same colour = 9 ways. P = 9/21 = 3/7. Check: P(different) = 12/21 = 4/7 and 3/7 + 4/7 = 1 ✓. Trap: 4/7 is the chance of different colours. Family: probability with bags (2018 Q91, socks). Next: the probability of at least one red (6/7).",
    calc="3/7")
add(S, "A letter is chosen at random from the word EDUCATION. The probability that it is a consonant is:",
    ["4/9", "5/9", "1/2", "4/5"],
    "EDUCATION has 9 letters: E, D, U, C, A, T, I, O, N. The vowels are E, U, A, I, O = 5. The consonants are D, C, T, N = 4. P(consonant) = 4/9. Trap: 5/9 is the chance of a vowel. Family: letters (PROBABILITY 2018 Q89, ASPIRATION 2021 Q89). Next: a vowel from the word MATHEMATICS (4/11).",
    calc="4/9")
add(S, "A number is chosen at random from the numbers 1 to 40. The probability that it is a prime number is:",
    ["3/10", "1/4", "11/40", "13/40"],
    "The primes up to 40 are 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31 and 37: 12 numbers. P = 12/40 = 3/10. Trap: 11/40 and 13/40 miss or add one prime (1 is not prime). Family: probability with numbers (a prime from 1 to 25, 2021 Q81). Next: a perfect square from 1 to 40 (6/40 = 3/20).",
    calc="3/10")
add(S, 'The probability that a leap year chosen at random has only 52 Mondays is:',
    ['5/7', '2/7', '1/7', '6/7'],
    'A leap year has 52 weeks and 2 extra days. It has 53 Mondays when Monday is one of the two extra days, which has probability 2/7. So P(only 52 Mondays) = 1 − 2/7 = 5/7. Trap: 2/7 is the chance of 53 Mondays. Family: calendar probability. Next: 53 Sundays in a non-leap year (1/7).',
    calc='5/7')
add(S, 'One card is drawn at random from a well-shuffled pack of 52 cards. The probability that it is neither a heart nor an ace is:',
    ['9/13', '10/13', '3/4', '4/13'],
    'Hearts: 13 cards. Aces: 4 cards, and the ace of hearts is in both groups. So hearts or aces = 13 + 4 − 1 = 16. Neither = 52 − 16 = 36. P = 36/52 = 9/13. Trap: 10/13 counts the ace of hearts twice. Family: cards (2015 Q100). Next: a heart or an ace (4/13).',
    calc='9/13')
add(S, "The mean of the following data is: x = 10, 20, 30, 40 with frequencies f = 2, 3, 4, 1.",
    ["24", "25", "30", "20"],
    "Σfx = 10 × 2 + 20 × 3 + 30 × 4 + 40 × 1 = 20 + 60 + 120 + 40 = 240. Σf = 2 + 3 + 4 + 1 = 10. Mean = 240 ÷ 10 = 24. Trap: 25 is the mean of the four values 10, 20, 30, 40 without frequencies. Family: mean (grouped data). Next: the mean if the frequencies are 1, 2, 3, 4 (30).",
    calc="24")
add(S, "The median of the following grouped data is: class 0–10 with frequency 6, 10–20 with 10, 20–30 with 8 and 30–40 with 6.",
    ["19", "20", "15", "17.5"],
    "Total frequency N = 30, so N/2 = 15. The running totals are 6, 16, 24, 30, so the median class is 10–20 (cumulative frequency before it = 6, frequency 10, class width 10). Median = 10 + (15 − 6)/10 × 10 = 19. Trap: 15 is only the middle position. Family: median of grouped data (2021 Q100). Next: the mode of the same data (13.3, class 10–20).",
    calc="19")
add(S, "The mode of the data 2, 3, 3, 4, 4, 5 is:",
    ["3 and 4", "3", "4", "3.5"],
    "The mode is the value that appears most often. Here 3 appears twice and 4 appears twice, more than the others. So the data has two modes, 3 and 4 (bimodal). Trap: 3.5 is the mean of the two modes, which is not the mode. Family: mode (2018 Q98). Next: the mode of a frequency table, which is the value with the highest frequency.",
    nocalc=True)
add(S, "The variance of the first 10 natural numbers is:",
    ["8.25", "9.17", "99", "8.5"],
    "For the first n natural numbers, variance = (n² − 1)/12. For n = 10: (100 − 1)/12 = 99/12 = 8.25. Check: mean 5.5 and the sum of squares of deviations = 82.5, and 82.5 ÷ 10 = 8.25 ✓. Trap: 99 forgets to divide by 12. Family: dispersion (2018 Q99, variance of n natural numbers). Next: the standard deviation of the first 5 natural numbers (√2).",
    calc="8.25")
add(S, "The upper quartile (third quartile) of the data 3, 5, 7, 8, 10, 12, 15 is:",
    ["12", "8", "10", "7"],
    "The data is already in order and n = 7. The third quartile Q₃ is the 3(n + 1)/4 = 6th value, which is 12. (Q₁ is the 2nd value, 5, and the median is the 4th, 8.) Trap: 8 is the median. Family: dispersion (lower quartile, 2018 Q100). Next: the inter-quartile range (12 − 5 = 7).",
    calc="12")
add(S, "The geometric mean of 5, 25 and 125 is:",
    ["25", "35", "15", "5"],
    "GM of three numbers = cube root of their product = ∛(5 × 25 × 125) = ∛15,625 = 25. In powers of 5: 5¹ × 5² × 5³ = 5⁶, and 5⁶ to the one-third power is 5² = 25. Trap: 35 is the arithmetic mean. Family: geometric mean (2021 Q94, 2018 Q94). Next: the GM of 2, 4, 8 (4).",
    calc="25")
add(S, "The standard deviation of the data 2, 4, 4, 4, 5, 5, 7, 9 is:",
    ["2", "4", "5", "√5"],
    "The mean = 40/8 = 5. The deviations are −3, −1, −1, −1, 0, 0, 2, 4, and their squares are 9, 1, 1, 1, 0, 0, 4, 16 = 32. Variance = 32/8 = 4 and the standard deviation = √4 = 2. Trap: 4 is the variance. Family: dispersion (standard deviation). Next: the coefficient of variation (2/5 × 100 = 40%).",
    calc="2")
add(S, "A committee of 2 boys and 3 girls is to be formed from 5 boys and 4 girls. The number of ways is:",
    ["40", "14", "60", "20"],
    "Choose the boys: 5C2 = 10. Choose the girls: 4C3 = 4. Multiply for the committee: 10 × 4 = 40. Trap: 14 adds the two counts (10 + 4), but both choices are made together, so multiply. Family: combinations (15C11, 2025 Q88). Next: the committee with at least one boy.",
    calc="40")

