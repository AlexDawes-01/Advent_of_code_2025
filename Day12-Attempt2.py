import time
import sys
sys.setrecursionlimit(20000)

with open('input-day12.txt', 'r') as file:
    rows = [s.strip() for s in file.readlines()]

def parse_shapes(lines):
    shapes, i = [], 0
    while i < len(lines) and lines[i].endswith(':'):
        i += 1
        grid = [lines[i+j] for j in range(3)]
        shapes.append(grid)
        i += 4
    return shapes, i

def parse_region(line):
    dims, counts = line.split(':')
    w, h = map(int, dims.split('x'))
    nums = list(map(int, counts.split()))
    return w, h, nums

shapes, start_line = parse_shapes(rows)
problems = [parse_region(line) for line in rows[start_line:] if line]

def rotate(shape):
    return [''.join(shape[2-j][i] for j in range(3)) for i in range(3)]

def flip(shape):
    return [row[::-1] for row in shape]

# Generate all unique orientations (rotations and flips) of a shape
def all_orientations(shape):
    seen, result = set(), []
    for base in (shape, flip(shape)):
        cur = base
        for _ in range(4):
            key = tuple(cur)
            if key not in seen:
                seen.add(key)
                result.append(cur)
            cur = rotate(cur)
    return result

# Convert orientation to trimmed bitmask representation
def orient_to_trimmed_bits(orient):
    cells = [(x, y) for y in range(3) for x in range(3) if orient[y][x] == '#']
    if not cells:
        return None

    minx = min(x for x, _ in cells); maxx = max(x for x, _ in cells)
    miny = min(y for _, y in cells); maxy = max(y for _, y in cells)
    h = maxy - miny + 1
    w = maxx - minx + 1

    rows_bits = []
    for y in range(miny, maxy + 1):
        r = 0
        for x in range(minx, maxx + 1):
            r = (r << 1) | (1 if orient[y][x] == '#' else 0)
        rows_bits.append(r)
    return h, w, rows_bits

# Preprocess shapes into variations
variations = []
shape_area = []
for s in shapes:
    vars_set = {}
    vars_list = []
    for o in all_orientations(s):
        tb = orient_to_trimmed_bits(o)
        h, w, rows_bits = tb
        sig = (h, w, tuple(rows_bits))
        if sig not in vars_set:
            vars_set[sig] = True
            vars_list.append((h, w, rows_bits))
    variations.append(vars_list)
    area = sum(bin(r).count("1") for r in vars_list[0][2])
    shape_area.append(area)

# Recursive backtracking solver
def solve_recursive(grid, items, idx, W, H, min_item_area):
    if idx == len(items):
        return True
    remaining_area = sum(shape_area[sid] for sid in items[idx:])
    used = sum(row.bit_count() for row in grid)
    free = W * H - used
    if remaining_area > free:
        return False

    sid = items[idx]
    start_r, start_c = 0, 0
    if idx > 0 and items[idx - 1] == sid:
        start_r, start_c = items_pos[idx - 1]

    for h_var, w_var, rows_bits in variations[sid]:
        for r in range(start_r, H - h_var + 1):
            c_begin = start_c if r == start_r else 0
            for c in range(c_begin, W - w_var + 1):
                shift = W - c - w_var
                fits = True
                for i in range(h_var):
                    if grid[r + i] & (rows_bits[i] << shift):
                        fits = False
                        break
                if not fits:
                    continue
                for i in range(h_var):
                    grid[r + i] |= (rows_bits[i] << shift)

                items_pos[idx] = (r, c)
                if solve_recursive(grid, items, idx + 1, W, H, min_item_area):
                    return True
                for i in range(h_var):
                    grid[r + i] ^= (rows_bits[i] << shift)
    return False

def solve_problem(W, H, counts):
    items = []
    for sid, c in enumerate(counts):
        items += [sid] * c
    if not items:
        return True
    total = sum(shape_area[sid] for sid in items)
    if total > W * H:
        return False

    items.sort(key=lambda sid: (-shape_area[sid], sid))

    grid = [0] * H
    global items_pos
    items_pos = [(0, 0)] * len(items) 

    min_item_area = min(shape_area[sid] for sid in items)
    return solve_recursive(grid, items, 0, W, H, min_item_area)

ok = 0
for W, H, counts in problems:
    if solve_problem(W, H, counts):
        print("solvable:", (W, H, counts)," Problem Number :", problems.index((W, H, counts))+1," Solution Number:", ok+1)
        ok += 1
        #time.sleep(0.01)  
print("solvable:", ok)