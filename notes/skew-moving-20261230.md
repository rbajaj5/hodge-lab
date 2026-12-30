# Moving elliptic points on the skew sextic

**30 December 2026 · #127 remains open.** We constructed explicit moving points and tested whether they could recover the required three forms. They fail for two different reasons. One obstruction depends only on the first nonzero terms of the pencil. Another uses two sheets of the marked cubic together. These are **conditional notebook arguments** using the results of Benjamin Diamond's draft. They give no exclusion for arbitrary points.

[Fixed target](https://github.com/hodge-computer/sextics/blob/8d14c89b7d19f5c8b79a2b813032ac75c409dee9/data/one-reflection-skew/instance.rec) · [Exact checks](../results/skew-moving-20261230/checks.json) · [Reproduction script](../results/skew-moving-20261230/moving.py) · [Residue plot](../results/skew-moving-20261230/residue.png) · [Cyclic symmetry argument](skew-cyclic-symmetry-20261230.md) · [Batch record](research-batch-20261230.md)

## Inputs and success test

We use the [Diamond–Burns moving-point construction](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-20635659), [Ben Burns' arithmetic work](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-20497365), [holomorphic refinement](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-20643477) and [Benjamin Diamond's December 27 post](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-20818671). References by number below are to [his attached draft](https://github.com/user-attachments/files/36909598/one-reflection-skew.pdf). In particular we take Proposition 1.1, Theorem 1.2, Lemma 5.2 and Theorem 5.1 as inputs. We adapt the expansion in the proof of Lemma 6.1 to a different curve and also use coefficients beyond the first.

The protected source is $X_0^3Y_0^3$ at $q=1$. In the chart $a=X_0=1$, take $b=X_1$, $c=X_2$, $\lambda=Y_1/Y_0$. As in the draft, $A$ below is a **cubic coefficient**, distinct from the source. Set

$$
P(t)=At^3+Bt^2+Ct+D,\quad
A=1+b^6+c^6,\quad B=\lambda b(1+b^2c),\quad C=\lambda(1-\lambda^2)b/7,\quad D=1+\lambda^6.
$$

Use $\alpha^3=A$, $P(t)=A(t-r)^3+(H+gt)^2$, $s=H+rg$, $s^2=P(r)$ and $g=P'(r)/(2s)$. The slope $r$ solves $Q=2PP''-(P')^2=0$. On the marking with field $L=\mathbf C(b,c,\lambda,\alpha,r,s)$ the required space is

$$
\mathcal B=\langle\beta,c\beta,b\lambda\beta\rangle,\qquad
\beta=\frac{H}{\alpha^2s^2}\,db\wedge dc\wedge d\lambda.
$$

A successful point has nonzero projected trace with a global holomorphic coefficient. Theorem 1.2 requires the **same point** to recover all of $\mathcal B$. For a pencil $h$ the tests below concern every point algebraic over $\mathbf C(h)$, with no bound on its degree. Replacing a pencil by a nonconstant rational reparametrization preserves this set of points.

## First construction · a cubic that survives symmetry

Let $\zeta$ be a primitive cube root of unity. Put

$$
h=b\lambda/\alpha^2,\qquad
t=(\zeta-\zeta^2)\frac{1+h}{1-h},\qquad q=(z,t),\quad z^3=t^2-1.
$$

This gives a moving point of $E:y^2=x^3+1$. The transformation $\alpha\mapsto\zeta\alpha$ rotates $h$ by $\zeta$. The chosen ordinate passes the [dependent-orbit test](skew-cyclic-symmetry-20261230.md) because this rotation induces a permutation of the three branch values. The first residue for $\beta$ below is just $dc$, which is exact. The third member of $\mathcal B$ stops the construction.

### Why a residue of an angular coefficient has to be exact

Work at the generic point of $b=\lambda=0$, with $A_0=1+c^6$ and $\alpha_0^3=A_0$. Here $P$ has distinct roots, $Q'=12AP$, and the marking is étale. The four normalized slopes $\rho=\alpha_0 r$ are $0$ and the roots of $\rho^3=-4$. The factors $H,s$ are units. Choose a sheet. Write $b=Z,\ \lambda=Zv$ or interchange them. If a local parameter of the pencil at the image of this curve has expansion

$$
x=Z^d L(v,c)+O(Z^{d+1}),\qquad L\ne0,\quad d>0,
$$

take $x=R^{dN}$, where $N$ is divisible by the ramification indices of a splitting curve above $x=0$. After a finite extension of the angular coefficient field, formal inversion gives $Z=R^N L^{-1/d}(1+O(R^N))$. This is a calculation at the generic direction, where $L$ is invertible.

For each member of $\mathcal B$, every coefficient of $d\log R$ in this expansion has **exact one-form residues** in the angular variables. Here and below a residue is taken along a divisor, for instance a simple root of a polynomial in $v$. To see the necessity, Lemma 5.2 writes the pulled-back member as a sum of curve differentials wedged with global holomorphic two-forms. Over the formal disk each curve differential is a series of positive powers of $R$ times $d\log R$ with constant coefficients. Properness extends the lift to the disk. A two-form expands as

$$
\sum_{\ell\ge0}R^\ell(d\log R\wedge\theta_\ell+\psi_\ell).
$$

Closedness gives $\ell\psi_\ell=d_{\rm ang}\theta_\ell$. For $\ell=0$, $\psi_0$ is the pullback along the center of a holomorphic form, regular on a smooth projective model after resolving the center map. Thus each angular coefficient is holomorphic modulo an exact rational form. Taking a divisorial residue kills the regular part and takes an exact form to an exact form up to sign, as seen by differentiating Laurent expansions. One can first trace down to any intermediate field where the coefficient is defined. Normalized trace commutes with differentiation and preserves regularity of top forms on smooth models, as in the local power-map calculation of Lemma 5.4. Equivalently one may take residues upstairs, divide by the ramification index and trace on the residue curve. This argument only needs the splitting identity.

### A test robust under higher-order changes

Suppose that on one such sheet a pencil has, up to a parameter change and a nonzero constant factor, the expansion

$$
x=\alpha_0^m(U b^2+T b\lambda+W\lambda^2)+O((b,\lambda)^3),
\qquad m\in\mathbf Z,\quad U,T,W\in\mathbf C,\quad T(T^2-4UW)\ne0.
$$

**No point over this pencil succeeds.** Write $q(v)=U+Tv+Wv^2$. Up to nonzero constants the leading angular forms of $\beta$ and $b\lambda\beta$ at orders $2N$ and $4N$ are respectively

$$
\alpha_0^{-2-m}\frac{dv\wedge dc}{q(v)},\qquad
\alpha_0^{-2-2m}\frac{v\,dv\wedge dc}{q(v)^2}.
$$

Indeed $db\wedge dc\wedge d\lambda$ supplies $Z^2d\log Z$ times the angular volume up to sign. At a finite simple root $j$ of $q$, the two rational factors have residues $1/q'(j)$ and $T/q'(j)^3$. Both are nonzero, including for a linear $q$.

On the curve $\alpha_0^3=1+c^6$, the differential $\alpha_0^i dc$ is **never exact when $3\nmid i$**. In fact

$$
d(cA_0^z)=\big((1+6z)A_0^z-6z A_0^{z-1}\big)\,dc.
$$

For $z$ in either nonintegral third-integer class, both multipliers are nonzero. Modulo exact forms this reduces to a nonzero multiple of $dc/\alpha_0$ or $dc/\alpha_0^2$. Both are nonzero holomorphic forms. At the six branch points $dc$ has order two, and at infinity $\alpha_0$ has pole order two. An exact rational differential regular on a projective curve has a primitive without poles, hence is zero. Now $-2-m$ and $-2-2m$ cannot both be divisible by three. This proves the test. For the opening candidate $m=-2$, it is the third member that gives $\alpha_0^2dc$, equivalent to $(4/5)dc/\alpha_0$.

### Second check using only the first form

For the exact pencil $h=b\lambda\alpha^m$, use the zero slope and $s=1$ at the center. Put $b=R^Nv^{-1/2}$, $\lambda=R^Nv^{1/2}\alpha^{-m}$. The Jacobian gives, up to orientation,

$$
\beta=N R^{2N}\alpha^{-2-m}\frac{H}{s^2}\,d\log R\wedge d\log v\wedge dc.
$$

Terms from differentiating $\alpha$ vanish in the wedge. Write $B'=B/\alpha^2,\ C'=C/\alpha$. Here $D-1$ and $\alpha-\alpha_0$ have order at least $6N$. The zero root of the normalized quartic starts at $-B'/3+(C')^2/12$ through quadratic order in $B',C'$ at $D=1$. Thus $H/s^2=1+B'C'/3+O(R^{6N})$. At order $6N$, after removing the common factor $N$, the residue is

