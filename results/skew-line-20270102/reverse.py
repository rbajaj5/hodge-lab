"""Projection from q on the sixfold secant. Python 3.11, SymPy and python-flint."""
import json
from pathlib import Path
import re

from flint import nmod_mat
import sympy as sp

assert __debug__
here = Path(__file__).resolve().parent
src = here / "instance.rec"
if not src.exists():
    src = here.parent / "skew-moving-20261230" / "instance.rec"
record = dict(re.findall(r"^([A-Za-z]+): (.*)$", src.read_text(encoding="utf-8")
                         .replace("\n  ", " "), re.M))
assert record["id"] == "one-reflection-skew" and record["q"] == "1"
X = sp.symbols("X0 X1 X2 Y0 Y1 Y2")
a, b, c, d, e, y = X
f = sp.sympify(record["F"], locals=dict(zip(map(str, X), X))) - y**6
assert sp.sympify(record["A"], locals=dict(zip(map(str, X), X))) == a**3 * d**3
x, t, E = sp.symbols("x t E")
p, i = 101, 10
assert (i*i + 1) % p == 0
F = sp.expand(7 * f.xreplace({a: t-x, c: t, e: E+i*(t-x)}))
u = b+d


def mons(n):
    return [(j, k, n-j-k) for j in range(n+1) for k in range(n-j+1)]


def spans(dividend, divisor, indices, D):
    """Test full row-span in degree D on E=x+2b+3d."""
    def pol(expr):
        return sp.Poly(expr.subs(E, x+2*b+3*d), t, x, b, d, modulus=p)
    rem = pol(dividend).rem(pol(divisor)).as_expr()
    basis = {m: j for j, m in enumerate(mons(D))}
    rows = []
    for j in indices:
        h = sp.Poly(rem.coeff(t, j), x, b, d, modulus=p)
        assert h.is_homogeneous and not h.is_zero
        for m in mons(D - h.total_degree()):
            row = [0] * len(basis)
            for a0, v in h.terms():
                e0 = tuple(r+s for r, s in zip(a0, m))
                row[basis[e0]] = int(v) % p
            rows.append(row)
    rank = nmod_mat(rows, p).rank()
    assert rank == len(basis)
    return dict(degree=D, rows=len(rows), columns=len(basis), rank=rank)


def plane(h):
    """Compute multiplication by x and t on the 60-dimensional affine quotient."""
    g = sp.Poly(F.subs({b: 1, d: 2, E: 3}), x, t, modulus=p).monic()
    assert g.LM().exponents == (5, 0)
    H = sp.Poly(t**h * (t-3)**(12-h), t, modulus=p)
    # x^5 -> -lower monomials in g. Then t^12 -> -lower powers in H.
    G = [(5*j+r, int(v)) for (r, j), v in g.terms() if r < 5]
    U = [(j, int(v)) for (j,), v in H.terms() if j < 12]

    def step(v, by_x):
        z = [0] * 90
        for a0, val in enumerate(v):
            if by_x and a0 % 5 == 4:
                for j, val2 in G:
                    z[a0-4+j] -= val * val2
            else:
                z[a0+(1 if by_x else 5)] += val
        for k in range(89, 59, -1):
            for j, val2 in U:
                z[k-60+5*j] -= z[k] * val2
        return [v0 % p for v0 in z[:60]]

    v = [1] + [0]*59
    matrix = []
    for _ in range(30):
        matrix.extend((v, step(v, False)))
        v = step(v, True)
    rank = nmod_mat(matrix, p).rank()
    assert rank == 60
    return rank


out = dict(prime=p, sqrt_minus_one=i, height_plane="E=x+2b+3d", affine_N=[1, 2, 3])
out["triple"] = {m: spans(F, t**m*(t-u)**(3-m), (0, 1, 2), 13) for m in range(4)}
out["U5"] = {m: spans(t**m*(t-u)**(10-m), F, (3, 4, 5), 16) for m in (0, 5, 10)}
out["affine_rank"] = {h: plane(h) for h in (0, 6, 12)}
print(json.dumps(out, indent=2))
