"""Coupled Klein. Replay via python -B -X utf8 eleven.py with python-flint."""
from collections import Counter
from functools import lru_cache
from hashlib import sha1
from itertools import combinations_with_replacement
import json
from math import gcd
from pathlib import Path
import sys

from flint import fmpz_mat, ctx

assert __debug__ and len(sys.argv) == 1
ctx.threads = 1
HERE = Path(__file__).resolve().parent
ALL = tuple(range(14))
SUMS = tuple(s for s in ALL if s != 11)  # omit the optional output of weight 0
W = (1, 9, 11, 0, 0, 0)
I = range(6)
record = HERE / "instance.rec"
if not record.exists():
    record = HERE.parent / "klein-septic-20261230" / "instance.rec"
data = record.read_bytes().replace(b"\r\n", b"\n")
blob = sha1(b"blob %d\0" % len(data) + data).hexdigest()
assert blob == "f80ebc9fff5245ba258e6cd9fa1f601060ffc616"

# Direct transcription of G=7F and A in variable order X0,X1,X2,Y0,Y1,Y2.
G = {tuple(map(int, m)): c for m, c in [
    ("510000", 7), ("301011", 10), ("130110", 5), ("105000", 7),
    ("051000", 7), ("013101", 15), ("000600", 7), ("000060", 7), ("000006", 7)]}
A = (3, 0, 0, 3, 0, 0)


def wt(m):
    return sum(a*b for a, b in zip(m, W)) % 14


def mons(d):
    return [tuple(u.count(i) for i in I) for u in combinations_with_replacement(I, d)]


assert not any(wt(m) for m in G) and wt(A) == 3
degree9, degree14 = mons(9), mons(14)
fields = {t: [] for t in ALL}
for i in I:
    for m in mons(2):
        if i != 3 or not m[3]:
            fields[(wt(m) - W[i]) % 14].append((i, m))
assert sum(map(len, fields.values())) == 120
coords = {(t, u): v for t in ALL for u, v in enumerate(fields[t])}


@lru_cache(None)
def by_sum(s):
    e = (3 + s) % 14
    idx = {m: j for j, m in enumerate(m for m in degree14 if wt(m) == e)}
    rows = [(i, n) for i in I for n in degree9 if (wt(n) - W[i]) % 14 == e]
    J = fmpz_mat(len(rows), len(idx))
    for l, (i, v) in enumerate(rows):
        for m, c in G.items():
            if m[i]:
                a = tuple(m[k] + v[k] - (k == i) for k in I)
                J[l, idx[a]] = c*m[i]
    Z, n = J.nullspace()
    Z = fmpz_mat([[Z[i, j] for j in range(n)] for i in range(Z.nrows())])
    assert Z.rank() == n == J.ncols() - J.rank() and (J * Z).is_zero()

    keys = [(a, b) for a, b in combinations_with_replacement(coords, 2)
            if (a[0] + b[0]) % 14 == s]
    H = fmpz_mat(len(keys), len(idx))
    for l, (a, b) in enumerate(keys):
        (i, u), (j, v) = coords[a], coords[b]
        for m, c in G.items():
            coeff = (1 + (a != b))*c*m[i]*(m[j] - (i == j))
            if coeff:
                y = tuple(m[k] + u[k] + v[k] + A[k] - (k == i) - (k == j) for k in I)
                H[l, idx[y]] = coeff
    C = (H * Z).transpose()
    R, d, h = C.rref()
    assert d and C.rank() == h
    rows = [[int(R[i, j]) for j in range(R.ncols())] for i in range(h)]
    rows = [[v // c for v in row] for row in rows for c in [gcd(*row)]]
    cols = [(a, b, list(col)) for (a, b), col in zip(keys, zip(*rows)) if any(col)]
    return cols, dict(output=e, J_rows=J.nrows(), monomials=J.ncols(), J_rank=J.ncols()-n,
                      quotient=n, products=len(keys), nonzero=len(cols), equations=h)


@lru_cache(20000)
def singles(s, indices):
    """Singleton rows force the corresponding product to vanish."""
    if not indices:
        return ()
    H = by_sum(s)[0]
    M = fmpz_mat([H[i][2] for i in indices]).transpose()
    R, d, r = M.rref()
    assert d
    result = []
    for i in range(r):
        nz = []
        for j in range(M.ncols()):
            if R[i, j]:
                nz.append(j)
                if len(nz) > 1:
                    break
        if len(nz) == 1:
            result.append(H[indices[nz[0]]][:2])
    return tuple(result)



def branch(zero, nonzero):
    active = set(coords) - set(zero)
    rounds = []
    while True:
        squares, partners = set(), set()
        for s in SUMS:
            cols = by_sum(s)[0]
            idx = tuple(j for j, (a, b, _) in enumerate(cols) if a in active and b in active)
            for a, b in singles(s, idx):
                if a == b:
                    squares.add(a)
                elif a == nonzero:
                    partners.add(b)
                elif b == nonzero:
                    partners.add(a)
        partners -= squares
        if not (squares or partners):
            break
        assert (squares | partners) <= active
        active -= squares | partners
        assert nonzero is None or nonzero in active
        rounds.append(dict(squares=sorted(squares), partners=sorted(partners)))
    return dict(zero=zero, nonzero=nonzero, rounds=rounds, remaining=sorted(active))


def run():
    p, q = (0, 9), (0, 21)
    assert coords[p] == (3, (0, 0, 0, 0, 2, 0))
    assert coords[q] == (5, (0, 0, 0, 0, 2, 0))
    blocks = [by_sum(s)[1] for s in SUMS]
    assert sorted(b["output"] for b in blocks) == list(range(1, 14))
    branches = [branch([], p), branch([p], q), branch([p, q], None)]
    for case in branches:
        assert Counter(t for t, i in case["remaining"]) == {0: 17, 1: 5, 9: 5, 11: 5}
        for t in (1, 9, 11):
            assert [j for s, j in case["remaining"] if s == t] == [0, 1, 2, 6, 10]
    return dict(blob=blob, sizes=[len(fields[t]) for t in ALL], blocks=blocks,
                branches=branches)


if __name__ == "__main__":
    print(json.dumps(run(), separators=(",", ":")))