$$
\frac{1}{21}\alpha_0^{-5-3m}\,dc.
$$

This is nonexact for every integer $m$. For $m=-2$ its class is $(2/63)dc/\alpha_0^2$. This higher coefficient uses the exact pencil. Arbitrary higher terms can change it, which is why the preceding two-form test matters.

![Computed nonzero coefficients at order 6N](../results/skew-moving-20261230/residue.png)

[Figure source](../results/skew-moving-20261230/figures.py). The 17 values show a finite part of the exact reduction. The recurrence proves the unrestricted exponent statement.

## Second construction · evaluate the marked cubic

Use a rational evaluation parameter $u$ on the base. For $Z_0^6=P(u)$ take the point furnished by Proposition 1.1,

$$
Q_u=\left(\frac{-\alpha(u-r)}{Z_0^2},\frac{H+gu}{Z_0^3}\right),\qquad
h_u=\frac{P(u)}{A(u-r)^3}.
$$

The equation holds identically. The coordinates have cube $-1/h_u$ and square $1-1/h_u$ respectively. A successful evaluation would give the required moving point. We test the entire pencil, including other points algebraic over it.

### Nonzero constant evaluations

Take $b=c=\lambda=0$. Here $A=D=1$, $B=C=0$, and $\beta$ is nonzero. Implicit differentiation gives $r_A=-r/3$, $r_B=-1/3$, $r_C=r^2/6$. For fixed $u\ne0$, multiply the derivatives $h_A$ and $h_B+h_C/7$ by $(u-r)^4$. The numerators are

