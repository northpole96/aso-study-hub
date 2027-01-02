# Maths Mock 17 (2 Jan 2027, user: "probable math mock 50 questions, 2021-25 level, put today's date, no PYQ questions,
# inspired from PYQ, not copied with changed numbers"). Plan: draw.py maths --n 50 --seed 735298 (27 / 11 / 3 / 9).
# The two drawn repeats (2021 Q73, 2021 Q90) were replaced by new questions. No exact or number-swapped past sums.
# First option is right; the builder shuffles.
META = dict(
    paper="maths",
    title="ASO Maths Mock 17 (50 marks)",
    hub_title="Maths Mock 17 · 2021–25 level · 50 marks",
    masthead="Maths M17",
    heading="Paper II (B) · Mathematics · Mock 17 · 2021–25 level",
    tagline="50 new questions, 50 marks, at the <b>2021–2025 level</b>.<br>Built from the topics the papers ask most.<br>No past question is copied.",
    key="aso-maths-mock-2027-17",
    code="MA17",
    out="maths/mocks/mock-17.html",
    minutes=45,
    seed=20270103,
    order="given",
    weights_note="2021 and 2025 at full weight, 2015 and 2018 at half; 27 arithmetic, 11 algebra, 3 mensuration, 9 statistics and probability.",
    date="2 Jan 2027",
    draw="python3 scripts/draw.py maths --n 50 --seed 735298",
    intro=[
        "Fifty new questions at the level of the 2021 and 2025 papers, on the topics most likely to come. "
        "None is a past question, and none is a past question with the numbers changed: the ideas are from the past papers, the sums are new.",
        "The order is the real booklet's: arithmetic (27), algebra (11), mensuration (3), then statistics with probability (9). "
        "Most questions need one or two steps. Each is worth one mark and a wrong answer costs a quarter mark. "
        "Press Copy answers at the end to get a report you can paste into the chat.",
    ],
)
Q = []
def add(s, q, o, e, calc=None, **x):
    d = dict(s=s, q=q, o=o, e=e, k=None, n=None, c=False, a=None)
    d.pop("k"); d.pop("n"); d.pop("a")
    if calc: d["calc"] = calc
    d.update(x); Q.append(d)
A, G, M, S = "Arithmetic", "Algebra", "Mensuration", "Statistics & Probability"

# ============================================================ ARITHMETIC (27)
add(A, 'If 10<sup>0.48</sup> = x, 10<sup>0.72</sup> = y and x<sup>z</sup> = y<sup>2</sup>, then z is equal to:',
    ['3', '1.5', '2', '2.4'],
    'x<sup>z</sup> = 10<sup>0.48z</sup> and y<sup>2</sup> = 10<sup>1.44</sup>. So 0.48z = 1.44 and z = 3. Trap: 1.5 forgets that y is squared.',
    calc='1.44/0.48')
add(A, "A drum is one-third full of oil. When 30 litres more are poured in, it becomes three-fourths full. The drum can hold:",
    ["72 litres", "90 litres", "60 litres", "40 litres"],
    "The 30 litres fill 3/4 − 1/3 = 5/12 of the drum. So the whole drum = 30 × 12/5 = 72 litres. Trap: 40 treats 30 litres as 3/4 of the drum.",
    calc="30/(3/4-1/3)")
add(A, 'The value of (1 − 1/3)(1 − 1/4)(1 − 1/5) … (1 − 1/40) is:',
    ['1/20', '1/40', '1/10', '39/40'],
    'The brackets are 2/3 × 3/4 × 4/5 × … × 39/40. Everything cancels except 2 on top and 40 below: 2/40 = 1/20.',
    calc='2/40')
add(A, "A and B invest Rs. 12,000 and Rs. 18,000 in a business. A manages it and first takes 10% of the profit for this work. The rest is shared in the ratio of their money. If the profit is Rs. 6,000, A receives in all:",
    ["Rs. 2,760", "Rs. 2,400", "Rs. 2,160", "Rs. 3,000"],
    "10% of 6,000 = 600 for managing. The rest, 5,400, is shared 2 : 3, so A gets 2,160. In all 600 + 2,160 = Rs. 2,760. Trap: 2,160 forgets the managing share.",
    calc="600+5400*2/5")
