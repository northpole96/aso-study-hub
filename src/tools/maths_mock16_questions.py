# Maths Mock 16 (1 Jan 2027, user: "make another set math mock exam level"): real exam level, like Mock 15.
# Plan: draw.py maths --n 50 --seed 482913 (26 / 11 / 4 / 9). Exact past questions: 2025 Q58, 2025 Q53 (both drawn).
# v = O (old sum), K (known concept, new ask), N (concept not asked in 2015-2025). First option is right; the builder shuffles.
META = dict(
    paper="maths",
    title="ASO Maths Mock 16 (50 marks)",
    hub_title="Maths Mock 16 · real exam level · 50 marks",
    masthead="Maths M16",
    heading="Paper II (B) · Mathematics · Mock 16 · Real exam level",
    tagline="50 questions, 50 marks, at the <b>level of the real papers</b>.<br>20 old sums, 26 known concepts asked another way,<br>4 concepts the papers have not asked yet.",
    key="aso-maths-mock-2027-16",
    code="MA16",
    out="maths/mocks/mock-16.html",
    minutes=45,
    seed=20270102,
    order="given",
    weights_note="2021 and 2025 at full weight, 2015 and 2018 at half; 26 arithmetic, 11 algebra, 4 mensuration, 9 statistics and probability.",
    date="1 Jan 2027",
    draw="python3 scripts/draw.py maths --n 50 --seed 482913",
    intro=[
        "This is a second paper at the real exam level, built like Mock 15 with all new sums. Twenty questions are old sums: two past questions word for word and eighteen with new numbers. "
        "Twenty-six use a concept from the past papers but ask it another way. Four use a concept the four past papers have not asked. Each question is worth one mark and a wrong answer costs a quarter mark.",
        "The order is the real booklet's: arithmetic (26), algebra (11), mensuration (4), then statistics with probability (9). "
        "Most questions need one or two steps. The long one is the contract sum with 117 men (a real 2025 question): leave it for the end if it slows you down. "
        "Press Copy answers at the end to get a report you can paste into the chat.",
    ],
)
Q, LEVEL = [], []
def add(v, s, q, o, e, k="one", n=False, c=False, a=None, **x):
    LEVEL.append(v)
    d = dict(s=s, q=q, o=o, e=e, k=k, n=n, c=c, a=a); d.update(x); Q.append(d)
A, G, M, S = "Arithmetic", "Algebra", "Mensuration", "Statistics & Probability"

# ============================================================ ARITHMETIC (26)
add("O", A, "1/(5·7) + 1/(7·9) + 1/(9·11) + 1/(11·13) = ?",
    ["4/65", "8/65", "1/65", "4/13"],
    "The two numbers in each bottom differ by 2, so each term = ½ × (1/first − 1/second). The middle parts cancel: ½ × (1/5 − 1/13) = ½ × 8/65 = 4/65. "
    "Trap: 8/65 forgets the ½. Family: series of fractions (2018 Q51, 2021 Q51). Next: the same series with a gap of 4.",
    calc="1/35+1/63+1/99+1/143")
add("O", A, "The sum of two numbers is 2490. If 6.5% of one number is equal to 8.5% of the other, then the numbers are:",
    ["1411, 1079", "989, 1501", "1011, 1479", "1401, 1089"],
    "6.5 × first = 8.5 × second, so first : second = 8.5 : 6.5 = 17 : 13. Total parts = 30 and 2490 ÷ 30 = 83. The numbers are 17 × 83 = 1411 and 13 × 83 = 1079. "
    "Shortcut: one number must be a multiple of 17 and the other of 13. The smaller per cent goes with the bigger number. Next: the difference of the numbers is given in place of the sum.",
    nocalc=True, src="2025 Q58")
add("K", A, "The smallest number that must be subtracted from 2950 to make it a perfect square is:",
    ["34", "54", "75", "25"],
    "54² = 2916 and 55² = 3025. The perfect square just below 2950 is 2916, so subtract 2950 − 2916 = 34. "
    "Trap: 75 is the number to be added (3025 − 2950); 54 is the square root. Family: square roots (2025 Q99 asked the number to be added to 1780). Next: the least number to multiply by to get a perfect square.",
    calc="2950-54**2")
