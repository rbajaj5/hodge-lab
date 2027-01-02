"""Pure octic weights 1, 9, 11. Run with Python 3.11, python-flint and SymPy."""

import json
import sys
from pathlib import Path
from math import gcd
from itertools import combinations_with_replacement as cwr
from flint import fmpz_mat, nmod_mat

root = Path(__file__).resolve().parent
if not (root / "octic.py").exists():
    sys.path.insert(0, str(root.parent / "klein-octic-20270102"))

from octic import (
    R,
    W,
    F,
    x,
    g,
    P,
    blob,
    basis,
    coord,
    kos,
    kparts,
    polar,
    project,
    quotient,
    mons,
)

assert __debug__


def tail(Q, target):
    """Pure row relations with support on selected columns, in target order."""
    rest = [j for j in range(Q.ncols()) if j not in target]
    T, d, r = fmpz_mat(
        [[Q[i, j] for j in rest + target] for i in range(Q.nrows())]
    ).rref()
    assert d
    H = [
        [T[i, j] for j in range(len(rest), T.ncols())]
        for i in range(r)
        if not any(T[i, j] for j in range(len(rest)))
    ]
    return fmpz_mat(H) if H else fmpz_mat(0, len(target))


def span(E, n, degree, d):
    """Full minor over F_P of degree d multiples, after rational projection."""
    T, D, r = E.rref()
    assert D and r
    V = mons(n, d)
    ind = {m: i for i, m in enumerate(V)}
    f = mons(n, d - degree)
    Z = nmod_mat(len(f) * r, len(V), P)
    assert T.ncols() == len(mons(n, degree))
    for i, h in enumerate(f):
        for j, b in enumerate(mons(n, degree)):
            k = ind[tuple(c1 + c2 for c1, c2 in zip(h, b))]
            for a in range(r):
                Z[i * r + a, k] = int(T[a, j]) % P
    assert Z.rank() == len(V)
    return dict(
        variables=n, relation_degree=degree, relations=r, degree=d, full_rank=len(V)
    )


