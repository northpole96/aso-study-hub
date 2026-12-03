# Maths Mock 07 (3 Dec 2026): redo set after Maths Mock 06, on the 2021 distribution (17 Arithmetic, 14 Algebra,
# 3 Mensuration, 16 Statistics and Probability). The user pasted the Mock 06 report (28 right, 6 wrong, 16 skipped)
# and then solved 7 of the skipped questions by hand, all correct: the skips were about time, not knowledge.
# 22 redo questions (every wrong and skipped one, options reshuffled, "Redo · M06 Qn"), 14 same-rule twins
# ("Same rule · M06 Qn", each kept apart from its redo) and 14 new questions, in the 2021 booklet order.
# First option is the right one (the builder shuffles). Redo questions are copied from Mock 06 by redo(n).
import os, runpy

META = dict(
    paper="maths",
    title="ASO Maths Mock 07 (redo set, 2021 pattern, 50 marks)",
    hub_title="Maths Mock 07 · redo, 2021 pattern",
    masthead="Maths M07",
    heading="Paper II (B) · Mathematics · Mock 07 (redo set)",
    tagline="Your 22 missed questions from Mock 06,<br>14 <b>same-rule twins</b> and 14 new ones,<br>in the <b>2021 paper's mix</b>: 17 / 14 / 3 / 16.",
    key="aso-maths-mock-2027-7",
    code="MA07",
    out="ASO-Maths-Mock-2027-7.html",
    minutes=45,
    seed=20261204,
    order="given",
    weights_note="Topic counts copy the 2021 paper (17 arithmetic, 14 algebra, 3 mensuration, 16 statistics and probability). The 2025 mix is not used here.",
    date="3 Dec 2026",
    draw="redo set: all 22 wrong or skipped questions of Maths Mock 06, 14 same-rule twins, 14 new questions; 2021 booklet order (17/14/3/16)",
    intro=[
        "This is the redo set for Maths Mock 06 (28 right, 6 wrong, 16 skipped). Every question you got wrong or skipped is back, "
        "with its options in a new order. Each redo question starts its explanation with 'Redo · M06'. Fourteen twins test the same rule "
        "with new numbers or a new ask, and their explanations start with 'Same rule · M06'. The other 14 questions are new.",
        "You solved seven of your skipped questions correctly when you had time, so this mock is about speed and nerve more than new ideas. "
        "Give each question about 50 seconds. If it needs more, mark it and move on, then come back. In the last five minutes, "
        "guess on anything where you can cross out one option: a blank costs a full mark, a wrong answer only a quarter.",
    ],
)

Q = []
def add(s, q, o, e, k="one", n=False, c=False, a=None, **x):
    d = dict(s=s, q=q, o=o, e=e, k=k, n=n, c=c, a=a); d.update(x); Q.append(d)

A = "Arithmetic"
G = "Algebra"
M = "Mensuration"
S = "Statistics & Probability"

# Mock 06 is in booklet order, so M06 Qn = its Q[n-1]
M6 = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "maths_mock2021_5_questions.py"))["Q"]
WRONG = {10, 13, 15, 21, 25, 38}
def redo(n):
    q = dict(M6[n - 1])
    was = "Last time you got it wrong. " if n in WRONG else "Last time you skipped it. "
    q["e"] = "Redo · M06 Q%d. %s%s" % (n, was, q["e"])
    Q.append(q)

# ============================================================ ARITHMETIC (17)
add(A, "The value of (3√2 + 2√3)(3√2 − 2√3) is:",
    ["6", "30", "12", "18"],
    "This is (a + b)(a − b) = a² − b². Here a² = (3√2)² = 9 × 2 = 18 and b² = (2√3)² = 4 × 3 = 12. So the value is 18 − 12 = 6. "
    "Trap: 30 adds the two squares instead of taking one from the other. Slot: Q63 of 2021 (roots and surds). "
    "Next: (√7 + √3)(√7 − √3), or the value of a surd expression after rationalising.",
    calc="18-12")
redo(13)
add(A, "15% of 40% of a number is 54. The number is:",
    ["900", "360", "90", "810"],
    "15% of 40% = 0.15 × 0.4 = 0.06 = 6% of the number. So 6% of the number = 54 and the number = 54 ÷ 0.06 = 900. "
    "Trap: 90 is 54 ÷ 0.6, which slips one decimal place. Slot: Q57 of 2021 (percent). "
    "Next: 20% of 30% of a number is 48, or a number increased by 10% and then by 20%.",
    calc="54/(0.15*0.4)")
