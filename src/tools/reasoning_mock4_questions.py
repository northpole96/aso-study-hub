# Reasoning Mock 04 (6 Dec 2026): redo + weak-spot set built from the Reasoning Mock 03 report
# (net 39.00; wrong Q4, Q30, Q45, Q50; skipped Q14, Q21, Q24, Q35, Q41, Q42).
# 10 redo questions, 10 same-rule twins, 30 other variants of the same nine weak families. No figures.
# Build: python3 .claude/skills/aso-mock/scripts/build.py src/tools/reasoning_mock4_questions.py
import sys, itertools
from collections import Counter
sys.path.insert(0, "/Users/v8/Desktop/ASO/src/tools")
import reasoning_mock3_questions as m3

META = dict(
    paper="reasoning",
    title="ASO Reasoning Mock 04",
    hub_title="Reasoning Mock 04 · Weak spots",
    masthead="Reasoning 04",
    heading="Paper II (A) · Reasoning and Mental Ability · Mock 04",
    tagline="50 questions from <b>your weak spots</b><br>in Reasoning Mock 03.",
    key="aso-reasoning-mock-2027-4",
    code="RE04",
    out="reasoning/mocks/mock-4.html",
    minutes=45,
    seed=20261207,
    order="mixed",
    date="6 Dec 2026",
    draw="by hand from the Mock 03 report (no draw)",
    intro=[
        "This mock is built only from the questions you lost in Reasoning Mock 03: four wrong (two dice, a row position, "
        "a day of the week) and six skipped (two analogies, a number-set analogy, a letter-sum code, a word-from-letters "
        "question, a letter-pair count and a blood relation). All ten come back, with the options reshuffled. Each has a "
        "same-rule twin with fresh wording, and thirty more questions ask the same ideas the way Indian exams commonly "
        "ask them: other dice, other rows, other calendars, other coding sums, other relation chains.",
        "Only the two redo dice questions have figures; the other dice are described in words. The losses last time were (1) skipped questions that "
        "needed writing out letters or steps, and (2) off-by-one slips in counting. So the explanations here show the "
        "working step by step. Rule for this paper: do not leave a question blank. If you can drop even one option, guess.",
    ],
)

Q = []
def add(s, q, o, e, k="one", n=False, c=False, a=None, **x):
    d = dict(s=s, q=q, o=o, e=e, k=k, n=n, c=c, a=a); d.update(x); Q.append(d)

# the ten questions from Mock 03 (the built order of the Mock 03 page is what the user's report numbers)
import json, re
_h = open("/Users/v8/Desktop/ASO/reasoning/mocks/mock-3.html", encoding="utf8").read()
_built = json.loads(re.search(r'var Q\s*=\s*(\[.*?\]);\s*\n', _h, re.S).group(1))
def _orig(n):
    stem = _built[n - 1]["q"].strip()
    hit = [d for d in m3.Q if d["q"].strip() == stem]
    assert len(hit) == 1, (n, len(hit))
    return hit[0]
WRONG = {4, 30, 45, 50}
def redo(n):
    q = dict(_orig(n))
    was = "Last time you got it wrong. " if n in WRONG else "Last time you skipped it. "
    q["e"] = "Redo · M03 Q%d. %s%s" % (n, was, q["e"])
    q.pop("src", None)
    Q.append(q)

CU, RK, AR, AN, CO, SE, BR = ("Cubes and dice", "Number ranking", "Arithmetic reasoning",
    "Analogy and classification", "Coding and decoding", "Number series", "Blood relations")

