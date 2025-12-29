import math

with open('input-day9.txt', 'r') as file:
    numbergrid=file.readlines()

rows = [tuple(map(int, s.strip().split(","))) for s in numbergrid]

print(len(rows))
pair_distances = []
heap = []
K=1000
max_d = -math.inf
min_pair = None
n = len(rows)
for i in range(n):
    xi, yi = rows[i]
    for j in range(i + 1, n):   # <-- i+1 is the key: no repeats, no (i,i)
        xj, yj= rows[j]

        d = abs(xi - xj) * abs(yi - yj)

        pair_distances.append((d, i, j))

        if d > max_d:
            max_d = d
            min_pair = (i, j)

print("closest pair indices:", min_pair, "distance:", max_d)
big=rows[min_pair[0]]
small=rows[min_pair[1]]
print(abs(big[0]-small[0]+1) * abs(big[1]-small[1]+1))

