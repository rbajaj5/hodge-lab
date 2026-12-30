"""Small bidegree tests on exactly the remaining four-weight supports."""

import json
from itertools import combinations, combinations_with_replacement, product
from functools import lru_cache
from pathlib import Path
from opposite import A, I, P, W, basis, blob, columns, fields, g, jac
from check116 import mons, nmod_mat, x

HERE = Path(__file__).resolve().parent
CAP = 1400
LIMIT = 3800


@lru_cache(None)
def left(e):
    J = jac(14, e)
    M = columns(J, 14, e)
    Z, n = M.transpose().nullspace()
    L = Z.transpose()
    k = sum(len(basis(4, e + W[i] + W[j])) for i, j in combinations(I, 2))
    assert M.nrows() - n == len(J) - k == M.rank()
    assert L.rank() == n and (L * M).rank() == 0
    return L, len(J) - k


@lru_cache(None)
def mats(t, u, dt, du):
    e = (t + u + 3) % 14
    L, jrank = left(e)

    def coords(w, diagonal):
        seq = fields(w)
        if diagonal:
            assert w in (1, 9, 11)
            return [seq[i] for i in (0, 1, 2, 6, 10)]
        return seq

    a, b = coords(t, dt), coords(u, du)
    # Divide the full cross term by the unit 2.
    H = [A * m * n * g[i].diff(x[j]) for i, m in a for j, n in b]
    R, r = (L * columns(H, 14, e)).rref()
    return R, r, jrank, len(a), len(b)


def products(R, r, n, m, d1, d2):
    targets = {a + b: i for i, (a, b) in enumerate(product(mons(n, d1), mons(m, d2)))}
    factors = [a + b for a, b in product(mons(n, d1 - 1), mons(m, d2 - 1))]
    base = [a + b for a, b in product(mons(n, 1), mons(m, 1))]
    if (
        len(targets) > CAP
        or len(factors) * r > LIMIT
        or len(factors) * r < len(targets)
    ):
        return None
    M = nmod_mat(len(factors) * r, len(targets), P)
    for i, f in enumerate(factors):
        for j, b in enumerate(base):
            col = targets[tuple(a + c for a, c in zip(f, b))]
            for k in range(r):
                if R[k, j]:
                    M[i * r + k, col] = R[k, j]
    return dict(degree=[d1, d2], rows=M.nrows(), cols=M.ncols(), rank=M.rank())


@lru_cache(None)
def test(t, u, dt, du):
    R, r, j, n, m = mats(t, u, dt, du)
    tests = [dict(degree=[1, 1], rows=r, cols=n * m, rank=r)]
    for a, b in [(2, 1), (1, 2), (2, 2)]:
        if tests[-1]["rank"] == tests[-1]["cols"]:
            break
        result = products(R, r, n, m, a, b)
        if result:
            tests.append(result)
    ok = tests[-1]["rank"] == tests[-1]["cols"]
    return dict(
        weights=[t, u],
        diagonal=[dt, du],
        sizes=[n, m],
        J14_rank=j,
        output=(t + u + 3) % 14,
        tests=tests,
        excluded=ok,
    )


@lru_cache(None)
def diagonal(t):
    c = [fields(t)[i] for i in [0, 1, 2, 6, 10]]
    H = [
        (1 + int(i != j)) * A * m * n * g[i].diff(x[j])
        for (i, m), (j, n) in combinations_with_replacement(c, 2)
    ]
    L, rank = left((2 * t + 3) % 14)
    E, h = (L * columns(H, 14, (2 * t + 3) % 14)).rref()
    assert h == 3
    return E, h, rank


@lru_cache(None)
def enhance(t, u, dt, du):
    assert dt and not du
    R, r, j, n, m = mats(t, u, dt, du)
    D, h, w = diagonal(t)
    tests = []
    for a, b in [(2, 1), (3, 1), (4, 1), (5, 1), (2, 2), (3, 2)]:
        N = len(mons(n, a)) * len(mons(m, b))
        rows = r * len(mons(n, a - 1)) * len(mons(m, b - 1)) + h * len(
            mons(n, a - 2)
        ) * len(mons(m, b))
        if N > CAP or rows > LIMIT or rows < N:
            continue
        H = {v + q: i for i, (v, q) in enumerate(product(mons(n, a), mons(m, b)))}
        M = nmod_mat(rows, N, P)
        offset = 0
        for A0, r0, d1, d2 in ((R, r, 1, 1), (D, h, 2, 0)):
            base = [v + q for v, q in product(mons(n, d1), mons(m, d2))]
            for x, y in product(mons(n, a - d1), mons(m, b - d2)):
                for j0, v in enumerate(base):
                    k = H[tuple(i + l for i, l in zip(x + y, v))]
                    for i0 in range(r0):
                        M[offset + i0, k] = A0[i0, j0]
                offset += r0
        assert offset == rows
        rank = M.rank()
        tests.append(dict(degree=[a, b], rows=rows, cols=N, rank=rank))
        if rank == N:
            break
    print("diagonal", t, u, [(v["rank"], v["cols"]) for v in tests], flush=True)
    return dict(
        weights=[t, u],
        diagonal=[dt, du],
        sizes=[n, m],
        J14_rank=j,
        output=(t + u + 3) % 14,
        self_output=(2 * t + 3) % 14,
        self_J14_rank=w,
        self_quadrics=h,
        tests=tests,
        excluded=bool(tests and tests[-1]["rank"] == tests[-1]["cols"]),
    )


