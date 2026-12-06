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

#loop through the different fractions and create a list of identical, equal, and different fractions

#physical task loop 140 indentical, 70 equal, 70 different

# numerical task loop 70 indentical, 70 equal, 140 different

#represent fraction on screen as a comparison

# fixation cross
fixation_cross = xpy.stimuli.TextScreen(size=(800, 800), heading="+", text="")

#welcome screen and instructions numerical representation of fractions
welxome_screen_numerical = xpy.stimuli.TextScreen(size=(800, 800), heading="Welcome to the experiment",
     text="In this experiment, you will be presented with a series of fractions. "
     "Your task is to determine whether the fractions are identical, equal, or different. "
     "Press the left button if you saw identical or equal fractions, "
     "or the right button if you saw different fractions. "
     "Please respond as quickly and accurately as possible. "
     "Press any key to begin the experiment.")

# welcome screen and instructions for physical representation of fractions 
welxome_screen_physical = xpy.stimuli.TextScreen(size=(800, 800), heading="Welcome to the experiment",
     text="In this experiment, you will be presented with a series of fractions represented as physical objects. "
     "Your task is to determine whether the fractions are identical, equal, or different. "
     "Press the left button if you saw identical fractions, "
     "or the right button if you saw equal or different fractions. "
     "Please respond as quickly and accurately as possible. "
     "Press any key to begin the experiment.")
#randomlize the order of the fractions to be presented 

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