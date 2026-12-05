import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from core.page import chapter_page
from quizzes.lss_heat import QUESTIONS


def _c(q, options, answer, why=""):
    return dict(q=q, options=options, answer=answer, why=why)


def _k(label, *any):
    return dict(label=label, any=list(any))


# ---------------------------------------------------------------- Expansion Lab (new)
EXPANSION = dict(
    name="Expansion Lab", file="expansion", height=820,
    blurb="**Solids**: the ball and ring, and a bimetallic strip in a fire alarm, with a zoomed-in view of the particles. "
          "**Liquids and gases**: a metal block, a flask of coloured liquid with a narrow tube and a flask of air with a balloon, all in the same water bath. "
          "**Density**: a block or a liquid on a balance: what happens to its mass, volume and density when it is heated? "
          "**Daily life**: railway tracks, a bridge, power cables, a tight jar lid and hot water poured into a glass. "
          "The temperature is always shown in °C and in kelvin (K = °C + 273).",
    controls=[
        "**Mode**: Solids, Liquids and gases, Density or Daily life.",
        "**Temperature** slider, or the **Cold**, **Room** and **Hot** buttons. The readouts show the temperature in °C and in kelvin.",
        "Solids: choose **Ball and ring** or **Bimetallic strip**. For the ball and ring, choose whether to heat or cool **the ball** or **the ring**, then press **Lower the ball**.",
        "Density: choose a **metal block** or a **coloured liquid** on the balance.",
        "Daily life: choose an **example**. The tick box takes away the gap, joint or slack, so you can see what would go wrong.",
    ],
    guide=[
        dict(do="Mode **Solids**, **Ball and ring**. Leave both at 20 °C and press **Lower the ball**.",
             see="At room temperature the ball is just small enough to pass through the ring. Read the temperature in kelvin: 20 °C is 293 K.",
             check=_c("What is 20 °C in kelvin?", ["20 K", "253 K", "293 K", "373 K"], 2, "K = °C + 273.")),
        dict(do="Press **Lift the ball**. Heat **the ball**: press **Hot**. Then press **Lower the ball**.",
             see="The ball expands and gets stuck on the ring. In the particle view the particles vibrate faster and move slightly further apart. The dashed box shows the size at 20 °C.",
             check=_c("When the ball is heated, its particles…", ["get bigger", "vibrate faster and move slightly further apart", "stop moving", "move closer together"], 1, "The particles themselves never get bigger.")),
        dict(do="Keep the ball hot. Choose **the ring** and press **Hot**.",
             see="The whole ring expands, so the hole in the middle gets bigger too, and the ball drops through.",
             check=_c("When a metal ring is heated, the hole in the middle…", ["gets smaller", "gets bigger", "stays the same size"], 1, "Every part of the ring expands, so the hole gets bigger.")),
        dict(do="Choose **Bimetallic strip**. Press **Hot**, then **Cold**.",
             see="Brass expands more than iron, so the joined strip bends towards the iron when heated and the other way when cooled. When it bends far enough it touches the contact and the fire alarm bell rings.",
             check=_c("When heated, a brass–iron strip bends towards…", ["the brass", "the iron", "neither: it stays straight"], 1, "It bends towards the metal that expands less.")),
        dict(do="Mode **Liquids and gases**. Press **Hot**, then **Cold**.",
             see="All three expand when heated and contract when cooled. The bars show the gas expands most and the solid least. The liquid rises up the narrow tube, just like a liquid-in-glass thermometer.",
             check=_c("For the same temperature rise, which expands the most?", ["the solid", "the liquid", "the gas"], 2, "Gas particles are far apart and free to move.")),
        dict(do="Mode **Density**. Press **Hot** and read the table.",
             see="The mass stays the same, the volume increases, so the density (mass ÷ volume) decreases. Try the coloured liquid too.",
             check=_c("When a liquid is heated, its density…", ["increases", "decreases", "stays the same"], 1, "Same mass, bigger volume, so a smaller density. This is why warm fluid rises.")),
        dict(do="Mode **Daily life**, **Railway track**. Press **Hot**. Then untick the gaps.",
             see="With gaps, the rails expand into the gaps and stay straight. Without gaps, they push on each other and buckle.",
             check=_c("Gaps are left between railway rails to…", ["let rain drain away", "give the rails room to expand on hot days", "make the train quieter"], 1)),
        dict(do="Try **Overhead power cables** (tight, on a cold night) and **Hot water into a glass** (thick glass, very hot water).",
             see="A tight cable contracts on a cold night and snaps, so cables are hung with slack. Thick glass cracks because the inside expands before the outside: glass is a poor conductor.",
             check=_c("Thick glass may crack when boiling water is poured in because…", ["the outside expands first", "the inside expands before the outside", "glass contracts when heated"], 1)),
    ],
    inquiry=[
        dict(title="Which expands most: a solid, a liquid or a gas?",
             question="For the same temperature rise, how does the expansion of a solid, a liquid and a gas compare?",
             change="temperature of the water bath", measure="the volume increase (%) of the solid, the liquid and the gas, from the bar chart",
             keep=["the starting temperature (20 °C)", "the amount of each substance"],
             keep_options=["the starting temperature (20 °C)", "the amount of each substance", "the temperature of the water bath", "the volume increase"],
             predict="I think the … will expand most because its particles …",
             cols=["water bath / °C", "solid: increase / %", "liquid: increase / %", "gas: increase / %"],
             how="Liquids and gases mode. Set the bath to 40, 60, 80 and 100 °C in turn. Read the three bars each time.",
             pattern_keys=[_k("the higher the temperature, the more each one expands", "higher", "more", "increase"),
                           _k("the gas expands most and the solid least", "gas expands most", "gas", "solid least", "solid expands least")],
             model_pattern="The higher the temperature, the more each substance expands. At every temperature the gas expands most, the liquid next and the solid least.",
             conclusion="Solids, liquids and gases all expand when heated. Gases expand most because their particles are far apart and free to move; solids expand least because their particles are held tightly.",
             extend="Set the bath to 0 °C. What happens to each one when it is cooled below 20 °C?"),
        dict(title="How does heating change density?",
             question="When a block of aluminium is heated, what happens to its mass, volume and density?",
             change="temperature of the block", measure="mass, volume and density (from the table)",
             keep=["the block (same material and same piece)"],
             keep_options=["the block (same material and same piece)", "the temperature", "the volume", "the density"],
             predict="When the block is heated, its density will … because …",
             cols=["temperature / °C", "mass / g", "volume / cm³", "density / g/cm³"],
             how="Density mode, metal block. Set 0, 20, 50 and 100 °C. Copy the 'now' column of the table each time.",
             pattern_keys=[_k("the mass stays the same", "mass stays", "mass is the same", "same mass", "mass does not change", "mass unchanged"),
                           _k("the volume increases as it is heated", "volume increase", "volume gets bigger", "volume bigger", "larger volume", "bigger volume"),
                           _k("the density decreases as it is heated", "density decrease", "density gets smaller", "less dense", "lower density", "smaller density")],
             model_pattern="As the temperature rises, the mass stays the same but the volume increases, so the density decreases.",
             conclusion="Heating changes the volume of a substance and therefore its density. Warm fluid is less dense than the cooler fluid around it, so it rises: this is why convection currents form.",
             extend="Switch to the coloured liquid. Does its density change by more or less than the block's for the same temperature rise?"),
    ],
    tasks=[
        "**Predict:** the ball is hot and stuck on the ring. Will heating the ring make the hole bigger or smaller? Test it.",
        "Heat the ball and watch the particle view. Do the particles get bigger? What does change?",
        "Bimetallic strip: at about what temperature does the fire alarm ring? What happens to the strip in very cold liquid nitrogen (−190 °C)?",
        "Liquids and gases: press Hot. Put the solid, liquid and gas in order of how much they expand. Why does a thermometer use a narrow tube?",
        "Density: heat the block. Which numbers in the table change, and which stay the same? Use density = mass ÷ volume to explain.",
        "Daily life: for each example, take away the gap, joint or slack and find a temperature where something goes wrong.",
    ],
)

