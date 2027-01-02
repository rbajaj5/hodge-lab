"""Fermat family of sixfold lines. Python 3.11 and python-flint. Assertions required."""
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
assert record["id"] == "one-reflection-skew" and record["q"] == "1"
X = sp.symbols("X0 X1 X2 Y0 Y1 Y2")
a, b, c, d, e, y = X
f = sp.expand(sp.sympify(record["F"], locals=dict(zip(map(str, X), X))) - y**6)
assert sp.sympify(record["A"], locals=dict(zip(map(str, X), X))) == a**3*d**3
assert sp.expand(f-sum(v**6 for v in X[:5])-b*d*e*(a**3+b**2*c+a*(d**2-e**2)/7)) == 0

assert blob == "2eb2d72427b8cca49a49029c930fe4aa88b81720"
p, rho = 107, 23
assert (rho**6 + 2) % p == 0
x, t, E, B, D = sp.symbols("x t E B D")
u, v = B, D+E
section = []
for j in [0, b-a, d-rho*a+e]:
    shape = sp.expand(7*f.subs(c, j))
    variables = [a, b, d, e]
    def basis(n):
        return [tuple(m.count(k) for k in range(4)) for m in combinations_with_replacement(range(4), n)]
    deg = {m: i for i, m in enumerate(basis(17))}
    rows = basis(12)
    M = nmod_mat(4*len(rows), len(deg), p)
    for i, var in enumerate(variables):
        parts = sp.Poly(shape.diff(var), *variables, modulus=p).terms()
        for h, w in enumerate(rows):
            for m, coeff in parts:
                M[i*len(rows)+h, deg[tuple(l+r for l, r in zip(w, m))]] = int(coeff) % p
    rank = M.rank()
    assert rank == len(deg) == 1140
    section.append(dict(shift=str(j), rows=M.nrows(), columns=M.ncols(), rank=rank))



def mons(n):
    return [(j, k, n-j-k) for j in range(n+1) for k in range(n-j+1)]


def spans(dividend, divisor, indices, target):
    """Test full row-span in degree D on E=x+2B+3D."""
    def pol(expr):
        return sp.Poly(expr.subs(E, x+2*B+3*D), t, x, B, D, modulus=p)
    rem = pol(dividend).rem(pol(divisor)).as_expr()
    basis = {m: j for j, m in enumerate(mons(target))}
    rows = []
    for j in indices:
        h = sp.Poly(rem.coeff(t, j), x, B, D, modulus=p)
        assert h.is_homogeneous and not h.is_zero
        for m in mons(target - h.total_degree()):
            row = [0] * len(basis)
            for a0, v in h.terms():
                e0 = tuple(r+s for r, s in zip(a0, m))
                row[basis[e0]] = int(v) % p
            rows.append(row)
    rank = nmod_mat(rows, p).rank()
    assert rank == len(basis)
    return dict(degree=target, rows=len(rows), columns=len(basis), rank=rank)


def plane(H):
    """Compute multiplication by x and t on the 60-dimensional affine quotient."""
    g = sp.Poly(F.subs({B: 1, D: 2, E: 3}), x, t, modulus=p).monic()
    assert g.LM().exponents == (5, 0)
    H = sp.Poly(H.subs({B: 1,D: 2,E: 3}), t, modulus=p)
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



# Normal expansion after solving f0=f1=0 through order three.
# The (D,E) Jacobian has determinant 6*rho^6. Work in Q[r]/(r^6+2).
r, l, h = sp.symbols("r l h")
def red(g):
    return sp.rem(sp.expand(g),r**6+2,r)
dd, ee = 0, 0
for j in range(1,4):
    a0=1+l*t
    c0=red(sum(coef*sp.expand(a0**ia*(a0+h)**ib*t**ic*ee**ie*(r*a0+dd)**id0).coeff(h,j)
               for (ia,ib,ic,id0,ie),coef in sp.Poly(f-c**6,a,b,c,d,e).terms() if ie<=j))
    ej = red((c0.coeff(t,1)-5*l*c0.coeff(t,0))*r**5/2)
    dj = red((c0.coeff(t,0)+r*(1+r**2/7)*ej)*r/12)
    dd,ee=dd+dj*h**j,ee+ej*h**j
    part=red(c0+(6*r**5*dj+r*(1+r**2/7)*ej)*a0**5+r*ej*t*a0**4)
    if j<3:
        assert part==0
    else:
        assert sp.expand(part+sp.Rational(45,4)*l**2*t**2*a0**3)==0, part

out = dict(instance_blob=blob, prime=p, rho=rho, sections=section,
           cubic=str(sp.factor(part)), height_plane="E=x+2B+3D",
           affine_N=[1,2,3], projections=[])
for lam in (1,2):
    A=x+lam*t
    F=sp.expand(7*f.xreplace({a:A,b:A+B,d:rho*A+D,e:E,c:t}))
    assert sp.Poly(F.subs({B:0,D:0,E:0})-7*t**6,t,x,modulus=p).is_zero
    for L in (t,t-u,t-v):
        assert not sp.Poly(F.diff(t).subs(t,t-L),x,B,D,E,modulus=p).is_zero
    for L1,L2 in [(t,t),(t-u,t-u),(t-u,t-v),(t,t-u)]:
        U=L1*L2
        out["projections"].append(dict(slope=lam, contact=str(U),
             triple=[spans(F,L1**i*L2**(3-i),(0,1,2),13) for i in range(4)],
             top=spans(sp.expand(U**5),F,(2,4,5),17), affine_rank=plane(U**6)))
print(json.dumps(out,indent=2))
