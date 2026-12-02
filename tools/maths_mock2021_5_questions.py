# Maths Mock 06 (2 Dec 2026): fifth full Maths paper on the 2021 distribution (17 Arithmetic, 14 Algebra,
# 3 Mensuration, 16 Statistics and Probability). User: "make a 50 mark math mock" (after a chat practice of
# statistics, probability, A.P. and number series).
# Types new against Maths Mock 02 to 05: consumption after a price rise, marked price and discount, population
# growth, B alone from A and B together, pipe and leak, SI then CI, ratio chain, H.C.F. x L.C.M. rule, both-subject
# percent, number of factors, greatest fraction; a number series, roots that differ by 1, consecutive product,
# pens and pencils, unique solution, father and son, 2x2 determinant, A.P. sum with the last term, 3-digit
# multiples, A.P. in x, x + 1/x, symmetric difference, other root, S5 and S10; path, melted cuboid, Heron; dice
# difference, black or king, with replacement, three sixes, odds, median class, class marks, pie chart, ogives,
# combined mean, SD after a change, harmonic mean.
# Exact past questions (4): 2021 Q51, Q58, Q82, Q84. First option is right (the builder shuffles).

META = dict(
    paper="maths",
    title="ASO Maths Mock 06 (2021 pattern, 50 marks)",
    hub_title="Maths Mock 06 · 2021 pattern, 50 marks",
    masthead="Maths M06",
    heading="Paper II (B) · Mathematics · Mock 06",
    tagline="50 questions, 50 marks, in the <b>2021 paper's mix</b>:<br>17 arithmetic, 14 algebra, 3 mensuration, 16 statistics and probability.<br>Moderate level, <b>new question types</b>.",
    key="aso-maths-mock-2027-6",
    code="MA06",
    out="ASO-Maths-Mock-2027-6.html",
    minutes=45,
    seed=20261203,
    order="given",
    weights_note="Topic counts copy the 2021 paper (17 arithmetic, 14 algebra, 3 mensuration, 16 statistics and probability). The 2025 mix is not used here.",
    date="2 Dec 2026",
    draw="hand-made on the 2021 booklet order (2021 split 17/14/3/16), fifth set after Maths Mock 02 to 05, new question types, one number series and four A.P. questions",
    intro=[
        "This is the fifth full Maths paper on the 2021 plan, at the 2021 level: Class 10 ideas, one to three short steps, "
        "nothing that needs more than a minute and a half. The mix is the 2021 mix, so arithmetic and statistics with "
        "probability make up two thirds of the paper, algebra a little over a quarter and mensuration only three questions. "
        "Each question is worth one mark and a wrong answer costs a quarter mark.",
        "Four questions are the real 2021 questions word for word (Q51, Q58, Q82, Q84). The other 46 are new and ask types "
        "that Mocks 02 to 05 did not: a fall in use after a price rise, marked price and discount, growth of a population, "
        "a pipe with a leak, simple interest then compound interest, the H.C.F. times L.C.M. rule, a number series, "
        "roots that differ by one, pens and pencils, the A.P. questions that use the last term or two sums, a surd inside "
        "x + 1/x, a melted cuboid, Heron's formula, the median class, class marks, a pie chart, ogives, a combined mean "
        "and the harmonic mean. Every explanation names the 2021 slot it belongs to and the next type to expect. Press "
        "Copy answers at the end and paste the report into the chat for a redo set.",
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
add(A, "1/(1·3) + 1/(3·5) + 1/(5·7) + 1/(7·9) = ?",
    ["4/9", "5/11", "6/11", "9/4"],
    "Each term can be split: 1/(1·3) = ½(1 − 1/3), 1/(3·5) = ½(1/3 − 1/5), and so on. Everything in the middle cancels, leaving "
    "½ × (1 − 1/9) = ½ × 8/9 = 4/9. Trap: 9/4 is the answer turned upside down. Slot: Q51 of 2021, asked word for word. "
    "Next: the same with gaps of 3 (1/(1·4) + 1/(4·7) + …) or 1/(1·2) + 1/(2·3) + … to 1/(9·10).",
    src="2021 Q51", calc="4/9")
add(A, "What is the next term of the series 3, 8, 18, 38, 78, ... ?",
    ["158", "118", "156", "160"],
    "Each term is double the one before, plus 2: 3 × 2 + 2 = 8, 8 × 2 + 2 = 18, 18 × 2 + 2 = 38, 38 × 2 + 2 = 78. So the next is 78 × 2 + 2 = 158. "
    "Check with the gaps: 5, 10, 20, 40, so the next gap is 80 and 78 + 80 = 158. Trap: 118 adds the last gap (40) once more. "
    "Slot: Q51 of 2021 (a series). Next: the same with 'double and subtract 1', or a wrong term in such a series.",
    calc="78*2+2")
add(A, "The value of (√5 + √3)/(√5 − √3) is:",
    ["4 + √15", "8 + 2√15", "2 + √15", "√15"],
    "Multiply the top and the bottom by (√5 + √3). The bottom becomes 5 − 3 = 2. The top becomes (√5 + √3)² = 5 + 3 + 2√15 = 8 + 2√15. "
    "Divide by 2: 4 + √15. Trap: 8 + 2√15 forgets to divide by the bottom (2). Slot: Q63 of 2021 (roots). "
    "Next: (√7 + √2)/(√7 − √2), or a sum such as 1/(√3 + √2) + 1/(√3 − √2).",
    nocalc=True)
add(A, "The price of sugar rises by 20%. By what percent must a family cut its use of sugar so that its spending stays the same?",
    ["16⅔%", "20%", "25%", "15%"],
    "Let the old price be 100 for 1 kg. The new price is 120 for 1 kg. To spend the same 100, the family can buy 100/120 = 5/6 kg, so the fall is 1/6 = 16⅔%. "
    "Shortcut: fall = rise ÷ (100 + rise) × 100 = 20/120 × 100 = 16⅔%. Trap: 20% takes the fall equal to the rise. "
    "Slot: Q57 of 2021 (percent). Next: the price falls by 20%, so the use can rise by 25%.",
    nocalc=True)
add(A, "Two numbers are 20% and 40% more than the third number respectively. The ratio of first and second number is:",
    ["6 : 7", "7 : 6", "7 : 5", "5 : 7"],
    "Let the third number be 100. The first is 120 and the second is 140. The ratio is 120 : 140 = 6 : 7. "
    "Trap: 7 : 6 turns the ratio upside down; the first number is the smaller one. Slot: Q57 of 2021, asked word for word. "
    "Next: the same with 25% and 50% more, or the ratio when one is more and the other is less than the third number.",
    src="2021 Q57", nocalc=True)
add(A, "A shopkeeper marks his goods 40% above the cost price and then allows a discount of 10%. His profit percent is:",
    ["26%", "30%", "36%", "14%"],
    "Take the cost price as 100. Marked price = 140. After a 10% discount the selling price = 140 × 0.9 = 126. Profit = 26 on 100, so 26%. "
    "Trap: 30% is 40 − 10, which ignores that the discount is taken on the marked price, not on the cost. Slot: Q59 of 2021 (profit and loss). "
    "Next: the marked percent needed for a profit of 20% after a 10% discount (= 33⅓%).",
    calc="26")
add(A, "The population of a town is 20,000. It grows by 10% every year. What will it be after 2 years?",
    ["24,200", "24,000", "22,000", "26,400"],
    "Each year the population is multiplied by 1.1. After 2 years: 20,000 × 1.1 × 1.1 = 24,200. "
    "Trap: 24,000 adds 10% of the first number twice (that is simple growth, not growth on growth). Slot: Q60 of 2021 (compound interest, same idea). "
    "Next: a fall of 10% each year (20,000 × 0.9 × 0.9 = 16,200), or the population two years ago.",
    calc="20000*1.1*1.1")
add(A, "A and B together can finish a piece of work in 12 days. A alone can finish it in 20 days. In how many days can B alone finish it?",
    ["30 days", "32 days", "8 days", "60 days"],
    "In one day A and B do 1/12 of the work and A does 1/20, so B does 1/12 − 1/20 = 5/60 − 3/60 = 2/60 = 1/30. B alone takes 30 days. "
    "Trap: 8 days is 20 − 12, which subtracts the days instead of the daily work. Slot: Q61 of 2021 (work). "
    "Next: A and B finish in 12 days, B and C in 15 days, A and C in 20 days.",
    calc="1/(1/12-1/20)")
add(A, "A pipe can fill a tank in 6 hours. Another pipe at the bottom can empty the full tank in 10 hours. If both are opened together, in how many hours will the empty tank be full?",
    ["15 hours", "8 hours", "16 hours", "30 hours"],
    "Per hour the filling pipe does 1/6 and the leak takes away 1/10. The net gain is 1/6 − 1/10 = 5/30 − 3/30 = 2/30 = 1/15. The tank fills in 15 hours. "
    "Trap: 8 hours is the average of 6 and 10. Slot: Q61 of 2021 (work, pipes). "
    "Next: a tank that takes 2 hours more to fill because of a leak (find the time the leak needs to empty it).",
    calc="1/(1/6-1/10)")
add(A, "The simple interest on a sum of money for 3 years at 8% per annum is Rs. 960. What is the compound interest on the same sum for 2 years at 5% per annum?",
    ["Rs. 410", "Rs. 400", "Rs. 420", "Rs. 205"],
    "Step 1, the sum: SI = P × R × T ÷ 100, so 960 = P × 8 × 3 ÷ 100 = 0.24 P, and P = Rs. 4,000. "
    "Step 2, CI for 2 years at 5%: 4,000 × (1.05² − 1) = 4,000 × 0.1025 = Rs. 410. "
    "Trap: Rs. 400 is the simple interest for 2 years at 5%, so it leaves out the interest on interest (Rs. 10). Slot: Q60 of 2021 (CI and SI). "
    "Next: the difference CI − SI for the same sum (Rs. 10).",
    calc="4000*(1.05**2-1)")
add(A, "If A : B = 2 : 3 and B : C = 4 : 5, then A : B : C = ?",
    ["8 : 12 : 15", "2 : 3 : 5", "8 : 6 : 5", "10 : 15 : 12"],
    "B appears twice, as 3 and as 4. Make it the same number: the L.C.M. of 3 and 4 is 12. Multiply the first ratio by 4: A : B = 8 : 12. Multiply the second by 3: B : C = 12 : 15. "
    "So A : B : C = 8 : 12 : 15. Trap: 2 : 3 : 5 just joins the first and last numbers. Slot: Q67 of 2021 (ratio and proportion). "
    "Next: three people share Rs. 7,000 in this ratio.",
    nocalc=True)
add(A, "The ratio of two numbers is 3 : 4 and their H.C.F. is 5. Their L.C.M. is:",
    ["60", "12", "20", "35"],
    "Write the numbers as 3k and 4k. Their H.C.F. is k, so k = 5 and the numbers are 15 and 20. Since 3 and 4 have nothing in common, the L.C.M. = 3 × 4 × k = 60. "
    "Check: 60 ÷ 15 = 4 and 60 ÷ 20 = 3 ✓. Trap: 12 is 3 × 4 with the H.C.F. left out, and 20 is just the bigger number. "
    "Slot: Q52 and Q53 of 2021 (H.C.F. and L.C.M.). Next: the numbers are in the ratio 5 : 6 and the L.C.M. is 180.",
    calc="3*4*5")
add(A, "In an examination, 80% of the candidates passed in English and 70% passed in Mathematics. 10% failed in both subjects. What percent passed in both?",
    ["60%", "50%", "70%", "40%"],
    "Those who passed in at least one subject = 100 − 10 = 90%. Add the two groups and take away the overlap that was counted twice: "
    "80 + 70 − both = 90, so both = 150 − 90 = 60%. Trap: 50% comes from using 150 − 100 and forgetting those who failed both. "
    "Slot: Q58 of 2021 (percent, as sets). Next: the percent who passed in English only (80 − 60 = 20%).",
    calc="80+70-90")
add(A, "The number of factors (divisors) of 36, including 1 and 36 itself, is:",
    ["9", "8", "12", "6"],
    "Write 36 = 2² × 3². Add 1 to each power and multiply: (2 + 1) × (2 + 1) = 9. The factors are 1, 2, 3, 4, 6, 9, 12, 18, 36. "
    "Trap: 8 forgets one of 1 or 36, and 6 counts only the factors up to 6. Slot: Q52 of 2021 (number system). "
    "Next: the number of factors of 60 (= 2² × 3 × 5, so 12), or the sum of the factors.",
    calc="(2+1)*(2+1)")
add(A, "Which of the following fractions is the greatest: 3/4, 5/7, 7/9, 11/14?",
    ["11/14", "3/4", "5/7", "7/9"],
    "Change each to a decimal: 3/4 = 0.75, 5/7 = 0.714, 7/9 = 0.778, 11/14 = 0.786. The greatest is 11/14. "
    "Quick method: compare how far each is from 1. 3/4 is 1/4 short, 5/7 is 2/7 short, 7/9 is 2/9 short, 11/14 is 3/14 short. The smallest gap (3/14 = 0.214) wins. "
    "Trap: 7/9 is the choice if you only compare the sizes of the tops and bottoms. Slot: Q51 of 2021 (fractions). Next: arrange four fractions in ascending order.",
    calc="11/14")
add(A, "The value of (0.6 × 0.6 − 0.4 × 0.4) ÷ 0.2 is:",
    ["1", "0.2", "0.5", "2"],
    "The top is a difference of squares: 0.6² − 0.4² = (0.6 − 0.4)(0.6 + 0.4) = 0.2 × 1 = 0.2. Then 0.2 ÷ 0.2 = 1. "
    "Check by hand: 0.36 − 0.16 = 0.20. Trap: 0.2 forgets the final division. Slot: Q54 and Q55 of 2021 (decimals and identities). "
    "Next: (0.75² − 0.25²) ÷ 0.5.",
    calc="(0.6*0.6-0.4*0.4)/0.2")
add(A, "How many natural numbers are there between 23 and 100 which are exactly divisible by 6?",
    ["13", "8", "11", "12"],
    "The first multiple of 6 above 23 is 24 and the last below 100 is 96. They form an A.P. with d = 6, so the count is (96 − 24) ÷ 6 + 1 = 13. "
    "Trap: 12 forgets the '+ 1' that counts both ends. Slot: Q82 of 2021, asked word for word. "
    "Next: multiples of 7 between 50 and 200, or three-digit numbers divisible by 9.",
    src="2021 Q82", calc="(96-24)/6+1")

# ============================================================ ALGEBRA (14)
add(G, "If the roots of the equation x² − 5x + k = 0 differ by 1, then k = ?",
    ["6", "5", "4", "−6"],
    "Let the roots be m and m + 1. Their sum is 5, so 2m + 1 = 5 and m = 2. The roots are 2 and 3, and the product is k = 6. "
    "Check: x² − 5x + 6 = (x − 2)(x − 3). Trap: 5 is the sum, not the product. Slot: Q64 of 2021 (a quadratic from its roots). "
    "Next: roots that differ by 2, or roots in the ratio 2 : 3.",
    calc="6")
add(G, "The length of a rectangle is 5 m more than its width. Its area is 84 m². Its perimeter is:",
    ["38 m", "34 m", "42 m", "24 m"],
    "Let the width be w. Then w(w + 5) = 84, so w² + 5w − 84 = 0, which is (w + 12)(w − 7) = 0. The width is 7 m and the length is 12 m. Perimeter = 2 × (7 + 12) = 38 m. "
    "Check: 7 × 12 = 84 ✓. Trap: 34 m is the perimeter if the length were 10 m, and 24 m is 2 × 12, which leaves out the width. Slot: Q64 of 2021 (a quadratic from a word problem). "
    "Next: the length of the diagonal (√193 m), or the sides when the perimeter is given.",
    calc="2*(7+12)")
add(G, "A man has 20 notes, each of Rs. 5 or Rs. 10, worth Rs. 170 in all. The number of Rs. 10 notes is:",
    ["14", "6", "12", "10"],
    "Let there be x notes of Rs. 5 and y notes of Rs. 10. x + y = 20 and 5x + 10y = 170. From the first, x = 20 − y. Put it in the second: 100 − 5y + 10y = 170, so 5y = 70 and y = 14. "
    "Check: 6 notes of Rs. 5 and 14 of Rs. 10 give 30 + 140 = 170 ✓. Trap: 6 is the number of Rs. 5 notes. Slot: Q71 of 2021 (a linear pair in words). "
    "Next: coins of 50 paise and Re. 1, or tickets of two prices.",
    calc="14")
add(G, "For which value of k does the pair of equations 5x − 3y = 11 and −10x + 6y = k have infinitely many solutions?",
    ["−22", "22", "11", "−11"],
    "Infinitely many solutions need a₁/a₂ = b₁/b₂ = c₁/c₂. Here 5/(−10) = −3/6 = −1/2, so we need 11/k = −1/2 and k = −22. "
    "Check: multiply the first equation by −2 and you get −10x + 6y = −22, the same line. Trap: 22 forgets the sign. "
    "Slot: Q71 and Q73 of 2021 (kinds of solutions). Next: the value of k for which there is no solution (any k other than −22).",
    calc="-22")
add(G, "A father is 3 times as old as his son. After 12 years he will be twice as old as his son. The present age of the son is:",
    ["12 years", "8 years", "36 years", "10 years"],
    "Let the son be x years old and the father 3x. After 12 years: 3x + 12 = 2(x + 12) = 2x + 24, so x = 12. The son is 12 and the father is 36. "
    "Check: after 12 years they are 48 and 24, and 48 = 2 × 24 ✓. Trap: 36 is the father's age. Slot: Q71 of 2021 (a linear equation in words). "
    "Next: the ages 5 years ago, or the ages when the father was 4 times the son.",
    calc="12")
add(G, "The value of the determinant |5, −3; 2, 4| is:",
    ["26", "14", "−26", "20"],
    "For |a, b; c, d| the value is ad − bc. Here 5 × 4 − (−3) × 2 = 20 + 6 = 26. "
    "Trap: 14 comes from 20 − 6, which forgets the sign of −3. Slot: Q69 of 2021 (determinants). "
    "Next: the value of x for which |x, 2; 3, 4| = 10.",
    calc="5*4-(-3)*2")
add(G, "In an A.P., the first term is 7, the last term is 100 and the common difference is 3. The sum of all the terms is:",
    ["1712", "1696", "3424", "1700"],
    "First find n. 100 = 7 + (n − 1) × 3, so (n − 1) × 3 = 93, n − 1 = 31 and n = 32. The sum = n/2 × (first + last) = 32/2 × (7 + 100) = 16 × 107 = 1,712. "
    "Trap: 3,424 forgets the ÷ 2. Slot: Q74 to Q77 of 2021 (the A.P.). Next: the same when the last term and the sum are given and n is asked.",
    calc="32*(7+100)/2")
add(G, "How many two-digit numbers leave the remainder 2 when divided by 5?",
    ["18", "17", "19", "20"],
    "Such numbers are 12, 17, 22, ..., 97. They form an A.P. with d = 5, so n = (97 − 12) ÷ 5 + 1 = 18. "
    "Trap: 17 forgets the '+ 1', and 20 counts all the two-digit multiples of 5. Slot: Q74 to Q77 of 2021 (A.P., count of terms). "
    "Next: remainder 3 when divided by 7, or numbers divisible by both 4 and 6.",
    calc="(97-12)/5+1")
add(G, "If 2x, x + 10 and 3x + 2 are three consecutive terms of an A.P., then x = ?",
    ["6", "8", "4", "3"],
    "For three consecutive terms the middle one is the average of the other two: 2(x + 10) = 2x + (3x + 2). So 2x + 20 = 5x + 2, 3x = 18 and x = 6. "
    "Check: the terms are 12, 16, 20 with d = 4. Trap: using a + b + c = 2b instead of 2b = a + c gives a different value. "
    "Slot: Q74 of 2021 (the A.P.). Next: k such that k − 1, k + 3, 3k + 1 are in A.P. (k = 3).",
    calc="6")
add(G, "If a + b = 5 and a³ + b³ = 35, then ab = ?",
    ["6", "10", "5", "15"],
    "Use a³ + b³ = (a + b)³ − 3ab(a + b). So 35 = 125 − 15ab, which gives 15ab = 90 and ab = 6. "
    "Check: a and b are 2 and 3 (sum 5, cubes 8 + 27 = 35 ✓). Trap: 10 is 125 − 35 divided by 9. Slot: Q55 of 2021 (identities). "
    "Next: a + b when a³ + b³ and ab are given.",
    calc="6")
add(G, "If A = {1, 2, 3, 4, 5} and B = {4, 5, 6, 7}, then (A ∪ B) − (A ∩ B) is:",
    ["{1, 2, 3, 6, 7}", "{4, 5}", "{1, 2, 3, 4, 5, 6, 7}", "{1, 2, 3}"],
    "A ∪ B (everything in A or B) = {1, 2, 3, 4, 5, 6, 7}. A ∩ B (in both) = {4, 5}. Take the common elements out of the union: {1, 2, 3, 6, 7}. "
    "Trap: {1, 2, 3} is A − B, which leaves out the elements that are only in B. Slot: Q78 and Q83 of 2021 (sets). "
    "Next: the number of elements in A ∪ B, or the number of subsets of A ∩ B.",
    nocalc=True)
add(G, "If 5^(x − 2) = 125, then x = ?",
    ["5", "3", "2", "7"],
    "125 = 5³. When the bases are equal the powers must be equal: x − 2 = 3, so x = 5. "
    "Trap: 3 is the power, not x. Slot: Q65 of 2021 (indices). Next: 3^(2x − 1) = 81, or 2^(x + 1) = 4^(x − 2).",
    calc="5")
add(G, "If 2 is a root of the equation 2x² + kx − 6 = 0, then the other root is:",
    ["−3/2", "3/2", "−3", "−1"],
    "The product of the roots is c/a = −6/2 = −3. One root is 2, so the other is −3 ÷ 2 = −3/2. "
    "Check: putting x = 2 gives 8 + 2k − 6 = 0, so k = −1, and the sum of the roots is −k/2 = 1/2, which equals 2 − 3/2 ✓. "
    "Trap: −1 is the value of k. Slot: Q64 and Q72 of 2021 (quadratics). Next: find k first, or find the other root when the sum is given.",
    calc="-3/2")
add(G, "The sum of the first 5 terms of an A.P. is 25 and the sum of the first 10 terms is 100. The common difference is:",
    ["2", "3", "5", "6"],
    "S₅ = 5/2 × (2a + 4d) = 25, so 2a + 4d = 10. S₁₀ = 10/2 × (2a + 9d) = 100, so 2a + 9d = 20. Subtract: 5d = 10 and d = 2. Then a = 1. "
    "Check: 1, 3, 5, 7, 9 add up to 25, and ten terms of the odd numbers add up to 100. Trap: 1 is the first term, not the difference. "
    "Slot: Q75 and Q76 of 2021 (sum of n terms). Next: the 15th term of this A.P. (= 29).",
    calc="2")

# ============================================================ MENSURATION (3)
add(M, "A rectangular park is 40 m long and 30 m wide. A path 2 m wide runs inside the park along all four sides. The area of the path is:",
    ["264 m²", "240 m²", "936 m²", "296 m²"],
    "Whole park = 40 × 30 = 1,200 m². The path takes 2 m from each side, so the inner rectangle is (40 − 4) × (30 − 4) = 36 × 26 = 936 m². "
    "Area of the path = 1,200 − 936 = 264 m². Trap: 936 m² is the area left inside; 240 m² forgets the corners. Slot: Q86 to Q88 of 2021 (mensuration). "
    "Next: a path outside the park, or the cost of paving it.",
    calc="40*30-36*26")
add(M, "A solid cuboid of dimensions 12 cm × 9 cm × 8 cm is melted and recast into small cubes of side 3 cm. How many cubes are formed?",
    ["32", "36", "24", "27"],
    "Volume of the cuboid = 12 × 9 × 8 = 864 cm³. Volume of one cube = 3³ = 27 cm³. Number of cubes = 864 ÷ 27 = 32. "
    "Trap: 36 and 24 come from dividing one side at a time and mixing the numbers. Slot: Q88 of 2021 (3D volume). "
    "Next: a cylinder melted into spheres, or the surface area of the cubes.",
    calc="12*9*8/27")
add(M, "The sides of a triangle are 13 cm, 14 cm and 15 cm. Its area is:",
    ["84 cm²", "91 cm²", "42 cm²", "168 cm²"],
    "Heron's formula: s = (13 + 14 + 15) ÷ 2 = 21. Area = √[s(s − a)(s − b)(s − c)] = √(21 × 8 × 7 × 6) = √7,056 = 84 cm². "
    "Check: with base 14 the height is 12, and ½ × 14 × 12 = 84. Trap: 168 is twice the area (base × height with no ½). Slot: Q86 to Q88 of 2021 (area). "
    "Next: the height on the longest side (= 11.2 cm), or the same with sides 5, 12, 13.",
    calc="84")

# ============================================================ STATISTICS AND PROBABILITY (16)
add(S, "Two dice are thrown together. The probability that the difference between the two numbers is 2 is:",
    ["2/9", "1/6", "5/18", "1/9"],
    "The pairs with a difference of 2 are (1,3), (2,4), (3,5), (4,6) and their mirrors (3,1), (4,2), (5,3), (6,4): 8 pairs out of 36. 8/36 = 2/9. "
    "Trap: 1/9 counts only 4 pairs, one order each. Slot: Q80 to Q92 of 2021 (dice). Next: the difference is 0 (6 pairs, 1/6) or the product is a perfect square.",
    calc="2/9")
add(S, "A card is drawn at random from a well-shuffled pack of 52 cards. The probability that it is neither a face card (king, queen, jack) nor a spade is:",
    ["15/26", "27/52", "9/13", "10/13"],
    "Face cards = 12 and spades = 13, but 3 cards (the king, queen and jack of spades) are in both. Face card or spade = 12 + 13 − 3 = 22. Neither = 52 − 22 = 30, so 30/52 = 15/26. "
    "Trap: 27/52 forgets the overlap, so it takes away 12 + 13 = 25 cards and leaves 27. Slot: Q81 and Q92 of 2021 (cards). "
    "Next: a red card that is not a face card (20/52 = 5/13).",
    calc="30/52")
add(S, "A bag has 3 red and 2 blue balls. A ball is drawn, its colour is noted, and it is put back. Then a second ball is drawn. The probability that both balls are of the same colour is:",
    ["13/25", "2/5", "12/25", "1/2"],
    "The ball goes back, so each draw has the same chances: P(red) = 3/5 and P(blue) = 2/5. Both red = 3/5 × 3/5 = 9/25. Both blue = 2/5 × 2/5 = 4/25. Same colour = 9/25 + 4/25 = 13/25. "
    "Trap: 2/5 is the answer without replacement (6/20 + 2/20 = 8/20). Slot: Q85 of 2021 (two selections). Next: the colours are different (12/25).",
    calc="13/25")
add(S, "Three dice are thrown together. The probability that all three show the number 6 is:",
    ["1/216", "1/36", "1/18", "1/6"],
    "The three dice do not affect each other, so the chances multiply: 1/6 × 1/6 × 1/6 = 1/216. The total number of outcomes is 6³ = 216 and only one outcome (6, 6, 6) is favourable. "
    "Trap: 1/36 is the answer for two dice. Slot: Q80 to Q92 of 2021 (dice). Next: all three show the same number (6/216 = 1/36), or the sum is 3 or 18.",
    calc="1/216")
add(S, "A month is chosen at random from the twelve months of a year. The probability that it has 31 days is:",
    ["7/12", "1/2", "5/12", "2/3"],
    "The months with 31 days are January, March, May, July, August, October and December: 7 of 12. The probability is 7/12. "
    "Trap: 5/12 counts the months that do not have 31 days (February, April, June, September, November). Slot: Q81 of 2021 (counting favourable cases). "
    "Next: a month with exactly 30 days (4/12 = 1/3), or the name starting with J.",
    calc="7/12")
add(S, "For two events A and B, P(A) = 0.6, P(B) = 0.5 and P(A and B) = 0.3. The probability that neither A nor B happens is:",
    ["0.2", "0.1", "0.8", "0.3"],
    "First find P(A or B) = 0.6 + 0.5 − 0.3 = 0.8. The chance that neither happens is the rest: 1 − 0.8 = 0.2. "
    "Trap: 0.8 is the chance that at least one happens. Slot: Q91 of 2021 (probability of events). "
    "Next: only A happens (0.6 − 0.3 = 0.3), or exactly one of the two (0.5).",
    calc="1-(0.6+0.5-0.3)")
add(S, "A bag contains 3 green, 4 blue and 2 orange marbles. If a marble is picked at random then find the probability of not getting an orange marble:",
    ["7/9", "4/9", "1/4", "1/3"],
    "The bag has 3 + 4 + 2 = 9 marbles. Not orange = green or blue = 7. The probability is 7/9. Shortcut: 1 − 2/9 = 7/9. "
    "Trap: 4/9 is the chance of a blue marble. Slot: Q84 of 2021, asked word for word. Next: the same with two marbles drawn without replacement.",
    src="2021 Q84", calc="7/9")
add(S, "A die is rolled twice. The probability that the second number is greater than the first is:",
    ["5/12", "1/2", "1/3", "7/12"],
    "Of the 36 pairs, 6 have equal numbers. The other 30 are split evenly between 'second greater' and 'first greater', 15 each. So the probability is 15/36 = 5/12. "
    "Trap: 1/2 forgets the 6 equal pairs. Slot: Q80 to Q92 of 2021 (dice). Next: the second number is at least as large as the first (21/36 = 7/12).",
    calc="15/36")
add(S, "The odds in favour of an event are 3 : 5. The probability of the event is:",
    ["3/8", "3/5", "5/8", "2/5"],
    "Odds 3 : 5 mean 3 favourable cases against 5 not favourable, out of 3 + 5 = 8 in all. The probability is 3/8. "
    "Trap: 3/5 divides by the 'against' part instead of the total. Slot: Q91 of 2021 (probability language). Next: odds against an event are 3 : 5, so the probability is 5/8.",
    calc="3/8")
add(S, "The marks of 40 students are shown below. The median class is:\nMarks: 0–10, 10–20, 20–30, 30–40, 40–50\nNumber of students: 4, 8, 15, 8, 5",
    ["20 – 30", "10 – 20", "30 – 40", "40 – 50"],
    "Total = 4 + 8 + 15 + 8 + 5 = 40, so the median lies at the 40/2 = 20th student. Running totals: 4, 12, 27, 35, 40. The total first passes 20 in the class 20–30, so that is the median class. "
    "Trap: 10–20 is the class where the running total is just below 20; 30–40 is the class with the middle position of the list. Slot: Q100 of 2021 (grouped median). "
    "Next: the median itself with the formula l + [(N/2 − cf)/f] × h, which gives 20 + (8/15) × 10 = 25.33.",
    nocalc=True)
add(S, "The following table gives the marks of 20 students. Using the class marks, the mean is:\nMarks: 0–20, 20–40, 40–60\nNumber of students: 4, 10, 6",
    ["32", "30", "28", "35"],
    "The class mark is the middle of each class: 10, 30 and 50. Mean = Σ(f × x) ÷ Σf = (4 × 10 + 10 × 30 + 6 × 50) ÷ 20 = (40 + 300 + 300) ÷ 20 = 640 ÷ 20 = 32. "
    "Trap: 30 is the middle of the whole table, which ignores that more students are in the higher classes. Slot: Q99 of 2021 (grouped mean). "
    "Next: the mean by the assumed-mean method, or the modal class.",
    calc="(4*10+10*30+6*50)/20")
add(S, "In a pie chart, the angle of the sector for one item is 54°. The percent of the whole that this item shows is:",
    ["15%", "12%", "18%", "20%"],
    "The whole circle is 360°, which stands for 100%. So the share = 54/360 × 100 = 15%. "
    "Trap: 18% comes from dividing 54 by 3, but 1% of the circle is 3.6°, so 54 ÷ 3.6 = 15. Slot: Q94 to Q100 of 2021 (data in a chart). "
    "Next: the angle for 25% (= 90°), or the angle for Rs. 600 out of a total of Rs. 2,400.",
    calc="54/360*100")
add(S, "The point where the 'less than' ogive and the 'more than' ogive of a data set cross gives the value of the:",
    ["Median", "Mean", "Mode", "Range"],
    "An ogive is a graph of running totals. The 'less than' curve rises and the 'more than' curve falls, and they meet where exactly half the data is on each side. The value at that point is the median. "
    "Trap: the mode comes from the highest bar of a histogram, not from an ogive. Slot: Q100 of 2021 (median). "
    "Next: how the mode is read from a histogram, or what the class mark is.",
    nocalc=True)
add(S, "The mean marks of 40 students are 53. The mean marks of the first 25 students are 50. The mean marks of the remaining students are:",
    ["58", "56", "55", "57"],
    "Use totals. Total of all 40 = 40 × 53 = 2,120. Total of the first 25 = 25 × 50 = 1,250. The remaining 15 have 2,120 − 1,250 = 870, so their mean is 870 ÷ 15 = 58. "
    "Trap: the two groups have different sizes (25 and 15), so you cannot guess the mean of the rest by a simple average; use totals. "
    "Slot: Q94 to Q97 of 2021 (averages). Next: the mean of all 40 when the two group means are given.",
    calc="(40*53-25*50)/15")
add(S, "The standard deviation of a set of observations is 4. Each observation is multiplied by 3 and then 5 is added. The standard deviation of the new set is:",
    ["12", "17", "9", "4"],
    "Adding a number to every observation only slides the data along, so the spread (standard deviation) does not change. Multiplying by 3 stretches the spread 3 times. So the new SD = 4 × 3 = 12. "
    "Trap: 17 treats the SD like the mean (4 × 3 + 5). The mean follows both steps, but the SD ignores the added 5. Slot: Q99 of 2021 (spread). "
    "Next: the variance (it becomes 9 times as large), or the mean after the same change.",
    calc="12")
add(S, "The harmonic mean of 2 and 6 is:",
    ["3", "4", "√12", "2"],
    "For two numbers, the harmonic mean = 2ab ÷ (a + b) = 2 × 2 × 6 ÷ (2 + 6) = 24 ÷ 8 = 3. "
    "Trap: 4 is the arithmetic mean and √12 (about 3.46) is the geometric mean. For two positive numbers, harmonic ≤ geometric ≤ arithmetic: 3 < 3.46 < 4. "
    "Slot: Q94 of 2021 (the geometric mean of two numbers is its neighbour). Next: the harmonic mean of 3 and 6 (= 4), or the three means of 4 and 16.",
    calc="2*2*6/(2+6)")
