# fraction task
# purpose is to test subject in matching fractions of both numerical and physical (graphic).

import config
import random
import expyriment as xpy
from itertools import combinations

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
    "response",
    "correct",
    "rt_ms",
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

    if random.random() < 0.5:
        left, right = right, left

    if a * d == c * b:
        equal_list.append((left, right))
    else:
        different_list.append((left, right))
#numerical loop through the different fractions and create a list of identical, equal, and different fractions

# create randomized list of 70 identical, 70 equal, and 140 different fractions for the numerical task
numerical_task_list = random.sample(identical_list, 70) + random.sample(equal_list, 70) + random.sample(different_list, 140)
random.shuffle(numerical_task_list)

#create randomized list of 140 identical, 70 equal, and 70 different fractions for the physical task
physical_task_list = random.sample(identical_list, 140) + random.sample(equal_list, 70) + random.sample(different_list, 70)
random.shuffle(physical_task_list)

if config.TOY_MODE:
    numerical_task_list = random.sample(config.TOY_NUMERICAL_PAIRS, len(config.TOY_NUMERICAL_PAIRS))
    physical_task_list = random.sample(config.TOY_PHYSICAL_PAIRS, len(config.TOY_PHYSICAL_PAIRS))

#physical task loop 140 indentical, 70 equal, 70 different
# numerical task loop 70 indentical, 70 equal, 140s different
# fixation cross

fixation_cross = xpy.stimuli.FixCross(size=(30, 30), line_width=3)
fixation_cross.preload()

# NOTE for Jens: the instruction screens below use "identical / equal / different"
# wording, but the task in the paper (and the README) is a plain same/different judgment.
# Left arrow = "same", right arrow = "different" in both tasks (config.KEY_SAME / KEY_DIFFERENT).
# Only the rule for what counts as "same" differs between the physical and numerical task.
# The screens and the "left/right button" wording should be rewritten to match.

#welcome screen and instructions numerical representation of fractions
welcome_screen_numerical = xpy.stimuli.TextScreen(size=(800, 800), heading="Welcome to the the first part of the experiment",
     text="In this experiment, you will be presented with a series of fractions. "
     "Your task is to determine whether the fractions are identical, equal, or different. "
     "Press the left button if you saw identical or equal fractions, "
     "or the right button if you saw different fractions. "
     "Please respond as quickly and accurately as possible. "
     "Press any key to begin the experiment.")

# welcome screen and instructions for physical representation of fractions
welcome_screen_physical = xpy.stimuli.TextScreen(size=(800, 800), heading="Welcome to the  second part of the experiment",
     text="In this experiment, you will be presented with a series of fractions represented as physical objects. "
     "Your task is to determine whether the fractions are identical, equal, or different. "
     "Press the left button if you saw identical fractions, "
     "or the right button if you saw equal or different fractions. "
     "Please respond as quickly and accurately as possible. "
     "Press any key to begin the experiment.")

#response screen for physical and numerical representation of fractions
response_screen_physical = xpy.stimuli.TextScreen(size=(800, 800), heading="What did you see?",
     text="Press the left button if you saw identical fractions,"
     " or the right button if you saw equal or different fractions.")

response_screen_numerical = xpy.stimuli.TextScreen(size=(800, 800), heading="What did you see?",
     text="Press the left button if you saw identical or equal fractions,"
     " or the right button if you saw different fractions.")


#participant input
 #right arrow key for match
 #left arrow key for no match


##
###

# data collection
 # (trial number, fraction presented, fraction matched, response time, correct/incorrect)

# setup the experiment for physical representation of fractions

# setup the experiment for numerical representation of fractions


### Trial ###
FIXATION_MS = 500
FRACTION_OFFSET = 150  # px from screen centre to each fraction
FRACTION_TEXT_SIZE = 48


def fraction_text(fraction):
    numerator, denominator = fraction
    return f"{numerator}/{denominator}"


def get_pair_type(pair):
    (a, b), (c, d) = pair
    if pair[0] == pair[1]:
        return "identical"
    if a * d == c * b:
        return "equivalent"
    return "different"


def run_trial(task, pair):
    """Show fixation, then both fractions; wait for same/different and log it."""
    left, right = pair
    pair_type = get_pair_type(pair)

    screen = xpy.stimuli.BlankScreen()
    xpy.stimuli.TextLine(fraction_text(left), position=(-FRACTION_OFFSET, 0),
                         text_size=FRACTION_TEXT_SIZE).plot(screen)
    xpy.stimuli.TextLine(fraction_text(right), position=(FRACTION_OFFSET, 0),
                         text_size=FRACTION_TEXT_SIZE).plot(screen)
    screen.preload()

    fixation_cross.present()
    exp.clock.wait(FIXATION_MS)
    screen.present()
    key, rt = exp.keyboard.wait(keys=[config.KEY_SAME, config.KEY_DIFFERENT])

    said_same = key == config.KEY_SAME
    if task == "physical":
        is_same = pair_type == "identical"
    else:  # numerical
        is_same = pair_type != "different"

    exp.data.add([
        task,
        pair_type,
        fraction_text(left),
        fraction_text(right),
        "same" if said_same else "different",
        said_same == is_same,
        rt,
    ])


### Run ###
xpy.control.start(exp)

welcome_screen_numerical.present()
exp.keyboard.wait()

for pair in numerical_task_list:
    run_trial("numerical", pair)

welcome_screen_physical.present()
exp.keyboard.wait()

for pair in physical_task_list:
    run_trial("physical", pair)

# TODO: practice trials, the physical task, blocks and counterbalancing

xpy.control.end(goodbye_text="Thank you for participating!", goodbye_delay=2000)
