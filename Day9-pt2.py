import heapq
from collections import deque
import numpy as np


with open('input-day9.txt', 'r') as file:
    numbergrid=file.readlines()

rows = [tuple(map(int, s.strip().split(","))) for s in numbergrid]
print(len(rows))
n = len(rows)
heap = []
K=100000
for i in range(n):
    xi, yi = rows[i]
    for j in range(i + 1, n):   # <-- i+1 is the key: no repeats, no (i,i)
        xj, yj = rows[j]

        d = (abs(xi - xj)+1) * (abs(yi - yj)+1)
        
        if len(heap) < K:
            heapq.heappush(heap, (d, i, j))
        else:
            if d > heap[0][0]:
               heapq.heapreplace(heap, (d, i, j))

Largest_10000 = sorted([(d, i, j) for d, i, j in heap], key=lambda x: x[0], reverse=True)
max_d, i, j = Largest_10000[0]
print("farthest pair indices:", (i, j), "distance:", max_d)

def build_axes(points):
    xs = set()
    ys = set()
    for x, y in points:
        xs.update([x-1, x, x+1])
        ys.update([y-1, y, y+1])
    xs = sorted(xs)
    ys = sorted(ys)
    x_to_i = {x:i for i,x in enumerate(xs)}
    y_to_i = {y:i for i,y in enumerate(ys)}
    return xs, ys, x_to_i, y_to_i

xs, ys, x_to_i, y_to_i = build_axes(rows)
print("Grid size:", len(xs), "x", len(ys))

H = len(ys)
W = len(xs)
blocked = np.zeros((H, W), dtype=bool)

# mark all red points as blocked
for x, y in rows:
    blocked[y_to_i[y], x_to_i[x]] = True

# draw the green segments between consecutive red points
for (x1,y1), (x2,y2) in zip(rows, rows[1:]+rows[:1]):
    i1, j1 = y_to_i[y1], x_to_i[x1]
    i2, j2 = y_to_i[y2], x_to_i[x2]

    if x1 == x2:  # vertical segment
        lo, hi = sorted([i1, i2])
        blocked[lo:hi+1, j1] = True
    else:         # horizontal segment
        lo, hi = sorted([j1, j2])
        blocked[i1, lo:hi+1] = True
print("Total blocked cells:", np.sum(blocked))

outside = np.zeros((H, W), dtype=bool)
q = deque()

# seed queue with all border cells that aren't blocked
for x in range(W):
    if not blocked[0, x]:
        outside[0, x] = True
        q.append((0, x))
    if not blocked[H-1, x]:
        outside[H-1, x] = True
        q.append((H-1, x))

for y in range(H):
    if not blocked[y, 0]:
        outside[y, 0] = True
        q.append((y, 0))
    if not blocked[y, W-1]:
        outside[y, W-1] = True
        q.append((y, W-1))

# BFS
dirs = [(1,0), (-1,0), (0,1), (0,-1)]
while q:
    y, x = q.popleft()
    for dy, dx in dirs:
        ny, nx = y + dy, x + dx
        if 0 <= ny < H and 0 <= nx < W:
            if (not blocked[ny, nx]) and (not outside[ny, nx]):
                outside[ny, nx] = True
                q.append((ny, nx))

inside = (~outside) & (~blocked)
allowed = blocked | inside
print("Total allowed cells (blocked + inside):", np.sum(allowed))

A = allowed.astype(np.int32)
P = A.cumsum(axis=0).cumsum(axis=1)

def rect_sum(P, y1, x1, y2, x2):
    # inclusive indices
    res = P[y2, x2]
    if y1 > 0: res -= P[y1-1, x2]
    if x1 > 0: res -= P[y2, x1-1]
    if y1 > 0 and x1 > 0: res += P[y1-1, x1-1]
    return res

red_set = set(rows)

def is_valid_rect(i, j):
    x1, y1 = rows[i]
    x2, y2 = rows[j]

    # corners must be red (they are, since from list)
    # axis-aligned rectangle corners
    x_lo, x_hi = sorted((x1, x2))
    y_lo, y_hi = sorted((y1, y2))

    # map to compressed indices
    xi1, xi2 = x_to_i[x_lo], x_to_i[x_hi]
    yi1, yi2 = y_to_i[y_lo], y_to_i[y_hi]

    # check the rectangle area in compressed grid is fully allowed
    total_cells = (yi2 - yi1 + 1) * (xi2 - xi1 + 1)
    ok_cells = rect_sum(P, yi1, xi1, yi2, xi2)
    return ok_cells == total_cells

for area, i, j in Largest_10000:
    if is_valid_rect(i, j):
        print("BEST:", area, rows[i], rows[j])
        break