# ---------------------------------------------------------------- reused 5086 applets, Sec 2 wording
CONDUCTION = dict(
    name="Conduction Lab", file="conduction", height=820, opts={"lo": "2021 LSS · Ch 10 · conduction"},
    blurb="A rod heated at one end. The particles near the heater vibrate faster and collide with their neighbours, passing the heat along the rod from the hot end to the cold end. Choose the material and compare how fast the far end warms up. The graph shows the temperature along the rod.",
    controls=[
        "**Heater at**: Left, Right, Both or Off.",
        "**Heater power** and **Material of rod** (copper, iron, glass or wood).",
        "**Ice on the other end** keeps one end cold.",
        "**Flash when neighbours collide** shows each collision passing heat on.",
        "**Show free electrons** (metals only): the yellow dots help metals conduct heat quickly. You can untick it.",
    ],
    guide=[
        dict(do="Heater at **Left**, material **Copper**. Watch the rod.",
             see="The particles near the heater vibrate faster. The fast vibration spreads along the rod, and the colour shows the heat moving from the hot end to the cold end.",
             check=_c("In a solid, the particles…", ["flow from the hot end to the cold end", "vibrate about fixed positions", "stop moving when cold"], 1, "The particles stay in place; only the heat travels along.")),
        dict(do="Tick **Flash when neighbours collide**.",
             see="Each flash is a collision passing heat to the next particle. Heat is passed along from particle to particle.",
             check=_c("In conduction, heat is passed along…", ["by particles colliding with their neighbours", "by the hot particles travelling along the rod", "from the cold end to the hot end"], 0)),
        dict(do="Press **Reset**, run copper for 30 s and read the **Right end** temperature. Then change the material to **Glass** and do the same.",
             see="The far end of the copper rod warms up much faster. Different materials transfer heat at different rates.",
             check=_c("Which material conducts heat faster?", ["copper", "glass", "they are the same"], 0, "Metals are good conductors of heat.")),
        dict(do="Change the material to **Wood** and reset.",
             see="The far end hardly warms up at all. Wood is a poor conductor (an insulator).",
             check=_c("Pot handles are often made of wood or plastic because these materials are…", ["good conductors", "poor conductors (insulators)", "shiny"], 1, "Little heat reaches your hand.")),
        dict(do="Move the heater to **Right** and tick **Ice on the other end**.",
             see="The heat now flows the other way. Heat always flows from a hotter place to a colder place.",
             check=_c("Heat flows…", ["from a colder object to a hotter one", "from a hotter object to a colder one", "only from left to right"], 1)),
    ],
    inquiry=[
        dict(title="Which material conducts heat fastest?",
             question="How does the material of the rod affect how quickly heat is conducted to the far end?",
             change="material of the rod", measure="temperature of the far (right) end after 30 s",
             keep=["heater power", "the length of the rod", "time (30 s)"], keep_options=["heater power", "the length of the rod", "time (30 s)", "the material"],
             predict="The best conductor will be … because …",
             cols=["material", "right-end temperature after 30 s / °C", "metal or non-metal?"],
             how="Heater on the left, power 60%. Press Reset, run for 30 s, read the Right end readout. Repeat for each material.",
             pattern_keys=[_k("copper fastest, then iron, then glass, wood slowest", "copper", "wood", "fastest", "slowest"),
                           _k("metals conduct heat better than non-metals", "metal", "non-metal", "insulator", "poor conductor")],
             model_pattern="Copper warms the far end fastest, then iron; glass is slow and wood is slowest of all. The metals are good conductors; the non-metals are poor conductors.",
             conclusion="Different materials transfer heat at different rates. Metals are good conductors; non-metals such as glass, wood and plastic are poor conductors (insulators). This is why cooking pots are metal with wooden or plastic handles.",
             extend="Tick Ice on the other end. Does the far end of the wooden rod ever warm up?"),
    ],
    tasks=[
        "**Predict:** will the far end of a copper rod warm up faster or slower than a glass rod? Test both with the same heater power.",
        "Tick 'Flash when neighbours collide'. Do the particles travel along the rod, or do they pass the heat on?",
        "Try wood. Why are the handles of cooking pots made of wood or plastic?",
        "Put ice on the cold end. Does heat ever flow from the cold end to the hot end?",
    ],
)

