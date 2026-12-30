"""Exact local identities for the moving-point attempt on one-reflection-skew."""
from pathlib import Path
from hashlib import sha1, sha256
import json
import sys
import yaml
import sympy as s

assert __debug__, "Run without -O"
here = Path(__file__).resolve().parent
raw = (here / "instance.rec").read_bytes().replace(b"\r\n", b"\n")
blob = sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
assert blob == "2eb2d72427b8cca49a49029c930fe4aa88b81720"
rec = yaml.safe_load(raw.decode("utf-8"))
assert (rec["id"], rec["q"], rec["A"]) == ("one-reflection-skew", 1, "X0**3*Y0**3")
X = s.symbols("X0:3 Y0:3")
a,b,c,d,e,y = X
l,t,r,u,g,H = s.symbols("l t r u g H")
F = s.sympify(rec["F"], locals={str(x): x for x in X})
Af,Bf,Cf,Df = 1+b**6+c**6, l*b*(1+b**2*c), l*(1-l**2)*b/7, 1+l**6
assert s.expand(F.subs({a:1, e:l*d})-y**6-(Af+Bf*d**2+Cf*d**4+Df*d**6)) == 0
report = dict(upstream="8d14c89b7d19f5c8b79a2b813032ac75c409dee9",
              notebook_parent="3747ea89b233a83f7298fe6e1b0501ec744af58b",
              instance_blob=blob, input_sha256=sha256(raw).hexdigest(),
              python=sys.version.split()[0], sympy=s.__version__, pyyaml=yaml.__version__)
A,B,C,D = s.symbols("A B C D")
P = A*t**3+B*t**2+C*t+D
Q = s.expand(2*P*s.diff(P,t,2)-s.diff(P,t)**2)
assert s.expand(s.diff(Q,t)-12*A*P) == 0
mark = A*(t-r)**3+(H+g*t)**2
assert (2*mark*s.diff(mark,t,2)-s.diff(mark,t)**2).subs(t,r).expand()==0
cen = {A:1,B:0,C:0,D:1}
q0 = Q.subs(cen)
assert s.expand(q0-3*t*(t**3+4)) == 0 and s.degree(s.gcd(q0,s.diff(q0,t)),t) == 0
dr = {A:-r/3,B:-s.S(1)/3,C:r**2/6}
for i, di in dr.items():
    assert s.rem((s.diff(Q,i)+s.diff(Q,t)*di.subs(r,t)).subs(cen),q0,t) == 0
h = P.subs(t,u)/(A*(u-r)**3)
dh = {i:s.cancel((s.diff(h,i)+s.diff(h,r)*di).subs(cen)*(u-r)**4) for i,di in dr.items()}
assert s.expand(dh[A]+u*(1+r*u**2)) == 0
mix = s.expand(dh[B]+dh[C]/7)
assert s.expand(mix.subs(r,0)-(u**2/7-1)) == 0
for val in (mix,dh[A],u-r):
    assert s.gcd(s.resultant(val,r**3+4,r),u**2-7) == 1
report["constant_evaluation"] = dict(Q=str(s.factor(q0)), dr={str(i):str(j) for i,j in dr.items()},
                                     A_numerator=str(dh[A]), mixed_numerator=str(mix),
                                     exceptional_polynomial="u^2-7", other_sheet_gcds=[1]*3)
# Normalize z=alpha*t. Reuse A=1, B,C for B/alpha^2,C/alpha and r for rho.
x,v,U,T,W,k,p,j = s.symbols("x v U T W k p j")
alpha = s.Symbol("alpha", nonzero=True)
q = U+T*v+W*v**2
du = alpha*q
dk = -v/(3*alpha**2)+r**2*v/(42*alpha)
num = 3*alpha**3*q+(1-r**2*alpha/14)*v
assert s.expand(3*alpha**2*(du-dk)-num) == 0
assert s.cancel(s.diff(h,u).subs(cen).subs(u,0)+3/r**4) == 0
cross = 1+3*alpha**3*T-k*alpha
delta = cross**2-36*alpha**6*U*W
assert s.expand(s.discriminant(num,v)-delta.subs(k,r**2/14)) == 0
assert s.expand(delta.subs({k:0,U:p**2,W:1})-
                (1+3*alpha**3*(T-2*p))*(1+3*alpha**3*(T+2*p))) == 0
