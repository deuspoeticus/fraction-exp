"""Fraction matching experiment: Gabriel, Szucs & Content (2013), Experiment 1.

Two fractions appear side by side and the participant judges them "same" or
"different". In the physical task "same" means written with the same numbers
(1/2 - 1/2); in the numerical task it means having the same value (1/2 - 1/2
and 1/2 - 2/4). Each task has a practice block and two experimental blocks;
task order alternates with the participant ID.

All settings (run mode, timing, layout, keys, stimuli) are in config.py.
Run with:  python fraction.py
"""

import random
from fractions import Fraction
from itertools import combinations

import expyriment as xpy

import config


### Setup ###
if config.RUN_MODE not in ("toy", "pilot", "full"):
    raise ValueError("RUN_MODE must be toy, pilot, or full")
if config.RUN_MODE == "toy":
    xpy.control.set_develop_mode()
xpy.control.defaults.window_mode = False  # full screen, even in develop mode

exp = xpy.design.Experiment(
    name=config.EXPERIMENT_NAME,
    background_colour=config.BACKGROUND,
    foreground_colour=config.FOREGROUND,
)

# Columns of the data file, in order. Each trial's row is built as a dict with
# exactly these keys (see save_trial), so names and values cannot get out of step.
DATA_COLUMNS = [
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
    "run_mode",
]
exp.data_variable_names = DATA_COLUMNS
xpy.control.initialize(exp)


### Stimulus lists ###
# A fraction is kept as (numerator, denominator), not as a number, because the
# physical task depends on how it is written (1/2 and 2/4 are different stimuli).

def get_pair_type(pair):
    """Classify a pair as identical (same numbers), equivalent (same value) or different."""
    left, right = pair
    if left == right:
        return "identical"
    if Fraction(*left) == Fraction(*right):
        return "equivalent"
    return "different"


def expects_same(task, pair_type):
    """Whether the correct answer is "same" for this pair type in this task."""
    if task == "physical":
        return pair_type == "identical"
    return pair_type != "different"


def build_candidate_pairs():
    """Return every possible identical, equivalent and different pair of proper fractions."""
    fractions = [
        (numerator, denominator)
        for denominator in range(config.MIN_DENOMINATOR, config.MAX_DENOMINATOR + 1)
        if denominator not in config.EXCLUDED_DENOMINATORS
        for numerator in range(1, denominator)  # numerator < denominator: proper fractions only
    ]
    identical = [(fraction, fraction) for fraction in fractions]
    equivalent = []
    different = []
    for left, right in combinations(fractions, 2):
        if get_pair_type((left, right)) == "equivalent":
            if random.random() < 0.5:
                left, right = right, left
            equivalent.append((left, right))
        else:  # combinations() never pairs a fraction with itself, so this is "different"
            # Store the larger fraction first until each task assigns display sides.
            different.append((left, right) if Fraction(*left) > Fraction(*right) else (right, left))
    return identical, equivalent, different


def sample_different_pairs(different, count):
    """Sample distinct pairs and put the larger fraction on each side equally often."""
    pairs = random.sample(different, count)
    midpoint = count // 2
    return pairs[:midpoint] + [(right, left) for left, right in pairs[midpoint:]]


def build_trial_lists():
    """Return the shuffled experimental trials of the numerical and the physical task."""
    if config.RUN_MODE == "toy":
        numerical = list(config.TOY_NUMERICAL_PAIRS)
        physical = list(config.TOY_PHYSICAL_PAIRS)
    else:
        identical, equivalent, different = build_candidate_pairs()
        quarter = config.TRIALS_PER_QUARTER[config.RUN_MODE]
        numerical = (random.sample(identical, quarter)
                     + random.sample(equivalent, quarter)
                     + sample_different_pairs(different, 2 * quarter))
        physical = (random.sample(identical, 2 * quarter)
                    + random.sample(equivalent, quarter)
                    + sample_different_pairs(different, quarter))
    random.shuffle(numerical)
    random.shuffle(physical)
    return numerical, physical


def practice_pairs(task):
    """Return the shuffled practice pairs; in pilot mode one "same" and one "different" pair."""
    if config.RUN_MODE == "pilot":
        by_response = {True: [], False: []}
        for pair in config.PRACTICE_PAIRS:
            by_response[expects_same(task, get_pair_type(pair))].append(pair)
        pairs = [random.choice(group) for group in by_response.values()]
    else:
        pairs = list(config.PRACTICE_PAIRS)
    random.shuffle(pairs)
    return pairs


numerical_trials, physical_trials = build_trial_lists()


### Drawing ###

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
    shift = max(top.surface_size[1], bottom.surface_size[1]) // 2 + config.BAR_GAP
    top.position = (0, shift)
    bottom.position = (0, -shift)
    half_width = max(top.surface_size[0], bottom.surface_size[0]) // 2 + config.BAR_PADDING // 2
    xpy.stimuli.Line((-half_width, 0), (half_width, 0), line_width=config.BAR_THICKNESS,
                     colour=config.FOREGROUND).plot(box)
    top.plot(box)
    bottom.plot(box)
    return box


