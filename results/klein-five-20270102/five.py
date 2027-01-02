"""Forced Hessian squares for Coupled Klein. Exact characteristic-zero computation.

Use python -B -X utf8 five.py in this directory. No files are modified.
Keep the two 20261230 Klein directories alongside this directory.
"""

from functools import lru_cache
from itertools import combinations_with_replacement, product
import json
from pathlib import Path
import sys

from flint import fmpz_mat

HERE = Path(__file__).resolve().parent
MIXED = HERE.parent / "klein-mixed-20261230"
sys.path.insert(0, str(MIXED))
import reuse
from opposite import A, basis, blob, fields, g, jac, x

assert __debug__ and len(sys.argv) == 1
ALL = tuple(range(14))
OMIT = [(0,), (2, 12), (4, 10), (6, 8)]


def coefficients(forms, e):
    pos = {next(iter(m)): i for i, m in enumerate(basis(14, e))}
    M = fmpz_mat(len(forms), len(pos))
    for i, f in enumerate(forms):
        for m, c in f.items():
            M[i, pos[m]] = int(c)
    return M


@lru_cache(None)
def block(t):
    """Weight e = 3 + 2t. Columns run over unordered active coordinate pairs."""
    e = (3 + 2 * t) % 14
    M = coefficients(jac(14, e), e)
    Z, n = M.nullspace()
    Z = fmpz_mat([[Z[i, j] for j in range(n)] for i in range(Z.nrows())])
    assert Z.rank() == n == M.ncols() - M.rank()
    assert (M * Z).is_zero()
    keys, H = [], []
    for a, b in reuse.sums(ALL)[2 * t]:
        I, J = range(len(fields(a))), range(len(fields(b)))
        pairs = combinations_with_replacement(I, 2) if a == b else product(I, J)
        for u, v in pairs:
            i, m = fields(a)[u]
            j, p = fields(b)[v]
            keys.append(((a, u), (b, v)))
            H.append((1 + int((a, u) != (b, v))) * A * m * p * g[i].diff(x[j]))
    assert len(set(keys)) == len(keys)
    C = (coefficients(H, e) * Z).transpose()
    R, d, h = C.rref()
    assert d and C.rank() == h
    rows = [[int(R[i, j]) for j in range(R.ncols())] for i in range(h)]
    # Scale each equation independently to keep the next matrices small.
    from math import gcd
    rows = [[v // c for v in row] for row in rows for c in [gcd(*row)]]
    cols = [(a, b, list(row)) for (a, b), row in zip(keys, zip(*rows)) if any(row)]
    cols.sort(key=lambda v: v[0] == v[1])
    info = dict(output=e, J_rows=M.nrows(), monomials=M.ncols(), J_rank=M.ncols()-n,
                quotient=n, products=len(keys), nonzero=len(cols), equations=h)
    return cols, info


@lru_cache(100000)
def forced(t, indices):
    """Read singleton rows of the exact reduced echelon matrix, squares last."""
    H = block(t)[0]
    j = next((i for i, k in enumerate(indices) if H[k][0] == H[k][1]), None)
    if j is None:
        return ()
    M = fmpz_mat([H[k][2] for k in indices]).transpose()
    R, d, r = M.rref()
    assert d
    out = []
    for i in reversed(range(r)):
        if any(R[i, k] for k in range(j)):
            break
        nz = [k for k in range(j, len(indices)) if R[i, k]]
        if len(nz) == 1:
            a, b, _ = H[indices[nz[0]]]
            assert a == b
            out.append(a)
    return tuple(out)


def initial(S):
    return {(a, i) for a in S for i in range(len(fields(a)))}


def narrow(S):
    active = initial(S)
    rounds = []
    while True:
        kill = []
        for t in range(7):
            if t in S or t + 7 in S:
                cols = block(t)[0]
                indices = tuple(i for i, (a, b, _) in enumerate(cols)
                                if a in active and b in active)
                kill.extend(forced(t, indices))
        if not kill:
            return active, rounds
        assert len(kill) == len(set(kill)) and set(kill) <= active
        rounds.append(sorted(kill))
        active.difference_update(kill)


def evidence(S):
    active, rounds = narrow(S)
    remains = sorted({a for a, _ in active})
    assert set(remains) < set(S)
    return dict(allowed=S, remaining=remains, removed_by_round=rounds)


def baseline():
    old = reuse.mixed.read("reuse")
    assert old["blob"] == blob and json.loads(json.dumps(reuse.run())) == old
    return old


def run():
    old = baseline()
    sizes = [len(fields(t)) for t in ALL]
    assert sum(sizes) == 120
    broad = [evidence([t for t in ALL if t not in miss]) for miss in OMIT]
    assert all(set(r["remaining"]) <= {0, 1, 9, 11} for r in broad)
    five = [evidence(S) for S in old["remaining_five_sets"]]
    assert len(five) == 58
    return dict(upstream=old["upstream"], blob=blob, sizes=sizes,
                arithmetic="rational via FLINT integer matrices",
                blocks=[block(t)[1] for t in range(7)], broad=broad, five=five)


if __name__ == "__main__":
    print(json.dumps(run(), separators=(",", ":")))
