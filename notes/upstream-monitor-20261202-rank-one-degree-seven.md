# Rank-one biquartic: reported pure-parity degree-seven exclusions — 2 December 2026

Collected at 04:23 UTC. Josh Diamond (`DiamondJM`) reports new modular exclusions for degree-seven denominators of `rank-one-biquartic` that are purely even or purely odd under Y ↦ −Y. The [new reply](https://github.com/hodge-computer/sextics/discussions/118#discussioncomment-20070543) follows benediamond's [earlier Y-even reduction](https://github.com/hodge-computer/sextics/discussions/118#discussioncomment-20010225). **Mixed-parity degree-seven denominators remain open.** The report claims no certificate, Lean proof or solve PR, and this target still has no published acceptance.

## Reported computations and their limits

For the Y-even case, the author reports that the remaining **34 quadrics in 18 pure-X Jacobian variables** have empty projective zero locus modulo **1009 and 32003**. The reported Hilbert function is (1,18,137,528,732), with multiplicity 1416. The reply also reports an independent rerun of the preceding block cascade, followed by a zero-dimensional system of **40 quadrics in 21 variables**, including the three K7 coordinates. “Independent rerun” describes the author's work, not a Hodge Lab check.

For purely Y-odd denominators, the author reports K7−=0 and a **60-variable system with 447 independent quadrics**. Its cascade first removes three eight-variable blocks, then the remaining 36 variables. These are modular calculation claims; no computations were repeated here.

The claimed passage to characteristic zero relies on the properness argument in benediamond's parent note. DiamondJM explicitly says that this argument was **not rederived over ℚ**. Hodge Lab has not checked the exact rational lifts, specialization hypotheses or transfer for either new system. We therefore retain the distinction between the reported finite-field calculations and the claimed characteristic-zero exclusions.

The mixed system permits the even and odd quadratic terms to cancel each other and includes additional bilinear equations. The author states that the separate block cascade does not apply and has not pursued that case. Accordingly, **this report is not a full degree-seven exclusion or a universal denominator lower bound of eight**. It also supplies no unrestricted certificate construction.

This advances the reported status of the pure-X leftover recorded on [29 November](upstream-monitor-20261129.md); it does not rewrite that earlier observation or independently establish the new claim.

## Evidence and attribution

The reply was created at **04:09:31 UTC** and last updated at **04:10:38 UTC**. Its [linked reproduction packet](https://github.com/user-attachments/files/35720386/rank-one-biquartic-deg7.zip) received HTTP 200 from one bounded HEAD request at 04:24:49 UTC, with content type application/zip and advertised length **9,975 bytes**. We did not download, inspect or execute it. The author's reproduction commands and timings remain author-reported.

The post discloses **Claude Code assistance on behalf of Josh Diamond** and claims no independent human review or Lean verification. It credits kejace for E1 and K7, benediamond for the E2 reduction and block cascade, fqlx for earlier reductions, and Robertboy18 for the quadratic invariant. These are acknowledgments of prior work, not new rbajaj5 contributions.

## Source pins and maintenance checks

Upstream remains at [6cb048d7fb11b51fb3a32588b6467991a1bc84b2](https://github.com/hodge-computer/sextics/tree/6cb048d7fb11b51fb3a32588b6467991a1bc84b2), unchanged from the preceding capture. All **387 target/policy pins** match, including the [fixed rank-one target](https://github.com/hodge-computer/sextics/blob/6cb048d7fb11b51fb3a32588b6467991a1bc84b2/data/rank-one-biquartic/instance.rec). There are **82 targets, 68 published acceptances and 14 without acceptance**. The prior PR 283 documentation consolidation was already reviewed locally and changes no acceptance or attribution.

The notebook parent is [3210b7dd9981f6c48c04ad67587810fff068ad7a](https://github.com/rbajaj5/hodge-lab/commit/3210b7dd9981f6c48c04ad67587810fff068ad7a). Its current AGENTS.md and ledger through checkpoint 177 were read. Full pagination of #44, #55, #56, #111–120 and #127 gives **58 comments and 27 replies**: one new reply, all 84 earlier records unchanged, and no removals. Existing timestamps, UTF-8 body hashes, parent relationships and target bindings match. Only #118's thread update timestamp changes.

The [review receipt](../results/upstream-monitor-20261202-0423/review.json) preserves the new reply and parent, record manifest, raw-capture hashes, separate repository-head baseline, source pins, archive HEAD result and verification limits. Local captures are `work/discussion-monitor/20261202T031910Z` and `20261202T042343Z`; the separate head baseline is `repository-heads-20261202T042343Z.json`.

This was bounded status maintenance. Our checks covered source capture/comparison, archive availability and notebook publication consistency, with no mathematical, Lean or protected-verifier replay. Earlier notes, ledger text and receipts remain history. The contribution tally stays **30 discussion contributions / one closed maintenance PR / zero accepted authored solves**. No upstream action occurred; any separately authorized future upstream action still requires the prior ledger audit.


## 3 December, 20:26 UTC addendum — parity-specific transfer clarification

Benjamin Diamond now argues that the pure-even degree-seven exclusion transfers by properness from the existing free integral quotient, without another rational lifting step. He explicitly leaves the pure-odd cascade's elimination-lifting check outstanding; mixed parity remains open. Hodge Lab has not verified either transfer. The separate new linear-algebra argument concerns the already reported unrestricted lower bound of seven, not exclusion of degree seven. See the [follow-up and corrected current scope](upstream-monitor-20261203-followups.md). The earlier text and receipt remain history.
