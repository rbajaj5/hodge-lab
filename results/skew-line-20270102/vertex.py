"""Symbolic checks for vertex.md. Python 3.11, SymPy 1.14, assertions enabled."""
import json
import sympy as sp

assert __debug__
t, u, z, s = sp.symbols("t u z s")
f = t**6 + z*t + s


def coeff(poly, j):
    return sp.expand(poly).coeff(t, j)


def rem(poly, modulus=f):
    return sp.rem(poly, modulus, t)


def order(poly):
    terms = sp.Poly(poly, s, z, u, t).terms()
    return min((i+4*j+h for (i, j, h, _), c in terms if c), default=999)


def check(r):
    U = t**(2-r)*(t-u)**r
    H = U**6
    W = U**5
    A = [rem(H*t**j) for j in range(6)]
    B = [rem(-sp.quo(H*t**j, f, t)) for j in range(6)]
    assert order(coeff(A[2], 2) - s**2) >= 3
    assert all(order(coeff(A[j], 2)) >= 5 for j in (0, 1))
    assert all(order(b) >= 1 for b in B)
    assert all(order(coeff(rem(b, U), 1) - (2*s if j == 1 else 0)) >= 2
               for j, b in enumerate(B))
    M = sp.Matrix([[coeff(A[j], i) for j in (0, 1)] for i in (2, 3)])
    assert M.subs(u, 0).det() == z**4
    alpha, beta = (coeff(rem(f, U), j) for j in (1, 0))
    K = sp.quo(f, U, t).subs(u, 1)
    roots = [0] if r == 0 else ([0, 1] if r == 1 else [1])
    values = [int(K.subs(t, i)) for i in roots]
    assert values == [[0], [1, 5], [15]][r]
    c = [coeff(W.subs(u, 1), 10-j) for j in range(11)]
    Z = z-c[5]*u**5
    S = s-(c[6]-c[1]*c[5])*u**6
    R = rem(W)
    assert sp.expand(coeff(R, 5) + Z) == 0
    assert sp.expand(coeff(R, 4) + S + c[1]*u*Z) == 0
    for j in range(3):
        assert sp.expand(coeff(rem(t**j*R), 5) - coeff(R, 5-j)) == 0
    if not r:
        assert sp.expand(R+t**4*s+t**5*z) == 0
    sub = {s: s-S, z: z-Z}
    kappa = coeff(R.subs(sub), 3).subs(u, 1)
    assert kappa == [0, -15, -11880][r]
    D = sp.Matrix([[coeff(A[j].subs(sub).subs(u, 1), i) for j in (0, 1)] for i in (4, 5)])
    assert (D.det() != 0) == (r != 0)
    return dict(r=r, alpha=str(alpha), beta=str(beta), K_at_unit_roots=values,
                S=str(S), Z=str(Z), kappa=int(kappa),
                matrix=[[int(v) for v in row] for row in D.tolist()], determinant=int(D.det()))


if __name__ == "__main__":
    print(json.dumps([check(r) for r in range(3)], indent=2))