CONVECTION = dict(
    name="Convection Tank", file="convection", height=820, opts={"lo": "2021 LSS · Ch 10 · convection"},
    blurb="A tank of water or air heated from outside. The particles never get bigger: warm ones move faster and spread apart, so the warm fluid expands, becomes less dense and rises, while cooler, denser fluid sinks to take its place. This is a convection current. Count the particles in boxes A and B to compare densities.",
    tasks=[
        "**Predict:** where will the traced particle go after it passes over the heater? Watch it for 30 s.",
        "Compare the particle counts in boxes A and B. Which region is less dense?",
        "Move the heater to the top. Wait 30 s. Does a current form? Explain why heaters are placed low in a room and air-conditioners high up.",
        "Switch to Gas. Does a convection current still form? Why can convection not happen in a solid?",
    ],
)

RADIATION = dict(
    name="Radiation Lab", file="radiation", height=860, opts={"lo": "2021 LSS · Ch 10 · radiation"},
    blurb="Two cans next to a radiant heater, or two hot cans cooling down. Choose the colour and texture of each can's surface and its starting temperature, remove the air, and compare the temperature–time graphs. Radiation needs no medium: it can travel through a vacuum.",
    controls=[
        "**Experiment**: Absorbing (radiant heater on, the cans start cool) or Emitting (the cans start hot and cool down).",
        "Each can: a **surface** (dull black, shiny black, dull white or shiny silver) and **plain** or **with fins** (bigger surface area).",
        "Emitting only: a **start temperature** for each can.",
        "**Remove the air (vacuum)** and **Show infrared waves**.",
    ],
    guide=[
        dict(do="**Absorbing**. Left can **dull black**, right can **shiny silver**, both plain. Watch the thermometers and the graph.",
             see="The dull black can warms up much faster. It absorbs most of the radiation; the shiny silver can reflects most of it.",
             check=_c("Which surface is the best ABSORBER of radiation?", ["shiny silver", "dull white", "dull black"], 2)),
        dict(do="Make the right can **shiny black** and press Reset. Compare it with the dull black can.",
             see="Both are black, but the dull (rough) one warms up faster. The texture of the surface matters as well as the colour.",
             check=_c("Which warms up faster next to the heater?", ["dull black", "shiny black", "they warm up at the same rate"], 0, "Dull surfaces absorb more radiation than shiny ones.")),
        dict(do="Tick **Remove the air (vacuum)** and press Reset.",
             see="The cans still warm up. Radiation needs no particles to travel through. This is how heat from the Sun crosses space to reach the Earth.",
             check=_c("Heat transfer by radiation…", ["needs air", "needs a solid", "does not need a medium"], 2)),
        dict(do="Switch to **Emitting**. Left can **dull black**, right can **shiny silver**, both starting at 80 °C.",
             see="The dull black can cools down fastest. Good absorbers are also good emitters.",
             check=_c("Which can cools down faster?", ["dull black", "shiny silver", "they cool at the same rate"], 0)),
        dict(do="Make both cans the same surface. Set the left start temperature to 95 °C and the right to 50 °C.",
             see="The hotter can loses heat faster at first. The graph is steepest at the start and flattens as the can cools down.",
             check=_c("The higher the surface temperature, the … an object emits radiation.", ["faster", "slower", "no differently"], 0)),
        dict(do="Give one can **with fins** and compare it with a plain can of the same surface.",
             see="The can with fins cools faster: a bigger surface area emits more radiation. This is why the cooling fins behind a fridge are thin, many and painted black.",
             check=_c("A shiny kettle keeps water hot longer than a dull black one because shiny surfaces are…", ["good emitters", "poor emitters", "good absorbers"], 1)),
    ],
    tasks=[
        "**Predict:** dull black or shiny silver, which can warms up faster next to the radiant heater? Test it.",
        "Compare dull black with shiny black. Does the texture of the surface matter?",
        "Remove the air. Do the cans still warm up? What does that tell you about radiation?",
        "Emitting: which surface cools fastest? Is the best absorber also the best emitter?",
        "Start one can at 95 °C and one at 50 °C (same surface). Which loses heat faster at first?",
    ],
)

APPLETS = [EXPANSION, CONDUCTION, CONVECTION, RADIATION]

chapter_page("Ch 10 · Transfer of Heat Energy and its Effects", "10.1–10.5 (temperature, expansion and contraction, conduction, convection, radiation, applications)", APPLETS, QUESTIONS, key="lsheat", syllabus="2021 LSS")
