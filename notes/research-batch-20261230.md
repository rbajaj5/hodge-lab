# Research batch · 30 December 2026

**Both targets remain open.** The 70/30 allocation was a priority split. The primary effort went to constructing moving elliptic points on the skew sextic. The smaller parallel calculation tested the reported degree-seven families on Coupled Klein. Neither delivered a certificate.

| Target and test | What changed | Bound still in force |
| --- | --- | --- |
| [#127 · Moving points](skew-moving-20261230.md) | A cyclic candidate survives symmetry but fails the residue test. The obstruction persists after changes of order three and higher to the stated pencil. Two slope choices also rule out specified moving evaluations of the marked cubic. | Depends on Diamond's draft. Arbitrary pencils and general point fields remain open. |
| [#116 · Degree seven](../results/klein-septic-20261230/README.md) | The second equation rules out all fourteen individual weight spaces over $\mathbf C$, including the four surviving classes. | A single character modulo 14. Mixed weights and higher degrees remain open. |

## Run card and handoffs

[Source snapshot](../results/skew-moving-20261230/sources.json) · [Upstream](https://github.com/hodge-computer/sextics/commit/8d14c89b7d19f5c8b79a2b813032ac75c409dee9) · [Notebook parent](https://github.com/rbajaj5/hodge-lab/commit/3747ea89b233a83f7298fe6e1b0501ec744af58b) · [Shared board](one-reflection-skew-team-board.md)

Both input copies match the Git blobs at the pinned source. The snapshot records the discussion authors, permanent links, saved body hashes and original attachment hashes. The source versions predate these experiments. No upstream scripts or proofs were imported as solutions.

* **Skew objective.** Can one explicit moving point supply the nonzero projected trace in [Diamond's construction](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-20818671)? Use the same point for all three holomorphic forms. Stop a family when a necessary condition fails, or require a global coefficient before treating a survivor as progress toward support. Limit the construction to the cyclic symmetry ansatz, the specified leading terms and direct evaluations of the marked cubic.
* **Skew roles.** The coordinator used the earlier Pro work and the [mixed current](skew-mixed-current-20261024.md) to keep the unsolved source condition explicit. No new Pro answer is claimed. The earlier [eighth-power calculation](skew-A8-denominator-audit-20261024.md) was reused as a boundary. The new proof uses the elliptic graph criterion independently of that current. A geometry worker supplied the [cyclic descent argument](skew-cyclic-symmetry-20261230.md) and separately checked the constant parameter, the two-sheet argument and the order-six calculation. The coordinator applied descent to the rotated candidate, derived the obstruction from the third form, and checked the local identities and the isogeny by exact substitution.
* **Klein objective.** Can any of [Josh Diamond's survivors](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-20839792) satisfy the full polynomial equations? Start with the four diagonal families. Allow arbitrary Koszul correction and quotient. Widen to the fourteen individual classes only after the diagonal obstruction gave a workable linear elimination. Stop at degree seven and single weights, including both weight-zero branches. A modular obstruction needed a characteristic-zero rank argument.
* **Klein roles.** The algebra worker delivered [elimination and records](../results/klein-septic-20261230/README.md). A second worker rebuilt the operators, checked the colon and Koszul dimensions, the necessary equations on each branch and the 17 Macaulay tests using transposed matrices and kernels. The coordinator reproduced all three saved outputs in a fresh directory. The [audit](../results/klein-septic-20261230/AUDIT.md) records the common FLINT dependency. These are separate implementations using the same matrix library.

## Reproduce

Use scratch copies of both sibling result directories. Keep Python assertions enabled and use UTF-8. From the repository root, the skew checks use Python 3.12.10, SymPy 1.14.0 and PyYAML 6.0.3. The plot script uses Matplotlib 3.10.8 and reads the saved outputs of both calculations. The Klein replay used Python 3.11.9, python-flint 0.9.0 and SymPy 1.14.0.

~~~text
python -X utf8 results/skew-moving-20261230/moving.py
python -X utf8 results/klein-septic-20261230/check116.py
python -X utf8 results/klein-septic-20261230/klein.py
python -X utf8 results/klein-septic-20261230/audit_pure.py
python -X utf8 results/skew-moving-20261230/figures.py
~~~

Compare the first two Klein calculations with [check116.json](../results/klein-septic-20261230/check116.json) and [pure.json](../results/klein-septic-20261230/pure.json). Compare the audit output with [audit_pure.txt](../results/klein-septic-20261230/audit_pure.txt) allowing line-ending normalization. The skew program writes [checks.json](../results/skew-moving-20261230/checks.json). It verifies local polynomial identities, resultants and recurrence examples. The geometric arguments, trace and cohomology inputs and unbounded deductions are mathematical arguments outside the code.

[Skew residue plot](../results/skew-moving-20261230/residue.png) · [Klein rank plot](../results/klein-septic-20261230/ranks.png). The former shows the actual reduced coefficient for 17 integer choices. The latter distinguishes cubic deficits from the final full spans. Neither figure establishes existence or acceptance.

## Corrections and unsuccessful attempts

* The cyclic ansatz passed its symmetry test. At $m=-2$ even the leading $\beta$ residue is exact. Using only that coefficient would have missed the obstruction. The third form and the later $\beta$ coefficient both rule it out.
* The constant-parameter calculation's zero slope loses its mixed derivative when $u^2=7$. A nonzero slope repairs that gap. The first quadratic-jet argument had a possible equality case in Riemann–Hurwitz. Factoring the derivative rules it out.
* We discarded a chart argument that scaled an evaluation in the wrong direction. In the $c=d=1$ chart with new first coordinate $a$, the evaluation inherited from $a_{\rm old}=1$ is $u/a^2$. We had used $a^2u$. The separate change $\lambda\mapsto1/\lambda$ also changes the net's vanishing. No general exclusion for arbitrary $u=R(\lambda)$ is claimed.
* The symbolic checks caught a constant gcd content, a sign in the derivative $-3/\rho^4$ and a lost constant term in a preliminary factorization. The final exceptional discriminant is $(1-k\alpha_0)(1-k\alpha_0-\alpha_0^3)$. Both its squarefreeness and separation from $\alpha_0^3=1$ were checked after correction. The PDF text fallback used PyMuPDF after local command-line extraction was unavailable.
* The diagonal mixed-$Y$ calculation fell short by five dimensions at bidegree $(3,3)$. It reached all 700 at $(3,4)$. Initial full-class tests in weights 0 and 11 were inconclusive. Removing only coordinates forced by verified equations allowed the remaining blocks to close. An initial SymPy string conversion failed in the audit. Using the polynomial ring's expression conversion repaired it.

These are notebook results. No Lean run, protected verification, submission or upstream message took place. Monitoring, internal research and edits to this notebook leave the contribution tally unchanged. Any later authorized upstream action still requires a pushed ledger audit first.