redo(10)
add(A, "The H.C.F. of 36, 60 and 84 is:",
    ["12", "6", "24", "4"],
    "36 = 2² × 3², 60 = 2² × 3 × 5 and 84 = 2² × 3 × 7. Take what is common to all three, with the smallest power: 2² × 3 = 12. "
    "Check: 36 ÷ 12 = 3, 60 ÷ 12 = 5 and 84 ÷ 12 = 7, and 3, 5, 7 have nothing in common. Trap: 6 stops one common factor too early. "
    "Slot: Q52 and Q53 of 2021 (H.C.F. and L.C.M.). Next: the L.C.M. of the same three numbers (1,260), or the greatest number that divides 36, 60, 84 leaving no remainder.",
    calc="math.gcd(math.gcd(36,60),84)")
add(A, "Which of the following fractions is the smallest: 2/3, 4/7, 5/8, 7/12?",
    ["4/7", "7/12", "5/8", "2/3"],
    "Same rule · M06 Q15. Change each to a decimal: 2/3 = 0.667, 4/7 = 0.571, 5/8 = 0.625, 7/12 = 0.583. The smallest is 4/7. "
    "Quick method: compare how far each is from 1. 2/3 is 1/3 short, 4/7 is 3/7 short, 5/8 is 3/8 short, 7/12 is 5/12 short. The biggest gap (3/7 = 0.43) is the smallest fraction. "
    "Trap: 7/12 looks small because its numbers are big, but it is nearer to 0.6 than 4/7. Slot: Q51 of 2021 (fractions).",
    calc="4/7")
redo(11)
add(A, "The speed of a boat in still water is 9 km/h and the speed of the stream is 3 km/h. The boat goes 24 km downstream and comes back. The total time taken is:",
    ["6 hours", "5 hours", "4 hours", "8 hours"],
    "Downstream the speed adds: 9 + 3 = 12 km/h, so the time is 24 ÷ 12 = 2 hours. Upstream the speed is taken away: 9 − 3 = 6 km/h, so the time is 24 ÷ 6 = 4 hours. "
    "Total = 2 + 4 = 6 hours. Trap: 4 hours uses the still-water speed of 9 km/h one way (24 ÷ 9 + ...) or forgets the slow upstream trip. "
    "Slot: Q61 of 2021 (speed and time, in the 2025 style). Next: the speed of the stream when the two times are given.",
    calc="24/12+24/6")
add(A, "In an examination, 75% of the candidates passed in Physics and 65% passed in Chemistry. 15% failed in both subjects. What percent passed in both?",
    ["55%", "40%", "45%", "65%"],
    "Same rule · M06 Q13. Those who passed in at least one subject = 100 − 15 = 85%. Add the two groups and take away the overlap that was counted twice: "
    "75 + 65 − both = 85, so both = 140 − 85 = 55%. Trap: 40% comes from 140 − 100 and forgets those who failed both. "
    "Slot: Q58 of 2021 (percent, as sets). Next: the percent who passed in Physics only (75 − 55 = 20%).",
    calc="75+65-85")
add(A, "A man sells an article at a loss of 20%. If he had sold it for Rs. 240 more, he would have gained 10%. The cost price of the article is:",
    ["Rs. 800", "Rs. 720", "Rs. 600", "Rs. 1,000"],
    "Let the cost price be 100. Selling at a 20% loss gives 80. Selling at a 10% gain gives 110. The gap is 30 out of 100. "
    "So 30% of the cost price = Rs. 240 and the cost price = 240 ÷ 0.30 = Rs. 800. Check: 80% of 800 = 640 and 110% of 800 = 880, and 880 − 640 = 240 ✓. "
    "Trap: Rs. 600 uses a gap of 40 (20 + 20) instead of 20 + 10. Slot: Q59 of 2021 (profit and loss). Next: the same with a loss of 10% and a gain of 15%.",
    calc="240/0.3")
redo(15)
add(A, "The simple interest on a sum of money for 3 years at 6% per annum is Rs. 900. What is the compound interest on the same sum for 2 years at 10% per annum?",
    ["Rs. 1,050", "Rs. 1,000", "Rs. 1,100", "Rs. 525"],
    "Same rule · M06 Q10. Step 1, the sum: 900 = P × 6 × 3 ÷ 100 = 0.18 P, so P = Rs. 5,000. "
    "Step 2, CI for 2 years at 10%: 5,000 × (1.1² − 1) = 5,000 × 0.21 = Rs. 1,050. "
    "Trap: Rs. 1,000 is the simple interest for 2 years at 10%; it leaves out the interest on interest (Rs. 50). Slot: Q60 of 2021 (CI and SI).",
    calc="5000*(1.1**2-1)")
