import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from core.page import chapter_page
from quizzes.charge_current import QUESTIONS

APPLETS = [
    dict(name="Charge and Current Lab", file="charge-current", height=820,
         blurb="**Like and unlike**: two charged balls hang on threads. Set each to + or − and watch them swing apart or together. **Mystery ball**: test a hidden charge with a + or − rod and work out its sign. **Current in a wire**: a battery drives charge round a loop through a resistance wire whose length and thickness you control. Each dot crossing the counting point is 1 C, so the counter adds up Q = I t.",
         tasks=[
             "**Predict:** two − balls hang side by side. Will they swing apart or together? Test it.",
             "Mystery ball: test with the + rod, then the − rod. Do both tests point to the same answer?",
             "**Predict:** which way will the electrons go? Then switch to conventional current. Which way now?",
             "Reset the counter and count 10 s. Count the dots crossing the counting point. Compare the charge with current × time.",
             "Double the length of the wire. What happens to R, to I and to the speed of the dots?",
             "Find two different wires that give the same resistance (hint: length and thickness can cancel out).",
         ]),
]

chapter_page("Ch 12 · Electric Charge and Current of Electricity", "12a–12j", APPLETS, QUESTIONS, key="cc")
