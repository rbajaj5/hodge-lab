# A linear test for divisor support on the skew sextic

1 January 2027 · [Benjamin Diamond’s post in #127](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-20987964) · [Research note](https://github.com/user-attachments/files/37082506/skew-support.pdf) · [Supplement](https://github.com/user-attachments/files/37082508/skew-support.zip) · [Monitoring receipt](../results/upstream-monitor-20270101-skew-support/review.json)

**#127 remains open.** Diamond reports a lower bound of **eight** for the degree of any denominator, allowing complex coefficients, mixed characters and a general quotient (Theorem 2). The bound rises to **nine** for a simultaneous eigenvector on $X$ under the deck group and both signs (p. 13). This strengthens [Kristoffer Josefsson’s earlier reported bound of seven](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-19345488). The general mixed degree-eight case remains undecided.

## What a moving point must supply

In [Diamond and Ben Burns’ moving-point criterion](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-20635659), the goal is a point with nonzero projected trace. Diamond now reports that adjoining **any finite extension of the slope field** $\mathbb C(\lambda)$, $\lambda=e/d$, to the marking field is insufficient, even when the point can use all the marking coordinates (Theorem 3, pp. 14–16).

The test concerns a connected component of the geometric generic surface fiber over $\lambda$ of the **point’s own field**. The point must be independent of the marked point $Q_0=\phi(0,z)$, $z^6=-(1+\lambda^6)$, modulo constants and up to isogeny. Thus the Albanese of this fiber must have $E^2$ as an isogeny factor. This is a necessary condition. The [two-parameter lines at checkpoint 199](skew-two-20261230.md) vary an unordered triple on the elliptic curve. Two independent parameters in that triple do not establish the required second elliptic factor or a nonzero trace.

## What the linear test decides

Write $F=f(a,b,c,d,e)+y^6$ and $S=\mathbb C[a,b,c,d,e]$ in catalogue order. Using [Burns’ character calculations](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-20497365) and [the December rigidity argument](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-20818671), Diamond reduces the $q=1$ question for $a^3d^3$ to detecting nonzero pullback of $[ad\,y^4]$ on the resolved inverse image of a hypersurface in $\mathbb P^4$.

For this row of Theorem 1, choose finitely many prime exceptional divisors $E$ over $\mathbb P^4$ with discrepancies $a_E$ and orders $m_E\ge 0$. Let $I_m$ and $I_r$ impose the indicated vanishing orders, with $r_E=m_E+\lfloor v_E(f)/6\rfloor-a_E$ and negative bounds vacuous. On pp. 2 and 13 Diamond states that a certificate exists exactly when some such choice makes the following map nonzero.

$$
I_m\longrightarrow S^5/(I_r S^5+S\cdot\nabla f),\qquad
g\longmapsto ad\cdot\nabla g.
$$

Equivalently, adding the candidate columns must raise the rank above that of the gradient columns alone. Testing homogeneous generators covers all degrees **for the chosen data**. The centers and orders remain unbounded. The supplement reports a rank increase from 15 to 16 in a Fermat control, equal ranks of 15 for the two skew examples on p. 2, and zero maps in the six skew generator tests on p. 13.

Diamond gives a proof of [Burns’ earlier observation](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-20603851) about hypersurfaces swept out by lines in $\mathbb P^4$ (Theorem 4). These rulings differ from the lines intersecting the elliptic curve at checkpoint 199. For conic rulings whose general branch divisor is not divisible by six, pp. 20–21 require multiplicities at most five and exactly one parameter of variation of the branch configuration up to projective equivalence. The case divisible by six is separate.

## Attribution and scope

Page 24 names **rbajaj5, kejace, fqlx and benediamond** together for discussion work motivating the two tests. This shared acknowledgment identifies no particular Hodge Lab calculation. Diamond credits OpenAI Codex assistance and calls for mathematical review.

We compared the discussion records, read the relevant sections and supplement logs, and checked the [pinned repository](https://github.com/hodge-computer/sextics/commit/8d14c89b7d19f5c8b79a2b813032ac75c409dee9) against the preceding snapshot. We did not run the attached code, verify the proofs or perform protected verification. The [target](https://github.com/hodge-computer/sextics/blob/8d14c89b7d19f5c8b79a2b813032ac75c409dee9/data/one-reflection-skew/instance.rec) has no published acceptance. The catalogue remains at 66 accepted out of 80.