add(A, "A can do a piece of work in 15 days and B can do it in 10 days. They work together for 3 days and then A leaves. In how many more days will B finish the rest alone?",
    ["5 days", "4 days", "6 days", "7 days"],
    "In one day A and B together do 1/15 + 1/10 = 2/30 + 3/30 = 5/30 = 1/6. In 3 days they do 3 × 1/6 = 1/2 of the work. The rest is 1/2. "
    "B does 1/10 a day, so 1/2 takes (1/2) ÷ (1/10) = 5 days. Trap: 3 days forgets that half the work is still left, and 7 days takes the 10 days of B alone and subtracts 3. "
    "Slot: Q61 of 2021 (work). Next: B leaves after 3 days and A finishes the rest (1/2 ÷ 1/15 = 7.5 days).",
    calc="(1-3*(1/15+1/10))/(1/10)")
add(A, "If A : B = 3 : 4 and B : C = 6 : 7, then A : B : C = ?",
    ["9 : 12 : 14", "3 : 4 : 7", "9 : 8 : 7", "3 : 8 : 7"],
    "Same rule · M06 Q11. B is 4 in the first ratio and 6 in the second. The L.C.M. of 4 and 6 is 12. Multiply the first ratio by 3: A : B = 9 : 12. Multiply the second by 2: B : C = 12 : 14. "
    "So A : B : C = 9 : 12 : 14. Trap: 3 : 4 : 7 just joins the first and last numbers. Slot: Q67 of 2021 (ratio and proportion).",
    nocalc=True)
add(A, "A vessel has 35 litres of a mixture of milk and water in the ratio 4 : 3. How much milk must be added to make the ratio 3 : 1?",
    ["25 litres", "20 litres", "30 litres", "45 litres"],
    "Milk = 4/7 × 35 = 20 litres and water = 3/7 × 35 = 15 litres. The water stays at 15, so for 3 : 1 the milk must be 3 × 15 = 45 litres. "
    "Milk to add = 45 − 20 = 25 litres. Check: 45 : 15 = 3 : 1 ✓. Trap: 45 litres is the milk needed in all, not the milk to add. Slot: Q67 of 2021 (ratio, mixtures). "
    "Next: how much water to add to make the ratio 1 : 1.",
    calc="3*15-20")
add(A, "A single discount equal to two successive discounts of 25% and 20% is:",
    ["40%", "45%", "35%", "60%"],
    "Take the price as 100. After 25% off: 75. After 20% off that: 75 × 0.8 = 60. The total fall is 100 − 60 = 40%. "
    "Trap: 45% just adds 25 + 20, but the second discount is on the reduced price. And 60% is the price left, not the discount. "
    "Slot: Q59 of 2021 (profit and loss, discount). Next: successive increases of 10% and 20% (32%).",
    calc="100-75*0.8")
add(A, "The remainder when 2⁵⁰ is divided by 7 is:",
    ["4", "2", "1", "3"],
    "The powers of 2 leave remainders 2, 4, 1 when divided by 7, and then repeat every 3 steps (2³ = 8 leaves 1). Divide the power by 3: 50 ÷ 3 leaves a remainder of 2, so 2⁵⁰ leaves the same as 2², which is 4. "
    "Trap: 1 is the remainder for a power that is a multiple of 3, and 2 is the remainder for 2¹. Slot: Q52 of 2021 (number system, remainders). Next: the remainder when 3⁴⁰ is divided by 5.",
    calc="(2**50)%7", a=0)
# ============================================================ ALGEBRA (14)
add(G, "If (x + 2) is a factor of x³ + 3x² + kx + 6, then k = ?",
    ["5", "−5", "2", "−2"],
    "If (x + 2) is a factor, the polynomial is zero at x = −2. Put x = −2: −8 + 12 − 2k + 6 = 0, so 10 − 2k = 0 and k = 5. "
    "Check: with k = 5 the value at −2 is −8 + 12 − 10 + 6 = 0 ✓. Trap: −5 slips the sign when moving 2k across. Slot: Q65 to Q68 of 2021 (polynomials, factor theorem). "
    "Next: the remainder when the same polynomial is divided by (x − 1).",
    calc="(10)/2")
