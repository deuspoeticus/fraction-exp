# Fraction Matching Experiment

An [Expyriment](https://www.expyriment.org/) implementation of
Gabriel, Szucs & Content (2013), *The mental representations of fractions: adults' same–different judgments*, Frontiers in Psychology.

## Task

Two fractions appear side by side. Participants press the **left arrow** for "same" or the **right arrow** for "different".

- **Physical matching:** "same" only if both fractions have identical numerator and denominator (1/2 – 1/2).
- **Numerical matching:** "same" if both fractions have the same value (1/2 – 1/2 and 1/2 – 2/4).

| Pair type  | Example   | Physical task | Numerical task |
|------------|-----------|---------------|----------------|
| Identical  | 1/2 – 1/2 | 140           | 70             |
| Equivalent | 1/2 – 2/4 | 70            | 70             |
| Different  | 1/2 – 3/5 | 70            | 140            |

Each task starts with 10 practice trials, followed by 2 blocks of 140 trials. Odd participant IDs start with numerical matching, and even IDs start with physical matching. Each data row records the assigned sequence in `task_order`.

## Stimuli

- Proper fractions only (value < 1).
- Numerators 1–17, denominators 2–18, no denominator 10.

## Setup

```
python -m pip install -r requirements.txt
python fraction.py
```

The default toy run enables Expyriment development mode and uses four experimental trials per task. Set `TOY_MODE = False` in `config.py` to run the full experiment in normal mode. Both modes include ten practice trials per task.

## Files

- `fraction.py` – experiment script
- `config.py` – constants (name, response keys, ...)
