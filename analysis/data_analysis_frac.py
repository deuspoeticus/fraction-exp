"""data analysis for replication of fraction experiment.

Code should retrieve the data from the .xpd files in data/
and create plots of reaction time by global difference and pair type
"""

from pathlib import Path #locate the data files relative to this script
from fractions import Fraction #parse the fractions from strings like "2/19"

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# export resolution (dots per inch); 300 is print quality, matplotlib's default is 100.
# rcParams also makes the save button in the plot window use this resolution.
DPI = 300
plt.rcParams["savefig.dpi"] = DPI
plt.rcParams["savefig.bbox"] = "tight"  # crop empty margins around the figure

# seaborn computes error bars and confidence bands by random resampling (bootstrap);
# a fixed seed makes the plots come out exactly the same on every run
SEED = 2013

# folders, relative to this script so it works no matter where you run it from:
# data/ holds the files Expyriment saved, results/ gets the merged data and the plots
project = Path(__file__).resolve().parent.parent
data_dir = project / "data"
results_dir = project / "results"
figures_dir = results_dir / "figures"
figures_dir.mkdir(parents=True, exist_ok=True)

# collect every data file Expyriment saved
data_paths = sorted(data_dir.glob("fraction_*.xpd"))
if not data_paths:
    raise SystemExit(f"No fraction_*.xpd files found in {data_dir}")

df = pd.concat(
    [pd.read_csv(p, comment="#", encoding="utf-8").assign(source_file=p.name) for p in data_paths],
    ignore_index=True,
)

# keep only experimental trials of full runs
# (drops pilot/test data and the practice trials, which are not analysed)
df = df[(df["run_mode"] == "full") & (df["phase"] == "experimental")]

print(f"Loaded {len(data_paths)} files: {[p.name for p in data_paths]}")
print(df.groupby("subject_id").size().rename("trials"))

# save the merged data so it can be reused elsewhere
# (all experimental trials, correct and incorrect, so accuracy can be computed from it)
df.to_csv(results_dir / "merged_all_subjects.csv", index=False)

# turn the strings like "2/19" into fractions
df["frac_left"] = df["frac_left"].apply(Fraction)
df["frac_right"] = df["frac_right"].apply(Fraction)

# absolute difference between the two fractions 
df["global_difference"] = (df["frac_left"] - df["frac_right"]).abs().astype(float)

# reaction times are analysed for correct answers only, as in the paper
# (timeouts count as incorrect, so they are dropped here too)
rt = df[df["correct"]]
print(f"Correct trials used for reaction times: {len(rt)} of {len(df)}")

# reaction time by global difference and task
# lmplot = scatter + a linear trend line (with 95% CI band) per task
grid = sns.lmplot(data=rt,
           x="global_difference",
           y="rt_ms",
           hue="task",
           hue_order=["numerical", "physical"],
           scatter_kws={"alpha": 0.3, "s": 15},
           seed=SEED,)
grid.savefig(figures_dir / "rt_by_global_difference.png", dpi=DPI)
plt.show()

# same plot, different pairs only
# identical and equivalent pairs always have a global difference of 0, so in the
# plot above they form a stripe at x = 0 that pulls the trend lines; the paper's
# distance analysis only uses different pairs
grid = sns.lmplot(data=rt[rt["pair_type"] == "different"],
           x="global_difference",
           y="rt_ms",
           hue="task",
           hue_order=["numerical", "physical"],
           scatter_kws={"alpha": 0.3, "s": 15},
           seed=SEED,)
grid.savefig(figures_dir / "rt_by_global_difference_different_pairs.png", dpi=DPI)
plt.show()

# reaction time by pair type and task
# start a new figure so this plot is never drawn on top of the previous one
plt.figure()
sns.pointplot(data=rt,
                x="pair_type",
                y="rt_ms", hue="task",
                order=["identical", "equivalent", "different"],
                hue_order=["numerical", "physical"],
                seed=SEED,)
plt.gcf().savefig(figures_dir / "rt_by_pair_type.png", dpi=DPI)
plt.show()

# reaction time by pair type, one line per participant, one panel per task
# each point is the mean of one participant's correct trials in that condition,
# so there are no error bars; with four participants this shows every person
per_subject = rt.groupby(["task", "subject_id", "pair_type"])["rt_ms"].mean().reset_index()
per_subject["participant"] = "participant " + per_subject["subject_id"].astype(str)
participants = ["participant " + str(s) for s in sorted(per_subject["subject_id"].unique())]

grid = sns.catplot(data=per_subject,
           kind="point",
           x="pair_type",
           y="rt_ms",
           hue="participant",
           hue_order=participants,
           col="task",
           col_order=["numerical", "physical"],
           order=["identical", "equivalent", "different"],
           errorbar=None,)
grid.savefig(figures_dir / "rt_by_pair_type_per_participant.png", dpi=DPI)
plt.show()
