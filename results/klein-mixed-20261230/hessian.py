"""Coupled Klein, degree seven. Exact exclusions by isolated square weights.

Run python -X utf8 hessian.py. Requires the sibling klein-septic-20261230
directory, SymPy and python-flint. JSON goes to stdout.
"""

from functools import lru_cache
from hashlib import sha256
from itertools import combinations, combinations_with_replacement
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
source = Path(__file__).resolve().parent.parent / "klein-septic-20261230"
sys.path.insert(0, str(source))
from check116 import A, I, P, W, basis, blob, columns, g, jac, x
from audit_pure import annihilator, macaulay


@lru_cache(None)
def left_jacobian(e):
    # Quartic Koszul multiples are independent by the degree-four check.
    J = jac(14, e)
    L, rank = annihilator(J, (e-3)//2)
    relations = sum(len(basis(4, e+W[i]+W[j])) for i,j in combinations(I, 2))
    assert len(J)-relations == rank
    return L, dict(weight=e, columns=len(J), quartic_koszul=relations,
                   modular_rank=rank, rational_upper_bound=len(J)-relations)


def hessian(t):
    assert t not in W  # No Euler coefficient of this weight to delete.
    coords = [(i, m) for i in I for m in basis(2, t+W[i])]
    e = (2*t+3) % 14
    L, _ = left_jacobian(e)
    H = [(1+int(a != b))*A*m*n*g[i].diff(x[j])
         for (a, (i,m)), (b, (j,n)) in
         combinations_with_replacement(enumerate(coords), 2)]
    forms, rank = (L * columns(H, 14, e)).rref()
    tests = []
    for d in (2, 3, 4):
        rows, cols, actual = macaulay(forms, rank, len(coords), d)
        tests.append(dict(degree=d, products=rows, monomials=cols, rank=actual))
        if actual == cols:
            break
    assert actual == cols
    return dict(weight=t, variables=len(coords), output=e, quadrics=rank, tests=tests)


def supports(tested):
    # Exact support S, not support contained in S. List a witness whenever
    # (t,t) is the only unordered pair in S with sum 2t modulo 14.
    counts, pairs, digest = [], [], sha256()
    for n in range(2, 15):
        excluded = total = 0
        for S in combinations(range(14), n):
            total += 1
            sums = [(i+j) % 14 for i,j in combinations_with_replacement(S, 2)]
            witness = next((t for t in S if t in tested and sums.count((2*t)%14)==1), None)
            # Independently express uniqueness as a reflection test.
            assert (witness is None) == all(
                any(u != t and (2*t-u)%14 in S for u in S)
                for t in S if t in tested)
            if witness is None:
                if n == 2:
                    pairs.append(S)
            else:
                digest.update(bytes([n, *S, witness]))
                excluded += 1
        counts.append(dict(size=n, total=total, excluded=excluded, untested=total-excluded))
    assert set(pairs) == set(combinations(sorted(set(W)), 2)) | {(t,t+7) for t in range(7)}
    return dict(counts=counts, remaining_pairs=pairs, witnesses_sha256=digest.hexdigest())


if __name__ == "__main__":
    assert __debug__ and len(sys.argv) == 1
    ranks = []
    for e in range(14):
        J9 = jac(9, e)
        assert columns(J9, 9, e).rank() == len(J9)
        ranks.append(len(J9))
    assert sum(ranks) == 756
    tests = [hessian(t) for t in range(14) if t not in W]
    result = dict(blob=blob, prime=P, quartic_injective_by_weight=ranks,
                  J14=[left_jacobian(e)[1] for e in sorted({v["output"] for v in tests})],
                  tests=tests, supports=supports({v["weight"] for v in tests}))
    print(json.dumps(result, indent=2))