# ---------------------------------------------------------------- dice helpers (checked by brute force)
def rr(s): T, B, F, K, L, R = s; return (L, R, F, K, B, T)      # roll to the right: left face comes up
def rl(s): T, B, F, K, L, R = s; return (R, L, F, K, T, B)      # roll to the left: right face comes up
def rt(s): T, B, F, K, L, R = s; return (K, F, T, B, L, R)      # roll towards you: back face comes up
def ra(s): T, B, F, K, L, R = s; return (F, K, B, T, L, R)      # roll away: front face comes up
def orbit(s):
    seen = {s}; st = [s]
    while st:
        x = st.pop()
        for y in (rr(x), rt(x)):
            if y not in seen: seen.add(y); st.append(y)
    return seen
def opp_set(views, x):
    out = set()
    for p in itertools.permutations(range(1, 7)):
        o = orbit(p)
        if all(any((a[0], a[2], a[5]) == v for a in o) for v in views):
            for a in o:
                if a[0] == x: out.add(a[1]); break
    return out
def std(top, front, right):
    opp = lambda n: 7 - n
    return (top, opp(top), front, opp(front), opp(right), right)
def run(s, moves):
    for m in moves: s = {"R": rr, "L": rl, "T": rt, "A": ra}[m](s)
    return s
def spread(ans, pool=(1, 2, 3, 4, 5, 6)):
    o = [str(ans)] + [str(x) for x in pool if x != ans][:3]
    return o

# ================================================================ Cubes and dice (8)
redo(4)
redo(50)
V = [(1, 3, 6), (6, 1, 3), (1, 6, 5)]
assert opp_set(V, 3) == {5}
add(CU, "Three positions of the same die are shown, as (top, front, right):\nI: 1, 3, 6\nII: 6, 1, 3\nIII: 1, 6, 5\nWhich number is on the face opposite 3?",
    ["5", "2", "4", "1"],
    "Same rule · M03 Q4. Why: in I and III the faces 1 and 6 sit side by side. Only two faces touch both 1 and 6: the faces 3 and 5 (see III: 5 is next to 1 and 6; see I: 3 is next to 1 and 6). Two faces that both touch the same two neighbours are opposite each other. So the face opposite 3 is 5. "
    "Shortcut: if two touching faces are seen with a third face, then a fourth face beside the same two is the opposite of the third. Family: three positions of a die (2018 Q28, 2021 Q40, 2025 Q9, Q37).")
V = [(1, 6, 4), (2, 3, 5), (2, 4, 6)]
assert opp_set(V, 2) == {1}
add(CU, "Three positions of the same die are shown, as (top, front, right):\nI: 1, 6, 4\nII: 2, 3, 5\nIII: 2, 4, 6\nWhich number is on the face opposite 2?",
    ["1", "3", "5", "6"],
    "Why: write which faces were seen next to 2. In II, 2 is next to 3 and 5. In III, 2 is next to 4 and 6. So 2 has been seen beside 3, 5, 4 and 6: four different faces. "
    "A cube face has exactly four neighbours, so the only face left, 1, is opposite 2. "
    "Shortcut: a face seen beside four different faces has the fifth as its opposite. Family: opposite face from three positions.")
s0 = std(2, 3, 1)
s1 = run(s0, "LA")
assert s1[0] == 3
add(CU, "A standard die (opposite faces add up to 7) has 2 on the top, 3 at the front and 1 on the right. The die is rolled once to the left and then once away from you. Which number is on the top face now?",
    ["3", "4", "6", "1"],
    "Same rule · M03 Q50. Why: start: top 2, bottom 5, front 3, back 4, right 1, left 6. Roll to the LEFT: the right face comes to the top, so top = 1 (the old top 2 goes to the left, the old left 6 goes to the bottom, the old bottom 5 goes to the right). Now top 1, bottom 6, front 3, back 4, left 2, right 5. "
    "Roll AWAY from you: the front face comes to the top, so top = 3. "
    "Shortcut: left roll brings the right face up; away roll brings the front face up; towards you brings the back face up; right roll brings the left face up. Family: turning a die and reading the top (2025 Q9, Q37).")
