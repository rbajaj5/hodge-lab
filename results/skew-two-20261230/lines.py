"""Exact identities for S3 lines, special fibers and cyclic ordinates."""
from pathlib import Path
import hashlib
import json
import math
import sys
import sympy as S
import yaml

assert __debug__, "Use Python with assertions enabled"
out = Path(__file__).resolve().parent
prev = out.parent / "skew-moving-20261230"
raw = (prev / "instance.rec").read_bytes().replace(b"\r\n", b"\n")
blob = hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()
assert blob == "2eb2d72427b8cca49a49029c930fe4aa88b81720"
rec = yaml.safe_load(raw.decode("utf-8"))
assert (rec["id"], rec["q"], rec["A"]) == ("one-reflection-skew",1,"X0**3*Y0**3")
X = S.symbols("X0:3 Y0:3")
a,b,c,d,e,y = X
l,r,t,x,w,h = S.symbols("lambda r t x w h")
A = 1 + b**6 + c**6
B = l*b*(1+b**2*c)
C = l*b*(1-l**2)/7
D = 1+l**6
P = A*t**3 + B*t**2 + C*t + D
F = S.sympify(rec["F"], locals={str(z):z for z in X})
assert S.expand(F.subs({a:1,e:l*d})-y**6-d**6*P.subs(t,d**-2)) == 0
Q = S.expand(2*P*S.diff(P,t,2)-S.diff(P,t)**2)
assert S.expand(S.diff(Q,t)-12*A*P) == 0
for L in [1,2,3,4]:
    test = {l:L,b:0,c:0}
    assert P.subs(test)==t**3+1+L**6
    assert S.degree(S.gcd(Q.subs(test),S.diff(Q,t).subs(test)),t)==0

