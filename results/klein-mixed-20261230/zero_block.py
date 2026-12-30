"""Weight zero after the three X off-diagonal tests in opposite.py."""

import json
from itertools import combinations, combinations_with_replacement
from opposite import P, W, annihilator, blob, columns, exact, fields, g, macaulay, x
from audit_pure import build
from check116 import kos, mons, nmod_mat


def quintics(forms, h):
    # Any functional annihilating all degree-five multiples slices in each
    # variable to a functional annihilating all degree-four multiples.
    # Each slice lies in the seven-dimensional right kernel below.
    n = 12
    H = {u:i for i,u in enumerate(mons(n,4))}
    M = nmod_mat(h*len(mons(n,2)), len(H), P)
    for i,u in enumerate(mons(n,2)):
        for j,v in enumerate(mons(n,2)):
            k = H[tuple(a+b for a,b in zip(u,v))]
            for l in range(h):
                M[h*i+l,k] = forms[l,j]
    Z, d = M.nullspace()
    assert d == len(H)-M.rank() == 7
    # Equate slices on all monomials x_i x_j m, deg m=3.
    pairs = list(combinations(range(n),2))
    T = nmod_mat(len(pairs)*len(mons(n,3)), n*d, P)
    for a,u in enumerate(mons(n,3)):
        step = [H[tuple(v+int(i==j) for j,v in enumerate(u))] for i in range(n)]
        for b,(i,j) in enumerate(pairs):
            row = len(pairs)*a+b
            for k in range(d):
                T[row,d*i+k] = Z[step[j],k]
                T[row,d*j+k] = -Z[step[i],k]
    rank = T.rank()
    assert rank == n*d, rank
    return dict(quartics=len(H), quartic_rank=len(H)-d, slice_variables=n*d,
                compatibility_rows=T.nrows(), compatibility_rank=rank,
                full_quintics=len(mons(n,5)))


def run():
    # The only pair summing to zero is (0,0). Keep every term from D_u K_(3-u).
    assert [(a,b) for a,b in combinations_with_replacement(sorted(set(W)),2)
            if (a+b)%14 == 0] == [(0,0)]
    coords, base, K, Q = build(0)
    for t in (1,9,11):
        for i in [0,1,2,6,10]:
            j,m = fields(t)[i]
            h = m*g[j]
            dh = [h.diff(v) for v in x]
            for a,b,c in kos(3-t):
                base.append(g[b]*(h*c.diff(x[a])-c*dh[a])
                            -g[a]*(h*c.diff(x[b])-c*dh[b]))
    forced = [{(9,9):1}, {(12,12):1}, {(10,10):1,(9,11):2},
              {(14,14):1,(12,17):2}, {(11,11):1,(18,18):1},
              {(17,17):1,(21,21):1}, {(11,17):1}, {(19,19):1,(18,21):2}]
    all_cols = base+sum(K,[])+list(Q.values())
    probes = [{len(all_cols)-len(Q)+list(Q).index(pair): c for pair,c in row.items()}
              for row in forced]
    r = columns(all_cols,14,3).rank()
    upper = exact(all_cols,0,probes)
    # rank_mod <= rank_Q <= stacked_Q and stacked_mod <= stacked_Q.
    assert r == upper, (r,upper)
    def block(drop,S,d):
        active = sorted(set(range(len(coords)))-set(drop))
        assert set(S) <= set(active)
        B = base + [k for i in active for k in K[i]]
        B += [Q[i,j] for i,j in combinations_with_replacement(active,2)
              if i not in S or j not in S]
        C = [Q[min(i,j),max(i,j)] for i,j in combinations_with_replacement(S,2)]
        left, mod = annihilator(B,0)
        rat = exact(B,0)
        assert mod == rat
        forms,h = (left*columns(C,14,3)).rref()
        result = dict(active=active, block=S, B_columns=len(B), rank_mod=mod, rank_Q=rat,
                      quadrics=h, degree=d)
        if d == 5:
            result.update(quintics(forms,h))
        else:
            rows,cols,actual = macaulay(forms,h,len(S),d)
            assert actual == cols, (h,actual,cols)
            result.update(products=rows, monomials=cols, rank=actual)
        return result
    y1, y2 = [1,4,7,15,22], [2,5,8,16,23]
    common = [9,10,12,14,19]
    left = block(common+[11,18], y1+y2+[17,21],5)
    right = block(common+[17,21], y1+[11,18],4)
    # Both branches have now killed the nine off-diagonal coordinates.
    off = common+[11,18,17,21]
    tests = [block(off,S,3) for S in (y1,y2)]
    return dict(blob=blob,prime=P,weight=0,rank_mod=r,stacked_Q=upper,
                probes=[[[i,j,c] for (i,j),c in row.items()] for row in forced],
                left=left,right=right,diagonal=tests)


if __name__ == "__main__":
    assert __debug__
    print(json.dumps(run(),indent=2))
