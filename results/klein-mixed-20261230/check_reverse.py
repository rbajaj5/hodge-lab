"""Direct X1/X2 eliminations and independent mod-1009 Y0/X0 compatibility."""

import json
from itertools import combinations_with_replacement
from check_diagonal import diagonal
from opposite import A, P, W, basis, blob, columns, g, x
from check116 import F, kos, mons, nmod_mat


def koszul_products(j, target):
    K = kos((target-W[j])%14)
    block = []
    for i in [0,1,2,4,5]:
        D = x[j]*x[i]*g[i]
        grad = [D.diff(v) for v in x]
        for a,b,m in K:
            block.append(g[b]*(D*m.diff(x[a])-m*grad[a])
                         -g[a]*(D*m.diff(x[b])-m*grad[b]))
    return block


def y_squared():
    def term(i,j):
        return (1+3*int(i == 0))*x[j]*g[j] - x[i]*(x[j]*g[j]).diff(x[i])
    return [A*x[3]**2*(term(i,j) if i == j else term(i,j)+term(j,i))
            for i,j in combinations_with_replacement([0,1,2,4,5],2)]


def project(target, free, shared, squares):
    B = [F*m for m in basis(8,target)] + koszul_products(free,target)
    C = koszul_products(shared,target) + squares
    J = columns(B,14,target)
    Z,d = J.transpose().nullspace()
    assert d == J.nrows()-J.rank()
    assert (Z.transpose()*J).rank() == 0
    rel,h = (Z.transpose()*columns(C,14,target)).rref()
    return rel,h,dict(output=target, nuisance_rank=J.nrows()-d, projected_rank=h)


def audit():
    # Only Y0*Y0 contributes to the source in weight 3. Weight 2 has none.
    T,t,a = project(3, 3, 0, y_squared())
    U,u,b = project(2, 0, 3, [])
    L = len(kos(2))
    assert U.ncols() == 5*L == T.ncols()-15
    # Use a tensor index ordered by the Koszul coefficient first.
    H = list(combinations_with_replacement(range(5),3))
    n = 25*L
    M = nmod_mat(5*(t+u), n, P)
    C = nmod_mat(5*(t+u), len(H), P)
    for i in range(t):
        for y in range(5):
            row = i+ t*y
            for j in range(5*L):
                a0,k = divmod(j,L)
                M[row,25*k+5*a0+y] = T[i,j]
            for col,(r,s) in enumerate(combinations_with_replacement(range(5),2)):
                C[row,H.index(tuple(sorted([r,s,y])))] = T[i,5*L+col]
    for i in range(u):
        for a0 in range(5):
            row = 5*t+i+u*a0
            for j in range(5*L):
                y,k = divmod(j,L)
                M[row,25*k+5*a0+y] = U[i,j]
    Z,d = M.transpose().nullspace()
    assert d == M.nrows()-M.rank()
    assert (Z.transpose()*M).rank() == 0
    forms,h = (Z.transpose()*C).rref()
    spans = []
    for degree in range(3,8):
        E = {v:i for i,v in enumerate(mons(5,degree))}
        factors = mons(5,degree-3)
        R = nmod_mat(len(factors)*h,len(E),P)
        for j,m in enumerate(factors):
            for k,triple in enumerate(H):
                v = tuple(m[p]+triple.count(p) for p in range(5))
                for i in range(h):
                    R[h*j+i,E[v]] = forms[i,k]
        r = R.rank()
        spans.append(dict(degree=degree, monomials=len(E), rank=r))
        if r == len(E):
            break
    assert r == len(E),spans
    return dict(outputs=[a,b], shared_K2=L, tensor_rows=M.nrows(), tensor_cols=n,
                tensor_rank=M.nrows()-d, cubics=h, spans=spans)


if __name__ == "__main__":
    assert __debug__
    reverse = audit()
    direct = [diagonal(t,[0,1,2,3]) for t in (9,11)]
    assert [v["rank_Q"] for v in direct] == [375,467]
    assert all(v["rank"] == 35 for v in direct)
    print(json.dumps(dict(blob=blob, prime=P, direct=direct, reverse_mod=reverse),indent=2))
