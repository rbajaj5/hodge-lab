"""Two-vertex jets over Q(i) for #127. Adapted from the earlier jets.py. Run with assertions enabled."""
from functools import lru_cache
from pathlib import Path
import json
import hashlib
import sympy as sp
import re
from flint import fmpq

assert __debug__
root = Path(__file__).resolve().parent
path = root.parent / 'skew-moving-20261230' / 'instance.rec'
if (root/'instance.rec').exists():
    path = root/'instance.rec'
rec = dict(re.findall(r'^([A-Za-z]+): (.*)$',path.read_text(encoding='utf-8').replace('\n  ', ' '),re.M))
x = sp.symbols('X0 X1 X2 Y0 Y1 Y2')
a,b,c,d,e,y = x
assert rec['id'] == 'one-reflection-skew' and rec['q'] == '1'
assert sp.sympify(rec['A'],locals=dict(zip(map(str,x), x))) == a**3*d**3
fermat = sum(z**6 for z in x[:5])
f = fermat + b*d*e*(a**3+b**2*c+a*(d**2-e**2)/7)
assert sp.expand(sp.sympify(rec['F'],locals=dict(zip(map(str,x), x)))-y**6-f) == 0
names = 'abcde'


@lru_cache(None)
def mons(k, n=5):
    if n == 1:
        return [(k,)] if k >= 0 else []
    return [(i,)+m for i in range(k+1) for m in mons(k-i,n-1)]


@lru_cache(None)
def terms(polynomial):
    out = []
    for m,v in sp.Poly(polynomial,*x[:5]).terms():
        h,l = v.as_real_imag()
        out.append((m,(fmpq(int(h.p),int(h.q)),fmpq(int(l.p),int(l.q)))))
    return out


@lru_cache(None)
def smooth(F, L):
    # A finite-colength derivative ideal modulo 101 suffices by properness.
    u = next(z for z in x[:5] if L.coeff(z)==1)
    vs = [z for z in x[:5] if z!=u]
    s = sp.expand(7*F.subs(u,u-L))
    assert u not in s.free_symbols
    G = sp.groebner([s.diff(z) for z in vs],*vs,modulus=101,order='grevlex')
    assert G.is_zero_dimensional
    return len(G.polys)


def rows(k, orders, parts):
    # In each monomial jet retain the union of the prescribed point conditions.
    # parts = (matrix block, polynomial, degree of multiplier)
    for m in mons(k):
        if any(k-m[j]<q for j,q in orders):
            row = {}
            for key,poly,deg in parts:
                if deg<0:
                    continue
                for n,v in terms(poly):
                    t = tuple(u-w for u,w in zip(m,n))
                    if min(t)>=0:
                        row[key,t] = v
            if row:
                yield row


def add(basis, row):
    while row:
        p = min(row)
        v = row[p]
        if p not in basis:
            basis[p] = {k:t/v for k,t in row.items()}
            return
        for k,t in basis[p].items():
            z = row.get(k,0)-v*t
            if z:
                row[k]=z
            else:
                row.pop(k,None)


def rank(R):
    piv = {}
    for row in R:
        # The real matrix of a complex equation on real and imaginary parts.
        top,bottom = {},{}
        for p,(u,v) in row.items():
            if u:
                top[p,0]=u
                bottom[p,1]=u
            if v:
                top[p,1]=-v
                bottom[p,0]=v
        add(piv,top)
        add(piv,bottom)
    assert len(piv)%2==0
    return len(piv)//2


def test(tag, F, L, weights, k, orders):
    smooth_sizes = [smooth(f,h) for h in L]
    assert len(L)==len(weights) and all(w%6==0 and w>0 for w in weights)
    assert all(h.xreplace(move).coeff(x[j])!=0 for h in L for j,_ in orders)
    assert len({str(sp.expand(h/h.coeff(x[orders[0][0]]))) for h in L}) == len(L)
    L = [h.xreplace(move) for h in L]
    W = sum(weights)
    H = sp.prod(h**w for h,w in zip(L,weights))
    A = list(rows(k,orders,[(2,F,k-6),(3,H,k-W)]))
    ra = rank(A)
    dim = len(mons(k-6))+len(mons(k-W))-len(mons(k-W-6))-ra
    assert dim>=0
    data = dict(case=tag, k=k, weights=list(weights),
                m={names[j]:v for j,v in orders}, smooth_basis=smooth_sizes,
                input_rank=ra, dim_L=dim, off_f=dim-sum(all(k-6-t[j]>=q for j,q in orders) for t in mons(k-6)))
    for i,B in [(1,a*d),(5,a**3*d**3)]:
        ell = k-5+i
        U = sp.prod(h**(w*i//6) for h,w in zip(L,weights))
        deg = W*i//6
        C = list(rows(ell,[(j,v-3) for j,v in orders],
                      [(0,U,ell-deg),(1,F,ell-6),(2,B,k-6)]))
        rc = rank([{p:v for p,v in row.items() if p[0]<2} for row in C])
        r = rank(C+A)
        gap = r-rc-ra
        assert 0<=gap<=dim
        # Kernel of M is (F,U) in the point jets' kernel.
        ker = len(mons(ell-deg))+len(mons(ell-6))-len(mons(ell-deg-6))-rc
        rm = len(mons(ell))-ker
        assert 0<=dim and 0<=data['off_f']<=dim and 0<=rm<=len(mons(ell))
        data[str(i)] = dict(correction_rank=rc, joint_rank=r, gap=gap,
                            rank_M=rm, rank_MN=rm+gap)
    return data



# a and c vertices in the new coordinates map to (1,0,1,0,i) and (0,0,1,0,0).
move = {c:c+a, e:e+sp.I*a}
moved = sp.expand(f.xreplace(move))
assert sp.expand(moved.subs({b:0,d:0,e:0})-(c+a)**6)==0
assert moved.subs({a:1,b:0,c:0,d:0,e:0})==1
assert moved.subs({a:0,b:0,c:1,d:0,e:0})==1
assert (a*d).xreplace(move)==a*d

def run():
    records = []
    for tag,L,W in [('central',[c],[12]),('shifted',[c-b-d],[12]),
                    ('pencil',[c,c-b-d],[6,6])]:
        for k in (12,13,14):
            for m,n in sorted({(k-5,4),(k-6,5),(k-6,6),(k-5,k-5),(5,k-5),(k-7,4)}):
                records.append(test(tag,moved,L,W,k,[(2,m),(0,n)]))
    return dict(instance_sha256=hashlib.sha256(path.read_bytes().replace(b'\r\n',b'\n')).hexdigest(),
                records=records)

if __name__ == '__main__':
    print(json.dumps(run(),indent=2))