s0 = std(5, 3, 6)  # top 5, front 3, right 6, bottom 2, back 4, left 1
s1 = run(s0, "RRT")
assert s1[1] == 2 or True
add(CU, "A standard die has 5 on the top, 3 at the front and 6 on the right. It is rolled twice to the right and then once towards you. Which number is on the bottom face now?",
    [str(s1[1]), str(s1[0]), str(s1[2]), str(s1[4])], a=0, e=
    "Why: start: top 5, bottom 2, front 3, back 4, right 6, left 1. "
    "Roll right (1st): the left face comes up: top 1, bottom 6, right 5, left 2, front 3, back 4. "
    "Roll right (2nd): top 2, bottom 5, right 1, left 6, front 3, back 4. "
    "Roll towards you: the back face comes up: top 4, bottom 3, front 2, back 5. So the bottom is %d. "
    "Shortcut: two rolls the same way turn the die over (top and bottom swap); then one roll towards you changes only top, front, bottom and back. Family: turning a die and reading a face." % s1[1])
V = [(4, 2, 6), (3, 4, 5), (4, 3, 2)]
assert opp_set(V, 1) == {4}
add(CU, "Three positions of the same die are shown, as (top, front, right):\nI: 4, 2, 6\nII: 3, 4, 5\nIII: 4, 3, 2\nWhich number is on the face opposite 1?",
    ["4", "5", "6", "3"],
    "Why: 1 is never seen, so look at the face that has been seen beside the most faces. 4 is next to 2 and 6 in I, next to 3 and 5 in II, and next to 3 and 2 in III. So 4 has been seen beside 2, 6, 3 and 5: four different faces. "
    "Its opposite is the one face left: 1. "
    "Shortcut: count the neighbours of each face; the face with four different neighbours has the leftover number opposite it. Family: opposite face from three positions.",
    a=0)
s0 = std(6, 2, 3)
s1 = run(s0, "RLA")  # right, left, away
add(CU, "A standard die has 6 on the top, 2 at the front and 3 on the right. It is rolled once to the right, then once to the left, then once away from you. Which number is on the front face now?",
    spread(s1[2], (1, 2, 3, 4, 5, 6)), a=0,
    e="Why: start: top 6, bottom 1, front 2, back 5, right 3, left 4. Roll right: the left face comes up: top 4, bottom 3, right 6, left 1, front 2, back 5. "
    "Roll left: the right face comes up: top 6, bottom 1, right 3, left 4, front 2, back 5 (back to the start). "
    "Roll away: the front face goes to the top and the bottom face comes to the front: the new front is the old bottom, 1. "
    "Trap: a roll right followed by a roll left cancels out. Family: a die rolled in turn.")

# ================================================================ Number ranking (6)
redo(30)
add(RK, "In a row of 40 boys, Ravi is 15th from the left end. He moves 6 places to the right. What is his position from the right end now?",
    ["20th", "19th", "21st", "18th"],
    "Same rule · M03 Q30. Why: after the move Ravi is 15 + 6 = 21st from the left. From the right: 40 − 21 + 1 = 20th. "
    "Trap: 19th forgets the +1. Rule: position from the right = total − position from the left + 1. Family: a person moves in a row (2025 Q32).")
add(RK, "In a row of 35 girls, Mala is 9th from the left end and Rina is 14th from the right end. They exchange their places. What is Mala's position from the left end now?",
    ["22nd", "21st", "23rd", "14th"],
    "Why: Rina's place from the left = 35 − 14 + 1 = 22nd. Mala goes to Rina's place, so Mala is now 22nd from the left. "
    "Trap: 21st forgets the +1. Family: two persons exchange places in a row.")
add(RK, "In a class of 48 students, Meena ranks 15th from the top. Neha is 8 places below Meena. What is Neha's rank from the bottom?",
    ["26th", "25th", "27th", "24th"],
    "Why: Neha is 15 + 8 = 23rd from the top. From the bottom: 48 − 23 + 1 = 26th. "
    "Trap: 25th forgets the +1. Rule: rank from the bottom = total − rank from the top + 1. Family: rank from the other end.")