$$
-u(1+ru^2),\qquad
(u^2+u/7)(u-r)+(u^3+1)(-1+r^2/14).
$$

At $r=0$ these are both nonzero except when $u^2=7$. In that case any $r^3=-4$ works. The resultants of both numerators and of $u-r$ against $r^3+4$ are separately coprime to $u^2-7$.

All first derivatives in $b,c,\lambda$ vanish. The mixed $b,\lambda$ Hessian block is invertible with zero diagonal. Its two first derivatives vanish along $b=\lambda=0$ for all nearby $c$, so the implicit function theorem gives this curve as their entire common local zero set. Along it the remaining derivative is $6c^5 h_A$, vanishing only at the origin locally. Theorem 5.1 excludes the entire pencil. This uses regularity of $h_u$ there, even if the particular radical formula degenerates there.

### Evaluation parameters with a quadratic leading part

Now suppose $u$ is regular at the generic point of $b=\lambda=0$ and

$$
u=U(c)b^2+T(c)b\lambda+W(c)\lambda^2+O((b,\lambda)^3).
$$

Here $u$ is the evaluation parameter, with coefficients in $\mathbf C(c)$. We exclude every such pencil when **either $UW=0$ or all three coefficients are constant**. Higher terms are unrestricted. In particular this includes $u=0$ as well as moving evaluations like $u=b\lambda/(1+c^2)+b^3$ and $u=b^2+\lambda^2$.

Set $b=Z,\lambda=Zv$, $q(v)=U+Tv+Wv^2$, $P_0=1+3A_0T$, and

$$
L_\rho(v)=3A_0 q(v)+(1-k\alpha_0)v,\qquad
k=\rho^2/14,\qquad
\Delta_\rho=(P_0-k\alpha_0)^2-36A_0^2UW.
$$

Here $\Delta_\rho$ is the quadratic discriminant, unrelated to $\operatorname{disc} P$. Normalize by the variable $\alpha t$. The slope becomes

$$
\alpha r=\rho+Z^2\left(-\frac{v}{3\alpha_0^2}+\frac{\rho^2v}{42\alpha_0}\right)+O(Z^3).
$$

Consequently $\alpha(u-r)=-\rho+Z^2 L_\rho/(3\alpha_0^2)+O(Z^3)$ and $P(u)=1+O(Z^4)$. On a nonzero slope, $h_u-1/4$ has leading term a nonzero constant times $Z^2 L_\rho/\alpha_0^2$. On the zero slope, $1/h_u$ starts with $Z^6(L_0/(3\alpha_0^2))^3$ whenever $L_0$ is nonzero. In either case inversion of the leading power in the angular calculation cancels the factor $\alpha_0^{-2}$ in $\beta$. We obtain $dv\wedge dc/L_\rho$ and its multiple by $c$, up to nonzero constants. At a simple root the necessary residue test is exactness of both

$$
dc/\sqrt{\Delta_\rho},\qquad c\,dc/\sqrt{\Delta_\rho}.
$$

The linear case uses its linear coefficient in place of the square root. Swapping $b,\lambda$ is allowed when the other direction is needed. Exactness descends by trace to the field of the displayed differential.

