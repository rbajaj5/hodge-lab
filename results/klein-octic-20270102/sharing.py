"""Modular cross-check of the shared columns at weight 2. See README for scope."""
import json
from itertools import combinations_with_replacement as tuples, combinations
from pathlib import Path
from collections import defaultdict
from flint import nmod_mat, ctx
from sympy import symbols, sympify, Poly, ZZ

assert __debug__
ctx.threads = 1
here = Path(__file__).resolve().parent
rec = here / 'instance.rec'
if not rec.exists():
    rec = here.parent / 'klein-septic-20261230' / 'instance.rec'
data = dict(l.split(': ',1) for l in rec.read_text(encoding='utf-8').splitlines() if ': ' in l)
x = symbols('X0 X1 X2 Y0 Y1 Y2')
G = Poly(7*sympify(data['F']), *x, domain=ZZ)
A = Poly(sympify(data['A']), *x, domain=ZZ)
J = [G.diff(y) for y in x]
indices = [0,1,2,4,5]
w = [1,9,11,0,0,0]
p = 1009
M = [Poly(x[0]**2*x[i], *x, domain=ZZ) for i in indices]
D = [m*J[i] for m,i in zip(M, indices)]
def monomials(d, t):
    for a in tuples(range(6), d):
        if sum(w[i] for i in a)%14 == t%14:
            yield Poly.from_dict({tuple(a.count(i) for i in range(6)):1},x,domain=ZZ)

def bracket(h, V):
    return h*sum(v.diff(x[i]) for i,v in V.items()) - sum(v*h.diff(x[i]) for i,v in V.items())

def entries(i, P):
    return {(i, m):int(c)%p for m,c in P.terms() if int(c)%p}

def add(row, source, v=1):
    for k, a in source.items():
        z = (row.get(k,0)+v*a)%p
        if z:
            row[k] = z
        else:
            row.pop(k, None)

# Distinct occurrences in different blocks are indexed by (block, exponent).
# Columns for the unknowns are indexed by a sorted multiset of field labels.
def build(shared):
    cols = []
    for a in monomials(10, 7):
        for i in range(5):
            cols.append(entries(i,a*G))
    for i,j in combinations(range(6),2):
        for a in monomials(4, 5+w[i]+w[j]):
            V = {i:a*J[j], j:-a*J[i]}
            products = defaultdict(dict)
            values = [bracket(h,V) for h in D]
            for r in range(5):
                for s in range(5):
                    add(products[tuple(sorted((r,s))) if shared else (r,s)],entries(r,values[s]))
            cols.extend(products.values())
    out = defaultdict(dict)
    for s,i in enumerate(indices):
        for j,h in enumerate(D):
            v = bracket(h, {i:A*M[s]})
            for r in range(5):
                add(out[tuple(sorted((r,s,j)))],entries(r,v))
    return cols, out

def check(shared):
    cols, out = build(shared)
    from heapq import heappop, heappush
    # Put the 35 distinguished columns alongside the nuisance matrix.
    size = len(cols)
    cubics = list(tuples(range(5),3))
    C = [dict(c) for c in cols] + [out[m] for m in cubics]
    links = defaultdict(set)
    for j, col in enumerate(C):
        for m in col:
            links[m].add(j)
    order = []
    for k, col in enumerate(cols):
        if col:
            heappush(order,(len(col), k))
    piv = set()
    while order:
        n, j = heappop(order)
        if len(C[j]) != n:
            continue
        k = min(C[j], key=lambda m: (len(links[m]),m))
        piv.add(k)
        ip = pow(C[j][k], -1, p)
        for h in tuple(links[k]):
            if h != j:
                for m in C[h]:
                    links[m].remove(h)
                add(C[h],C[j],-ip*C[h][k])
                for m in C[h]:
                    links[m].add(h)
                if h<size and C[h]:
                    heappush(order,(len(C[h]),h))
        for m in C[j]:
            links[m].remove(j)
        C[j].clear()
    assert not any(C[:size])
    cubics = list(tuples(range(5),3))
    quartics = list(tuples(range(5),4))
    forms = defaultdict(lambda:[0]*35)
    for j,abc in enumerate(cubics):
        for key,a in out[abc].items():
            forms[key][j] = a
    C = nmod_mat(list(forms.values()),p)
    R,rank = C.rref()
    T = nmod_mat(5*rank,70,p)
    for i in range(5):
        for j,abc in enumerate(cubics):
            k = quartics.index(tuple(sorted(abc+(i,))))
            for h in range(rank):
                T[i*rank+h,k] = R[h,j]
    assert rank == (33 if shared else 20)
    if shared:
        assert len(cols)==3180 and len(piv)==2719 and T.rank()==70
    return dict(shared=shared, columns=len(cols), rank=len(piv), cubic_rank=rank,
                quartic_rank=T.rank())
print(json.dumps(dict(prime=p, tests=[check(False),check(True)]),indent=2))
