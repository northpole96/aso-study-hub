# Maths Mock 14 "Night Sprint" (31 Dec 2026): full-syllabus Maths paper, 50 questions, 45 min.
# User: "okay claude 50 question math mock, night sprint".
# Plan drawn with draw.py maths --n 50 --seed 670847 (26 / 10 / 3 / 11). Exact past questions: 2025 Q74, 2021 Q57 (both drawn).
# Every other question is a type not found in any older maths set, with short working and clean numbers.
# First option is the right one unless a is set; the builder shuffles.

META = dict(
    paper="maths",
    title="ASO Maths Mock 14 (50 marks)",
    hub_title="Maths Mock 14 · Night Sprint · 50 marks",
    masthead="Maths M14",
    heading="Paper II (B) · Mathematics · Mock 14 · Night Sprint",
    tagline="50 questions, 50 marks, <b>short working</b> and clean numbers.<br>Two past questions word for word,<br>the rest are <b>types no earlier mock has asked</b>.",
    key="aso-maths-mock-2027-14",
    code="MA14",
    out="maths/mocks/mock-14.html",
    minutes=45,
    seed=20261231,
    order="given",
    weights_note="2021 and 2025 at full weight, 2015 and 2018 at half; 26 arithmetic, 10 algebra, 3 mensuration, 11 statistics and probability.",
    date="31 Dec 2026",
    draw="python3 scripts/draw.py maths --n 50 --seed 670847",
    intro=[
        "This is a sprint. Every question has a short way, usually two or three lines of working, and the numbers come out clean. "
        "If your working runs past five lines, you have missed the short way: skip the question and come back. Each question is worth one mark and a wrong answer costs a quarter mark.",
        "The order is the real booklet's: arithmetic (26), algebra (10), mensuration (3), then statistics with probability (11). "
        "Two questions are past questions word for word. The other 48 are common exam types that no earlier mock here has asked. "
        "Give each question about 50 seconds. Press Copy answers at the end to get a report you can paste into the chat.",
    ],
)

Q = []
def add(s, q, o, e, k="one", n=False, c=False, a=None, **x):
    d = dict(s=s, q=q, o=o, e=e, k=k, n=n, c=c, a=a); d.update(x); Q.append(d)

A = "Arithmetic"
G = "Algebra"
M = "Mensuration"
S = "Statistics & Probability"

# ============================================================ ARITHMETIC (26)
add(A, "If 1² + 2² + 3² + … + 10² = 385, then the value of 2² + 4² + 6² + … + 20² is:",
    ["1,540", "770", "1,155", "2,310"],
    "Each term is a double: 2² = 4 × 1², 4² = 4 × 2², …, 20² = 4 × 10². So the new sum is 4 × 385 = 1,540. "
    "Trap: 770 only doubles the sum, but squaring a double gives 4 times. Family: simplification (2015 Q55, 2018 Q55, 2021 Q55). "
    "Next: 3² + 6² + … + 30² = 9 × 385 = 3,465.",
    calc="4*385")
add(A, "The recurring decimal 1.272727… (27 repeating) is equal to the fraction:",
    ["14/11", "127/99", "127/100", "13/11"],
    "0.272727… = 27/99 = 3/11 (two repeating digits go over 99). Add the whole number: 1 + 3/11 = 14/11. "
    "Trap: 127/99 puts all the digits over 99, but the 1 does not repeat; the correct top is 127 − 1 = 126, and 126/99 = 14/11. "
    "Family: decimals (2018 Q54 and Q56, 2021 Q54 and Q56). Next: 2.3636… = 26/11.",
    calc="14/11")
add(A, "252 mangoes, 336 apples and 420 oranges are to be packed in boxes. Every box must hold the same number of fruits and only one kind of fruit, with none left over. The least number of boxes needed is:",
    ["12", "84", "15", "24"],
    "Fewest boxes means the biggest box. The biggest box size is the H.C.F. of 252, 336 and 420 = 84. "
    "Boxes: 252 ÷ 84 = 3, 336 ÷ 84 = 4, 420 ÷ 84 = 5, total 12. Trap: 84 is the number of fruits in one box, not the number of boxes. "
    "Family: H.C.F. and L.C.M. (2015 Q51 and Q58, 2018 Q53 and Q82, 2021 Q52 and Q53, 2025 Q61 and Q79). Next: students of three classes seated in rooms, least number of rooms.",
    calc="(252+336+420)/84")
