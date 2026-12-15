# Fraction Matching Experiment

This repository contains our replication of Experiment 1 from Gabriel, Szucs and Content (2013), *The mental representations of fractions: adults' same-different judgments* (Frontiers in Psychology, 4:385). We wrote it in Python with [Expyriment](https://www.expyriment.org/) for a course project in which each group re-implements one experiment from a published paper and runs it on its own members. The paper is included in `docs/` and the assignment text is in `docs/assignment.txt`.

## The original study

When people look at a fraction like 3/7, do they think of it as a single value somewhere between 0 and 1, or do they mostly process the 3 and the 7 as two separate whole numbers? Earlier studies disagreed on this. Gabriel and colleagues approached the question with a same/different matching task instead of the usual "which fraction is larger?" comparison.

Participants saw two fractions side by side and had to decide whether they were the same or different. There were two versions of the task:

- In **physical matching**, "same" meant the two fractions were written with exactly the same numbers (1/2 and 1/2). Everything else, including 1/2 and 2/4, was "different".
- In **numerical matching**, "same" meant the two fractions had the same value, so both 1/2 and 1/2 and 1/2 and 2/4 counted as "same".

The key pair type is the **equivalent** one (1/2 and 2/4), because its correct answer changes between the two tasks. In the numerical task, equivalent pairs were by far the hardest condition: accuracy dropped to about 71% and responses took over 2 seconds, compared with about 1 second for identical pairs. In the physical task, equivalent pairs were no harder than other different pairs. The authors also found that the distance between the two fraction values affected performance in the numerical task but not in the physical one. Their conclusion was that adults do not access the overall magnitude of a fraction automatically, only when the task requires it.

Experiment 2 of the paper repeated the same tasks with the two fractions shown one after the other. We only implemented Experiment 1, where both fractions are on screen at the same time.

## What a participant does

Each session has two parts, one for each task. Each part starts with an instruction screen and a few practice trials, followed by two blocks of experimental trials with a short break in between. Half of the participants do the numerical task first and the other half start with the physical task.

A single trial goes like this:

1. A fixation cross appears in the middle of the screen for 300 ms.
2. The screen goes blank for 200 ms.
3. Two fractions appear side by side. They stay on screen until the participant answers or 5 seconds have passed.
4. The participant presses the **left arrow** for "same" or the **right arrow** for "different".
5. A blank screen is shown for 200 ms before the next trial starts.

The two fractions in a pair are always drawn differently from each other. One uses a plain sans-serif font and the other a script font, and one has a horizontal fraction bar (numerator above the denominator) while the other has an oblique one (3/7). This was done in the original study so that people cannot just match the two fractions by how they look. Which fraction gets which font and which bar is decided at random on every trial.

There is no feedback during the experiment. A full session takes roughly half an hour.

## Design

| Pair type  | Example    | Physical task | Numerical task |
|------------|------------|---------------|----------------|
| Identical  | 1/2 vs 1/2 | 140 (same)      | 70 (same)        |
| Equivalent | 1/2 vs 2/4 | 70 (different)  | 70 (same)        |
| Different  | 1/2 vs 3/5 | 70 (different)  | 140 (different)  |

Each task has 280 experimental trials, so in both tasks half of the correct answers are "same" and half are "different". The trials of a task are shuffled and then split into two blocks of 140. Both tasks are preceded by 10 practice trials, which are not part of the analysis.

The design is counterbalanced in the following ways:

- **Task order** depends on the participant ID. Odd IDs start with numerical matching and even IDs with physical matching. The order is saved in every row of the data file (`task_order`).
- **Side of the larger fraction.** In different pairs, the larger fraction is on the left in exactly half of the trials and on the right in the other half, as in the paper.
- **Font and bar** are assigned to the left and right fraction at random on each trial.

## Stimuli

All fractions used in the experimental trials are proper fractions (smaller than 1) with denominators from 2 to 18. Denominator 10 is left out, as in the paper, because fractions like 3/10 are too easy to turn into decimals. This gives 144 different fractions, and from them:

- 144 possible identical pairs,
- 96 possible equivalent pairs,
- 10,200 possible different pairs.

At the start of each session the program draws the trials for that participant from these pools without repeating any pair within a task. Fractions are stored as (numerator, denominator) rather than as numbers, since 1/2 and 2/4 have to stay different stimuli for the physical task.

The practice trials use fractions with denominators 10, 19, 20 and 40. The paper only reports these denominators, so we made up the ten practice pairs ourselves (three identical, three equivalent and four different). They are listed in `config.py`.

## Adaptations from the original study

We tried to stay close to the paper, but some things had to change and a few details were not described well enough to copy exactly. The main comparison, pair type (identical, equivalent, different) crossed with task (physical, numerical), is kept as in the paper, with the same number of trials per condition in the full version.

### Response keys

The original study used the M key for "same" and Q for "different" on a Belgian AZERTY keyboard. On our QWERTY keyboards those keys are in different places, so we used the left and right arrow keys instead. Like in the paper, the key mapping is the same for every participant. The authors mention this as a limitation, and we did not change it.

### Fonts

