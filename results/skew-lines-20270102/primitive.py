"""Additional rank tests for the other Galois orbit of sixfold lines."""
import io
import json
from contextlib import redirect_stdout
import sympy as sp
with redirect_stdout(io.StringIO()):
    import diagonal as diag

a,b,c,d,e,y = diag.X
t,x,E,u = diag.t,diag.x,diag.E,diag.u
p = diag.p = 109
rho = 8
assert (rho**4-rho**2+1) % p == 0
assert (rho*(7+rho**2)) % p != 0
out = dict(prime=p, rho=rho, height_plane='E=x+2b+3e', affine_N=[1,2,3])
out['affine_rank'] = {}
for name, A in [('vertex', x), ('oblique', t-x)]:
    F = sp.expand(7*diag.f.xreplace({a:A,c:t,d:E+rho*A}))
    assert all(not sp.Poly(F.diff(t).subs(t,s),x,b,e,E,modulus=p).is_zero for s in [0,u])
    out['affine_rank'][name] = {h:diag.plane(h,F) for h in [0,6,12]}
out['triple'] = {m: diag.spans(F, t**m*(t-u)**(3-m), (0,1,2), 13) for m in range(4)}
out['U5'] = {m: diag.spans(t**m*(t-u)**(10-m), F, (3,4,5), 16) for m in [0,5,10]}
print(json.dumps(out,indent=2))
