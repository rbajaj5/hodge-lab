"""Exceptional lines, smooth contacts and plane independence, with exact integer data."""
from pathlib import Path
from hashlib import sha256
from math import comb
from itertools import combinations_with_replacement
import json
import re
from flint import nmod_mat, fmpz_mat, ctx
from sympy import Poly, expand, sympify, symbols, gcd

assert __debug__
ctx.threads = 1
here = Path(__file__).resolve().parent
path = here / 'instance.rec'
if not path.exists():
    path = here.parent / 'skew-moving-20261230' / 'instance.rec'
raw = path.read_bytes().replace(b'\r\n', b'\n')
rec = dict(re.findall(r'^([A-Za-z]+): (.*)$',raw.decode('utf-8').replace('\n  ',' '),re.M))
assert rec["id"] == "one-reflection-skew" and rec["q"] == "1"
X = symbols("X0 X1 X2 Y0 Y1 Y2")
a,b,t,d,e,y = X
F = sympify(rec["F"],locals=dict(zip(map(str,X),X)))
assert sympify(rec["A"],locals=dict(zip(map(str,X),X))) == a**3*d**3
f = expand(F-y**6)
s,z,u = f.subs(t,0), b**3*d*e, b+d+e
assert expand(f-t**6-z*t-s) == 0
assert gcd(s,z) == 1 and gcd(s.subs(b,-d-e),z.subs(b,-d-e)) == 1
assert f.subs({d:0,e:0}) == a**6+t**6+b**6
assert expand(f.subs({b:0,d:1,e:-1})) == a**6+t**6+2
assert u.subs({b:0,d:1,e:-1}) == 0
alpha = [1,2,3,4]
prime = 101

def mon(k):
    return [tuple(q.count(i) for i in range(4)) for q in combinations_with_replacement(range(4),k)]

def smooth(j):
    P = expand(7*f.subs(t,j*u))
    variables = [a,b,d,e]
    idx = {m:i for i,m in enumerate(mon(17))}
    rows = mon(12)
    M = nmod_mat(4*len(rows),len(idx),prime)
    for l,v in enumerate(variables):
        terms = Poly(P.diff(v),*variables,modulus=prime).terms()
        for i,m in enumerate(rows):
            for n,c in terms:
                key = tuple(r+w for r,w in zip(m,n))
                M[l*len(rows)+i,idx[key]] = int(c)%prime
    return dict(alpha=j,rows=M.nrows(),columns=M.ncols(),rank=M.rank())

def test(orders):
    W = sum(orders)
    N = max(6*sum(n//6 for n in orders),(5*sum(5*n//6 for n in orders)+1)//2)
    assert W>=24 and 2*((N+6)//6)<=W
    # On the plane d=e=0, in the projected chart b != 0, the roots
    # t/b = 1,2,3,4 give 4 different values of (a/b)^6.
    # The six residue blocks below cover both coordinate choices.
    assert len(set(q**6 for q in alpha))==len(alpha) and all(q>0 for q in alpha)
    blocks = []
    for r in range(6):
        powers = [6*l+v for l in range((N-r)//6+1) for v in (0,1)]
        rows = [[comb(j,i)*q**(j-i) if j>=i else 0 for j in powers]
                for q,n in zip(alpha,orders) for i in range(n)]
        M = fmpz_mat(rows)
        assert M.nrows() == W and M.rank() == M.ncols()
        blocks.append(dict(residue=r,powers=powers,rank=M.ncols()))
    assert sum(b["rank"] for b in blocks)==2*(N+1)
    return dict(orders=orders,W=W,N=N,blocks=blocks)

if __name__ == "__main__":
    sections = [smooth(j) for j in alpha]
    assert all(r["rank"] == r["columns"] == 1140 for r in sections)
    print(json.dumps(dict(instance_sha256=sha256(raw).hexdigest(),prime=prime,
          sections=sections,exceptional_order=6,
          plane=[test(u0) for u0 in [[6,6,6,6],[12,18,24,30],[11,13,17,20]]]),indent=2))
