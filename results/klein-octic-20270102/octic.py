"""Pure octic denominators on Coupled Klein. Run with Python 3.11 and assertions on."""

import json
import sys
from functools import lru_cache
from hashlib import sha1
from itertools import combinations, combinations_with_replacement
from pathlib import Path

from flint import nmod_mat
from sympy import ZZ, ring, sympify

P = 1009
R, *x = ring("X0,X1,X2,Y0,Y1,Y2", ZZ)
W = (1, 9, 11, 0, 0, 0)
I = range(6)

from collections import defaultdict
from heapq import heappop, heappush
from math import gcd, lcm

from flint import ctx, fmpq, fmpz_mat

assert __debug__
ctx.threads = 1
root = Path(__file__).resolve().parent
path = root / "instance.rec"
if not path.exists():
    path = root.parent / "klein-septic-20261230" / "instance.rec"
data = path.read_bytes().replace(b"\r\n", b"\n")
blob = sha1(b"blob %d\0" % len(data) + data).hexdigest()
assert blob == "f80ebc9fff5245ba258e6cd9fa1f601060ffc616"
rec = dict(s.split(": ", 1) for s in data.decode("utf-8").splitlines() if ": " in s)
assert rec["q"] == "1"
F = R.from_expr(7 * sympify(rec["F"]))
A = R.from_expr(sympify(rec["A"]))
assert A == x[0] ** 3 * x[3] ** 3
g = [F.diff(v) for v in x]
for i, j in enumerate((2, 0, 1, 3, 4, 5)):
    assert all(int(a) % 5 == 0 for a in (g[i] - 2 * x[j] ** 5).values())


@lru_cache(None)
def mons(n, d):
    return tuple(
        tuple(u.count(i) for i in range(n))
        for u in combinations_with_replacement(range(n), d)
    )


@lru_cache(None)
def basis(d, t):
    return tuple(
        R.term_new(e, ZZ.one)
        for e in mons(6, d)
        if (sum(a * b for a, b in zip(W, e)) - t) % 14 == 0
    )


def columns(polys, d, t):
    positions = {next(iter(m)): i for i, m in enumerate(basis(d, t))}
    result = nmod_mat(len(positions), len(polys), P)
    for j, f in enumerate(polys):
        for e, a in f.items():
            result[positions[e], j] = int(a) % P
    return result


def jac(d, t):
    return [v * m for i, v in enumerate(g) for m in basis(d - 5, t + W[i])]


def coord(t):
    return [
        (i, m) for i in I for m in basis(3, t + W[i]) if i != 3 or next(iter(m))[3] == 0
    ]


def kos(t):
    return [(i, j, m) for i, j in combinations(I, 2) for m in basis(4, t + W[i] + W[j])]


def kparts(D, K):
    grad = [D.diff(v) for v in x]
    return [
        g[j] * (D * m.diff(x[i]) - m * grad[i])
        - g[i] * (D * m.diff(x[j]) - m * grad[j])
        for i, j, m in K
    ]


def polar(c, d):
    i, m = c
    j, n = d
    f = m * g[i]
    return f * (A * n).diff(x[j]) - A * n * f.diff(x[j])


def colon(t):
    """Nonzero minors over F_1009 lower bound the rational ranks."""
    b = jac(8, t)
    c = jac(14, t + 3)
    assert columns(b, 8, t).rank() == len(b)
    r = columns(c, 14, t + 3).rank()
    s = columns(c + [A * m for m in basis(8, t)], 14, t + 3).rank()
    assert len(c) - r == len(kos(t + 3))
    assert len(basis(8, t)) - (s - r) == len(b)
    assert len(coord(t)) == len(b) - len(basis(2, t))
    return dict(
        weight=t,
        source=len(basis(8, t)),
        J8=len(b),
        J14=r,
        extended=s,
        koszul=len(c) - r,
        coordinates=len(coord(t)),
    )