add(A, 'A trader sells two-thirds of his stock at a gain of 15% and the rest at a loss of 6%. If his total gain is Rs. 640, the cost of the whole stock is:',
    ['Rs. 8,000', 'Rs. 7,200', 'Rs. 6,400', 'Rs. 9,600'],
    'Overall gain = 2/3 × 15% − 1/3 × 6% = 10% − 2% = 8%. So 8% of the cost = 640 and the cost = Rs. 8,000.',
    calc='640/0.08')
add(A, 'Three pipes together fill a tank in 6 hours. After all three run for 2 hours, pipe C is closed and A and B fill the rest in 7 hours. C alone can fill the tank in:',
    ['14 hours', '10 hours', '12 hours', '16 hours'],
    "In 2 hours 1/3 is filled, so A and B fill 2/3 in 7 hours: rate 2/21. C's rate = 1/6 − 2/21 = 1/14, so C takes 14 hours.",
    calc='1/(1/6-(2/3)/7)')
add(A, 'In how many years will the simple interest on Rs. 800 at 6% a year equal the simple interest on Rs. 1,200 for 2 years at 5% a year?',
    ['2½', '2', '3', '1⅔'],
    'Interest on Rs. 1,200 = 1200 × 5 × 2/100 = 120. Rs. 800 at 6% earns 48 a year. Time = 120/48 = 2½ years.',
    calc='120/48')
add(A, "A, B and C can each do a piece of work in 10, 12 and 15 days. They do it together and are paid Rs. 3,000. The share of C is:",
    ["Rs. 800", "Rs. 1,200", "Rs. 1,000", "Rs. 900"],
    "Share in money = share of work = share of rate: 1/10 : 1/12 : 1/15 = 6 : 5 : 4. C gets 4/15 of 3,000 = Rs. 800. Trap: 1,200 uses the ratio of days.",
    calc="3000*4/15")
add(A, 'A machine loses 10% of its value every year. If its value after 3 years is Rs. 72,900, it was bought for:',
    ['Rs. 1,00,000', 'Rs. 94,770', 'Rs. 97,030', 'Rs. 90,000'],
    'Value after 3 years = cost × 0.9³ = cost × 0.729. So cost = 72,900 ÷ 0.729 = Rs. 1,00,000. Trap: 94,770 adds 30% to 72,900.',
    calc='72900/0.729')
add(A, "The decimal form of 13/(2<sup>4</sup> × 5<sup>2</sup>) ends after how many places of decimals?",
    ["4", "2", "6", "It never ends"],
    "The bottom has only 2s and 5s, so the decimal ends. The number of places = the larger of the two powers = 4. (13/400 = 0.0325.)",
    calc="4")
add(A, 'The greatest four-digit number that is a perfect square is:',
    ['9801', '9999', '9604', '9981'],
    '√9999 is just below 100. So take 99² = 9801. (100² = 10,000 has five digits.)',
    calc='99**2')
add(A, "20 women can finish a work in 16 days, and 16 men can finish the same work in 15 days. The ratio of the work done in one day by a man and by a woman is:",
    ["4 : 3", "3 : 4", "5 : 4", "16 : 15"],
    "Total work = 20 × 16 = 320 woman-days = 16 × 15 = 240 man-days. So 1 man-day = 320/240 = 4/3 woman-days. Man : woman = 4 : 3.",
    nocalc=True)
add(A, 'A man drives to a town at 40 km an hour and comes back by the same road at 60 km an hour. The whole journey takes 5 hours. The town is at a distance of:',
    ['120 km', '125 km', '100 km', '240 km'],
    'd/40 + d/60 = 5, so 5d/120 = 5 and d = 120 km. Trap: 125 uses the simple average speed of 50.',
    calc='5/(1/40+1/60)')
add(A, 'The smallest number that leaves a remainder of 5 when divided by 12, 15 or 20, and is exactly divisible by 13, is:',
    ['65', '125', '185', '245'],
    'LCM of 12, 15 and 20 is 60. The number is 60k + 5. For k = 1 it is 65 = 13 × 5.',
    calc='65')
add(A, "Tap A fills a tank in 6 hours and tap B in 12 hours. They are opened one at a time, each for one hour in turn, starting with A. The tank will be full in:",
    ["8 hours", "4 hours", "9 hours", "7½ hours"],
    "In 2 hours (one of A, one of B) they fill 1/6 + 1/12 = 1/4. So the tank needs 4 such pairs, which is 8 hours. Trap: 4 hours is the time with both taps open together.",
    calc="4*2")
