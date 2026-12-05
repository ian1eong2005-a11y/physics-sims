import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from core.page import chapter_page
from quizzes.em_spectrum import QUESTIONS

APPLETS = [
    dict(name="EM Spectrum Explorer", file="em-spectrum", height=820,
         blurb="Four modes. **Spectrum**: slide from radio to gamma and watch the wave shorten while the frequency and energy rise, with pictures of the uses and the hazard. **Speed race**: all seven regions cross a vacuum together. **Order it**: drag the regions into order. **Which region?**: match each use or hazard to its region.",
         tasks=[
             "**Predict:** which end of the spectrum is more dangerous? Slide across in Spectrum mode and read the hazard pictures to test your idea.",
             "Speed race: does any wave get ahead? When they reach the finish, which counter climbs fastest, and why?",
             "Order it: sort the seven regions by wavelength, then by frequency. What do you notice about the two orders?",
             "Find the two regions whose hazard is heating, and the three that are ionising. What do the ionising ones have in common? Then score five in a row in Which region?",
         ]),
]

chapter_page("Ch 10 · Electromagnetic Spectrum", "10a–10d", APPLETS, QUESTIONS, key="em")
