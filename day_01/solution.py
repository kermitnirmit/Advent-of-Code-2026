import sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
import utils


f = [int(x.strip()) for x in open("input.txt").readlines()]

q = sorted([(k,v) for k,v in Counter(f).items()], key=lambda x: x[1], reverse=True)

p = 1
for w in q[:3]:
    p *= w[0]
print(p)
p = 1
for w in q[-3:]:
    p *= w[0]
print(p)
