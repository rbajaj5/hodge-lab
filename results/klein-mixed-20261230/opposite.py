"""Handle two square contributions at a shared weight, and force off-diagonal zeros.

Run python -X utf8 opposite.py. Uses the input and conventions in hessian.py.
"""

from functools import lru_cache
from itertools import combinations, combinations_with_replacement
import json

from hessian import A, I, P, W, basis, blob, columns, g, jac, x
from audit_pure import annihilator, exact, macaulay


@lru_cache(None)
def fields(t):
    return [(i,m) for i in I for m in basis(2, W[i]+t)
            if i != 3 or not next(iter(m))[3]]


def squares(t):
    pairs = combinations_with_replacement(enumerate(fields(t)), 2)
    return {(a,b): (1+int(a != b))*A*m*n*g[i].diff(x[j])
            for (a,(i,m)), (b,(j,n)) in pairs}


def opposite(t):
    u = (t+7) % 14
    e = 2*t+3
    J = jac(14, e)
    B = J + list(squares(u).values())
    left, rank = annihilator(B, t)
    rational = exact(B, t)
    assert rank == rational
    C = columns(list(squares(t).values()), 14, e)
    forms, h = (left*C).rref()
    degree = 2 if t == 7 else 3
    products, monomials, actual = macaulay(forms, h, len(fields(t)), degree)
    assert actual == monomials
    return dict(t=t, opposite=u, output=e%14, variables=len(fields(t)),
                J_columns=len(J), added_opposite=len(B)-len(J),
                rank_mod=rank, rank_Q=rational, quadrics=h, degree=degree,
                products=products, monomials=monomials, full_rank=actual)


def off_diagonal(t):
    # Test each square row by adjoining it to the full coefficient array.
    # It must be supported on the selected square and zero on all J columns.
    assert t in (1,9,11)
    J = jac(14, 2*t+3)
    Q = squares(t)
    all_cols = J + list(Q.values())
    off = [3,4,5,7,8,9]
    probes = [{len(J)+list(Q).index((i,i)): 1} for i in off]
    original = exact(all_cols, t)
    stacked = exact(all_cols, t, probes)
    assert original == stacked
    M = columns(all_cols, 14, 2*t+3)
    Z, n = M.nullspace()
    assert M.rank() == M.ncols()-n
    for probe in probes:
        i = next(iter(probe))
        assert not any(Z[i,j] for j in range(n))
    # The remaining fields are precisely X_k times diagonal fields, with
    # the Euler coefficient for Y0 removed.
    k = W.index(t)
    kept = [(i,m) for a,(i,m) in enumerate(fields(t)) if a not in off]
    assert kept == [(i,x[i]*x[k]) for i in I if i != 3]
    return dict(t=t, output=(2*t+3)%14, rank_Q=original, stacked_Q=stacked,
                rank_mod=M.ncols()-n, mod_kernel_dimension=n,
                forced_squares=off,
                coordinates=[[i, list(next(iter(m)))] for i,m in fields(t)])


def coverage(opposites):
    counts = []
    for n in range(2, 15):
        total = single = double = 0
        undecided = []
        for S in combinations(range(14), n):
            total += 1
            sums = [(a+b)%14 for a,b in combinations_with_replacement(S, 2)]
            if any(t not in W and sums.count((2*t)%14)==1 for t in S):
                single += 1
            elif any(t in opposites and (t+7)%14 in S and sums.count((2*t)%14)==2
                     for t in S):
                double += 1
            else:
                undecided.append(S)
        assert single+double+len(undecided) == total
        counts.append(dict(size=n, total=total, isolated=single, additional=double,
                           remaining=len(undecided)))
        if n == 2:
            assert undecided == list(combinations(sorted(set(W)), 2))
    return counts


if __name__ == "__main__":
    assert __debug__
    tests = [opposite(t) for t in (2,4,6,7,8,10,12)]
    result = dict(blob=blob, prime=P, opposite=tests,
                  off_diagonal=[off_diagonal(t) for t in (1,9,11)],
                  combined_counts=coverage({v["t"] for v in tests}))
    print(json.dumps(result, indent=2))