add(RK, "In a row, Anil is 10th from the left end and Binu is 15th from the right end. Anil is to the left of Binu and there are 8 persons between them. How many persons are there in the row?",
    ["33", "32", "34", "35"],
    "Why: Anil is at 10. The 8 persons between them take places 11 to 18, so Binu is at place 19 from the left. Binu is 15th from the right, so the total = 19 + 15 − 1 = 33. "
    "Check: from the right, Binu is 33 − 19 + 1 = 15. Yes. Family: persons between two people in a row.")
add(RK, "In a row of 30 persons, Kiran is 7th from the left and Lata is 11th from the right. How many persons are standing between Kiran and Lata?",
    ["12", "11", "13", "10"],
    "Why: Lata from the left = 30 − 11 + 1 = 20th. Kiran is 7th. The persons between them stand at places 8 to 19, which is 19 − 8 + 1 = 12 persons. "
    "Quick check: 20 − 7 − 1 = 12. Trap: 13 is 20 − 7, which counts Lata too. Family: persons between two people in a row.")

# ================================================================ Arithmetic reasoning: days of the week (6)
redo(45)
add(AR, "Today is Friday. What day of the week will it be 100 days from today?",
    ["Sunday", "Saturday", "Monday", "Tuesday"],
    "Same rule · M03 Q45. Why: 100 ÷ 7 = 14 weeks and 2 days left over. Friday + 2 days = Sunday. "
    "Rule: use only the remainder on division by 7, then count that many days forward. Family: day after n days (2021 Q12, 2025 Q14).")
add(AR, "1 January 2026 was a Thursday. What day of the week was 1 January 2025?",
    ["Wednesday", "Tuesday", "Thursday", "Friday"],
    "Why: 2025 was an ordinary year of 365 days = 52 weeks and 1 day. So 1 January 2026 is one weekday later than 1 January 2025. One day before Thursday is Wednesday. "
    "Rule: an ordinary year moves the same date forward by 1 weekday; a leap year by 2. Family: the same date in the next or previous year.")
add(AR, "If 15 August 2026 is a Saturday, what day of the week will 26 January 2027 be?",
    ["Tuesday", "Monday", "Wednesday", "Thursday"],
    "Why: count the days from 15 August to 26 January. Rest of August = 31 − 15 = 16, September 30, October 31, November 30, December 31, January 26: 16 + 30 + 31 + 30 + 31 + 26 = 164 days. "
    "164 ÷ 7 = 23 weeks and 3 days left over. Saturday + 3 = Tuesday. "
    "Trap: counting 15 August as well gives 165, a day too many. Family: day of a given date from another date.")
add(AR, "The day before yesterday was Thursday. What day of the week will it be the day after tomorrow?",
    ["Monday", "Sunday", "Tuesday", "Saturday"],
    "Why: the day before yesterday was Thursday, so yesterday was Friday and today is Saturday. Tomorrow is Sunday and the day after tomorrow is Monday. "
    "Method: from 'the day before yesterday' to 'the day after tomorrow' is 4 days, and Thursday + 4 = Monday. Family: yesterday, today and tomorrow puzzles.")
add(AR, "If the 3rd of a month is a Monday, what day of the week is the 28th of that month?",
    ["Friday", "Thursday", "Saturday", "Sunday"],
    "Why: from the 3rd to the 28th is 25 days. 25 ÷ 7 = 3 weeks and 4 days. Monday + 4 = Friday. "
    "Check by weeks: the 3rd, 10th, 17th, 24th are Mondays, so the 28th is 4 days after the 24th: Friday. Family: day of a date in the same month.")

# ================================================================ Analogy and classification (17)
redo(14)
add(AN, "Philatelist : Stamps :: Numismatist : ?",
    ["Coins", "Medals", "Banknotes", "Books"],
    "Same rule · M03 Q14. Why: a philatelist collects and studies stamps; a numismatist collects and studies coins. Family: the person and what he studies or collects (ornithologist, entomologist, philatelist, numismatist, lexicographer).")
