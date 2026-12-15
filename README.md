# Fraction Matching Experiment

An [Expyriment](https://www.expyriment.org/) implementation of
Gabriel, Szucs & Content (2013), *The mental representations of fractions: adults' same–different judgments*, Frontiers in Psychology.

## Task

Two fractions appear side by side. Participants press the **left arrow** for "same" or the **right arrow** for "different". The original study used **M** and **Q** respectively on an AZERTY keyboard.

- **Physical matching:** "same" only if both fractions have identical numerator and denominator (1/2 – 1/2).
- **Numerical matching:** "same" if both fractions have the same value (1/2 – 1/2 and 1/2 – 2/4).

| Pair type  | Example   | Physical task | Numerical task |
|------------|-----------|---------------|----------------|
| Identical  | 1/2 – 1/2 | 140           | 70             |
| Equivalent | 1/2 – 2/4 | 70            | 70             |
| Different  | 1/2 – 3/5 | 70            | 140            |

In the full run, each task starts with 10 practice trials, followed by 2 blocks of 140 trials. Odd participant IDs start with numerical matching, and even IDs start with physical matching. Each data row records the assigned sequence in `task_order`.

## Stimuli

- Experimental trials use proper fractions with numerators 1–17 and denominators 2–18, excluding 10. Practice uses denominators 10, 19, 20, and 40.
- In a full run, each task samples its Identical and Equivalent pairs without replacement from 144 and 96 candidates, respectively. Different pairs are sampled without matching numerical distances across tasks.

## Setup

```
python -m pip install -r requirements.txt
python fraction.py
```

The default pilot run gives each task two practice trials and two blocks of 16 experimental trials. For analysis, select rows with `run_mode` equal to `pilot` and `phase` equal to `experimental` (64 rows per complete session). Set `RUN_MODE` in `config.py` to `"full"` for the full experiment or `"toy"` for four hand-picked experimental trials per task in development mode.

## Files

- `fraction.py` – experiment script
- `config.py` – constants (name, response keys, ...)
- `docs/assignment.txt` – course assignment brief
- `docs/gabriel-2013-fractions-same-different.pdf` – the original article
