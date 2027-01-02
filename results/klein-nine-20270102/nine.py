"""Coupled Klein. Replay via python -B -X utf8 nine.py with python-flint."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from hashlib import sha1, sha256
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


def initial(S):
    return [a for a in coords if a[0] in S]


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


def narrow(S, active, assume=None):
    """Return surviving coordinates, pair restrictions, trace and contradiction."""
    active = set(active)
    zero, trace = set(), []
    while True:
        for s in SUMS:
            H = by_sum(s)[0]
            cols = tuple(j for j, (a, b, _) in enumerate(H)
                         if a in active and b in active and (a, b) not in zero)
            for a, b in singles(s, cols):
                zero.update([(a, b), (b, a)])

        needed = [{a for a in active if a[0] == t} for t in S]
        if assume is not None:
            needed.append({assume})
        kills = {a for a in active if (a, a) in zero or
                 any(all((a, b) in zero for b in L) for L in needed)}
        if kills:
            active -= kills
            trace.append(dict(removed=sorted(kills)))
            if any(L <= kills for L in needed):
                return active, zero, trace, True
            continue

        # A nonzero product needs a common compatible coordinate in every block.
        # Bit i in denied[a] marks a coordinate whose product with a is zero.
        denied = {a: 0 for a in active}
        codes = {a: 1 << i for i, a in enumerate(sorted(active))}
        for a, b in zero:
            if a in active and b in active:
                denied[a] |= codes[b]
        masks = [sum(codes[a] for a in L) for L in needed]
        extras = set()
        for a, b in combinations_with_replacement(sorted(active), 2):
            if (a, b) in zero:
                continue
            if any((m & ~(denied[a] | denied[b])) == 0 for m in masks):
                assert a != b
                extras.update([(a, b), (b, a)])
        if not extras:
            return active, zero, trace, False
        trace.append(dict(incompatible_pairs=len(extras) // 2))
        zero |= extras


def test(S):
    C, zero, trace, closed = narrow(S, initial(S))
    out = dict(support=S, initial=trace, branches=[], excluded=closed)
    if closed:
        out["missing"] = sorted(set(S) - {t for t, _ in C})
        assert out["missing"]
        return out

    # Maximize the worst and then average count of forced zero partners.
    counts = {a: sum((a, b) in zero for b in C) for a in C}

    def score(t):
        nums = [counts[a] for a in C if a[0] == t]
        return min(nums), Fraction(sum(nums), len(nums)), -len(nums), -t

    t = max(S, key=score)
    candidates = sorted(a for a in C if a[0] == t)
    assert candidates
    out["weight"] = t
    for a in candidates:
        E, _, steps, ok = narrow(S, C, assume=a)
        missing = sorted(set(S) - {u for u, _ in E})
        assert ok == (bool(missing) or a not in E)
        out["branches"].append(dict(nonzero=a, steps=steps, missing=missing,
                                    lost_assumption=a not in E))
        if not ok:
            return out
    out["excluded"] = True
    return out


def run():
    raw = (HERE / "remaining.json").read_bytes().replace(b"\r\n", b"\n")
    old = json.loads(raw)
    S = old["remaining"]
    assert old["blob"] == blob and len(S) == len(set(map(tuple, S))) == 248
    assert all(sorted(set(s)) == s and set(s) <= set(ALL) for s in S)
    assert Counter(map(len, S)) == {9: 8, 10: 53, 11: 107, 12: 66, 13: 13, 14: 1}
    blocks = [by_sum(s)[1] for s in SUMS]
    assert sorted(b["output"] for b in blocks) == list(range(1, 14))
    checks = [test(s) for s in S if len(s) <= 10]
    remaining = [r["support"] for r in checks if not r["excluded"]]
    remaining.extend(s for s in S if len(s) > 10)
    assert len(checks) == 61
    return dict(blob=blob, input_sha256=sha256(raw).hexdigest(), blocks=blocks,
                checks=checks, remaining=remaining, counts=dict(Counter(map(len, remaining))))


if __name__ == "__main__":
    print(json.dumps(run(), separators=(",", ":")))
