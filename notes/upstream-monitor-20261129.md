# Discussion reports and evidence limits — 29 November 2026

## Rank-one status update — 2 December 2026, 04:23 UTC

DiamondJM now reports modular closure of the pure-X Jacobian leftover and exclusion of purely Y-odd degree-seven denominators. The reply relies on the earlier properness argument for characteristic-zero transfer, which the author did not rederive over ℚ and Hodge Lab has not checked. Mixed-parity degree seven remains open. See the [new report, attribution and evidence limits](upstream-monitor-20261202-rank-one-degree-seven.md). The earlier statement below that the pure-X leftover was open is preserved as the November 29 observation.

## Availability update — 1 December 2026

The named four-plus-two certified-degree-seven packet is now linked and HEAD-accessible in the consolidated reply. The missing-link statements below describe the November 29 captures and remain historical. This does not verify the archive's contents or mathematical claims, and no new acceptance has appeared. See the [dated availability update and receipt](upstream-monitor-20261201.md).

## Correction — 29 November 2026, 23:04 UTC collection

The original 22:07 account below and ledger checkpoint 174 transposed the names of two targets. This is a Hodge Lab labeling error, not a change to the upstream claims. The captured discussion headers and the authors' explicit target names establish the following mapping:

| Discussion and source post | Correct target | Reported family data |
| --- | --- | --- |
| [#116 / 19869137](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-19869137) | `klein-coupled-character` | G14, affine dimension 50, rational Hodge numbers (63,246,63), proposed support-family bound 63 |
| [#127 / 19869131](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-19869131) | `one-reflection-skew` | G24, dimension 61, rational Hodge numbers (47,154,47), proposed support-family bound 47 |

In the historical section “One-reflection and Klein”, the first paragraph describes **Klein**, the second describes **one-reflection**, and the following degree-seven closure and Fermat-cover notation correction both concern **one-reflection**. In particular, the reported exclusion of all pure-character Jacobian degree-seven denominators belongs to `one-reflection-skew`. It leaves non-Jacobian `1110` components and even mixtures open. It is not a full degree-seven exclusion. The README table now uses this correct attribution; checkpoint 175 explicitly corrects checkpoint 174 without altering its history.

The [25 November note](upstream-monitor-20261125.md) and the [22:07 source receipt](../results/upstream-monitor-20261129/review.json) already have the correct source mapping and remain unchanged. The numerical data, claimed family scope, author attribution, unverified mathematical status, and four-plus-two bounds and missing packet are unaffected.

The next complete capture contains the same 58 comments and 26 replies. Seventeen records have later link/rendering edits; 67 records and all IDs and reply-parent relationships match. There are no additions, removals or thread metadata changes. These edits preserve mathematical claims, previously recorded credit and acceptance status; the mixed-biweight conic-pencil and flex-cover routes remain alternative drafts. Their mathematical arguments were not replayed.

Upstream remains at `d22d25556ed2de562945e3fb78d1b1cec489f367`, and all 385 target/policy pins match. Hodge Lab is based on `0f48690da5d7db3b94af5c3e8e669fa874d6fa17`, the preceding notebook publication. The catalogue remains **82 targets, 67 published acceptances and 15 without acceptance**, and the contribution tally remains **30 discussion contributions / one closed maintenance PR / zero accepted authored solves**. This correction and the bounded source comparison are recorded in the [new receipt](../results/upstream-monitor-20261129-2304/review.json); no upstream action or mathematical verification occurred.

## Historical account — 22:07 UTC

The original account is retained below. Its four target labels identified above are superseded by this correction.

Collected at 22:07 UTC. Benjamin Diamond now reports unconditional four-plus-two denominator bounds and Picard rank one for the polarized K3 factor, alongside family and construction restrictions for other targets. These are discussion claims, not mathematical checks executed by Hodge Lab or new published acceptances. The catalogue remains **82 targets, 67 published acceptances and 15 targets without acceptance**.

## Source pins and comparison

- Upstream: [`d22d25556ed2de562945e3fb78d1b1cec489f367`](https://github.com/hodge-computer/sextics/tree/d22d25556ed2de562945e3fb78d1b1cec489f367), unchanged from the preceding monitor.
- Hodge Lab before this update: [`5dd009891a15d41c4073752c7bbfe20421218383`](https://github.com/rbajaj5/hodge-lab/tree/5dd009891a15d41c4073752c7bbfe20421218383), with its current AGENTS.md and ledger through checkpoint 173 read.
- The separate repository-head baseline and all **385 target/policy blob pins** match. There is no new upstream commit, published acceptance, target change or policy revision in this comparison.
- Complete pagination of #44, #55, #56, #111–120 and #127 gives **58 top-level comments and 26 replies**. Of 81 prior records, 64 match and 17 are edited; three records are added and none removed. Existing reply-parent relationships match. Thread metadata changes are limited to updated timestamps in #115, #118 and #120.

The [machine-readable review](../results/upstream-monitor-20261129/review.json) preserves both repository pins, the complete current record manifest, old/new changed-record IDs, authors, timestamps and UTF-8 body hashes, reply parents, capture hashes and review classifications. The local raw snapshots remain under `work/discussion-monitor/20261129T210909Z` and `20261129T220707Z`; the separate repository baseline is `repository-heads-20261129T220707Z.json`.

## Four-plus-two: stronger claims, new packet still unlinked

Diamond's [edited reduction post](https://github.com/hodge-computer/sextics/discussions/120#discussioncomment-19694056) and [new reply to Robert Joseph](https://github.com/hodge-computer/sextics/discussions/120#discussioncomment-20010230) claim that the remaining geometric and Frobenius premises are closed. The stated bounds are different:

| Object | Author's new claimed lower bound |
| --- | --- |
| Full six-variable `four-plus-two-residual` certificate denominator | degree at least **7** |
| Four-variable core denominator | degree at least **8** |

The report claims a stronger support bound through core degree seven, including reducible, nonreduced and arbitrarily singular supports. It gives a degree-six nontrivial-deck H1,0 bound of 36, replacing the earlier bound 44, and degree-seven reducible bound 39; for irreducible degree-seven supports, it claims min(v1,v2) at most 12, below 16, whenever max(v1,v2) is at least 32. It claims controlled-reduction Frobenius certification at 37 and 67 and exclusion of proper nonzero deck-stable sub-Hodge structures of geometric origin over number fields, without requiring good reduction of a supporting resolution. It also claims `Aut(X_H) = <sigma> = Z/2`. These calculations and implications have **not** been replayed or proved here.

The post builds on kejace's earlier degree exclusion, kmehltretter82's reductions, Robert Joseph's support argument and DiamondJM's Frobenius work, with AI assistance disclosed. The [25 November note](upstream-monitor-20261125.md) remains the historical account of the earlier uncertified, conditional report. The new claim does not retroactively certify that old receipt.

Both new accounts still instruct the poster to attach `four-plus-two-certified-deg7.zip` “when posting”, without linking that packet. The historical residual archive and DiamondJM's earlier Frobenius archive are different evidence. Robert's [degree-six post](https://github.com/hodge-computer/sextics/discussions/120#discussioncomment-19835416) now explicitly notes that its own named ZIP still lacks an attachment link in the captured discussion. No archive was downloaded or executed in this monitor. The book's existing certificate-existence assertion, these denominator exclusions, an explicit certificate and accepted publication remain separate statuses; **no accepted four-plus-two submission is present**.

## Polarized K3 factor and rank-one biquartic

In [#115](https://github.com/hodge-computer/sextics/discussions/115#discussioncomment-20010224), Diamond reports geometric Picard rank **1**, a rank-21 transcendental lattice, trivial projective symmetry of the branch sextic and a full K3 automorphism group generated by the covering involution. The reported Picard argument uses van Luijk's method at 13 and 17 with p-adic reconstruction and discriminant square classes −2 and −497. Its claimed consequences include no elliptic fibration or (−2)-curve and exclusion of constructions requiring extra Picard rank or branch symmetry. The post credits Cinna Davis (`1337isnot1337`) for the earlier Picard bounds, Hodge endomorphism result and denominator bound at least eight, and Kristoffer Josefsson (`kejace`) for structural analysis. Those are prior contributions. General certificates and algebraic Kuga–Satake correspondences remain open.

In [#118](https://github.com/hodge-computer/sextics/discussions/118#discussioncomment-20010225), Diamond reports branch-symmetry and block-linear rigidity, exclusion of the cited basepoint-free quadratic-net construction in both orientations, and restrictions on specified equivariant moving block-split sections. The report also claims Higgs irreducibility for the **family** with rational Hodge numbers (208,866,208), projective parameter dimension 66 and Kodaira–Spencer dimension 49.

Its degree-seven reduction is limited to **Y-even denominators**: modulo the stated Euler gauge, candidates are reduced to an 18-dimensional pure-X Jacobian subspace subject to 34 quadrics. That subspace, mixed-parity degree-seven possibilities and degrees at least eight remain open. This is **not a full degree-seven exclusion or a new lower bound of eight**. Attribution retains Ben Burns (`fqlx`), kejace's degree-at-most-six exclusion and K7 structure, and Robert Joseph's invariant from another target.

Both new posts disclose AI assistance, claim no certificate or Lean HasCertificate proof, and supply no new executable archive link. Their mathematical claims were not verified here.

## One-reflection and Klein: family scope and a bounded degree-seven closure

Diamond's edited [one-reflection report](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-19869137) claims Higgs irreducibility of the rational conjugate-pair variation with Hodge numbers **(63,246,63)** in the 50-dimensional G14 family. Its modulo-109 multiplication and commutant computations are author-reported. The proposed consequence for a dominating divisor-support family is a sum of geometric genera at least 63.

The edited [Klein report](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-19869131) claims corresponding irreducibility for **(47,154,47)** in the 61-dimensional G24 family, including dominant base changes without a G24-stability requirement, and a support-family bound at least 47. Both irreducibility claims concern variations over parameter spaces. They do not establish unrestricted irreducibility of the fixed target fiber or solve its certificate problem.

For Klein, the author also claims elimination of the **19-dimensional Jacobian subspace** in the remaining pure-character `1110` degree-seven sector, using 44 necessary quadrics and a Gröbner computation modulo 32003. Combined with fqlx's earlier exclusions, this is claimed to exclude all **pure-character Jacobian** degree-seven denominators. A nonzero non-Jacobian `1110` component and even mixtures remain outside that closure. It is **not an exclusion of all degree-seven denominators**.

The scans now explicitly include additional non-reflection and conjugate-sector cases within their stated construction bounds. The Klein edit corrects the Fermat-cover notation to `tau r_6^3 = tau r_Y2` without changing the stated target-sector obstruction. Both posts expressly retain **mathematically open; no existence proof, certificate or Lean solve**. Prior rbajaj5 credit is unchanged.

## Historical and evidence-location edits

The two edited [symmetric](https://github.com/hodge-computer/sextics/discussions/117#discussioncomment-19494559) [posts](https://github.com/hodge-computer/sextics/discussions/117#discussioncomment-19789478) now distinguish the later accepted moving-line construction from earlier approaches. That acceptance and benediamond attribution were already recorded in checkpoint 172; they are not new acceptance or contribution credit.

Eight edits in #44, #112, #120 and #127 only migrate links or formatting. Three further #120 edits remove personal-fork links and add notes labelled as maintainer edits citing CONTRIBUTING.md; original authors remain kmehltretter82, and the API does not identify the editor. Mathematical statements and reply parents are unchanged. These are changes in evidence location, not newly executed verification or a newly observed policy revision. The receipt lists every affected permalink.

## Monitor run card and publication boundary

Objective and decisive question: identify meaningful source changes since the saved pins and update the independent notebook without expanding into research. Inputs are the two complete discussion snapshots, separately pinned repository heads and checkpoint 173. Root owns integration; three disjoint source reviewers supplied scoped comparisons consumed in this note. Acceptance checks are complete pagination, stable identities/parents, matching hashes, an append-only ledger, unchanged tally and a normal notebook push.

Process bounds were 45 seconds per network request, 240 seconds for the discussion collector, 20 seconds per local Git check and 45 seconds per Git network operation. The stop rule is completion of this source/status comparison; inaccessible evidence is recorded rather than retried or treated as proof. Outcome: source changes checked within monitoring scope. Mathematical claims remain author-reported; no arithmetic, geometric, Lean or protected-verifier replay occurred. This ordinary maintenance batch creates no new research visualization.

Publication is to Hodge Lab only, with commit and remote readback recorded separately after the push. No hodge-computer post, reply, edit, message or PR was made. The tally remains **30 discussion contributions, one closed maintenance PR, zero accepted authored solves**. Any separately authorized future upstream action still requires a prior ledger audit.


## 3 December 2026 addendum — polarized K3 deformation and support report

RAntonello now reports a rank-210 calculation along a selected deformation and two exclusions for specified pencil/discriminant-Jacobian constructions. Fixed-fiber support and the certificate problem remain open. These author-reported results were not verified here and are distinct from the earlier Picard calculation above. See the [new monitor note](upstream-monitor-20261203-k3-deformation.md); the earlier text remains history.

## Correction — 19 December 2026

PR 332 corrects the rational-sector description recorded above for coupled Klein: the three (63,246,63) inverse-character pairs are real summands, not separate rational sectors. The full nontrivial rational sector is (189,738,189). The author's revised support bound is sum h²,⁰≥189 for resolved source components of a support family over a smooth connected base dominating the complete 50-dimensional coefficient family, with nonzero projected Gysin image after resolving/shrinking. Projection may require symmetry translates. This gives no isolated-fiber bound; a proper subfamily needs its own propagation argument.

[New source, exact conditions and preserved attribution](upstream-monitor-20261219-klein-reflection.md#corrected-rational-sectors-and-support-scope). These are upstream corrections, not new calculations or proof verification by Hodge Lab. Earlier text and the previous target-name erratum remain historical.
