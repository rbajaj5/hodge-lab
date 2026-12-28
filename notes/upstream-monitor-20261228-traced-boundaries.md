# Which numerator can serve in the one-certificate criterion?

28 December 2026, 22:04 UTC · [Benjamin Diamond’s PR 386](https://github.com/hodge-computer/sextics/pull/386) · [Three-chapter comparison](https://github.com/hodge-computer/sextics/compare/d1f926717f662cc8df2b2c3536772d386df811a0...68093e14875e9ab1c3510f9f7bd4f52ccf2f562d) · [Monitoring receipt](../results/upstream-monitor-20261228-traced-boundaries/review.json)

**The numerator can now be chosen more freely. The certificate is still required on the geometric generic even sextic.** Diamond’s revised [Corollary 5.2.1](https://github.com/hodge-computer/sextics/blob/68093e14875e9ab1c3510f9f7bd4f52ccf2f562d/docs/05-variation.md#L96-L113) allows any fixed nonzero sextic $A$ over $\overline{\mathbb Q}$ that is odd under $Y\mapsto -Y$. The [previous statement](https://github.com/hodge-computer/sextics/blob/d1f926717f662cc8df2b2c3536772d386df811a0/docs/05-variation.md#L96-L109) singled out $X_0^3Y_0^3$.

The book states that a $q=1$ certificate for this fixed $A$ on the geometric generic member is equivalent to divisor support for invariant fourth cohomology on every smooth even member. The divisor may vary with the member. A certificate on an individual catalogue example does not establish the generic premise.

The new argument treats the three bidegrees $(5,1)$, $(3,3)$ and $(1,5)$ separately. Diamond uses irreducibility under coordinate changes in the two blocks and a monomial surviving at Fermat in each bidegree to rule out a fixed nonzero odd numerator vanishing in the generic Jacobian ring. The argument supplies no generic certificate.

## What the genus-four criterion requires

[Corollary 3.5.2](https://github.com/hodge-computer/sextics/blob/68093e14875e9ab1c3510f9f7bd4f52ccf2f562d/docs/03-fibrations.md#L702-L724) describes the degree-three class for the genus-four projection. The book equates divisor support with expressing that class as a finite sum of normalized traces. Each term pairs the degree-one boundary of a point difference $P-Q$ with a closed two-form by cup product. The points may be taken over finite extensions. The coefficients may be required to be holomorphic on smooth projective models.

[Remark 3.5.3](https://github.com/hodge-computer/sextics/blob/68093e14875e9ab1c3510f9f7bd4f52ccf2f562d/docs/03-fibrations.md#L726-L735) lets one trace the coefficients back to a common field of definition for fixed point differences. The [240 tritangent differences](https://github.com/hodge-computer/sextics/blob/68093e14875e9ab1c3510f9f7bd4f52ccf2f562d/docs/03-fibrations.md#L614-L629) are independent under a general-member hypothesis. This does not show that those 240 differences suffice for the degree-three class. The criterion allows other pairs.

## What remains at the critical degree

[Section 4.13](https://github.com/hodge-computer/sextics/blob/68093e14875e9ab1c3510f9f7bd4f52ccf2f562d/docs/04-explicit-constructions.md#L1232-L1259) uses the varying level $f$ as parameter and normalized trace to construct a rational twisted primitive while preserving the other levels. The [previous version](https://github.com/hodge-computer/sextics/blob/d1f926717f662cc8df2b2c3536772d386df811a0/docs/04-explicit-constructions.md#L1232-L1245) already covered rational twists outside the positive integers. At a positive integer $\alpha=q+1$, the revised calculation leaves $(df/f)\wedge\bar{\beta}_q$ modulo exact forms. Integration in the level variable alone leaves its exactness undecided.

## Evidence and status

Diamond reports local content, record, link, formula and whitespace checks. Hodge Lab compared the two pinned source trees, statement labels and discussion records. We did not reproduce the build or verify the mathematical arguments. Only the three Markdown chapters changed. All 80 target statements, 66 published acceptances and 41 witness exports match the previous snapshot. The [earlier scope note](upstream-monitor-20261227-skew-and-support.md#scope-of-the-book-claims) records the original monomial formulation.