def triangle(weights):
    # All three cross weights are unique in the support.
    sizes = [len(fields(t)) for t in weights]
    blocks = []
    for i, j, k in ((0, 1, 2), (0, 2, 1), (1, 2, 0)):
        R, r, jr, n, m = mats(weights[i], weights[j], False, False)
        blocks.append((i, j, k, R, r))
    H = {u: l for l, u in enumerate(product(*(range(a) for a in sizes)))}
    rows = sum(sizes[k] * r for i, j, k, R, r in blocks)
    assert rows <= LIMIT and len(H) <= CAP
    M = nmod_mat(rows, len(H), P)
    b = 0
    for i, j, k, R, r in blocks:
        for z in range(sizes[k]):
            for idx, col in H.items():
                if idx[k] != z:
                    continue
                for l in range(r):
                    M[b + l, col] = R[l, idx[i] * sizes[j] + idx[j]]
            b += r
    assert b == rows
    rank = M.rank()
    print("triangle", weights, rank, len(H), flush=True)
    tests = [dict(degree=[1, 1, 1], rows=rows, cols=len(H), rank=rank)]
    Z, q = M.nullspace()
    assert q == len(H) - rank
    for i, n in sorted(enumerate(sizes), key=lambda p: p[1]):
        # Dual of degree two at coordinate i. Slices must agree on overlaps.
        d = len(H) // n
        r0 = n * (n - 1) // 2 * d
        if r0 > LIMIT or n * q > CAP:
            continue
        R = nmod_mat(r0, n * q, P)
        offset = 0
        for u, v in combinations(range(n), 2):
            for idx, a in H.items():
                if idx[i] != u:
                    continue
                b = H[idx[:i] + (v,) + idx[i + 1 :]]
                for j in range(q):
                    R[offset, u * q + j] = Z[b, j]
                    R[offset, v * q + j] = -Z[a, j]
                offset += 1
        assert offset == r0
        achieved = R.rank()
        print("overlap", i, achieved, n * q, flush=True)
        tests.append(
            dict(
                degree=[1 + int(t == i) for t in range(3)],
                dual=True,
                rows=r0,
                cols=n * q,
                rank=achieved,
            )
        )

        for power in range(3, 6):
            if achieved == R.ncols():
                break
            T, y = R.nullspace()
            prior = R.ncols() // n
            if prior * n * (n - 1) // 2 > LIMIT or n * y > CAP:
                break
            R = nmod_mat(prior * n * (n - 1) // 2, n * y, P)
            for k, (u, v) in enumerate(combinations(range(n), 2)):
                for s in range(prior):
                    for j in range(y):
                        R[k * prior + s, u * y + j] = T[v * prior + s, j]
                        R[k * prior + s, v * y + j] = -T[u * prior + s, j]
            achieved = R.rank()
            print("prolong", i, power, achieved, n * y, flush=True)
            tests.append(
                dict(
                    degree=[power if t == i else 1 for t in range(3)],
                    dual=True,
                    rows=R.nrows(),
                    cols=n * y,
                    rank=achieved,
                )
            )
        if achieved == R.ncols():
            break
    return dict(
        weights=weights,
        sizes=sizes,
        tests=tests,
        excluded=tests[-1]["rank"] == tests[-1]["cols"],
    )


def run():
    data = json.loads((HERE / "mixed.json").read_text(encoding="utf-8"))
    results = []
    for S in data["remaining_four_sets"]:
        sums = [(a + b) % 14 for a, b in combinations_with_replacement(S, 2)]
        pairs = [(a, b) for a, b in combinations(S, 2) if sums.count((a + b) % 14) == 1]
        diag = {t for t in S if t in (1, 9, 11) and sums.count(2 * t % 14) == 1}
        pairs.sort(key=lambda p: len(fields(p[0])) * len(fields(p[1])))
        record = []
        for a, b in pairs:
            h = test(a, b, a in diag, b in diag)
            record.append(h)
            print(S, a, b, [(v["rank"], v["cols"]) for v in h["tests"]], flush=True)
            if h["excluded"]:
                break
            if (a in diag) != (b in diag):
                t, u = (a, b) if a in diag else (b, a)
                h = enhance(t, u, True, False)
                record.append(h)
                if h["excluded"]:
                    break
        if not record[-1]["excluded"]:
            for W3 in combinations(S, 3):
                if not set(W3).intersection(diag) and all(
                    p in pairs for p in combinations(W3, 2)
                ):
                    record.append(triangle(W3))
                    if record[-1]["excluded"]:
                        break
        results.append(
            dict(support=S, blocks=record, excluded=any(v["excluded"] for v in record))
        )
    return dict(
        blob=blob,
        prime=P,
        max_rows=LIMIT,
        max_columns=CAP,
        results=results,
        remaining=[r["support"] for r in results if not r["excluded"]],
    )


if __name__ == "__main__":
    assert __debug__
    result = run()
    print("remaining", result["remaining"])
    (HERE / "mixed_four.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8", newline="\n"
    )
