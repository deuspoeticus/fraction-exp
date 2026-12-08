from expyriment.misc.constants import K_LEFT, K_RIGHT, K_SPACE

EXPERIMENT_NAME ="Fraction Matching Experiment"
BACKGROUND = (255, 255, 255)
FOREGROUND = (0, 0, 0)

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
FONT_SCRIPT_CANDIDATES = ["Brush Script MT", "Brush Script", "Z003", "URW Chancery L"]

# Toy mode: run a few hand-picked pairs per task instead of the full 280,
# for quickly testing the flow. Set to False for real sessions.
TOY_MODE = True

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
