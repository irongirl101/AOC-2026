import numpy as np 
from scipy.signal import convolve2d # use convolution to detect squares in a numpy array 
count = 0 

file = open('input_day3.txt', 'r')
arr = np.array([
    [1 if c == '#' else 0 for c in line]
    for line in file.read().splitlines()
])

for i in range(2, arr.shape[0]+1):
    square = np.zeros([i,i])
    square[0,0] = 1 
    square[0,-1] = 1
    square[i-1,0] = 1
    square[i-1,i-1] = 1
        
    result = convolve2d(arr, square, mode='same')
    count+= np.sum(result==4)

print(count)