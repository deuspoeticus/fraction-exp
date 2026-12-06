# fraction task 
# purpose is to test subject in matching fractions of both numerical and physical (graphic).

#expy imports 

# intitialize the experiment

# constants later convert to config file 
# read me file for the experiment

# identical_list140 = [[1/2,1/2], [2/3, 2/3], [1/4, 1/4], [3/4, 3/4], [1/3, 1/3], [2/5, 2/5], [3/5, 3/5], [1/5, 1/5], [4/5, 4/5], [1/6, 1/6], [5/6, 5/6], [1/8, 1/8], [7/8, 7/8], [1/10, 1/10], [9/10, 9/10]]
# equal_list140 = []
# different_list140 =[]

### Code ###
##
# temp constants for the experiment
import os
import random
import expyriment as xpy
indentical_list_temp = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140]
equal_list_temp = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140]
different_list_temp = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140]

#numerical loop through the different fractions and create a list of identical, equal, and different fractions

# create randomized list of 70 identical, 70 equal, and 140 different fractions for the numerical task
numerical_task_list = random.sample(indentical_list_temp, 70) + random.sample(equal_list_temp, 70) + random.sample(different_list_temp, 140)
random.shuffle(numerical_task_list)
for pair in numerical_task_list:
    xpy.stimuli.TextScreen(size=(800, 800), heading="Fraction Pair", text=f"{pair[0]} / {pair[1]}").present()

#create randomized list of 140 identical, 70 equal, and 70 different fractions for the physical task
physical_task_list = random.sample(indentical_list_temp, 140) + random.sample(equal_list_temp, 70) + random.sample(different_list_temp, 70)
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