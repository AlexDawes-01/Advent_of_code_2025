with open('input-day11.txt', 'r') as file:
    numbergrid=file.readlines()
rows = [tuple(s.strip()) for s in numbergrid]

def parse_server_rack(line: str):
    root, path = line.strip().split(":") 
    paths = [str(x) for x in path.strip().split(" ")]
    return root, paths

graph = {}
for row in rows:
    root, dests = parse_server_rack(''.join(row))
    graph[root] = dests
print("Graph size:", len(graph))
print("Sample connections:", list(graph.items())[:2])

start = "you"
goal = "out"   
print("Start:", start, "\nGoal:", goal)

def all_paths(graph, start, goal):
    found = []
    def dfs(node, path, visiting):
        if node == goal:
            found.append(path[:])
            return
        for nxt in graph.get(node, []):
            if nxt in visiting:
                continue
            visiting.add(nxt)
            path.append(nxt)
            dfs(nxt, path, visiting)
            path.pop()
            visiting.remove(nxt)
    dfs(start, [start], {start})
    return found
paths = all_paths(graph, start, goal)
for p in paths:
    print(" ".join(p))
print("Total:", len(paths))
