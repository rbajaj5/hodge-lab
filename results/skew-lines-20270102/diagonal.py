"""Input, contact sections, leading forms and reverse lift. Assertions required."""
import json
import re
from hashlib import sha1
from pathlib import Path

import sympy as sp
from itertools import combinations_with_replacement
from flint import nmod_mat, ctx
ctx.threads = 1

assert __debug__
here = Path(__file__).resolve().parent
src = here / "instance.rec"
if not src.exists():
    src = here.parent / "skew-moving-20261230" / "instance.rec"
raw = src.read_bytes().replace(b"\r\n", b"\n")
blob = sha1(b"blob %d\0" % len(raw) + raw).hexdigest()
record = dict(re.findall(r"^([A-Za-z]+): (.*)$", raw.decode("utf-8").replace("\n  ", " "), re.M))
assert blob == "2eb2d72427b8cca49a49029c930fe4aa88b81720"
assert record["id"] == "one-reflection-skew" and record["q"] == "1"
X = sp.symbols("X0 X1 X2 Y0 Y1 Y2")
a, b, c, d, e, y = X
f = sp.expand(sp.sympify(record["F"], locals=dict(zip(map(str, X), X))) - y**6)
assert sp.sympify(record["A"], locals=dict(zip(map(str, X), X))) == a**3*d**3
assert sp.expand(f-sum(v**6 for v in X[:5])-b*d*e*(a**3+b**2*c+a*(d**2-e**2)/7)) == 0
x, t, E, z = sp.symbols("x t E z")
u = b+e
section = []
for j in [0, 1]:
    shape = sp.expand(7*f.subs(c, j*u))
    variables = [a, b, d, e]
    def basis(n):
        return [tuple(m.count(k) for k in range(4)) for m in combinations_with_replacement(range(4), n)]
    deg = {m: i for i, m in enumerate(basis(17))}
    rows = basis(12)
    M = nmod_mat(4*len(rows), len(deg), 101)
    for i, v in enumerate(variables):
        parts = sp.Poly(shape.diff(v), *variables, modulus=101).terms()
        for h, w in enumerate(rows):
            for m, coeff in parts:
                M[i*len(rows)+h, deg[tuple(l+r for l, r in zip(w, m))]] = int(coeff) % 101
    rank = M.rank()
    assert rank == len(deg) == 1140
    section.append(dict(shift=j, rows=M.nrows(), columns=M.ncols(), rank=rank))

weights = []
for sign, A in [(1, x), (-1, t-x)]:
    g = sp.expand(f.xreplace({a: A, c: t, d: E+sp.I*A}))
    assert g.subs({b: 0, e: 0, E: 0}) == t**6
    terms = sp.Poly(g, t, x).terms()
    assert max(5*j+6*k for (j, k), v in terms) == 30
    initial = sum(v*t**j*x**k for (j, k), v in terms if 5*j+6*k == 30)
    assert initial == t**6+sign*6*sp.I*E*x**5
    assert all(sp.expand(g.diff(t).subs(t, j*u)) != 0 for j in (0, 1))
    weights.append(dict(a=str(A), top=str(initial), both_derivatives_nonzero=True))

# On the oblique chart check the two low normal degrees directly.
g = g.subs(x, 1)
normal = sp.expand(g.subs({b: b*z, e: e*z, E: E*z}))
assert sp.expand(normal.coeff(z, 1)-6*sp.I*(t-1)**5*E) == 0
assert sp.expand(normal.coeff(z, 2).subs(E, 0)-6*sp.I*(t-1)**4*b*e/7) == 0
# Solve for the initial contributions of E and be after quotienting by r4,r5.
A, D = sp.symbols("A D")
form = sp.expand(A*(t-1)**5+D*(t-1)**4+1)
sol = sp.solve([form.coeff(t, j) for j in (0, 1)], [A, D], dict=True)[0]
F6 = form.subs(sol)
assert F6.coeff(t, 2) == 10 and F6.coeff(t, 3) == -20
# z here represents a single power of the residual J, of normal order six.
mod = t**6+z*F6
r = sp.expand(sp.rem(t**10, mod, t))
assert not r.coeff(z, 1)
central = [int(r.coeff(z, 2).coeff(t, j)) for j in range(4)]
assert central == [0, 0, 100, -400]
s = sp.expand(sp.rem(t**12, mod, t))
assert [s.coeff(z, 2).coeff(t, j) for j in range(6)] == [0, 0, 0, 0, 100, -400]
shifted = []
for h in (5, 10):
    W = t**(10-h)*(t-1)**h
    H = W*t**(2-h//5)*(t-1)**(h//5)
    s0, z0 = sp.symbols("s0 z0")
    m = t**6+z0*t+s0
    r = sp.expand(sp.rem(W, m, t))
    sol = sp.solve([r.coeff(t, j) for j in (4, 5)], [s0, z0], dict=True)[0]
    kappa = r.coeff(t, 3).subs(sol)
    assert kappa == (-15 if h == 5 else -11880)
    assert sp.expand(sp.rem(H, m.subs(sol), t)).coeff(t, 5) == kappa
    matrix = sp.Matrix([[sp.expand(sp.rem(H*t**j, m.subs(sol), t)).coeff(t, v) for j in [0,1]] for v in [4,5]])
    assert matrix.det() == (1750 if h == 5 else 4951056825)
    shifted.append(dict(h=h, s=int(sol[s0]), z=int(sol[z0]), kappa=int(kappa), det=int(matrix.det())))
out = dict(instance_blob=blob, prime=101, sections=section, weights=weights,
           central=central, shifted=shifted)

p, i = 101, 10
assert (i*i + 1) % p == 0
F = sp.expand(7 * f.xreplace({a: t-x, c: t, d: E+i*(t-x)}))
u = b+e


def mons(n):
    return [(j, k, n-j-k) for j in range(n+1) for k in range(n-j+1)]


def spans(dividend, divisor, indices, D):
    """Test full row-span in degree D on E=x+2b+3e."""
    def pol(expr):
        return sp.Poly(expr.subs(E, x+2*b+3*e), t, x, b, e, modulus=p)
    rem = pol(dividend).rem(pol(divisor)).as_expr()
    basis = {m: j for j, m in enumerate(mons(D))}
    rows = []
    for j in indices:
        h = sp.Poly(rem.coeff(t, j), x, b, e, modulus=p)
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


def plane(h, F):
    """Compute multiplication by x and t on the 60-dimensional affine quotient."""
    g = sp.Poly(F.subs({b: 1, e: 2, E: 3}), x, t, modulus=p).monic()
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


out.update(sqrt_minus_one=i, height_plane="E=x+2b+3e", affine_N=[1, 2, 3])
out["triple"] = {m: spans(F, t**m*(t-u)**(3-m), (0, 1, 2), 13) for m in range(4)}
out["U5"] = {m: spans(t**m*(t-u)**(10-m), F, (3, 4, 5), 16) for m in (0, 5, 10)}
vertex = sp.expand(7 * f.xreplace({a: x, c: t, d: E+i*x}))
out["affine_rank"] = {name: {h: plane(h, form) for h in (0, 6, 12)}
                      for name, form in [("oblique", F), ("vertex", vertex)]}
print(json.dumps(out, indent=2))
