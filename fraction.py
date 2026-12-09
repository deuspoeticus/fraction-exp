# fraction task
# purpose is to test subject in matching fractions of both numerical and physical (graphic).

import config
import random
import expyriment as xpy
from itertools import combinations

if config.TOY_MODE:
    xpy.control.set_develop_mode()
xpy.control.defaults.window_mode = False  # full screen, even in develop mode

exp = xpy.design.Experiment(
    name=config.EXPERIMENT_NAME,
    background_colour=config.BACKGROUND,
    foreground_colour=config.FOREGROUND,
)
exp.data_variable_names = [
    "task",
    "pair_type",
    "frac_left",
    "frac_right",
    "font_left",
    "font_right",
    "bar_left",
    "bar_right",
    "response",
    "correct",
    "rt_ms",
    "phase",
    "block",
    "trial_in_block",
    "task_order",
]
xpy.control.initialize(exp)


# Keep each fraction as (numerator, denominator) so its written form is preserved.
fractions = [
    (numerator, denominator)
    for denominator in range(2, 19)
    if denominator != 10
    for numerator in range(1, denominator) #this ensures that the numerator is always less than the denominator, so we only get proper fractions
]

# Making a list of identical, equal, and different fractions for the experiment
identical_list = [(fraction, fraction) for fraction in fractions]
equal_list = []
different_list = []

for left, right in combinations(fractions, 2):
    a, b = left
    c, d = right

    if a * d == c * b:
        if random.random() < 0.5:
            left, right = right, left
        equal_list.append((left, right))
    else:
        # Store the larger fraction first until each task assigns display sides.
        different_list.append((left, right) if a * d > c * b else (right, left))


def sample_different_pairs(count):
    """Sample distinct pairs and put the larger fraction on each side equally often."""
    pairs = random.sample(different_list, count)
    midpoint = count // 2
    return pairs[:midpoint] + [(right, left) for left, right in pairs[midpoint:]]


# create randomized list of 70 identical, 70 equal, and 140 different fractions for the numerical task
numerical_task_list = random.sample(identical_list, 70) + random.sample(equal_list, 70) + sample_different_pairs(140)
random.shuffle(numerical_task_list)

#create randomized list of 140 identical, 70 equal, and 70 different fractions for the physical task
physical_task_list = random.sample(identical_list, 140) + random.sample(equal_list, 70) + sample_different_pairs(70)
random.shuffle(physical_task_list)

# Toy mode set up
toy_tag = "" # empty string if toy mode is false

if config.TOY_MODE:
    print("WARNING: TOY_MODE is True: running short test session, not the full experiment.") # warning message
    numerical_task_list = random.sample(config.TOY_NUMERICAL_PAIRS, len(config.TOY_NUMERICAL_PAIRS)) # toy numerical task list
    physical_task_list = random.sample(config.TOY_PHYSICAL_PAIRS, len(config.TOY_PHYSICAL_PAIRS)) # toy physical task list
    toy_tag = " [TOY MODE]" # label to indicate toy mode

# physical task loop 140 indentical, 70 equal, 70 different
# numerical task loop 70 indentical, 70 equal, 140s different
# fixation cross

fixation_cross = xpy.stimuli.FixCross(size=(30, 30), line_width=3)
fixation_cross.preload()
blank_screen = xpy.stimuli.BlankScreen()
blank_screen.preload()