add("O", A, "A man crosses a 750 m long street in 6 minutes. His speed in km per hour is:",
    ["7.5", "4.5", "12.5", "8"],
    "In 6 minutes he walks 750 m. One hour has 10 such parts, so he walks 7,500 m = 7.5 km in an hour. "
    "Trap: 12.5 is 750 ÷ 60, which changes nothing into km per hour. Family: speed and time (2018 Q62, 2021 Q62, 2025 Q54 and Q64). Next: the time for a bridge at a given speed.",
    calc="750/360*3.6")
add("K", A, "7.5 × 7.5 + 2 × 7.5 × 2.5 + 2.5 × 2.5 = ?",
    ["100", "62.5", "25", "81.25"],
    "This is a² + 2ab + b² = (a + b)² with a = 7.5 and b = 2.5. (7.5 + 2.5)² = 10² = 100. "
    "Trap: 62.5 leaves out the middle part (7.5² + 2.5² = 62.5); 25 is (a − b)². Family: simplification by an identity (2018 Q55, 2021 Q55). Next: a minus sign in the middle.",
    calc="7.5**2+2*7.5*2.5+2.5**2")
add("O", A, "If 6 pens are bought for Rs. 5 and sold at 5 for Rs. 6, the gain per cent is:",
    ["44%", "20%", "36%", "40%"],
    "Take 30 pens. Cost = 30 ÷ 6 × 5 = Rs. 25. Selling price = 30 ÷ 5 × 6 = Rs. 36. Gain = 11 on 25 = 44%. "
    "Shortcut: (6 × 6) ÷ (5 × 5) = 36/25 = 1.44. Trap: 20% uses the change only once. Family: profit and loss (2018 Q59, 2021 Q59, 2025 Q72). Next: how many to sell for a rupee to gain a given per cent.",
    calc="(36-25)/25*100")
add("K", A, "∛216 × ⁴√81 = ?",
    ["18", "54", "24", "36"],
    "∛216 = 6, because 6 × 6 × 6 = 216. ⁴√81 = 3, because 3 × 3 × 3 × 3 = 81. The product is 6 × 3 = 18. "
    "Trap: 54 takes √81 = 9 in place of the fourth root. Family: surds and indices (2018 Q63, 2021 Q63). Next: (216)^(2/3) = 36.",
    calc="6*3")
add("O", A, "A train 140 metres long takes 7 seconds to cross a man walking at 6 kmph in a direction opposite to that of the train. Find the speed of the train.",
    ["66 kmph", "72 kmph", "78 kmph", "60 kmph"],
    "Speed of the train and the man together = 140 ÷ 7 = 20 m/s = 20 × 18/5 = 72 kmph. Opposite directions add, so the train = 72 − 6 = 66 kmph. "
    "Trap: 72 is the joint speed; 78 is the answer when the man walks the same way. Family: trains (2025 Q59 and Q82). Next: the man walks in the same direction.",
    calc="140/7*3.6-6")
add("O", A, "A contract is to be completed in 46 days and 117 men were set to work, each working 8 hours a day. After 33 days, 4/7 of the work is completed. How many additional men may be employed so that the work may be completed in time, each man now working 9 hours a day?",
    ["81", "85", "90", "80"],
    "Work done so far = 117 × 33 × 8 = 30,888 man-hours, which is 4/7 of the work. So 3/7 of the work = 30,888 × 3/4 = 23,166 man-hours. "
    "Days left = 46 − 33 = 13, at 9 hours a day = 117 hours for each man. Men needed = 23,166 ÷ 117 = 198. Extra men = 198 − 117 = 81. "
    "Shortcut: 13 × 9 = 117 cancels the 117 men, so men needed = 33 × 8 × 3/4 = 198. Next: the hours stay the same and only men are added.",
    calc="117*33*8*3/4/(13*9)-117", src="2025 Q53")
