import numpy as np
with open('input-day1.txt', 'r') as file:
    lines = file.readlines()
    array=np.arange(0,100,1)
    print(array)
newidx=50
counter=0
for line in lines:
    oldidx=newidx
    Direction=line[0]
    Distance=int(line[1:-1])
    if Direction == 'R':
        newidx=oldidx+int(Distance)
    elif Direction== 'L':
        newidx=oldidx-int(Distance)
    if array[newidx%100]==0:
        counter=counter+1


     
print(counter)

pos = 50       
counter = 0

with open('input-day1.txt', 'r') as file:
    lines = file.readlines()

for line in lines:
    line = line.strip()
    direction = line[0]
    distance = int(line[1:])

    step = 1 if direction == 'R' else -1

    for _ in range(distance):
        pos = (pos + step) % 100  
        if pos == 0:               
            counter += 1

print(counter)