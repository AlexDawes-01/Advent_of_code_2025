with open('input-day12.txt', 'r') as file:
    numbergrid = file.readlines()
rows = [str(s.strip()) for s in numbergrid]

def parse_shapes(lines):
    shapes, i = [], 0
    while i < 30 and ':' in lines[i]:
        i += 1
        grid = [lines[i+j] for j in range(0, 3)]
        shapes.append(grid)
        i += 4
    return shapes, i

def parse_region(line):
    size, counts = line.split(':')
    w, h = map(int, size.split('x'))
    nums = list(map(int, counts.split()))
    return w, h, nums

shapes, start_line = parse_shapes(rows)

problems = []
for line in rows[start_line:]:
    if line:
        problems.append(parse_region(line))
print(len(problems), "problems parsed.")

def rotate(shape):
    return [''.join(shape[2-j][i] for j in range(3)) for i in range(3)]

def flip(shape):
    return [row[::-1] for row in shape]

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

def make_grid(w, h):
    return [['.' for _ in range(w)] for _ in range(h)]

def can_place(grid, shape, x, y):
    H, W = len(grid), len(grid[0])
    for dy in range(3):
        for dx in range(3):
            if shape[dy][dx] == '#':
                nx, ny = x + dx, y + dy
                if ny < 0 or nx < 0 or ny >= H or nx >= W:
                    return False
                if grid[ny][nx] != '.':
                    return False
    return True

def place(grid, shape, x, y, mark='#'):
    for dy in range(3):
        for dx in range(3):
            if shape[dy][dx] == '#':
                grid[y+dy][x+dx] = mark

def unplace(grid, shape, x, y):
    for dy in range(3):
        for dx in range(3):
            if shape[dy][dx] == '#':
                grid[y+dy][x+dx] = '.'

def shape_cells(shape):
    return [(dx, dy) for dy in range(3) for dx in range(3) if shape[dy][dx] == '#']

# Precompute: for each shape -> list of variants -> (orientation_grid, list_of_#cells)
shape_orients = [[(o, shape_cells(o)) for o in all_orientations(s)] for s in shapes]

# Area pruning (weak but cheap): total # cells must fit in region
shape_area = [len(shape_cells(s)) for s in shapes]
def total_area(counts):
    return sum(c * shape_area[i] for i, c in enumerate(counts))

def build_pieces(counts):
    pieces = []
    for idx, c in enumerate(counts):
        pieces += [shape_orients[idx]] * c
    return pieces

def empties(grid):
    for y, row in enumerate(grid):
        for x, v in enumerate(row):
            if v == '.':
                yield x, y

def count_placements(grid, x, y, pieces):
    n = 0
    for variants in pieces:
        for orient, cells in variants:
            for dx, dy in cells:
                px, py = x - dx, y - dy
                if can_place(grid, orient, px, py):
                    n += 1
    return n

def best_empty(grid, pieces):
    best = None
    best_n = 10**9
    for x, y in empties(grid):
        n = count_placements(grid, x, y, pieces)
        if n == 0:
            return (x, y, 0)          # immediate dead end
        if n < best_n:
            best, best_n = (x, y), n
    return (*best, best_n) if best else (None, None, 0)

def solve(grid, pieces):
    x, y, n = best_empty(grid, pieces)
    if x is None:      # no empties left
        return True
    if n == 0:         # found an empty cell with zero possible placements
        return False

    for i in range(len(pieces)):
        variants = pieces[i]
        for orient, cells in variants:
            for dx, dy in cells:
                px, py = x - dx, y - dy
                if can_place(grid, orient, px, py):
                    place(grid, orient, px, py, '#')
                    piece = pieces.pop(i)
                    if solve(grid, pieces):
                        return True
                    pieces.insert(i, piece)
                    unplace(grid, orient, px, py)
    return False

def solve_problem(w, h, counts):
    if total_area(counts) > w * h:
        return False
    grid = make_grid(w, h)
    pieces = build_pieces(counts)
    pieces.sort(key=lambda p: -len(p))  # heuristic: more-variant shapes first
    return solve(grid, pieces)

ok = 0
for w, h, counts in problems:
    if solve_problem(w, h, counts):
        ok += 1
    print("problem done")
print("solvable:", ok)