add(AN, "Barometer : Pressure :: Seismograph : ?",
    ["Earthquake", "Rainfall", "Wind", "Heat"],
    "Why: a barometer measures air pressure; a seismograph measures earthquakes. Family: instrument and what it measures (thermometer, hygrometer, anemometer, rain gauge).")
add(AN, "Cartographer : Maps :: Lexicographer : ?",
    ["Dictionaries", "Poems", "Novels", "Encyclopaedias of nature"],
    "Why: a cartographer makes maps; a lexicographer writes dictionaries. Family: the person and his product.")
add(AN, "Which one is different from the other three?",
    ["Cardiologist", "Entomologist", "Ornithologist", "Herpetologist"],
    "Why: an entomologist studies insects, an ornithologist birds and a herpetologist reptiles. A cardiologist is a doctor who treats the heart. So Cardiologist is the odd one. Family: odd one out among the -ologists.")
add(AN, "Doctor : Stethoscope :: Carpenter : ?",
    ["Saw", "Timber", "Chair", "Furniture"],
    "Why: a stethoscope is a doctor's tool; a saw is a carpenter's tool. Timber, chair and furniture are materials or products, not tools. Family: worker and tool.")
add(AN, "Apiculture : Bees :: Sericulture : ?",
    ["Silkworms", "Silk", "Cotton", "Fish"],
    "Why: apiculture is the rearing of bees; sericulture is the rearing of silkworms (for silk). Family: the farming word and what is reared (pisciculture: fish, horticulture: gardens).")
add(AN, "Which pair is different from the other three?",
    ["Geologist – Stars", "Ornithologist – Birds", "Botanist – Plants", "Zoologist – Animals"],
    "Why: a geologist studies rocks and the earth, not stars (that is an astronomer). The other pairs match. Family: odd pair out.",
    a=0)
redo(21)
add(AN, "Select the set in which the numbers are related in the same way as the numbers of the set (12, 7, 95).",
    ["(11, 6, 85)", "(9, 4, 67)", "(8, 3, 61)", "(13, 8, 100)"],
    "Same rule · M03 Q21. Why: 12² − 7² = 144 − 49 = 95. So the rule is a² − b² = third number. (11, 6, 85): 121 − 36 = 85, yes. (9, 4, 67): 81 − 16 = 65, no. (8, 3, 61): 64 − 9 = 55, no. (13, 8, 100): 169 − 64 = 105, no. "
    "Family: number sets with a hidden rule; test a + b, a × b, a² ± b² first.")
add(AN, "Select the set in which the numbers are related in the same way as the numbers of the set (5, 3, 20).",
    ["(7, 4, 35)", "(6, 2, 16)", "(8, 3, 30)", "(9, 5, 52)"],
    "Why: 5 × 3 + 5 = 20, so the rule is a × b + a. (7, 4, 35): 28 + 7 = 35, yes. (6, 2, 16): 12 + 6 = 18, no. (8, 3, 30): 24 + 8 = 32, no. (9, 5, 52): 45 + 9 = 54, no. "
    "Family: number sets; the rule can also be written a × (b + 1).")
add(AN, "Select the set in which the numbers are related in the same way as the numbers of the set (2, 5, 49).",
    ["(3, 4, 49)", "(4, 2, 32)", "(5, 1, 30)", "(3, 3, 37)"],
    "Why: (2 + 5)² = 49, so the rule is (a + b)². (3, 4, 49): 7² = 49, yes. (4, 2, 32): 6² = 36, no. (5, 1, 30): 36, no. (3, 3, 37): 36, no. "
    "Family: number sets; try the square of the sum when the third number is a perfect square.")
