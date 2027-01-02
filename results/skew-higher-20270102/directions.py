"""Direction check for one-reflection-skew. Exact full-rank tests modulo 101."""
from pathlib import Path
from itertools import combinations_with_replacement
from functools import lru_cache
from hashlib import sha256
import json
import re
from sympy import Poly, expand, symbols, sympify
from flint import nmod_mat

assert __debug__
base = Path(__file__).resolve().parent
path = base / 'instance.rec'
if not path.exists():
    path = base.parent / 'skew-moving-20261230' / 'instance.rec'
raw = path.read_bytes().replace(b'\r\n', b'\n')
rec = dict(re.findall(r'^([A-Za-z]+): (.*)$',raw.decode('utf-8').replace('\n  ',' '),re.M))
assert rec['id']=='one-reflection-skew' and rec['q']=='1'
X = symbols('X0 X1 X2 Y0 Y1 Y2')
a,b,c,d,e,y = X
F = sympify(rec['F'], locals=dict(zip(map(str,X),X)))
assert sympify(rec['A'],locals=dict(zip(map(str,X),X))) == a**3*d**3
f = 7*sum(x**6 for x in X[:5])+b*d*e*(7*a**3+7*b**2*c+a*(d**2-e**2))
assert expand(7*(F-y**6)-f)==0
prime = 101
t = symbols('t')
u = symbols('u:4')
labels = 'abcde'


@lru_cache(None)
def mon(dimension, degree):
    if dimension==1:
        return [(degree,)]
    return [(j,)+m for j in range(degree+1) for m in mon(dimension-1,degree-j)]


def macaulay(polys, degrees):
    assert len(polys)==len(degrees)==4
    N = 1+sum(d-1 for d in degrees)
    idx = {m:i for i,m in enumerate(mon(4,N))}
    nrows = sum(len(mon(4,N-d)) for d in degrees)
    M = nmod_mat(nrows,len(idx),prime)
    row = 0
    for P,degree in zip(polys,degrees):
        terms = Poly(P,*u,modulus=prime).terms()
        assert all(sum(m)==degree or not v for m,v in terms)
        for n in mon(4,N-degree):
            for m,v in terms:
                if v:
                    M[row,idx[tuple(j+k for j,k in zip(m,n))]]=int(v)%prime
            row+=1
    assert row==nrows
    return dict(degree=N,rows=nrows,columns=len(idx),rank=M.rank())


def run(indices):
    smooth = {}
    for i in indices:
        z = iter(u)
        s = f.xreplace({x:0 if j==i else next(z) for j,x in enumerate(X[:5])})
        smooth[labels[i]]=macaulay([s.diff(v) for v in u],[5]*4)
    offsets = (0,*u)
    ft = Poly(f.xreplace(dict(zip(X[:5],[t+v for v in offsets]))),t)
    assert ft.LC()==49
    tests = {}
    for J in combinations_with_replacement(indices,4):
        # Synthetic division by each monic factor, retaining every remainder.
        coeff = ft.all_coeffs()
        remainders = []
        for j in J:
            q=[coeff[0]]
            for z in coeff[1:]:
                q.append(expand(z-offsets[j]*q[-1]))
            remainders.append(q.pop())
            coeff=q
        tests[''.join(labels[i] for i in J)] = macaulay(remainders,[6,5,4,3])
    return dict(input_sha256=sha256(raw).hexdigest(),prime=prime,point=[1]*5,
                sections=smooth,quadruples=tests)


if __name__=='__main__':
    print(json.dumps(run(range(5)),indent=2))
