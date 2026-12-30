# Two-parameter moving points and mixed denominators

**30 December 2026 · Both sextics remain open.** We kept the 70/30 split as a research priority. On #127 the three conjugate points of a cubic must move as an unordered triple in two parameters. We found explicit examples with this property and obstructions to each. On #116 we proved a lower bound of five nonzero weights for a degree-seven certificate in the tested formulation.

| Test | Result | What still needs work |
| --- | --- | --- |
| [#127 · four constructions](skew-two-20261230.md) | For a cubic with full permutation group even in the limiting directions, two trace identities and both symmetries give at most 34 forms in one character. Success would require 44. | The 34 bound uses homogeneity on the $\lambda=1$ slice. The first symmetry alone allows 77. |
| [#127 · two more examples and an infinite family](skew-zero-20261230.md) | A different slice handles nonhomogeneous directions of bounded degree. For $y=b^3x+c^3$ the trace lowers 45 to 42. A product of curves excludes $y=bx+c^n$ for every integer $n\ge2$. | For $y=bx+c$ the last tangential derivative does not vanish. This test alone gives no answer there. |
| [#127 · cyclic comparison](skew-cyclic-moments-20261230.md) | The endpoint of the volume integral rules out the specified ring of ordinates and its two reciprocal transforms. | Independence under a marking symmetry is weaker than a dominant map to the plane of lines. General rational ordinates remain open. |
| [#116 · mixed degree seven](../results/klein-mixed-20261230/README.md) | All 91 pairs, 364 triples and 1,001 four-weight supports are excluded. The final total is 8,080 mixed supports excluded and 8,289 undecided. | [58 of the 2,002 five-weight supports](../results/klein-mixed-20261230/reuse.json) remain. No claim about higher denominator degree. |

## Run card

[Notebook parent](https://github.com/rbajaj5/hodge-lab/commit/7582c6e1766ea18569952aa11aedf784b2994dba) · [Upstream](https://github.com/hodge-computer/sextics/commit/8d14c89b7d19f5c8b79a2b813032ac75c409dee9) · [Input and attachment hashes](../results/skew-moving-20261230/sources.json) · [Batch record](../results/skew-two-20261230/batch.json) · [Target board](one-reflection-skew-team-board.md)

The two discussion reads at 12:39 UTC matched the stored records by ID, timestamp and UTF-8 body hash through all replies. We reused the earlier mathematical handoff and the [previous batch](research-batch-20261230.md). No new Pro response or upstream calculation is credited to this batch.

* **Primary task.** Can a non-Galois cubic supply the required net in [Benjamin Diamond’s draft](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-20818671), building on [Diamond and Burns](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-20635659)? The coordinator constructed the lines, checked monodromy and tested the restrictions at fixed parameter values. The geometry checker reconstructed the character table, checked descent before restriction, and examined the two additional slices. The checker also supplied the cyclic comparison using the existing pushforward formula in A/fibers.md. We adopted the corrections on the first-cut cohomology term, the character shift of the second moment and the incidence trace. Stop each family at a contradiction or a missing necessary implication. The symbolic checks do not certify the draft's Hodge-theoretic inputs.
* **Secondary task.** Can mixed weights undo the [single-character exclusions](../results/klein-septic-20261230/README.md) following [Josh Diamond’s second-order test](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-20839792)? The algebra lead retained shared Koszul coefficients between two outputs when independent coefficients failed. The checker supplied the gradient-ideal tests and a modular reconstruction of the decisive rational elimination. We used the 17 unresolved four-sets as a bounded follow-up, with [size caps and missed ranks](../results/klein-mixed-20261230/FOUR.md). The checker [reapplied exactly the successful witnesses](../results/klein-mixed-20261230/REUSE.md) only when the required sums were unique. Stop before new matrices on five-sets. The coordinator replayed the scripts and checked the exact support conditions.
* **Scope.** Notebook computations and conditional geometry only. No construction of the requested primitive, no Lean or protected verification, no acceptance, and no upstream communication. Keep the ledger audit before any separately authorized upstream action.

## Replay and visual checks

Use a fresh checkout and keep the neighboring input directories. Run with assertions enabled. In [the geometry directory](../results/skew-two-20261230/) use Python 3.12.10, SymPy 1.14.0 and PyYAML 6.0.3.

~~~text
python -B -X utf8 lines.py
python -B -X utf8 zero.py
~~~

The [first record](../results/skew-two-20261230/checks.json) checks the target substitution, local polynomials and character counts. The [second record](../results/skew-two-20261230/zero.json) checks the further slices. The [algebra instructions](../results/klein-mixed-20261230/README.md#reproduce) give the order for the ten scripts under Python 3.11.9. Their JSON records separate the initial enumeration, the four-weight extension and reuse. The previous pure tests serve as inputs.

Finally run [figures.py](../results/skew-two-20261230/figures.py) from the geometry directory with Python 3.12.10, Matplotlib 3.10.8 and NumPy 2.4.2. It uses the saved records. The figures show the bottlenecks in the calculations. They provide no independent proof.

[Character dimensions](../results/skew-two-20261230/characters.png) · [Incidence trace](../results/skew-two-20261230/zero.png) · [Mixed supports and cubic ranks](../results/klein-mixed-20261230/coverage.png)
