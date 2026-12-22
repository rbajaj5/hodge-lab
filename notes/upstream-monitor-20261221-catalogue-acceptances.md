# Catalogue consolidation and three accepted proofs — 21 December 2026

Observed at **16:20 UTC**, upstream is pinned to [08c60716](https://github.com/hodge-computer/sextics/tree/08c60716ccb07da4936486772b73a5308090c139), compared with [3adac4a1](https://github.com/hodge-computer/sextics/tree/3adac4a18d4a56afcaeabfce6debef19172195b7). Hodge Lab starts from [8c48dc3c](https://github.com/rbajaj5/hodge-lab/commit/8c48dc3c7d24a0ba6b05ca33467b0325ae6da763), after checkpoint 187.

The current catalogue has **80 targets, 66 published acceptances and 14 without acceptance**. Three new accepted existence proofs are credited to **kejace**. The lower total reflects nine retired holdout specializations, whose historical acceptances and attribution are preserved; it does not describe nine rejected proofs.

## New targets and published acceptance

[PR 336](https://github.com/hodge-computer/sextics/pull/336) adds six fixed targets; [PR 343](https://github.com/hodge-computer/sextics/pull/343) binds their discussions. Display numbers changed during consolidation. Stable target IDs and GitHub discussion numbers are distinct:

| Stable target ID | Current display number | Discussion | Published status |
| --- | ---: | --- | --- |
| `short-power-five` | 75 | [#337](https://github.com/hodge-computer/sextics/discussions/337) | Accepted, kejace, [PR 347](https://github.com/hodge-computer/sextics/pull/347) |
| `reflection-k3-swap` | 76 | [#338](https://github.com/hodge-computer/sextics/discussions/338) | No acceptance |
| `triple-deck-k3` | 77 | [#339](https://github.com/hodge-computer/sextics/discussions/339) | Accepted, kejace, [PR 346](https://github.com/hodge-computer/sextics/pull/346) |
| `cycle-hesse` | 78 | [#340](https://github.com/hodge-computer/sextics/discussions/340) | No acceptance |
| `fourth-conic` | 79 | [#341](https://github.com/hodge-computer/sextics/discussions/341) | No acceptance |
| `klein-exchange-fixed` | 80 | [#342](https://github.com/hodge-computer/sextics/discussions/342) | Accepted, kejace, [PR 345](https://github.com/hodge-computer/sextics/pull/345) |

The three accepted statements are existential complex certificates at `q=1`, with a nonzero homogeneous denominator coprime to the fixed sextic, six numerator components of degree one greater than the denominator, and an allowed correction quotient. They do not export an expanded polynomial witness or a numerical denominator degree. The certificate contract alone does not assert a strict rational-coefficient witness. The current explanations incorporate later book maintenance; the original receipts remain tied to the submitted sources below.

| Target | Original submitted head | Acceptance/merge time (UTC) | Acceptance publication |
| --- | --- | --- | --- |
| `klein-exchange-fixed` | [8dbddc04](https://github.com/hodge-computer/sextics/commit/8dbddc04cebe93fe8930fcc006df6306d6faa94d) | 21 December, 11:13:25 | [f2670fed](https://github.com/hodge-computer/sextics/commit/f2670fedae666a305fd6c8a3bcc804de0dc222c9), 11:13:51 |
| `triple-deck-k3` | [3b101a26](https://github.com/hodge-computer/sextics/commit/3b101a260c62acd8f8af7ef2f59d654c094e9ee5) | 21 December, 11:15:24 | [78e7a1d8](https://github.com/hodge-computer/sextics/commit/78e7a1d8be4fa350133e12fea9ba62e02426cd77), 11:15:47 |
| `short-power-five` | [5c16a73a](https://github.com/hodge-computer/sextics/commit/5c16a73a7ca874e6e1d8a18bfd3b0273868fe66f) | 21 December, 11:16:02 | [e013b683](https://github.com/hodge-computer/sextics/commit/e013b6831c6d2c59629d8e956a2d54032aee6ea2), 11:16:23 |

We downloaded the three protected solve-report archives and matched each SHA-256 against GitHub's artifact digest. Their reports bind trusted base [c04ff1ec](https://github.com/hodge-computer/sextics/commit/c04ff1ecd8fc8a45ce32322077954d95c0d442b9), the original heads, Lean 4.36.0 and `Submission.certificate`. They report `kernelReplay=true`, axioms `propext`, `Quot.sound`, `Classical.choice`, and `witnessChecked=false`. Their result `lean-checked-awaiting-owner` records the verification stage, not publication. The separate acceptance records and publication commits establish the later accepted status. Our executed work was retrieval and hash/record comparison, not a replay of those proofs. [Acceptance evidence and exact receipt scope](../results/upstream-monitor-20261221/acceptances-review.json).

## Consolidation preserves history and credit

Diamond's [PR 349](https://github.com/hodge-computer/sextics/pull/349) consolidates nine specializations into the surviving [holdout explanation](https://github.com/hodge-computer/sextics/blob/08c60716ccb07da4936486772b73a5308090c139/data/holdout/solution.md): `holdout-all-six`, `holdout-p-y14`, `holdout-p3`, `holdout-x0-x14-y0`, `holdout-x0-y03-y12`, `holdout-x04-p`, `holdout-x1-y04-y1`, `holdout-x12-p-y02` and `holdout-x13-y13`. Their historical acceptance records credit fqlx through PRs 135–143. The consolidated account retains fqlx's certificates and the contributions of fringewidth, DiamondJM and 1337isnot1337. The shared assembly also credits benediamond. These are preserved credits, not new contributions by Hodge Lab.

The distinct higher-pole `holdout-q2` and `holdout-bundle` targets remain. Of the old catalogue, all 74 surviving fixed statements and all 63 surviving acceptance/proof manifests have unchanged Git blobs. Their order and discussion mappings also survive. The totals reconcile as **83 + 6 − 9 = 80 targets**, **72 + 3 − 9 = 66 acceptances**, and **11 + 3 = 14 without acceptance**. Four retained provenance records change: the three surviving holdout-related entries remove retired relationships, while `klein-conjugate-invariant` gains a reciprocal same-variety link to `klein-exchange-fixed`. Earlier notebook records and receipts are retained. [Consolidation and historical acceptance mapping](../results/upstream-monitor-20261221/catalogue-review.json).

The revised [maintenance policy](https://github.com/hodge-computer/sextics/blob/08c60716ccb07da4936486772b73a5308090c139/MAINTAINING.md) makes instance IDs permanent while display numbers follow current catalogue positions. Redundant-target retirement must preserve distinct results and credit. Leaderboard points count accepted targets in the current catalogue. Approved discussion deletion requires checking the original mapping, target marker and all comments/replies first; this monitor performs no deletion.

New Discord alerts use stable IDs. A temporary manual migration workflow defaults to preview and checks title edits on readback. Merging it does not run the migration. We did not operate Discord, deploy the discussion service, or infer that historical messages or retired threads were changed.

## Book claims, corrections and maintenance scope

The following are attributed upstream statements, not mathematical verification by Hodge Lab. Diamond's [PR 335](https://github.com/hodge-computer/sextics/pull/335) adds coefficient-extraction and Hodge tests for relative exactness on pencils, preserving the distinction between fiberwise exactness and differentiation along the base. Failure of a specified pencil mechanism is not nonexistence of an arbitrary certificate.

[PR 344](https://github.com/hodge-computer/sextics/pull/344) states that complementary dihedral pencils serve both exchange characters in the smooth 21-coefficient system, building on fqlx's conjugate-Klein construction. At that merge it marked mathematical existence known for `klein-exchange-fixed` while leaving formal acceptance open; PR 345 and its later acceptance record subsequently change that status. The coupled-Klein target remains without acceptance.

PR 344 also introduces a divided-Frobenius support bound for a specified divisor carrying a single residue on a fixed complex fourfold, over a finitely generated coefficient field, using an embedding preserving algebraic relations and good reduction of the equation at a prime at least seven; no reduction hypothesis on the divisor is imposed. This is a different assertion from the dominating-family bound recorded on 19 December. Its claimed full 208-dimensional bound for `fourth-conic`, and the claimed 126-dimensional complementary bound for `reflection-coupled-residual`, impose necessary support conditions; neither supplies support or an accepted certificate. The corresponding claimed bounds are 12 for cycle-hesse and 67 for cyclic-triple-residual; disjoint character-space bounds may be added, while bounds in the same space give only their maximum. The spin restriction for `reflection-k3-swap` concerns the specified correspondences through products of curves or abelian varieties, not every conceivable construction, and supplies no genus bound on arbitrary supporting divisors.

[PR 348](https://github.com/hodge-computer/sextics/pull/348) consolidates kejace's three proofs, retaining prior contributors' attribution, and states broader book results about arbitrary-pole lifting, connected pole frames, moving numerators, three cubic deck symmetries and a common quadratic form. Its seven revised open motivations identify missing hypotheses or failures of named constructions. They do not turn these targets into accepted solves. The broader family and higher-dimensional claims are separate from the Lean maintenance of three fixed targets. [Pinned source context, hypotheses and CI scope](../results/upstream-monitor-20261221/maintenance-review.json).

Observed CI for PRs 335 and 344 succeeded on their exact heads, with content/build jobs successful and shared/application Lean checks skipped. At PR 348 head [a4d602ea](https://github.com/hodge-computer/sextics/commit/a4d602ea7024b04149ccd923cf7032ec87c8be69), repository CI reports successful shared-library build and recheck, plus rechecks of the three affected applications. This maintenance evidence does not broaden the original protected acceptance receipts to every statement in the current book. Author-reported local arithmetic, content and construction checks remain separate from the CI statuses we inspected.

## Monitoring coverage and limits

The complete old/new Git trees contain **307 changed files across 29 commits**: 129 added, 72 removed and 106 modified. The comparison endpoint returned only its first 300 files; the separately fetched, untruncated trees supply full path/blob coverage. This is source/status monitoring, not proof auditing of every changed file. Among the ten previously tracked policy/document pins, only `formal/TECHNIQUES.md` changes; protected solve policy, verification workflows, sandbox, library checker and runner/resource pins match. Catalogue curation and the new Discord workflow are recorded separately.

The required reader fetched every page in #44, #55, #56, #111–120 and #127. All **70 comments and 31 replies** match the saved baseline by ID, creation/update time, author, URL and UTF-8 body hash; parent/thread identities, target bindings and thread metadata also match. The new catalogue discussion bindings are recorded above without expanding the standing 14-thread watch or claiming unseen discussion activity.

Our checks were bounded retrieval, source/metadata/hash comparison, public CI inspection and notebook consistency. Four transient TLS fetch failures were recovered and their exact errors retained in the catalogue review; no required evidence remains inaccessible. Requests were limited to 45 seconds, the discussion collector to 240 seconds, local Git checks to 20 seconds and Git network operations to 60 seconds. No research program, Lean build, protected verifier or mathematical replay ran. Prompt 3 and the alternative conic-pencil/flex-cover drafts were not reopened. Ordinary status maintenance requires no new research visualization.

Publication is Hodge Lab only. No upstream post, reply, edit, message or PR occurred. The tally remains **30 discussion contributions, one closed maintenance PR, zero accepted authored solves**. A separately authorized future upstream action still requires a prior pushed-ledger audit. [Structured monitoring review](../results/upstream-monitor-20261221/review.json).


## Display-label addendum — 21 December 2026, 21:40 UTC

The display column above records the 16:20 snapshot. PRs 351/352 subsequently start atlas labels at 00 and reorder the catalogue; the six new targets now display as 73–78, with dense-rational last at 79. Their stable IDs, GitHub discussion numbers, protected targets and acceptance records are unchanged. PR 350 also retired the temporary Discord migration tooling; this does not establish live migration or message status. [Current mapping and explanation revisions](upstream-monitor-20261221-evening.md). Earlier source pins and historical labels are preserved.