add(A, "√(7 + 4√3) is equal to:",
    ["2 + √3", "2 − √3", "√7 + 2", "√3 + 4"],
    "7 + 4√3 = 4 + 3 + 2 × 2 × √3 = (2 + √3)². So the root is 2 + √3.",
    nocalc=True)
add(A, "A can do a piece of work in 12 days. B works 60% faster than A. The number of days B takes alone is:",
    ["7½", "4⅘", "8", "7"],
    "B's rate is 1.6 times A's rate, so B's time is 12 ÷ 1.6 = 7½ days. Trap: 4⅘ takes 40% of 12.",
    calc="12/1.6")
add(A, 'Two runners start together from the same point on a circular track 600 m long and run the same way at 5 m and 3 m a second. The faster one first catches the slower one again after:',
    ['5 minutes', '75 seconds', '2 minutes', '10 minutes'],
    'The faster must gain one full round of 600 m. It gains 2 m a second, so it needs 300 s = 5 minutes. Trap: 75 s adds the speeds, which is for opposite directions.',
    calc='600/(5-3)/60')
add(A, "A man rows to a place and back again. His speed in still water is 5 km an hour and the stream flows at 1 km an hour. If the whole trip takes 75 minutes, the place is at a distance of:",
    ["3 km", "3.5 km", "2.5 km", "6 km"],
    "Downstream 6 km/h, upstream 4 km/h. d/6 + d/4 = 5/4 hours, so 5d/12 = 5/4 and d = 3 km. Trap: 6 km is the total distance.",
    calc="1.25/(1/6+1/4)")
add(A, 'The price of rice goes up by 25%. By what per cent must a family cut the rice it uses so that its spending on rice goes up by only 10%?',
    ['12%', '15%', '20%', '8%'],
    'Spending = price × amount. 1.10 = 1.25 × amount, so amount = 0.88, a cut of 12%. Trap: 15% subtracts 10 from 25.',
    calc='(1-1.10/1.25)*100')
add(A, 'A bag has Re. 1, Rs. 2 and Rs. 5 coins in the ratio 5 : 3 : 2. If the total value is Rs. 420, the number of Rs. 5 coins is:',
    ['40', '100', '60', '20'],
    'Take 5k, 3k and 2k coins. Value = 5k + 6k + 10k = 21k = 420, so k = 20. Rs. 5 coins = 40.',
    calc='2*420/21')
add(A, "If 3<sup>x + y</sup> = 81 and 81<sup>x − y</sup> = 3, then x is equal to:",
    ["17/8", "15/8", "17/4", "2"],
    "3<sup>x+y</sup> = 3<sup>4</sup> gives x + y = 4. 3<sup>4(x−y)</sup> = 3<sup>1</sup> gives x − y = 1/4. Adding: 2x = 17/4, x = 17/8. Trap: 15/8 is y.",
    calc="(4+1/4)/2")
add(A, 'The ages of two brothers differ by 4 years and the product of their ages is 96. The age of the elder brother is:',
    ['12 years', '8 years', '16 years', '24 years'],
    'x(x − 4) = 96 gives x² − 4x − 96 = 0, so x = 12. The brothers are 12 and 8.',
    calc='12')
add(A, "If 8 cats can catch 8 rats in 8 minutes, how many cats are needed to catch 48 rats in 48 minutes?",
    ["8", "48", "6", "36"],
    "One cat catches 1 rat in 8 minutes, so in 48 minutes one cat catches 6 rats. For 48 rats we need 48 ÷ 6 = 8 cats. Trap: 48 copies the numbers.",
    calc="48/(48/8)")
add(A, 'A train 180 m long takes three times as long to pass a platform as it takes to pass a pole. The length of the platform is:',
    ['360 m', '540 m', '180 m', '270 m'],
    'Passing a pole it covers 180 m. In three times the time it covers 540 m = train + platform. So the platform is 360 m. Trap: 540 forgets the train.',
    calc='3*180-180')
add(A, "(856² − 144²) ÷ 712 is equal to:",
    ["1000", "712", "1424", "856"],
    "a² − b² = (a + b)(a − b) = 1000 × 712. Dividing by 712 gives 1000.",
    calc="(856**2-144**2)/712")
add(A, "The simple interest on Rs. 1,200 for as many years as the rate per cent per year is Rs. 432. The rate per cent is:",
    ["6", "3.6", "4", "8"],
    "SI = 1200 × r × r / 100 = 12r². So 12r² = 432, r² = 36 and r = 6. Trap: 3.6 takes r² ÷ 10.",
    calc="(432*100/1200)**0.5")

