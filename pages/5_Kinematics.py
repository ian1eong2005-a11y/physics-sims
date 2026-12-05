import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from core.page import chapter_page
from quizzes.kinematics import QUESTIONS

APPLETS = [
    dict(name="Kinematics Graph Matcher", file="kinematics-graphs", height=840, opts={"start": "simple"},
         blurb="Pick a type of motion or drag your own speed–time graph. The car drives it, leaving a dot every second, while cursors move along both graphs. **Watch** shows both graphs, **Gradient** measures the acceleration with a triangle, **Area** splits the area under the speed–time graph into shapes, and the **Match game** asks you to pick the graph from the dots.",
         tasks=[
             "**Predict:** choose 'Uniform acceleration' and hide the distance–time graph. Sketch what it will look like, then show it. Were you right? Use the dots to explain why it is not a straight line.",
             "Gradient mode: switch between 'Uniform', 'Increasing' and 'Decreasing' acceleration and drag the Time slider. Write one sentence for each about how the gradient triangle changes.",
             "Choose 'Speed up, cruise, slow down'. Before pressing Play, work out the total distance from the areas. Then play it in Area mode and check your working.",
             "Custom: drag the points to make a journey where the car travels exactly 100 m in 20 s. How many different graphs can your group find? Then score five in a row in the Match game.",
         ]),
]

chapter_page("Ch 2 · Kinematics", "2c–2h", APPLETS, QUESTIONS, key="kin")
