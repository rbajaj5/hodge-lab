"""Mixed character degree-seven tests for the Coupled Klein target."""

import sys

sys.dont_write_bytecode = True
import itertools as it
import json
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "klein-septic-20261230"))
from klein import character, bracket, mon, koszul, F, mul, add, matrix, exps, P

cached = lru_cache(None)
ch = cached(character)
ks = cached(koszul)


@cached
def base(t, e):
    Ds = ch(t)[1]
    Ks = ks((e - t + 3) % 14)
    return [[bracket(d, k) for k in Ks] for d in Ds]


@cached
def ccol(t, i, u, j):
    return add(
        bracket(ch(t)[1][i], ch(u)[0][j]),
        bracket(ch(u)[1][j], ch(t)[0][i]) if (t, i) != (u, j) else {},
    )


def rows_for(e):
    return {m: i for i, m in enumerate(mon(14, 3 + e))}


from math import gcd
from flint import fmpz_mat
import flint

OFF = (3, 4, 5, 7, 8, 9)
Y0 = (0, 3, 6, 13, 20)


def primitive(m, i, start):
    a = [int(m[i, j]) for j in range(start, m.ncols())]
    g = gcd(*a)
    assert g
    return [x // g for x in a]


SUPPORT = (0, 1, 9, 11)
INDICES = {0: Y0, **{t: (0, 1, 2, 6, 10) for t in SUPPORT[1:]}}
J = list(it.combinations_with_replacement(range(5), 2))
H = list(it.combinations_with_replacement(range(5), 3))


def proj(B, C, e):
    """Exact rational projection. Keep independent primitive rows on C."""
    rows = rows_for(e)
    b = matrix(B, rows, 0).rank()
    m, den, r = matrix(B + C, rows, 0).rref()
    assert all(not any(m[i, j] for j in range(len(B))) for i in range(b, r))
    T = fmpz_mat([primitive(m, i, len(B)) for i in range(b, r)])
    return T, dict(
        output=(e + 3) % 14,
        nuisance=len(B),
        retained=len(C),
        rank_B=b,
        rank_all=r,
        residual=T.nrows(),
    )


def cols(t, e):
    return [k for i in INDICES[t] for k in base(t, e)[i]]


def ff(e):
    return [mul(F, {m: 1}) for m in mon(8, 3 + e)]


def sq(t):
    return [
        ccol(t, i, t, j) for i, j in it.combinations_with_replacement(INDICES[t], 2)
    ]


def summands(s, e):
    return [
        (i, j)
        for i, j in it.combinations_with_replacement(s, 2)
        if (i + j - e) % 14 == 0
    ]


def spans(E, labels, top):
    forms = [
        {
            tuple(h.count(i) for i in range(5)): int(E[r, j])
            for j, h in enumerate(labels)
            if E[r, j]
        }
        for r in range(E.nrows())
    ]
    out = []
    for d in range(len(labels[0]), top + 1):
        rows = {e: i for i, e in enumerate(exps(5, d))}
        mac = matrix(
            [mul(eq, {f: 1}) for eq in forms for f in exps(5, d - len(labels[0]))],
            rows,
            0,
        )
        rank = mac.rank()
        out.append(
            dict(degree=d, monomials=len(rows), products=mac.ncols(), rank_Q=rank)
        )
    return out


def direct(t, s):
    e = 2 * t % 14
    assert summands(s, e) == [(t, t)]
    B = ff(e) + [k for u in s for k in cols(u, e)]
    T, report = proj(B, sq(t), e)
    return dict(
        t=t, support=s, projection=report, spans=spans(T, J, 3 if t in (9, 11) else 6)
    )


def compatible():
    # Weight labels omit the 3 from A. Variables x for Y0, y for X0.
    assert summands((0, 1), 0) == [(0, 0)] and not summands((0, 1), 13)
    T, rt = proj(ff(0) + cols(0, 0), cols(1, 0) + sq(0), 0)
    U, ru = proj(ff(13) + cols(1, 13), cols(0, 13), 13)
    # Shared correction K has weight 2 in both systems.
    L = len(ks(2))
    assert T.ncols() == 5 * L + 15 and U.ncols() == 5 * L
    assert L == 58
    cols0 = 25 * L
    rows = 5 * (T.nrows() + U.nrows())
    M = fmpz_mat(rows, cols0 + len(H))
    # Multiply the T equations by x_i, the U equations by y_j.
    # Column (5*i+j)*L+a represents the same x_i y_j k_a in both.
    for row in range(T.nrows()):
        for col in range(T.ncols()):
            a = T[row, col]
            if a:
                for i in range(5):
                    k = (
                        i * 5 * L + col
                        if col < 5 * L
                        else cols0 + H.index(tuple(sorted((i, *J[col - 5 * L]))))
                    )
                    M[row * 5 + i, k] = a
    for row in range(U.nrows()):
        for col in range(U.ncols()):
            a = U[row, col]
            if a:
                for j in range(5):
                    M[T.nrows() * 5 + row * 5 + j, (col // L * 5 + j) * L + col % L] = a
    N, d, r = M.rref()
    b = sum(any(N[i, j] for j in range(cols0)) for i in range(r))
    assert all(not any(N[i, j] for j in range(cols0)) for i in range(b, r))
    E = fmpz_mat([primitive(N, i, cols0) for i in range(b, r)])
    tests = spans(E, H, 5)
    assert tests[-1]["rank_Q"] == 126
    return dict(
        T=rt,
        U=ru,
        shared_weight=2,
        shared_fields=L,
        equations=rows,
        shared_columns=cols0,
        rank_shared_Q=b,
        rank_full_Q=r,
        cubics=E.nrows(),
        spans=tests,
        cubic_columns=H,
        primitive_rows=[[int(x) for x in row] for row in E.tolist()],
    )


if __name__ == "__main__":
    assert __debug__
    for t in SUPPORT:
        # Confirm the linear factor and diagonal multiplier in every component.
        letter = 3 if t == 0 else (1, 9, 11).index(t)
        expected = [
            [i, [int(j == i) + int(j == letter) for j in range(6)]]
            for i in (0, 1, 2, 4, 5)
        ]
        assert [ch(t)[-1][i] for i in INDICES[t]] == expected
    results = [direct(t, SUPPORT) for t in (9, 11)]
    assert all(q["spans"][-1]["rank_Q"] == 35 for q in results)
    exploratory = [direct(t, (0, 1)) for t in (0, 1)]
    value = dict(
        upstream="8d14c89b7d19f5c8b79a2b813032ac75c409dee9",
        parent="7582c6e1766ea18569952aa11aedf784b2994dba",
        python=sys.version.split()[0],
        flint=flint.__version__,
        direct=results,
        insufficient=exploratory,
        compatibility=compatible(),
    )
    print(json.dumps(value, indent=2))
