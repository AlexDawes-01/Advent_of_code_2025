import numpy as np
import math
import heapq
from collections import Counter

class DSU:
    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n

    def find(self, x):
        # path compression
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, a, b):
        ra = self.find(a)
        rb = self.find(b)
        if ra == rb:
            return False  # already in same group

        # union by size (attach smaller to bigger)
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra

        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        return True

with open('input-day8.txt', 'r') as file:
    numbergrid=file.readlines()

rows = [tuple(map(int, s.strip().split(","))) for s in numbergrid]
print(len(rows))
pair_distances = []  
heap = []
K=1000


n = len(rows)
for i in range(n):
    xi, yi, zi = rows[i]
    for j in range(i + 1, n):   # <-- i+1 is the key: no repeats, no (i,i)
        xj, yj, zj = rows[j]

        d = math.dist((xi, yi, zi), (xj, yj, zj))  # Euclidean distance in 3D
        if len(heap) < K:
            heapq.heappush(heap, (-d, i, j))
        else:
            if d < -heap[0][0]:
               heapq.heapreplace(heap, (-d, i, j))


closest_1000 = sorted([(-d, i, j) for d, i, j in heap], key=lambda x: x[0])


dsu = DSU(n)

for d, i, j in closest_1000:
    dsu.union(i, j)


roots = [dsu.find(i) for i in range(n)]
counts = Counter(roots)          
sizes = sorted(counts.values(), reverse=True)

print("number of circuits:", len(sizes))
print("top 10 sizes:", sizes[:10])
print("product of top 3:", sizes[0] * sizes[1] * sizes[2])

edges = []
n = len(rows)

for i in range(n):
    for j in range(i + 1, n):
        d = math.dist(rows[i], rows[j])
        edges.append((d, i, j))

edges.sort(key=lambda x: x[0])
print("total edges:", len(edges))

dsu = DSU(n)
components = n

final_edge = None  # will store (d, i, j)

for step, (d, i, j) in enumerate(edges, start=1):
    if dsu.union(i, j):          # only counts if it actually merges two components
        components -= 1
        if components == 1:
            final_edge = (d, i, j)
            print("Fully connected at step:", step)
            print("Final connection:", final_edge)
            break

d, i, j = final_edge
print("distance:", d)
print("point i:", rows[i])
print("point j:", rows[j])

root = dsu.find(i)
print("final component size:", dsu.size[root])
print("Part 2 answer", rows[i][0]*rows[j][0])