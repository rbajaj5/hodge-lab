"""Single extra weight-zero coordinates. Keep all coordinates tangent to Y."""
import json
from zero import C, powers, project, fmpz_mat

assert __debug__
start = [i for i in range(len(C)) if min(powers(i)[3:]) >= 0]
mixed = [i for i in range(len(C)) if i not in start and max(powers(i)[3:]) == 2]
assert len(start) == 33 and len(mixed) == 6
data = []
for j in mixed:
    Q, pairs, r = project(0, [C[i] for i in start+[j]])
    assert pairs[-1] == (33,33)
    # The square is isolated iff this column adds one rank.
    rank = Q.rank()
    other = fmpz_mat([row[:-1] for row in Q.tolist()]).rank()
    assert rank == other + 1
    data.append(dict(index=j, powers=powers(j), nuisance=r, rank=rank, without=other))
print(json.dumps(data, indent=2))