# ============================================================ ALGEBRA (11)
add(G, "If one root of x² − kx + 18 = 0 is twice the other, then the positive value of k is:",
    ["9", "6", "12", "18"],
    "Let the roots be a and 2a. Product: 2a² = 18, so a = 3. Sum: 3a = 9 = k. Trap: 6 is the bigger root, not the sum.",
    calc="3+6")
add(G, 'Two natural numbers differ by 3 and the sum of their squares is 149. The smaller number is:',
    ['7', '10', '8', '5'],
    'x² + (x + 3)² = 149 gives x² + 3x − 70 = 0, so x = 7. The numbers are 7 and 10: 49 + 100 = 149.',
    calc='7')
add(G, 'If a/3 = b/4 = c/7, then (a + b + c)/c is equal to:',
    ['2', '7', '1/2', '14'],
    'Put a = 3k, b = 4k, c = 7k. Then (3k + 4k + 7k)/7k = 2.',
    calc='(3+4+7)/7')
add(G, 'The first and last terms of an A.P. are 7 and 63, and the sum of all its terms is 525. The common difference is:',
    ['4', '3', '5', '15/4'],
    'Sum = n/2 × (first + last): 525 = n × 35, so n = 15. Then d = (63 − 7)/14 = 4. Trap: 15/4 divides by n instead of n − 1.',
    calc='(63-7)/(525*2/70-1)')
add(G, 'If A is the matrix with rows (2, 3) and (1, 4), then the determinant of 2A is:',
    ['20', '10', '40', '16'],
    '2A has rows (4, 6) and (2, 8): 4 × 8 − 6 × 2 = 20. Trap: 10 doubles |A| = 5; for a 2 × 2 matrix |2A| = 4|A|.',
    calc='4*8-6*2')
add(G, "The pair 2x + 3y = 7 and (a − b)x + (a + b)y = 28 has infinitely many solutions. Then a is equal to:",
    ["10", "2", "8", "12"],
    "Infinitely many solutions: 2/(a − b) = 3/(a + b) = 7/28 = 1/4. So a − b = 8 and a + b = 12, giving a = 10 and b = 2.",
    calc="(8+12)/2")
add(G, 'The quadratic equation whose roots are 3 + √2 and 3 − √2 is:',
    ['x² − 6x + 7 = 0', 'x² + 6x + 7 = 0', 'x² − 6x + 11 = 0', 'x² − 6x − 7 = 0'],
    'Sum = 6. Product = 9 − 2 = 7. The equation is x² − (sum)x + product = 0.',
    nocalc=True)
add(G, "The area of the triangle made by the line 2x + 3y = 12 with the two axes is:",
    ["12 sq units", "24 sq units", "6 sq units", "36 sq units"],
    "The line cuts the x-axis at 6 and the y-axis at 4. Area = ½ × 6 × 4 = 12. Trap: 24 forgets the half.",
    calc="0.5*6*4")
add(G, 'For two sets A and B, n(A ∪ B) = 70, n(A − B) = 18 and n(A ∩ B) = 25. Then n(B) is:',
    ['52', '45', '27', '63'],
    'A ∪ B is made of (A − B) and B. So n(B) = 70 − 18 = 52. The 25 is not needed.',
    calc='70-18')
add(G, "If 4<sup>x</sup> − 4<sup>x − 1</sup> = 24, then (2x)<sup>x</sup> is equal to:",
    ["25√5", "5√5", "125", "25"],
    "4<sup>x</sup>(1 − 1/4) = 24, so 4<sup>x</sup> = 32 = 2<sup>5</sup>, x = 5/2. (2x)<sup>x</sup> = 5<sup>5/2</sup> = 25√5.",
    nocalc=True)
add(G, 'Which term of the A.P. 5, 9, 13, … is 80 more than its 15th term?',
    ['35th', '20th', '34th', '36th'],
    'The common difference is 4, so 80 more means 80 ÷ 4 = 20 terms later: the 35th term.',
    calc='15+80/4')

# ============================================================ MENSURATION (3)
add(M, "The curved surface area of a cylinder is 264 m² and its volume is 924 m³. Its height is (π = 22/7):",
    ["6 m", "7 m", "4.5 m", "12 m"],
    "Volume ÷ curved surface = (πr²h)/(2πrh) = r/2, so r = 2 × 924/264 = 7 m. Then h = 264 ÷ (2 × 22/7 × 7) = 6 m. Trap: 7 m is the radius.",
    calc="264/(2*22/7*7)")
