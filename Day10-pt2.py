import re
import numpy as np
from scipy.optimize import milp, Bounds, LinearConstraint


with open('input-day10.txt', 'r') as file:
    numbergrid=file.readlines()
rows = [tuple(s.strip()) for s in numbergrid]
print(len(rows))

def parse_machine(line: str):
    m = re.search(r'\{([^}]*)\}', line)
    if not m:
        raise ValueError(f"Missing indicator pattern in line: {line}")
    joltages = m.group(1)
    req = [int(x) for x in joltages.split(',') if x.strip() != ""]
    if not req:
        raise ValueError(f"Empty joltage requirements in line: {line}")


    button_texts = re.findall(r'\(([^)]*)\)', line)
    buttons = []
    for bt in button_texts:
        nums = [int(x) for x in bt.split(',') if x.strip() != ""]
        buttons.append(nums)

    return req, buttons

def min_presses_machine(req: list[int], buttons: list[list[int]]) -> int:
    n, m = len(req), len(buttons)
    A = np.zeros((n, m), dtype=int)

    for i, btn in enumerate(buttons):
        for j in btn:
            A[j, i] = 1

    c = np.ones(m)
    integrality = np.ones(m, dtype=int)
    constraints = LinearConstraint(A, req, req)  # A @ x == req
    bounds = Bounds(0, np.inf)                   # x >= 0

    res = milp(c=c, integrality=integrality, bounds=bounds, constraints=constraints)
    if not res.success:
        raise RuntimeError(f"MILP failed: status={res.status}, message={res.message}")

    return int(round(res.fun))

joltages_list= []
buttons_list = []
for row in rows:
    joltages, buttons = parse_machine(''.join(row))
    joltages_list.append(joltages)
    buttons_list.append(buttons)
total = 0
per_machine = []
for reqs, buttons in zip(joltages_list, buttons_list):
    p = min_presses_machine(reqs, buttons)
    per_machine.append(p)
    total += p
print("Total minimum presses:", total)

