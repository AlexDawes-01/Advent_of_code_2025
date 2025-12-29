import re

with open('input-day10.txt', 'r') as file:
    numbergrid=file.readlines()
rows = [tuple(s.strip()) for s in numbergrid]
print(len(rows))

def parse_machine(line: str):
    m = re.search(r'\[([.#]+)\]', line)
    if not m:
        raise ValueError(f"Missing indicator pattern in line: {line}")
    pattern = m.group(1)

    button_texts = re.findall(r'\(([^)]*)\)', line)
    buttons = []
    for bt in button_texts:
        nums = [int(x) for x in bt.split(',') if x.strip() != ""]
        buttons.append(nums)

    return pattern, buttons

patterns= []
buttons_list = []
for row in rows:
    pattern, buttons = parse_machine(''.join(row))
    patterns.append(pattern)
    buttons_list.append(buttons)

def pattern_to_mask(pattern: str) -> int:
    mask = 0
    for i, ch in enumerate(pattern):
        if ch == '#':
            mask |= (1 << i)
    return mask

def button_list_to_mask(btn: list[int]) -> int:
    mask = 0
    for i in btn:
        mask |= (1 << i)
    return mask

def min_presses_bruteforce(pattern: str, buttons: list[list[int]]) -> int:
    target = pattern_to_mask(pattern)
    button_masks = [button_list_to_mask(b) for b in buttons]
    m = len(button_masks)
    best = None

    for s in range(1 << m):
        state = 0
        presses = 0
        x = s
        i = 0
        while x:
            if x & 1:
                state ^= button_masks[i]
                presses += 1
                if best is not None and presses >= best:
                    break
            x >>= 1
            i += 1
        else:
            if state == target:
                if best is None or presses < best:
                    best = presses
                    if best == 0:
                        return 0 
    return best

total_presses = 0
per_machine = []

for i in range(len(rows)):
    presses = min_presses_bruteforce(patterns[i], buttons_list[i])
    per_machine.append(presses)
    total_presses +=presses

print("Total minimum presses:", total_presses)