add("K", A, "The greatest number of four digits which is exactly divisible by 47 is:",
    ["9964", "9952", "9987", "9917"],
    "The greatest four-digit number is 9999. 9999 ÷ 47 = 212 with remainder 35. So the answer is 9999 − 35 = 9964. "
    "Check: 47 × 212 = 9964 ✓. Trap: 9917 is 47 × 211, one step too low. Family: number system (2018 Q52 asked the least five-digit number divisible by 41; 2025 Q56). Next: the least four-digit number divisible by 47.",
    calc="9999-35")
add("K", A, "Two pipes A and B can fill a tank in 20 minutes and 30 minutes respectively. Both are opened together and A is closed after 8 minutes. How many more minutes will B take to fill the tank?",
    ["10 minutes", "18 minutes", "12 minutes", "20 minutes"],
    "Together they fill 1/20 + 1/30 = 1/12 in a minute, so 8 minutes fill 8/12 = 2/3. The remaining 1/3 is filled by B alone: 1/3 of 30 = 10 minutes. "
    "Trap: 18 minutes is the total time from the start. Family: pipes and cisterns (2025 Q74, Q91 and Q97). Next: after how many minutes should A be closed so that the tank fills in 24 minutes?",
    calc="(1-8*(1/20+1/30))*30")
add("O", A, "A sum was put at simple interest at a certain rate for 5 years. Had it been put at 2% higher rate, it would have fetched Rs. 450 more. Find the sum.",
    ["Rs. 4,500", "Rs. 2,250", "Rs. 9,000", "Rs. 4,050"],
    "2% more each year for 5 years = 10% more of the sum. 10% of the sum = 450, so the sum = Rs. 4,500. You do not need the first rate. "
    "Trap: Rs. 9,000 and Rs. 2,250 come from using 5% and 20% in place of 10%. Family: interest (2025 Q78 and Q90). Next: the rate is lower and the interest falls.",
    calc="450/0.10")
add("O", A, "0.06 × 0.0145 is equal to:",
    ["8.7 × 10⁻⁴", "8.7 × 10⁻³", "8.7 × 10⁻⁵", "8.7 × 10⁻⁶"],
    "6 × 145 = 870. Decimal places: 2 + 4 = 6, so the product is 0.000870 = 8.7 × 10⁻⁴. "
    "Trap: a wrong count of zeros gives the other powers. Count the places the point moves: 0.00087 → 8.7 is 4 places. Family: decimals (2018 Q54, 2021 Q54). Next: a division in the same form.",
    nocalc=True)
add("K", A, "The speeds of A and B are in the ratio 5 : 4. In a race of 1 km, A beats B by:",
    ["200 m", "250 m", "800 m", "125 m"],
    "While A runs 5 parts, B runs 4 parts. When A finishes 1,000 m, B has run 4/5 of 1,000 = 800 m. So A wins by 200 m. "
    "Trap: 800 m is the distance B has run; 250 m divides by 4 in place of 5. Family: races (2025 Q60 and Q65). Next: how much start must A give so that both finish together (200 m).",
    calc="1000-1000*4/5")
add("K", A, "The sum of the ages of 4 children born at intervals of 4 years each is 48 years. The age of the eldest child is:",
    ["18 years", "6 years", "14 years", "16 years"],
    "Let the youngest be y. The ages are y, y + 4, y + 8 and y + 12. The sum is 4y + 24 = 48, so y = 6. The eldest is 6 + 12 = 18 years. "
    "Trap: 6 years is the youngest. Read the last words of the question again. Family: ages (2025 Q85 asked the youngest of 5 children). Next: the sum of their ages after 5 years (68).",
    calc="(48-24)/4+12")
add("K", A, "If 3^(x − 1) = 81, then the value of 2^x is:",
    ["32", "16", "8", "64"],
    "81 = 3⁴, so x − 1 = 4 and x = 5. Then 2⁵ = 32. "
    "Trap: 16 takes x = 4 and forgets the −1. Family: surds and indices (2025 Q76 and Q80). First write both sides with the same base, then make the powers equal. Next: 9^x = 27 (x = 3/2).",
    calc="2**5")