add(A, "A job needs 45 man-days of work. One man works on the first day, two men on the second day, three men on the third day, and so on. In how many days will the job be finished?",
    ["9", "10", "15", "8"],
    "The work done after n days is 1 + 2 + 3 + … + n = n(n + 1)/2 man-days (one man-day = one man working one day). "
    "n(n + 1)/2 = 45, so n(n + 1) = 90 = 9 × 10 and n = 9. Trap: 10 takes the wrong factor of 90. "
    "Family: time and work (2015 Q56 and Q77, 2018 Q61, 2021 Q61, 2025 Q53 and Q73). Next: 10 men start and one man leaves every day.",
    calc="(-1+(1+8*45)**0.5)/2")
add(A, "A sum of money doubles itself in 4 years at compound interest. In how many years will it become 8 times itself at the same rate?",
    ["12 years", "16 years", "28 years", "32 years"],
    "At compound interest the money doubles again every 4 years: 2 times in 4 years, 4 times in 8 years, 8 times in 12 years. "
    "Shortcut: 8 = 2³, so 3 × 4 = 12 years. Trap: 28 years is the simple interest answer (interest of 7 times the sum, 7 × 4). "
    "Family: interest (2015 Q78, 2018 Q60, 2021 Q60, 2025 Q78 and Q90). Next: 3 times in 5 years, so 27 times in 15 years.",
    calc="4*3")
add(A, "A man was asked to find 7/8 of a number. By mistake he found 7/18 of it, and his answer was 770 less than the correct one. The number is:",
    ["1,584", "1,540", "1,980", "880"],
    "The gap between the two fractions is 7/8 − 7/18 = 63/72 − 28/72 = 35/72. So 35/72 of the number = 770, and the number = 770 × 72 ÷ 35 = 22 × 72 = 1,584. "
    "Check: 7/8 of 1,584 = 1,386 and 7/18 of 1,584 = 616; 1,386 − 616 = 770 ✓. "
    "Trap: 880 takes 770 as 7/8 of the number. Family: fraction word sums (2025 Q51 and Q87). Next: multiplied by 5/3 in place of 3/5.",
    calc="770/(7/8-7/18)")
add(A, "A leak at the bottom empties a full tank in 10 hours. When a tap that brings in 4 litres a minute is also open, the full tank becomes empty in 15 hours. The capacity of the tank is:",
    ["7,200 litres", "3,600 litres", "1,440 litres", "6,000 litres"],
    "In one hour the leak empties 1/10. With the tap open only 1/15 goes. So the tap fills 1/10 − 1/15 = 1/30 of the tank in an hour, and it alone fills the tank in 30 hours. "
    "Capacity = 30 × 60 minutes × 4 litres = 7,200 litres. Trap: 3,600 uses 15 hours for the tap. "
    "Family: pipes and cisterns (2025 Q74 and Q91). Next: the same with the tap given in litres per hour.",
    calc="1/(1/10-1/15)*60*4")
add(A, "A fort has food for 1,200 men for 40 days at 900 g per man a day. If 300 more men join on the first day and each man is given only 600 g a day, the food will last:",
    ["48 days", "32 days", "60 days", "75 days"],
    "Total food = men × days × grams = 1,200 × 40 × 900. New use per day = 1,500 × 600. Days = (1,200 × 40 × 900) ÷ (1,500 × 600) = 48. "
    "Trap: 32 changes only the men; 60 changes only the ration. Family: chain rule, food for men (2015 Q76, 2025 Q95). "
    "Next: find the ration when the men and the days are both given.",
    calc="1200*40*900/(1500*600)")
add(A, "A man walks to a place and rides back in 6 hours in all. Walking both ways takes him 8 hours 30 minutes. How long would riding both ways take?",
    ["3 hours 30 minutes", "2 hours 30 minutes", "4 hours 15 minutes", "3 hours"],
    "Let W be the time to walk one way and R the time to ride one way. W + R = 6, so 2W + 2R = 12 hours. 2W = 8½ hours. So 2R = 12 − 8½ = 3½ hours. "
    "Trap: 2 hours 30 minutes is 8½ − 6, which is W − R. Shortcut: (2 × mixed time) − walking time. "
    "Family: speed and time (2018 Q62, 2021 Q62, 2025 Q54 and Q64). Next: ride both ways given, find walking both ways.",
    nocalc=True)
add(A, "An officer wants to stand 5,200 soldiers in rows so that the number of rows equals the number of soldiers in each row. He finds 16 soldiers left over. The number of soldiers in each row is:",
    ["72", "68", "74", "78"],
    "Soldiers standing in the square = 5,200 − 16 = 5,184. Each row has √5,184 = 72 (70² = 4,900, and 72² = 5,184). "
    "Quick check by the last digit: the root of a number ending in 4 ends in 2 or 8; 78² = 6,084 is too big and 68² = 4,624 is too small. "
    "Family: square roots (2025 Q99). Next: how many more soldiers are needed for the next square (73² = 5,329, so 129 more).",
    calc="(5200-16)**0.5")
