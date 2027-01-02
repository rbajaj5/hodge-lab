**A necessary condition for a rank increase in both rows.** In [Benjamin Diamond’s test](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-20987964) for `one-reflection-skew`, a failed interpolation for $`g\in S_k`$ requires a prescribed prime with **positive** $`v_E(f)`$ divisible by six, $`r_E>0`$ and $`v_E(g)=m_E`$. Here is a stronger criterion using Nadel vanishing.

Write $`F_0=V(f),\ G=\operatorname{div}(g),\ c=i/6,\ \ell=k-5+i`$ and $`b_E=v_E(f),\ d_E=v_E(g)`$. Keep the list

$$
R=\{E:r_E>0,\ d_E=m_E,\ 6\mid b_E\},
$$

including $`b_E=0`$. Suppose a rational divisor $`H=H_0+sF_0`$ has $`H_0`$ effective, $s$ of either sign, degree $`\deg H<k`$ and $`v_E(H)\ge m_E`$ on $R$. Require also strictly smaller coefficients in $H$ than in $G$ on every component of $G$ other than $`F_0`$. Then interpolation succeeds.

**Proof.** On a common log resolution carrying the prescribed primes take small rational $`\epsilon>0`$ and set

$$
\Delta=(1-\epsilon)G+cF_0+\epsilon H,\qquad \mathcal J=\mathcal J(\mathbb P^4,\Delta).
$$

$`\Delta`$ is effective for small $`\epsilon`$. At each prime the multiplier ideal requires order at least $`\lfloor v_E(\Delta)\rfloor-a_E`$. This suffices since on $R$ the auxiliary inequalities suffice and elsewhere with positive output bound we have $`d_E-m_E+\{cb_E\}>0`$.

All minors $`f_j g_l-f_l g_j`$ lie in $`\mathcal J`$. Abbreviate discrepancy and orders by $`a,b,d`$ at a prime of the resolution. On an affine chart Euler’s identity reduces the minors to coefficients of $`df\wedge dg,\ f\,dg,\ g\,df`$. For $`b>0`$ pulling back loses at most one power of the uniformizer, since its differential cannot occur twice in a wedge. Wedge with complementary pulled-back coordinate differentials and divide by the Jacobian. This gives order at least $`b+d-1-a\ge\lfloor cb\rfloor+d-a`$, enough for small $`\epsilon`$.

For $`b=0`$ at an exceptional prime, the partials of $g$ have order at least $`d-a`$. In the same Jacobian calculation the cofactor of the uniformizer derivative is a tangential three-by-three minor, zero on the prime since its image has dimension at most two. Tangential derivatives retain order $d$. On strict components of $G$ away from $`F_0`$ only $`d-1`$ is needed by the strict coefficient condition. Other strict primes away from $`F_0`$ impose nothing.

Thus $`B g_j/f_j`$ glue on $`V(\mathcal J)`$ by smoothness. Since $`\ell+5-\deg\Delta=\epsilon(k-\deg H)>0`$, [Nadel vanishing, Theorem 2.4](https://www.math.stonybrook.edu/~roblaz/Reprints/Lazarsfeld.PCMI.Short.Course.MI.pdf#page=11) lifts the section to $`P\in S_\ell`$. The minors give $`Bg_j-Pf_j\in\mathcal J`$ for all $j$.

**Consequences.** If all of $R$ has $`b_E=0`$, choose hypersurfaces through these codimension-at-least-two centers avoiding the components of $`G+F_0`$, with sufficient multiplicities. Subtract a large multiple of $`F_0`$ to lower the degree. This proves the opening assertion. Taking $`H=sF_0`$ just below degree $k$ also forces some $`E\in R`$ with $`6m_E\ge kb_E`$, possibly a different prime.

For example, one contact of weights $`(6,1)`$ of order six over a smooth linear section $`V(f,L)`$, plus arbitrarily many ordinary points off the branch, cannot detect an irreducible $g$ of degree above six. For each point take the degree-six member $`D_p`$ of the pencil spanned by $f$ and $`L^6`$ through it. Use $`H=F_0+\sum_p m_p(D_p-F_0)`$. Each member has order at least six at the contact. The same argument allows arbitrary additional conditions with branch order indivisible by six.

This is a restriction on the search. Mixed data remain open. Prepared for `rbajaj5` with OpenAI Codex. No independent human review, Lean verification or solve claimed.