add("O", A, "A fort had provision of food for 200 men for 50 days. After 15 days, 60 men left the fort. The number of days for which the remaining food will last is:",
    ["50", "35", "65", "24½"],
    "After 15 days the food is enough for 200 men for 35 days. Now there are 140 men: 200 × 35 ÷ 140 = 50 days. "
    "Trap: 35 forgets that fewer men eat less; 24½ turns the ratio upside down. Family: chain rule (2015 Q76, 2025 Q95). Next: more men come in, so the food lasts fewer days.",
    calc="200*35/140")
add("K", A, "Two trains 130 m and 170 m long are running in the same direction at 68 kmph and 50 kmph. In what time will the faster train completely pass the slower one?",
    ["60 sec.", "26 sec.", "34 sec.", "9 sec."],
    "Same direction, so subtract the speeds: 68 − 50 = 18 kmph = 5 m/s. The faster train must cover both lengths: 130 + 170 = 300 m. Time = 300 ÷ 5 = 60 seconds. "
    "Trap: 26 and 34 seconds use only one train's length; about 9 seconds adds the speeds. Family: trains (2025 Q59 and Q82). Next: the trains run in opposite directions.",
    calc="300/((68-50)*5/18)")
add("O", A, "Three bells ring at intervals of 20 minutes, 30 minutes and 45 minutes respectively. They rang together at 9 a.m. They will next ring together at:",
    ["12 noon", "10:30 a.m.", "10:35 a.m.", "3 p.m."],
    "They ring together after the L.C.M. of 20, 30 and 45. 20 = 2² × 5, 30 = 2 × 3 × 5, 45 = 3² × 5, so the L.C.M. = 2² × 3² × 5 = 180 minutes = 3 hours. 9 a.m. + 3 hours = 12 noon. "
    "Trap: 10:30 is right for 30 and 45 only, and 10:35 adds the three intervals. Family: H.C.F. and L.C.M. (2025 Q61). Next: how many times they ring together in a day.",
    nocalc=True)
add("K", A, "In an election between two candidates, the winner got 58% of the votes and won by 640 votes. If all the votes were valid, the total number of votes was:",
    ["4,000", "8,000", "1,103", "3,200"],
    "The loser got 100 − 58 = 42%. The gap is 58 − 42 = 16% of the votes. 16% = 640, so 1% = 40 and the total = 4,000. "
    "Trap: 8,000 uses only the 8% above half. Family: percentage (2025 Q58 and Q96, where two shares are compared). Next: the votes of the winner (2,320).",
    calc="640/0.16")
add("N", A, "A cyclist rides from one village to another at 24 km/h and returns by the same road at 40 km/h. The average speed for the whole journey is:",
    ["30 km/h", "32 km/h", "36 km/h", "28 km/h"],
    "Take a distance of 120 km (24 and 40 both divide it). Going takes 5 hours and coming back 3 hours: 240 km in 8 hours = 30 km/h. "
    "Shortcut for equal distances: 2ab ÷ (a + b) = 2 × 24 × 40 ÷ 64 = 30. Trap: 32 is the simple average; more time is spent at the slower speed. "
    "The four past papers have not asked average speed yet, but speed and time came in three of them. Next: three equal parts at three speeds.",
    calc="2*24*40/64")
add("K", A, "1 ÷ (3 − 2√2) is equal to:",
    ["3 + 2√2", "3 − 2√2", "(3 + 2√2)/17", "2√2 − 3"],
    "Multiply the top and the bottom by 3 + 2√2. The bottom becomes 3² − (2√2)² = 9 − 8 = 1. So the value is 3 + 2√2. "
    "Trap: 17 adds 9 and 8 in place of subtracting. Family: surds (2025 Q93, where the bottom 7 + 4√3 also becomes 1). Next: 1/(3 − 2√2) + 1/(3 + 2√2) = 6.",
    nocalc=True)
