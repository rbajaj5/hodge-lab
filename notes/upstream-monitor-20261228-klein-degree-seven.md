# Coupled Klein at degree seven

28 December 2026, 17:01 UTC · [Josh Diamond’s reply in #116](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-20839792) · [Fixed target](https://github.com/hodge-computer/sextics/blob/d6825503fc2ed98a1d02f01d609947fd0959db42/data/klein-coupled-character/instance.rec) · [Monitoring receipt](../results/upstream-monitor-20261228-klein-degree-seven/review.json)

**Degree seven remains open.** Josh Diamond (`DiamondJM`, assisted by Claude Code) reports a calculation modulo 1009 for `klein-coupled-character`, with $q=1$ and $A=X_0^3Y_0^3$. Four of fourteen individual character classes survive his second-order test. Passing that test gives candidates for further checks. It does not supply the numerator and quotient required for a certificate.

## What the two tests cover

| Test | Reported outcome | Limit |
| --- | --- | --- |
| Necessary second-order condition, one character at a time | Ten classes have no projective solutions. Each of the three 11-variable classes gives a degree-eight curve. The 24-variable class has a three-dimensional projective locus of degree 72. | The four surviving loci and mixtures of characters remain unresolved. |
| Full system for a fixed denominator | At four points on the $X_0$ curve, the coefficient and augmented ranks were 571 and 572. A control with a different source was solvable. | The inconsistency applies to the four tested denominators over the stated field. It does not exclude the whole curve or establish a characteristic-zero bound. |

[Kristoffer Josefsson’s earlier sweep](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-20323385) reported no excess in degree seven beyond the Jacobian ideal. Diamond studies denominators **inside** that ideal. He describes a family $D=\ell\,\delta(F)$, with $\ell$ linear and $\delta$ a diagonal vector field. Modulo the Euler field, the second-order test on this family reduces in his account to three quadrics in projective four-space. This explains why the earlier sweep and the surviving curves can coexist.

Diamond credits Josefsson (`kejace`) for the [degree-six bound](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-19345484) and sweep, [Benjamin Diamond](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-19869137) for the group analysis and second-order reduction, and [Ben Burns](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-19187716) for the source reductions. The [November erratum](upstream-monitor-20261129.md) still applies. The earlier pure-character exclusion concerned one-reflection (#127), a different target.

## Evidence and publication

The reply was created at 16:01:33 UTC and updated at 16:34:48 UTC. The first snapshot containing it already had the updated text. Hodge Lab checked the thread, source and publication records. We did not inspect the attachment, reproduce the calculations or run Lean. The author claims no certificate, Lean proof or solve PR. At [the unchanged upstream commit](https://github.com/hodge-computer/sextics/commit/d6825503fc2ed98a1d02f01d609947fd0959db42), this target has no `Solution.lean` or `acceptance.json`. The catalogue still has 66 acceptances among 80 targets.
