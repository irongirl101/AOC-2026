from collections import Counter

file = open('input_day1.txt', 'r')
r = file.readlines() 
d = {} 
for i in r: 
    if i not in d.keys():
        key = i.strip() 
        value = r.count(i)
        d.update({key:value})
    else: 
        continue

k = Counter(d)
high = k.most_common(3) 
final = 1 
for i in high:
    final *= int(i[0])
    print(i[0]," :",i[1]," ")

print(final)

print(129*746*100)