add("N", A, "Two discounts of 20% and 10%, given one after the other, are equal to a single discount of:",
    ["28%", "30%", "27%", "32%"],
    "Take a marked price of 100. After 20% off it is 80. Then 10% of 80 = 8 is taken off, leaving 72. The single discount is 100 − 72 = 28%. "
    "Trap: 30% adds the two, but the second discount is counted on the smaller price. "
    "The past papers asked one discount (2015 Q79) but not two together yet. Next: the single discount for 20% and 25% (40%).",
    calc="100-100*0.8*0.9")
add("O", A, "At what rate per cent per annum will a sum of Rs. 5,000 amount to Rs. 5,618 in 2 years, compounded annually?",
    ["6", "5", "6.18", "12"],
    "5,618 ÷ 5,000 = 1.1236. In two years the sum is multiplied twice by the same number, so take the square root: √1.1236 = 1.06. The rate is 6%. "
    "Check: 5,000 → 5,300 → 5,618 ✓. Trap: 6.18 divides the interest by 2, which is simple interest. Family: interest (2015 Q78, 2018 Q60, 2021 Q60). Next: the time is asked and the rate is given.",
    calc="((5618/5000)**0.5-1)*100")
add("K", A, "A train 160 metres long, running at 72 kmph, crosses a platform in 20 seconds. The length of the platform is:",
    ["240 m", "400 m", "560 m", "200 m"],
    "72 kmph = 72 × 5/18 = 20 m/s. In 20 seconds the train covers 400 m. This is its own length plus the platform, so the platform = 400 − 160 = 240 m. "
    "Trap: 400 m forgets to take away the train. Family: trains (2025 Q59 and Q82 had a man, who has no length). Next: the time to pass a pole (8 seconds).",
    calc="72*5/18*20-160")
add("O", A, "A girl spent 1/4 of her money on books and 2/3 of the remainder on clothes. If she had Rs. 150 left, how much money did she have at first?",
    ["Rs. 600", "Rs. 450", "Rs. 1,800", "Rs. 900"],
    "After the books 3/4 is left. She spends 2/3 of it, so 1/3 of 3/4 = 1/4 of the money is left. 1/4 = Rs. 150, so the whole = Rs. 600. "
    "Check: 600 − 150 = 450, 450 − 300 = 150 ✓. Trap: 1,800 takes 1/4 + 2/3 of the whole (1/12 left). 'Of the remainder' is the key word. Family: fractions (2025 Q51 and Q87). Next: the money spent on clothes (Rs. 300).",
    calc="150/(3/4*1/3)")

# ============================================================ ALGEBRA (11)
add("O", G, "Find a number such that when 12 is subtracted from 5 times the number, the result is 10 more than three times the number:",
    ["11", "1", "22", "9"],
    "5x − 12 = 3x + 10. So 2x = 22 and x = 11. Check: 55 − 12 = 43 and 33 + 10 = 43 ✓. "
    "Trap: 22 forgets to divide by 2. Shortcut: put each option into the sentence. Family: word equations (2025 Q62 and Q98). Next: two numbers with a given sum and difference.",
    calc="(10+12)/(5-3)")
add("O", G, "For what value of k does the pair of equations 3x + ky = 7, 6x + 10y = 9 have no solution?",
    ["5", "20", "−5", "10"],
    "There is no solution when the ratios of x and y match but the last ratio does not. 3/6 = k/10, so k = 5. The last ratio 7/9 is not 1/2, so the lines are parallel ✓. "
    "Trap: 20 doubles 10 in place of halving it. Family: pairs of linear equations (2018 Q71 and Q73, 2021 Q71 and Q73). Next: infinitely many solutions, when all three ratios match.",
    calc="3*10/6")
add("K", G, "If α and β are the roots of x² − 7x + 10 = 0, then α² + β² = ?",
    ["29", "49", "39", "69"],
    "Sum of the roots = 7 and product = 10. α² + β² = (α + β)² − 2αβ = 49 − 20 = 29. Check: the roots are 2 and 5, and 4 + 25 = 29 ✓. "
    "Trap: 49 forgets to take away 2αβ; 69 adds it. Family: roots of a quadratic (2015 Q70 and Q72, 2018 Q64, 2021 Q64). Next: 1/α + 1/β (7/10).",
    calc="49-20")
