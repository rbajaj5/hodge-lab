"""Independent rank-drop audit for five.json. Run with Python and python-flint.

G=7F transcribed from the pinned instance as (exponent, coefficient) pairs.
Use only after matching the input blob. This script never imports five.py.
"""
import json
from hashlib import sha1
from pathlib import Path
from itertools import combinations_with_replacement as C
from flint import fmpz_mat
assert __debug__
root=Path(__file__).resolve().parent.parent
here=Path(__file__).resolve().parent
raw=(root/"klein-septic-20261230"/"instance.rec").read_bytes().replace(b"\r\n",b"\n")
blob=sha1(b"blob %d\0" % len(raw)+raw).hexdigest()
assert blob=="f80ebc9fff5245ba258e6cd9fa1f601060ffc616"
data=json.loads((here/"five.json").read_text(encoding='utf-8'))
base=json.loads((root/"klein-mixed-20261230"/"reuse.json").read_text(encoding="utf-8"))
assert data['blob']==base['blob']==blob
assert [r['allowed'] for r in data['five']]==base['remaining_five_sets']
G={tuple(map(int,e)):c for e,c in [('510000',7),('301011',10),('130110',5),('105000',7),('051000',7),('013101',15),('000600',7),('000060',7),('000006',7)]}
A=(3,0,0,3,0,0)
W=(1,9,11,0,0,0)
def wt(e):return sum(a*b for a,b in zip(W,e))%14
assert not any(map(wt,G))
def mons(d):return [tuple(l.count(j) for j in range(6)) for l in C(range(6),d)]
coords={t:[] for t in range(14)}
for i in range(6):
 for e in mons(2):
  if i!=3 or not e[3]:coords[(wt(e)-W[i])%14].append((i,e))
assert list(map(len,coords.values()))==data['sizes']
coord={(a,s):c for a,cs in coords.items() for s,c in enumerate(cs)}
C9=mons(9)
C14=mons(14)
keys=sorted(coord)
log=[]
for t,b in enumerate(data['blocks']):
 e=(3+2*t)%14
 I={v:i for i,v in enumerate(v for v in C14 if wt(v)==e)}
 J=fmpz_mat(b['J_rows'],len(I))
 r=0
 for i in range(6):
  for v in C9:
   if (wt(v)-W[i])%14!=e: continue
   for m,a in G.items():
    if not m[i]: continue
    n=tuple(m[l]+v[l]-(l==i) for l in range(6))
    J[r,I[n]]=a*m[i]
   r+=1
 assert r==J.nrows()
 R,d,h=J.rref()
 assert h==b['J_rank']
 piv={}
 j=0
 for i in range(h):
  while R[i,j]==0:j+=1
  assert R[i,j]==d
  piv[j]=i
  j+=1
 free=sorted(set(range(len(I)))-set(piv))
 assert len(free)==b['quotient']
 Z=fmpz_mat(len(I),len(free))
 for s,j in enumerate(free):
  Z[j,s]=d
  for p,i in piv.items():Z[p,s]=-R[i,j]
 assert (J*Z).is_zero()
 pairs=[(a,c) for a,c in C(keys,2) if (a[0]+c[0])%14==2*t]
 H=fmpz_mat(len(pairs),len(I))
 for p,(a,c) in enumerate(pairs):
  i,x=coord[a]
  j,y=coord[c]
  for m,k in G.items():
   coeff=m[i]*(m[j]-(i==j))*k*(1+(a!=c))
   if not coeff: continue
   n=tuple(m[l]+x[l]+y[l]+A[l]-(l==i)-(l==j) for l in range(6))
   H[p,I[n]]=coeff
 T=H*Z
 assert T.rank()==b["equations"]
 vectors={p:[int(T[i,j]) for j in range(T.ncols())] for i,p in enumerate(pairs)}
 ncheck=0
 for case in data['broad']+data['five']:
  active={v for v in keys if v[0] in case['allowed']}
  for step in case['removed_by_round']:
   rem=set(map(tuple,step))
   assert rem<=active
   check=[v for v in rem if v[0]%7==t]
   if check:
    rest=[v for (a,c),v in vectors.items() if a in active and c in active and not (a==c and a in check)]
    allv=rest+[vectors[(a,a)] for a in check]
    assert fmpz_mat(allv).rank()==len(check)+(fmpz_mat(rest).rank() if rest else 0)
    ncheck+=len(check)
   active-=rem
  assert sorted(set(x[0] for x in active))==case['remaining']
 log.append(ncheck)
 print(e,ncheck,flush=True)
assert sum(log)==sum(sum(map(len,c["removed_by_round"])) for c in data["broad"]+data["five"])==1925
print("verified 1,925 eliminations")
