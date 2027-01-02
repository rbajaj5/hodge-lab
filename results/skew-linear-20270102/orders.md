# A necessary condition for a rank increase

**A rank increase needs a positive branch order divisible by six at a prescribed prime with positive output bound and tight input order.** The criterion below concerns the matrices themselves. Its interpretation as a test for support uses Diamond’s Theorem 1.

Use Benjamin Diamond’s [Theorem 1](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-20987964), with $A=\mathbb P^4$, $F_0=(f=0)$ smooth sextic, $g\in S_k$ nonzero, $G=(g=0)$, $c=i/6$ for $i\in\{1,5\}$, $\ell=k-5+i$, $B\in S_{i+1}$. Repeated factors of $g$ are allowed. For each prescribed exceptional prime $E$ let $a_E$ be its discrepancy over $A$, $b_E=v_E(f)$, $d_E=v_E(g)\ge m_E$ and $r_E=m_E+\lfloor cb_E\rfloor-a_E$.

Let $R$ consist of the prescribed $E$ with $r_E>0$, $6\mid b_E$ and $d_E=m_E$. Here zero is divisible by six.

**Claim.** Suppose a rational divisor $H=H_0+sF_0$ on $A$, with $H_0$ effective and $s$ of either sign, has degree $<k$ and $v_E(H)\ge m_E$ for each $E\in R$. Suppose also that each prime component $Q$ of $G$ other than $F_0$ has strictly smaller coefficient in $H$ than in $G$. Then there is $P\in S_\ell$ such that $v_E(Bg_j-Pf_j)\ge r_E$ for all prescribed $E$ and all five partials $j$. In particular no such $g$ raises the rank.

**Proof.** For sufficiently small rational $\varepsilon>0$ form

$$
\Delta=cF_0+(1-\varepsilon)G+\varepsilon H,\qquad
\mathcal J=\mathcal J(A,\Delta).
$$

The coefficient $c+\varepsilon s$ is positive for small $\varepsilon$, so $\Delta$ is effective. The multiplier ideal requires order at least $\lfloor v_E(\Delta)\rfloor-a_E$. Use one log resolution containing the prescribed exceptional primes and resolving all three divisors. At each $E\in R$, $\lfloor v_E(\Delta)\rfloor\ge m_E+\lfloor c b_E\rfloor$. At any other prescribed $E$ with $r_E>0$ the same inequality follows from the strict slack $d_E-m_E+\{cb_E\}>0$ for small $\varepsilon$. Thus membership in $\mathcal J$ imposes the required orders simultaneously.

We check that $f_jg_l-f_lg_j$ belongs to $\mathcal J$ for all $j,l$. For each prime on the resolution abbreviate its data by $a,b,d$, with $a=0$ for strict transforms. Work on a standard affine chart. The homogeneous minors dehomogenize to combinations of coefficients of $df\wedge dg$, $f\,dg$ and $g\,df$ by Euler’s identity. In a local uniformizer $t$ the pullbacks have factors $t^b,t^d$ in the two functions. Differentiation in a wedge loses at most one power of $t$. Passing from pulled-back forms to the original coefficients costs at most $a$, by wedging with complementary pulled-back coordinate forms and using the Jacobian determinant. Thus the order is at least $b+d-1-a$. For $b>0$ this is at least $\lfloor cb\rfloor+d-a$, which suffices for small $\varepsilon$ on the finite resolution.

If $b=0$ and the prime is exceptional, each first partial of $g$ has order at least $d-a$. In Cramer’s rule the cofactors multiplying $\partial_t g$ are tangential $3\times3$ minors. They vanish along the exceptional divisor since its image has dimension at most two. The remaining derivatives are divisible by $t^d$. This proves the required bound in this case. For $b=0$ on a strict component of $G$, the assumed strict inequality on its coefficient gives $\lfloor v(\Delta)\rfloor=d-1$. At other strict primes with $b=0$ the floor is zero. This proves the minor assertion.

By smoothness the opens $f_j\ne0$ cover $A$. Thus $B g_j/f_j$ glue to a section of $(\mathcal O_A/\mathcal J)(\ell)$. Since $K_A=\mathcal O_A(-5)$ and $\ell+5-\deg\Delta=\varepsilon(k-\deg H)>0$, [Nadel vanishing, Lazarsfeld, Theorem 2.4](https://www.math.stonybrook.edu/~roblaz/Reprints/Lazarsfeld.PCMI.Short.Course.MI.pdf#page=11) gives $H^1(A,\mathcal J(\ell))=0$. Lifting yields the required $P$. This also works with $\ell<0$, when the only possible lift is zero. $\square$

## Search consequences

**Positive branch order.** If $R$ contains only primes with $b_E=0$, take hypersurfaces through their centers avoiding the finitely many components of $G+F_0$. These exist in high degree since the centers have codimension at least two. Give them sufficient multiplicity to meet each $m_E$. Now subtract a sufficiently large multiple of $F_0$. Thus a rank increase requires some $E\in R$ with $b_E>0$. This argument keeps all the original conditions. It does not justify deleting the primes of branch order indivisible by six from a mixed test.

**Order relative to degree.** If all $E\in R$ satisfy $m_E<kb_E/6$, take $H=sF_0$ with $s$ just below $k/6$. Consequently failure also requires some $E\in R$ with $6m_E\ge k b_E$. The two necessary conditions may use different primes. In particular for $k>6$ all prescriptions with $m_E\le b_E$ interpolate. At $k=6$ the strict degree inequality matters, as the Fermat control shows.

**A pencil and arbitrarily many points.** Suppose $g$ is irreducible of degree $k>6$. Allow a weight-$(6,1)$ contact over $V(f,L)$ of order six, for $L$ linear with smooth integral section, and any finite number of ordinary point conditions off the branch. For each such point $p$ with $L(p)\ne0$, put $D_p=V(f-f(p)L^6/L(p)^6)$. If $L(p)=0$, take $D_p=6V(L)$. Each $D_p$ has degree six, order at least six at the contact and positive order at $p$. Take

$$
H=F_0+\sum_p m_p(D_p-F_0).
$$

It has degree six, meets every required auxiliary order and has no component equal to $G$ by degree. The test therefore cannot detect this $g$, even with arbitrary extra prescribed primes of branch order indivisible by six. The argument also works for off-branch centers contained in individual pencil members. It makes no such deduction for a reducible input sharing a pencil component.

**Using the criterion.** For a fixed list of auxiliary hypersurfaces avoiding the components of $G+F_0$, minimize the total degree of a nonnegative rational combination plus $sF_0$, subject to the valuation inequalities above. Any feasible value below $k$ certifies interpolation. Failure to find such a value leaves the original rank test open.

For a nonzero input space the set of tight orders can be read on a general member. For each prime, orders strictly above the prescription define a linear subspace. A nonzero induced map to the cokernel has proper linear kernel. A finite union of proper subspaces cannot cover the input space.

[Two-point experiments](README.md) · [Internal search figure](search.png)
