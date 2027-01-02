"""Controls for the two refinements in weight eleven. See doublets.md."""

import json
from doublets import (
    fields,
    project,
    tangent,
    system,
    quotient,
    tail,
    cwr,
    mons,
    P,
    nmod_mat,
    shared,
)

assert __debug__


def ranks(H):
    T, D, r = H.rref()
    assert D
    n = 5
    V = mons(n, 4)
    ind = {m: i for i, m in enumerate(V)}
    d = 2 if H.ncols() == 15 else 3
    f = mons(n, 4 - d)
    Z = nmod_mat(len(f) * r, len(V), P)
    assert T.ncols() == len(mons(n, d))
    for i, h in enumerate(f):
        for j, b in enumerate(mons(n, d)):
            k = ind[tuple(c1 + c2 for c1, c2 in zip(h, b))]
            for a in range(r):
                Z[i * r + a, k] = int(T[a, j]) % P
    return dict(relations=r, quartic_rank=Z.rank())


def sub(Q, pairs, group):
    return ranks(tail(Q, [pairs.index(p) for p in cwr(group, 2)]))


def control():
    C, _ = fields(11)
    Q, pairs, r = project(11, C)
    B = list(range(0, 15, 3))
    results = {"prime": P, "Y0_unrestricted": sub(Q, pairs, B)}
    ker, _ = tangent(11)
    rows, fs, J, pairs, V = system(11, C, ker)
    Q, r = quotient(fs + sum(J, []), V, rows)
    results["Y0_tangent"] = sub(Q, pairs, B)
    C = [c for i, c in enumerate(C) if i % 3]
    rows, fs, J, pairs, V = system(11, C, ker)
    Q, r = quotient(fs + sum(J, []), V, rows)
    for j in range(2):
        tag = f"Y{j + 1}"
        B = list(range(j, 10, 2))
        results[tag + "_separate"] = sub(Q, pairs, B)
        v = shared(11, C, ker, B)["test"]
        results[tag + "_shared"] = dict(
            relations=v["relations"], quartic_rank=v["full_rank"]
        )
    assert [v["quartic_rank"] for k, v in results.items() if k != "prime"] == [
        54,
        70,
    ] * 3
    return results


if __name__ == "__main__":
    print(json.dumps(control(), indent=2))