add(A, "Which of the following is the greatest?",
    ["∛3 (cube root of 3)", "√2 (square root of 2)", "⁶√6 (sixth root of 6)", "¹²√25 (twelfth root of 25)"],
    "Raise each to the power 12 (the L.C.M. of 2, 3, 6 and 12) and compare whole numbers: (√2)¹² = 2⁶ = 64; (∛3)¹² = 3⁴ = 81; (⁶√6)¹² = 6² = 36; the twelfth root of 25 gives 25. "
    "The largest is 81, so ∛3 is the greatest. Trap: a bigger number under the root does not mean a bigger value. "
    "Family: surds and indices (2015 Q54, 2018 Q63 and Q65, 2021 Q63, 2025 Q76 and Q80). Next: arrange three surds in rising order.",
    nocalc=True)
add(A, "The price of petrol goes up by 25%. A man is ready to raise his spending on petrol by only 10%. By what per cent must he cut his use of petrol?",
    ["12%", "15%", "20%", "13.6%"],
    "Use = spending ÷ price. Take 100 each: new use = 110 ÷ 1.25 = 88. So the cut is 100 − 88 = 12%. "
    "Trap: 15% just subtracts 25 − 10; 20% is the cut when the spending does not change at all. "
    "Family: percentage (2015 Q60, 2018 Q57 and Q58, 2021 Q57 and Q58, 2025 Q57 and Q58). Next: price falls 20% and spending falls 4%: use rises 20%.",
    calc="100-110/1.25")
add(A, "At what time between 2 o'clock and 3 o'clock will the hands of a clock point in exactly opposite directions?",
    ["43 7/11 minutes past 2", "10 10/11 minutes past 2", "27 3/11 minutes past 2", "40 minutes past 2"],
    "At 2 o'clock the minute hand is 60° behind the hour hand. To be opposite it must first catch up 60° and then go 180° ahead: 240° in all. "
    "It gains 5½° each minute, so the time is 240 ÷ 5½ = 480/11 = 43 7/11 minutes past 2. "
    "Trap: 10 10/11 is when the hands are together; 27 3/11 is when they are at a right angle. "
    "Family: clocks (2025 Q55 and Q69). Next: hands in a straight line but opposite between 7 and 8 (5 5/11 minutes past 7).",
    nocalc=True)
add(A, "1/(1·2·3) + 1/(2·3·4) + 1/(3·4·5) + 1/(4·5·6) = ?",
    ["7/30", "7/15", "1/5", "4/15"],
    "Each term splits into a difference: 1/(n(n+1)(n+2)) = ½ [1/(n(n+1)) − 1/((n+1)(n+2))]. The middle parts cancel, so the sum = ½ [1/(1·2) − 1/(5·6)] = ½ × (15/30 − 1/30) = ½ × 14/30 = 7/30. "
    "Check by adding: 1/6 + 1/24 + 1/60 + 1/120 = (20 + 5 + 2 + 1)/120 = 28/120 = 7/30 ✓. "
    "Trap: 7/15 forgets the ½. Family: series of fractions (2018 Q51, 2021 Q51). Next: the same series up to 1/(8·9·10) = 11/45.",
    calc="1/6+1/24+1/60+1/120")
add(A, "A profit of 20% on the selling price is equal to what per cent profit on the cost price?",
    ["25%", "20%", "16 2/3%", "24%"],
    "Let the selling price be Rs. 100. The profit is Rs. 20, so the cost price is Rs. 80. Profit on cost = 20/80 × 100 = 25%. "
    "Trap: 16 2/3% goes the other way (20% on cost, seen as a share of the selling price). "
    "Family: profit and loss (2015 Q79, 2018 Q59, 2021 Q59, 2025 Q72 and Q89). Next: a profit of 25% on the selling price is 33 1/3% on cost.",
    calc="20/80*100")
add(A, "A pipe fills a tank in 40 minutes. Another pipe has twice the diameter, and water flows through both at the same speed. The second pipe alone will fill the tank in:",
    ["10 minutes", "20 minutes", "5 minutes", "80 minutes"],
    "The water that comes in depends on the area of the pipe's mouth, πr². Twice the diameter gives 2² = 4 times the area, so 4 times the water. Time = 40 ÷ 4 = 10 minutes. "
    "Trap: 20 minutes treats twice the diameter as twice the water. Family: pipes and cisterns (2025 Q74 and Q91). "
    "Next: three pipes whose diameters are 1, 2 and 3 cm share the flow as 1 : 4 : 9.",
    calc="40/2**2")
