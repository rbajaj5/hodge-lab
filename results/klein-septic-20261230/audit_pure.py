"""Cross-check pure.json without importing the main construction.

Run python -X utf8 audit_pure.py in this directory after producing pure.json.
An optional argument locates instance.rec and pure.json together.
"""

import json
from itertools import combinations_with_replacement
from flint import nmod_mat, fmpz_mat
from check116 import A, F, I, P, W, basis, columns, g, kos, mons, path, x


def build(t):
    # Rebuild the source via the product rule, independently of bracket().
    fields = [(i, m) for i in I for m in basis(2, W[i]+t)
              if i != 3 or next(iter(m))[3] == 0]
    D = [m*g[i] for i, m in fields]
    base = [m*F for m in basis(8, 2*t+3)]
    K = []
    for h in D:
        dh = [h.diff(v) for v in x]
        K.append([g[j]*(h*m.diff(x[i])-m*dh[i])
                  - g[i]*(h*m.diff(x[j])-m*dh[j]) for i, j, m in kos(t+3)])
    def polar(a, b):
        i, m = fields[a]
        return (A.diff(x[i])*m+A*m.diff(x[i]))*D[b] - A*m*D[b].diff(x[i])
    Q = {(a, b): polar(a, b) if a == b else polar(a, b)+polar(b, a)
         for a, b in combinations_with_replacement(range(len(D)), 2)}
    return [[i, list(next(iter(m)))] for i, m in fields], base, K, Q


def exact(polys, t, extra=()):
    pos = {next(iter(m)): i for i, m in enumerate(basis(14, 2*t+3))}
    M = fmpz_mat(len(polys), len(pos)+len(extra))
    for i, f in enumerate(polys):
        for e, a in f.items():
            M[i, pos[e]] = int(a)
    for j, row in enumerate(extra):
        for i, a in row.items():
            M[i, len(pos)+j] = a
    return M.rank()


def annihilator(polys, t):
    B = columns(polys, 14, 2*t+3)
    Z, n = B.transpose().nullspace()
    L = Z.transpose()
    assert L.rank() == n == B.nrows()-B.rank()
    assert (L*B).rank() == 0
    return L, B.nrows()-n


def macaulay(forms, rank, n, d):
    targets = {e: i for i, e in enumerate(mons(n, d))}
    M = nmod_mat(rank*len(mons(n, d-2)), len(targets), P)
    for i, e in enumerate(mons(n, d-2)):
        for j, f in enumerate(mons(n, 2)):
            k = targets[tuple(u+v for u, v in zip(e, f))]
            for a in range(rank):
                M[rank*i+a, k] = forms[a, j]
    return M.nrows(), M.ncols(), M.rank()


def verify(entry):
    t = entry["t"]
    coords, base, K, Q = build(t)
    assert entry["coordinates"] == coords
    universe = set(range(len(coords)))
    def check_force(wanted):
        cert = entry["forcing"]
        assert cert["forced"] == wanted
        all_cols = base + sum(K, []) + list(Q.values())
        R = exact(all_cols, t)
        probes = [{list(Q).index((a, b))+len(all_cols)-len(Q): c for a, b, c in row}
                  for row in wanted]
        assert exact(all_cols, t, probes) == R == cert["rank_Q"] == cert["rank_Q_stacked"]
        mod = columns(all_cols, 14, 2*t+3)
        Z, n = mod.nullspace()
        assert mod.ncols()-n == cert["rank_mod"] == cert["rank_mod_stacked"]
        for row in probes:
            for j in range(n):
                assert sum(c*int(Z[i, j]) for i, c in row.items()) % P == 0

    def check_block(cert, active, block, degree):
        active, block = sorted(active), sorted(block)
        assert active == cert["active"] and block == cert["block"]
        B = base + [k for i in active for k in K[i]]
        B += [Q[i,j] for i,j in combinations_with_replacement(active, 2)
              if i not in block or j not in block]
        C = [Q[p] for p in combinations_with_replacement(block, 2)]
        L, r = annihilator(B, t)
        assert len(B) == cert["nuisance_columns"]
        assert r == exact(B, t) == cert["rank_Q"] == cert["rank_mod"]
        forms, h = (L * columns(C, 14, 2*t+3)).rref()
        assert h == cert["quadrics"]
        test = cert["macaulay"][-1]
        assert test["degree"] == degree
        nrows, ncols, rank = macaulay(forms, h, len(block), degree)
        assert ncols == rank == test["rows"] == test["rank"]
        assert nrows == test["columns"]
        print("t",t,"active",len(active),"block",len(block),
              "rank",r,"forms",h,"degree",degree,"full",rank,flush=True)

    if t == 0:
        check_force([[[9,9,1]], [[12,12,1]], [[10,10,1],[9,11,2]],
                     [[14,14,1],[12,17,2]], [[11,11,1],[18,18,1]],
                     [[17,17,1],[21,21,1]], [[11,17,1]], [[19,19,1],[18,21,2]]])
        # z9=z12=0, then z10=z14=0. Either z11=0 (then z18=0)
        # or z17=0 (then z21=0). Thus z18*z21 vanishes and z19=0.
        for name, pair, block, degree in [
                ("left", {11,18}, {0,3,6,13,20}, 6),
                ("right", {17,21}, {1,4,7,15,22}, 3)]:
            active = universe - {9,10,12,14,19} - pair
            check_block(entry[name][0], active, block, degree)
            check_block(entry[name][1], active-block, active-block, 4)
    elif t == 11:
        removed = {3,4,5,7,8,9}
        check_force([[[i,i,1]] for i in sorted(removed)])
        check_block(entry["tests"][0], universe-removed, universe-removed, 3)
    else:
        check_block(entry["tests"][0], universe, universe, 4 if t in (3,5,13) else 3)


if __name__ == "__main__":
    assert __debug__, "Run without -O"
    cases = json.loads(path.with_name("pure.json").read_text(encoding="utf-8"))["characters"]
    assert sorted(v["t"] for v in cases) == list(range(14))
    for case in cases:
        verify(case)
