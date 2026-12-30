# #127 · Reducing cyclic ordinates under the marking symmetry

**Scope.** Conditional notebook argument using Benjamin Diamond’s [27 December draft](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-20818671), [§§1–2 and Theorem 4.1](https://github.com/user-attachments/files/36909598/one-reflection-skew.pdf). We take the marking degree, vanishing of irregularity and graph test as inputs. No candidate has passed the graph test here.

Let $\zeta$ be a primitive cube root of unity, $A=1+b^6+c^6$, $\alpha^3=A$, and
$L=\mathbf C(b,c,\lambda,r,s,\alpha)$ as in (1.2). The degree calculation gives the order-three automorphism $\tau$ multiplying $\alpha$ by $\zeta$ and fixing the other generators. For the draft’s holomorphic three-form $\beta$ one has $\tau^*\beta=\zeta\beta$. On $E:y^2=x^3+1$, write $[\zeta]\,(x,y)=(\zeta x,y)$ and $\omega=dx/(2y)$.

**Reduction.** Suppose $q=(z,t)$ succeeds, with $t\in L$ nonconstant and $z^3=t^2-1$. If $t$ and $\tau t$ are algebraically dependent, then $\tau t=m(t)$ where

$$m(y)\in\left\{y,\ \frac{y+3}{1-y},\ \frac{y-3}{y+1}\right\}.$$

There is then a successful point in the *same* cyclic cubic field with ordinate in $\mathbf C(b,c,\lambda,r,s)$. Thus a search can restrict to invariant ordinates and those for which $t,\tau t$ are algebraically independent. In particular neither $\alpha R$ nor $\alpha^2R$ can succeed for $0\ne R\in L^\tau$.

[Moving-point calculations and residue test](skew-moving-20261230.md) · [Local and isogeny checks](../results/skew-moving-20261230/moving.py) · [Higher residue visualization](../results/skew-moving-20261230/residue.png)

### Proof

Set $t_i=\tau^i t$ for $i=0,1,2$. Their field $F_0=\mathbf C(t_0,t_1,t_2)$ has transcendence degree one by applying $\tau$ to the assumed dependence. Take the smooth projective curve $C$ of $F=F_0(z_0,z_1,z_2)$ with $z_i^3=t_i^2-1$ and $z_0=z$. Write $q_i=(z_i,t_i):C\to E$ and $d_i=q_i^*\omega$. All three maps are nonconstant.

On a common smooth projective model of $LF$ resolving the maps $p$ to the marking and $f$ to $C$, we have

$$p^*\beta=f^*d_i\wedge\kappa_i\qquad(i=0,1,2)$$

for global holomorphic two-forms $\kappa_i$. Indeed the first equality is the character projection in the proof of Theorem 4.1. Pull it back along the field embeddings acting by $\tau^i$ on $L$ and sending $z$ to $z_i$, absorbing $\zeta^{-i}$ in the coefficient. The embeddings exist because $t^2-1$ is a noncube over $L$ by $E(L)=E(\mathbf C)$.

On a smooth open of $f$ write $d_i=a_i\,dw$ in a base coordinate $w$. Division by $dw$ and restriction to a fiber $S$ give the same class $a_i[\kappa_i|_S]$ for each $i$. The classes $[\kappa_i|_S]$ are flat since the forms are global and closed. On a general fiber they are nonzero since the top form is generically nonzero and holomorphic two-forms on a smooth projective surface inject into cohomology. Hence $d_1/d_0$ is constant.

Lift $\tau|_{F_0}$ to an automorphism $\mu$ of $C$, possible since $F$ splits the stable set of three cubic equations. Then $\mu^9=1$ since $\mu^3$ is a deck transformation of exponent dividing three. Thus $\mu^*d_0=c\,d_0$ with $c^9=1$, as $\mu^*z_0$ differs from $z_1$ by a cube root of unity. The periods of $d_0$ form a rank-two lattice, of finite index in the periods of $\omega$ by transfer for the finite map $q_0$. Multiplication by $c$ preserves this lattice. A primitive ninth root has degree six over $\mathbf Q$, so $c^3=1$.

It follows that $q_0\circ\mu=[c]q_0+P$ for a constant $P\in E(\mathbf C)$, since their difference has zero differential. Choose a deck transformation of $F/F_0$ scaling $z_0$ by $\zeta$, possible by the noncube condition and normality. It acts on $q_0\circ\mu$ by some $[\zeta^k]$. Comparing the nonconstant terms forces $k=1$, then $[\zeta]P=P$. Therefore $Q\mapsto[c]Q+P$ commutes with $[\zeta]$ and induces an automorphism $m$ on the quotient line with coordinate $y$. It permutes the three branch values $\{1,-1,\infty\}$ and $m^3=1$ by $\tau^3t=t$. This gives the displayed list.

Finally $q'=[1-\zeta]q$ kills the translation term and commutes with $[\zeta]$. Its ordinate is rational in $t$ and fixed by $\tau$. Explicitly, the addition law for $q-[\zeta]q$ gives

$$t'=\frac{t(9-t^2)}{3(\zeta-\zeta^2)(t^2-1)}.$$

The cubic deck generator still acts by $[\zeta]$ on the nonconstant $q'$, so $L(q')=L(q)$. Since $(q')^*\omega=(1-\zeta)q^*\omega$, dividing the coefficient two-form by $1-\zeta$ preserves the graph identity. This proves the reduction.

### What this leaves

Put $u=\zeta-\zeta^2$ and $T(y)=(y-u)/(y+u)$. Conjugation by $T$ turns the two nontrivial maps above into multiplications by $\zeta^{\pm1}$. For $h=\alpha R$ with $R\in(L^\tau)^\times$, a rational reparameterization $t=\psi(h)$ can therefore survive only if $T(\psi(h))=h^jR_0(h^3)$ for some $j\in\{0,1,2\}$ and $R_0\in\mathbf C(X)$, by the eigenbasis $1,h,h^2$ over $\mathbf C(h^3)$. The example $u(1+h)/(1-h)$ passes this symmetry condition. The isogeny above reduces it to an invariant ordinate. For $h=b\lambda/\alpha^2$, the [residue test](skew-moving-20261230.md) excludes this example even though it passes symmetry. For general $R$ the global coefficient problem remains open.