add(A, "The least number by which 72 must be multiplied so that the product is divisible by 112 is:",
    ["14", "8", "16", "7"],
    "72 = 2³ × 3² and 112 = 2⁴ × 7. The product needs 2⁴ × 7; 72 already has 2³, so it still needs one 2 and one 7: 2 × 7 = 14. "
    "Shortcut: 112 ÷ H.C.F. (72, 112) = 112 ÷ 8 = 14. Check: 72 × 14 = 1,008 = 112 × 9 ✓. "
    "Trap: 7 forgets the missing 2; 8 is the H.C.F. Family: number system (2015 Q59 and Q61, 2018 Q52, 2021 Q82 and Q93, 2025 Q56 and Q70). Next: the least number that makes 60 a multiple of 132 (11).",
    calc="112/8")
add(A, "In a division sum, the divisor is 10 times the quotient and 5 times the remainder. If the remainder is 46, the dividend is:",
    ["5,336", "5,290", "4,276", "5,346"],
    "Divisor = 5 × 46 = 230. Quotient = 230 ÷ 10 = 23. Dividend = divisor × quotient + remainder = 230 × 23 + 46 = 5,290 + 46 = 5,336. "
    "Trap: 5,290 forgets to add the remainder. Family: number system (2015 Q59 and Q61, 2018 Q52, 2021 Q82 and Q93, 2025 Q56 and Q70). "
    "Next: the divisor is 12 times the quotient and 3 times the remainder, remainder 48.",
    calc="230*23+46")
add(A, "Two trains of equal length run on parallel tracks in the same direction at 46 km/h and 36 km/h. The faster train passes the slower one completely in 36 seconds. The length of each train is:",
    ["50 m", "100 m", "72 m", "80 m"],
    "Same direction, so subtract: 46 − 36 = 10 km/h = 10 × 5/18 = 25/9 m/s. Distance covered in 36 seconds = 25/9 × 36 = 100 m. "
    "This is the length of both trains together, so each is 100 ÷ 2 = 50 m. Trap: 100 m forgets to halve. "
    "Family: trains (2025 Q59 and Q82). Next: the same trains in opposite directions, find the time.",
    calc="10*5/18*36/2")
add(A, "In a 100 m race A beats B by 10 m. They race again, but this time A starts 10 m behind the starting line and B starts from the line. If both keep the same speeds, the result is:",
    ["A wins by 1 m", "B wins by 1 m", "They reach together", "A wins by 10 m"],
    "While A runs 100 m, B runs 90 m, so B runs 9/10 of whatever A runs. Now A must run 110 m. In that time B runs 110 × 9/10 = 99 m, so B is still 1 m short. A wins by 1 m. "
    "Trap: 'together' feels right because A gave back the same 10 m, but A's lead grows with the distance. "
    "Family: races (2025 Q60 and Q65). Next: how far behind the line must A start for a dead heat (11 1/9 m).",
    nocalc=True)
add(A, "A shop has 40 pieces of furniture: stools with 3 legs and chairs with 4 legs. The total number of legs is 145. The number of chairs is:",
    ["25", "15", "20", "30"],
    "Suppose all 40 were stools: 40 × 3 = 120 legs. There are 145 − 120 = 25 extra legs, and each chair adds one extra leg. So there are 25 chairs (and 15 stools). "
    "Check: 25 × 4 + 15 × 3 = 100 + 45 = 145 ✓. Trap: 15 is the number of stools. "
    "Family: heads and legs (2025 Q75). Next: cars and two-wheelers in a parking place, wheels given.",
    calc="145-40*3")
add(A, "An article is sold for Rs. 144. The gain per cent is the same number as the cost price in rupees. The cost price is:",
    ["Rs. 80", "Rs. 90", "Rs. 100", "Rs. 72"],
    "Let the cost be x. Gain = x% of x = x²/100. So x + x²/100 = 144. Test the options: x = 80 gives 80 + 64 = 144 ✓. (90 gives 171, 100 gives 200, 72 gives 123.84.) "
    "Testing the options is faster here than solving the quadratic. "
    "Family: profit and loss (2015 Q79, 2018 Q59, 2021 Q59, 2025 Q72 and Q89). Next: sold for Rs. 75 with the same condition: cost Rs. 50.",
    calc="(-100+(100**2+4*14400)**0.5)/2")
add(A, "A and B invest money in the ratio 3 : 2 for the same time. First 5% of the profit is given to charity, and the rest is shared. If A gets Rs. 855, the total profit is:",
    ["Rs. 1,500", "Rs. 1,425", "Rs. 1,350", "Rs. 1,575"],
    "A has 3 parts of 5, so the shared money = 855 × 5/3 = Rs. 1,425. That is 95% of the profit (5% went to charity). Total = 1,425 ÷ 0.95 = Rs. 1,500. "
    "Trap: Rs. 1,425 stops before adding back the charity money. Family: partnership (2025 Q63 and Q81). "
    "Next: one partner first takes 10% of the profit for managing the business.",
    calc="855*5/3/0.95")
