# Three ordinary vertices with a sixfold line

This combines the [exceptional pencil](exception.md) with the [multiple-point argument](multi.md). It gives an explicit example where the old bound of three selected intersections fails and two further ordinary points can still be handled. Use [Benjamin Diamond’s linear test](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-20987964) on `one-reflection-skew` with branch $`f`$ in catalogue coordinates $`(a,b,c,d,e)`$.

## Statement

Take the three coordinate vertices $`p_c,p_a,p_b`$. At $`p_c`$ prescribe an arbitrary ordinary order $`m`$ at least as large as the two other ordinary orders. Zero orders are allowed, so this includes each pair with dominant $`p_c`$. Use the four sections

$$
L_j=c-j(b+d+e),\qquad 1\le j\le4.
$$

Prescribe weights $`(w_j,1)`$ on $`(f,L_j)`$ and orders $`1\le n_j\le w_j`$ with $`W=\sum n_j\ge24`$. Then **both rows interpolate for every degree**. In particular the three points can have equal orders as large as desired. No point needs to be general. We do not impose other valuations.

For the pair $`p_c,p_a`$ the conclusion also holds with the two orders reversed. With $`p_c`$ dominant we can add arbitrarily many marked points off the branch on the line $`p_cp_a`$, subject only to their multiplicities being at most $`m`$. The three-point and collinear conclusions are separate.

## Verifying the hypotheses

Put $`t=c`$, $`z=b^3de`$, $`s=f|_{c=0}`$ and $`u=b+d+e`$. Then $`f=t^6+zt+s`$. These three coefficients $`z,s,u`$ form a regular sequence. Indeed $`z,s`$ are coprime and the restrictions of $`z,s`$ to $`b=-d-e`$ are still coprime. The polynomial ring is Cohen–Macaulay. The [script](pencil.py) verifies the identities and smoothness of the four hyperplane sections. Each gradient spans the entire degree-17 piece after multiplication by forms of degree 12. Each of the four $`1820\times1140`$ matrices has full column rank modulo 101, hence also over $`\mathbb C`$. Smoothness here implies integrality.

The line

$$
(a,b,c,d,e)=(\eta,0,t,1,-1),\qquad \eta^6=-2
$$

through $`p_c`$ has restriction $`f=t^6`$. All four $`L_j`$ vanish at $`t=0`$, and $`ad\ne0`$ there. Thus the selected intersection multiplicity is six even though the point is counted only once.

For the multiple-point argument we use the following replacements for its first hypothesis.

- At $`p_c`$ we have the one-point interpolant by the pencil argument, with exactly the required degree in $`t`$. When $`k-m=0`$, each $`f_t`$ is generically nonzero on the corresponding section, since $`6j^5u^5+z`$ is nonzero of degree five and the projected sextic is irreducible. Thus the separate argument giving $`P=0`$ applies.
- The point $`p_a`$ lies on all the hyperplanes. The binary restrictions of $`H`$ and $`f`$ on $`p_cp_a`$ are $`t^W`$ and $`t^6+a^6`$, which are coprime. At a secondary point only invertibility of $`f`$ and coprimality on the joining line are needed. On $`p_cp_b`$ the restrictions are $`\prod(t-jb)^{n_j}`$ and $`t^6+b^6`$, again coprime.
- In the plane $`d=e=0`$ we have $`f=t^6+a^6+b^6`$. On its projected line $`[a:b]`$, if $`b=0`$ there is no selected root. If $`b\ne0`$, at most one $`t=jb`$ can be a root since the four sixth powers are distinct, and this root is simple. Thus the projected line avoids the double incidence locus even though the full projected space has a sixfold direction. This is the only incidence condition needed on that line for the lifting argument.

## Both orders of the plane test

Write $`D_i=\sum\lfloor i n_j/6\rfloor`$ and $`N=\max(6D_1,\lceil5D_5/2\rceil)`$. For the collinear case the shorter test in `multi.md` suffices. We check the longer length $`N`$ for both secondary vertices. Set $`h(x)=\prod(x-j)^{n_j}`$.

First set $`b=1`$. In the plane quotient we have $`h(t)=0`$ and $`a^6=-(1+t^6)`$. In the free basis $`1,a,\ldots,a^5`$, the required classes $`a^r,ta^r`$ for $`0\le r<N`$ reduce, by residue modulo six and triangular expansion, to subsets of

$$
t^{6l},\quad t^{6l+1},\qquad 0\le l\le\lfloor N/6\rfloor .
$$

Now set $`a=1`$. The element $`b`$ is a unit in this quotient, as $`b=0`$ would require $`t=0`$ and $`1+t^6=0`$. Put $`x=t/b`$. The quotient is free on $`1,b,\ldots,b^5`$ over $`\mathbb C[x]/h(x)`$, with $`b^6=-1/(1+x^6)`$. The denominator is a unit. For $`b^r,tb^r`$ the relevant exponents of $`b`$ are $`r,r+1`$. After grouping by residue modulo six and clearing the largest denominator power in each group, we have powers of $`1+x^6`$ or $`x`$ times such powers. Their exponents within each type are distinct. The same two lists of monomials in $`x`$ suffice by triangular expansion.

In either chart there are at most $`2(\lfloor N/6\rfloor+1)\le W`$ powers per group by $`N\le25W/12+1`$ and $`W\ge24`$. Distinct monomials in one variable with at most $`W`$ terms are linearly independent modulo $`h`$. Indeed a real polynomial with $`r`$ nonzero terms has at most $`r-1`$ positive roots counted with multiplicity, by dividing by its smallest power and applying Rolle’s theorem inductively to the derivative. Use a nonzero real or imaginary part for complex coefficients. Divisibility by $`h`$ requires $`W`$ positive roots counted with multiplicity.

This proves the plane condition for both orders. For extra collinear points on $`p_cp_a`$, a secondary point with $`a=1,t=\lambda`$ changes the second family to $`(t-\lambda a)a^r`$. The preceding independence still works by including $`a^N`$ in the first family. The displayed bound already allows that exponent. The [saved matrices](pencil.json) use the enlarged lists for both types through exponent $`N`$ in the secondary variable. The argument by Rolle's theorem proves the uniform statement.

The lifting proof in `multi.md` now applies. For clarity the $`k-m>6`$ auxiliary divisor is a branch plus $`m`$ times a general hyperplane through the span. Thus no one-point incidence assumption in the full projected space has been used beyond the replaced inputs above.

## The pair with dominant a-vertex

Use $`a`$ as monic variable and write $`d_0=k-m_a`$. All $`L_j`$ are independent of $`a`$. For $`0\le d_0\le5`$, the input $`g`$ is the remainder of $`HT`$ modulo $`f`$. Consequently $`H\mid g`$. We can take $`P=0`$ since each first derivative retains the required contact order and the ordinary inequalities are automatic. If $`d_0=6`$ both rows permit all powers through five in the representative. The local jet lift for $`h\ge6`$ in `multi.md` uses only coprimality on the joining line, which holds. In detail $`\delta\ge W-6`$, so the first-row bound $`D_1+5`$ is met for $`W\ge24`$. For the other row use the direct binary correction. For $`d_0>6`$ use the auxiliary divisor as before. This last argument also covers a dominant $`p_a`$ on the same marked line.

These are sufficient obstructions. They supply no divisor detecting the class.
