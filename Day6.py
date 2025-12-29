import numpy as np
with open('input-day6.txt', 'r') as file:
    lines=file.readlines()

mathgrid=[]

for row in range(len(lines)):
    string=lines[row].rstrip('\n')
    mathgrid.append([None] * len(string))
    for col in range(len(string)):
        mathgrid[row][col]=string[col]
col_index=0
firstrow=mathgrid[0][:]
height=len(mathgrid)
width=len(mathgrid[0])
emptycols=[]
for c in range(width):
    colchars = [mathgrid[r][c] for r in range(height)]
    if all(ch==' 'for ch in colchars):
        emptycols.append(c)
boundaries = [0] + emptycols + [width]
segments = []
for i in range(len(boundaries) - 1):
    start = boundaries[i]
    end   = boundaries[i + 1]

    if end - start > 1:         
        segments.append((start, end))
allprobs=[]
for start, end in segments:
    nums=[]
    for row in range(height):
        slice_text = ''.join(mathgrid[row][c] for c in range(start, end))
        nums.append(slice_text)
    op = ''.join(mathgrid[height - 1][c] for c in range(start, end)).strip()
    allprobs.append(nums)
total=0
for problem in allprobs:
    solution=0
    op_raw = problem[-1]
    op = op_raw.strip()
    if op == '+':
        for idx in range(len(problem)-1):
            solution=solution+int(problem[idx])
    if op == '*':
        solution=1
        for idx in range(len(problem)-1):
            solution=solution*int(problem[idx])
    total=total+solution
print(total)

total=0
allprobs=[]
for start, end in segments:
    nums=[]
    for c in range(start,end):
        col_digits = ''.join(mathgrid[r][c] for r in range(height - 1))
        col_digits = col_digits.strip()
        if col_digits != '':
            nums.append(int(col_digits))
    op = ''.join(mathgrid[height - 1][c] for c in range(start, end)).strip()
    allprobs.append((nums,op))
print(allprobs)
for problem,op in allprobs:
    op_raw=op.strip()
    solution=0
    if op == '+':
        for idx in range(len(problem)):
            solution=solution+int(problem[idx])
    if op == '*':
        solution=1
        for idx in range(len(problem)):
            solution=solution*int(problem[idx])
    total=total+solution
print(total)