# Weights of (alpha,g,x0,H) for rho. Elliptic basis 1,x0,x0^2,H.
shift = (2+3+2-3)%6
assert shift == 4
def ambient(n, poles, extra=0):
    v = [0]*6
    elliptic = [(0,0),(1,0),(2,0),(0,1)] if poles else [(0,0)]
    for i in range(n//2+1):
        for j in range(n//2+1-i):
            k = n-2*(i+j)
            for u,z in elliptic:
                index=(shift+2*i+3*j+2*u+3*z+extra)%6
                v[index] += math.comb(k+2,2)
    return v

def combined(*entries):
    return [sum(q*arr[k] for q,arr in entries) for k in range(6)]

def on_T(n):
    v = ambient(n,True)
    cut = ambient(n-2,False)
    extra = ambient(n-2,False,1)
    total = combined((1,v),(-1,cut),(1,extra))
    assert min(total)>=0
    return dict(degree=n,ambient=v,first_cut=cut,extra_H1=extra,total=total)

def surface(n):
    main,cut4,cut6 = [on_T(5+n-i) for i in (0,4,6)]
    v = combined((1,main["total"]),(-1,cut4["total"]),(-1,cut6["total"]))
    assert min(v)>=0
    return dict(twist=n,main=main,cut4=cut4,cut6=cut6,dimensions=v,total=sum(v))

S0,S1 = surface(0),surface(1)
assert S0["dimensions"]==[34,34,37,23,34,26] and max(S0["dimensions"])<44
assert S1["dimensions"]==[49,50,55,37,50,43] and max(S1["dimensions"])<3*44
zeta,alpha,g,x0,H = S.symbols("zeta alpha g x0 H")
eqs=[alpha**3-A,H**2-x0**3-D,2*g*H+3*alpha*x0**2-C,g**2-3*alpha**2*x0-B]
sigma={b:zeta*b,c:zeta*c,g:zeta**2*g,x0:zeta*x0}
for eq,k in zip(eqs,(0,0,2,1)):
    err=(eq.subs(sigma)-zeta**k*eq).subs(l,1)
    assert S.rem(S.expand(err),zeta**3-1,zeta)==0
assert S.rem((t**3-zeta)*(t**3-zeta**2)-S.cyclotomic_poly(9,t),zeta**2+zeta+1,zeta)==0

def certificate(label,u,v,coordinate,variable,w0):
    # y=u*x+v. Local root tests at w=1 (Eisenstein) and w=2 (transposition).
    f = x**3+1-(u*x+v)**2
    assert S.cancel(f.subs(w,1)-x**3)==0
    assert S.cancel(f.subs(w,2)-x*(x-2)**2)==0
    h1 = S.factor(S.diff(f,w).subs({w:1,x:0}))
    h2 = S.factor(S.diff(f,w).subs({w:2,x:2}))
    assert h1!=0 and h2!=0
    # d_w disc(x^3+1-(u*x+v)^2) at u=2,v=-1 = -32*d_w f(2).
    p,q = S.symbols("p q")
    disc = S.discriminant(x**3+1-(p*x+q)**2,x)
    for var in (p,q):
        ratio = S.diff(disc,var).subs({p:2,q:-1})/S.diff(9-(2*p+q)**2,var).subs({p:2,q:-1})
        assert ratio == -32
    jac = S.diff(u,w)*S.diff(v,variable)-S.diff(v,w)*S.diff(u,variable)
    assert S.cancel(jac)!=0
    data = dict(label=label,center=w0,parameter=str(variable),u=str(u),v=str(v),
                eisenstein=str(h1),double_root_derivative=str(h2),
                discriminant_derivative=str(S.factor(-32*h2)))
    if coordinate is not None:
        initial = S.cancel(f.subs(x,w*x)/w**3).subs(w,0)
        assert S.cancel(initial-coordinate)==0
        assert S.discriminant(initial,x)!=0
        data.update(residual=str(S.factor(initial)),jacobian=str(S.factor(jac)))
    else:
        assert S.cancel(w*(y-u*x-v)).subs(w,0).expand()==4*x-4*h
        data["vertical_limit"]="x=h"
        data["independence"]="u depends only on w and v has pole with nonconstant residue 4h"
    return data

def flex(label,U,V,variable,expected):
    u=w**2*(1-w)*((1-w/2)*U-w/4)
    v=1+w**3*(1-w)*((1-w/2)*V+w/8)
    return certificate(label,u,v,expected,variable,1)

examples=[
    flex("split velocities",(1+c+c**2)/2,-c*(1+c)/2,c,(x-1)*(x-c)*(x+1+c)),
    flex("cyclic residue",0,b/2,b,x**3-b),
    certificate("moving vertical limit",4*(w-1)/w,3-2*w+2*(w-1)*(w-2)*h/w+
                w*(w-1)**2*(w-2)**2*b,None,h,2)
]
# h=x0/65^(1/3) varies in this last example. Its derivative in w is killed
# at w=1,2 by interpolation, and independence is checked at the pole w=0.
U,V,k,L = S.symbols("U V k L")
norm = x**3+U*x**2+V*x+L
quart = S.expand(2*norm*S.diff(norm,x,2)-S.diff(norm,x)**2)
for var,val in [(U,-S.S(1)/3),(V,x**2/(6*L))]:
    eq = (S.diff(quart,var)+S.diff(quart,x)*val).subs({U:0,V:0})
    assert S.rem(S.cancel(eq*6*L),x**3+4*L,x)==0
alpha_star=14*65/(k**2*(1-4))
assert S.cancel(-2/(3*alpha_star**2)+2*(1-4)*k**2/(42*65*alpha_star))==0
assert S.cancel((alpha_star**3).subs(k**6,(4*65)**2)) != 1
# Check the monic relation and the growth exponents for the separate cyclic test.
Af,Bf,Cf,Df = S.symbols("A B C D")
T = Af*t**3+Bf*t**2+Cf*t+Df
W = g**2-Bf
rel = W**4+4*Bf*W**3+18*Af*Cf*W**2+108*Af**2*Df*W+27*Af**2*(4*Bf*Df-Cf**2)
assert S.cancel(27*Af**2*(2*T*S.diff(T,t,2)-S.diff(T,t)**2).subs(t,W/(3*Af))-rel)==0
assert S.Poly(rel,g).LC()==1
degrees = {tuple(sum(u*v for u,v in zip(term,wts)) for wts in
                 [(6,4,2,0,2),(0,2,4,6,1)]) for term in S.Poly(rel,Af,Bf,Cf,Df,g).monoms()}
assert degrees=={(16,8)}

# Independent enumeration by individual monomials, retaining the second action.
# The offsets record the weights of the equations used as multipliers.
def monomials(n,poles,off=0,coh=0):
    ans=[[0]*3 for _ in range(6)]
    E=[(0,0),(1,0),(2,0),(0,1)] if poles else [(0,0)]
    for i in range(n//2+1):
        for j in range(n//2+1):
            for ib in range(n-2*i-2*j+1):
                for ic in range(n-2*i-2*j-ib+1):
                    for ix,ih in E:
                        first=(4+2*i+3*j+2*ix+3*ih+coh)%6
                        second=(2+ib+ic+2*j+ix+off-coh)%3
                        ans[first][second]+=1
    return ans

def expr(*terms):
    return [[sum(sgn*M[i][j] for sgn,M in terms) for j in range(3)] for i in range(6)]

def cut(n,off):
    return expr((1,monomials(n,True,off)),(-1,monomials(n-2,False,off+2)),
                (1,monomials(n-2,False,off+2,1)))

both=[]
for twist in range(3):
    bound=expr((1,cut(5+twist,0)),(-1,cut(1+twist,1)),(-1,cut(twist-1,0)))
    assert list(map(sum,bound))==surface(twist)["dimensions"]
    assert max(map(max,bound))<44
    both.append(bound)

# A residual cubic over each fiber component with genuine S3, even at w=0.
p3,q3 = b*c,b*(c**2+b**2)
phi=x**3-p3*x-q3
assert S.expand(
    S.det(S.Matrix([p3,q3]).jacobian([b,c]))-b*(c**2-3*b**2))==0
assert S.rem(S.expand(phi.subs({x:zeta*x,b:zeta*b,c:zeta*c})-phi),zeta**3-1,zeta)==0
disc3=S.factor(S.discriminant(phi,x))
quartic=S.cancel(disc3/b**2).subs(c,1)
assert S.degree(quartic,b)==4 and quartic.subs(b,0)!=0
assert S.degree(S.gcd(quartic,S.diff(quartic,b)),b)==0
assert S.cancel(q3/b).subs(b,0)==c**2
examples.append(flex("S3 residue",p3/2,q3/2,b,phi))
# In the trace equations the only remaining coefficient is the X^2 moment.
p0,q0 = S.symbols("p q")
comp = S.Matrix([[0,0,q0],[1,0,p0],[0,1,0]])
trace_matrix=S.Matrix(3,3,lambda i,j:(comp**(i+j)).trace())
assert S.expand(trace_matrix.det()-(4*p0**3-27*q0**2))==0
assert (trace_matrix * (3*comp**2-p0*S.eye(3)).inv()[:,0]).applyfunc(S.cancel)==S.Matrix([0,0,1])

result = dict(both_characters=both,residual_disc=str(disc3),trace_matrix=trace_matrix.applyfunc(S.expand).__str__(),
              upstream="8d14c89b7d19f5c8b79a2b813032ac75c409dee9",
              parent="7582c6e1766ea18569952aa11aedf784b2994dba",input_blob=blob,
              python=sys.version.split()[0],sympy=S.__version__,pyyaml=yaml.__version__,
              surface=S0,twisted=S1,required=[44,132],lines=examples,
              critical_alpha_cubed=str(S.cancel((alpha_star**3).subs(k**6,(4*65)**2))),
              slope_relation=str(rel),growth=list(next(iter(degrees))),
              scope="Polynomial, jet and character identities. Geometric deductions in the notes.")
(out/"checks.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8",newline="\n")
print("PASS",blob,S0["dimensions"],S1["dimensions"],len(examples),"lines")
