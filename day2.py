base_string = ['r','o','y','g','b','v']
file = open('input_day2.txt','r')
line = file.readline().strip()

def distance_of_line():
    curr = base_string[0] 
    distance= 0 
    for point in line: 
        point_index = base_string.index(point)
        curr_index = base_string.index(curr)
        if point_index-curr_index>0: 
            distance+=point_index-curr_index
        else:
            distance+=(6+(point_index-curr_index))
        curr = point
    return distance

def collect_all_letters(x): 
    string = ''
    for i in line: 
        if i == x: 
            string+=i 
    return string

final_string=''
for i in range(len(base_string)-1,-1,-1): 
    print(base_string[i])
    final_string += collect_all_letters(base_string[i])

dist = 0 
for i in range(len(final_string)): 
    if i+1 < len(final_string) and final_string[i] == final_string[i+1]: 
        dist+=6 
    else: 
        dist+=5
print(dist)


