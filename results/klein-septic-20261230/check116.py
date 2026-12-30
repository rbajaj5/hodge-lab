"""Standalone Coupled Klein check. Requires SymPy and python-flint.

Use python -X utf8 check116.py [instance.rec]. The JSON goes to standard
output. Tests degree-seven colon equality and degree-eight Koszul spanning,
then projects a separate diagonal expansion in the gauge c_5=0 modulo 1009.
"""

from functools import lru_cache
from hashlib import sha1
from itertools import combinations, combinations_with_replacement, product
import json
from pathlib import Path
import sys

from flint import nmod_mat
from sympy import ZZ, ring, sympify


P = 1009
R, *x = ring("X0,X1,X2,Y0,Y1,Y2", ZZ)
W = (1, 9, 11, 0, 0, 0)
I = range(6)
path = Path(sys.argv[1]) if len(sys.argv) == 2 else Path(__file__).with_name("instance.rec")
data = path.read_bytes().replace(b"\r\n", b"\n")
blob = sha1(b"blob %d\0" % len(data) + data).hexdigest()
assert blob == "f80ebc9fff5245ba258e6cd9fa1f601060ffc616"
rec = dict(s.split(": ", 1) for s in data.decode("utf-8").splitlines() if ": " in s)
assert rec["q"] == "1"
F = R.from_expr(7*sympify(rec["F"]))
A = R.from_expr(sympify(rec["A"]))
assert A == x[0]**3 * x[3]**3
g = [F.diff(v) for v in x]
for i, j in enumerate((2, 0, 1, 3, 4, 5)):
    assert all(int(a) % 5 == 0 for a in (g[i] - 2*x[j]**5).values())


@lru_cache(None)
def mons(n, d):
    return tuple(tuple(u.count(i) for i in range(n))
                 for u in combinations_with_replacement(range(n), d))


@lru_cache(None)
def basis(d, t):
    return tuple(R.term_new(e, ZZ.one) for e in mons(6, d)
                 if (sum(a*b for a, b in zip(W, e)) - t) % 14 == 0)


def columns(polys, d, t):
    positions = {next(iter(m)): i for i, m in enumerate(basis(d, t))}
    result = nmod_mat(len(positions), len(polys), P)
    for j, f in enumerate(polys):
        for e, a in f.items():
            result[positions[e], j] = int(a) % P
    return result


def jac(d, t):
    return [v*m for i, v in enumerate(g) for m in basis(d-5, t+W[i])]


def kos(t):
    return [(i, j, m) for i, j in combinations(I, 2)
            for m in basis(3, t+W[i]+W[j])]


def colon(t):
    # A has weight three. Injectivity in degrees 2 and 3 checks independence
    # of denominators and cubic Koszul coefficients. Degree 4 tests for
    # low syzygies that a factorization would give.
    a, b, c = jac(7, t), jac(8, t), jac(13, t+3)
    quartic = jac(9, t)
    assert columns(quartic, 9, t).rank() == len(quartic)
    assert columns(a, 7, t).rank() == len(a)
    assert columns(b, 8, t).rank() == len(b)
    rank = columns(c, 13, t+3).rank()
    k = len(kos(t+3))
    assert len(c) - rank == k
    extended = columns(c + [A*m for m in basis(7, t)], 13, t+3).rank()
    assert len(basis(7, t)) - (extended-rank) == len(a)
    return dict(weight=t, J7=len(a), quotient_by_F=len(a)-len(basis(1, t)),
                injective_S3_columns=len(b), injective_S4_columns=len(quartic),
                J13_rank=rank,
                koszul=k, J13_plus_A_S7=extended)


def diagonal(indices):
    t = W[indices[0]]
    coeff = range(5)  # Omit Y2. The other implementation omits Y0.
    dF = [x[i]*g[i] for i in coeff]
    equations = [m*F for m in basis(8, 2*t+3)]
    for u, h in product(indices, dF):
        D = x[u]*h
        grad = [D.diff(v) for v in x]
        for i, j, m in kos(t+3):
            equations.append(g[j]*(D*m.diff(x[i])-m*grad[i])
                             - g[i]*(D*m.diff(x[j])-m*grad[j]))
    B = columns(equations, 14, 2*t+3)
    Z, nullity = B.transpose().nullspace()
    left = Z.transpose()
    assert (left*B).rank() == 0
    assert left.rank() == nullity == B.nrows()-B.rank()
    # Bracket of D = ell*delta(F) with A*ell*delta. Derivatives of ell cancel.
    def polar(i, j):
        return (1+3*int(i in (0, 3)))*dF[j] - x[i]*dF[j].diff(x[i])
    tensors = []
    for u, v in combinations_with_replacement(indices, 2):
        for i, j in combinations_with_replacement(coeff, 2):
            term = polar(i, j) if i == j else polar(i, j)+polar(j, i)
            tensors.append((1+int(u != v))*A*x[u]*x[v]*term)
    C = columns(tensors, 14, 2*t+3)
    relations, rank = (left*C).rref()
    a, b = (3, 4) if len(indices) == 3 else (3, 3)
    def labels(i, j):
        return [u+v for u in mons(len(indices), i) for v in mons(5, j)]
    base = labels(2, 2)
    assert len(base) == len(tensors)
    target = {u: i for i, u in enumerate(labels(a, b))}
    factors = labels(a-2, b-2)
    M = nmod_mat(rank*len(factors), len(target), P)
    for k, u in enumerate(factors):
        for j, v in enumerate(base):
            idx = target[tuple(i+j for i, j in zip(u, v))]
            for r in range(rank):
                M[rank*k+r, idx] = relations[r, j]
    assert M.rank() == len(target)
    return dict(indices=indices, B_rank=B.nrows()-nullity, quadrics=rank,
                bidegree=[a,b], full_rank=len(target))


if __name__ == "__main__":
    result = dict(blob=blob, prime=P, gradient_mod_5=True,
                  colon_checks=[colon(t) for t in range(14)])
    result["diagonal"] = [diagonal(L) for L in [[0], [1], [2], [3, 4, 5]]]
    print(json.dumps(result, indent=2))
