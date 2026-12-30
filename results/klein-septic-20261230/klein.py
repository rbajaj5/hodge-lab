"""Degree 7 on Coupled Klein. Exact sparse polynomials, quotient tests and finite fields."""

from pathlib import Path
import itertools as it
import hashlib
import json
from functools import lru_cache
from collections import defaultdict
from flint import nmod_mat, fmpz_mat

HERE = Path(__file__).resolve().parent
IP = HERE / "instance.rec"
raw = IP.read_bytes().replace(b"\r\n", b"\n")
assert (
    hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
    == "f80ebc9fff5245ba258e6cd9fa1f601060ffc616"
)
record = dict(
    line.split(": ", 1) for line in raw.decode("utf-8").splitlines() if ": " in line
)
assert record["q"] == "1" and record["A"] == "X0**3*Y0**3"
assert (
    record["F"]
    == "X0**5*X1 + 10*X0**3*X2*Y1*Y2/7 + 5*X0*X1**3*Y0*Y1/7 + X0*X2**5 + X1**5*X2 + 15*X1*X2**3*Y0*Y2/7 + Y0**6 + Y1**6 + Y2**6"
)
# Work with integral 7F and target A. Clearing a scalar factor of F is harmless.
F = {
    tuple(map(int, e)): v
    for e, v in [
        ("510000", 7),
        ("301011", 10),
        ("130110", 5),
        ("105000", 7),
        ("051000", 7),
        ("013101", 15),
        ("000600", 7),
        ("000060", 7),
        ("000006", 7),
    ]
}
A = {(3, 0, 0, 3, 0, 0): 1}
W = (1, 9, 11, 0, 0, 0)
V = range(6)
X = [{tuple(int(i == j) for j in V): 1} for i in V]
P = 1009


def weight(e):
    return sum(a * b for a, b in zip(W, e)) % 14


assert all(weight(e) == 0 for e in F)


def add(*parts):
    r = defaultdict(int)
    for p in parts:
        for e, v in p.items():
            r[e] += v
    return {e: v for e, v in r.items() if v}


def scale(p, v):
    return {e: x * v for e, x in p.items() if x * v}


def minus(p, q):
    return add(p, scale(q, -1))


def term(a, b):
    return tuple(x + y for x, y in zip(a, b))


def mul(*parts):
    r = parts[0]
    for p in parts[1:]:
        t = defaultdict(int)
        for e, a in r.items():
            for f, b in p.items():
                t[term(e, f)] += a * b
        r = {e: v for e, v in t.items() if v}
    return r


def diff(p, i):
    return {e[:i] + (e[i] - 1,) + e[i + 1 :]: e[i] * v for e, v in p.items() if e[i]}


@lru_cache(None)
def mon(d, w):
    return [
        tuple(t.count(i) for i in V)
        for t in it.combinations_with_replacement(V, d)
        if sum(W[i] for i in t) % 14 == w % 14
    ]


DF = [diff(F, i) for i in V]


def deriv(N, p):
    return add(*(mul(q, diff(p, i)) for i, q in N.items()))


def div(N):
    return add(*(diff(q, i) for i, q in N.items()))


def bracket(D, N):
    return minus(mul(D, div(N)), deriv(N, D))


def koszul(w):
    return [
        {i: mul({e: 1}, DF[j]), j: mul({e: -1}, DF[i])}
        for i, j in it.combinations(V, 2)
        for e in mon(3, w + W[i] + W[j])
    ]


def matrix(cols, rows, p=P):
    m = nmod_mat(len(rows), len(cols), p) if p else fmpz_mat(len(rows), len(cols))
    for j, pcol in enumerate(cols):
        for e, x in pcol.items():
            m[rows[e], j] = x % p if p else x
    return m


@lru_cache(None)
def exps(n, d):
    return [
        tuple(t.count(i) for i in range(n))
        for t in it.combinations_with_replacement(range(n), d)
    ]


def character(t, source=A):
    """Produce numerator lifts, denominators and unrestricted projected correction bases."""
    w = weight(next(iter(source))) + t
    Ns = []
    Ds = []
    coordinates = []
    for i in V:
        for e in mon(2, t + W[i]):
            # Gauge w_3 free of Y0 multiples, by subtracting a linear Euler field.
            if i == 3 and e[3]:
                continue
            D = mul({e: 1}, DF[i])
            N = {i: mul(source, {e: 1})}
            coordinates.append([i, list(e)])
            assert deriv(N, F) == mul(source, D)
            Ns.append(N)
            Ds.append(D)
    Ks = koszul(w)
    assert not any(deriv(k, F) for k in Ks)
    Qs = [mul(F, {e: 1}) for e in mon(8, w + t)]
    rows = {e: i for i, e in enumerate(mon(14, w + t))}
    return Ns, Ds, Ks, Qs, rows, coordinates


def build(t, drop):
    """Relax z_i*k_a to independent variables, retaining every z_i*z_j."""
    Ns, Ds, Ks, Qs, rows, coords = character(t)
    idx = [j for j in range(len(Ns)) if j not in drop]
    B = [bracket(Ds[i], k) for i in idx for k in Ks] + Qs
    C = {}
    for i, j in it.combinations_with_replacement(idx, 2):
        C[i, j] = add(bracket(Ds[i], Ns[j]), bracket(Ds[j], Ns[i]) if i != j else {})
    return idx, rows, B, C


