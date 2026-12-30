# Polynomial ordinates and cyclic cubic points on the skew sextic

**Conditional notebook argument.** Use Benjamin Diamond’s [discussion draft](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-20818671), [*Elliptic traces and divisor support on the skew sextic*](https://github.com/user-attachments/files/36909598/one-reflection-skew.pdf), specifically Proposition 1.1, Theorem 1.2, the marking degree and irregularity from §2, and the forward direction of Theorem 4.1. The argument below concerns the individual cyclic graph. It supplies no certificate of divisor support.

Use the draft’s affine marking with $A=1+b^6+c^6$, $\alpha^3=A$,
$L=\mathbf C(b,c,\lambda,\alpha,r,s)$, and

$$\beta=\frac{H}{\alpha^2s^2}\,db\wedge dc\wedge d\lambda,\qquad
\mathcal B=\langle\beta,c\beta,b\lambda\beta\rangle.$$

Let $q=(z,t)$ on $E:y^2=x^3+1$ with $z^3=t^2-1$ and $t\in L$ nonconstant. Write $\mathcal P=\mathbf C[b,c,\lambda,\alpha,g]\subset L$, including the marking slope $g=P'(r)/(2s)$. In particular $Ar=(g^2-B)/3$ belongs to this ring.

**Claim.** If any one of $t$, $1/(t-1)$ or $1/(t+1)$ belongs to $\mathcal P$, then $q$ cannot succeed. There is no degree bound on the polynomial here. This also tests pencils whose conjugate ordinates under $\alpha\mapsto\zeta\alpha$ are algebraically independent.

[Two-parameter lines](skew-two-20261230.md) · [Batch record](research-batch-two-20261230.md) · [Algebra checks](../results/skew-two-20261230/lines.py) · [Companion line calculation and character plot](../results/skew-two-20261230/characters.png)

**Attribution.** Diamond's [supplement](https://github.com/user-attachments/files/36909601/one-reflection-skew-supplement.zip) already gives the pushforward identity in A/fibers.md and the threshold viewpoint in A/one-sheet.md. We spell out the normalization because we use the endpoint of the moment interval. The application here concerns the polynomial ring including the marking slope. The character plot concerns the separate moving-line test and gives no evidence for this endpoint argument.

## 1. Pushforward of the three volume measures

For a holomorphic top form $\eta$ on a smooth projective $n$-fold write $|\eta|^2=i^{n^2}\eta\wedge\bar\eta$. Resolve the maps $p:Y\to M$ and $q:Y\to E$ from the smooth model of $L(z)$, and the pencil on $M$. The degree of $p$ is three since $E(L)=E(\mathbf C)$. If $q$ succeeds, then for **every** nonzero $\gamma\in\mathcal B$ the character projection of Theorem 4.1 gives

$$p^*\gamma=q^*\omega\wedge\kappa_\gamma,\qquad
\omega=dx/(2y)=dy/(3x^2)$$

with $\kappa_\gamma$ a global holomorphic two-form. Indeed Theorem 1.2 puts the entire net in the graph trace image, and averaging its coefficient in the opposite character gives this equality after rescaling.

On the smooth locus of $q$, the integral of $|\kappa_\gamma|^2$ on a complete fiber is a positive constant $C_\gamma$. It is constant by closedness and transport, and positive by the displayed identity on a general fiber. Critical fibers carry no mass for the smooth volume measure. Push first to $E$, then through the degree-three ordinate $y:E\to\mathbf P^1$, and divide by $\deg p$. This gives

$$t_*|\gamma|^2=\frac{C_\gamma}{9}
 \frac{i\,dt\wedge d\bar t}{|t^2-1|^{4/3}}.$$

In each of the three coordinates $w=t,\ 1/(t-1),\ 1/(t+1)$ the density near $w=\infty$ is comparable to $|w|^{-8/3}$ times Euclidean area. Thus for $s_0\ge0$,

$$\int_M |w|^{2s_0}|\gamma|^2<\infty
\quad\Longleftrightarrow\quad s_0<1/3. \tag{1}$$

In particular, where any member of the net is a unit in a local volume frame at a generic divisor, $w$ can have pole order at most three. An order $m>3$ would already cause divergence at $s_0=1/m$ by integration in a transverse disk.

## 2. Two boundary charts bound both degrees

Suppose $w\in\mathcal P$. Put $U=g^2-B=3Ar$. Multiplying the marking quartic $2P(r)P''(r)-P'(r)^2=0$ by $27A^2$ gives

$$U^4+4B U^3+18AC U^2+108 A^2D U+27A^2(4BD-C^2)=0.$$

This relation is monic of degree eight in $g$. Reduce powers of $g$ and $\alpha$ so their exponents are at most seven and two, respectively. For $b,c,\lambda,\alpha,g$ assign bidegrees $(1,0),(1,0),(0,1),(2,0),(2,1)$. Let $k$ and $\ell$ be the respective maxima over the reduced terms. The slope scales on the two charts by $g_{\rm old}=g_0/a^2$ and $g_{\rm old}=g_0/u$, respectively, by the change of cubic variable.

* In the chart $c=d=1$ of the homogeneous base, write $(b_{\rm old},c_{\rm old},\lambda_{\rm old},\alpha_{\rm old})=(B_0/a,1/a,e,\alpha_0/a^2)$. The marked cubic has coefficients $1+a^6+B_0^6,\ e B_0(a^3+B_0^2),\ e(1-e^2)a B_0/7,\ 1+e^6$. It is generically étale as a marking along $a=0$, as seen already at $B_0=e=0$ where the cubic is $X^3+1$ with four distinct marking roots and nonzero $s$. In this chart $c_{\rm old}\beta$ is up to sign $H_0\,da\wedge dB_0\wedge de/(\alpha_0^2s_0^2)$ by the coordinate change in §6.1 of the draft. It is generically a unit on every sheet, since $H_0$ too is nonzero at the displayed specialization. At generic $a=0$ the four roots give four distinct values of $g_0^2$ and none is zero. Indeed $g_0=0$ would imply $r_0=0$ by $3A_0r_0^2+2H_0g_0=0$, contradicting $B_{\rm cubic}=eB_0^3\ne0$. Both signs of $s_0$ occur, giving eight slope values independently of the three choices of $\alpha_0$. The coefficient of $a^{-k}$ is the first weighted leading part at $(B_0,1,e,\alpha_0,g_0)$. It cannot vanish on this entire grid by its reduced degrees and weighted homogeneity. Thus $k\le3$ by (1), so the reduced expression is at most linear in $g$.
* Put $u=1/\lambda$ and change the marked cubic $P$ to $u^6P(X/u^2)$. The coefficients become $A,\ u b(1+b^2c),\ u(u^2-1)b/7,\ 1+u^6$. The transformed $H_0,s_0$ equal $u^3H,u^3s$. Hence $b\lambda\beta=-b H_0\,db\wedge dc\wedge du/(\alpha^2s_0^2)$, a unit along the generic $u=0$ where the marking of $AX^3+1$ is étale. For each $\alpha$ at least two distinct $g_0$ values occur by taking both signs at a nonzero marking root. This suffices since the leading coefficient of $u^{-\ell}$ has slope degree at most one and $\alpha$ degree at most two. It survives on some sheet by the same grid argument. Thus $\ell\le3$.

These divisorial computations take place on smooth marking charts, so they can equally be used on a common resolution. The degree bounds use two different net members.

## 3. Endpoint finiteness for the remaining degrees

We also need $b\beta,\lambda\beta,c\lambda\beta$ holomorphic. Here one can use the graph calculation of Proposition 1.1 **before** projecting by the simultaneous sign on $(b,e)$. For clarity, take the unaveraged projective graph there and the component along $\bar\omega$ on the elliptic factor. For each $Q\in\{bd,ae,ce\}$ the pole-two residue $[u^4Q]$ has type $(3,1)$ by the same primitive-character argument as for $ad$. In particular its $(4,0)$ part vanishes since the character of scaling the sextic coordinate $u$ on $(4,0)$ differs. The graph component therefore gives a global holomorphic three-form on $M$. In the complete-fiber calculation on p. 3 the only dependence on $Q$ is the base multiplier $Q/d$, respectively $b,\lambda,c\lambda$. The resulting forms are these multiples of $\beta$ with the same nonzero normalization as for $ad$. The sign projector defining the small space $W$ is unnecessary for holomorphicity. We only use these additional forms for integrability.

Put $X=1+|b|+|c|$ and $Y=1+|\lambda|$. Then $|\alpha|\le X^2$ and $|g|\le C_0 X^2Y$. Indeed substitute $g=X^2Y G$ into the monic equation above and divide by $X^{16}Y^8$. Its coefficients in $G$ are bounded since $A,B,C,D$ grow at most as constant multiples of $X^6,X^4Y^2,X^2Y^4,Y^6$, respectively. The monic root bound applies. The two degree bounds give, with a constant depending on $w$,

$$|w|^{2/3}\ \le\ C(1+|b|^2+|c|^2)(1+|\lambda|^2).$$

After multiplying by $|\beta|^2$ all six summands on the right are squared norms of holomorphic forms on a compact model. Their integrals are finite. This contradicts (1) at $s_0=1/3$ for $\gamma=\beta$ and proves the claim.

## 4. Independent conjugates actually tested

Write $\tau\alpha=\zeta\alpha$ with $\zeta$ a primitive third root and $\tau$ fixing the other marking generators. For $t=f+\alpha h$ with $f,h$ invariant, the pair $t,\tau t$ recovers $f,\alpha h$ by an invertible linear transformation.

* $t=\lambda+g+\alpha c$ uses the marking slope. At $b=c=\lambda=0$ on the $r=0$ sheet we have $dg=0$ from $2Hg+3Ar^2=C$. The conjugate differentials $d\lambda+\alpha\,dc$ and $d\lambda+\zeta\alpha\,dc$ are independent there. The test does not require an isolated critical point at that center.
* $t=\lambda^3+b\lambda\alpha$ attains both degree bounds. From $\lambda^3$ and $b\lambda\alpha$ one recovers $\lambda$ up to finite choice and then the nonconstant $b\alpha$, independent of $\lambda$.
* $t=1+(\lambda+\alpha)/(\lambda^3+A)$ is a rational example with $1/(t-1)=\lambda^2-\lambda\alpha+\alpha^2$. Its two recovered components, after subtracting 1 from the first, give $\lambda/\alpha$ by division and then $\alpha^2$ by substitution. Thus they again have transcendence degree two.

All three fail the cyclic graph test under the draft’s hypotheses. Independence here concerns the marking symmetry. Each individual cyclic point is still algebraic over the single ordinate pencil. The obstruction leaves general rational ordinates and non-Galois cubic points open.
