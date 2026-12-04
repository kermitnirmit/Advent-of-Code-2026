
import itertools
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
import utils


f = [x.strip() for x in open("input.txt").readlines()]
letters = "roygbv"
def valid(line, L):
    for r in range(min(L, len(line) - L)):
        seen = None
        for ch in line[r::L]:
            if ch == "?":
                continue
            if seen is None:
                seen = ch
                continue
            if seen != ch:
                return False
    return True


def evaluate(line):
    for L in range(1, len(line) + 1):
        if valid(line, L):
            return L

c = 0
for line in f:
    i = evaluate(line)
    c += i
print(c)


# p2

mega = "".join(f)

for i in range(1, len(mega)):
    if valid(mega, i):
        print(i)
        break


