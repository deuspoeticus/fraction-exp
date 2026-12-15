"""Settings for the fraction matching experiment (Gabriel et al., 2013, Exp. 1).

Every number that defines the design, timing or look of the experiment lives
here, so fraction.py never needs editing to change them.
"""
from expyriment.misc.constants import K_LEFT, K_RIGHT, K_SPACE

### Run mode ###
# toy   = 4 hand-picked experimental trials per task, in develop mode
# pilot = 2 practice + 32 experimental trials per task
# full  = 10 practice + 280 experimental trials per task (the paper's design)
RUN_MODE = "pilot"

# Each task's trial list is built from four equal "quarters":
#   numerical task = 1 identical + 1 equivalent + 2 different
#   physical task  = 2 identical + 1 equivalent + 1 different
TRIALS_PER_QUARTER = {"pilot": 8, "full": 70}

### Display ###
EXPERIMENT_NAME = "Fraction Matching Experiment"
BACKGROUND = (255, 255, 255)  # paper: black characters on a white background
FOREGROUND = (0, 0, 0)

FRACTION_BOX = 250  # paper: each fraction occupies a 250 px square
FRACTION_OFFSET = FRACTION_BOX // 2  # px from screen centre to each fraction's centre
FRACTION_TEXT_SIZE = 48

# Horizontal vinculum (fraction bar) drawn between numerator and denominator
BAR_THICKNESS = 3
BAR_PADDING = 16  # bar extends this far past the wider number (half on each side)
BAR_GAP = 6  # vertical space between the bar and each number

FIXATION_SIZE = 30  # px, width and height of the fixation cross
FIXATION_LINE_WIDTH = 3

# Instruction screens: at most this wide (readable line length), and at most
# this share of the screen in each direction so headings stay on-screen.
INSTRUCTION_MAX_WIDTH = 800
INSTRUCTION_SCREEN_SHARE = 0.8

# Fonts (paper: Arial vs Brush). The first candidate that is installed is used;
# the others are look-alike fallbacks for machines without the originals.
FONT_SANS_CANDIDATES = ["Arial", "Liberation Sans", "FreeSans"]
FONT_SCRIPT_CANDIDATES = ["Brush Script MT", "Brush Script", "Segoe Script", "Z003", "URW Chancery L"]

### Timing (ms) ###
# Paper (Exp. 1): fixation 300 -> blank 200 -> pair until response or 5000
# -> blank 200 before the next trial.
FIXATION_MS = 300
BLANK_MS = 200
MAX_RESPONSE_MS = 5000
ITI_MS = 200
GOODBYE_MS = 2000  # how long the closing "thank you" screen stays up

### Response keys ###
# The paper used "m" (same) and "q" (different) on an AZERTY keyboard.
KEY_SAME = K_LEFT
KEY_DIFFERENT = K_RIGHT
KEY_START = K_SPACE  # starts a task from its instruction screen

# How the keys are named in the instructions; keep in sync with the keys above.
KEY_SAME_LABEL = "LEFT arrow key"
KEY_DIFFERENT_LABEL = "RIGHT arrow key"
KEY_START_LABEL = "space bar"

### Stimuli ###
# Paper: proper fractions, numerators 1-17, denominators 2-18, no denominator
# 10 (too easily turned into a decimal).
MIN_DENOMINATOR = 2
MAX_DENOMINATOR = 18
EXCLUDED_DENOMINATORS = (10,)

# Reconstructed practice items using the paper's training denominators (10, 19, 20, 40).
PRACTICE_PAIRS = [
    ((3, 10), (3, 10)),
    ((7, 19), (7, 19)),
    ((9, 20), (9, 20)),
    ((1, 10), (2, 20)),
    ((6, 40), (3, 20)),
    ((4, 10), (16, 40)),
    ((5, 19), (5, 20)),
    ((7, 40), (9, 40)),
    ((8, 10), (11, 20)),
    ((2, 19), (13, 40)),
]

# Toy mode: (numerator, denominator) pairs with the same
# identical:equivalent:different mix as the real lists.
TOY_NUMERICAL_PAIRS = [
    ((1, 2), (1, 2)),   # identical
    ((1, 3), (2, 6)),   # equivalent
    ((2, 5), (3, 4)),   # different
    ((1, 4), (5, 9)),   # different
]
TOY_PHYSICAL_PAIRS = [
    ((3, 4), (3, 4)),   # identical
    ((2, 7), (2, 7)),   # identical
    ((2, 3), (4, 6)),   # equivalent
    ((1, 5), (4, 7)),   # different
]
