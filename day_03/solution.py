
import sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
import utils


f = [x for x in open("input.txt").readlines()]

points = set()
for i, line in enumerate(f):
    for j, letter in enumerate(line):
        if letter == "#":
            points.add((i,j))

q = list(points)

c =0
seen = set()
for i, a in enumerate(q):
    for b in q[i+1:]:
        if abs(a[0] - b[0]) == abs(a[1] - b[1]) and abs(a[0] - b[0]) > 0:
            corner2 = (a[0], b[1])
            corner3 = (b[0], a[1])
            square = tuple(sorted([a,b,corner2,corner3]))
            if square in seen:
                continue
            seen.add(square)
            if corner2 in points and corner3 in points and corner2 != a and corner3 != b and corner2 != b and corner3 != a and corner2 != corner3:
                print(a,b,corner2, corner3)
                c += 1
print(c)


seen2 = set()
c = 0
for i, a in enumerate(q):
    for b in q[i+1:]:
        i1, j1 = a
        i2, j2 = b

        di = i2 - i1
        dj = j2 - j1

        c1,c2 = ((i2 - dj, j2 + di), (i1 - dj, j1 + di))

        square = tuple(sorted([a,b,c1,c2]))
        if square in seen2:
            continue
        seen2.add(square)
        if c1 in points and c2 in points:
            print(f"{a=}, {c1=}, {c2=}, {b=}")
            c+= 1


        # corner2 = (a[0], b[1])
        # corner3 = (b[0], a[1])
        # print(f"{corner2=}, {corner3=}")
        # d1 = utils.euclidean_distance(a, corner2)
        # d2 = utils.euclidean_distance(b, corner3)
        # d3 = utils.euclidean_distance(corner2, b)
        # d4 = utils.euclidean_distance(a, corner3)
        # print(d1, d2, d3, d4)
        # if d1 == d2 == d3 == d4:
        #     square = tuple(sorted([a,b,corner2,corner3]))
        #     if square in seen2:
        #         continue
        #     seen2.add(square)
        #     if corner2 in points and corner3 in points and corner2 != a and corner3 != b and corner2 != b and corner3 != a and corner2 != corner3:
        #         print(a,b,corner2, corner3)
        #         c += 1
print(c)
# need to check that the corners are some distance away
# need to check that the other pieces are equidistant