add(A, "Fresh grapes are 90% water and dry grapes are 20% water. What weight of dry grapes is got from 40 kg of fresh grapes?",
    ["5 kg", "4 kg", "8 kg", "20 kg"],
    "Only the water dries up; the solid part stays the same. Solid part in fresh grapes = 10% of 40 = 4 kg. In dry grapes the solid part is 80%. So 80% of the dry weight = 4 kg, and the dry weight = 4 ÷ 0.8 = 5 kg. "
    "Trap: 4 kg is only the solid part; dry grapes still hold some water. "
    "Family: percentage (2015 Q60, 2018 Q57 and Q58, 2021 Q57 and Q58, 2025 Q57 and Q58). Next: salt water boiled down until it is stronger; the salt stays the same.",
    calc="40*0.1/0.8")
add(A, "Two numbers are 20% and 40% more than the third number respectively. The ratio of first and second number is:",
    ["6:7", "7:6", "7:5", "5:7"],
    "Take the third number as 100. The two numbers are 120 and 140, and 120 : 140 = 6 : 7. Trap: 7:6 turns the order around. "
    "2018 Q57 asked the same sum with 20% and 50% (4 : 5). Next: 20% less and 40% less than a third number (80 : 60 = 4 : 3).",
    nocalc=True, src="2021 Q57")
add(A, "An electric pump can fill a tank in 3 hours. Because of a leak in the tank, it took 3½ hours to fill the tank. If the tank is full, how much time will the leak take to empty it?",
    ["21 hours", "23 hours", "19 hours", "24 hours"],
    "The pump fills 1/3 of the tank in an hour. With the leak only 1/3½ = 2/7 is filled in an hour. The leak takes 1/3 − 2/7 = (7 − 6)/21 = 1/21 an hour, so it empties the full tank in 21 hours. "
    "Shortcut: (3 × 3½) ÷ (3½ − 3) = 10.5 ÷ 0.5 = 21. Next: the leak's time given, find the time to fill with the leak.",
    calc="1/(1/3-1/3.5)", src="2025 Q74")

# ============================================================ ALGEBRA (10)
add(G, "Two sets have m and n elements. The first set has 56 more subsets than the second set. The value of m + n is:",
    ["9", "8", "10", "56"],
    "A set of m elements has 2ᵐ subsets. So 2ᵐ − 2ⁿ = 56. Look at the powers of 2: 1, 2, 4, 8, 16, 32, 64. Only 64 − 8 = 56 works, so m = 6 and n = 3. m + n = 9. "
    "Family: sets (2018 Q78 and Q83, 2021 Q78 and Q83). Next: 112 more subsets (128 − 16, so m = 7 and n = 4).",
    calc="6+3")
add(G, "Logs are stacked so that the bottom row has 20 logs, the next row 19, the next 18, and so on. If there are 200 logs in all, the number of rows is:",
    ["16", "25", "10", "20"],
    "The rows form an A.P.: a = 20, d = −1. S = n/2 × [40 − (n − 1)] = 200, so n(41 − n) = 400. This gives n = 16 or 25. "
    "With 25 rows the top row would have 20 − 24 = −4 logs, which is impossible. So n = 16 (the top row has 5 logs). Check: 16 × (20 + 5)/2 = 200 ✓. "
    "Trap: 25 solves the equation but not the real stack. Family: sum of an A.P. (2015 Q62, 2018 Q77, 2021 Q75 and Q76). Next: the number of logs in the top row (5).",
    calc="(41-(41**2-1600)**0.5)/2")
add(G, "The quadratic equation whose roots are each 2 more than the roots of x² − 5x + 6 = 0 is:",
    ["x² − 9x + 20 = 0", "x² − 7x + 8 = 0", "x² − x = 0", "x² + 9x + 20 = 0"],
    "The roots of x² − 5x + 6 = 0 are 2 and 3. Two more than each: 4 and 5. Sum = 9 and product = 20, so the equation is x² − 9x + 20 = 0. "
    "Trap: x² − x = 0 has roots 0 and 1, which are 2 less. x² − 7x + 8 just adds 2 to the numbers in the equation. "
    "Family: roots of a quadratic (2015 Q67 and Q70, 2018 Q64, 2021 Q64). Next: roots that are the reciprocals (6x² − 5x + 1 = 0).",
    nocalc=True)
