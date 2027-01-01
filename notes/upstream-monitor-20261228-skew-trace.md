# One elliptic point on the skew sextic and the revised three-deck proof

**28 December 2026, 04:38 UTC** · [Pinned upstream source](https://github.com/hodge-computer/sextics/commit/19fef4f577009aee37467884f177ab6f40ab84ea) · [Comparison receipt](../results/upstream-monitor-20261228-skew-trace/review.json)

**The skew target remains open.** Benjamin Diamond reports a criterion and obstructions for particular constructions. Separately, the accepted three-deck K3 target now uses a shorter proof. The catalogue still has **66 published acceptances among 80 targets**.

## What one point would have to supply

[Diamond’s new post in #127](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-20818671) builds on [Diamond and Burns’ moving-point criterion](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-20635659), [Ben Burns’ marking and arithmetic work](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-20497365) and [Diamond’s holomorphic refinement](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-20643477). The following summarizes the post. Diamond states that the work used OpenAI Codex and has no Lean formalization. We did not review the attached PDF or run the supplement.

Over the 24-sheet marking $M$, let $Q$ be an algebraic point on $y^2=x^3+1$ and let $p:T\to M$ be the projection of its resolved graph. Diamond reports that divisor support is equivalent to obtaining a nonzero projected trace for some $Q$ and some holomorphic two-form $\kappa$ on $T$. He says the same point would then have to produce **all three** forms $\beta$, $c\beta$ and $b\lambda\beta$ before final projection, by varying $\kappa$ in

$$
\kappa\longmapsto p_*\bigl(Q^*(dx/(2y))\wedge\kappa\bigr).
$$

The post does not exhibit such a point. Its stated restrictions have distinct scopes.

- On the specified marking model, the graph would be nonnormal along a surface. Its normalization above the collision locus would contain a surface of geometric genus at least 47.
- A pencil with an isolated critical point outside the common zero set of the three forms is reported to fail in every point degree. The location and isolation hypotheses matter. For the cyclic cubic case the reported linear reduction assumes a fixed ordinate.
- For the 36 odd sextic monomials whose exponents on $X_2,Y_1,Y_2$ agree modulo three, Diamond reports an ambient primitive for every combination on `triple-deck-k3` and only the zero combination on `one-reflection-skew` **with $h=Y_1Y_2/X_2^2$ fixed**. This leaves other pencils and the unrestricted skew problem open.

## What changed in the three-deck proof

[PR 380](https://github.com/hodge-computer/sextics/pull/380) replaces the dominance and Laurent specialization argument for [weighted integration](https://github.com/hodge-computer/sextics/blob/19fef4f577009aee37467884f177ab6f40ab84ea/docs/04-explicit-constructions.md#L1010-L1048) with a polynomial path ending on a coordinate hyperplane. The [shared theorem](https://github.com/hodge-computer/sextics/blob/19fef4f577009aee37467884f177ab6f40ab84ea/formal/lean/HodgeComputer/Constructions/PolynomialCurves/WeightedIntegration.lean#L117-L144) keeps the strict inequality between total weighted degree and total weight. [Pole reduction](https://github.com/hodge-computer/sextics/blob/19fef4f577009aee37467884f177ab6f40ab84ea/formal/lean/HodgeComputer/Constructions/DoubleOctic/PoleReduction.lean#L240-L268) now selects the least sufficient bound.

[PR 381](https://github.com/hodge-computer/sextics/pull/381) uses that method on three sheets. With the slope and ratio fixed, the [new construction](https://github.com/hodge-computer/sextics/blob/19fef4f577009aee37467884f177ab6f40ab84ea/data/triple-deck-k3/solution.md) varies four coordinates of weights $(1,1,2,3)$, so $6<7$. Diamond credits `kejace` for the pencil and original solution, and draws on work by `fqlx`, `HeadOfNaps` and `hodgepodgeconjecture` for transport, descent and the chain rule. The [published acceptance](https://github.com/hodge-computer/sextics/blob/19fef4f577009aee37467884f177ab6f40ab84ea/data/triple-deck-k3/acceptance.json) remains `kejace`’s [PR 346](https://github.com/hodge-computer/sextics/pull/346).

The [Lean conclusion](https://github.com/hodge-computer/sextics/blob/19fef4f577009aee37467884f177ab6f40ab84ea/data/triple-deck-k3/Solution.lean#L124-L131) remains `HasCertificate` for the prescribed numerator $X_0^3Y_0^3$ at index $q=1$ with denominator $F^2$ in the input fraction. It gives no numerical clearing degree or strictness guarantee by itself. The [family argument](https://github.com/hodge-computer/sextics/blob/19fef4f577009aee37467884f177ab6f40ab84ea/docs/11-weighted-threefolds.md#L1038-L1068) and [coefficient propagation example](https://github.com/hodge-computer/sextics/blob/19fef4f577009aee37467884f177ab6f40ab84ea/docs/06-rational-propagation.md#L73-L99) are written mathematics. The latter concerns 48 reduced targets, 24 each at indices 1 and 2, reached in at most three coefficient derivatives. That count concerns a different calculation from the 36 monomials in #127.

## Denominator degrees and atlas status

- **Three-deck K3.** The [previous program](https://github.com/hodge-computer/sextics/blob/a69948830cff669855ab2a48fa4bfb27cf701c7c/slices/divisors/triple-deck-k3.json) used degree 5,814. In the [new guide](https://github.com/hodge-computer/sextics/blob/19fef4f577009aee37467884f177ab6f40ab84ea/slices/triple-deck-k3/note.md#L123-L145), 5,814 is the degree of the factor $D_*$. The reported common denominator $D=D_*^{13}F_p^2$ has degree **75,592**, matching the [current display program](https://github.com/hodge-computer/sextics/blob/19fef4f577009aee37467884f177ab6f40ab84ea/slices/triple-deck-k3/divisor.json). On the saved section $F_p=6p^5$ and $p$ already divides $D_*$. The guide therefore describes the same zero set there. The later homogeneous extraction changes multiplicities.
- **Holdout and ternary deformation.** The [central guide](https://github.com/hodge-computer/sextics/blob/19fef4f577009aee37467884f177ab6f40ab84ea/slices/holdout/note.md#L5-L22) and [deformation guide](https://github.com/hodge-computer/sextics/blob/19fef4f577009aee37467884f177ab6f40ab84ea/slices/holdout-ternary-deformation/note.md#L6-L18) describe a degree-**44,302** common clearing before final homogenization. The full resultant norm cannot yet be traced in the viewer, so both switches remain disabled. None of these three guides establishes a minimum degree or supplies an expanded witness export.
- [PR 382](https://github.com/hodge-computer/sextics/pull/382) groups view sources under `slices/<id>/`. We matched the 80 saved views and homepage by blob. [PR 383](https://github.com/hodge-computer/sextics/pull/383) moves formulas to `data/<id>/presentation.json`. We compared all 80 sets of formulas and ordered definitions. The [Open badge](https://github.com/hodge-computer/sextics/blob/19fef4f577009aee37467884f177ab6f40ab84ea/assets/app.js#L1074-L1081) means no accepted Lean proof. It carries no conclusion about mathematical existence. The 66 acceptances include 41 with witness files and 25 without.

## Verification and publication scope

| Submitted head | Repository build metadata |
| --- | --- |
| [380 · 5e8ac84f](https://github.com/hodge-computer/sextics/commit/5e8ac84fd9fb24c66eb3c25d13240f5fcfbbac9d) | [Run 52218952452](https://github.com/hodge-computer/sextics/actions/runs/52218952452) succeeded on the shared-library recheck and seven applications, including the three-deck implementation at that stage. |
| [381 · 719f0dd7](https://github.com/hodge-computer/sextics/commit/719f0dd72e7f47cf4dbd2146ca8169d23200146c) | [Run 52222698411](https://github.com/hodge-computer/sextics/actions/runs/52222698411) built the shared library and rechecked `triple-deck-k3`. [Another run](https://github.com/hodge-computer/sextics/actions/runs/52221825167) at that head skipped the Lean jobs. |

Separate protected proposal verification and large-solve rechecks skipped on both heads. Diamond’s local replay, axiom, determinant and rendering checks remain author-reported. We compared sources, records and CI metadata. We did not run proofs, mathematical scripts or rendering. Historical protected receipts remain tied to the original submissions.

The [previous pin](https://github.com/hodge-computer/sextics/commit/a69948830cff669855ab2a48fa4bfb27cf701c7c) and current pin differ by 14 commits. Both complete Git trees matched the retrieved trees. All statements, acceptances, proof manifests, witnesses, provenance records and discussion mappings match. The maintenance and techniques guides changed while solve-policy and verification workflow pins stayed fixed. All 107 earlier comments and replies across the 14 threads match, including their timestamps and UTF-8 body hashes. The one new top-level post brings the total to 76 comments and 32 replies. No upstream communication or contribution occurred.

## 1 January 2027 follow-up

[Diamond’s subsequent note](upstream-monitor-20270101-skew-support.md) reports a necessary second elliptic factor on the geometric generic surface fiber of the point’s own field. This restricts the possible covers in the December criterion. No successful point is known from the report.
