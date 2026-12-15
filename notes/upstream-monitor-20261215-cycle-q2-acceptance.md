# Cycle-q2 acceptance and scoped construction updates — 15 December 2026

At upstream `d688a22f0c0922b9a7d7818709724c6109073df9`, the catalogue contains **83 targets, 70 published acceptances and 13 without acceptance**. The new accepted target is **cycle-q2**, credited to **fqlx through [PR 245](https://github.com/hodge-computer/sextics/pull/245)**. The other new mathematical material consists of maintenance of an existing accepted proof and author-reported restrictions on selected constructions.

## Published acceptance and verification scope

The [acceptance record](https://github.com/hodge-computer/sextics/blob/d688a22f0c0922b9a7d7818709724c6109073df9/data/cycle-q2/acceptance.json) dates acceptance to **14 December, 19:54:15 UTC**. Publication commit [29ffee3a](https://github.com/hodge-computer/sextics/commit/29ffee3ae39ffcd0ba1b038aa4f2ee6b539c9f9d) records it. The [manifest](https://github.com/hodge-computer/sextics/blob/d688a22f0c0922b9a7d7818709724c6109073df9/data/cycle-q2/proof.json) names `Submission.certificate`: complex certificate existence for the unchanged protected `F, q=2, A`. It contains no `witnessTheorem`.

The [solution explanation](https://github.com/hodge-computer/sextics/blob/d688a22f0c0922b9a7d7818709724c6109073df9/data/cycle-q2/solution.md) describes a nonzero incidence cup pairing, a relation in a 66-dimensional weighted residue frame, arithmetic simplicity, specialization and denominator clearing. It explicitly calls the proof nonconstructive. No expanded polynomial witness or numerical denominator-degree bound is supplied in the manifest/explanation; the polynomial correction is permitted to be nonzero. This source summary is not an independent proof audit.

| Record | Pin and scope |
| --- | --- |
| Submitted source | `552c17df69727bc37842ce319ac9a910af73dcf8`; merged by `ddefad07df3662c02f5591a0c10d2f8e2d0dce0e`. |
| Protected verification | Successful dispatched [run 49300430508](https://github.com/hodge-computer/sextics/actions/runs/49300430508), against trusted base `dd85b1d1ce484604854a7d4d293674460fcdccbe`. The report binds that base to the submitted source, not merely to the workflow's displayed head. |
| Preserved receipt | [Original upstream report](../results/upstream-monitor-20261215/upstream-solve-report.json): Lean 4.36.0, `kernelReplay: true`, axioms `propext`, `Quot.sound`, `Classical.choice`, `witnessChecked: false`, result `lean-checked-awaiting-owner`. |
| Published status | The later acceptance record credits fqlx. The earlier awaiting-owner receipt alone is not owner acceptance. |

We downloaded artifact `solve-245-552c17df69727bc37842ce319ac9a910af73dcf8` and matched GitHub's ZIP SHA-256 digest `e62e3c6e9e85ab8c607d3f558d12e7e2e473c21d640403079ef40b70e27e3662`. The [verification job](https://github.com/hodge-computer/sextics/actions/runs/49300430508/job/151692834399) records successful exact-statement, kernel-replay and axiom checks, completing that step at **18:19:30 UTC**. The report's `checkedAt` field is **13:49:03 UTC**, not the completion time. Its supersession guard also succeeded. Earlier provisioning failures/cancelled runs are separate from this successful dispatched run.

**Stale descriptions are preserved but do not determine current status.** PR 245 still has an “incomplete draft” title/body referring to an older admitted source, and the current solution's verification paragraph says full independent replay remains outstanding. The source-bound protected receipt and subsequent published acceptance supersede those descriptions. Hodge Lab inspected the records and artifact hash; **we did not replay Lean or the protected verifier**.

The accepted submission remains credited to fqlx. Its explanation credits Diamond and collaborators for the geometric argument; hodgepodgeconjecture, DiamondJM, fqlx and Hodge Computer collaborators for prior chart work; and Diamond for the finite-cover Čech–de Rham library. It also acknowledges the cited mathematical literature and discloses OpenAI ChatGPT/Codex and Anthropic Claude assistance. Our earlier [November status](upstream-monitor-20261111.md) remains historical.

## New reply and three substantive edits

The new [polarized-K3 reply](https://github.com/hodge-computer/sextics/discussions/115#discussioncomment-20425593) by `kejace` reports a two-prime obstruction for a **specified 219-dimensional degree-eight lift**, further arithmetic invariants, and failed direct transfers from cycle-q2 and split constructions. This is not an exclusion of all complex degree-eight certificates. Nonlinear higher-degree certificates and K3-aware curve constructions remain open.

Three December 11 posts by kejace were substantively edited on December 15:

- **[Coupled Klein, #116](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-20323385):** adds degree-seven–twelve colon excess `(0,0,48,0,0,0)` at two primes, failures for 14 selected degree-nine denominator generators, and transfer/Fermat/Kloosterman/CM reports. Zero colon excess does not mean absence of denominators, and failed generator tests do not exclude their combinations. Non-isolated degree-nine combinations, nonlinear systems and non-fibral constructions remain open. The four-direction pointwise criterion was already recorded.
- **[Rank-one biquartic, #118](https://github.com/hodge-computer/sextics/discussions/118#discussioncomment-20323370):** adds a claimed exclusion for rational weighted `(X,M)` degree-eight denominators **over the rationals**, bilinear-slice constraints and a specified split-sweep obstruction. This does not exclude arbitrary complex coefficients. Mixed parity, special Jacobian shifts and the remaining nonlinear degree-eight system remain open. The earlier two-parameter/L-plane reports are not new results.
- **[One reflection, #127](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-20323368):** adds Picard–Fuchs/curvature data, nine fixed-denominator generator failures, conic calculations and transfer audits. **Correction to our December 14 snapshot:** selected cone-line deformations previously left open are now reported obstructed at higher order. This reported closure does not exclude every curve support or every degree-seven certificate; non-equivariant constructions and the overall target remain open.

These computations and characteristic-zero transfers remain **author-reported and unreplayed here**. The new links identify targets/existing solutions, not new reproduction archives or protected verification receipts. Expanded AI-assistance disclosures and existing attribution are retained. In particular, the existing `rbajaj5` acknowledgement in #127 is not new credit. [Before/after discussion evidence](../results/upstream-monitor-20261215/discussion-review.json).

## Existing accepted proof maintenance

Diamond's [PR 312](https://github.com/hodge-computer/sextics/pull/312) and [new #111 comment](https://github.com/hodge-computer/sextics/discussions/111#discussioncomment-20435912) replace the reflection-coupled-Fano proof's finite-field quartic seed with an F₁₁ conic and a stated checked 12×12 right inverse. They retain **fqlx's lifting, dominance, integration, trace and reflection-transport architecture and attribution**.

The “minimal degree two” concerns the free rational curve seed, **not a certificate denominator bound**. This is maintenance of a previously accepted target, not another acceptance or change of accepted author. The comment was created at 23:00:03 UTC and edited at 23:02:30 UTC; we captured the later body, not an intermediate version.

## Documentation and operative CI policy

Diamond's merged [PR 310](https://github.com/hodge-computer/sextics/pull/310) expands the [coupled-Klein motivation](https://github.com/hodge-computer/sextics/blob/d688a22f0c0922b9a7d7818709724c6109073df9/data/klein-coupled-character/why.md) with group/character and Higgs-irreducibility claims plus restrictions on specified support families. It still states that no existence theorem or certificate is known for this target. These remain upstream exposition, not new protected verification. Five other motivation edits and the weighted-threefold book edit only format instance links. The reflection-residual motivation describes the new conic seed but leaves its complementary target unserved. Shared Čech–de Rham documentation adds trace/support constructions and preserves credit to Diamond’s adaptation and fqlx with disclosed Claude assistance.

The current [solve policy](https://github.com/hodge-computer/sextics/blob/d688a22f0c0922b9a7d7818709724c6109073df9/.github/solve-policy.json) specifies **996 files, 36,000 seconds, 120,832 MiB (118 GiB), 16 CPUs, four compile workers and twelve checker workers**. The large runner is now `aws-r7i-4xlarge`, still selected for quadric-contact-residual and cycle-q2. This supersedes the December 14 snapshot's 224-GiB/eight-checker/`r7i.8xlarge` settings; runner routing does not itself confer acceptance.

The sandbox changes prioritize dependency paths and add a two-stage memory-failure fallback. Compilation falls back through four, two and one workers; replay through twelve, four and one. The workflows declare a dedicated `large-runner-cleanup` environment and cleanup role, and publish `recheck/large` commit statuses. We inspected source declarations, not live IAM/environment settings or security effectiveness. Older guide prose remains behind the operative JSON/workflows.

For PR 312's source `ef80224707981861ce88dc99a1fa26608075c080`, GitHub reports a successful [reflection-coupled-Fano maintenance check](https://github.com/hodge-computer/sextics/actions/runs/49664895673/job/152975907023), while protected proposal verification is skipped as a non-solve change. Its author's local compilation, kernel replay and regression-test counts are separate reported checks, not our executions.

## Collection and notebook boundaries

The latest complete scan was made on **15 December 2026 at 23:22 UTC**, after the heartbeat's earlier trigger time. Upstream advanced from `aa5e055528870ae216348a8f30d36b81e8ab5598` to `d688a22f0c0922b9a7d7818709724c6109073df9`. Notebook parent: `71010927f6436283367161fdc53132006b0c9b6e`.

The compare reports **586 commits**, including the merged solve's development history. We fetched all six commit pages and used complete recursive trees for **1,033 changed blob paths**, rather than treating the initial 300-file/250-commit response as complete. All **83 fixed targets and 69 pre-existing acceptance records are unchanged**. Nine of 394 target/context pins differ: the two new cycle-q2 records and seven motivation files. Separate operative-policy pins supplement that inventory.

All pages of #44, #55, #56, #111–120 and #127 were read: **64 comments and 31 replies**. There is one new comment, one new reply and three edited records; the other 90 old records match, with no removals. IDs, creation/update timestamps, UTF-8 body hashes and existing parent/thread identities were compared. Five thread-update timestamps changed; target bindings and other monitored thread metadata are unchanged.

Our executed checks cover bounded retrieval, complete-tree and record comparison, receipt hashes/source bindings, and notebook consistency. No mathematical, supplied-code, Lean, protected-verifier or upstream-build replay occurred. Prompt 3 remains complete and alternative drafts were not expanded into proof verification. This is status maintenance, not a substantive research batch.

The contribution tally remains **30 discussion contributions, one closed maintenance PR, zero accepted authored solves**. Earlier ledger bytes and receipts are preserved. No upstream action occurred; separately authorized future upstream action still requires the prior pushed-ledger audit. [Structured review](../results/upstream-monitor-20261215/review.json).
