This repo is for our NUS Varsity Training pairings. It's currently configured to show the pairs who have not yet been paired together yet in training.

How to use:

1. Before use, make sure the trainings folder is up to date. Each file (formatted yy/mm/dd) represents the attendance that training and pairings. 
Note that the pairings have to follow a certain format: Each pairing must be on one line, with pairs delimited with the '&' symbol (make sure not to use 'vs' or it will not work). The names are also case sensitive so make sure to start with a capital letter. Take note of when names are used with spacing and without, or with dashes (For example, Jun Hong, Ee-Jun, Suo Jie, Jiayue)

2. Upload the current names attending the coming training into the namelist folder (just overwrite today.txt), one name on every line. This tells the program which pairs to scan for as it will only take into consideration
those in the namelist

3. Run main.py. under the output, you should be able to see the pairings that have been paired 0, 1 and 2 times respectively. A dinal segment of 'Zero-time partners per person' is a summary of each individual,
and who they have not paired with yet. Every training before writing the TI, use this as a guide to pair. (Note that we should be focusing Junior-Senior pairings first, as this bot does not take it into account)

4. If you want to check for ghost pairing history, similarly update the ghost folder and change line 90 in main.py to "ghost" instead of trainings. However as we have since retired the buddy pairing system for ghost, you can
opt to use this section for scrims pairings (but will need to update the scrims history again)