add("N", G, "If A = [[1, 2], [3, 1]] and B = [[2, 0], [1, 4]], then the product AB is (each inner bracket is one row):",
    ["[[4, 8], [7, 4]]", "[[2, 0], [3, 4]]", "[[2, 4], [13, 6]]", "[[3, 2], [4, 5]]"],
    "Multiply each row of A with each column of B and add. First row: 1×2 + 2×1 = 4 and 1×0 + 2×4 = 8. Second row: 3×2 + 1×1 = 7 and 3×0 + 1×4 = 4. AB = [[4, 8], [7, 4]]. "
    "Traps: [[2, 0], [3, 4]] multiplies place by place, [[2, 4], [13, 6]] is BA, and [[3, 2], [4, 5]] is A + B. "
    "The papers asked adding and a number times a matrix (2018 Q70, 2021 Q70), but not a product yet. Next: find AB when B is the unit matrix.",
    nocalc=True)
add("O", G, "If (2x + 3y) : (3x − 2y) = 4 : 3, then x : y is:",
    ["17 : 6", "6 : 17", "1 : 6", "17 : 18"],
    "Cross-multiply: 3(2x + 3y) = 4(3x − 2y), so 6x + 9y = 12x − 8y. Then 17y = 6x, and x : y = 17 : 6. "
    "Check: x = 17, y = 6 gives 52 : 39 = 4 : 3 ✓. Trap: 6 : 17 reads 17y = 6x the wrong way round. Family: ratio equations (2018 Q67, 2021 Q67). Next: find (x + y) : (x − y) from the same facts.",
    nocalc=True)
add("O", G, "If the sum of n terms of an A.P. is 2n² + 3n, then which of its terms is 65?",
    ["16th", "15th", "17th", "13th"],
    "First term = sum of 1 term = 2 + 3 = 5. Sum of 2 terms = 8 + 6 = 14, so the second term = 9 and the gap is 4. The nth term = 5 + 4(n − 1) = 4n + 1. 4n + 1 = 65 gives n = 16. "
    "Trap: 15 is the number of steps, one less than the place. Family: sum of an A.P. (2021 Q75 and Q76). Next: the 10th term of the same A.P. (41).",
    calc="(65-5)/4+1")
add("K", G, "How many terms are there in the A.P. 7, 12, 17, …, 122?",
    ["24", "23", "25", "22"],
    "The gap is 5. From 7 to 122 is 115, which is 115 ÷ 5 = 23 steps. Terms = steps + 1 = 24. "
    "Trap: 23 counts the steps, not the terms. Family: terms of an A.P. (2015 Q63, 2018 Q74, 2021 Q74). Next: the sum of these terms (24 × 129 ÷ 2 = 1,548).",
    calc="(122-7)/5+1")
add("O", G, "The remainder when x³ − 3x² + 4x − 5 is divided by (x − 3) is:",
    ["7", "−71", "12", "17"],
    "Put x = 3: 27 − 27 + 12 − 5 = 7. No long division is needed. "
    "Trap: −71 puts x = −3. For (x − 3) use +3. Family: remainder theorem (2015 Q74 and Q75, 2018 Q66). Next: the number to be subtracted so that (x − 3) becomes a factor (7).",
    calc="27-27+12-5")
add("K", G, "The sum of all multiples of 4 between 1 and 50 is:",
    ["312", "300", "364", "288"],
    "The multiples are 4, 8, …, 48: that is 48 ÷ 4 = 12 terms. Sum = 4 × (1 + 2 + … + 12) = 4 × 78 = 312. "
    "Trap: 364 takes in 52, which is past 50. Family: sum of an A.P. (2015 Q62, 2018 Q77, 2021 Q77). Next: multiples of 4 between 50 and 100.",
    calc="4*(12*13/2)")
