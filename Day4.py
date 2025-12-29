import numpy as np
with open('input-day4.txt', 'r') as file:
    line=file.readlines()

x=[]
forkliftgrid=[]
for y in range(len(line)):
    x.append(line[y])
print(len(x))
internalcounter=0
totalcounter=0
for row in range(0,len(x)):
    string=x[row].strip()
    forkliftgrid.append([None] * len(string))
    for col in range(0,len(string)):
        forkliftgrid[row][col]=string[col]

for row in range(0, len(forkliftgrid)):
    for col in range(0, len(forkliftgrid)):
        internalcounter=0
        if forkliftgrid[row][col] != '@':
            continue
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                if dr == 0 and dc == 0:
                    continue  

                nr = row + dr
                nc = col + dc
                
                if 0 <= nr < 135 and 0 <= nc < 135:
                    neighbor_value = forkliftgrid[nr][nc]
                    if neighbor_value == '@':
                        internalcounter = internalcounter + 1
        if internalcounter < 4:
            totalcounter = totalcounter + 1


print(totalcounter)

rows = len(forkliftgrid)
cols = len(forkliftgrid[0])

total_removed = 0  

while True:
    removed_this_round = 0   

    for row in range(rows):
        for col in range(cols):
            if forkliftgrid[row][col] != '@':
                continue

            internalcounter = 0
            for dr in (-1, 0, 1):
                for dc in (-1, 0, 1):
                    if dr == 0 and dc == 0:
                        continue
                    nr = row + dr
                    nc = col + dc
                    if 0 <= nr < rows and 0 <= nc < cols:
                        if forkliftgrid[nr][nc] == '@':
                            internalcounter += 1

            if internalcounter < 4:
                forkliftgrid[row][col] = '.'
                removed_this_round += 1
                total_removed += 1      
    if removed_this_round == 0:
        break  

print("Total removed:", total_removed)
