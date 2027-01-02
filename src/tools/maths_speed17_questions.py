# Speed Set M17 (2 Jan 2027, user: "Make the speed set"): the 25 skipped and 2 wrong questions of Maths Mock 17,
# options reshuffled by the builder, a quick trick as each explanation. 20 minutes. No new questions.
import os, runpy
_m = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "maths_mock17_questions.py"))["Q"]
T = {
1: "Just compare the powers: 10<sup>0.48z</sup> = 10<sup>2 × 0.72</sup>. So z = 1.44 ÷ 0.48 = <b>3</b>.",
2: "Jump from 1/3 to 3/4 is 5/12. 5 parts = 30, 1 part = 6, 12 parts = <b>72</b>.",
4: "10% off first: 600. Then 2 parts of 5 from 5,400 = 2,160. Add: <b>2,760</b>.",
5: "Take 3 parts: 2 parts gain 15 = +30, 1 part loses 6 = −6. Net 24 on 3 parts = 8%. 640 ÷ 8% = <b>8,000</b>.",
6: "Take the tank as 42 units (LCM of 6 and 7). All three: 7 an hour. After 2 h, 28 left, done by A + B in 7 h = 4 an hour. C = 3 an hour, 42 ÷ 3 = <b>14 h</b>.",
7: "One side: 1200 × 5% × 2 = 120. Other side earns 48 a year. 120 ÷ 48 = <b>2½</b>.",
9: "Lose 10% three times: × 0.9 × 0.9 × 0.9 = 0.729. 72,900 ÷ 0.729 = <b>1,00,000</b>.",
10: "Do not divide. Take the <b>bigger power</b> of 2 or 5: it is <b>4</b>.",
11: "Greatest 4-digit square = 99² = <b>9801</b>. Learn it: greatest 3-digit square is 961 = 31².",
14: "Check the options, not the theory: which one divides by 13? 65, and 65 leaves 5 with 12, 15 and 20. <b>65</b>.",
15: "Read “one at a time”. 2 hours (A then B) = 1/6 + 1/12 = 1/4. Four such pairs = <b>8 hours</b>.",
19: "Take LCM of the two speeds, 6 and 4: 12 km takes 2 h + 3 h = 5 h. You have 1¼ h, a quarter of it, so <b>3 km</b>.",
22: "Same base: x + y = 4 and x − y = 1/4. x = half the sum of the two = <b>17/8</b>.",
24: "Rats × 6 and minutes × 6, so the cats do not change: <b>8</b>.",
27: "Time = rate, so SI = 12r². r² = 432 ÷ 12 = 36, r = <b>6</b>.",
35: "For ax + by = c, area = c² ÷ (2ab) = 144 ÷ 12 = <b>12</b>.",
36: "n(B) = whole − only A = 70 − 18 = <b>52</b>. The 25 is extra.",
37: "4<sup>x</sup> − a quarter of it = 24, so ¾ of 4<sup>x</sup> = 24 and 4<sup>x</sup> = 32. Then x = 5/2, (2x)<sup>x</sup> = 5<sup>2½</sup> = <b>25√5</b>.",
38: "80 more at 4 a step = 20 steps. 15 + 20 = <b>35th</b>.",
39: "Volume ÷ curved surface = r/2, so r = 7. Then h = 264 ÷ 44 = <b>6</b>.",
40: "60° with the ground: ladder = <b>2 × foot</b> = 5 m.",
41: "Ring = (C₁ − C₂)(C₁ + C₂) ÷ 4π = 22 × 154 × 7 ÷ 88 = <b>269.5</b>. No radii needed.",
43: "Test the options: x = 3 gives 3/12 = ¼, then 9/18 = ½. Double. <b>3</b>.",
44: "Pairs with largest number n = 2n − 1. For 4 that is 7, so <b>7/36</b>.",
45: "Ignore + and −. SD × 3 = 12, variance = 12² = <b>144</b>.",
47: "Modal class is 30–40. The neighbours 8 and 7 are nearly equal, and 8 is bigger, so just under 35: <b>34.4</b>.",
49: "One red and one black can come in either order: 2 × (½ × 26/51) = <b>26/51</b>.",
}
Q = []
for n in sorted(T):
    d = dict(_m[n - 1])
    d["e"] = "<b>Quick way:</b> " + T[n] + " <br><br>" + d["e"] + " (Mock 17, Q%d.)" % n
    Q.append(d)
assert len(Q) == 27
META = dict(
    paper="maths", title="ASO Maths Speed Set M17 (27 marks)",
    hub_title="Maths speed set · Mock 17 misses · 27", masthead="Speed 17",
    heading="Paper II (B) · Mathematics · Speed set from Mock 17",
    tagline="27 questions in <b>20 minutes</b>.<br>The ones you skipped or missed in Mock 17,<br>each with a quick trick.",
    key="aso-maths-speed-m17", code="MR17", out="maths/practice/speed-set-17.html",
    minutes=20, seed=20270104, order="given", date="2 Jan 2027",
    weights_note="No draw: the 25 skipped and 2 wrong questions of Maths Mock 17.", draw="none",
    intro=[
        "These are the 25 questions you skipped and the 2 you got wrong in Maths Mock 17, with the options mixed again. You have about 44 seconds each.",
        "Go in rounds. Solve what you can start at once. Mark the rest and come back. Every answer shows the quick way first. Use practice mode if you want to learn the tricks before you race the clock.",
    ],
)