redo(18)
add(G, "How many three-digit numbers leave the remainder 3 when divided by 7?",
    ["129", "128", "130", "142"],
    "Same rule · M06 Q25. Such numbers are 101, 108, ..., 997 (7 × 14 + 3 = 101 and 7 × 142 + 3 = 997). They form an A.P. with d = 7, so n = (997 − 101) ÷ 7 + 1 = 129. "
    "Trap: 128 forgets the '+ 1', and 142 is the multiplier of the last number, not the count. Slot: Q74 to Q77 of 2021 (A.P., count of terms).",
    calc="(997-101)/7+1")
redo(21)
add(G, "If A = {1, 2, 3}, B = {2, 3, 4} and C = {3, 4, 5}, then A ∩ (B ∪ C) is:",
    ["{2, 3}", "{3}", "{1, 2, 3}", "{2, 3, 4}"],
    "First B ∪ C (in B or C) = {2, 3, 4, 5}. Then take what A has in common with it: A = {1, 2, 3}, and 2 and 3 are in B ∪ C, but 1 is not. So A ∩ (B ∪ C) = {2, 3}. "
    "Trap: {3} is A ∩ B ∩ C (in all three). Slot: Q78 and Q83 of 2021 (sets). Next: (A ∩ B) ∪ (A ∩ C), which gives the same set, or A − (B ∩ C).",
    nocalc=True)
redo(19)
add(G, "The sum of the first 6 terms of an A.P. is 57 and the sum of the first 12 terms is 222. The common difference is:",
    ["3", "2", "4", "6"],
    "Same rule · M06 Q31. S₆ = 6/2 × (2a + 5d) = 57, so 2a + 5d = 19. S₁₂ = 12/2 × (2a + 11d) = 222, so 2a + 11d = 37. Subtract: 6d = 18 and d = 3. Then a = 2. "
    "Check: 2, 5, 8, 11, 14, 17 add up to 57 ✓. Trap: 2 is the first term, not the difference. Slot: Q75 and Q76 of 2021 (sum of n terms).",
    calc="(37-19)/6")
redo(25)
add(G, "If one root of the equation 2x² − 9x + k = 0 is twice the other root, then k = ?",
    ["9", "18", "4.5", "27/4"],
    "Let the roots be m and 2m. Their sum is 9/2, so 3m = 9/2 and m = 3/2. The roots are 3/2 and 3. Their product is k/2, so k/2 = 9/2 and k = 9. "
    "Check: 2x² − 9x + 9 = (2x − 3)(x − 3) ✓. Trap: 9/2 is the product of the roots, not k. Slot: Q64 of 2021 (a quadratic from its roots). "
    "Next: roots in the ratio 2 : 3, or roots that are reciprocals of each other.",
    calc="9")
redo(27)
add(G, "If the roots of the equation x² − 7x + k = 0 differ by 3, then k = ?",
    ["10", "7", "12", "4"],
    "Same rule · M06 Q18. Let the roots be m and m + 3. Their sum is 7, so 2m + 3 = 7 and m = 2. The roots are 2 and 5, and the product is k = 10. "
    "Check: x² − 7x + 10 = (x − 2)(x − 5). Trap: 7 is the sum of the roots, not the product. Slot: Q64 of 2021 (a quadratic from its roots).",
    calc="10")
redo(28)
add(G, "For which value of k does the pair of equations 2x − 5y = 8 and −6x + 15y = k have infinitely many solutions?",
    ["−24", "24", "8", "−8"],
    "Same rule · M06 Q21. Infinitely many solutions need a₁/a₂ = b₁/b₂ = c₁/c₂. Here 2/(−6) = −5/15 = −1/3, so we need 8/k = −1/3 and k = −24. "
    "Check: multiply the first equation by −3 and you get −6x + 15y = −24, the same line. Trap: 24 forgets the sign. Slot: Q71 and Q73 of 2021 (kinds of solutions).",
    calc="-24")
redo(31)

# ============================================================ MENSURATION (3)
add(M, "The sides of a triangle are 9 cm, 10 cm and 17 cm. Its area is:",
    ["36 cm²", "72 cm²", "18 cm²", "45 cm²"],
    "Same rule · M06 Q34. Heron's formula: s = (9 + 10 + 17) ÷ 2 = 18. Area = √[18 × (18 − 9) × (18 − 10) × (18 − 17)] = √(18 × 9 × 8 × 1) = √1,296 = 36 cm². "
    "Trap: 72 cm² is twice the area (no ½ used when the height is guessed from a side). Slot: Q86 to Q88 of 2021 (area).",
    calc="36")