def force(t, eq):
    """Certify explicit quadratic consequences by stacking rows over both fields."""
    # Extra rows have zero entries in all nuisance columns.
    idx, rows, B, C = build(t, set())
    n = len(rows)
    with_rows = rows.copy()
    probe = {k: col.copy() for k, col in C.items()}
    for i, q in enumerate(eq):
        with_rows[i] = n + i
        for k, v in q.items():
            probe[k][i] = v
    base = B + list(C.values())
    augmented = B + list(probe.values())
    r = matrix(base, rows).rank()
    s = matrix(augmented, with_rows).rank()
    rq = matrix(base, rows, 0).rank()
    sq = matrix(augmented, with_rows, 0).rank()
    print("force", t, r, s, rq, sq, flush=True)
    assert r == s and rq == sq
    return dict(
        rank_mod=r,
        rank_mod_stacked=s,
        rank_Q=rq,
        rank_Q_stacked=sq,
        forced=[[[i, j, v] for (i, j), v in q.items()] for q in eq],
    )


def span(t, drop, S, d):
    """Use the image complement to force a parameter block to zero."""
    idx, rows, B, C = build(t, drop)
    if S is None:
        S = idx
    # Free quadratic terms outside the chosen block to get a necessary condition on S alone.
    Cblock = {}
    for (i, j), v in C.items():
        if i in S and j in S:
            Cblock[tuple(int(i == k) + int(j == k) for k in S)] = v
        else:
            B.append(v)
    # Equality is essential. A larger Q image could invalidate the obstruction.
    b = matrix(B, rows).rank()
    bq = matrix(B, rows, 0).rank()
    print("nuisance", t, len(idx), len(S), b, bq, flush=True)
    assert bq == b
    m, r = matrix(B + list(Cblock.values()), rows).rref()
    E = [
        {e: int(m[i, j + len(B)]) for j, e in enumerate(Cblock) if m[i, j + len(B)]}
        for i in range(b, r)
    ]
    assert all(not any(m[i, j] for j in range(len(B))) for i in range(b, r))
    tests = []
    for degree in sorted({3, d}):
        H = {e: i for i, e in enumerate(exps(len(S), degree))}
        mac = matrix([mul(eq, {e: 1}) for e in exps(len(S), degree - 2) for eq in E], H)
        rank = mac.rank()
        print(
            "span",
            t,
            "vars",
            len(idx),
            len(S),
            "rels",
            len(E),
            "degree",
            degree,
            "rank",
            rank,
            "rows",
            len(H),
            flush=True,
        )
        tests.append(dict(degree=degree, rows=len(H), columns=mac.ncols(), rank=rank))
    assert rank == len(H)
    return dict(
        active=idx,
        block=S,
        nuisance_columns=len(B),
        rank_mod=b,
        rank_Q=bq,
        quadrics=len(E),
        macaulay=tests,
    )


def run(t):
    coords = character(t)[-1]
    print("class", t, flush=True)
    entry = dict(t=t, coordinates=coords)
    if t == 0:
        entry["forcing"] = force(
            t,
            [
                {(9, 9): 1},
                {(12, 12): 1},
                {(10, 10): 1, (9, 11): 2},
                {(14, 14): 1, (12, 17): 2},
                {(11, 11): 1, (18, 18): 1},
                {(17, 17): 1, (21, 21): 1},
                {(11, 17): 1},
                {(19, 19): 1, (18, 21): 2},
            ],
        )
        for branch, pair, S, d in [
            ("left", [11, 18], [0, 3, 6, 13, 20], 6),
            ("right", [17, 21], [1, 4, 7, 15, 22], 3),
        ]:
            drop = [9, 10, 12, 14, 19] + pair
            entry[branch] = [span(t, drop, S, d), span(t, drop + S, None, 4)]
    elif t == 11:
        drop = [3, 4, 5, 7, 8, 9]
        entry["forcing"] = force(t, [{(i, i): 1} for i in drop])
        entry["tests"] = [span(t, drop, None, 3)]
    else:
        entry["tests"] = [span(t, [], None, 4 if t in (3, 5, 13) else 3)]
    return entry


if __name__ == "__main__":
    import sys, flint

    assert __debug__, "Assertions required"
    cases = [int(x) for x in sys.argv[1:]] or [
        0,
        11,
        1,
        9,
        2,
        3,
        4,
        5,
        6,
        7,
        8,
        10,
        12,
        13,
    ]
    result = dict(
        upstream="8d14c89b7d19f5c8b79a2b813032ac75c409dee9",
        parent="3747ea89b233a83f7298fe6e1b0501ec744af58b",
        input_sha256=hashlib.sha256(raw).hexdigest(),
        python=sys.version.split()[0],
        flint=flint.__version__,
        prime=P,
        weights=W,
    )
    result["characters"] = [run(t) for t in cases]
    if len(sys.argv) == 1:
        (HERE / "pure.json").write_text(
            json.dumps(result, indent=2) + "\n", encoding="utf-8", newline="\n"
        )
