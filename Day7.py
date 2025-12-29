import numpy as np
with open('input-day7.txt', 'r') as file:
    lines=file.readlines()
tachyongrid=[]
for row in range(len(lines)):
    string=lines[row].rstrip('\n')
    tachyongrid.append([None] * len(string))
    for col in range(len(string)):
        tachyongrid[row][col]=string[col]

height=len(tachyongrid)
width=len(tachyongrid[0])
oldgrid=tachyongrid
staticgrid=tachyongrid
newgrid = [[None]*width for _ in range(height)] 
firstloop=0
for row in range(height-1):
        for col in range(width):
            if oldgrid[row][col]=='S':
                oldgrid[row+1][col]='|'
numofsplits=0
while newgrid!=oldgrid:
    if firstloop==0:
        newgrid=oldgrid
        firstloop=1
    oldcounter=0
    newcounter=0
    for row in range(height-1):
        for col in range(width):
            if oldgrid[row][col]=='|':
                if oldgrid[row+1][col]=='.':
                    newgrid[row+1][col]='|'
                if oldgrid[row+1][col]=='^':
                    newgrid[row+1][col-1]='|'
                    newgrid[row+1][col+1]='|'
                    numofsplits=numofsplits+1
    oldgrid=newgrid         
            
print(numofsplits)
with open('input-day7.txt', 'r') as file:
    lines = file.readlines()

staticgrid = []
for row in range(len(lines)):
    string = lines[row].rstrip('\n')
    staticgrid.append([ch for ch in string])

height = len(staticgrid)
width = len(staticgrid[0])

timelinecountgrid=[[0]*width for _ in range(height)] 

for row in range(height - 1):  
    for col in range(width):
        if staticgrid[row][col] == 'S':
            timelinecountgrid[row + 1][col] = 1
            break
    else:
        continue
    break
for row in range(height - 1):  
    for col in range(width):
        k = timelinecountgrid[row][col] 
        if k == 0:
            continue  
        cell_below = staticgrid[row + 1][col]
        if cell_below == '.':
            timelinecountgrid[row + 1][col] += k
        elif cell_below == '^':
            if col - 1 >= 0:
                timelinecountgrid[row + 1][col - 1] += k
            if col + 1 < width:
                timelinecountgrid[row + 1][col + 1] += k
total_timelines = sum(timelinecountgrid[- 1])
print(total_timelines)