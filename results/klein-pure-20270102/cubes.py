"""Individual nontangent cube directions in weight zero."""
import json
from zero import C, powers, project, remove, off
from doublets import tail

assert __debug__
start = [i for i in range(len(C)) if min(powers(i)[3:]) >= 0]
cubes = [i for i in range(len(C)) if i not in start and max(powers(i)) == 3]
assert len(cubes) == 6
data = []
for j in cubes:
    ids = start + [j]
    steps = []
    for step in range(4):
        Q, pairs, rank = project(0, [C[i] for i in ids])
        # Assume coordinate j nonzero. Divide only rows divisible by it.
        T = tail(Q, [i for i, p in enumerate(pairs) if len(ids)-1 in p])
        zeros = [ids[i] for row in T.tolist() if sum(bool(x) for x in row) == 1
                 for i, v in enumerate(row) if v]
        S = tail(Q, [i for i, (a, b) in enumerate(pairs) if a == b])
        sq = [ids[i] for row in S.tolist() if sum(bool(x) for x in row) == 1
              for i, v in enumerate(row) if v]
        steps.append(dict(nuisance=rank, linear=T.rank(), linear_zero=zeros, square_zero=sq))
        zeros = sorted(set(zeros + sq))
        if not zeros or j in zeros:
            break
        ids = remove(ids, zeros)
        if not off(ids):
            break
    data.append(dict(index=j, powers=powers(j), steps=steps, remaining_x=off(ids)))
assert all(not case["remaining_x"] for case in data)
print(json.dumps(data, indent=2))