fixation_cross = xpy.stimuli.FixCross(size=(config.FIXATION_SIZE, config.FIXATION_SIZE),
                                      line_width=config.FIXATION_LINE_WIDTH)
fixation_cross.preload()
blank_screen = xpy.stimuli.BlankScreen()
blank_screen.preload()


### Instruction screens ###
screen_width, screen_height = exp.screen.size
INSTRUCTION_SIZE = (min(config.INSTRUCTION_MAX_WIDTH, int(screen_width * config.INSTRUCTION_SCREEN_SHARE)),
                    int(screen_height * config.INSTRUCTION_SCREEN_SHARE))


def text_screen(heading, text):
    return xpy.stimuli.TextScreen(size=INSTRUCTION_SIZE, heading=heading, text=text)


mode_tag = "" if config.RUN_MODE == "full" else f" [{config.RUN_MODE.upper()} MODE]"
practice_count = 2 if config.RUN_MODE == "pilot" else len(config.PRACTICE_PAIRS)

instructions_numerical = text_screen(
    "Numerical matching" + mode_tag,
    "In this part, you will be presented with a series of fraction pairs. "
    "Your task is to decide whether the two fractions have the same value. "
    f"Press the {config.KEY_SAME_LABEL} if they have the same value (e.g. 1/2 and 1/2, or 1/2 and 2/4), "
    f"or the {config.KEY_DIFFERENT_LABEL} if their values are different (e.g. 1/2 and 3/5). "
    "The two fractions are always written in different styles; please ignore the style. "
    "Please respond as quickly and accurately as possible. "
    f"Press the {config.KEY_START_LABEL} to begin {practice_count} practice trials.")

instructions_physical = text_screen(
    "Physical matching" + mode_tag,
    "In this part, you will be presented with a series of fraction pairs. "
    "Your task is to decide whether the two fractions are written with exactly the same numbers. "
    f"Press the {config.KEY_SAME_LABEL} if both fractions have the same numerator and denominator (e.g. 1/2 and 1/2), "
    f"or the {config.KEY_DIFFERENT_LABEL} in all other cases, even if their values are equal (e.g. 1/2 and 2/4, or 1/2 and 3/5). "
    "The two fractions are always written in different styles; please ignore the style. "
    "Please respond as quickly and accurately as possible. "
    f"Press the {config.KEY_START_LABEL} to begin {practice_count} practice trials.")


### Trial ###

def save_trial(row):
    """Write one trial (a dict keyed by DATA_COLUMNS) to the data file."""
    if set(row) != set(DATA_COLUMNS):
        raise KeyError(f"Data row keys do not match DATA_COLUMNS: {sorted(set(row) ^ set(DATA_COLUMNS))}")
    exp.data.add([row[column] for column in DATA_COLUMNS])


def run_trial(task, pair, phase, block, trial_in_block, task_order):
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

    if key is None:  # no answer within config.MAX_RESPONSE_MS
        response, correct, rt = "none", False, "NA"
    else:
        said_same = key == config.KEY_SAME
        response = "same" if said_same else "different"
        correct = said_same == expects_same(task, pair_type)

    save_trial({
        "task": task,
        "pair_type": pair_type,
        "frac_left": fraction_text(left),
        "frac_right": fraction_text(right),
        "font_left": font_left,
        "font_right": font_right,
        "bar_left": bar_left,
        "bar_right": bar_right,
        "response": response,
        "correct": correct,
        "rt_ms": rt,
        "phase": phase,
        "block": block,
        "trial_in_block": trial_in_block,
        "task_order": task_order,
        "run_mode": config.RUN_MODE,
    })


### Run ###
xpy.control.start()

# Odd participant IDs start with the numerical task, even IDs with the physical task.
tasks = [
    ("numerical", instructions_numerical, numerical_trials),
    ("physical", instructions_physical, physical_trials),
]
if exp.subject % 2 == 0:
    tasks.reverse()
task_order = "_then_".join(task for task, _, _ in tasks)

for task, instructions, trials in tasks:
    instructions.present()
    exp.keyboard.wait(config.KEY_START)
    for trial_number, pair in enumerate(practice_pairs(task), start=1):
        run_trial(task, pair, "practice", 0, trial_number, task_order)

    text_screen("Practice complete",
                f"Press the {config.KEY_START_LABEL} to begin the {task} matching trials.").present()
    exp.keyboard.wait(config.KEY_START)

    midpoint = len(trials) // 2
    for block, pairs in enumerate((trials[:midpoint], trials[midpoint:]), start=1):
        if block == 2:
            text_screen("Block 1 complete",
                        f"Take a short break. Press the {config.KEY_START_LABEL} "
                        "when you are ready for block 2.").present()
            exp.keyboard.wait(config.KEY_START)
        for trial_number, pair in enumerate(pairs, start=1):
            run_trial(task, pair, "experimental", block, trial_number, task_order)

xpy.control.end(goodbye_text="Thank you for participating!", goodbye_delay=config.GOODBYE_MS)