add(M, "A ladder leaning against a wall makes an angle of 60° with the ground. Its foot is 2.5 m from the wall. The length of the ladder is:",
    ["5 m", "2.5√3 m", "2.5 m", "4 m"],
    "cos 60° = base/ladder, so 1/2 = 2.5/ladder and the ladder is 5 m. Trap: 2.5√3 m is the height on the wall.",
    calc="2.5/0.5")
add(M, "The circumferences of two circles with the same centre are 88 cm and 66 cm. The area of the ring between them is (π = 22/7):",
    ["269.5 cm²", "154 cm²", "38.5 cm²", "616 cm²"],
    "Radii: 88 ÷ (2π) = 14 and 66 ÷ (2π) = 10.5. Ring = π(14² − 10.5²) = 22/7 × 85.75 = 269.5 cm². Trap: 38.5 takes π(14 − 10.5)².",
    calc="22/7*(14**2-10.5**2)")

# ============================================================ STATISTICS & PROBABILITY (9)
add(S, 'A bag has 4 white, 5 green and 3 yellow balls. Two balls are drawn together. The probability that neither is yellow is:',
    ['6/11', '9/16', '3/4', '5/11'],
    'Non-yellow balls: 9. 9C2/12C2 = 36/66 = 6/11.',
    calc='36/66')
add(S, 'A box has 12 pens, of which x are black. If 6 more black pens are put in, the chance of picking a black pen becomes double. Then x is:',
    ['3', '4', '6', '2'],
    'x/12 × 2 = (x + 6)/18. So 3x = x + 6 and x = 3. Check: 3/12 = 1/4 and 9/18 = 1/2.',
    calc='3')
add(S, 'Two dice are thrown together. The probability that the larger of the two numbers shown is 4 is:',
    ['7/36', '1/6', '1/9', '2/9'],
    'The pairs with largest number 4: (4,1), (4,2), (4,3), (1,4), (2,4), (3,4), (4,4). That is 7 of 36.',
    calc='7/36')
add(S, "Each of five numbers, whose standard deviation is 4, is multiplied by 3 and then 2 is subtracted from it. The variance of the new numbers is:",
    ["144", "12", "142", "46"],
    "Adding or subtracting does not change the spread. Multiplying by 3 makes the SD 3 × 4 = 12, so the variance is 12² = 144. Trap: 12 is the SD.",
    calc="(3*4)**2")
add(S, "A coin is tossed three times. The probability of getting more heads than tails is:",
    ["1/2", "3/8", "1/4", "5/8"],
    "More heads means 2 or 3 heads. That is 3 + 1 = 4 results out of 8 = 1/2. Trap: 3/8 counts exactly 2 heads only.",
    calc="4/8")
add(S, "The mode of this data is: class 10–20, 20–30, 30–40, 40–50, 50–60 with frequencies 5, 8, 12, 7, 3.",
    ["34.4", "35", "32", "36.5"],
    "Modal class 30–40: L = 30, f1 = 12, f0 = 8, f2 = 7, h = 10. Mode = 30 + (12 − 8)/(24 − 8 − 7) × 10 = 30 + 40/9 = 34.4. Trap: 35 takes the middle of the class.",
    nocalc=True)
add(S, 'In a lot of 400 bulbs, 36 are defective. One bulb is picked at random. The probability that it is a good one is:',
    ['0.91', '0.09', '0.64', '0.96'],
    'Good bulbs = 364. 364/400 = 0.91. Trap: 0.09 is the chance of a defective one.',
    calc='364/400')
add(S, 'Two cards are drawn together from a pack of 52 cards. The probability that one is red and the other is black is:',
    ['26/51', '13/51', '1/2', '25/51'],
    'Ways: 26 × 26 = 676. All pairs: 52C2 = 1326. 676/1326 = 26/51. Trap: 1/2 treats the draws as separate.',
    calc='676/1326')
add(S, 'A die is thrown twice. The probability that 6 comes up at least once is:',
    ['11/36', '1/3', '1/6', '25/36'],
    'No six at all: 5/6 × 5/6 = 25/36. So at least once = 11/36. Trap: 1/3 adds 1/6 + 1/6.',
    calc='11/36')

assert len(Q) == 50
if __name__ == "__main__":
    from collections import Counter; print(Counter(q["s"] for q in Q))