def kernel(Q):
    """Basis for the rational nullspace, one primitive row per vector."""
    V, r = Q.nullspace()
    assert Q.rank() + r == Q.ncols()
    rows = [[int(V[j, i]) for j in range(Q.ncols())] for i in range(r)]
    rows = [[a // gcd(*row) for a in row] for row in rows]
    B = fmpz_mat(rows)
    assert B.rank() == r and not (Q * B.transpose()).rank()
    return rows


def fields(t):
    """The 24-coordinate envelope after the earlier common-factor step."""
    L = x[W.index(t)]
    C = [(i, m) for i, m in coord(t) if next(iter(m))[W.index(t)]]
    diag = [(i, L * x[i] * x[j]) for i in (0, 1, 2, 4, 5) for j in (3, 4, 5)]
    sq = lambda i, j: (3 + i, L * x[3 + j] ** 2)
    doublets = [(sq(i, j), sq(j, i)) for i, j in ((0, 1), (0, 2), (1, 2))]
    mixed = [
        (3 + i, L * x[3 + j] * x[3 + k])
        for i, j, k in ((0, 1, 2), (1, 0, 2), (2, 0, 1))
    ]
    off = sum((list(duo) for duo in doublets), []) + mixed
    assert len(C) == 24 and sorted(C, key=str) == sorted(diag + off, key=str)
    return diag, off


def branches(t, diag, off):
    """Verify the small quadrics forcing at most one active doublet."""
    Q, pairs, r = project(t, diag + off)
    test = []

    def add(*terms):
        z = [0] * len(pairs)
        for a, b, v in terms:
            z[pairs.index((15 + a, 15 + b))] = v
        test.append(z)

    for a, b, c in ((0, 2, 6), (1, 4, 7), (3, 5, 8)):
        add((a, c, 1))
        add((a, b, 2), (c, c, 1))
    for a, b in ((0, 5), (2, 4), (1, 3)):
        add((a, b, 1))
    for i in (0, 2, 4):
        if i == 0 and t != 11:
            add((0, 0, 1))
            add((1, 1, 1))
        else:
            add((i, i, 1), (i + 1, i + 1, 1))
    assert fmpz_mat(Q.tolist() + test).rank() == Q.rank()
    return dict(nuisance_rank=r, quadrics=Q.rank(), verified=len(test))


def branch(t, C, d):
    """Assume the last two coefficients nonzero, divide their linear multiples."""
    Q, pairs, r = project(t, C)
    eq = []
    for j in (15, 16):
        ids = [pairs.index(tuple(sorted((i, j)))) for i in range(17)]
        eq += tail(Q, ids).tolist()
    M = kernel(fmpz_mat(eq))
    n = len(M)
    K = kos(3 + t)
    e = 2 * t + 3
    B = [F * m for m in basis(10, e)]
    D = [sum((a * m * g[i] for a, (i, m) in zip(row, C)), R.zero) for row in M]
    B += sum([kparts(h, K) for h in D], [])
    V = [polar(c, b) + (polar(b, c) if c != b else 0) for c, b in cwr(C, 2)]
    E = [
        sum(
            (
                v * (M[i][a] * M[j][b] + (M[i][b] * M[j][a] if i != j else 0))
                for v, (a, b) in zip(V, pairs)
            ),
            R.zero,
        )
        for i, j in cwr(range(n), 2)
    ]
    rows = {next(iter(u)): i for i, u in enumerate(basis(16, e))}
    H, rank = quotient(B, E, rows)
    return dict(
        nuisance_rank=r,
        quadrics=Q.rank(),
        linear_rank=17 - n,
        reduced_nuisance=rank,
        test=span(H, n, 2, d),
    )


def pure(Q, pairs, group, d):
    ids = [pairs.index(p) for p in cwr(group, 2)]
    return span(tail(Q, ids), len(group), 2, d)


def tangent(t):
    """Koszul field coefficients with K_2 = 0 modulo (X2,G)."""
    assert t == 11
    k = 2
    K = kos(t + 3)
    fs = [F * m for m in basis(3, 2 * t + 3) if not next(iter(m))[k]]
    h = [m * (g[j] if i == k else -g[i] if j == k else R.zero) for i, j, m in K] + fs
    exps = sorted(a for a in set().union(*(set(f) for f in h)) if a[k] == 0)
    H = fmpz_mat([[int(f.get(a, 0)) for f in h] for a in exps])
    rows = kernel(H)
    ker = [[(j, a) for j, a in enumerate(row[: len(K)]) if a] for row in rows]
    assert fmpz_mat([row[: len(K)] for row in rows]).rank() == len(ker)
    return ker, dict(koszul=len(K), auxiliary=len(fs), kernel=len(ker))


def system(t, C, ker):
    K = kos(t + 3)
    rows = {next(iter(u)): i for i, u in enumerate(basis(16, 2 * t + 3))}
    fs = [F * m for m in basis(10, 2 * t + 3)]
    J = []
    for i, m in C:
        raw = kparts(m * g[i], K)
        J.append([sum((raw[j] * a for j, a in row), R.zero) for row in ker])
    pairs = list(cwr(range(len(C)), 2))
    V = [polar(C[a], C[b]) + (polar(C[b], C[a]) if a != b else 0) for a, b in pairs]
    return rows, fs, J, pairs, V


def shared(t, C, ker, group):
    """Eliminate outside products, then share within the remaining five."""
    rows, fs, J, pairs, V = system(t, C, ker)
    outside = [i for i in range(len(C)) if i not in group]
    U = (
        fs
        + [p for i in outside for p in J[i]]
        + [v for (i, j), v in zip(pairs, V) if i in outside or j in outside]
    )
    H = [p for i in group for p in J[i]] + [
        v for (i, j), v in zip(pairs, V) if i in group and j in group
    ]
    Q, b = quotient(U, H, rows)
    v = len(ker)
    aux = [
        {i: int(Q[i, j]) for i in range(Q.nrows()) if Q[i, j]} for j in range(Q.ncols())
    ]
    n = len(group)
    V0 = aux[n * v :]
    P0 = aux[: n * v]
    BM = []
    VM = []
    pts = list(cwr(range(n), 2))
    for i, j in pts:
        for k in range(v):
            h = {(i, u): a for u, a in P0[j * v + k].items()}
            if i != j:
                h.update({(j, u): a for u, a in P0[i * v + k].items()})
            BM.append(h)
    for abc in cwr(range(n), 3):
        h = {}
        for i in set(abc):
            ij = list(abc)
            ij.remove(i)
            h.update({(i, u): a for u, a in V0[pts.index(tuple(ij))].items()})
        VM.append(h)
    rows = {(i, j): i * Q.nrows() + j for i in range(n) for j in range(Q.nrows())}
    Q, r = quotient(BM, VM, rows)
    return dict(outside_rank=b, shared_rank=r, test=span(Q, n, 3, 4))


def check(t):
    C, off = fields(t)
    data = dict(weight=t, initial=branches(t, C, off), doublets={})
    for i, name in enumerate(("01", "02", "12")):
        if not i and t != 11:
            continue
        data["doublets"][name] = branch(
            t, C + off[2 * i : 2 * i + 2], 5 if i < 2 and t == 11 else 3
        )
    if t != 11:
        Q, p, r = project(t, C)
        data["diagonal"] = dict(
            nuisance_rank=r,
            quadrics=Q.rank(),
            Y1=pure(Q, p, list(range(1, 15, 3)), 3),
            Y2=pure(Q, p, list(range(2, 15, 3)), 3),
        )
        Q, p, r = project(t, C[::3])
        data["residual"] = dict(nuisance_rank=r, Y0=span(Q, 5, 2, 3))
    else:
        ker, data["tangent"] = tangent(t)
        rows, fs, J, pairs, V = system(t, C, ker)
        Q, r = quotient(fs + sum(J, []), V, rows)
        data["diagonal"] = dict(
            nuisance_rank=r,
            quadrics=Q.rank(),
            Y0=pure(Q, pairs, list(range(0, 15, 3)), 4),
        )
        C = [c for i, c in enumerate(C) if i % 3]
        data["residual"] = {
            f"Y{j + 1}": shared(t, C, ker, list(range(j, 10, 2))) for j in range(2)
        }
    return data


if __name__ == "__main__":
    print(
        json.dumps(
            dict(blob=blob, prime=P, results=[check(t) for t in (1, 9, 11)]), indent=2
        )
    )
