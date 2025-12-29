import numpy as np
with open('input-day3.txt', 'r') as file:
    line=file.readlines()
print(len(line))
x=[]
for l in range(0,len(line)):
    x.append(line[l])
container = 0
b=0
sum=0
k=0
for y in range(0,len(x)):
    string=x[y]
    storage=0
    container=0
    for b in range(0,len(string)):
        for c in range(b+1,len(string)):
            storage=int(string[b]+string[c])
            if storage>container:
                container=storage
    sum=sum+container
print(sum)
sum=0
total=0

for y in range(0,len(x)):
    string=x[y].strip()
    storage=0
    bin=0
    b=1
    k=0
    to_remove=len(string)-12
    while b<len(string) and k<88:
        bin=int(string[b-1])
        storage=int(string[b])
        if storage>bin:
            string=string[:b-1] + string[b:]
            k=k+1
            b = max(1, b-1)
        else:
            b=b+1
    if k < to_remove:
       string = string[:-(to_remove - k)]
    total+=int(string)
    print(string)
print(total)


