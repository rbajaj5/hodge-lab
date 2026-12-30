"""Identities at lambda = 0. The Hodge and trace deductions are in the note."""
import json
from pathlib import Path
import sympy as S

assert __debug__
out = Path(__file__).resolve().parent
pins = json.loads((out / "checks.json").read_text(encoding="utf-8"))
assert pins["input_blob"] == "2eb2d72427b8cca49a49029c930fe4aa88b81720"
x, b, c, t, w, u, v = S.symbols("x b c t w u v")
A = 1+b**6+c**6
norm = x**3+1
assert S.expand(2*norm*S.diff(norm,x,2)-S.diff(norm,x)**2-3*x*(x**3+4)) == 0
# The two slopes s = +/-sqrt(P) are nonzero on each root.
assert S.gcd(norm, 3*x*(x**3+4)) == 1
def dim(n):
    # alpha^j component, up to a common canonical character shift.
    return [(n-2*j+1)*(n-2*j+2)//2 if n>=2*j else 0 for j in range(3)]
def difference(a,b):
    return [x-y for x,y in zip(a,b)]
twists = {i:dim(1+i) for i in range(7)}
flex = {d:twists[2*d] for d in (1,2,3)}
assert sum(flex[2]) == 34 and max(flex[3]) == 36
incidence = {d:difference([3*z for z in twists[d]],twists[0]) for d in (1,2,3)}
assert sum(incidence[2])==36 and incidence[3]==[42,18,3]

# Example 5. No homogeneity requirement in the affine plane.
P = b*(c+1)+b**6
Q = b*(c**2+1+b**2+b**8)
F = x**3+1-(u*x+v)**2
line = {u:w**2*P/2, v:1+w**3*Q/2}
initial = S.cancel(F.subs(line).subs(x,w*x)/w**3).subs(w,0)
assert S.expand(initial-(x**3-P*x-Q))==0
jac = S.factor(S.Matrix([P,Q]).jacobian([b,c]).det())
assert jac!=0
assert P.subs(b,0)==0 and Q.subs(b,0)==0 and S.diff(Q,b).subs(b,0)==c**2+1
disc = S.discriminant(initial,x)
d1 = S.factor(disc.subs(b,1))
assert S.degree(d1,c)==4 and S.gcd(d1,S.diff(d1,c))==1
assert S.gcd(d1,A.subs(b,1))==1

# Example 6. Odd Kummer extension of the generic line field.
D = S.discriminant(F,x)
assert F.subs({u:2,v:-1}).expand()==x**3-4*x**2+4*x
assert D.subs({u:2,v:-1})==0 and S.diff(D,v).subs({u:2,v:-1})!=0
assert S.factor(S.Matrix([b**3,c**3]).jacobian([b,c]).det())==9*b**2*c**2
assert S.Matrix([b**3,c**3]).jacobian([b,c]).subs({b:0,c:0}).is_zero_matrix
assert D.subs({u:0,v:0})==-27 and A.subs({b:0,c:0})==1
result = dict(input_blob=pins["input_blob"], sympy=S.__version__,
              twists=twists, flex=flex, incidence_trace_free=incidence,
              nonhomogeneous=dict(P=str(P), Q=str(Q), jacobian=str(jac),
                                 discriminant_b1=str(d1)),
              moving=dict(discriminant=str(D),transversal=str(S.diff(D,v).subs({u:2,v:-1})),
                          center_disc=-27),
              scope="Further line constructions. Symbolic checks and dimension counts only.")

# Root r=0 along b=0 and a product with the genus-two curve.
F0 = (1+c**6)*t**3+1+w**6
mark = 2*F0*S.diff(F0,t,2)-S.diff(F0,t)**2
assert mark.subs(t,0)==0 and S.expand(S.diff(mark,t).subs(t,0)-12*(1+c**6)*(1+w**6))==0
assert S.gcd(1+w**6,6*w**5)==1
top = [1,2]  # d lambda / H and lambda d lambda / H
opposite = sorted((-i)%6 for i in top)
assert set(top).isdisjoint(opposite)
assert S.gcd(x**3+1,3*x**2)==1
assert 1+2**6>1  # when c^n = -1, |c^6|=1
result["product"] = dict(top=top, inverse=opposite, common=sorted(set(top)&set(opposite)),
                         derivative=str(S.factor(S.diff(mark,t).subs(t,0))),
                         family="u=b, v=c^n, n>=2")

(out/"zero.json").write_text(json.dumps(result, indent=2)+"\n", encoding="utf-8",newline="\n")
print("PASS",flex,incidence,jac,d1)
