"""Rank-drop audit of eleven.json, reusing the field and input parser of check116.py."""
from functools import lru_cache
from hashlib import sha1
from itertools import combinations, combinations_with_replacement, product
import json
from pathlib import Path
import sys

from flint import ctx, fmpz_mat
from sympy import ZZ, ring, sympify


P = 1009
R, *x = ring("X0,X1,X2,Y0,Y1,Y2", ZZ)
W = (1, 9, 11, 0, 0, 0)
I = range(6)
path = Path(sys.argv[1]) if len(sys.argv) == 2 else Path(__file__).with_name("instance.rec")
if not path.exists() and len(sys.argv)==1:
    path = path.parent.parent/'klein-septic-20261230'/'instance.rec'
data = path.read_bytes().replace(b"\r\n", b"\n")
blob = sha1(b"blob %d\0" % len(data) + data).hexdigest()
assert blob == "f80ebc9fff5245ba258e6cd9fa1f601060ffc616"
rec = dict(s.split(": ", 1) for s in data.decode("utf-8").splitlines() if ": " in s)
assert rec["q"] == "1"
F = R.from_expr(7*sympify(rec["F"]))
A = R.from_expr(sympify(rec["A"]))
assert A == x[0]**3 * x[3]**3
g = [F.diff(v) for v in x]
for i, j in enumerate((2, 0, 1, 3, 4, 5)):
    assert all(int(a) % 5 == 0 for a in (g[i] - 2*x[j]**5).values())


@lru_cache(None)
def mons(n, d):
    return tuple(tuple(u.count(i) for i in range(n))
                 for u in combinations_with_replacement(range(n), d))


@lru_cache(None)
def basis(d, t):
    return tuple(R.term_new(e, ZZ.one) for e in mons(6, d)
                 if (sum(a*b for a, b in zip(W, e)) - t) % 14 == 0)


def jac(d, t):
    return [v*m for i, v in enumerate(g) for m in basis(d-5, t+W[i])]


ctx.threads = 1
assert __debug__
here = Path(__file__).resolve().parent
data = json.loads((here/'eleven.json').read_text(encoding='utf-8'))
assert data['blob']==blob
fields = {}
sizes = [0]*14
for i in I:
    for u in mons(6,2):
        if i==3 and u[3]:
            continue
        t = (sum(a*b for a,b in zip(u,W))-W[i]) % 14
        fields[t,sizes[t]] = (i,R.term_new(u,ZZ.one))
        sizes[t] += 1
assert len(fields)==120 and data['sizes']==sizes
p,q = (0,9),(0,21)
assert fields[p]==(3,x[4]**2) and fields[q]==(5,x[4]**2)
events = []
assert len(data["branches"])==3
for c,(absent,pivot) in zip(data["branches"],[([],p),([p],q),([p,q],None)]):
    assert list(map(tuple,c["zero"])) == absent
    assert (tuple(c["nonzero"]) if c["nonzero"] else None) == pivot
    active = set(fields)-set(absent)
    for r in c["rounds"]:
        sq = list(map(tuple,r["squares"]))
        nz = list(map(tuple,r["partners"]))
        assert set(sq+nz)<=active and len(set(sq+nz)) == len(sq+nz)
        assert not nz or (pivot and pivot in active)
        tests = [(a,a) for a in sq]+[tuple(sorted((a,pivot))) for a in nz]
        events.append((active.copy(),tests))
        active.difference_update(sq+nz)
        assert pivot is None or pivot in active
    assert sorted(active) == list(map(tuple,c["remaining"]))
    assert {a[0] for a in active} <= {0,1,9,11}
    for a in active:
        if a[0]:
            i,m = fields[a]
            assert m == x[i]*x[W.index(a[0])]

def matrix(ps,idx):
    M = fmpz_mat(len(ps),len(idx))
    for r,poly in enumerate(ps):
        for mono,v in poly.items():
            M[r,idx[mono]] = int(v)
    return M

def check(info):
    e = info["output"]
    idx = {next(iter(m)):j for j,m in enumerate(basis(14,e))}
    J = matrix(jac(14,e),idx)
    T,den,h = J.rref()
    assert den and h == info["J_rank"]
    piv = {}
    col = 0
    for i in range(h):
        while not T[i,col]:
            col += 1
        assert T[i,col] == den
        piv[col] = i
        col += 1
    free = sorted(set(range(len(idx)))-set(piv))
    Z = fmpz_mat(len(idx),len(free))
    for j,c in enumerate(free):
        Z[c,j] = den
        for a,i in piv.items():
            Z[a,j] = -T[i,c]
    assert (J*Z).is_zero()
    keys = [(a,b) for a,b in combinations_with_replacement(sorted(fields),2) if (3+a[0]+b[0])%14==e]
    H = []
    for a,b in keys:
        i,m = fields[a]
        j,n = fields[b]
        H.append((1+(a!=b))*A*m*n*g[i].diff(x[j]))
    V = matrix(H,idx)*Z
    assert V.rank() == info["equations"]
    vectors = dict(zip(keys,V.tolist()))
    drops = []
    for active,tests in events:
        choose = [k for k in tests if k in vectors]
        if not choose:
            continue
        rest = [v for (a,b),v in vectors.items() if a in active and b in active and (a,b) not in choose]
        whole = fmpz_mat(rest+[vectors[k] for k in choose]).rank()
        sub = fmpz_mat(rest).rank() if rest else 0
        assert whole-sub == len(choose)
        drops.append([whole,sub])
    return dict(output=e,gradient_rank=h,rank_pairs=drops,forced=sum(a-b for a,b in drops))

assert sorted(b["output"] for b in data["blocks"]) == list(range(1,14))
checks = [check(b) for b in data["blocks"]]
total = sum(len(tests) for _,tests in events)
assert total == sum(r["forced"] for r in checks)
print(json.dumps(dict(blob=blob,total=total,checks=checks),indent=2))