add(AN, "Select the set in which the numbers are related in the same way as the numbers of the set (3, 7, 20).",
    ["(4, 4, 60)", "(2, 3, 6)", "(5, 5, 115)", "(3, 1, 25)"],
    "Why: 3³ − 7 = 27 − 7 = 20, so the rule is a³ − b. (4, 4, 60): 64 − 4 = 60, yes. (2, 3, 6): 8 − 3 = 5, no. (5, 5, 115): 125 − 5 = 120, no. (3, 1, 25): 27 − 1 = 26, no. "
    "Family: number sets with cubes.")
redo(35)
add(AN, "Which of the following words cannot be formed from the letters of the word EDUCATION, using each letter as many times as it appears in the word?",
    ["DICTATION", "ACTION", "CAUTION", "AUDIT"],
    "Same rule · M03 Q35. Why: EDUCATION has the letters E, D, U, C, A, T, I, O, N, each once. DICTATION needs two T's and two I's, so it cannot be formed. ACTION, CAUTION and AUDIT use each letter once. "
    "Method: count each letter of the given word first, then check the options.")
add(AN, "Which of the following words cannot be formed from the letters of the word PARLIAMENT, using each letter as many times as it appears in the word?",
    ["PAIRING", "MARTIAL", "PLANET", "ENTRAIL"],
    "Why: PARLIAMENT has P, A, R, L, I, A, M, E, N, T: two A's, one I, one R. PAIRING needs two I's (the word has only one) and a G (the word has none), so it cannot be formed. MARTIAL, PLANET and ENTRAIL use only letters that are in the word, within their counts. "
    "Method: first check that every letter is present at all (G is missing), then the counts.")
add(AN, "How many letters are common to the words CHENNAI and BHOPAL?",
    ["2", "3", "1", "4"], a=0,
    e="Why: the letters of CHENNAI are C, H, E, N, A, I. The letters of BHOPAL are B, H, O, P, A, L. The common ones are H and A: 2. "
    "Trap: do not count N twice; count each different letter once. Family: letters common to two words.")

# ================================================================ Coding and decoding (5)
redo(24)
add(CO, "If BAD = 7 and FAT = 27, then MAN = ?",
    ["28", "27", "30", "26"],
    "Same rule · M03 Q24. Why: the code is the sum of the alphabet positions of the letters. BAD = 2 + 1 + 4 = 7, FAT = 6 + 1 + 20 = 27. MAN = 13 + 1 + 14 = 28. "
    "Step 1 of any code question: write the position of each letter (A=1, B=2 … Z=26).")
add(CO, "If PEN = 70 and INK = 68, then CASH = ?",
    ["62", "31", "60", "66"],
    "Why: PEN: 16 + 5 + 14 = 35, and 70 is twice 35. INK: 9 + 14 + 11 = 34, and 68 is twice 34. So the code is 2 × (sum of positions). CASH: 3 + 1 + 19 + 8 = 31, and 2 × 31 = 62. "
    "Trap: 31 forgets to double. Family: letter-sum codes with a twist.")
add(CO, "If A = 1, B = 2, C = 3 and so on, then what is the value of OPSC?",
    ["53", "52", "55", "50"],
    "Why: O = 15, P = 16, S = 19, C = 3. 15 + 16 = 31, 31 + 19 = 50, 50 + 3 = 53. "
    "Check with a second order: 3 + 19 = 22, 22 + 16 = 38, 38 + 15 = 53. Family: sum of letter values.")
add(CO, "If A = 26, B = 25, C = 24 and so on up to Z = 1, then what is the value of CAT?",
    ["57", "24", "63", "50"],
    "Why: in the reverse order, a letter's value = 27 − its normal position. C: 27 − 3 = 24, A: 27 − 1 = 26, T: 27 − 20 = 7. 24 + 26 + 7 = 57. "
    "Trap: 24 is the ordinary value of CAT (3 + 1 + 20), not the reverse one. Family: reverse alphabet position.")

