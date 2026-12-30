"""Independent diagonal projection with all relevant Koszul weights."""

import json
from itertools import combinations_with_replacement
from opposite import A, I, P, W, annihilator, basis, blob, columns, exact, fields, g, macaulay, x
from check116 import F, kos


def diagonal(t, linear):
    # Component i contributes x_i x_j d/dx_i, with the Y0 component dropped.
    diag = [i for i in I if i != 3]
    assert W.index(t) in linear
    target = 2*t+3
    assert [(a,b) for a,b in combinations_with_replacement(sorted({W[j] for j in linear}), 2)
            if (a+b-2*t)%14 == 0] == [(t,t)]
    B = [F*m for m in basis(8, target)]
    weights = {}
    for j in linear:
        K = kos(target-W[j])
        weights[j] = [(target-W[j])%14, len(K)]
        for i in diag:
            h = x[i]*x[j]*g[i]
            dh = [h.diff(v) for v in x]
            for a,b,m in K:
                B.append(g[b]*(h*m.diff(x[a])-m*dh[a])
                         -g[a]*(h*m.diff(x[b])-m*dh[b]))
    # For the t block w=x_j*delta the derivative of x_j cancels.
    j = W.index(t)
    def polar(a, b):
        v = x[b]*g[b]
        return (1+3*int(a in (0,3)))*v - x[a]*v.diff(x[a])
    C = [A*x[j]**2*(polar(a,b) if a == b else polar(a,b)+polar(b,a))
         for a,b in combinations_with_replacement(diag, 2)]
    L, r = annihilator(B, t)
    rel, h = (L*columns(C, 14, target)).rref()
    rows, cols, rank = macaulay(rel, h, 5, 3)
    result = dict(t=t, linear=linear, K_by_linear=weights, B_columns=len(B),
                  rank_mod=r, quadrics=h, products=rows, monomials=cols, rank=rank)
    result["rank_Q"] = exact(B, t)
    assert result["rank_Q"] == r
    if h == 5:
        rows6, cols6, actual = macaulay(rel, h, 5, 6)
        result["sextics"] = dict(products=rows6, monomials=cols6, rank=actual)
    return result


if __name__ == "__main__":
    assert __debug__
    diag = [0,1,2,4,5]
    for t in (1,9,11):
        assert [fields(t)[i] for i in (0,1,2,6,10)] == [(i,x[i]*x[W.index(t)]) for i in diag]
    for j, ids in [(4, [1,4,7,15,22]), (5, [2,5,8,16,23])]:
        assert [fields(0)[i] for i in ids] == [(i,x[i]*x[j]) for i in diag]
    tests = [diagonal(t, linear) for linear in ([0,1,2],[0,1,2,4,5]) for t in (1,9,11)]
    assert all(a["rank"] == 35 for a in tests[:3]+tests[4:])
    assert tests[3]["rank"] == 20
    tests.append(diagonal(1, [0,4,5]))
    print(json.dumps(dict(blob=blob, prime=P, tests=tests), indent=2))
