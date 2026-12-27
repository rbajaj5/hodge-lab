# Traceable certificate maintenance and source corrections — 22 December 2026

**16:31 UTC snapshot.** Upstream is [b8fd25cc](https://github.com/hodge-computer/sextics/tree/b8fd25ccfc88b23496da06bbf4873e782c598306), compared with [01cd2296](https://github.com/hodge-computer/sextics/tree/01cd2296eebc946420c022f054fc415988ab4e65). Hodge Lab starts from [9e7c2dbd](https://github.com/rbajaj5/hodge-lab/commit/9e7c2dbdcec5d8bc7b8520f5a0fc121188e95388), checkpoint 189.

Diamond's merged maintenance [PR 356](https://github.com/hodge-computer/sextics/pull/356), building on [PR 355](https://github.com/hodge-computer/sextics/pull/355), replaces constructions for three already accepted targets and describes concrete denominator degrees. This is **maintenance of existing acceptances**: the catalogue remains **80 targets, 66 acceptances and 14 without acceptance**, with original credit unchanged. `one-reflection-skew` remains open; its latest handoff is unchanged.

## Three specified constructions, with scope retained

| Target | Fixed q | Author-described denominator degree | Original acceptance credit |
| --- | ---: | ---: | --- |
| `one-reflection-y2-sector` | 1 | 408 | DiamondJM, [PR 144](https://github.com/hodge-computer/sextics/pull/144), 19 October 20:58:42 UTC |
| `holdout-q2` | 2 | 84 | HeadOfNaps, [PR 124](https://github.com/hodge-computer/sextics/pull/124), 19 October 14:03:12 UTC |
| `quadric-contact-broken` | 1 | 42 | HeadOfNaps, [PR 122](https://github.com/hodge-computer/sextics/pull/122), 19 October 07:37:50 UTC |

The [transverse-reflection explanation](https://github.com/hodge-computer/sextics/blob/b8fd25ccfc88b23496da06bbf4873e782c598306/data/one-reflection-y2-sector/solution.md) uses a moving quartic and bitangents on a quadratic cover, then a norm and descent. [Holdout at pole order two](https://github.com/hodge-computer/sextics/blob/b8fd25ccfc88b23496da06bbf4873e782c598306/data/holdout-q2/solution.md) combines two endpoint resultants of stated degree 42. [Broken reflections](https://github.com/hodge-computer/sextics/blob/b8fd25ccfc88b23496da06bbf4873e782c598306/data/quadric-contact-broken/solution.md) uses one cubic directional resultant.

The PR and explanations describe strict constructions with correction quotient **Q=0**. Their final `Submission.certificate` interfaces still conclude existential `HasCertificate` over complex-coefficient polynomials. That interface alone asserts neither a particular denominator degree, rational coefficients, strictness nor an expanded coefficient export. The bounded declaration inspection found endpoint/contact interfaces with quotient zero; the transverse descent declaration has explicit degree-408 homogeneity, nonzero and legality hypotheses. We did not establish an unconditional exact-total-degree theorem from those interfaces or inspect their proof logic. The table records the particular denominators described by the author, **not minimal degrees or independent degree verification**.

PR 356 says compact formulas are evaluated during Lean elaboration to generate candidates, with separate identity, weight and legality checks. Its reported comparison of **58,725 terms** against earlier expanded witnesses is an author-reported check. We neither repeated it nor exported/audited a complete expanded witness. A rational-function construction or quadratic descent should not be silently relabelled a reviewed rational-coefficient certificate theorem.

The previous Fermat-cover/moving-conic and finite-algebra constructions remain historical, with their original authors and antecedent credits retained in the review. The unchanged transverse provenance still contains a stale no-accepted-proof string; its unchanged acceptance record supplies the published status. [Pinned source scope and historical attribution](../results/upstream-monitor-20261222/certificate-scope-review.json).

## Observed maintenance CI and its limits

The PR 355 submitted head is `b533e843506ec9036cf549a8a612d3c4ef6f05b3`. Its [repository-build run](https://github.com/hodge-computer/sextics/actions/runs/50935565783) succeeded, with shared-library build/recheck and **18 observed application rechecks**. The author's local dependency-plan description named 19 accepted solves; we do not turn that plan into an observed nineteenth application pass.

PR 356 head `3cfc465e5e56376235d1951df8a30d36bc65d77c` has a successful [repository-build run](https://github.com/hodge-computer/sextics/actions/runs/51102198720), including the shared library and [holdout-q2](https://github.com/hodge-computer/sextics/actions/runs/51102198720/job/157803094201), [quadric-contact-broken](https://github.com/hodge-computer/sextics/actions/runs/51102198720/job/157803094235) and [one-reflection-y2-sector](https://github.com/hodge-computer/sextics/actions/runs/51102198720/job/157803094291) rechecks.

Separate workflows did not reach their mathematical checks. PR 355's [large-recheck run](https://github.com/hodge-computer/sextics/actions/runs/50935562151) failed at the current-PR/base guard before provisioning; its recheck job was skipped. PR 355 protected proposal verification was also skipped. PR 356's [proposal run](https://github.com/hodge-computer/sextics/actions/runs/51102192834) and [large-recheck run](https://github.com/hodge-computer/sextics/actions/runs/51102193074) failed while resolving current immutable PR commits; the protected verification and large recheck were skipped. We do not count those skipped jobs as passes or interpret guard failures as mathematical counterexamples.

The inspected successful runs expose job/step status and compiled-library artifacts, not separate downloaded kernel/axiom reports. No compiled artifact was downloaded or executed. The PR's kernel-replay and axiom-audit statements remain author reports beyond the CI-success metadata inspected here. These maintenance runs are distinct from historical protected solve receipts and acceptance publication. No new acceptance or full-book verification follows from them. [Exact heads, runs and job evidence](../results/upstream-monitor-20261222/ci-review.json).

## Explicit corrections to the symmetric-residual explanation

[Current source](https://github.com/hodge-computer/sextics/blob/b8fd25ccfc88b23496da06bbf4873e782c598306/data/symmetric-sextic-residual/solution.md) and Chapter 3B revise the earlier account:

- The moving-line construction is described through a **two-parameter family of cubic surfaces**, clarifying the fixed-parameter affine-cone/projective-surface distinction. The earlier notebook's cubic-threefold wording is retained with an appended correction.
- The quotient includes block signs. Of seven brackets in the displayed Poisson identity, only the last is vertical; the other six mix base and fiber coordinates.
- The good specialization changes from `(2,1,5)` to **`(2,3,5)` over F_1009**.
- `Q5` is described as the leading coefficient of a quadratic and coprime to the full norm, appearing later in a reduction denominator. The earlier `Q5^3` factor claim is replaced.
- The text removes the earlier assertion that expanded certificates necessarily have degrees in the high hundreds or thousands. It states cancellations before the sheet sum and removes separate norms of `det M` and `U V`; remaining cancellations, chart boundaries and physical-lift denominators still matter.

The book also narrows vertical Poisson elimination to source-dependent candidate construction, requires isolating the squarefree branch factor and a nondegenerate recovery chart, and distinguishes normalized-trace descent from ordinary trace. These are **observed source corrections**, not algebraic checks performed here. The accepted status and benediamond's original credit are unchanged. [Correction record](../results/upstream-monitor-20261222/book-display-review.json).

## Book claims and visual evidence

PRs [353](https://github.com/hodge-computer/sextics/pull/353) and 355 add characteristic-zero constructions for smooth ternary quartics/double planes and smooth degree-d hypersurfaces in projective d-space. The dimension hypothesis is explicit. Their differentiation, clearing and homogeneous-extraction arguments are author-written mathematical claims; we did not verify them. Statements at those earlier merges that the three constructions were only alternatives predate PR 356's maintenance.

Other solution edits explain a triangle denominator, cancellations between specified corrections and factors forced by particular chosen fields. They do not identify every pole of a transported primitive or give unrestricted denominator bounds. The holdout extraction explanation continues to disclaim minimal or optimized degree.

The revised [display policy](https://github.com/hodge-computer/sextics/blob/b8fd25ccfc88b23496da06bbf4873e782c598306/MAINTAINING.md) requires an atlas highlight to represent the complete **reduced zero set of one specified denominator on the chosen real section**, including factors contributing isolated points, without repeated multiplicities. Partial support remains unavailable. This policy and exact display-program claims are distinct from numerical mesh sampling, which may miss small components or tangencies. The degree-60 broken-reflection display polynomial is described as matching the degree-42 denominator times a positive factor on that section; its display degree is not a new certificate degree.

The homepage's colored double-plane curves are expressly decorative and independent of the atlas certificate denominators. Surface generation and divisor tracing now use separate workers; packaging retains the selected homepage curve file. These are presentation/runtime changes, not changes to protected solve contracts or acceptance credit. We did not run rendering code, inspect the live UI or reproduce performance measurements.

## Coverage and publication boundary

The pinned range contains **21 commits and 169 changed files: 44 added, 79 removed and 46 modified**. Complete untruncated trees confirm unchanged blobs for **80 target statements, 66 acceptance records, 66 proof manifests and 80 provenance records**, plus catalogue order and discussion bindings. Proof implementations do change; unchanged manifests do not mean unchanged proofs.

Among the 12 separate policy/document pins, `formal/TECHNIQUES.md`, `MAINTAINING.md` and `infra/aws/README.md` change. Operative protected solve policy, workflows, sandbox and runner/resource settings match. All pages of the required 14 discussion threads were fetched: **71 comments and 31 replies**, unchanged by ID, creation/update time, author, URL, UTF-8 body hash, parent/thread identity and metadata.

Our executed checks were bounded retrieval, metadata/source/hash comparisons and notebook consistency. No mathematical replay, proof-logic review, research code, Lean, verifier, build or rendering execution occurred. Requests were bounded at 45 seconds, discussion collection at 240 seconds, local Git operations at 20 seconds and Git network operations at 60 seconds. Ordinary status maintenance requires no new research visualization. Prompt 3 and alternative drafts were not reopened.

The notebook retains prior text and receipts, appends checkpoint 190 and records a normal push separately. The tally remains **30 discussion contributions, one closed maintenance PR, zero accepted authored solves**. No upstream post, reply, edit, message or PR occurred. Separately authorized future upstream publication still requires a prior pushed-ledger audit. [Structured review](../results/upstream-monitor-20261222/review.json).


## Later source changes — 27 December 2026

The [new comparison](upstream-monitor-20261227-skew-and-support.md) supersedes two current-status descriptions above. The symmetric-residual proof now uses three singular conics directly. [Diamond’s comparison](https://github.com/hodge-computer/sextics/discussions/117#discussioncomment-20637932) concerns equality of rational fields on the conic and allows different clearings. The [updated homepage guide](https://github.com/hodge-computer/sextics/blob/b7669b5aa12926cca49215c937928b95bdc9c89f/slices/notes/home.md) explains live curves from bitangents and cubic lines. The earlier decorative-curve description applies to the 22 December pin. The three original acceptance records and their verification scope remain unchanged.
