# fraction task 
# purpose is to test subject in matching fractions of both numerical and physical (graphic).

#expy imports 
import os
import random
import expyriment as xpy
# intitialize the experiment

# constants later convert to config file 
# read me file for the experiment

identical_list = [[1/2,1/2], [2/3, 2/3], [1/4, 1/4], [3/4, 3/4], [1/3, 1/3], [2/5, 2/5], [3/5, 3/5], [1/5, 1/5], [4/5, 4/5], [1/6, 1/6], [5/6, 5/6], [1/8, 1/8], [7/8, 7/8], [1/10, 1/10], [9/10, 9/10]]
equal_list = []
different_list =[]

### Code ###
##
# temp constants for the experiment
import csv
import os
import config
import random
import expyriment as xpy

xpy.control.set_develop_mode()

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

#Creating the list of identical, equal, and different fractions for the experiment
def load_pairs(filename, condition):
    path = os.path.join(os.path.dirname(__file__), "task_lists", filename)
    with open(path, newline="", encoding="utf-8") as file:
        return [
            (row["left"], row["right"])
            for row in csv.DictReader(file)
            if row["condition"] == condition
        ]


identical_list = load_pairs("physical_task_list.csv", "identical")
equal_list = load_pairs("numerical_task_list.csv", "equivalent")
different_list = load_pairs("numerical_task_list.csv", "different")

#numerical loop through the different fractions and create a list of identical, equal, and different fractions

# create randomized list of 70 identical, 70 equal, and 140 different fractions for the numerical task
numerical_task_list = random.sample(identical_list, 70) + random.sample(equal_list, 70) + random.sample(different_list, 140)
random.shuffle(numerical_task_list)
for pair in numerical_task_list:
    xpy.stimuli.TextScreen(size=(800, 800), heading="Fraction Pair", text=f"{pair[0]} / {pair[1]}").present()

#create randomized list of 140 identical, 70 equal, and 70 different fractions for the physical task
physical_task_list = random.sample(identical_list, 140) + random.sample(equal_list, 70) + random.sample(different_list, 70)
random.shuffle(physical_task_list)
for pair in physical_task_list:
    xpy.stimuli.TextScreen(size=(800, 800), heading="Fraction Pair", text=f"{pair[0]} / {pair[1]}").present()

#physical task loop 140 indentical, 70 equal, 70 different 
# numerical task loop 70 indentical, 70 equal, 140s different
# fixation cross

fixation_cross = xpy.stimuli.TextScreen(size=(20, 20), heading="+", text="")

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