### Two slopes together when $UW=0$

Choose a nonzero slope, so $k^3=2/343$. We must have exactness for the denominator $P_0-k\alpha_0$. If $P_0=0$ identically, $dc/\alpha_0$ already contradicts this. Otherwise the zero slope also requires exactness for denominator $P_0$.

Write $n$ for the degree of the numerator of reduced $P_0$ and $e$ for numerator degree minus denominator degree. We need $e\ge3$. Otherwise at infinity on a branch where the leading $\alpha_0$ term does not cancel, $c\,dc/(P_0-k\alpha_0)$ has a nonzero residue. At least one of the three branches works. Every finite zero of $P_0$ must have multiplicity at least three. A simple zero gives a residue, and at a double zero $j$ the combination $(c-j)dc/P_0$ has a residue. The same applies to $P_0-k\alpha_0$ away from ramification.

Let $a_0$ count the distinct common zeros of $P_0$ and $A_0$. Consider the rational function

$$
F_0=P_0^3/(k^3 A_0),\qquad d_0=3n-a_0.
$$

It has degree $d_0$. There are at most $n/3$ distinct zeros, at most $n-e+7-a_0$ poles including infinity, and at most $d_0/3$ points over one. Indeed the last fiber avoids the six branch points and infinity, and each contact is a zero of $P_0-k\alpha_0$ on an unramified sheet. Riemann–Hurwitz bounds the total number of distinct points in these three fibers below by $d_0+2$. Hence

$$
2n+a_0+3e\le15.
$$

As $n\ge e\ge3$, only $n=e=3,\ a_0=0$ remains. Then $P_0$ is a constant times $(c-j)^3$ and the fiber over one must consist of three triple points. Away from $j$ and the poles the derivative has numerator proportional to $3+c^6+2jc^5$. Its derivative is $2c^4(3c+5j)$ and the constant term is nonzero. It cannot have three distinct double roots. This closes the last case.

### Constant coefficients with $UW\ne0$

On the zero slope $\Delta_0=(1+\delta A_0)(1+\eta A_0)$ where $\delta,\eta=3(T\pm2\sqrt{UW})$ are distinct. If neither is $-1$, the nonconstant factors have simple, disjoint roots. Their product has degree six or twelve, so $dc/\sqrt{\Delta_0}$ is a nonzero holomorphic differential on the smooth double cover.

Suppose $\delta=-1$ after interchanging the two factors. If $\eta\ne0$, exactness of the second residue would supply a primitive of $dc/(c^2Y)$ on $Y^2=1+\eta+\eta c^6$, up to a scalar. Its odd part has the form $R(c)Y$. It can have at most simple poles above zero and no others. Even at a branch point a pole of $R$ would give a pole of $RY$. At infinity $R$ must decay to order at least three, impossible for a nonzero rational function with only a possible simple pole at zero.

Finally if $\{\delta,\eta\}=\{-1,0\}$, take the nonzero slope. We get

$$
\Delta_\rho=(1-k\alpha_0)(1-k\alpha_0-\alpha_0^3).
$$

Its four roots in $\alpha_0$ are simple and avoid $\alpha_0^3=1$, by the discriminant and resultant checks for $k^3=2/343$. Thus its finite zeros on the curve $\alpha_0^3=1+c^6$ are simple. At infinity it has poles of order eight. Again $dc/\sqrt{\Delta_\rho}$ is nonzero holomorphic after adjoining the root.

### The second chart and what stays open

At $\lambda=\infty$ put $l=1/\lambda$. The new polynomial is $l^6P(t/l^2)$ with coefficients $A,l b(1+b^2c),l(l^2-1)b/7,1+l^6$. The evaluation becomes $l^2u$. The pencil is unchanged, the normalized slope scales by $l^2$, $s,H$ by $l^3$, and the nonvanishing net member in this chart must be checked. In fact $\beta$ itself acquires a factor $l$ and the third member $b\lambda\beta$ acquires a factor $b$. The preceding residue argument with a unit volume form therefore does **not** transfer directly. We leave this chart open.

The remaining construction problem includes moving evaluations with different leading terms, unrestricted marked ordinates and points varying in more than one independent parameter. The [symmetry reduction](skew-cyclic-symmetry-20261230.md) narrows the cyclic search. A useful next test is an ordinate for which $t$ and its $\alpha$-translate are algebraically independent and whose leading term evades the two-residue test. Success still requires global holomorphic coefficients giving a nonzero projected trace. No such point or polynomial certificate was found here.
