from expyriment.misc.constants import K_LEFT, K_RIGHT, K_SPACE

EXPERIMENT_NAME ="Fraction Matching Experiment"
BACKGROUND = (255, 255, 255)
FOREGROUND = (0, 0, 0)

# Timing from the paper (Exp. 1): fixation 300 -> blank 200 -> pair until
# response or 5000 -> blank 200 before the next trial.
FIXATION_MS = 300
BLANK_MS = 200
MAX_RESPONSE_MS = 5000
ITI_MS = 200

FRACTION_BOX = 250  # paper: each fraction occupies a 250 px square
FRACTION_OFFSET = FRACTION_BOX // 2  # px from screen centre to each fraction's centre
FRACTION_TEXT_SIZE = 48

# Response keys: left arrow = "same", right arrow = "different"
KEY_SAME = K_LEFT
KEY_DIFFERENT = K_RIGHT
KEY_START = K_SPACE  # starts a task from its instruction screen

# How the keys are named in the instructions; keep in sync with the keys above.
KEY_SAME_LABEL = "LEFT arrow key"
KEY_DIFFERENT_LABEL = "RIGHT arrow key"
KEY_START_LABEL = "space bar"

# Fonts (paper: Arial vs Brush). The first candidate that is installed is used;
# the others are look-alike fallbacks for machines without the originals.
FONT_SANS_CANDIDATES = ["Arial", "Liberation Sans", "FreeSans"]
FONT_SCRIPT_CANDIDATES = ["Brush Script MT", "Brush Script", "Segoe Script", "Z003", "URW Chancery L"]

# Toy mode: run a few hand-picked pairs per task instead of the full 280,
# for quickly testing the flow. Set to False for real sessions.
TOY_MODE = True

# Reconstructed practice items using the paper's training denominators.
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

# (numerator, denominator) pairs, same identical:equivalent:different mix as the real lists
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