add(M, "The radius of the base of a cone is 7 cm and its slant height is 25 cm. Its volume is (take π = 22/7):",
    ["1,232 cm³", "3,696 cm³", "1,100 cm³", "550 cm³"],
    "First find the height: h = √(25² − 7²) = √(625 − 49) = √576 = 24 cm. Volume = ⅓ π r² h = ⅓ × 22/7 × 49 × 24 = 1,232 cm³. "
    "Trap: 3,696 cm³ leaves out the ⅓, and 550 cm³ uses the slant height 25 in place of the height. Slot: Q88 of 2021 (3D volume). "
    "Next: the curved surface area of the same cone (π r l = 550 cm²).",
    calc="22/7*49*24/3")
redo(34)

# ============================================================ STATISTICS AND PROBABILITY (16)
redo(37)
add(S, "Three dice are thrown together. The probability that all three show an even number is:",
    ["1/8", "3/8", "1/2", "1/6"],
    "Same rule · M06 Q38. Each die shows an even number (2, 4 or 6) with probability 3/6 = 1/2. The dice do not affect each other, so the chances multiply: 1/2 × 1/2 × 1/2 = 1/8. "
    "Trap: 1/2 is the answer for one die. Slot: Q80 to Q92 of 2021 (dice). Next: none of the three shows a 6 (125/216).",
    calc="1/8")
redo(42)
add(S, "A number is chosen at random from the numbers 1 to 30. The probability that it is a perfect square or a perfect cube is:",
    ["7/30", "4/15", "1/6", "1/5"],
    "Perfect squares: 1, 4, 9, 16, 25 (5 numbers). Perfect cubes: 1, 8, 27 (3 numbers). The number 1 is in both lists, so count it once: 5 + 3 − 1 = 7 numbers. The probability is 7/30. "
    "Trap: 4/15 (= 8/30) counts the number 1 twice. Slot: Q81 of 2021 (counting favourable cases). Next: a prime or a multiple of 5, or a number divisible by both 2 and 3.",
    calc="7/30")
redo(40)
add(S, "Two dice are thrown together. The probability that the difference between the two numbers is 3 is:",
    ["1/6", "1/12", "1/9", "5/18"],
    "Same rule · M06 Q35. The pairs with a difference of 3 are (1,4), (2,5), (3,6) and their mirrors (4,1), (5,2), (6,3): 6 pairs out of 36. 6/36 = 1/6. "
    "Trap: 1/12 counts only 3 pairs, one order each. Slot: Q80 to Q92 of 2021 (dice).",
    calc="1/6")
redo(44)
redo(45)
add(S, "The standard deviation of a set of observations is 5. Each observation is multiplied by 4 and then 3 is subtracted. The standard deviation of the new set is:",
    ["20", "17", "23", "5"],
    "Same rule · M06 Q49. Subtracting a number from every observation only slides the data along, so the spread does not change. Multiplying by 4 stretches the spread 4 times. New SD = 5 × 4 = 20. "
    "Trap: 17 treats the SD like the mean (5 × 4 − 3). Slot: Q99 of 2021 (spread).",
    calc="20")
redo(47)
redo(35)
add(S, "The marks of 50 students are shown below. The median class is:\nMarks: 0–20, 20–40, 40–60, 60–80, 80–100\nNumber of students: 5, 9, 16, 12, 8",
    ["40 – 60", "20 – 40", "60 – 80", "80 – 100"],
    "Same rule · M06 Q44. Total = 5 + 9 + 16 + 12 + 8 = 50, so the median lies at the 50/2 = 25th student. Running totals: 5, 14, 30, 42, 50. The total first passes 25 in the class 40–60, so that is the median class. "
    "Trap: 20–40 is the class where the running total is just below 25. Slot: Q100 of 2021 (grouped median).",
    nocalc=True)
redo(49)
redo(38)
add(S, "A die is rolled twice. The probability that the second number is greater than the first by exactly 1 is:",
    ["5/36", "5/18", "1/6", "5/12"],
    "Same rule · M06 Q42. The pairs (first, second) are (1,2), (2,3), (3,4), (4,5) and (5,6): 5 pairs out of 36. The probability is 5/36. "
    "Trap: 5/12 is the answer for 'the second is greater than the first' (15 pairs). Slot: Q80 to Q92 of 2021 (dice).",
    calc="5/36")
redo(50)

if __name__ == "__main__":
    from collections import Counter
    print(len(Q), Counter(q["s"] for q in Q))