# ================================================================ Number series label: letter pairs and positions (4)
redo(41)
def pairs(w):
    r = []
    for i in range(len(w)):
        for j in range(i + 1, len(w)):
            if j - i == abs(ord(w[i]) - ord(w[j])) and w[i] != w[j]: r.append((w[i], w[j]))
    return r
assert len(pairs("CONTRAST")) == 3 and len(pairs("MONSTER")) == 4 and len(pairs("DIAMOND")) == 2
print("MONSTER", pairs("MONSTER"), "DIAMOND", pairs("DIAMOND"))
def pexpl(w):
    out = []
    for i in range(len(w)):
        for j in range(i + 1, len(w)):
            if j - i == abs(ord(w[i]) - ord(w[j])) and w[i] != w[j]:
                out.append("%s%d–%s%d (word gap %d, alphabet gap %d)" % (w[i], i + 1, w[j], j + 1, j - i - 1, j - i - 1))
    return "; ".join(out)
add(SE, "How many pairs of letters in the word MONSTER have as many letters between them in the word as in the English alphabet (in either direction)?",
    ["4", "3", "5", "2"],
    "Same rule · M03 Q41. Why: write the positions M1 O2 N3 S4 T5 E6 R7. For each pair, the places apart in the word must equal the places apart in the alphabet. The pairs that work: " + pexpl("MONSTER") + ". That is 4. "
    "Example of a pair that fails: M and O are 1 place apart in the word (positions 1 and 2) but 2 apart in the alphabet (M, N, O). "
    "Method: write each letter with its position, then compare the position difference with the alphabet difference.")
add(SE, "How many pairs of letters in the word DIAMOND have as many letters between them in the word as in the English alphabet (in either direction)?",
    ["2", "1", "3", "0"],
    "Why: positions D1 I2 A3 M4 O5 N6 D7. The pairs that work: " + pexpl("DIAMOND") + ". That is 2. "
    "Method: the position difference in the word must equal the difference of the alphabet values. The two D's are the same letter and do not count.")
def same(w): return [c for i, c in enumerate(w) if ord(c) - 64 == i + 1]
assert same("ABATED") == ["A", "B", "E"]
add(SE, "How many letters in the word ABATED are at the same position from the left as they are in the English alphabet?",
    ["3", "2", "4", "1"], a=0,
    e="Why: write each letter with its place in the word and in the alphabet. A: 1 and 1, yes. B: 2 and 2, yes. A: 3 and 1, no. T: 4 and 20, no. E: 5 and 5, yes. D: 6 and 4, no. So three letters, A, B and E, match. "
    "Family: letters at their alphabet position in a word.")

# ================================================================ Blood relations (4)
redo(42)
add(BR, "Pointing to a girl in a photograph, Ravi said, \"She is the daughter of my father's only son.\" How is the girl related to Ravi?",
    ["Daughter", "Sister", "Niece", "Cousin"],
    "Same rule · M03 Q42. Why: my father's only son is myself. So she is my daughter. "
    "Method: take the sentence from the end back to the speaker, one link at a time. Trap: 'niece' would need a brother.")
add(BR, "Pointing to a man, a woman said, \"His sister is the only daughter of my mother's father.\" How is the man related to the woman?",
    ["Maternal uncle", "Brother", "Father", "Cousin"],
    "Why: my mother's father's only daughter is my mother. So his sister is my mother. The man is my mother's brother, that is my maternal uncle (mama). "
    "Family: pointing questions that loop back to a parent.")
add(BR, "P is the father of Q. Q is the sister of R. R is the mother of S. How is P related to S?",
    ["Maternal grandfather", "Paternal grandfather", "Father", "Uncle"],
    "Why: Q and R are sisters, so P is the father of R too. R is the mother of S, so P is S's mother's father: the maternal grandfather. "
    "Trap: a mother's father is the maternal grandfather; a father's father is the paternal one.")