add(G, "If each element of the 2 × 2 matrix A is 1 and A³ = kA, then the value of k is:",
    ["4", "3", "8", "2"],
    "Row times column: each element of A² = 1 × 1 + 1 × 1 = 2, so A² = 2A. Then A³ = A² × A = 2A × A = 2A² = 2 × 2A = 4A. So k = 4. "
    "Trap: 2 is the value for A². Do not cube each element; matrices are not multiplied that way. "
    "Family: matrices (2018 Q69 and Q70, 2021 Q69 and Q70). Next: Aⁿ = 2ⁿ⁻¹ A, so A⁵ = 16A.",
    calc="4")
add(G, "Two students solve the same equation x² + bx + c = 0. One copies only c wrongly and gets the roots 8 and 2. The other copies only b wrongly and gets the roots −9 and −1. The correct equation is:",
    ["x² − 10x + 9 = 0", "x² + 10x + 9 = 0", "x² − 10x + 16 = 0", "x² + 10x + 16 = 0"],
    "The first student has b right, so the sum of those roots is right: 8 + 2 = 10. The second student has c right, so the product of the roots is right: (−9) × (−1) = 9. "
    "Equation: x² − (sum)x + product = x² − 10x + 9 = 0, with roots 9 and 1. "
    "Trap: x² − 10x + 16 = 0 is the first student's wrong equation; x² + 10x + 9 = 0 is the second student's. "
    "Family: roots of a quadratic (2015 Q67 and Q70, 2018 Q64, 2021 Q64). Next: ask for the correct roots (9 and 1).",
    nocalc=True)
add(G, "If a : b = 3 : 4 and b : c = 6 : 5, then (a + b) : (b + c) = ?",
    ["21 : 22", "7 : 11", "9 : 10", "22 : 21"],
    "Make b the same in both ratios: a : b = 9 : 12 and b : c = 12 : 10, so a : b : c = 9 : 12 : 10. Then (a + b) : (b + c) = 21 : 22. "
    "Trap: 7 : 11 adds the ratio numbers without making b equal; 9 : 10 is a : c. "
    "Family: ratio equations (2018 Q67, 2021 Q67). Next: a : b = 1 : 2, b : c = 3 : 4, find (a + c) : b = 11 : 6.",
    nocalc=True)
add(G, "In the quadratic equation ax² + bx + c = 0, if a is positive and c is negative, the roots are always:",
    ["real and unequal", "real and equal", "not real", "both positive"],
    "The discriminant is D = b² − 4ac. With a positive and c negative, ac is negative, so −4ac is positive. b² is never negative. So D is always more than 0, and the roots are real and unequal. "
    "The product of the roots is c/a, which is negative here, so one root is positive and the other negative, never both positive. Example: x² + 2x − 8 = 0 has roots 2 and −4. "
    "Family: discriminant (2015 Q65, 2018 Q72, 2021 Q72). Next: D = 0 means real and equal; D below 0 means not real.",
    nocalc=True)
add(G, "54 is divided into two parts such that 10 times the first part and 22 times the second part add up to 780. The bigger part is:",
    ["34", "20", "30", "36"],
    "Suppose both parts were multiplied by 10: 54 × 10 = 540. The extra 780 − 540 = 240 comes from the second part, 12 extra for each unit. Second part = 240 ÷ 12 = 20 and the first part = 34. "
    "Check: 340 + 440 = 780 ✓. The bigger part is 34. Trap: 20 is the smaller part. "
    "Family: word equations (2015 Q69, 2025 Q62 and Q98). Next: 84 split so that half of one part equals one-fifth of the other.",
    calc="54-(780-540)/12")
add(G, "If A is a subset of B, then A ∪ B is equal to:",
    ["B", "A", "the empty set", "B − A"],
    "A subset of B means every element of A is already in B. Joining A to B adds nothing new, so A ∪ B = B. In the same way the common part A ∩ B = A. "
    "Example: A = {1, 2} and B = {1, 2, 3}: A ∪ B = {1, 2, 3} = B. Trap: A is the answer for A ∩ B. "
    "Family: sets (2018 Q78 and Q83, 2021 Q78 and Q83). Next: if A is a subset of B, A − B is the empty set.",
    nocalc=True)
add(G, "In a town 70% of the people like tea and 75% like coffee. The least possible percentage of people who like both is:",
    ["45%", "5%", "70%", "25%"],
    "n(A ∩ B) = n(A) + n(B) − n(A ∪ B). The common part is least when the union is as large as it can be, 100%. So least = 70 + 75 − 100 = 45%. "
    "Trap: 70% is the greatest possible value (all tea lovers also like coffee); 5% is only the difference. "
    "Family: sets (2018 Q78 and Q83, 2021 Q78 and Q83). Next: the greatest possible percentage who like both (70%).",
    calc="70+75-100")

