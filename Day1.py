# imports
import numpy as np
import math

# read data from inputX.txt
with open('C:/Users/bendta/OneDrive - University of Birmingham/Documents/AOC/input1.txt', 'rb') as fp:
    lines = fp.readlines()
    lines = [l.strip() for l in lines]
    ids = [int(l) for l in lines]
    fp.close()

######
# Part 1
######

# determine unique IDs
unique_ids = np.unique(ids)
unique_ids = np.vstack((unique_ids, np.zeros((np.size(unique_ids)))))
# determine how often each unique id occurs
for u, u_id in enumerate(unique_ids[0,:]):
    occurances = np.size(np.where(ids==u_id)[0])
    unique_ids[1,u] = occurances

# sort unique IDs by occurance
sorted_occurances = np.argsort(unique_ids[1,:])
sorted_ids = unique_ids[:, sorted_occurances]
# output top three occurances with their IDs:
print(sorted_ids[:,-3:])
# multiply the top three most common IDs:
print(math.prod(sorted_ids[0,-3:]))

######
# Part 2
######

# get least common IDs:
print(sorted_ids[:, :3])
print(math.prod(sorted_ids[0,:3]))