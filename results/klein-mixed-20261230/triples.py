"""Six three-weight blocks after the endpoint square tests in opposite.py."""

from itertools import combinations, combinations_with_replacement
import json
from opposite import A, P, W, annihilator, blob, columns, exact, fields, g, jac, macaulay, squares, x


def midpoint(a,b):
    k,l = W.index(a), W.index(b)
    # Both endpoints must be diagonal by the isolated OFF-square test.
    # Their mixed Hessian products have this span, summing symmetric entries.
    extra = [A*x[k]*x[l]*x[i]*x[j]*g[i].diff(x[j])
             for i,j in combinations_with_replacement([0,1,2,4,5], 2)]
    B = jac(14, 3+a+b) + extra
    t0 = (a+b)//2 % 7
    L, rank = annihilator(B, t0)
    rational = exact(B, t0)
    assert rank == rational
    checks = []
    for t in [t0, t0+7]:
        S = sorted((a,t,b))
        def summands(v):
            return [(i,j) for i,j in combinations_with_replacement(S, 2) if (i+j-2*v)%14 == 0]
        assert summands(a) == [(a,a)] and summands(b) == [(b,b)]
        assert set(summands(t)) == {(a,b), (t,t)}
        C = columns(list(squares(t).values()), 14, 3+a+b)
        rel,h = (L*C).rref()
        degree = 4 if t in (3,5,13) else 3
        rows, cols, actual = macaulay(rel, h, len(fields(t)), degree)
        assert actual == cols
        checks.append(dict(support=S, t=t, quadrics=h, degree=degree, products=rows,
                           monomials=cols, rank=actual))
    return dict(endpoints=[a,b], rank_Q=rational, rank_mod=rank, checks=checks)


if __name__ == "__main__":
    assert __debug__
    result = [midpoint(a,b) for a,b in combinations([1,9,11],2)]
    print(json.dumps(dict(blob=blob, prime=P, midpoint_tests=result), indent=2))