# ============================================================ MENSURATION (3)
add(M, "The minute hand of a clock is 21 cm long. The area it sweeps in 10 minutes is (take π = 22/7):",
    ["231 cm²", "1,386 cm²", "22 cm²", "462 cm²"],
    "In 60 minutes the hand sweeps the full circle: πr² = 22/7 × 21 × 21 = 1,386 cm². In 10 minutes it sweeps 10/60 = 1/6 of it: 1,386 ÷ 6 = 231 cm². "
    "Trap: 22 is the length of the arc made by the tip (in cm), not an area; 1,386 is the full circle. "
    "Family: circle and sector (2015 Q82 and Q83, 2018 Q87 and Q88, 2021 Q87). Next: the distance the tip moves in 35 minutes.",
    calc="22/7*21*21/6")
add(M, "A tree is broken by the wind. Its top touches the ground 8 m from the foot of the tree and makes an angle of 30° with the ground. The height of the tree before it broke was:",
    ["8√3 m", "8/√3 m", "16/√3 m", "16√3 m"],
    "The standing part, the ground and the broken part make a right triangle. Standing part = 8 tan 30° = 8/√3. Broken part (the slant side) = 8 ÷ cos 30° = 16/√3. "
    "Full height = 8/√3 + 16/√3 = 24/√3 = 8√3 m, about 13.9 m. Trap: 8/√3 is only the standing part and 16/√3 only the broken part. "
    "Family: heights and distances (2021 Q86). Next: the full height given, find where it broke.",
    nocalc=True)
add(M, "The cost of fencing a square field at Rs. 20 per metre is Rs. 8,000. The area of the field is:",
    ["10,000 m²", "1,600 m²", "40,000 m²", "160,000 m²"],
    "Fence goes along the perimeter: 8,000 ÷ 20 = 400 m. One side = 400 ÷ 4 = 100 m. Area = 100 × 100 = 10,000 m² (this is exactly 1 hectare). "
    "Trap: 160,000 squares the perimeter; 1,600 is 400 × 4. "
    "Family: area and perimeter (2015 Q80 and Q84). Next: the cost of levelling the same field at Rs. 2 per square metre (Rs. 20,000).",
    calc="(8000/20/4)**2")

# ============================================================ STATISTICS & PROBABILITY (11)
add(S, "A number is chosen at random from 1 to 100. The probability that the digit 7 appears in it is:",
    ["19/100", "20/100", "10/100", "18/100"],
    "7 in the units place: 7, 17, 27, …, 97 = 10 numbers. 7 in the tens place: 70 to 79 = 10 numbers. 77 is in both lists, so count it once: 10 + 10 − 1 = 19. Probability = 19/100. "
    "Trap: 20/100 counts 77 twice. Family: probability with numbers (2018 Q84, 2021 Q81 and Q85). Next: numbers from 1 to 100 with no 7 in them (81/100).",
    calc="(10+10-1)/100")
add(S, "A bag has 5 red balls and some blue balls. If the probability of drawing a blue ball is twice that of drawing a red ball, the number of blue balls is:",
    ["10", "5", "15", "20"],
    "Both probabilities have the same total below, so twice the probability means twice the number of balls: blue = 2 × 5 = 10. "
    "Check: P(blue) = 10/15 = 2/3 and P(red) = 5/15 = 1/3 ✓. Trap: 15 is the total number of balls. "
    "Family: balls in a bag (2015 Q98, 2018 Q85 and Q91, 2021 Q84). Next: the probability of blue is given as 3/4, find the number of blue balls (15).",
    calc="5*2")
add(S, "Which of the following can NOT be the probability of an event?",
    ["−1.5", "2/3", "15%", "0.7"],
    "A probability is never below 0 and never above 1. −1.5 is negative, so it cannot be a probability. 2/3, 0.7 and 15% (= 0.15) all lie between 0 and 1. "
    "0 is the probability of an impossible event and 1 that of a sure event. "
    "Family: probability basics (2015 Q96, 2018 Q79 and Q90, 2021 Q79 and Q91). Next: 5/4 or 101% in the same question; both are above 1.",
    k="not", nocalc=True)
add(S, "One letter is chosen at random from the word ASSISTANT and one from the word STATISTICS. The probability that both are the same letter is:",
    ["19/90", "1/5", "17/90", "4/19"],
    "ASSISTANT has 9 letters: A 2, S 3, I 1, T 2, N 1. STATISTICS has 10 letters: S 3, T 3, A 1, I 2, C 1. Total pairs = 9 × 10 = 90. "
    "Same letter: A 2 × 1 = 2, S 3 × 3 = 9, I 1 × 2 = 2, T 2 × 3 = 6; total 19. Probability = 19/90. "
    "Method: count each letter in both words, multiply, add. Family: letters of a word (2018 Q89, 2021 Q89). Next: both letters are vowels.",
    calc="(2*1+3*3+1*2+2*3)/90")
