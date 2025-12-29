data_roots= []
data_paths = []
for row in rows:
    root, path = parse_server_rack(''.join(row))
    data_roots.append(root)  
    data_paths.append(path) 
    if root == "you":
        start_idx = len(data_roots)-1
print("Start index:", start_idx )
print("Test:", data_roots[start_idx], data_paths[start_idx])