def reduce(polys, rows):
    """Column echelon over Q by sparse, primitive integer elimination."""
    heap = []
    Q = {}
    I = defaultdict(set)
    for j, h in enumerate(polys):
        if not h:
            continue
        a = Q[j] = {rows[m]: int(v) for m, v in h.items()}
        heappush(heap, (len(a), j))
        for z in a:
            I[z].add(j)
    piv = {}
    while heap:
        n, j = heappop(heap)
        if j not in Q or len(Q[j]) != n:
            continue
        p = Q.pop(j)
        z = min(p, key=lambda z: (len(I[z]), abs(p[z])))
        piv[z] = p
        for a in p:
            I[a].remove(j)
        for e in list(I[z]):
            f = Q.pop(e)
            for a in f:
                I[a].remove(e)
            h = {a: b * p[z] for a, b in f.items()}
            for a, b in p.items():
                c = h.get(a, 0) - b * f[z]
                if c:
                    h[a] = c
                elif a in h:
                    del h[a]
            if not h:
                continue
            d = gcd(*h.values())
            if d > 1:
                h = {a: b // d for a, b in h.items()}
            Q[e] = h
            for a in h:
                I[a].add(e)
            heappush(heap, (len(h), e))

    assert not Q
    return piv


def project(t, C):
    e = (2 * t + 3) % 14
    pairs = list(combinations_with_replacement(range(len(C)), 2))
    K = kos(3 + t)
    fs = [F * m for m in basis(10, e)]
    B = fs + sum([kparts(m * g[i], K) for i, m in C], [])
    V = [polar(C[a], C[b]) + (polar(C[b], C[a]) if a != b else 0) for a, b in pairs]
    rows = {next(iter(u)): i for i, u in enumerate(basis(16, e))}
    Q, r = quotient(B, V, rows)
    return Q, pairs, r


def quotient(B, V, rows):
    """Write the V columns modulo the B columns and clear denominators by row."""
    piv = reduce(B, rows)

    @lru_cache(None)
    def nf(z):
        if z not in piv:
            return {z: fmpq(1)}
        h = defaultdict(fmpq)
        for u, v in piv[z].items():
            if u == z:
                continue
            factor = fmpq(-v, piv[z][z])
            for a, b in nf(u).items():
                h[a] += factor * b
        return {a: b for a, b in h.items() if b}

    E = defaultdict(dict)
    for i, h in enumerate(V):
        for a, v in h.items():
            for b, c in nf(rows[a]).items():
                E[b][i] = E[b].get(i, 0) + int(v) * c
    Q = fmpz_mat(len(E), len(V))
    for i, r in enumerate(E.values()):
        d = lcm(*(int(c.q) for c in r.values()))
        for j, c in r.items():
            Q[i, j] = int(d * c)
    nf.cache_clear()
    return Q, len(piv)


def mac(Q, n, d):
    """Check that multiplying degree d-1 relations by variables fills degree d."""
    M = nmod_mat(
        [[int(Q[i, j]) % P for j in range(Q.ncols())] for i in range(Q.nrows())], P
    )
    T, r = M.rref()
    pairs = mons(n, d - 1)
    t = mons(n, d)
    target = {v: i for i, v in enumerate(t)}
    factors = mons(n, 1)
    S = nmod_mat(len(factors) * r, len(t), P)
    for k, u in enumerate(factors):
        for j, v in enumerate(pairs):
            b = target[tuple(a + c for a, c in zip(u, v))]
            for i in range(r):
                S[k * r + i, b] = T[i, j]
    return S.rank(), len(t)


def cubic(t, C):
    """Multiply the original rows by z_i and identify equal z_i z_j K_l."""
    e = (2 * t + 3) % 14
    n = len(C)
    K = kos(3 + t)
    fs = [F * m for m in basis(10, e)]
    B = [{(i, v): a for v, a in f.items()} for i in range(n) for f in fs]
    BP = [kparts(m * g[i], K) for i, m in C]
    for i, j in combinations_with_replacement(range(n), 2):
        for l in range(len(K)):
            h = {(i, v): a for v, a in BP[j][l].items()}
            if i != j:
                h.update({(j, v): a for v, a in BP[i][l].items()})
            B.append(h)
    V = []
    for abc in combinations_with_replacement(range(n), 3):
        h = {}
        for i in set(abc):
            v = list(abc)
            v.remove(i)
            a, b = v
            f = polar(C[a], C[b]) + (polar(C[b], C[a]) if a != b else 0)
            h.update({(i, v): a for v, a in f.items()})
        V.append(h)
    rows = {key: i for i, key in enumerate(set().union(*(set(f) for f in B + V)))}
    return quotient(B, V, rows)


def solve(t, idx):
    cs = coord(t)
    steps = []
    while idx:
        C = [cs[i] for i in idx]
        Q, pairs, b = project(t, C)
        T, d, r = Q.rref()
        assert d
        rows = [
            [(idx[a], idx[h]) for j, (a, h) in enumerate(pairs) if T[i, j]]
            for i in range(r)
        ]
        singles = [l[0] for l in rows if len(l) == 1]
        sq = [a for a, h in singles if a == h]
        row = dict(active=idx, nuisance_rank=b, quadrics=r, drop=sq)
        steps.append(row)
        if sq:
            idx = [a for a in idx if a not in sq]
            continue
        if t in (3, 13):
            # If z_h is nonzero, all its partners in singleton rows must vanish.
            graph = {i: set() for i in idx}
            for a, j in singles:
                graph[a].add(j)
                graph[j].add(a)
            h = max(idx, key=lambda a: len(graph[a]))
            assert graph[h]
            row.update(
                split=h,
                partners=sorted(graph[h]),
                zero=solve(t, [a for a in idx if a != h]),
                nonzero=solve(t, [a for a in idx if a not in graph[h]]),
            )
            break
        if t in (1, 9, 11):
            j = W.index(t)
            assert all(next(iter(m))[j] for i, m in C)
            row.update(unresolved=True, common_factor=str(x[j]))
            break
        assert len(C) == 5 and t % 2 == 0
        if t == 2:
            assert mac(Q, 5, 3) == (20, 35)
            Q, b = cubic(t, C)
            assert Q.rank() == 33 and mac(Q, 5, 4) == (70, 70)
            row.update(cubic_nuisance_rank=b, cubics=33, full_quartics=70)
        else:
            assert mac(Q, 5, 3) == (35, 35)
            row.update(full_cubics=35)
        break
    return steps


def main():
    groups = {
        "colon": [],
        "even": [2, 4, 6, 8, 10, 12],
        "odd": [3, 5, 7],
        "last": [13],
        "partial": [1, 9, 11],
    }
    assert len(sys.argv) == 2 and sys.argv[1] in groups
    name = sys.argv[1]
    if name == "colon":
        data = [colon(t) for t in range(14)]
    else:
        data = []
        for t in groups[name]:
            C = coord(t)
            data.append(
                dict(
                    weight=t,
                    coordinates=[[i, list(next(iter(m)))] for i, m in C],
                    steps=solve(t, list(range(len(C)))),
                )
            )
    print(
        json.dumps(
            dict(blob=blob, prime=P, group=name, checks=data), separators=(",", ":")
        )
    )


if __name__ == "__main__":
    main()
