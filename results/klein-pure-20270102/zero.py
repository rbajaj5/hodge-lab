"""Weight-zero octic fields tangent to all three Y hyperplanes."""
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parent.parent / "klein-octic-20270102"))
from octic import (P, blob, coord, project, cubic, mac, mons, nmod_mat,
                   fmpz_mat, gcd, json, combinations_with_replacement)

assert __debug__
C = coord(0)


def powers(i):
    j, m = C[i]
    return tuple(v - int(j == k) for k,v in enumerate(next(iter(m))))


def blocks(ids):
    return {e:[i for i in ids if powers(i)[3:] == e] for e in mons(3,2)}


def off(ids):
    return [i for i in ids if min(powers(i)[:3]) < 0]


def remove(ids, deleted):
    return [i for i in ids if i not in deleted]


def primitive(row):
    d = gcd(*row)
    return [a//d for a in row]


def rref(rows):
    A,d,r = fmpz_mat(rows).rref()
    assert d
    return [primitive([int(A[i,j]) for j in range(A.ncols())]) for i in range(r)]


def extract(rows, good):
    # Put the unwanted monomials first. The bottom rows now involve only the desired ones.
    bad = [i for i in range(len(rows[0])) if i not in good]
    U = rref([[row[i] for i in bad + good] for row in rows])
    return [row[len(bad):] for row in U if not any(row[:len(bad)])]


def full(rows, n, deg):
    target = {v:i for i,v in enumerate(mons(n,deg))}
    source = mons(n,deg-2)
    A = nmod_mat(len(source)*len(rows),len(target),P)
    for i,m in enumerate(source):
        for j,e in enumerate(mons(n,2)):
            k = target[tuple(a+b for a,b in zip(e,m))]
            for h,row in enumerate(rows):
                A[i*len(rows)+h,k]=row[j]%P
    assert A.rank() == len(target)
    return len(target)


def projection(ids):
    Q,pairs,b = project(0, [C[i] for i in ids])
    rows = [primitive([int(v) for v in row]) for row in Q.tolist() if any(row)]
    pairs = [(ids[i], ids[j]) for i,j in pairs]
    return rows, pairs, dict(active=ids, nuisance=b, projected=len(rref(rows)))


def kill(ids, sets, degrees):
    rows,pairs,out = projection(ids)
    out['blocks'] = []
    killed = []
    for u,d in zip(sets,degrees,strict=True):
        J = [j for j,(a,b) in enumerate(pairs) if a in u and b in u]
        assert [pairs[j] for j in J] == list(combinations_with_replacement(u,2))
        B = extract(rows,J)
        out['blocks'].append(dict(indices=u,quadrics=len(B),degree=d,full=full(B,len(u),d)))
        killed += u
    return remove(ids,killed),out


def nonzero(ids, final=False):
    rows,pairs,out = projection(ids)
    L = []
    for h in off(ids):
        J = [j for j,p in enumerate(pairs) if h in p]
        assert [a+b-h for a,b in (pairs[j] for j in J)] == ids
        L += extract(rows,J)
    L = rref(L)
    out['linear'] = len(L)
    if not final:
        zeros = [ids[k] for row in L if sum(bool(v) for v in row)==1
                 for k,v in enumerate(row) if v]
        assert zeros and zeros==blocks(ids)[(2,0,0)]
        out['zero']=zeros
        return remove(ids,zeros),out
    for k in ids:
        for row in L:
            rows.append([row[ids.index(a+b-k)] if k in (a,b) else 0 for a,b in pairs])
    h=off(ids)[0]
    assert extract(rows,[pairs.index((h,h))]) == [[1]]
    out['contradiction']=h
    return out


def main():
    start = [i for i in range(len(C)) if min(powers(i)[3:]) >= 0]
    assert len(start)==33
    b = blocks(start)
    mid,a=kill(start,[b[0,2,0],b[0,0,2]],[6,6])
    branches=[]
    for h in off(mid):
        sub=remove(mid,[h])
        _,row=kill(sub,[off(sub)],[2])
        branches.append(row)
    reduced,first=nonzero(mid)
    second=nonzero(reduced,True)
    diag=remove(mid,off(mid))
    b=blocks(diag)
    end,last=kill(diag,[b[1,1,0],b[1,0,1]],[6,4])
    assert len(end)==10
    return dict(start=a, one_zero=branches, all_nonzero=[first,second],
                diagonal=last, end=end)


def finish(end):
    Q,b=cubic(0,[C[i] for i in end])
    M=nmod_mat([[int(v)%P for v in row] for row in Q.tolist()],P)
    assert mac(Q,len(end),4)==(715,715)
    return dict(active=end,nuisance=b,cubic_mod=M.rank(),full_quartics=715)


if __name__=='__main__':
    assert sys.argv[1:] in (["reduce"],["finish"])
    if sys.argv[1]=="reduce":
        data=main()
    else:
        end=[i for i in range(len(C)) if powers(i)[:3] == (0,0,0)
             and powers(i)[3:] in [(2,0,0),(0,1,1)]]
        assert len(end)==10
        data=finish(end)
    print(json.dumps(dict(blob=blob,prime=P,mode=sys.argv[1],checks=data),indent=2))
