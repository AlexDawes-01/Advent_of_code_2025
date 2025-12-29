import numpy as np
with open('input-day2.txt', 'r') as file:
    line=file.readline()
print (line)
res=line.split(",")
pos=0;
starts=[]
ends=[]
counter=0
for res2 in res:
    values=res2.split("-")
    starts.append((values[0]))
    ends.append((values[1]))
    pos=pos+1
print(starts)
print(ends)
print(len(starts))
print(len(ends))

for x in range(0,len(starts)):
    for num in range(int(starts[x]),int(ends[x])):
        string=str(num)
        b=len(string)
        mid=b//2
        left=string[:mid]
        right=string[mid:]
        if left == right:
           counter=counter+int(string)
                    
print(counter)
counter=0
for x in range(0,len(starts)):
    for num in range(int(starts[x]),int(ends[x])):
        string=str(num)
        k=len(string)
        for n in range(2,k+1):
            if k % n ==0:
                blocklen=k//n
                block=string[0:blocklen]
                if string==block*n:
                    counter=counter +int(string)
                    break
print(counter)