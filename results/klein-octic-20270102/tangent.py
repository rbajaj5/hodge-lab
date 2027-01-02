"""Exploratory extra condition. Does not infer extension to mixed weights."""
from octic import R, W, kos, g, F, x, coord, kparts, polar, root, basis, quotient
from flint import fmpz_mat
from itertools import combinations_with_replacement
import json
assert __debug__

def tangent(t):
    k=W.index(t)
    K=kos(t+3)
    def restrict(f):
        return R.from_dict({a:c for a,c in f.items() if a[k]==0})
    fs=[F*m for m in basis(3,2*t+3) if not next(iter(m))[k]]
    h=[m*(g[j] if i==k else -g[i] if j==k else R.zero) for i,j,m in K]+fs
    h=list(map(restrict,h))
    idx={m:i for i,m in enumerate(set().union(*(set(f) for f in h)))}
    M=fmpz_mat(len(idx),len(h))
    for j,f in enumerate(h):
        for m,v in f.items():
            M[idx[m],j]=int(v)
    mat,n=M.nullspace()
    ker=[[(j,int(mat[j,r])) for j in range(len(K)) if mat[j,r]] for r in range(n)]
    summary = dict(weight=t, koszul=len(K), auxiliary=len(fs), kernel=n)
    def project2(C):
        e=(2*t+3)%14
        B=[F*m for m in basis(10,e)]
        for i,m in C:
            v=kparts(m*g[i],K)
            B.extend(sum((v[j]*a for j,a in v0),R.zero) for v0 in ker)
        pairs=list(combinations_with_replacement(range(len(C)),2))
        V=[polar(C[a],C[b])+(polar(C[b],C[a]) if a!=b else 0) for a,b in pairs]
        rows={next(iter(u)):i for i,u in enumerate(basis(16,e))}
        Q,r=quotient(B,V,rows)
        return Q,pairs,r
    idx=next(row['steps'][-1]['active'] for row in json.loads((root/'partial.json').read_text(encoding='utf8'))['checks'] if row['weight']==t)
    def rec(idx,level=0):
        C=[coord(t)[j] for j in idx]
        if not C:return
        Q,pairs,r=project2(C)
        T,d,rr=Q.rref()
        a=[[(idx[i],idx[j]) for k,(i,j) in enumerate(pairs) if T[h,k]] for h in range(rr)]
        s=[i[0] for i in a if len(i)==1]
        sq=[i for i,j in s if i==j]
        summary.update(active=len(idx), quadrics=rr, singles=len(s), zero_squares=sq)
        assert not sq
    rec(idx)
    return summary
print(json.dumps([tangent(t) for t in (1,9,11)],indent=2))
