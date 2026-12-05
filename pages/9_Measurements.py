import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from core.page import chapter_page
from quizzes.measurements import QUESTIONS

APPLETS = [
    dict(name="Measuring Lab", file="measurements", height=800,
         blurb="Three tools. **Scale of things** walks along powers of ten from an atom to the Earth, with the prefix for each step. **Read the scale** puts a metre rule, vernier calipers or a micrometer screw gauge under a magnifier: take the reading yourself and check it. **Which instrument?** lets you pick an instrument for a job and checks its range and its precision against the reading.",
         tasks=[
             "**Predict:** how many powers of ten separate an ant from the Earth? Slide between them and count.",
             "Find the prefix for 10⁻⁶ m. Name something about that size.",
             "Read the scale: get three readings right in a row on the vernier calipers, then on the micrometer. Use Show me how only when stuck.",
             "Read the scale: how many decimal places does each instrument give, and why?",
             "Which instrument? → thickness of a coin. Try every instrument. Which ones have the range? Which have the precision?",
             "Time for ONE swing versus 20 swings with the hand stopwatch: why does the percentage change so much?",
         ]),
]

chapter_page("Ch 1 · Measurements", "1a–1f", APPLETS, QUESTIONS, key="meas")
