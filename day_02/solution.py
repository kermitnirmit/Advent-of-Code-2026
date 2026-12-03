import sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
import utils


f = [x for x in open("input.txt").readlines()][0].strip()

pattern = 'roygbv'

m = dict([(letter, idx) for idx, letter in enumerate(pattern)])

# print(m)
# idx = 0

# dist = 0
# print(f)

def travel(f):
    dist = 0
    idx = 0

    for letter in f:
        nd = 0
        next_idx = m[letter]
        if next_idx <= idx:
            nd = 6 + (next_idx - idx)
        else:
            nd = next_idx - idx
        dist += nd
        idx = next_idx
    return dist
print(travel(f))


def rearrange(f):
    new_f = []
    c = Counter(f)
    new_pattern = 'rvbgyo'
    for l in new_pattern:
        count = c[l]
        new_f.append(l * count)
    result = "".join(new_f)
    assert len(result) == len(f)
    return result


new_f = rearrange(f)

print(travel(new_f))