add(S, "A number x is chosen at random from −3, −2, −1, 0, 1, 2, 3. The probability that |x| < 2 is:",
    ["3/7", "2/7", "5/7", "4/7"],
    "|x| means the size of x without its sign. |x| < 2 is true for −1, 0 and 1: 3 numbers out of 7. Probability = 3/7. "
    "Trap: 5/7 also takes −2 and 2, but 2 is not less than 2; 2/7 forgets 0. "
    "Family: probability with numbers (2018 Q84, 2021 Q81 and Q85). Next: the probability that x² ≤ 4 (5/7).",
    calc="3/7")
add(S, "Bag A has 3 white and 2 black balls. Bag B has 2 white and 4 black balls. One ball is drawn from each bag. The probability that both are white is:",
    ["1/5", "14/15", "5/11", "2/5"],
    "The two draws do not affect each other, so multiply: P(white from A) = 3/5 and P(white from B) = 2/6 = 1/3. Both white = 3/5 × 1/3 = 1/5. "
    "Trap: 14/15 adds the two; 5/11 mixes all the balls into one bag. "
    "Family: balls in a bag (2015 Q98, 2018 Q85 and Q91, 2021 Q84). Next: one white and one black (3/5 × 2/3 + 2/5 × 1/3 = 8/15).",
    calc="3/5*2/6")
add(S, "The geometric mean of 10 positive observations is 4. If every observation is multiplied by 3, the new geometric mean is:",
    ["12", "4", "7", "4 × 3¹⁰"],
    "G.M. = 10th root of the product. Multiplying each of the 10 values by 3 multiplies the product by 3¹⁰, and its 10th root is 3. So the new G.M. = 4 × 3 = 12. "
    "The A.M., G.M. and median all change in the same way when every value is multiplied by a number. Trap: 4 × 3¹⁰ forgets to take the root. "
    "Family: geometric mean (2018 Q94, 2021 Q94). Next: the G.M. of the products of two sets is the product of their G.M.s.",
    calc="4*3")
add(S, "The mean of a, b, c, d and e is 28. If the mean of a, c and e is 24, the mean of b and d is:",
    ["34", "32", "68", "26"],
    "Total of all five = 5 × 28 = 140. Total of a, c, e = 3 × 24 = 72. So b + d = 140 − 72 = 68, and their mean = 68 ÷ 2 = 34. "
    "Trap: 68 is the sum of b and d, not the mean; 32 comes from adding the gap 28 − 24 to 28 without weights. "
    "Family: mean (2018 Q95 and Q96, 2021 Q95 and Q96). Next: the mean of all five from the two group means.",
    calc="(5*28-3*24)/2")
add(S, "There are 10 observations. The first is increased by 1, the second by 2, the third by 3, and so on up to the tenth by 10. Their mean increases by:",
    ["5.5", "10", "55", "5"],
    "Total increase = 1 + 2 + 3 + … + 10 = 55. The mean goes up by the total increase ÷ number of observations = 55 ÷ 10 = 5.5. "
    "You do not need the observations themselves. General rule: (n + 1)/2. Trap: 55 is the increase in the total, not in the mean. "
    "Family: mean (2018 Q95 and Q96, 2021 Q95 and Q96). Next: every observation increased by 5: the mean goes up by 5.",
    calc="55/10")
add(S, "For 10 observations, the sum is 50 and the sum of their squares is 340. Their standard deviation is:",
    ["3", "9", "√29", "5"],
    "Mean = 50 ÷ 10 = 5. Variance = (mean of the squares) − (square of the mean) = 34 − 25 = 9. Standard deviation = √9 = 3. "
    "Trap: 9 is the variance; the standard deviation is its square root. 5 is the mean. "
    "Family: dispersion (2018 Q99 and Q100, 2021 Q97 and Q99). Next: the coefficient of variation of the same data = 3/5 × 100 = 60%.",
    calc="(340/10-(50/10)**2)**0.5")
add(S, "The median of 9 different observations is 20.5. If each of the four largest observations is increased by 2, the median of the new set is:",
    ["20.5", "22.5", "21.5", "18.5"],
    "With 9 observations in order, the median is the 5th. The four largest are the 6th to the 9th. They become larger still, so the 5th value does not move and the median stays 20.5. "
    "The mean would change (by 8/9), but the median looks only at the middle place. Trap: 22.5 adds 2 to the median. "
    "Family: median and mode (2015 Q95, 2018 Q97 and Q98, 2021 Q100). Next: all nine increased by 2: the median also goes up by 2.",
    calc="20.5")
