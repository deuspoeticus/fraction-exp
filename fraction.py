# fraction task
# purpose is to test subject in matching fractions of both numerical and physical (graphic).

import config
import random
import expyriment as xpy
from fractions import Fraction
from itertools import combinations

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


# Keep each fraction as (numerator, denominator) so its written form is preserved.
fractions = [
    (numerator, denominator)
    for denominator in range(config.MIN_DENOMINATOR, config.MAX_DENOMINATOR + 1)
    if denominator not in config.EXCLUDED_DENOMINATORS
    for numerator in range(1, denominator) #this ensures that the numerator is always less than the denominator, so we only get proper fractions
]

def get_pair_type(pair):
    """Classify a pair as identical (same numbers), equivalent (same value) or different."""
    left, right = pair
    if left == right:
        return "identical"
    if Fraction(*left) == Fraction(*right):
        return "equivalent"
    return "different"


# Candidate pairs for each pair type
identical_list = [(fraction, fraction) for fraction in fractions]
equivalent_list = []
different_list = []

for left, right in combinations(fractions, 2):
    if get_pair_type((left, right)) == "equivalent":
        if random.random() < 0.5:
            left, right = right, left
        equivalent_list.append((left, right))
    else:  # combinations() never pairs a fraction with itself, so this is "different"
        # Store the larger fraction first until each task assigns display sides.
        different_list.append((left, right) if Fraction(*left) > Fraction(*right) else (right, left))


def sample_different_pairs(count):
    """Sample distinct pairs and put the larger fraction on each side equally often."""
    pairs = random.sample(different_list, count)
    midpoint = count // 2
    return pairs[:midpoint] + [(right, left) for left, right in pairs[midpoint:]]


if config.RUN_MODE == "toy":
    numerical_task_list = list(config.TOY_NUMERICAL_PAIRS)
    physical_task_list = list(config.TOY_PHYSICAL_PAIRS)
else:
    quarter = config.TRIALS_PER_QUARTER[config.RUN_MODE]
    numerical_task_list = (random.sample(identical_list, quarter)
                           + random.sample(equivalent_list, quarter)
                           + sample_different_pairs(2 * quarter))
    physical_task_list = (random.sample(identical_list, 2 * quarter)
                          + random.sample(equivalent_list, quarter)
                          + sample_different_pairs(quarter))
random.shuffle(numerical_task_list)
random.shuffle(physical_task_list)
mode_tag = "" if config.RUN_MODE == "full" else f" [{config.RUN_MODE.upper()} MODE]"
# Pilot practice is one "same" and one "different" pair (see practice_pairs).
practice_count = 2 if config.RUN_MODE == "pilot" else len(config.PRACTICE_PAIRS)

fixation_cross = xpy.stimuli.FixCross(size=(config.FIXATION_SIZE, config.FIXATION_SIZE),
                                      line_width=config.FIXATION_LINE_WIDTH)
fixation_cross.preload()
blank_screen = xpy.stimuli.BlankScreen()
blank_screen.preload()

screen_width, screen_height = exp.screen.size
INSTRUCTION_SIZE = (min(config.INSTRUCTION_MAX_WIDTH, int(screen_width * config.INSTRUCTION_SCREEN_SHARE)),
                    int(screen_height * config.INSTRUCTION_SCREEN_SHARE))

welcome_screen_numerical = xpy.stimuli.TextScreen(size=INSTRUCTION_SIZE, heading="Numerical matching" + mode_tag,
     text="In this part, you will be presented with a series of fraction pairs. "
     "Your task is to decide whether the two fractions have the same value. "
     f"Press the {config.KEY_SAME_LABEL} if they have the same value (e.g. 1/2 and 1/2, or 1/2 and 2/4), "
     f"or the {config.KEY_DIFFERENT_LABEL} if their values are different (e.g. 1/2 and 3/5). "
     "The two fractions are always written in different styles; please ignore the style. "
     "Please respond as quickly and accurately as possible. "
     f"Press the {config.KEY_START_LABEL} to begin {practice_count} practice trials.")

# welcome screen and instructions for physical representation of fractions
welcome_screen_physical = xpy.stimuli.TextScreen(size=INSTRUCTION_SIZE, heading="Physical matching" + mode_tag,
     text="In this part, you will be presented with a series of fraction pairs. "
     "Your task is to decide whether the two fractions are written with exactly the same numbers. "
     f"Press the {config.KEY_SAME_LABEL} if both fractions have the same numerator and denominator (e.g. 1/2 and 1/2), "
     f"or the {config.KEY_DIFFERENT_LABEL} in all other cases, even if their values are equal (e.g. 1/2 and 2/4, or 1/2 and 3/5). "
     "The two fractions are always written in different styles; please ignore the style. "
     "Please respond as quickly and accurately as possible. "
     f"Press the {config.KEY_START_LABEL} to begin {practice_count} practice trials.")

### Trial ###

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


def expects_same(task, pair_type):
    if task == "physical":
        return pair_type == "identical"
    return pair_type != "different"


def practice_pairs(task):
    if config.RUN_MODE == "pilot":
        by_response = {True: [], False: []}
        for pair in config.PRACTICE_PAIRS:
            by_response[expects_same(task, get_pair_type(pair))].append(pair)
        pairs = [random.choice(group) for group in by_response.values()]
    else:
        pairs = list(config.PRACTICE_PAIRS)
    random.shuffle(pairs)
    return pairs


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

    is_same = expects_same(task, pair_type)

    if key is None:  # no answer within config.MAX_RESPONSE_MS
        response, correct, rt = "none", False, "NA"
    else:
        said_same = key == config.KEY_SAME
        response = "same" if said_same else "different"
        correct = said_same == is_same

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
    practice = practice_pairs(task)
    for trial_number, pair in enumerate(practice, start=1):
        run_trial(task, pair, "practice", 0, trial_number, task_order)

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
            run_trial(task, pair, "experimental", block, trial_number, task_order)

xpy.control.end(goodbye_text="Thank you for participating!", goodbye_delay=config.GOODBYE_MS)
