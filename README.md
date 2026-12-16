# Fraction Matching Experiment

A replication of Experiment 1 from Gabriel, Szucs and Content (2013), *The mental representations of fractions: adults' same-different judgments* (Frontiers in Psychology, 4:385), written in Python with [Expyriment](https://www.expyriment.org/) for a course project. The paper is in `docs/`, together with the assignment text.

**Contents:** [The study](#the-study) · [The task](#the-task) · [Design and stimuli](#design-and-stimuli) · [Adaptations](#adaptations) · [Installation and running](#installation-and-running) · [Data](#data) · [Analysis and results](#analysis-and-results) · [How we checked the code](#how-we-checked-the-code) · [Files](#files) · [Sources](#sources)

## The study

Do adults see a fraction like 3/7 as one value between 0 and 1, or as two separate whole numbers? To test this, participants saw two fractions side by side and decided whether they were the same or different, in two versions of the task:

- **Physical matching:** "same" means written with the same numbers (1/2 and 1/2). Everything else, including 1/2 and 2/4, is "different".
- **Numerical matching:** "same" means equal in value, so 1/2 and 2/4 are also "same".

The key pairs are the **equivalent** ones (1/2 and 2/4), because their correct answer changes between the tasks. In the paper they were by far the hardest condition of the numerical task (about 71% correct and over 2 seconds, against about 1 second for identical pairs), but not harder than other pairs in the physical task. The distance between the two values also mattered only in the numerical task. The authors concluded that adults do not access the value of a fraction automatically, only when the task requires it.

We implemented Experiment 1 only, where both fractions are on screen at the same time.

## The task

A session has two parts, one per task. Each part has an instruction screen, 10 practice trials and two blocks of 140 experimental trials with a break in between. There is no feedback, and a session takes 20 to 30 minutes.

One trial:

1. Fixation cross, 300 ms.
2. Blank screen, 200 ms.
3. Two fractions side by side, until the participant answers or for at most 5 seconds.
4. **Left arrow** = "same", **right arrow** = "different".
5. Blank screen, 200 ms, before the next trial.

![The start of a session: instructions and the first practice trials](docs/demo.gif)

The two fractions always look different from each other: one is in a sans-serif font and the other in a script font, and one has a horizontal fraction bar while the other has an oblique one (3/7). As in the paper, this stops people from matching the fractions by their shape. Which fraction gets which font and bar is random on every trial.

## Design and stimuli

Experimental trials per task:

| Pair type  | Example    | Physical task   | Numerical task   |
|------------|------------|-----------------|------------------|
| Identical  | 1/2 vs 1/2 | 140 (same)      | 70 (same)        |
| Equivalent | 1/2 vs 2/4 | 70 (different)  | 70 (same)        |
| Different  | 1/2 vs 3/5 | 70 (different)  | 140 (different)  |

In both tasks half of the correct answers are "same" and half "different". The trials of a task are shuffled and then split into the two blocks.

- **Fractions:** all proper fractions with denominators 2 to 18, leaving out 10 as the paper did (fractions like 3/10 are too easy to turn into decimals). That gives 144 fractions, 144 possible identical pairs, 96 equivalent pairs and 10,200 different pairs. Trials are drawn from these pools at the start of each session, with no pair repeated within a task.
- **Practice:** ten pairs we made up ourselves with denominators 10, 19, 20 and 40, the ones the paper reports. They are listed in `config.py`.
- **Counterbalancing:** odd participant IDs do the numerical task first and even IDs the physical task first. In different pairs the larger fraction is on the left in exactly half of the trials. Fonts and bars are assigned at random.

## Adaptations

We kept the main comparison of the paper, pair type crossed with task, with the same number of trials per condition. These things differ:

| What | Paper | Ours | Why |
|------|-------|------|-----|
| Response keys | M = same, Q = different (AZERTY) | Left arrow = same, right arrow = different | Our keyboards are QWERTY. As in the paper, the mapping is the same for everyone. |
| Fonts | Arial and Brush Script | Liberation Sans and Z003, included in `fonts/` | The originals are commercial. Liberation Sans has the same letter widths as Arial. Loading the files directly also fixed a bug where Expyriment silently used another font on one of our Linux machines. |
| Font size | Not reported | 72 px, in the paper's 250 × 250 px boxes | The widest fractions fill about 180 of the 250 px. |
| Language, software | French, PsyScope | English, Expyriment, full screen | |
| Participants | 22 psychology students | The 4 members of our group | |
| Identical pairs | 136 fractions, 4 shown twice | 140 of our 144, none repeated | The same rules give us 144 fractions, and we could not tell which ones the paper left out. |
| Equivalent pairs | "All 70 possible" | 70 of 96, drawn per task | The same rules give us 96 pairs. The two tasks may therefore use different equivalent pairs. |
| Different pairs | Chosen by hand to match distances across tasks | Drawn at random for every participant | See below. |
| No answer in 5 s | Not reported | Saved as `none`, counted as incorrect | |
| Blank between trials | 200 ms | 200 ms, about 215 ms in practice | The next screen is prepared after the 200 ms wait. It is the same in every session. |

**Different pairs** are the largest difference. The paper does not list its pairs, only their mean distances, so we draw them at random from all 10,200 pairs while keeping the larger fraction on each side equally often. In 200 simulated sessions our pairs were further apart than the paper's on average:

| Mean distance in different pairs | Paper (physical / numerical) | Ours |
|----------------------------------|------------------------------|------|
| Between the values       | 0.23 / 0.22 | 0.30 |
| Between the numerators   | 3.8 / 3.6   | 4.7  |
| Between the denominators | 4.5 / 4.6   | 4.6  |

Only about 15% of our different pairs share a numerator or denominator. This probably makes them a little easier, which mostly matters for the distance analysis, not for the main comparison. For a larger study we would use one fixed list matched to the paper's distances.

## Installation and running

We used Python 3.14 and Expyriment 1.0.1 on Linux and Windows. In the project folder:

```
python -m venv .venv
source .venv/bin/activate          # on Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
python fraction.py
```

Expyriment asks for a participant ID first (odd and even IDs get different task orders). Space starts each part, Esc stops the experiment. The fonts are included and all stimuli are drawn by the program, so no other files are needed.

All settings are in `config.py`: run mode, timing, display, fonts, keys and stimuli. The run mode sets the length:

| `RUN_MODE` | Practice per task | Experimental per task | Use |
|------------|-------------------|-----------------------|-----|
| `toy`   | 10 | 4, hand-picked | Quick checks, in Expyriment's develop mode |
| `pilot` | 2  | 32             | Trying out the procedure in a few minutes |
| `full`  | 10 | 280            | The real experiment |

In toy and pilot mode every instruction screen shows a red warning line. **Use `full` for real sessions.**

## Data

Each session saves a data file in `data/` and an event log in `events/`. Expyriment names them after the participant ID and the start time, for example `fraction_003_202612151746.xpd` (participant 3, 15 Dec 2026, 17:46). The lines starting with `#` at the top hold session information such as the date, the Expyriment version, the font files and short hashes of `fraction.py` and `config.py`.

Then there is one row per trial:

| Column | Meaning |
|--------|---------|
| `subject_id` | Participant ID |
| `task` | `numerical` or `physical` |
| `pair_type` | `identical`, `equivalent` or `different` |
| `frac_left`, `frac_right` | The two fractions, e.g. `3/7` |
| `font_left`, `font_right` | `sans` or `script` |
| `bar_left`, `bar_right` | `horizontal` or `oblique` |
| `response` | `same`, `different`, or `none` after 5 s without an answer |
| `correct` | `True` or `False` |
| `rt_ms` | Response time in ms from the moment the fractions appeared, `NA` without an answer |
| `phase` | `practice` or `experimental` |
| `block` | 1 or 2, or 0 for practice |
| `trial_in_block` | Position in the block, from 1 |
| `task_order` | `numerical_then_physical` or `physical_then_numerical` |
| `run_mode` | `toy`, `pilot` or `full` |

The files are comma-separated text and load in pandas with `pd.read_csv(path, comment="#")`.

The repository contains the four full sessions we ran (IDs 3, 4, 10 and 99). All four ran the same code. Participant 4's files show different hashes (`97eed7` instead of `3e48f2` for `fraction.py`) only because that session ran on Windows, where the files have Windows line endings.

## Analysis and results

```
python analysis/data_analysis_frac.py
```

The script reads every file in `data/`, keeps the experimental trials of full runs and uses only correct answers for response times, as in the paper. It saves `results/merged_all_subjects.csv` with all experimental trials and three plots at 300 dpi in `results/figures/`.

The paper excluded participants below 50% correct in any condition. Participant 3 had 28.6% correct on equivalent pairs in the numerical task. We kept them in the analysis; their accuracy in every other condition is above 90%.

**Results (4 participants, 560 trials each):**

| Task | | Identical | Equivalent | Different |
|------|-|-----------|------------|-----------|
| Numerical | Correct | 98.9% | **59.6%** | 94.8% |
| | Response time | 1074 ms | **2226 ms** | 1729 ms |
| Physical | Correct | 96.8% | 97.1% | 96.4% |
| | Response time | 827 ms | 901 ms | 913 ms |

Response times are means over all correct trials.

![Response time by pair type and task](results/figures/rt_by_pair_type.png)

The main finding of the paper is replicated. In the numerical task, equivalent pairs were much slower and less accurate than the other pairs, while in the physical task the three pair types hardly differed. Without participant 3, accuracy on numerical equivalent pairs is 70.0%, close to the paper's 71%.

![Response time by pair type, one line per participant](results/figures/rt_by_pair_type_per_participant.png)

The slowdown for equivalent pairs in the numerical task appears in every participant, and in the physical task every participant's line is almost flat.

![Response time by distance, different pairs only](results/figures/rt_by_global_difference_different_pairs.png)

For the distance effect we only look at different pairs, because identical and equivalent pairs always have a distance of 0 (`rt_by_global_difference.png` shows all pairs). In the numerical task, responses got slightly faster as the two values were further apart (about 25 ms per 0.1), in the same direction as the paper, but with four participants this is too small to tell apart from noise. In the physical task there is no consistent effect.

## How we checked the code

- We ran the experiment many times in toy and pilot mode and checked both the screen and the saved data.
- We also ran it without a screen, with simulated key presses, in all three modes. In those runs we checked the number of trials per pair type, the block sizes, the side of the larger fraction, that the two fractions always differed in font and bar, that no pair repeated, and that the task order followed the participant ID.
- When we reorganized the code, we fixed the random seed and compared the data files of the old and new version row by row. We learned that Expyriment resets the seed when it is imported, so the seed has to be set after the import.

## Files

```
fraction.py                  the experiment
config.py                    all settings of the experiment
requirements.txt             Python packages
fonts/                       the two fonts, with their licenses
data/                        data files of the four sessions (.xpd)
events/                      event logs of the four sessions (.xpe)
analysis/
  data_analysis_frac.py      analysis and plots
results/                     made by the analysis script
  merged_all_subjects.csv    all experimental trials of the four sessions
  figures/                   the result plots
docs/                        the assignment, the original article and a demo recording (demo.gif)
```

## Sources

- Gabriel, F., Szucs, D., & Content, A. (2013). The mental representations of fractions: adults' same-different judgments. *Frontiers in Psychology, 4*, 385. https://doi.org/10.3389/fpsyg.2013.00385
- Krause, F., & Lindemann, O. (2014). Expyriment: A Python library for cognitive and neuroscientific experiments. *Behavior Research Methods, 46*(2), 416-428. https://doi.org/10.3758/s13428-013-0390-6

Apart from Expyriment and the analysis packages (pandas, seaborn, matplotlib) we did not reuse outside code. The fonts are included under their own licenses, which are in `fonts/`:

- Liberation Sans, by Red Hat and Google, SIL Open Font License 1.1.
- Z003, from the URW base35 collection by URW++, GNU AGPL 3 with a font exception. Source: https://github.com/ArtifexSoftware/urw-base35-fonts

Our code is under the MIT license, see `LICENSE`.
