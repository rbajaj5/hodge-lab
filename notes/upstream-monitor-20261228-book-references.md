# Book corrections and the references in #116 and #127

28 December 2026, 17:58 UTC · [Benjamin Diamond’s PR 385](https://github.com/hodge-computer/sextics/pull/385) · [Source comparison](https://github.com/hodge-computer/sextics/compare/d6825503fc2ed98a1d02f01d609947fd0959db42...d1f926717f662cc8df2b2c3536772d386df811a0) · [Monitoring receipt](../results/upstream-monitor-20261228-book-references/review.json)

**Both coupled Klein and one-reflection skew remain open.** The changes concern the book and its citations. All 80 fixed targets, 66 accepted Lean entry points, 66 credit records and 41 exported witnesses match the previous commit.

## Reading the degree-seven condition in #116

[Section 15.2](https://github.com/hodge-computer/sextics/blob/d1f926717f662cc8df2b2c3536772d386df811a0/docs/15-computation.md#L82-L92) corrects the [earlier grading](https://github.com/hodge-computer/sextics/blob/d6825503fc2ed98a1d02f01d609947fd0959db42/docs/15-computation.md#L79-L82). For a degree-$d$ Jacobian denominator $D=W(F)$ in the stated $q=1$ setting, the quadratic $Q=W^{\mathsf T}(\operatorname{Hess}F)W$ has degree $2d-6$. The necessary vanishing is **$A Q=0$ in $R_{2d}$**. Removing the factor $A$ in this argument requires an additional injectivity hypothesis on $R_{2d-6}$.

At $d=7$ the quadratic lies in $R_8$ and the product in $R_{14}$. [Josh Diamond’s reply](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-20839792) already uses the product in degree 14. The correction is to the book. The [reported calculations modulo 1009](upstream-monitor-20261228-klein-degree-seven.md) retain their original scope.

## Finding the argument cited in #127

[Benjamin Diamond’s reply](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-20643477) still points to the [former §2.2 heading](https://github.com/hodge-computer/sextics/blob/d6825503fc2ed98a1d02f01d609947fd0959db42/docs/02-geometric-support.md#L188). The heading moved to [§3.3, Proposition 3.3.12](https://github.com/hodge-computer/sextics/blob/d1f926717f662cc8df2b2c3536772d386df811a0/docs/03-fibrations.md#L429-L459), labelled `holomorphic-coefficients`. Under the stated divisor-support hypothesis, the coefficients can be chosen holomorphic on smooth projective models after finite extension. This does not provide the point sought for the skew target.

The [moving-point criterion](https://github.com/hodge-computer/sextics/blob/d1f926717f662cc8df2b2c3536772d386df811a0/docs/03-fibrations.md#L247-L259) is Corollary 3.3.2. The PR credits Ben Burns (`fqlx`) for the related moving-point criterion and Weierstrass pencil. [Surface and threefold fibrations](https://github.com/hodge-computer/sextics/blob/d1f926717f662cc8df2b2c3536772d386df811a0/docs/03-fibrations.md#L176-L217) are now Corollaries 3.2.6 and 3.2.8. Four solutions and two motivations replaced the former surface heading link with `[@surface-fibrations]`. We checked that this substitution accounts for all six file diffs.

## Other mathematical edits

- [K3 exterior powers](https://github.com/hodge-computer/sextics/blob/d1f926717f662cc8df2b2c3536772d386df811a0/docs/10-split-and-k3.md#L266-L278). The normalized antisymmetrizer includes $1/r!$. At $r=2$ the resulting operator is half the commutator. The support criterion still assumes an algebraic Kuga–Satake correspondence.
- [Weierstrass family](https://github.com/hodge-computer/sextics/blob/d1f926717f662cc8df2b2c3536772d386df811a0/docs/13-hodge-families.md#L958-L988). The [former description](https://github.com/hodge-computer/sextics/blob/d6825503fc2ed98a1d02f01d609947fd0959db42/docs/13-hodge-families.md#L870-L872) called the four corner components hyperplanes. The revised equation at each corner $b$ is $4P(b)^3+27Q(b)^2=0$. Diamond gives an $85\times85$ minor with reported determinant 4 for the rank-12 step and describes seven blowups resolving the base ideal $(w,X^7)$.
- The book spells out [connectivity in the cubic-cover example](https://github.com/hodge-computer/sextics/blob/d1f926717f662cc8df2b2c3536772d386df811a0/docs/06-rational-propagation.md#L26-L37) and [the image and dimension argument under strict growth](https://github.com/hodge-computer/sextics/blob/d1f926717f662cc8df2b2c3536772d386df811a0/docs/07-hodge-loci.md#L313-L326).

## Scope of checks

Hodge Lab counted 99 unchanged numbered section headings, 288 unique statement labels including 66 remarks, and 442 chapter citations whose labels all resolve in the source. The [authoring guide](https://github.com/hodge-computer/sextics/blob/d1f926717f662cc8df2b2c3536772d386df811a0/CONTRIBUTING.md#L315-L333) calls for stable labels. The [proposal explanation checker](https://github.com/hodge-computer/sextics/blob/d1f926717f662cc8df2b2c3536772d386df811a0/scripts/proposals/check-explanation.py#L39-L70) uses the book index to resolve references and checks chapters together when a proposal changes book documents or the index.

Diamond reports local content and formula checks, 31 maintenance tests, a `cycle-three` preflight and simulated navigation checks. He left visual browser verification outstanding in the PR description. Our comparison covered source and discussion records only. We did not render the site, recompute the minor, audit the proofs or run Lean.
