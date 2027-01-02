"""Use forced zero products, exact support, and the same seven Hessian blocks."""
from collections import Counter
from functools import lru_cache
import json

from flint import fmpz_mat
from five import HERE, block, blob, initial, narrow, reuse


@lru_cache(50000)
def products(t, indices):
    if not indices:
        return ()
    H = block(t)[0]
    M = fmpz_mat([H[i][2] for i in indices]).transpose()
    R, d, r = M.rref()
    assert d
    result = []
    for i in range(r):
        nz = []
        for j in range(R.ncols()):
            if R[i, j]:
                nz.append(j)
                if len(nz) > 1:
                    break
        if len(nz) == 1:
            result.append(H[indices[nz[0]]][:2])
    return tuple(result)


def reduce_support(S):
    active = initial(S)
    zero, steps = set(), []
    while True:
        for t in range(7):
            H = block(t)[0]
            indices = tuple(j for j, (a, b, _) in enumerate(H)
                            if a in active and b in active and (a, b) not in zero)
            for a, b in products(t, indices):
                zero.update([(a, b), (b, a)])
        kill = []
        for a in sorted(active):
            if (a, a) in zero:
                kill.append((a, a[0]))
                continue
            for t in S:
                if t == a[0] or (t + a[0]) % 2:
                    continue
                if all((a, b) in zero for b in active if b[0] == t):
                    kill.append((a, t))
                    break
        if not kill:
            return None
        steps.append(kill)
        active.difference_update(a for a, _ in kill)
        missing = sorted(set(S) - {t for t, _ in active})
        if missing:
            return dict(support=S, missing=missing, removed_by_round=steps)


def six(S):
    assert S == [0, 2, 4, 8, 9, 11]
    active, rounds = narrow(S)
    assert reuse.sums(S)[10] == [(2, 8)]
    terms = [(a, b, col) for a, b, col in block(5)[0] if a in active and b in active]
    assert {(a, b) for a, b, _ in terms} == {
        (a, b) for a in active if a[0] == 2 for b in active if b[0] == 8}
    M = fmpz_mat([col for a, b, col in terms])
    assert M.nrows() == M.rank() == 9
    return dict(support=S, removed_by_square=rounds, surviving=sorted(active),
                pair=[2, 8], output=13, products=M.nrows(), rank=M.rank())


def run():
    old = json.loads((HERE / "sweep.json").read_text(encoding="utf-8"))
    assert old["blob"] == blob and len(old["remaining"]) == 432
    assert [S for S in old["remaining"] if len(S) <= 6] == [[0, 2, 4, 8, 9, 11]]
    details = six(old["remaining"][0])
    excluded, remaining = [], []
    for S in old["remaining"]:
        check = reduce_support(S)
        if check:
            excluded.append(check)
        else:
            remaining.append(S)
    return dict(blob=blob, six=details, excluded=excluded,
                counts=dict(sorted(Counter(map(len, remaining)).items())),
                remaining=remaining)


if __name__ == "__main__":
    print(json.dumps(run(), separators=(",", ":")))