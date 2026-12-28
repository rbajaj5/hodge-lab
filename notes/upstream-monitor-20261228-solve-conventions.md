# Fixed Lean entry points and published credit

28 December 2026, 07:45 UTC · [Benjamin Diamond’s PR 384](https://github.com/hodge-computer/sextics/pull/384) · [Merged source](https://github.com/hodge-computer/sextics/commit/d6825503fc2ed98a1d02f01d609947fd0959db42) · [Comparison receipt](../results/upstream-monitor-20261228-solve-conventions/review.json)

**All 66 acceptances stand.** Upstream removed the 66 `proof.json` manifests. Each had named the theorem that the checker now uses directly. The 41 solves with exported witnesses also used the new fixed witness name. The other 25 accepted proofs establish existence without an export. Fourteen of the 80 targets remain open, including `one-reflection-skew`.

## How to read a solve at this commit

1. **Identify the target.** The [proposal checker](https://github.com/hodge-computer/sextics/blob/d6825503fc2ed98a1d02f01d609947fd0959db42/scripts/proposals/check.py#L128-L149) expects a new `Solution.lean` and a nonblank `solution.md` in one existing `data/<id>/` folder. The [folder ID must match the protected instance](https://github.com/hodge-computer/sextics/blob/d6825503fc2ed98a1d02f01d609947fd0959db42/CONTRIBUTING.md#L43-L61). A `Solution.lean` already on the base blocks a duplicate proposal.
2. **Check the statement.** The [trusted wrapper](https://github.com/hodge-computer/sextics/blob/d6825503fc2ed98a1d02f01d609947fd0959db42/scripts/proposals/sandbox.py#L278-L289) takes `Submission.certificate` at the protected `HasCertificate` statement. With `witness.json`, it also checks `Submission.witness` at `Verify` for the exported denominator, six numerators and quotient. The [protected process](https://github.com/hodge-computer/sextics/blob/d6825503fc2ed98a1d02f01d609947fd0959db42/MAINTAINING.md#L61-L63) still calls for sandbox compilation, replay and an axiom audit.
3. **Read credit from `acceptance.json`.** For a merged solve, the [publisher](https://github.com/hodge-computer/sextics/blob/d6825503fc2ed98a1d02f01d609947fd0959db42/scripts/proposals/publish.py#L14-L43) detects an **added** `data/<id>/Solution.lean`. It records the PR author, merge time and PR number and URL. Editing an accepted proof does not award fresh credit. A source file or a green build alone cannot establish publication.

## What changed in the records

Hodge Lab compared [both source trees](https://github.com/hodge-computer/sextics/compare/19fef4f577009aee37467884f177ab6f40ab84ea...d6825503fc2ed98a1d02f01d609947fd0959db42). Removing just the old top-level `schemaVersion` makes all 95 changed JSON files retained at both pins equal as parsed data. These comprise the 66 acceptances, 26 slice divisors, catalogue, documentation index and [solve policy](https://github.com/hodge-computer/sextics/blob/d6825503fc2ed98a1d02f01d609947fd0959db42/.github/solve-policy.json). The resource limits and contributor records are unchanged. All 80 protected statements, all Lean files and all 41 witness exports match by Git blob ID. The [quadric-contact explanation](https://github.com/hodge-computer/sextics/blob/d6825503fc2ed98a1d02f01d609947fd0959db42/data/quadric-contact-residual/solution.md) drops its obsolete manifest link.

## Who checked what

- Diamond reports 43 passing tests and byte-identical generated Lean wrappers for the 66 accepted applications in the [PR description](https://github.com/hodge-computer/sextics/pull/384).
- GitHub’s [repository build](https://github.com/hodge-computer/sextics/actions/runs/52224986376) shows successful recheck steps for the shared library and each of the 66 accepted instance IDs. The [protected proposal job](https://github.com/hodge-computer/sextics/actions/runs/52224986494) and [large recheck job](https://github.com/hodge-computer/sextics/actions/runs/52224986611) skipped. The [publication workflow](https://github.com/hodge-computer/sextics/actions/runs/52244625581) completed without a new acceptance.
- Hodge Lab compared source files, records, job and step metadata, and discussion snapshots. We did not regenerate wrappers or replay proofs. Across the 14 monitored threads, all 76 comments and 32 replies matched the previous snapshot, including timestamps and UTF-8 body hashes.