add("K", G, "If 3x + 2y = 16 and x − y = 2, then the value of xy is:",
    ["8", "6", "2", "12"],
    "From the second, x = y + 2. Put it in the first: 3y + 6 + 2y = 16, so 5y = 10, y = 2 and x = 4. xy = 8. "
    "Trap: 6 is x + y. Family: pairs of linear equations (2018 Q71 and Q73, 2021 Q71 and Q73). Next: a word sum such as 3 pens and 2 pencils cost Rs. 16.",
    calc="4*2")
add("K", G, "If x/3 = y/4 = z/5, then (x + y + z) : z = ?",
    ["12 : 5", "5 : 12", "3 : 5", "7 : 5"],
    "Put x = 3, y = 4 and z = 5. The sum is 12, so the ratio is 12 : 5. "
    "Trap: 7 : 5 leaves z out of the sum. Family: ratio equations (2018 Q67, 2021 Q67). Next: 2x = 3y = 4z, where x : y : z = 6 : 4 : 3.",
    nocalc=True)

# ============================================================ MENSURATION (4)
add("K", M, "The circumference of a circle is 88 cm. Its area is (take π = 22/7):",
    ["616 cm²", "308 cm²", "1,232 cm²", "2,464 cm²"],
    "2 × 22/7 × r = 88, so r = 14 cm. Area = 22/7 × 14 × 14 = 616 cm². "
    "Trap: 2,464 uses the diameter 28 as the radius. Family: circle (2015 Q82 and Q83, 2018 Q87 and Q88, 2021 Q87). Next: the area is given and the circumference is asked.",
    calc="22/7*14*14")
add("K", M, "The cost of fencing a circular field at Rs. 5 per metre is Rs. 2,200. The radius of the field is (take π = 22/7):",
    ["70 m", "140 m", "35 m", "440 m"],
    "The fence goes round the field, so the circumference = 2,200 ÷ 5 = 440 m. 2 × 22/7 × r = 440, so r = 440 × 7 ÷ 44 = 70 m. "
    "Trap: 140 m is the diameter; 440 m is the length of the fence. Family: circle (2018 Q87 also works from the circumference; 2021 Q87). Next: the cost of ploughing the same field, which needs its area (15,400 m²).",
    calc="2200/5*7/44")
add("O", M, "The curved surface area of a right circular cone, whose slant height is 25 cm and base radius is 14 cm, is (take π = 22/7):",
    ["1,100 cm²", "2,200 cm²", "1,716 cm²", "550 cm²"],
    "Curved surface of a cone = πrl = 22/7 × 14 × 25 = 44 × 25 = 1,100 cm². "
    "Trap: 1,716 adds the base (616) and gives the total surface. 2,200 uses 2πrl. Family: cone and cylinder (2015 Q87 and Q88, 2021 Q88). Next: the height is given, so find the slant height first.",
    calc="22/7*14*25")
add("K", M, "If the radius of a cylinder is doubled and its height is halved, its volume becomes:",
    ["2 times", "the same as before", "4 times", "half"],
    "Volume = πr²h. Doubling r makes r² four times. Halving h makes it half. 4 × ½ = 2, so the volume is 2 times. "
    "Trap: 'the same' forgets that the radius is squared. Family: cone and cylinder (2015 Q87 and Q88, 2021 Q88). Next: the curved surface in the same change (2πrh stays the same).",
    nocalc=True)

# ============================================================ STATISTICS & PROBABILITY (9)
add("K", S, "The variance of the first 13 natural numbers is:",
    ["14", "28", "7", "168"],
    "Variance of the first n natural numbers = (n² − 1)/12. For n = 13: (169 − 1)/12 = 168/12 = 14. "
    "Trap: 28 divides by 6 in place of 12; 7 is the mean. Family: dispersion (2018 Q99 asked this formula). Next: the standard deviation of the first 7 natural numbers (√4 = 2).",
    calc="(13**2-1)/12")
add("O", S, "What is the mean of the first 7 multiples of 6?",
    ["24", "21", "28", "42"],
    "The multiples are 6, 12, 18, 24, 30, 36, 42. They are evenly spaced, so the mean is the middle one, the 4th: 24. "
    "Trap: 21 is half of 42, the last multiple. Family: mean (2018 Q95 and Q96, 2021 Q95, Q96 and Q98). Next: an even count, where the mean lies between the two middle ones.",
    calc="6*28/7")
