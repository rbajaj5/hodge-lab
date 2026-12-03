# Polarized K3: reported deformation ranks and scoped support exclusions — 3 December 2026

Collected at 12:12 UTC. In a [new #115 post](https://github.com/hodge-computer/sextics/discussions/115#discussioncomment-20107411), `RAntonello` reports a rank-210 exterior-square calculation for a selected K3 deformation and exclusions for two specified support constructions. **These are author-reported calculations and arguments, not checks executed by Hodge Lab.** A divisor supporting the selected class on the fixed surface and the exact `HodgeComputer.HasCertificate` statement remain open in this work. The target has no published acceptance.

## Reported deformation calculation

The post takes `f` to be seven times the project's ternary block, sets η=(abc)² and studies `S_t: u²=f−tη`. It identifies `W_t=ω_t∧∇_tω_t`, up to a nonzero scalar at t=0, with the projected (3,1) target from the split comparison. The author reports the following determinants for Taylor coefficients in the specified Griffiths–Dwork basis:

| Prime | First 21 holomorphic coefficients | First 210 coefficients of W |
| --- | --- | --- |
| 1009 | 294 | 889 |
| 1013 | 75 | 300 |

The claimed ranks are **21 and 210**. The post says all divisions are units at these primes, uses this to claim independence over ℚ, and reports agreement of the first five coefficients with direct pole reduction on the single fiber. We did not execute the supplied NumPy code or check the connection, rational specialization, coefficient ordering or transfer argument.

The stated consequence is a rank-210 requirement for a **flat Gysin image carrying W_t over a smooth open part of this deformation**. The post explicitly leaves support confined to the fixed fiber at t=0 possible. This family calculation is not an exclusion of all supports on the fixed surface.

## Two specified support constructions

The author studies the genus-ten pencil `s=u/(abc)` on the blowup of the fixed double plane. Its 18 base-point sections reportedly yield a rank-15 subgroup of the generic Jacobian after the stated relations. This is a subgroup calculation, not a claim that the entire Jacobian has rank 15.

1. Divisors on the product of the fixed K3 with itself defined by algebraic relations between levels of this particular pencil reportedly have zero primitive (3,1) Gysin image. The argument uses a degree-3-to-degree-9 Jacobian-ring multiplication isomorphism, infinitesimal variation and the sections. “Every degree” applies to this construction family; it is not a universal denominator-degree exclusion.
2. Powers of this pencil's genus-35 discriminant Jacobian `y²=P(s²)` reportedly miss the selected class. The written argument uses factor degrees (36) modulo 79 and (1,1,1,2,31) modulo 31, a claimed S36 Galois group, and Zarhin Hodge Lie factors of dimensions 595 and 666 compared with the K3 bound 210. It does not exclude all abelian-variety or Kuga–Satake constructions.

The post says these two tests are independent of Diamond's earlier Picard-rank-one calculation. Hodge Lab has not checked their geometric or Hodge-theoretic hypotheses and implications.

## Evidence, attribution and remaining scope

The author reports exact modular Python calculations and **Lean 4.36.0 replay of the source derivative and a 55-equation degree-nine spanning calculation**. That Lean claim does not cover the period-rank calculation or the Gysin/Hodge-group arguments; the latter are presented as written proofs. Inline NumPy code is supplied for the two ranks, but the captured post provides no Lean-source or reproduction-archive link. We read the evidence description and code as source material without executing it or treating it as protected verification.

Attribution remains with `RAntonello`, with disclosed **OpenAI Codex assistance**. The post credits Benjamin Diamond and the Sextics project for the split comparison, and `1337isnot1337` and `kejace` for the projected numerator and prior calculations. It cites Griffiths and Zarhin for mathematical inputs. The [previous Picard-rank/automorphism report](https://github.com/hodge-computer/sextics/discussions/115#discussioncomment-20010224) and earlier denominator bounds were already recorded in the [November 29](upstream-monitor-20261129.md) and [November 7](upstream-monitor-20261107.md) notes; they are not new results or new contribution credit.

The post was created at **12:04:52 UTC** and last updated at **12:08:40 UTC** on December 3. Its captured UTF-8 body SHA-256 is `4c896ae032e42e821f15db9a0e1be2554a64e9bc4019c2f29ca8034c42db80aa`. No accepted target proof or explicit certificate follows from this monitor.

## Source pins and maintenance checks

Upstream remains at [28ac591b9ace3ecbb52dfd6f14c25d84b1cd992c](https://github.com/hodge-computer/sextics/tree/28ac591b9ace3ecbb52dfd6f14c25d84b1cd992c), including the [fixed target](https://github.com/hodge-computer/sextics/blob/28ac591b9ace3ecbb52dfd6f14c25d84b1cd992c/data/polarized-k3-remainder/instance.rec). All **387 target/policy pins** match the preceding capture. The catalogue remains **82 targets, 68 published acceptances and 14 without acceptance**. Repository source, author-reported checks and published acceptance are separate evidence.

Notebook parent: [14051e771e26960720411b1ae01c9c3eb1fd885d](https://github.com/rbajaj5/hodge-lab/commit/14051e771e26960720411b1ae01c9c3eb1fd885d). Current AGENTS.md and ledger through checkpoint 178 were read. Full pagination of #44, #55, #56, #111–120 and #127 yields **59 comments and 27 replies**: one new top-level comment, all 85 earlier records unchanged and no removals. Existing IDs, timestamps, body hashes, reply parents and target bindings match; only #115's thread update timestamp changes.

The [review receipt](../results/upstream-monitor-20261203/review.json) preserves the new post and prior #115 context, the record manifest, raw-capture hashes, separate repository-head baseline and source pins. Local discussion captures are `20261203T110932Z` and `20261203T121236Z`; the head baseline is `repository-heads-20261203T121235Z.json`.

This is bounded status maintenance, with no mathematical, Lean or protected-verifier replay and no new research batch. Earlier notes, ledger text and receipts remain history. The tally stays **30 discussion contributions / one closed maintenance PR / zero accepted authored solves**. No upstream action occurred; any separately authorized future upstream action still requires the prior pushed-ledger audit.


## 20:26 UTC addendum — reported fixed-fiber rank constraint

Benjamin Diamond now claims that the earlier Picard-rank and endomorphism-field results force irreducibility of the full 210-dimensional exterior square even on the fixed surface. This strengthens the rank requirement beyond RAntonello's deformation calculation; it still permits full-rank support and supplies no certificate. The claim and new prime-11 computation remain author-reported. See the [follow-up and verification limits](upstream-monitor-20261203-followups.md). Earlier text and source pins above remain the 12:12 history.
