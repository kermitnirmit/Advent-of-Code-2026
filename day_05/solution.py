
import itertools
import sys
from collections import Counter, deque
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
import utils


line = open("input.txt").read().strip()
parts = [token[1:-1] for token in line.split()]
possible = 0

def apply(value, button):
    if button == "bksp":
        return value // 10
    if button == "oct":
        return int(format(value, "o"))
    if button.startswith("*"):
        return value * int(button[1:])
    if button.startswith("/"):
        return value // int(button[1:])
    if "->" in button:
        old, new = button.split("->")
        return int(str(value).replace(old, new))
    if value == 0:
        return int(button)
    return int(str(value) + button)

def apply_capped(val, button):
    nxt = apply(val, button)
    if nxt > 9999:
        return val
    return nxt

def press(buttons):
    v = 0
    for b in buttons:
        v = apply(v, b)
    return v

seen = set()
for L in range(1, 4):
    perms = itertools.product(parts, repeat=L)
    for p in perms:
        seen.add(press(p))
print(sum(seen))


seen = {0}

q = deque([0])

while q:
    v = q.popleft()
    for b in parts:
        nxt = apply_capped(v, b)
        if nxt in seen:
            continue
        seen.add(nxt)
        q.append(nxt)
print(sum(seen))