# Instruction screens: at most 800 px wide (readable line length), and at most
# 4/5 of the screen in each direction so headings are never pushed off-screen.
screen_width, screen_height = exp.screen.size
INSTRUCTION_SIZE = (min(800, screen_width * 4 // 5), screen_height * 4 // 5)

# Add label to indicate toy mode

# welcome screen and instructions numerical representation of fractions
welcome_screen_numerical = xpy.stimuli.TextScreen(size=INSTRUCTION_SIZE, heading="Numerical matching" + toy_tag,
     text="In this part, you will be presented with a series of fraction pairs. "
     "Your task is to decide whether the two fractions have the same value. "
     f"Press the {config.KEY_SAME_LABEL} if they have the same value (e.g. 1/2 and 1/2, or 1/2 and 2/4), "
     f"or the {config.KEY_DIFFERENT_LABEL} if their values are different (e.g. 1/2 and 3/5). "
     "The two fractions are always written in different styles; please ignore the style. "
     "Please respond as quickly and accurately as possible. "
     f"Press the {config.KEY_START_LABEL} to begin 10 practice trials.")

# welcome screen and instructions for physical representation of fractions
welcome_screen_physical = xpy.stimuli.TextScreen(size=INSTRUCTION_SIZE, heading="Physical matching" + toy_tag,
     text="In this part, you will be presented with a series of fraction pairs. "
     "Your task is to decide whether the two fractions are written with exactly the same numbers. "
     f"Press the {config.KEY_SAME_LABEL} if both fractions have the same numerator and denominator (e.g. 1/2 and 1/2), "
     f"or the {config.KEY_DIFFERENT_LABEL} in all other cases, even if their values are equal (e.g. 1/2 and 2/4, or 1/2 and 3/5). "
     "The two fractions are always written in different styles; please ignore the style. "
     "Please respond as quickly and accurately as possible. "
     f"Press the {config.KEY_START_LABEL} to begin 10 practice trials.")

#response screen for physical and numerical representation of fractions
response_screen_physical = xpy.stimuli.TextScreen(size=INSTRUCTION_SIZE, heading="What did you see?",
     text=f"Press the {config.KEY_SAME_LABEL} if the fractions were written with the same numbers,"
     f" or the {config.KEY_DIFFERENT_LABEL} if they were not.")

response_screen_numerical = xpy.stimuli.TextScreen(size=INSTRUCTION_SIZE, heading="What did you see?",
     text=f"Press the {config.KEY_SAME_LABEL} if the fractions had the same value,"
     f" or the {config.KEY_DIFFERENT_LABEL} if their values were different.")


#participant input
 #left arrow key for same
 #right arrow key for different


##
###

# data collection
 # (trial number, fraction presented, fraction matched, response time, correct/incorrect)

# setup the experiment for physical representation of fractions

# setup the experiment for numerical representation of fractions


### Trial ###
BAR_THICKNESS = 3
BAR_PADDING = 16  # horizontal bar extends this far past the wider number
BAR_GAP = 6  # vertical space between the horizontal bar and each number


def resolve_font(candidates):
    """Return the file of the first installed font in candidates."""
    for name in candidates:
        path = xpy.misc.find_font(name)
        if path:
            return path
    raise RuntimeError(f"None of these fonts is installed: {candidates}")


FONTS = {
    "sans": resolve_font(config.FONT_SANS_CANDIDATES),
    "script": resolve_font(config.FONT_SCRIPT_CANDIDATES),
}
exp.add_experiment_info([f"font_{style}: {path}" for style, path in FONTS.items()])


def fraction_text(fraction):
    numerator, denominator = fraction
    return f"{numerator}/{denominator}"


def make_fraction(fraction, font, bar, x):
    """Draw one fraction in its own box, centred at (x, 0).

    bar is "horizontal" (numerator over denominator) or "oblique" (a/b).
    """
    numerator, denominator = fraction
    box = xpy.stimuli.Canvas(size=(config.FRACTION_BOX, config.FRACTION_BOX),
                             position=(x, 0), colour=config.BACKGROUND)
    text_style = dict(text_font=FONTS[font], text_size=config.FRACTION_TEXT_SIZE,
                      text_colour=config.FOREGROUND)

    if bar == "oblique":
        xpy.stimuli.TextLine(f"{numerator}/{denominator}", **text_style).plot(box)
        return box

    top = xpy.stimuli.TextLine(str(numerator), **text_style)
    bottom = xpy.stimuli.TextLine(str(denominator), **text_style)
    shift = max(top.surface_size[1], bottom.surface_size[1]) // 2 + BAR_GAP
    top.position = (0, shift)
    bottom.position = (0, -shift)
    half_width = max(top.surface_size[0], bottom.surface_size[0]) // 2 + BAR_PADDING // 2
    xpy.stimuli.Line((-half_width, 0), (half_width, 0), line_width=BAR_THICKNESS,
                     colour=config.FOREGROUND).plot(box)
    top.plot(box)
    bottom.plot(box)
    return box


def get_pair_type(pair):
    (a, b), (c, d) = pair
    if pair[0] == pair[1]:
        return "identical"
    if a * d == c * b:
        return "equivalent"
    return "different"


def run_trial(task, pair, phase, block, trial_in_block):
    """Show fixation, then both fractions; wait for same/different and log it."""
    left, right = pair
    pair_type = get_pair_type(pair)

    # Paper: the two fractions of a pair always differ in font and in bar,
    # so they can't be matched on looks alone. Which side gets which is random.
    font_left, font_right = random.sample(["sans", "script"], 2)
    bar_left, bar_right = random.sample(["horizontal", "oblique"], 2)

    screen = xpy.stimuli.BlankScreen()
    make_fraction(left, font_left, bar_left, -config.FRACTION_OFFSET).plot(screen)
    make_fraction(right, font_right, bar_right, config.FRACTION_OFFSET).plot(screen)
    screen.preload()

    # present() returns how long drawing took; subtract it so each screen
    # stays up for its nominal duration.
    exp.clock.wait(config.FIXATION_MS - fixation_cross.present())
    exp.clock.wait(config.BLANK_MS - blank_screen.present())
    screen.present()
    key, rt = exp.keyboard.wait(keys=[config.KEY_SAME, config.KEY_DIFFERENT],
                                duration=config.MAX_RESPONSE_MS)
    exp.clock.wait(config.ITI_MS - blank_screen.present())

    if task == "physical":
        is_same = pair_type == "identical"
    else:  # numerical
        is_same = pair_type != "different"

    if key is None:  # no answer within config.MAX_RESPONSE_MS
        response, correct, rt = "none", False, "NA"
    else:
        said_same = key == config.KEY_SAME
        response = "same" if said_same else "different"
        correct = said_same == is_same

    exp.data.add([
        task,
        pair_type,
        fraction_text(left),
        fraction_text(right),
        font_left,
        font_right,
        bar_left,
        bar_right,
        response,
        correct,
        rt,
        phase,
        block,
        trial_in_block,
        task_order,
    ])


### Run ###
xpy.control.start()

tasks = [
    ("numerical", welcome_screen_numerical, numerical_task_list),
    ("physical", welcome_screen_physical, physical_task_list),
]
if exp.subject % 2 == 0:
    tasks.reverse()
task_order = "_then_".join(task for task, _, _ in tasks)

for task, instructions, trials in tasks:
    instructions.present()
    exp.keyboard.wait(config.KEY_START)
    practice = random.sample(config.PRACTICE_PAIRS, len(config.PRACTICE_PAIRS))
    for trial_number, pair in enumerate(practice, start=1):
        run_trial(task, pair, "practice", 0, trial_number)

    xpy.stimuli.TextScreen(
        size=INSTRUCTION_SIZE, heading="Practice complete",
        text=f"Press the {config.KEY_START_LABEL} to begin the {task} matching trials.",
    ).present()
    exp.keyboard.wait(config.KEY_START)
    midpoint = len(trials) // 2
    for block, pairs in enumerate((trials[:midpoint], trials[midpoint:]), start=1):
        if block == 2:
            xpy.stimuli.TextScreen(
                size=INSTRUCTION_SIZE, heading="Block 1 complete",
                text=f"Take a short break. Press the {config.KEY_START_LABEL} when you are ready for block 2.",
            ).present()
            exp.keyboard.wait(config.KEY_START)
        for trial_number, pair in enumerate(pairs, start=1):
            run_trial(task, pair, "experimental", block, trial_number)

xpy.control.end(goodbye_text="Thank you for participating!", goodbye_delay=2000)