add("O", S, "A girl throws a ball at a target 45 times and hits it 18 times. The probability that she does not hit the target in the next throw is:",
    ["0.6", "0.4", "0.27", "0.18"],
    "She missed 45 − 18 = 27 times out of 45. 27/45 = 3/5 = 0.6. "
    "Trap: 0.4 is the probability of a hit. The two must add up to 1. Family: basic probability (2015 Q96, 2018 Q79, 2021 Q79). Next: how many hits to expect in the next 100 throws (40).",
    calc="27/45")
add("K", S, "The geometric mean of 8 and x is 12. The value of x is:",
    ["18", "16", "144", "1.5"],
    "Geometric mean of two numbers = √(their product). So 8x = 12² = 144 and x = 18. "
    "Trap: 16 uses the simple average: (8 + 16) ÷ 2 = 12. Family: geometric mean (2018 Q94, 2021 Q94). Next: three numbers, where the cube root is taken.",
    calc="144/8")
add("K", S, "A single letter is chosen at random from the word STATISTICS. The probability that it is a consonant is:",
    ["7/10", "3/10", "3/5", "2/5"],
    "STATISTICS has 10 letters. The vowels are A, I, I: 3 letters. So there are 7 consonants: 7/10. "
    "Trap: 3/5 uses the 5 different letters (S, T, A, I, C), of which 3 are consonants; repeated letters count every time. Family: letters of a word (2018 Q89, 2021 Q89). Next: the probability of getting S (3/10).",
    calc="7/10")
add("K", S, "A number is chosen at random from 1 to 24. The probability that it is divisible by 4 or 6 is:",
    ["1/3", "5/12", "1/12", "1/4"],
    "Divisible by 4: 6 numbers. Divisible by 6: 4 numbers. 12 and 24 are in both lists, so 6 + 4 − 2 = 8. 8/24 = 1/3. "
    "Trap: 5/12 counts 12 and 24 twice. Family: probability with numbers (2018 Q84, 2021 Q81 and Q85). Next: divisible by neither 4 nor 6 (2/3).",
    calc="8/24")
add("K", S, "Two coins are tossed together. The probability of getting at least one tail is:",
    ["3/4", "1/2", "1/4", "2/3"],
    "The results are HH, HT, TH and TT. Three of the four have a tail: 3/4. Or: 1 − P(no tail) = 1 − 1/4 = 3/4. "
    "Trap: 1/2 counts only the results with exactly one tail; 2/3 treats HT and TH as one. Family: coins (2018 Q81, 2021 Q90). Next: three coins, at least one tail (7/8).",
    calc="1-1/4")
add("N", S, "The mean of a set of data is 24 and its median is 26. Using the empirical relation, the mode is:",
    ["30", "25", "20", "28"],
    "The empirical relation: mode = 3 × median − 2 × mean = 3 × 26 − 2 × 24 = 78 − 48 = 30. "
    "Trap: 20 mixes up the two (3 × 24 − 2 × 26); 25 is only the average of the two. "
    "The past papers asked the median and the mode alone (2018 Q97 and Q98, 2021 Q100), not this relation yet. Next: the mode and the mean are given, find the median.",
    calc="3*26-2*24")
add("K", S, "A coin is tossed 5 times. The probability of getting a tail every time is:",
    ["1/32", "1/10", "1/2", "5/32"],
    "Each toss gives a tail with probability 1/2, and the tosses do not affect one another. So multiply: (1/2)⁵ = 1/32. "
    "Trap: 1/10 multiplies 2 by 5; 5/32 is exactly one tail. Family: coins (2018 Q81, 2021 Q90). Next: at least one tail in 5 tosses (31/32).",
    calc="0.5**5")
assert len(Q) == 50 == len(LEVEL)
if __name__ == "__main__":
    from collections import Counter; print(Counter(LEVEL), Counter(q["s"] for q in Q))
