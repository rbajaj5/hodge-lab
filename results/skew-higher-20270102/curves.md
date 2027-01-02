# Curves combined with high branch contacts

These are additional deductions for a single ordinary curve center replacing the point of the [line test](proof.md). We use the [auxiliary divisor criterion](../skew-linear-20270102/orders.md) for both rows in [Benjamin Diamond’s test](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-20987964). At the generic point the curve has codimension three and discrepancy two, hence output order $m-2$.

Take at least two distinct smooth integral hyperplane sections $V(f,L_j)$, weights $(w_j,1)$ on $(f,L_j)$ and order $w_j$ with $6\mid w_j$ and $w_j\ge12$. Write $H=\prod L_j^{w_j}$ and $W=\deg H\ge24$. Give an irreducible curve $C$ generically off the branch ordinary order $m$. Write $g=fQ+HT$ as in the earlier two-point note, so $k=\deg g\ge W$ unless $f\mid g$. When $g=fQ$, $P=BQ$ works at the contacts and at $C$ since $f$ is generically a unit there.

## Nonlinear plane curves

Suppose $C$ is a degree-$d$ plane curve with $d\ge2$ spanning a plane $M$ with smooth integral section $f_M=f|_M$. Both rows interpolate for every $m,k$. There is no restriction on how many contact hyperplanes contain $M$.

Choose normal coordinates $u,v$ to $M$. Write $H=H_{\rm in}H_{\rm out}$ according to whether the corresponding hyperplane contains $M$ or does not contain $M$. Write $W_{\rm in},W_{\rm out}$ for their degrees.

In normal degree $j<m$, the coefficients of $g$ on $M$ are forms of degree $k-j$ divisible by the equation of $C$ to the power $m-j$. Indeed expand at the generic point in $u,v$ and a uniformizer of $C$ in $M$. Hence the first nonzero normal degree $\rho$ obeys
$$
 \rho\ge k-\frac{d(k-m)}{d-1}.
$$
Choose a general hyperplane $A$ containing $M$, avoiding all components of $g$. The auxiliary criterion with $F_0+mA$ settles $k>6+m$. Otherwise $\rho\ge k-12$, and even $\rho\ge k-9$ for $d\ge3$.

In the normal filtration modulo $f$, the associated graded ring is $(S_M/(f_M))[u,v]$ where $S_M$ is the homogeneous coordinate ring of the plane. Indeed the initial form of any multiple $fR$ is $f_M\operatorname{in}(R)$ since $f_M\ne0$. This graded ring is a domain. Since $H_{\rm out}|_M$ is a product of nonzero linear forms, $H$ has exact normal order $W_{\rm in}$ modulo $f$. Thus $T$ modulo $f$ has order at least $\rho-W_{\rm in}$. Unless $f\mid g$, this implies
$$
 \rho\le W_{\rm in}+\deg T=k-W_{\rm out}.
$$
If $W_{\rm out}>0$ the only remaining case is $W_{\rm out}=12$, $d=2$, $\rho=k-12$. Then $m=k-6$, and the initial form of $T$ modulo $f$ has full normal degree $\deg T$, with scalar coefficients. Comparing a nonzero coefficient in normal degree $\rho$ gives
$$
 A_1 C^6=A_2(L|_M)^{12}\pmod {f_M}
$$
for scalars $A_1,A_2$ with $A_2\ne0$. Here $C$ also denotes the conic equation and $L$ is the sole outside form. The difference is nonzero and factors into quadrics over $\mathbb C$, so the irreducible sextic $f_M$ cannot divide it.

If $W_{\rm out}=0$, write $I_C=(u,v,C)$ using the plane equation lifted independently of $u,v$. The coefficient divisibility gives $g\in I_C^m$. In the quotient by $(H)+I_C^m$, the normal degree-$j$ part is a direct sum of copies of $S_M/(C^{\max(m-j,0)})$ since $H$ involves only $u,v$. Multiplication by $f_M$ is injective on every piece as $C\nmid f_M$. The filtration is finite, so multiplication by $f$ is injective on the quotient. Hence $Q\in (H)+I_C^m$ and we may take $P=B$ times its $I_C^m$ term.

## Rational normal quartics

Suppose $C$ is a rational normal quartic meeting $F_0$ in 24 distinct points. Both rows interpolate for every $m,k$. It suffices that some point of $C\cap F_0$ lies outside both contact hyperplanes when $W=24$.

Use coordinates $[1:t:t^2:t^3:t^4]$ on the usual affine chart of $C$. Its secant variety has equation $D=\det(x_{i+j})_{0\le i,j\le2}$. A general sum of two distinct point vectors with nonzero coefficients gives a rank-two matrix and the kernel quadratic recovers the two parameters. Thus the irreducible secant variety has dimension three. The determinant is irreducible since it is linear in $x_4$ with coefficient $x_0x_2-x_1^2$ coprime to the constant part (set $x_0=1,x_1=x_2=0$). It has order two at a general point of $C$ since rank one forces vanishing of its first derivatives and at $[1:0:0:0:0]$ the quadratic term $x_2x_4-x_3^2$ is nonzero.

Remove $D^a$ from $g$ with $a$ maximal. Each contact has value zero on $D$ since a cubic cannot vanish identically on a smooth integral sextic hyperplane section unless divisible by that hyperplane. The residual polynomial retains all the contact conditions with ordinary order $\max(0,m-2a)$. For $D^a$ alone take contact orders zero and ordinary order $\min(m,2a)$, where $P=0$ works. Combine interpolants by the product rule. Explicitly if $g=D^a g'$ and $P'$ handles $g'$, use $D^aP'$. The extra derivative term $Bg'\nabla D^a$ has order at least $m-1$ along the curve for $a>0$ and at least $w_j$ at each contact. Use $k,m,g$ for the remaining data.

Now $k\ge 2m$ by restricting to general chords, since otherwise $D\mid g$. Assuming $f\nmid g$, one has $k\ge W\ge24$. The auxiliary divisor $F_0+(m/2)(D=0)$ has degree $6+3m/2\le 6+3k/4\le k$, avoids all components of $g$ and suffices unless both inequalities are equalities. This leaves $k=W=24$, $m=12$. Here $g=fQ+cH$ with $c\ne0$ constant. Since $C\subset V(g)$, all 24 points of $C\cap F_0$ must lie on the two contact hyperplanes, which together cover at most eight. This is impossible.

These are algebraic deductions using Hodge Lab’s earlier auxiliary divisor criterion. No computer calculation of ranks or protected verification was performed here.