The paper used Arial and "Brush" (presumably Brush Script MT). Both are commercial fonts that we are not allowed to share in a public repository, and not every computer has them. So we include two free fonts in the `fonts/` folder and always use those:

- **Liberation Sans** instead of Arial. It was designed to have exactly the same letter widths as Arial and looks very similar.
- **Z003** instead of Brush Script. It is a calligraphic script font, so it still looks clearly different from the sans-serif one, which is what the manipulation needs.

Because the fonts come with the experiment, every group member sees exactly the same stimuli, whether they run it on Windows, macOS or Linux. Our first version looked for installed fonts by name instead, and it turned out that this did not always work: on one of our Linux machines Expyriment did not find Liberation Sans even though it was installed, and quietly used a different font. Loading the font files directly avoids this. The font files used are also written into the header of each data file. The paper does not give a font size, so we chose 72 px. At that size the widest fractions, such as 16/17, take up about 180 of the 250 pixels of their box, which keeps them easy to read while leaving a clear gap between the two fractions. Screens had fewer pixels in 2013, so a 250 pixel box was physically larger then, and our larger numbers are partly meant to make up for that.

### Language and setup

The instructions are in English instead of French. The paper ran the experiment with PsyScope; we use Expyriment in full-screen mode at the monitor's own resolution, keeping the 250 by 250 pixel box for each fraction that the paper describes. The original participants were 22 psychology students; our participants are the members of our group.

### Number of identical and equivalent pairs

The paper says its rules gave 136 identical fractions, four of which were shown twice to reach 140, and that it used "all 70 possible" equivalent pairs. When we apply the same rules we get 144 fractions and 96 equivalent pairs, and we could not find out which ones the authors left out. Our version therefore draws 140 of the 144 identical pairs without repeating any, and draws 70 of the 96 equivalent pairs for each task. A side effect is that the two tasks do not necessarily use the same equivalent pairs, while in the paper they probably did.

### Different pairs

This is the biggest difference from the original. The paper selected its different pairs by hand so that the distances between them matched across the two tasks. Its Table 1 gives the mean distance between the fraction values (0.23), between the numerators (3.8) and between the denominators (4.5). It also included pairs that share a numerator or a denominator on purpose. The paper does not list the actual pairs, so we could not reuse them.

We decided to draw the different pairs at random for every participant from all 10,200 possible pairs, while still keeping the larger fraction on each side equally often. We considered building a fixed list chosen to match Table 1, but that would have meant guessing parts of the selection (for example how many pairs should share a number) and re-piloting the task, and the main comparison does not depend on it. The table below compares the paper's distances with what random sampling gives on average. Our numbers come from simulating 200 sessions.

| Distance in different pairs | Paper, physical task | Paper, numerical task | Our random sampling (both tasks) |
|-----------------------------|----------------------|-----------------------|----------------------------------|
| Between fraction values      | 0.23 ± 0.15 | 0.22 ± 0.14 | 0.30 ± 0.21 |
| Between numerators           | 3.8 ± 2.6   | 3.6 ± 2.4   | 4.7 ± 3.5   |
| Between denominators         | 4.5 ± 2.9   | 4.6 ± 2.9   | 4.6 ± 3.6   |

Only about 15% of our random different pairs share a numerator or a denominator. On average our different pairs are further apart than the paper's, which probably makes them a little easier, so accuracy for different pairs may come out higher and response times shorter than in the paper. This mostly matters for the paper's second analysis, the regressions on distance. The main comparison between pair types and tasks is not affected. Because every trial saves both fractions, the real distances of each participant's pairs can be calculated afterwards. If we were to run this with more participants, we would build one fixed list of different pairs that matches the paper's distances and use it for everyone.

### Timeouts

The paper does not say what happened when a participant did not answer within 5 seconds. We save these trials with the response `none`, mark them as incorrect and leave the response time empty (`NA`).

### Shorter test versions

For development we added two shorter modes next to the full experiment (see below). Only the full mode is used for our final data. The pilot mode keeps the same proportions of pair types as the full design, just with fewer trials.

## Installation

We developed and tested the experiment with Python 3.14 and Expyriment 1.0.1 on Linux and Windows. It is easiest to install everything in a virtual environment.

On Linux or macOS:

