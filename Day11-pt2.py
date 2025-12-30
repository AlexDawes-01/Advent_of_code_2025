from functools import lru_cache

with open('input-day11.txt', 'r') as file:
    numbergrid=file.readlines()
rows = [tuple(s.strip()) for s in numbergrid]

def parse_server_rack(line: str):
    root, path = line.strip().split(":") 
    paths = [str(x) for x in path.strip().split(" ")]
    return root, paths

graph = {}
def ancestors(target):
    seen, stack = {target}, [target]
    while stack:
        x = stack.pop()
        for p in rev.get(x, []):
            if p not in seen: seen.add(p); stack.append(p)
    return seen

for row in rows:
    root, dests = parse_server_rack(''.join(row))
    graph[root] = dests
print("Graph size:", len(graph))

rev = {}
for u, vs in graph.items():
    for v in vs:
        rev.setdefault(v, []).append(u)

start = "svr"
goal = "out"   
must_a = "dac"
must_b = "fft"

can_reach_goal = ancestors(goal)
can_reach_a    = ancestors(must_a)
can_reach_b    = ancestors(must_b)

print("svr can reach out?", start in can_reach_goal)
print("svr can reach dac?", start in can_reach_a)
print("svr can reach fft?", start in can_reach_b)
print("Start:", start, "\nGoal:", goal)

@lru_cache(None)
def count_paths(node, seen_a, seen_b):
    if node not in can_reach_goal: return 0
    if not seen_a and node not in can_reach_a: return 0
    if not seen_b and node not in can_reach_b: return 0

    seen_a = seen_a or (node == must_a)
    seen_b = seen_b or (node == must_b)
    if node == goal:
        return 1 if (seen_a and seen_b) else 0
    
    total = 0
    for nxt in graph.get(node, []):
        total += count_paths(nxt, seen_a, seen_b)

    return total

answer = count_paths(start, False, False)
print("Total valid paths:", answer)