assert s.expand(delta.subs({T:-s.S(1)/6,U:s.S(1)/144,W:1})-(1-k*alpha)*(1-k*alpha-alpha**3)) == 0
k3 = s.Rational(2,343)
assert s.rem((r**2/14)**3-k3,r**3+4,r) == 0
special = (1-k*alpha)*(1-k*alpha-alpha**3)
for poly in [s.discriminant(special,alpha),s.resultant(special,alpha**3-1,alpha)]:
    assert s.gcd(poly,k**3-k3) == 1
N0,E0,a0 = s.symbols("N E a")
assert s.expand(2*N0+a0+3*E0-15 - (2*(N0-E0)+5*(E0-3)+a0)) == 0
f = (x-j)**9/(1+x**6)
end = 3+x**6+2*j*x**5
assert s.cancel(s.diff(f,x)-3*(x-j)**8*end/(1+x**6)**2) == 0
assert s.expand(s.diff(end,x)-2*x**4*(3*x+5*j)) == 0 and end.subs(x,0)==3
report["quadratic_jets"] = dict(polar_quadratic=str(num), discriminant=str(delta),
    k_cubed=str(k3), exceptional_squarefree=True, RH_boundary=[3,3,0],
    critical_factor=str(end), derivative=str(s.factor(s.diff(end,x))))
# Formal expansion on the zero slope with B,C small and D=1.
B1,C1 = s.symbols("B1 C1")
small = {A:1,B:B1*x,C:C1*x,D:1}
rr = -B1*x/3 + C1**2*x**2/12
def trunc(poly):
    return s.expand(poly).series(x,0,3).removeO().expand()
assert trunc(Q.subs(small).subs(t,rr)) == 0
s2 = trunc(P.subs(small).subs(t,rr))
Hs = trunc((P-t*s.diff(P,t)/2).subs(small).subs(t,rr))
density = trunc(Hs*(1-3*(s2-1)/2))
assert density == 1+B1*C1*x**2/3
assert s.expand(density.subs({B1:1/alpha**2,C1:1/(7*alpha)}).coeff(x,2)-1/(21*alpha**3))==0
z = s.Symbol("z")
assert s.cancel(1+z*x*s.diff(1+x**6,x)/(1+x**6)-(1+6*z)+6*z/(1+x**6)) == 0
def reduce_power(n):
    # A^(n-2/3)dc ~ coefficient * dc/alpha^2
    co = s.S(1)
    for i in range(min(0,n)+1,max(0,n)+1):
        zz = i-s.Rational(2,3)
        co *= (6*zz/(1+6*zz))**(1 if n>=0 else -1)
    assert co
    return str(co)
# A simple root j of U+T*v+W*v^2. Check the residue of v/q^2 at j.
expand_q = (T+2*W*j)*x+W*x**2
assert s.cancel(s.diff((j+x)*x**2/expand_q**2,x).cancel().subs(x,0)-T/(T+2*W*j)**3)==0
assert s.cancel(s.diff((j+x)*x**2/expand_q**2,x).cancel().subs({x:0,W:0,T:1})-1)==0
classes = [[m,(-2-m)%3,(-2-2*m)%3] for m in range(3)]
assert all(i or j for m,i,j in classes)
assert (6*s.Rational(2,3))/(1+6*s.Rational(2,3)) == s.Rational(4,5)
report["leading_classes_m_beta_third"] = classes
report["cyclic"] = dict(root_series=str(rr),density=str(density),reduction=[
    dict(m=m,alpha_exponent=-5-3*m,coefficient=str(s.Rational(reduce_power(-1-m))/21))
    for m in range(-8,9)])
# CM descent and an equivariant candidate. Check the isogeny by the chord law.
w = s.Symbol("w")
slope = -2*y/((w-1)*x)
xt = slope**2-x-w*x
yt = slope*(x-xt)-y
R = y*(9-y**2)/(3*(w-w**2)*(y**2-1))
def cm_zero(expr):
    num = s.fraction(s.cancel(expr))[0]
    assert s.rem(s.rem(num,x**3-y**2+1,x),w**2+w+1,w) == 0
cm_zero(yt-R)
cm_zero(xt**3-R**2+1)
for m in [(y+3)/(1-y),(y-3)/(y+1)]:
    cm_zero(R.subs(y,m)-R)
candidate = (w-w**2)*(1+t)/(1-t)
cm_zero(R.subs(y,candidate.subs(t,w*t))-R.subs(y,candidate))
report["symmetry"] = dict(ordinate=str(s.factor(R)),candidate=str(candidate),
                          translation_invariance=True)
report["scope"] = "Exact identities only. Geometric implications and unbounded arguments in the note."
(here/"checks.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8",newline="\n")
print("PASS",blob,"local formulas, four slopes, RH boundary, CM law and",len(report["cyclic"]["reduction"]),"power reductions")
