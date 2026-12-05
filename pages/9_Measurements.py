import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from core.page import chapter_page
from quizzes.measurements import QUESTIONS

APPLETS = [
    dict(name="Measuring Lab", file="measurements", height=800,
         blurb="Three tools. **Scale of things** shows the four sizes to know (an atom, a metre rule, a person, the Earth) on a ladder of powers of ten, lets you explore every step with its prefix, and has a Predict game. **Read the scale** puts a metre rule under a magnifier: take the reading yourself and check it. **Which instrument?** lets you pick an instrument for a job and checks its range and its precision against the reading.",
         tasks=[
             "Key four: write down the order of magnitude of each of the four sizes. Cover the screen and say them from memory.",
             "**Predict:** play all 13 objects. How many stars out of 26 can you get?",
             "Explore: find the prefix for 10⁻⁶ m. Name something about that size.",
             "Read the scale: get three metre-rule readings right in a row. Use Show me how only when stuck.",
             "Which instrument? → thickness of a coin. Try every instrument. Which ones have the range? Which have the precision?",
             "Time for ONE swing versus 20 swings with the hand stopwatch: why does the percentage change so much?",
         ]),
]

chapter_page("Ch 1 · Measurements", "1a–1f", APPLETS, QUESTIONS, key="meas")
