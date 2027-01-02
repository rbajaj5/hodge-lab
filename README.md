# Hodge Lab

**Exact computation, geometric experiments, and a public research ledger.**

An independent research notebook by [Ravi Bajaj](https://github.com/rbajaj5), exploring the fixed polynomial-certificate problems in [hodge-computer/sextics](https://github.com/hodge-computer/sextics). It brings together candidate constructions, exact exclusions, visual explanations, formal checks, and the record of what each experiment established.

[Research ledger](LEDGER.md) · [Current feedback audit](notes/one-reflection-skew-feedback-audit.md) · [Visual idea atlas](notes/idea-atlas.md) · [Lean proofs](formal/README.md) · [Sources](SOURCES.md)

[How research runs are managed](notes/assured-research-workflow.md): bounded
discovery, current evidence, independent checks and recovery from failed
attempts, adapted from Ravi Bajaj's delay-aware runtime-assurance work.
The [shared target board](notes/one-reflection-skew-team-board.md) assigns
complementary construction and checking responsibilities with explicit handoffs.
Lean is benched in the current solution-focused batch at the user's direction.

## Current frontier

**2 January 2027 · [Sixfold lines with moving points](results/skew-lines-20270102/README.md) and [pure octics](results/klein-pure-20270102/README.md).** For skew, both rows interpolate for arbitrary ordinary orders on six diagonal lines and on an open family over a Fermat curve, subject to the stated point and contact conditions. The [interior argument](results/skew-lines-20270102/general.md) applies on any sixfold line. For Coupled Klein, weights 1, 9 and 11 are excluded. Only weight zero remains among pure degree-eight classes, and its cubic field must fail to preserve at least one coordinate ideal in the Y variables. Mixed octics and both targets remain open. [Order bounds and ranks](results/skew-lines-20270102/checks.png)

**2 January 2027 · [Two points on a sixfold line](results/skew-line-20270102/README.md) and [degree-eight denominators](results/klein-octic-20270102/README.md).** Both skew rows interpolate in every degree for the previously tested pair and three contact lists, including at arbitrary ordinary orders. For Coupled Klein the normalized equations rule out ten pure octic weights. Only 0, 1, 9 and 11 survive these single-weight tests. Mixed octics and both targets remain open. [Bounds and ranks](results/skew-line-20270102/bounds.png) · [Published replies](LEDGER.md#replies-39-and-40)

**2 January 2027 · [Several ordinary points](results/skew-multiple-20270102/README.md) and [the degree-seven exclusion](results/klein-eleven-20270102/README.md).** For Coupled Klein, three coefficient cases reduce every septic denominator to the four previously excluded weights. This rules out nonzero degree-seven denominator classes in the normalized equations. For skew, both rows interpolate for general pairs, general triples and general collinear sets under the stated contact assumptions. The [explicit triple](results/skew-multiple-20270102/vertices.md) also handles a sixfold incidence. Both targets remain open. [Search figure](results/skew-multiple-20270102/search.png) · [Published replies](LEDGER.md#replies-37-and-38)

**2 January 2027 · [Multiple higher contacts](results/skew-higher-20270102/README.md) and [Coupled Klein](results/klein-nine-20270102/README.md).** At the all-ones point and all five coordinate sections, neither skew row gains rank in any degree for orders up to the contact weights. The [line criterion](results/skew-higher-20270102/proof.md) also covers any fixed number of general sections with this point. For Klein, all eight nine-sets and all 53 ten-sets are excluded. A degree-seven denominator would need **at least eleven weights** modulo the sextic. The 187 larger supports remain undecided. Both targets remain open. [Search figure](results/skew-higher-20270102/search.png) · [Published replies](LEDGER.md#replies-35-and-36)

**2 January 2027 · [Linear divisor tests](results/skew-linear-20270102/README.md) and [Coupled Klein](results/klein-five-20270102/README.md).** The [new order criterion](results/skew-linear-20270102/orders.md) requires a tight prime with positive branch order divisible by six. No rank increase appeared in 291 two-point cases. A Klein septic needs at least nine weights. The checks exclude all 58 previously undecided five-sets and leave 248 possible supports overall. Both instances remain open. [Published replies](LEDGER.md#replies-33-and-34) · [Search figure](results/skew-linear-20270102/search.png)

**2 January 2027 · Shared upstream.** [Coupled Klein](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-21002910) now has a [replay packet](https://github.com/user-attachments/files/37092737/klein-seven.zip) for the calculation excluding degree-seven denominators supported on at most four weights. The [skew discussion](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-21002911) has the product-surface argument for $y=bx+c^n$ with $n\ge 2$, conditional on Diamond’s December draft. Both targets remain open. [Publication record](LEDGER.md#posts-31-and-32)

**1 January 2027 · [Diamond’s linear test for #127](notes/upstream-monitor-20270101-skew-support.md).** Diamond reports that a moving point needs a second independent elliptic factor on the geometric generic surface fiber of its field. Testing generators covers all degrees for fixed vanishing conditions. The choice of conditions remains unbounded, and no certificate was found.

**30 December 2026 · [Two-parameter lines and mixed denominators](notes/research-batch-two-20261230.md).** For [#127](notes/skew-two-20261230.md) six moving lines and [an unbounded family](notes/skew-zero-20261230.md) fail necessary tests under Diamond's draft. For [#116](results/klein-mixed-20261230/README.md) a degree-seven denominator would need at least five nonzero weights modulo the sextic. [58 five-weight supports](results/klein-mixed-20261230/reuse.json) remain undecided. Both targets remain open.

**30 December 2026 · [Moving points and degree seven](notes/research-batch-20261230.md).** On [#127](notes/skew-moving-20261230.md), a cyclic point passes symmetry but fails the three-form test. The residue argument excludes specified families of pencils in every point degree, conditional on Diamond's draft. On [#116](results/klein-septic-20261230/README.md), exact elimination rules out degree-seven denominators in any one of the 14 character spaces over $\mathbf C$. Mixed characters remain open. Neither target is solved.

**28 December 2026, 22:04 UTC.** Diamond’s one-certificate criterion now allows any fixed nonzero odd sextic over the algebraic numbers. It still requires a certificate on the geometric generic member. All 66 acceptances are unchanged. [Generic scope, genus-four test and critical-degree limits](notes/upstream-monitor-20261228-traced-boundaries.md)

**28 December 2026, 17:58 UTC.** The book corrects the Hessian grading, K3 normalization and Weierstrass corner equations. The elliptic-quotient argument cited in #127 moved to Proposition 3.3.12. All 66 acceptances are unchanged. [Corrections and current references](notes/upstream-monitor-20261228-book-references.md)

**28 December 2026, 17:01 UTC.** Josh Diamond reports that four of fourteen individual character classes survive a degree-seven test modulo 1009 for coupled Klein. The full system failed at four points on one curve. The target remains open. [What the two tests cover](notes/upstream-monitor-20261228-klein-degree-seven.md)

**28 December 2026, 07:45 UTC.** Upstream now uses fixed Lean theorem names in `Solution.lean` and has retired `proof.json`. All 66 acceptances and contributor credits are unchanged. [Submission rules and CI coverage](notes/upstream-monitor-20261228-solve-conventions.md)

**28 December 2026, 04:38 UTC.** Diamond reports that one elliptic point would have to recover three prescribed forms for `one-reflection-skew`. No point is supplied and the target remains open. The revised three-deck K3 proof keeps `kejace`’s acceptance. The catalogue remains **66 of 80 accepted**. [Trace criterion, denominator degrees and recheck scope](notes/upstream-monitor-20261228-skew-trace.md)

**28 December 2026, 00:35 UTC.** Upstream now places individual book credits in PR descriptions. PR 379 retains Burns’ moving-point attribution and corrects the ambient space of a hyperplane double cover. Acceptance remains **66 of 80**. [Source changes and verification scope](notes/upstream-monitor-20261227-skew-and-support.md#28-december-2026-book-attribution-and-a-correction)

**27 December 2026, 22:35 UTC.** Diamond and Burns describe a moving-point criterion for `one-reflection-skew`. The specific decomposition is still open. The revised cyclic-Fano proof explicitly credits `rbajaj5` for the cyclic quotient and uses a new weighted Taylor construction. Ten accepted implementations changed. **80 targets, 66 acceptances, 14 without acceptance.** [Discussion, support results, attribution and CI scope](notes/upstream-monitor-20261227-skew-and-support.md) · [Previous status table](https://github.com/rbajaj5/hodge-lab/blob/6ed241d69b7ea0c9d2952d21ca24107a2907f93d/README.md#current-frontier)

**22 December 2026, 16:31 UTC.** Upstream maintenance describes strict constructions with denominator degrees **408, 84 and 42** for three already accepted targets, retaining DiamondJM’s and HeadOfNaps’ original credit. The three application rechecks succeeded; degree and expanded-witness claims were not independently verified here. Symmetric-residual geometry, norm and specialization corrections are recorded explicitly. Catalogue unchanged: **80 targets, 66 acceptances, 14 without acceptance**. [Constructions, CI scope, corrections and display limits](notes/upstream-monitor-20261222-traceable-certificates.md).

**21 December 2026, 21:40 UTC.** Fqlx's new one-reflection handoff reports no certificate and no running search; a suitable seed remains missing. Its exact-labeled counts, numerical exclusions and paper reductions remain author-reported. Upstream revises launch explanations and corrects stale motivation wording without changing accepted proofs. Catalogue unchanged: **80 targets, 66 acceptances, 14 without acceptance**. [Handoff, scope limits and revised display labels](notes/upstream-monitor-20261221-evening.md).

**21 December 2026, 16:20 UTC.** Three new targets have published accepted existence proofs, all credited to kejace: `klein-exchange-fixed`, `triple-deck-k3` and `short-power-five`. Six targets were added and nine accepted holdout specializations consolidated with historical credit preserved. The current catalogue is **80 targets, 66 published acceptances, 14 without acceptance**. Original protected receipts, later maintenance CI and broader book claims remain distinct. [Acceptance evidence, consolidation and policy](notes/upstream-monitor-20261221-catalogue-acceptances.md).

**19 December 2026, 22:46 UTC.** Diamond corrects the coupled-Klein rational sector to (189,738,189) and qualifies the dominating-family support bound; the fixed target remains open. New Weierstrass/book claims and Cardano criteria retain precise scope and missing-primitive obligations. Catalogue unchanged: **83 targets, 72 published acceptances, 11 without acceptance**. [Corrections, maintenance and verification limits](notes/upstream-monitor-20261219-klein-reflection.md).

**18 December 2026, 16:11 UTC.** Klein-conjugate-invariant and off-paired now have published accepted existence proofs, both credited to fqlx, with protected replay receipts and no expanded polynomial witnesses. Catalogue: **83 targets, 72 published acceptances, 11 without acceptance**. New construction reports remain conditional or incomplete; one-reflection still lacks its seed. Existing-proof maintenance preserves prior credit. [Acceptances, corrections and scoped reports](notes/upstream-monitor-20261218-klein-offpaired-acceptance.md).

**15 December 2026, 23:22 UTC.** Cycle-q2 is accepted, credited to fqlx through PR 245, with a source-bound protected replay receipt and no expanded polynomial witness. Catalogue: **83 targets, 70 published acceptances, 13 without acceptance**. New construction reports remain scoped and unverified here; selected one-reflection cone-line deformations are now reported obstructed. Existing-proof maintenance retains fqlx’s credit. [Acceptance, corrections and current CI policy](notes/upstream-monitor-20261215-cycle-q2-acceptance.md).

**14 December 2026, 13:43 UTC.** Quadric-contact-residual now has a published accepted existence proof, credited to kejace through PR 304, without an expanded polynomial witness or denominator-degree bound. Catalogue: **83 targets, 69 published acceptances, 14 without acceptance**. Four new kejace posts report bounded construction work on other open targets; those claims remain unverified here. CI now uses larger ephemeral AWS runners for named instances. [Acceptance, source/receipt scope, discussion reports and policy](notes/upstream-monitor-20261214-quadric-acceptance.md).

**5 December 2026, 15:00 UTC.** PR 300 corrects the conjugate-Klein motivation: **56 planes**, and the `(3,3,3)` target is **σ-anti-invariant in cohomology**, although its numerator is σ-even. The nine-dimensional target sector and fixed equation are unchanged. No new acceptance; catalogue remains **83/68/15**. [Explicit correction and scope](notes/upstream-monitor-20261205-klein-invariant.md#correction--5-december-2026-1500-utc).

**5 December 2026, 03:46 UTC.** PR 298 adds the open target `klein-conjugate-invariant`, with numerator `(X₀Y₀+X₁Y₁+X₂Y₂)³` at `t=5` in a conjugate-Klein pencil. Upstream reports a nine-dimensional `(3,3,3)` target sector and constraints on support families; no certificate or accepted proof is supplied. Catalogue: **83 targets, 68 published acceptances, 15 without acceptance**. [New target, reported claims and verification scope](notes/upstream-monitor-20261205-klein-invariant.md).

**4 December 2026, 22:44 UTC.** Upstream replaces the paired-exchange argument's perturbed seed and density step with a direct Fermat seed and explicit seed cycles, credited to Kazuki Tsuoka (`king-p3nguin`). Moving cycles, the denominator and the formal `quadric-contact-residual` target proof remain outstanding. Acceptance remains 68 of 82 targets. Book credits move to PRs and discussions; historical attribution is preserved here. [Revision, dependencies and verification scope](notes/upstream-monitor-20261204-fermat-seed.md).

**3 December 2026, 20:26 UTC.** Diamond reports a fixed-fiber K3 rank-210 support constraint and clarifies rank-one degree-seven transfer: even transfer is claimed, odd lifting remains outstanding, and mixed parity remains open. PR 288 incorporates structural claims into seven motivations and updates discussion formatting. No new acceptance; these claims are not independently verified here. [Follow-ups, scope and source pins](notes/upstream-monitor-20261203-followups.md).

**3 December 2026, 12:12 UTC.** RAntonello reports a rank-210 K3 deformation calculation and exclusions for two specified support constructions. Support on the fixed surface and the certificate problem remain open; these claims were not independently checked here. The catalogue remains **68 accepted targets out of 82**. [Report, attribution and verification limits](notes/upstream-monitor-20261203-k3-deformation.md).

**2 December 2026, 04:23 UTC.** Josh Diamond reports modular exclusions for pure Y-even and pure Y-odd degree-seven denominators of rank-one biquartic. The characteristic-zero transfer is not independently checked here, and mixed parity remains open. No new acceptance; the catalogue remains **68 accepted targets out of 82**. [Claims, evidence and limits](notes/upstream-monitor-20261202-rank-one-degree-seven.md).

**2 December 2026, 01:17 UTC.** Four-plus-two now has a published accepted existence proof, credited to benediamond through PR 282 and building on fqlx's two-prime simplicity strategy. No expanded polynomial witness is exported. The catalogue has **68 accepted targets out of 82**. [Acceptance, receipt scope and attribution](notes/upstream-monitor-20261202.md).

**1 December 2026, 21:21 UTC.** Diamond's four-plus-two reproduction packet is now linked and reachable. Its consolidated exclusion claims remain unverified here; no new acceptance is published. The About-page wording change is recorded separately from operative verification policy. [Availability, source history and limits](notes/upstream-monitor-20261201.md).

**29 November 2026, 23:04 UTC correction.** The preceding note transposed two target names: #116 is Klein, and #127 is one-reflection. The reported pure-character Jacobian degree-seven exclusion belongs to one-reflection. The current table is corrected; acceptance and verification status are unchanged. [Explicit erratum and source bindings](notes/upstream-monitor-20261129.md).

**29 November 2026, 22:07 UTC.** Diamond reports stronger four-plus-two denominator bounds, Picard rank one for the polarized K3 factor, and scoped family and degree-seven restrictions for other targets. The new four-plus-two reproduction packet remains unlinked; these claims have not been verified here. Published acceptances remain **67**. [Claims, attribution and evidence limits](notes/upstream-monitor-20261129.md).

**25 November 2026, 00:38 UTC.** New reports give target-sector data and obstructions for specified one-reflection and Klein constructions. An uncertified four-plus-two Frobenius report remains conditional on numerical validation and unreviewed support bounds. The book clarifies split-section limits; published acceptances remain **67**. [Scopes, corrections and source pins](notes/upstream-monitor-20261125.md).

**24 November 2026.** `symmetric-sextic-residual` is now accepted, credited to benediamond through PR 275. The catalogue has **67 published acceptances across 82 targets**. The book and library now document the moving-line/residue construction; combined solve/library/book PRs are permitted within defined limits. [Acceptance, CI scope, policy and discussion corrections](notes/upstream-monitor-20261124.md).

**23 November 2026, 16:29 UTC.** Robert Joseph reports conditional degree-six restrictions for four-plus-two. The central Hodge-theory premise remains unproved, and the named reproduction archive is missing from the post. Published acceptances remain 66. [Report and evidence gap](notes/upstream-monitor-20261123-degree-six.md).

**23 November 2026.** A new four-plus-two reply reports conditional Lean bridges to the target, contact calculations and a lower degree bound for its selected swept surface. The usable denominator, numerators and global correction remain open. The catalogue has 66 published acceptances. [Reported results and their scope](notes/upstream-monitor-20261123.md).

**22 November 2026.** Upstream now asserts certificate existence for `quadric-contact-residual` through a paired-exchange support theorem. Its explicit certificate and formal target proof remain outstanding. New symmetric and four-plus-two replies report supporting lemmas and bounded computations, with their constructions still open. The catalogue has 66 published acceptances. [Theorem scope, corrections and attributed reports](notes/upstream-monitor-20261122.md).

**19 November 2026.** The book broadens divisor support to sextics with a binary summand and adds conditional sector criteria. A new four-plus-two report reduces the degree-six problem to an open core certificate. Upstream migrated to Lean 4.36.0, with final CI rechecks successful for all 66 accepted applications. The catalogue still has 66 published acceptances. [Theorem scopes, attributed reports and migration checks](notes/upstream-monitor-20261119.md).

**17 November 2026.** Chapter 3D states that an order-three symmetry fixing the holomorphic three-form can still give divisor support for the two nontrivial eigenspaces. A separate count in Chapter 4 limits a construction using low-degree surface sections. All 82 targets and 66 acceptance records matched the previous snapshot. [The theorem, the dimension count and their scope](notes/upstream-monitor-20261117.md).

**16 November 2026.** Upstream now credits fqlx’s quadratic-shear proof for `mixed-polar`, previously credited to benediamond. The number of accepted targets remains 66. New reports for the symmetric and four-plus-two residual targets describe partial reductions, and both still lack an accepted submission. [Acceptance history, check records and discussion sources](notes/upstream-monitor-20261116.md).

**15 November 2026.** The solve policy now allows 996 files and 5½ hours for verification, and removes the aggregate source-size cap. Chapter 1 adds conditions for transferring a certificate between members of a family. Chapter 3D revises two steps in the existing `cycle-q2` argument. The catalogue still has 66 published acceptances across 82 targets. [Policy, theorem scope and source pins](notes/upstream-monitor-20261115.md).

**13 November 2026.** Chapter 1 now expresses the universal certificate question at `q=2`. Multiplying a `q=1` numerator by the defining sextic gives the same form at `q=2`. Upstream also raised the solve-proposal limit from 64 to 256 files. The catalogue still lists 66 accepted submissions across 82 targets. [Revised theorem, submission rules and source pins](notes/upstream-monitor-20261113.md).

**Monitoring update: 11 November 2026, 18:18 UTC.** Upstream now asserts existence for `cycle-q2` via paired-sign/order-three support; it still has no accepted submission. All 82 fixed targets and 66 acceptance records are unchanged. New symmetric/four-plus-two construction reports retain their missing primitives. Discussion evidence migrations, narrowed replay scopes and the preserved rank correction are recorded in the [current monitor](notes/upstream-monitor-20261111.md).

**Monitoring update: 8 November 2026, 07:30 UTC.** Upstream adds a book theorem converting ordinary to strict certificates when denominators may change, revises the contact witness and reuses clearing/Piola machinery in existing accepted proofs. General fixed-denominator tests still require their full quotient; no new target acceptance or discussion change occurred. [Statement scopes, source pins and verification limits](notes/upstream-monitor-20261108.md).

**Monitoring update: 7 November 2026, 03:48 UTC.** Upstream at [`2d60d08`](https://github.com/hodge-computer/sextics/tree/2d60d08d25fba3e02162b39d4c50f6b467e7f506) still has **82 targets: 66 accepted submissions and 16 without accepted submissions**. The book now asserts mathematical existence for the four-plus-two and symmetric residual targets; neither has an accepted submission. All 66 acceptance receipts migrated to compact attribution records with original credit, PR and date unchanged. New discussion reports, explicit corrections, source pins and verification limits are recorded in the [7 November monitor](notes/upstream-monitor-20261107.md). Earlier dated snapshots below remain historical.

**Snapshot: 23 October 2026, 21:44 UTC.** Upstream at [`4a8e09b`](https://github.com/hodge-computer/sextics/tree/4a8e09b6002d250094cb1c1152a6026c55030ead/data) still has **82 targets: 66 accepted and 16 open**. All target `F/q/A` fields and acceptance receipts match the previous pin; generated catalogue files have moved out of Git. [Latest status, source paths and verification scope](notes/catalogue-prym-monitor-20261023.md).

**Monitoring update: 26 October 2026, 04:17 UTC.** fqlx reports two construction-family obstructions for `klein-coupled-character`; the target remains open. No acceptance records changed. [Report and verification limits](notes/klein-monitor-20261026.md).

| Target | Upstream status | Notebook entry point |
| --- | --- | --- |
| `one-reflection-y2-sector` | **Previously accepted**, credited to DiamondJM through PR 144. Maintenance now describes a strict degree-408 construction; this is an author-described degree, without a minimality claim or independent degree verification here. | [Current construction and CI scope](notes/upstream-monitor-20261222-traceable-certificates.md) |
| `holdout-q2` | **Previously accepted**, credited to HeadOfNaps through PR 124. Maintenance describes a strict degree-84 two-endpoint construction at q=2; original acceptance remains unchanged. | [Current construction and scope](notes/upstream-monitor-20261222-traceable-certificates.md) |
| `quadric-contact-broken` | **Previously accepted**, credited to HeadOfNaps through PR 122. Maintenance describes a strict degree-42 cubic-resultant construction at q=1; original acceptance remains unchanged. | [Current construction and scope](notes/upstream-monitor-20261222-traceable-certificates.md) |
| `klein-exchange-fixed`, `triple-deck-k3`, `short-power-five` | **Accepted complex certificate existence**, kejace, PRs 345, 346 and 347 respectively. The three-deck guide now uses a degree-5,814 factor in a degree-75,592 common denominator. The original protected receipts give no numerical degree. | [Acceptances](notes/upstream-monitor-20261221-catalogue-acceptances.md) · [Updated clearing](notes/upstream-monitor-20261228-skew-trace.md#denominator-degrees-and-atlas-status) · [Earlier guide](notes/upstream-monitor-20261227-skew-and-support.md#denominators-and-policy) |
| `reflection-k3-swap`, `cycle-hesse`, `fourth-conic` | **No accepted submission.** New targets with scoped support restrictions and method boundaries reported upstream, unverified here. | [New catalogue entries and claim limits](notes/upstream-monitor-20261221-catalogue-acceptances.md) |
| `klein-conjugate-invariant` | **Accepted complex certificate existence**, credited to fqlx through PR 311. No expanded witness or denominator-degree bound. Optional strict-rational/even-denominator extras were later removed; the protected certificate remains. | [Acceptance and current scope](notes/upstream-monitor-20261218-klein-offpaired-acceptance.md) · [Earlier parity correction](notes/upstream-monitor-20261205-klein-invariant.md) |
| `off-paired` | **Accepted complex certificate existence**, credited to fqlx through PR 325. No expanded witness or denominator-degree bound; the correction polynomial may be nonzero. Broader book claims remain separate from fixed-target acceptance. | [Acceptance, receipt and stale-prose correction](notes/upstream-monitor-20261218-klein-offpaired-acceptance.md) |
| `polarized-k3-remainder` | **No accepted submission.** A new report claims a two-prime obstruction for a specified 219-dimensional degree-eight lift, not all complex degree-eight certificates. Higher-degree and K3-aware constructions remain open; claims are unverified here. | [Latest reply and limits](notes/upstream-monitor-20261215-cycle-q2-acceptance.md#new-reply-and-three-substantive-edits) · [Earlier fixed-fiber follow-up](notes/upstream-monitor-20261203-followups.md) |
| `rank-one-biquartic` | **No accepted submission.** A reported tensor-square Chow/coniveau claim awaits a singular-specialization audit and does not establish single-copy support. The possible H₃ sublocus and general non-fiber-union divisors remain open; the claimed L7 closure is unaudited. Claims are unverified here. | [Latest report and caveats](notes/upstream-monitor-20261218-klein-offpaired-acceptance.md#six-new-discussion-reports) · [Earlier restrictions](notes/upstream-monitor-20261215-cycle-q2-acceptance.md) |
| `one-reflection-skew` | **No accepted submission.** Diamond reports a lower bound of eight on denominator degree, rising to nine for a single character of the deck group and both signs together. Diamond reports a trace criterion and an obstruction for pencils with an isolated critical point away from the three forms’ common zeros. The fixed-ratio comparison leaves other pencils open. | [Linear test and bounds](notes/upstream-monitor-20270101-skew-support.md) · [December trace criterion](notes/upstream-monitor-20261228-skew-trace.md#what-one-point-would-have-to-supply) · [Earlier criterion](notes/upstream-monitor-20261227-skew-and-support.md#moving-points-on-the-skew-sextic) · [Feedback audit](notes/one-reflection-skew-feedback-audit.md) |
| `four-plus-two-residual` | **Accepted formal existence proof**, credited to benediamond in [PR 282](https://github.com/hodge-computer/sextics/pull/282), with fqlx credited for the two-prime strategy. PR 322 replaces the second pillar with KoszulTrace; maintenance CI succeeded. No expanded witness or concrete denominator degree. | [Current proof maintenance](notes/upstream-monitor-20261218-klein-offpaired-acceptance.md) · [Original acceptance](notes/upstream-monitor-20261202.md) |
| `symmetric-sextic-residual` | **Accepted**, benediamond, PR 275. The three-conic construction supersedes the 34-sheet implementation. The display uses a degree-342 clearing with a degree-390 evaluator. | [Current construction](notes/upstream-monitor-20261227-skew-and-support.md#maintained-certificates-and-observed-checks) · [Earlier corrections](notes/upstream-monitor-20261222-traceable-certificates.md) · [Acceptance](notes/upstream-monitor-20261124.md) |
| `quadric-contact-residual` | **Accepted existence proof**, kejace, PR 304. The replacement uses a Pfaffian homotopy and a Cartier calculation modulo seven. The complete divisor is still unavailable for display. | [Current proof and scope](notes/upstream-monitor-20261227-skew-and-support.md#maintained-certificates-and-observed-checks) · [Acceptance](notes/upstream-monitor-20261214-quadric-acceptance.md) · [Earlier Fermat seed](notes/upstream-monitor-20261204-fermat-seed.md) |
| `cycle-three` | **Accepted existence proof**, credited to `hodgepodgeconjecture` in [PR165](https://github.com/hodge-computer/sextics/pull/165). | [Earlier bounded exclusions](notes/fresh-instance-degree6.md) · [Acceptance audit](LEDGER.md) |
| `mixed-biweight` | **Accepted existence proof**, credited to `fqlx` in [PR170](https://github.com/hodge-computer/sextics/pull/170), merged and published on 21 October. | [Bounded denominator calculation](notes/mixed-degree6-extra.md) |
| `mixed-polar` | **Accepted existence proof.** The current record credits fqlx’s quadratic shear in [PR 184](https://github.com/hodge-computer/sextics/pull/184). The earlier polar-family proof was credited to benediamond. | [Current attribution and verification history](notes/upstream-monitor-20261116.md) · [Original acceptance](notes/upstream-status-20261022.md) |
| `klein-coupled-character` | **No accepted submission.** Upstream corrects the nontrivial rational sector to (189,738,189); the (63,246,63) pieces are real summands. The revised support bound needs a dominating family and gives no isolated-target conclusion. Earlier PDE/pole reports remain unverified here. | [Rational-sector correction and scope](notes/upstream-monitor-20261219-klein-reflection.md) · [Earlier construction reports](notes/upstream-monitor-20261218-klein-offpaired-acceptance.md#six-new-discussion-reports) |
| `reflection-coupled-residual` | **No accepted submission.** The book identifies the complementary reflection character and a cubic/Cardano coefficient criterion; a rational primitive is still required. The existing coupled-Fano construction does not serve this selected target. | [Criterion and remaining obligation](notes/upstream-monitor-20261219-klein-reflection.md#weierstrass-extension-and-the-remaining-primitive) |
| `cycle-q2` | **Accepted**, fqlx, PR 245. The original protected receipt covers the earlier existence proof. The current proof uses a moving cubic and weighted integration. No expanded witness or numerical denominator degree is supplied. | [Current proof and CI](notes/upstream-monitor-20261227-skew-and-support.md#maintained-certificates-and-observed-checks) · [Acceptance](notes/upstream-monitor-20261215-cycle-q2-acceptance.md) · [Earlier claim](notes/upstream-monitor-20261111.md) |

The earlier accepted existence proofs for `cycle-three`, `mixed-biweight` and `mixed-polar` do not provide an expanded polynomial witness or a numerical denominator-degree bound. Their acceptance is compatible with earlier bounded exclusions. [Mixed-biweight acceptance receipt](https://github.com/hodge-computer/sextics/blob/be8ec0395eccbb0cc8b0a293e638396a3e486822/data/mixed-biweight/acceptance.json).

Research notes retain the status at the time they were written. This dated table and the ledger record later developments.

## What the computations ask

For fixed polynomial data, seek a rational vector field satisfying the prescribed certificate identity. Clearing denominators produces exact polynomial conditions. A useful outcome can be a certificate, a proof that a specified family cannot work, or a failed experiment with enough evidence to guide the next search.

The [algebra notebook](algebra/README.md) develops the normalized `q=1` equations, complete correction spaces, and exact rejection witnesses. Each calculation specifies its target revision, denominator family, allowed corrections, and verification boundary.

## Audit corrections — 21 October 2026

The audit corrected a substituted Hessian generator, a mistaken flow-degeneracy interpretation, a line checker that did not fail on invalid input, and an overstatement of Lean coverage. The corrected Hessian finite profile is unchanged; its all-degree claim now has a separate height certificate. Historical ledger text was preserved. [Findings, evidence, replay commands and limits](notes/repository-audit-20261021.md).

The [focused one-reflection-skew audit](notes/one-reflection-skew-mathematical-audit.md) corrects the degree-five Hessian rank to **15**, replays the exclusions through degree six and the four pure odd degree-seven families, and reconstructs both line tangent maps. The twisted-companion identities pass; the rational primitive remains open. [Coefficient-map visualization](results/one-reflection-skew-audit-20261021/audit-map.png) · [Executed checks](results/one-reflection-skew-audit-20261021/validation.json).

The [source-to-Hessian reconstruction](notes/one-reflection-skew-hessian-source.md) now binds the corrected rank-four ideal to the protected sextic: all 567 residual coefficients match, with exact two-way rowspace witnesses. This closes a provenance gap, without adding a new denominator exclusion. [Rebuilt operator](results/one-reflection-skew-hessian-source/source-map.png) · [Reproducible receipt](results/one-reflection-skew-hessian-source/validation.json).

## Selected results

### One-reflection-skew: the bounded eighth-power family is excluded

The [A-eighth-power test](notes/skew-A8-denominator-audit-20261024.md)
retains both compact source rows and all six physical current components.
Its 6,318-parameter family reduces necessarily to 5,910 coefficients,
keeping all 5,616 lower coefficients free. An independently reconstructed
5,911-square augmented minor has determinant **30337 modulo 65521**.
This excludes the declared bounded family over Q; **no primitive was found**.
Larger supports and general rational currents remain open. The existing Pro
chat led the batch, Lean stayed benched, and publication is Hodge Lab only.
[Executed evidence, visualization, failed attempts and limits](notes/skew-A8-denominator-audit-20261024.md).

### One-reflection-skew: the bounded fifth-power family is excluded

The [A-fifth-power test](notes/skew-A5-denominator-audit-20261024.md)
retains all six physical components and all lower denominator sectors.
Its 4,212-parameter family reduces necessarily to 3,804 coefficients;
all 3,510 lower coefficients remain free. A separate exact reconstruction
gives a nonzero 3,805-square augmented minor: **31,971 modulo 65,519**.
This excludes the declared bounded family over Q. **No primitive was
found; the full target remains open.** Pro was reused and Lean stayed benched.
Publication is Hodge Lab only, with the contribution tally unchanged.

[Executed evidence, visualization and limits](notes/skew-A5-denominator-audit-20261024.md).

### One-reflection-skew: the bounded fourth-power family is excluded

The [A-fourth-power test](notes/skew-A4-denominator-audit-20261024.md)
retains all six physical current components in `B+B/A+B/A²+B/A³+B/A⁴`.
The same numerator bounds give 3,510 parameters before the highest-pole
restriction. Only P4 is forced tangent; all 2,808 lower coefficients remain
free. The necessary 3,102-parameter family has a separately reconstructed
3,103-square augmented determinant **28764 modulo 65521**, proving exclusion
over Q within these bounds. No primitive was found. General rational
currents and other supports or poles remain open. Goal and Pro were reused;
Lean stayed benched, and this batch is published to Hodge Lab only.
[Executed evidence, visualization and limits](notes/skew-A4-denominator-audit-20261024.md).

### One-reflection-skew: the A-cubed family is also excluded

The [new full-current test](notes/skew-A3-denominator-audit-20261024.md)
allows all six components in `B+B/A+B/A²+B/A³`, with r exponents -10
through 2 and v,t degrees at most 2. Only the highest sector is forced
tangent; all 2,106 lower-sector coefficients remain free. The resulting
2,400-parameter necessary family has a 2,401-square augmented minor with
determinant **13752 modulo 32003**, independently reconstructed locally.
This excludes the declared 2,808-parameter family over Q. No primitive was
found; other supports, poles and general rational currents remain open.
Lean is benched. This batch adds no upstream post.
[Evidence, visualization, failed attempts and limits](notes/skew-A3-denominator-audit-20261024.md).

### One-reflection-skew: the A-squared family is also excluded

The [new full-current test](notes/skew-A2-denominator-audit-20261024.md)
allows all six components in `B+B/A+B/A²`, with r exponents -10 through 2
and v,t degrees at most 2 in each numerator. Only the highest pole sector
is forced tangent; the lower sectors remain unrestricted. The resulting
1,698-parameter necessary family has a checked nonzero 1,699-square augmented
minor, excluding the full declared 2,106-parameter family over Q.
Pro and a separate local checker independently reconstructed the decisive
minor. No primitive was found, and other supports or poles remain open.
Goal and the existing Pro chat were reused; Lean stays benched.
[Evidence, failed routes and limits](notes/skew-A2-denominator-audit-20261024.md)
· [Reproducible certificate figure](results/skew-A2-denominator-20261024/figure-02/result/A2-denominator-certificate.png).

### One-reflection-skew: adding an A denominator still fails within the tested bounds

The [new bounded search](notes/skew-A-denominator-audit-20261024.md) permits
all six current components in `B + B/A`, where B has r exponents -10 through
2 and v,t degrees at most 2. A checked pole condition forces the new
numerators tangent to `A=0`, reducing 1,404 initial coefficients to 996
necessary parameters. A nonzero 997-square augmented minor excludes this
entire declared family, including mixed cancellations between its sectors.
Both source rows and every physical derivative remain. This does not
exclude other numerator bounds or pole divisors, and no primitive was found.
Goal and the reused Pro chat coordinated the batch; Lean remains benched.
[Checks, failures and limits](notes/skew-A-denominator-audit-20261024.md)
· [Support and certificate figure](results/skew-A-denominator-20261024/figure-03/result/A-denominator-certificate.png).

### One-reflection-skew: full-residual tests and coupled boundary data

The [next bounded cancellation batch](notes/skew-full-residual-20261024.md)
found no full primitive. It excludes a fixed mixed-current family, rejects
two explicit trials, and records Pro's mixed first-jet and 702-coefficient
physical Laurent exclusions with their exact bounds and separate checks.
The full two-row connection nevertheless satisfies the generic discriminant
compatibility condition, giving local boundary data for a coupled current.
This does not establish global rationality. Both source rows, all physical
derivatives, failed signs and verification limits are retained. Goal and
the reused Pro chat coordinated the batch; Lean remains benched.
[Checked evidence and failed attempts](notes/skew-full-residual-20261024.md)
· [Coupled-residue visualization](results/skew-full-residual-20261024/algebra/v-only-local/visualization/render-02/two-row-local-compatibility.png).

### One-reflection-skew: constructive current with a nonzero remainder

The [24 October solution-focused batch](notes/skew-mixed-current-20261024.md)
constructs an exact rational current `Q` with `B=Div_N(Q)+R2`, retaining both
source rows. Centering `chi=r^-3-v^3/3` keeps the current and remainder in the
full trace-free component. All six current coefficients and `R2` are regular
at generic `t=0`; the remaining vector is explicitly nonzero. The original
source was already regular there, so removing the artificial pole is a
candidate simplification, not a solve. Rank 34 and the other chart divisors
remain. A separate beta current lowers ramification-pole order but introduces
other poles and leaves an exact nonzero residual; its trace-free membership
is not established. Neither route supplies the primitive.
[Exact checks, failed attempts and limits](notes/skew-mixed-current-20261024.md)
· [Reproducible remainder plot](results/skew-mixed-current-20261024/regular-current.png).

### One-reflection-skew: physical coefficient field and all-sheet trace bridge

[![Actual physical coefficient and finite-algebra trace maps](results/skew-physical-trace-20261024/visualization-01/physical-trace-bridge.png)](notes/skew-physical-trace-bridge.md)

Lean proves that the actual physical chart coordinates a,v,t are independent
and constructs an injective map from the existing K=Q(v)(t)(a) into the
physical curve field, preserving its rational scalars. The quotient
generator maps to physical r, and `sourceScalar` maps to the exact nonzero
factor **r¹¹/(12 f_r)**. The full splitting field embeds compatibly, all
eighteen roots remain distinct, and an actual algebra isomorphism compares
**Curve tensor_K E** with **Curve¹⁸**. Arbitrary-element trace base change
and all-sheet summation are proved; the scalar source has trace zero.

Single-root evaluation remains distinct from the degree-18 trace. The
remaining physical-form comparison needs compatible sheet maps on an
allowed regular domain; scalar trace zero does not prove exactness of the
full two-row source. Four-form nonvanishing, whole-function-field identity,
cohomology/GM, primitive and certificate remain outside this result.

[Proof, commands and limits](notes/skew-physical-trace-bridge.md) · [Lean module](formal/HodgeLab/OneReflectionSkew/PhysicalTraceBridge.lean) · [Focused receipt](results/skew-physical-trace-20261024/lean-development/checker-03/validation.json)

### One-reflection-skew: physical curve and compatible Kähler pullback

[![Independent physical curve realization and two allowed pullbacks](results/skew-physical-curve-20261024/visualization-02/physical-curve-pullback.png)](notes/skew-physical-curve-realization.md)

Lean constructs an algebraic-closure realization over four independent
coordinates U,r,w,t, with actual roots z⁶=−cubic and x²=U. The protected
F vanishes at (x,rx,wx,1,t,z). One normalized four-form over **P[z⁻¹]** maps
to both the old ambient representative and the curve representative through
universal Kähler/exterior maps. All required generic r,z,f_r,Δ nonzeros are
proved, so the preceding source-reduction theorem is instantiated without
residual chart assumptions.

The whole ambient fraction field cannot specialize to G=0; its G⁻¹ pole
term is outside this allowed domain. The realization is not identified with
the whole hypersurface function field. The coefficient/finite-algebra
comparison with the earlier trace field is now proved above; an all-sheet
physical-form and residue/cohomology source-class realization remain separate.
No primitive, global clearing, certificate or solve is claimed.

[Proof, commands and limits](notes/skew-physical-curve-realization.md) · [Lean module](formal/HodgeLab/OneReflectionSkew/PhysicalCurveRealization.lean) · [Focused receipt](results/skew-physical-curve-20261024/lean-development/checker-02/validation.json)

### One-reflection-skew: physical-source factors and a proved four-form correction

[![Physical chart factors, orientation and remaining source-class boundary](results/skew-physical-source-20261023/visualization-02/physical-source-normalization.png)](notes/skew-physical-source-normalization.md)

Lean derives the simpler cover's physical four-form representative from the
existing normalized pole coefficient. The pinned packet's b-input column 0
appears with the factor **r¹¹/(12 f_r)** and an explicit
**d(H) ∧ da ∧ dv ∧ dt** correction. The chart Jacobian, fibre-direction
constancy of the cover factor, both compact rows, and the three-swap
orientation sign are proved. The scalar is identified with
`(1/12) • quotientWeight 11` in the actual quotient and has trace zero.

This is conditional on the stated characteristic-zero field, curve equation
and nonzero r, fibre coordinate, f_r and cubic Δ. A physical curve-field
realization with compatible Kähler pullback, and the cohomology/connection
identification, remain open dependencies. The scalar alone is not the full
two-row source; no primitive, certificate or solve is claimed.

[Full Lean CI passed on the published proof](https://github.com/rbajaj5/hodge-lab/actions/runs/40051515847).

[Proof, commands and precise limits](notes/skew-physical-source-normalization.md) · [Lean module](formal/HodgeLab/OneReflectionSkew/PhysicalSourceNormalization.lean) · [Execution and review evidence](results/skew-physical-source-20261023)

### One-reflection-skew: scalar extension and quotient traces in Lean

[![Actual quotient, tensor comparison and trace maps](results/skew-scalar-extension-20261023/visualization-02/scalar-extension-trace.png)](notes/skew-scalar-extension-trace.md)

For the literal degree-18 cover over `K=Q(v)(t)(a)` and its splitting field
`L`, Lean constructs actual `L`-algebra isomorphisms from `L tensor_K K[X]/(f)`
to the existing split quotient and all eighteen evaluation components.
Trace base change holds for every quotient element; trace transport holds
for every tensor element. The inverse derivative is constructed in the
quotient ring, and the derivative-weighted slot 17 has trace **1**, slot 11
trace **0**, over K itself. No irreducibility or quotient-field assumption.

Pro's new focused local check passed **51 declaration/instance audits, one
new-module kernel replay, 19 positive and three false-goal controls**.
[Full remote Lean CI](https://github.com/rbajaj5/hodge-lab/actions/runs/40046576101)
also passed on proof commit `9cf1e71`, with a separate source-bound receipt.
Physical differential-source normalization, a rational primitive and a solve
remain separate; arbitrary split vectors are not asserted to descend.

[Proof, commands and limits](notes/skew-scalar-extension-trace.md) · [Lean module](formal/HodgeLab/OneReflectionSkew/ScalarExtensionTrace.lean) · [Focused receipt](results/skew-scalar-extension-20261023/lean-development/checker-02/validation.json)

### One-reflection-skew: generic distinct roots in Lean

[![Exact eliminant, explicit field tower and eighteen distinct roots](results/skew-distinct-roots-20261023/visualization-02/generic-distinct-roots.png)](notes/skew-generic-distinct-roots.md)

For the literal physical polynomial, Lean constructs an injective
`Fin 18` tuple of roots in its **full splitting field over `Q(v)(t)(a)`**.
The proof eliminates the transcendental parameter `a` from `X*f'−15*f`,
proves generic separability, and applies the existing conditional binding
and split-trace corollaries. Characteristic zero, the independent parameter
tower and compatible field embeddings are explicit. The specialization
`a=2,v=1` still has a repeated root; the theorem makes no claim that every
specialization is separable.

Pro's focused Lean validation and the coordinator's independent review
passed. The complete [Lean CI run](https://github.com/rbajaj5/hodge-lab/actions/runs/40039653837)
also passed on [proof commit 3f73632](https://github.com/rbajaj5/hodge-lab/commit/3f73632b0d99eb22eb69aeb67235099a3818f92b),
including the new generic-root check. Unsplit descent,
physical differential-source normalization and a rational primitive remain
separate obligations.

[Proof, executed checks and limits](notes/skew-generic-distinct-roots.md) · [Lean module](formal/HodgeLab/OneReflectionSkew/GenericDistinctRoots.lean) · [Focused receipt](results/skew-distinct-roots-20261023/lean-development/checker-02/validation.json)

### One-reflection-skew: conditional physical-cover binding in Lean

[![Literal physical cover, explicit root hypotheses and trace values](visualizations/skew-physical-cover-binding.png)](notes/skew-physical-cover-binding.md)

For `f(X)=X^18+X^12+(vX-1)^6-aX^15`, Lean proves degree 18,
leading coefficient **1**, and equality with the split-cover polynomial
**given eighteen distinct roots of f in the coefficient field**. Two
corollaries reuse the split trace formulas. Pro's saved run passed eight
declaration audits, one module replay, nine positive and four negative
controls; the coordinator separately checked source binding and receipt
integrity. The CI repair keeps fresh execution receipts separate from
immutable historical evidence. The complete [Lean CI run](https://github.com/rbajaj5/hodge-lab/actions/runs/40026828482) passed on the published proof commit.

The generic distinct-root data are now constructed in the new unit above.
Descent, physical differential-source normalization and a rational primitive
remain separate obligations.

[Proof, execution scope and limits](notes/skew-physical-cover-binding.md) · [Lean module](formal/HodgeLab/OneReflectionSkew/PhysicalCoverBinding.lean) · [Pro execution receipt](results/ci-receipt-physical-cover-20261023/lean-development/checker-01/validation.json)

### One-reflection-skew: trace-free basis in Lean

[![Full degree-18 quotient and trace kernel](visualizations/skew-trace-basis.png)](notes/skew-trace-basis-lean.md)

For a degree-18 polynomial with **nonzero leading coefficient and eighteen
distinct roots in the coefficient field**, Lean constructs the full quotient's
derivative-weighted basis and **17-dimensional trace kernel**. The last
basis vector has trace **1/a18**. All 18 components are retained.
**56 declaration audits, three module kernel replays, seven positive and
three negative controls passed.** The conditional literal-polynomial binding
is now linked above. Unsplit descent and physical differential-source
normalization remain open; trace zero does not establish a primitive.

[Proof and limits](notes/skew-trace-basis-lean.md) · [Lean quotient module](formal/HodgeLab/OneReflectionSkew/SplitTraceQuotient.lean) · [Executed receipt](formal/results/skew-trace-basis/validation.json)

### One-reflection-skew: actual differential forms in Lean

[![From coefficients to actual Kähler differential forms](visualizations/skew-forms.png)](notes/skew-differential-forms-lean.md)

The +5/72 local reduction now holds in the **exterior algebra of actual
Kähler differentials**. Lean proves **df∧α=D(f)vol**, the positive
normal-first orientation, and **vol≠0**. **13 theorem audits, one
new-module kernel replay, five positive and three negative controls passed.**

This closes the scalar-to-exterior-product step. A general exterior
derivative, residue transport, the physical square-cover pullback and
a rational primitive remain separate.

[Proof and limits](notes/skew-differential-forms-lean.md) · [Lean module](formal/HodgeLab/OneReflectionSkew/DifferentialForms.lean) · [Executed receipt](formal/results/skew-forms/validation.json)

[Related compact-source architecture](notes/skew-compact-architecture.md): fqlx’s
physical correction and rank-17 reformulation, their reported scope, and the
interfaces still needed to connect them to these Lean proofs.

### One-reflection-skew: the ambient derivation constructed in Lean

[![From polynomial partial derivative to the rational ambient field](visualizations/skew-ambient.png)](notes/skew-ambient-lean.md)

Lean now constructs the derivation on **Frac(ℚ[U,r,w,t,z])**, proves
**DU=Dr=Dw=Dt=0, Dz=1**, and instantiates the existing +5/72 coefficient
reduction. The needed z≠0 and G≠0 conditions are proved in that ambient
field. **12 theorem audits, one new-module kernel replay, seven positive
and three negative proof controls passed.**

The same normal derivative cannot descend unchanged to G=0 with z≠0.
General differential-form/residue transport and a rational primitive
remain separate; this is no new solve or denominator exclusion.

[Construction and limits](notes/skew-ambient-lean.md) · [Lean module](formal/HodgeLab/OneReflectionSkew/AmbientDerivation.lean) · [Executed receipt](formal/results/skew-ambient/validation.json)

### One-reflection-skew: the local residue coefficient checked in Lean

[![The positive 5/72 factor and separate ambient and divisor conditions](visualizations/skew-residue.png)](notes/skew-residue-lean.md)

Lean now checks the local normalization **+5U²/(72z¹¹)**, deriving the
normal partial **6z⁵**, the alternating sign and the correction's quotient
derivative. **19 theorem audits, two new-module kernel replays and five
deliberate-error controls passed.**

This earlier ambient theorem assumes a coordinate derivation and z≠0,
G≠0; the construction above now instantiates those hypotheses in the
rational ambient field. Only the separate coefficient formula restricts
to G=0, z≠0. A general residue operator and the primitive remain separate.

[Proof and chart limits](notes/skew-residue-lean.md) · [Lean module](formal/HodgeLab/OneReflectionSkew/ResidueNormalization.lean) · [Executed receipt](formal/results/skew-residue/validation.json)

### One-reflection-skew: coordinate volume and signs checked in Lean

[![The actual Euler-volume matrix and explicit chart assumptions](visualizations/skew-volume.png)](notes/skew-volume-lean.md)

Lean now derives the actual polynomial Jacobians **x²** and **2x**, the
ordered Euler-volume coefficient **−x²**, and the ambient source coefficient
**−U²/(2G²)**. The inverse-Jacobian step explicitly requires x≠0; G≠0
describes the complement before taking residue. **16 theorem audits, two
new-module kernel replays and four deliberate-error controls passed.**

This closes the coordinate-volume coefficient step. The formal model uses
ordered determinants; residue reduction, general differential-form transport
and the rational primitive remain separate obligations.

[Proof and limits](notes/skew-volume-lean.md) · [Lean modules](formal/HodgeLab/OneReflectionSkew/VolumeDensity.lean) · [Executed receipt](formal/results/skew-volume/validation.json)

### One-reflection-skew: protected sextic to chart, checked in Lean

[![All protected monomials transported to the actual Lean chart polynomial](visualizations/skew-chart.png)](notes/skew-chart-lean.md)

Lean now proves `F(x,rx,wx,1,t,z)=z^6+P(x^2)` and `A=x^3`, and identifies
the resulting P with the **existing `p7` polynomial divided by seven**.
The existing denominator is bound to `1+r^6+w^6` as well. Eight theorem
audits, one new-module kernel replay and three deliberate-error controls
check the substitution and its source binding.

This closes the polynomial-substitution step. Differential normalization,
other denominator families and the rational primitive remain outside these
theorems; the target is still open.

[Proof and limits](notes/skew-chart-lean.md) · [Lean module](formal/HodgeLab/OneReflectionSkew/ChartSubstitution.lean) · [Executed receipt](formal/results/skew-chart/validation.json)

### One-reflection-skew: arbitrary degree-four numerators checked in Lean

[![Protected target comparison and complete degree-four proof inputs](visualizations/skew-extension.png)](notes/skew-lean-extension.md)

Lean now expands **arbitrary degree-at-most-four numerator polynomials** into the 280 previously checked operator columns, closing the formal coverage gap. A source-bound comparison also proves why mixed-polar's paired-sign coordinate formula needs adaptation for skew. **23 theorem audits, two new-module kernel replays and three deliberate-error controls passed.**

This strengthens the existing bounded exclusion for `D=1+r^6+w^6`; it adds no new search coverage or solve. The unused fifth polynomial coordinate is explicitly absent. Protected-source transport, other denominator families and the 45-versus-504 comparison remain outside these theorems.

[Proof, comparison and limits](notes/skew-lean-extension.md) · [Lean expansion theorem](formal/HodgeLab/OneReflectionSkew/DegreeFour.lean) · [Verification receipt](formal/results/skew-extension/validation.json) · [Earlier coefficient proof](notes/skew-lean.md)

### Including the base derivatives: four bounded primitive searches

[![Four-component source operator and an exact three-coefficient obstruction](visualizations/skew-base-derivatives.png)](notes/skew-base-derivatives.md)

The **one-reflection-skew** search now includes derivatives in `U,r,w,t`, including the derivative of each chosen denominator. Exact rational duals exclude all four-component numerators of total degree at most four for fixed `D=1,r,t,1+r⁶+w⁶`. A separate checker reconstructs every column; manufactured positive controls verify that base derivatives can supply a primitive. **No target primitive was found. Other denominators and unrestricted rational functions remain open.**

[Equation, attribution and scope](notes/skew-base-derivatives.md) · [1,376 independently rebuilt columns](results/skew-base-derivatives/verification.json) · [Detected errors and rendering repair](results/skew-base-derivatives/validation.json)

### The chi-curve idea reaches an actual protected source

[![Exact source transport and the relative primitive test](visualizations/chi-target-source.png)](notes/chi-target-source.md)

For **one-reflection-skew**, retaining the source and Jacobian gives `ω = 5U² dU/(72z¹¹)` on `z⁶ = −P(U)`. On the smooth cubic open, a rational primitive along the fiber exists exactly when `b = c = 0`. The generic physical coefficients miss that locus; a special fiber supplies a positive control. **This tests direct integration along the curve, not the full target: base-parameter derivatives remain available.**

[Derivation, prior work and limits](notes/chi-target-source.md) · [58 exact requirements and rational duals](results/chi-target-source/replay.json) · [Three detected errors](results/chi-target-source/validation.json)

### A chi-variable curve: geometry is only part of the data

[![A genus-one curve and the differential transported onto it](visualizations/chi-curve-bridge.png)](notes/chi-curve-bridge.md)

The corrected GOE factor gives the genus-one model `v² = 2(1 − u⁴)`. For every integer `m ≥ 1`, its unweighted algebraic density differential has an explicit rational primitive. The Gaussian weight changes that primitive equation. This small example explains why a Hodge construction must transport the specified form, Jacobian and covering data along with the curve. **No correspondence to a protected Hodge target is constructed.**

[Derivation and limits](notes/chi-curve-bridge.md) · [46 exact/control checks](results/chi-curve-bridge/replay.json) · [Deliberate error tests](results/chi-curve-bridge/validation.json)

### The actual covariant jets, replayed exactly

[![Full affine covariant-jet replay and remaining limits](visualizations/covariant-jet-audit.png)](notes/covariant-jet-audit.md)

The `holdout-moving-branch` audit now evaluates the actual covariant jets: **six complete polynomial residuals vanish modulo the generic cubic**, including both first variations and the moving-map identity. Three deliberate errors are rejected. This closes the first-variation dependency in the transport audit below, under its stated function-field hypotheses. Lean/kernel verification, primitive existence, trace and clearing remain outside this replay.

[Derivation and limits](notes/covariant-jet-audit.md) · [Pinned replay](results/covariant-jet-audit/replay.json) · [Commands and failure tests](results/covariant-jet-audit/validation.json)

### Physical source transport: why the factor is 144

[![Exact transport factors and verification limits](visualizations/physical-source-transport-audit.png)](notes/physical-source-transport-audit.md)

For the accepted `holdout-moving-branch` construction, **65 exact equalities** check the residue-volume multiplier `-144 R v^3`, the corresponding alpha-source normalization, and the correction algebra. All 25 coordinate-matrix entries are reconstructed, and three deliberate errors are rejected. Its curve and differential first-variation hypotheses are now checked by the separate covariant-jet replay above; the original 65-check receipt is unchanged. This remains a bounded independent audit, not a new solve or full Lean replay.

[Derivation and limits](notes/physical-source-transport-audit.md) · [Source-bound checker](scripts/audit_physical_source_transport.py) · [Executed checks](results/physical-source-transport-audit/validation.json)

### From a GPU screen to exact exclusions

[![GPU rank calculation and the exact correction-space bound for sixteen fixed cubic-direction candidates](results/cyclic-fano-cubic-polars-figures/cyclic-fano-cubic-gpu-shortcut.png)](notes/cyclic-fano-cubic-polars.md)

For sixteen fixed cubic-direction candidates, **25 exact relations bound the correction rank by 150**, while nonzero augmented minors establish rank at least **151** after adding the target. The recorded CUDA screen and independent CPU reconstruction agree.

These results exclude the sixteen fixed candidates. The full mixed 175-parameter denominator family remains open in this calculation.

[Derivation and scope](notes/cyclic-fano-cubic-polars.md) · [Recorded GPU run](results/cyclic-fano-cubic-gpu/report.json) · [Independent exact checker](experiments/check_cyclic_fano_cubic_polars.py)

### A polynomial obstruction checked in Lean

For the fixed **Case05** candidate, Lean constructs the polynomial operators and verifies the coefficients giving a two-row contradiction over every characteristic-zero field. This formalizes an existing exclusion.

Identification with the original geometric problem and completeness of the normalized correction space remain outside those Lean theorems.

[Proof and boundary](notes/cyclic-fano-polynomial-bridge.md) · [Lean source](formal/HodgeLab/CyclicFano/Case05PolynomialField.lean) · [Archived CI receipt](formal/results/polynomial-bridge-ci/39089131101/metadata.json)

### See the actual correction map

[![Correction directions and target obstructions for three fixed denominators](results/koszul-geometry/operator-geometry.png)](notes/koszul-geometric-map.md)

The diagrams show what the allowed numerator corrections can change, and why a target can retain an obstruction even as a numerical fit improves.

[Operator geometry](notes/koszul-geometric-map.md) · [Denominator sweep](notes/koszul-denominator-sweep.md) · [Visual idea atlas](notes/idea-atlas.md)

The atlas also connects the experiments with Gaussian fields, flows, random matrices, and geometric constructions. Each route links its motivation to the computations and limits recorded in the corresponding note.

## Explore the repository

| Directory or document | What to find |
| --- | --- |
| [`LEDGER.md`](LEDGER.md) | Dated research checkpoints, upstream contributions, corrections, and attribution |
| [`notes/`](notes/) | Derivations, visual explanations, experimental choices, and failed approaches |
| [`experiments/`](experiments/) | Search programs, independent checkers, and figure generators |
| [`results/`](results/) | Saved inputs, outputs, exact certificates, figures, and verification receipts |
| [`algebra/`](algebra/README.md) | Polynomial certificate models and exact linear-algebra machinery |
| [`formal/`](formal/README.md) | Lean statements, proof sources, build instructions, and audit boundaries |
| [`SOURCES.md`](SOURCES.md) | Source attribution and the origins of the methods and data |

## Reproduce an exact check

With Git and Python 3.11 or later:

```sh
git clone --recurse-submodules https://github.com/rbajaj5/hodge-lab.git
cd hodge-lab
python -S experiments/check_cyclic_fano_cubic_polars.py
```

This checker uses standard-library exact arithmetic and needs no GPU. Read the [reproduction notes](notes/cyclic-fano-cubic-polars.md#bounds-failures-and-reproduction) for the complete scope and recorded controls.

Plotting and numerical experiments use [`requirements.txt`](requirements.txt); CUDA experiments have separate [dependencies](requirements-cuda.txt). Lean setup and replay commands are in [`formal/README.md`](formal/README.md). Follow each checker's documented command: older scripts may rely on assertions, while the newer Lean receipt/source checkers are explicitly tested under `-O`. Regeneration commands may overwrite saved outputs; the individual notes identify them.

## Evidence, credit, and publication

The ledger distinguishes numerical observations, exact identities, bounded exclusions, formal proofs, and accepted upstream submissions. Author-reported findings and locally reproduced checks are recorded separately. AI assistance is part of the workflow; each audit states what was actually executed.

The recorded upstream tally is **40 discussion contributions, one closed maintenance PR, and zero accepted authored solves by rbajaj5**. [Replies 39 and 40](LEDGER.md#replies-39-and-40) report the [pure octic exclusions](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-21006800) and [two-point interpolation](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-21006801). [Replies 37 and 38](LEDGER.md#replies-37-and-38) report the [degree-seven exclusion](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-21005510) and [several-point results](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-21005513). [Replies 35 and 36](LEDGER.md#replies-35-and-36) report the [eleven-weight requirement](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-21004656) and [line criterion](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-21004657). [Replies 33 and 34](LEDGER.md#replies-33-and-34) report the [nine-weight requirement](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-21003742) and the [divisor order criterion](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-21003744). [Posts 31 and 32](LEDGER.md#posts-31-and-32) share partial results in [Coupled Klein](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-21002910) and [one reflection with skew coupling](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-21002911). The [24 October full-current update](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-19167075) was post 30. Acknowledgment of a research direction does not transfer solve authorship.

Every upstream post, reply, or substantive edit requires a ledger audit before publication, followed by the actual outcome and permanent link. Routine technical updates stay in this notebook. Discussion 127 is included in the intended monitoring scope; that policy does not itself change an external scheduled monitor.

[Research standards](notes/research-milestones.md) · [Repository workflow](AGENTS.md) · [Earlier front-page snapshot](https://github.com/rbajaj5/hodge-lab/blob/b3e213e27e6fb153d99d7118fc8a35cb059e9c7a/README.md)

---

Hodge Lab is an independent learning and research notebook. It is not affiliated with Hodge Labs, hodge.computer, or the maintainers of `hodge-computer/sextics`.
