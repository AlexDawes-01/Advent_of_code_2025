def parse_input(path):
    with open(path, "r") as f:
        ranges_part, ids_part = f.read().strip().split("\n\n")
    ranges = []
    for line in ranges_part.splitlines():
        lo, hi = line.split("-")
        ranges.append((int(lo), int(hi)))
    ids = [int(line) for line in ids_part.splitlines() if line.strip()]
    return ranges, ids

def is_fresh(x, ranges):
    return any(lo <= x <= hi for lo, hi in ranges)

def count_fresh_ids(path):
    ranges, ids = parse_input(path)
    return sum(1 for x in ids if is_fresh(x, ranges))

def merge_ranges(ranges):
    ranges_sorted = sorted(ranges)
    merged = []
    for lo, hi in ranges_sorted:
        if not merged or lo > merged[-1][1] + 1:
            merged.append([lo, hi])
        else:
            merged[-1][1] = max(merged[-1][1], hi)
    return merged

def count_fresh_ids_from_ranges(path):
    ranges, _ = parse_input(path)
    merged = merge_ranges(ranges)
    return sum(hi - lo + 1 for lo, hi in merged)

if __name__ == "__main__":
    filename = "input-day5.txt"
    print(count_fresh_ids(filename))
    print(count_fresh_ids_from_ranges(filename))