```
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

On Windows:

```
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
```

No other files are needed. The fonts are included in the `fonts/` folder, and all stimuli are drawn by the program itself, so there are no image or sound files.

## Running the experiment

From the project folder, with the virtual environment active:

```
python fraction.py
```

Expyriment first asks for a participant ID. Use a different number for each participant, and remember that odd and even numbers get the two task orders. Press the space bar to start each part after reading the instructions. Pressing Esc stops the experiment at any point.

How long the experiment is depends on `RUN_MODE` in `config.py`:

| Mode    | Practice trials per task | Experimental trials per task | Used for |
|---------|--------------------------|------------------------------|----------|
| `toy`   | 10 | 4, hand-picked   | Checking the program quickly. Runs in Expyriment's develop mode, and data is not meant for analysis. |
| `pilot` | 2  | 32 (two blocks of 16) | Trying out the whole procedure in a few minutes. |
| `full`  | 10 | 280 (two blocks of 140) | The real experiment, as in the paper. |

In toy and pilot mode every instruction screen shows a red warning line, so it is hard to collect real data in the wrong mode by accident. **Set `RUN_MODE = "full"` before running a real session.**

## Settings

Everything that defines the experiment is in `config.py`, so `fraction.py` does not need to be edited to change it. The file is divided into sections:

- **Run mode**: which version to run, and how many trials each version has.
- **Display**: colours, the size of the fraction boxes, font size, fraction bar, fixation cross, and the text styles of the instruction screens. The instruction text is sized for a 1080 pixel tall screen and scales with the actual screen height, while the fractions themselves always keep the paper's fixed 250 pixel boxes.
- **Fonts**: the font files used for the two styles and for bold text on the instruction screens.
- **Timing**: fixation, blank, response window and inter-trial interval, all in milliseconds.
- **Response keys**: the keys and how they are named in the instructions. If you change a key, change its label too.
- **Stimuli**: the range of denominators, the practice pairs and the pairs used in toy mode.

## Data

Expyriment saves one data file per session in `data/` and a detailed event log in `events/`. The files are named after the participant ID, for example `fraction_003.xpd`. If a file with that name already exists, a date and time is added to the new file's name instead of overwriting the old one.

The lines starting with `#` at the top of a data file contain information about the session, such as the date, the Expyriment version and the font files that were used. After that comes one row per trial with these columns:

| Column | Meaning |
|--------|---------|
| `subject_id` | Participant ID entered at the start |
| `task` | `numerical` or `physical` |
| `pair_type` | `identical`, `equivalent` or `different` |
| `frac_left`, `frac_right` | The two fractions as written, e.g. `3/7` |
| `font_left`, `font_right` | `sans` or `script` |
| `bar_left`, `bar_right` | `horizontal` or `oblique` |
| `response` | `same`, `different`, or `none` if there was no answer within 5 seconds |
| `correct` | `True` or `False` |
| `rt_ms` | Response time in milliseconds from the moment the fractions appeared, `NA` if there was no answer |
| `phase` | `practice` or `experimental` |
| `block` | 1 or 2 for experimental trials, 0 for practice |
| `trial_in_block` | Position of the trial within its block, starting at 1 |
| `task_order` | `numerical_then_physical` or `physical_then_numerical` |
| `run_mode` | `toy`, `pilot` or `full` |

The files are plain comma-separated text, so they can be opened in any spreadsheet program or loaded in Python with:

```python
import pandas as pd
data = pd.read_csv("data/fraction_003.xpd", comment="#")
```

For the analysis we follow the paper. Only rows with `phase` equal to `experimental` and `run_mode` equal to `full` are used, response times are only analysed for correct answers, and a participant would be excluded if their accuracy is below 50% in any condition.

## How we checked the code

While developing we ran the experiment many times in toy and pilot mode and looked at both the screen and the saved data. To check the counts and the counterbalancing without having to sit through hundreds of trials, we also ran the program without a screen, with key presses simulated, in all three modes. In those runs we checked that each task had the right number of trials per pair type, that the blocks had the right size, that the larger fraction was on the left in exactly half of the different pairs, that the two fractions always differed in font and bar, that no pair was repeated, and that the task order alternated with the participant ID.

When we cleaned up the code, we wanted to be sure that the experiment itself did not change. We fixed Python's random seed, ran the old and the new version in every mode and compared the data files, which had to be identical row by row. One thing we learned along the way is that Expyriment resets the random seed when it is imported, so the seed has to be set after the import, otherwise every run comes out differently.

## Files

```
fraction.py        the experiment
config.py          all settings (run mode, timing, layout, keys, stimuli)
requirements.txt   Python packages needed
fonts/             the two fonts used in the experiment, with their licenses
docs/
  assignment.txt                              the course assignment
  gabriel-2013-fractions-same-different.pdf   the original article
data/              data files, created when the experiment runs
events/            event logs, created when the experiment runs
```

## Sources

- Gabriel, F., Szucs, D., & Content, A. (2013). The mental representations of fractions: adults' same-different judgments. *Frontiers in Psychology, 4*, 385. https://doi.org/10.3389/fpsyg.2013.00385
- Krause, F., & Lindemann, O. (2014). Expyriment: A Python library for cognitive and neuroscientific experiments. *Behavior Research Methods, 46*(2), 416-428. https://doi.org/10.3758/s13428-013-0390-6

Apart from Expyriment we did not reuse any outside code. The practice pairs were made up by us, based on the denominators reported in the paper.

The fonts in `fonts/` were made by others and are included under their own licenses, which are in the same folder:

- Liberation Sans, by Red Hat and Google, under the SIL Open Font License 1.1 (`fonts/LICENSE-LiberationSans.txt`).
- Z003, from the URW base35 font collection by URW++, under the GNU AGPL version 3 with a font exception (`fonts/LICENSE-Z003.txt`). Source: https://github.com/ArtifexSoftware/urw-base35-fonts

## License

Our code is under the MIT license, see `LICENSE`. The fonts keep their own licenses (see above).
