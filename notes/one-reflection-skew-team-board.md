# One-reflection-skew: shared target board

## 30 December 2026 · Two-parameter lines

**Open.** The [run card](research-batch-two-20261230.md) uses the same upstream source as checkpoint 198. We tested unordered triples with a dominant map to the plane of lines. The required output remains a nonzero projected trace.

| Assignment | Receiver and condition | Disposition |
| --- | --- | --- |
| Coordinator · [four line constructions](skew-two-20261230.md) | Geometry checker checks descent, separability and character counts | The 44-dimensional top survives projection. The largest joint space for homogeneous directions has dimension 34. [Plot](../results/skew-two-20261230/characters.png) |
| Geometry checker · [cyclic comparison](skew-cyclic-moments-20261230.md) | Coordinator checks the slope equation and endpoint | The moment obstruction excludes the stated polynomials. A cyclic ordinate does not meet the two-parameter line criterion. |
| Coordinator · [additional slices](skew-zero-20261230.md) | Geometry checker tests adjunction and the product decomposition | A two-copy estimate for the incidence was rejected. Three copies and removal of trace give 42 in the largest character. The product argument also excludes every exponent at least two in the indicated family. [Plot](../results/skew-two-20261230/zero.png) |
| Klein lead and checker · [mixed tests](../results/klein-mixed-20261230/README.md) | Coordinator checks replay and sum uniqueness | No support of size at most four survives. [Plot](../results/klein-mixed-20261230/coverage.png) |

For the next skew test, a nonzero normal contribution must still be controlled when the line varies without a stationary point on the chosen surface. Lean remains benched.

## 30 December 2026 · Moving elliptic points

**Target open.** We tried to recover the prescribed forms on the 24-sheet marking using one moving point. The [new calculation](skew-moving-20261230.md) and [run card](research-batch-20261230.md) record the exact source, failed attempts, limits and the parallel Klein check. Lean remains benched.

| Assignment | Receiver and criterion | Outcome |
| --- | --- | --- |
| Geometry worker · [cyclic descent](skew-cyclic-symmetry-20261230.md) | Coordinator checks the isogeny and tests an equivariant ordinate | Symmetry survives. The third form gives a nonexact residue. |
| Coordinator · evaluate the marked cubic at fixed and moving parameters | Geometry checker tests all four slopes, both angular orders and the equality case | The specified pencils fail. The change to the other affine chart did not justify a general exclusion. |
| Coordinator · [local identities](../results/skew-moving-20261230/checks.json) | Integrate only corrected discriminants, derivatives and coefficient reductions | The higher coefficient for the exact pencil confirms the obstruction independently of the first coefficient. [Plot](../results/skew-moving-20261230/residue.png) |

The next construction must escape these local conditions and still give a nonzero trace with a global holomorphic coefficient. An ordinate algebraically independent of its marking translate is one untested direction. The October rational current remains partial. Its residual has not been cancelled by this geometric calculation.

## Archived board · 24 October 2026

Updated 24 October 2026. **Status: bounded batch complete, target open; Lean benched
at the user's direction.** This instantiates the
[assured research protocol](assured-research-workflow.md), rather than adding
an autonomous scheduler. Update this board when an authorized batch runs;
preserve its dated outcomes in that batch's note and ledger checkpoint.

## The shared target

The larger objective is the unchanged `one-reflection-skew` problem, with
`q=1`, `A=X_0^3 Y_0^3`, and the protected sextic. Different methods must
address that same problem. Do not replace it with a convenient scalar problem.

**Current bounded team outcome:** seek a rational current cancelling the
full physical source. The initial all-sheet-map assignment was redirected
by the user toward the solution. Zero trace is reused context, not the
success criterion. A partial current counts only within its documented scope;
the remaining source must stay explicit.

The [latest eighth-power batch](skew-A8-denominator-audit-20261024.md)
tests all six physical components in B+B/A+B/A²+B/A³+B/A⁴+B/A⁵+B/A⁶+B/A⁷+B/A⁸ with
the same explicit numerator bounds. Only P8 is forced tangent; all 5,616
lower parameters remain free, preserving mixed cancellation. The resulting
5,910-parameter necessary family has a separately reconstructed
5,911-square augmented minor with determinant 30337 modulo 65521.
This excludes the declared 6,318-parameter sum over Q, not general rational
currents. The [A-seventh-power result](skew-A7-denominator-audit-20261024.md)
is retained as completed evidence and was not rerun.

The [A-denominator batch](skew-A-denominator-audit-20261024.md) supplies
reused divisor, tangent-module and support arguments; the
[A-squared batch](skew-A2-denominator-audit-20261024.md) remains a separate
completed result. Neither old search was rerun. The changed condition was
the new eighth-power sector with all coupled lower poles retained. Earlier
exclusions do not justify separate restrictions on the lower sectors of
this larger family.

The [previous full-residual batch](skew-full-residual-20261024.md), centered
Q/R2, beta, source conventions and earlier Laurent exclusion remain reused
inputs. Compatible local boundary data are still not a global primitive.
The next construction must escape a restriction in an excluded family;
another supporting lemma is not itself a source cancellation.

Reuse the [physical trace bridge and its evidence](skew-physical-trace-bridge.md)
at notebook commit `0ddf3af6bca227bbba119d6af8e3e0b102e18254`, including proof
commit `a6cf349bba45ecaaf2f8723479c0e179e97f36bc` and Lean CI
[40087940448](https://github.com/rbajaj5/hodge-lab/actions/runs/40087940448).
The existing physical curve realization, allowed `P[z^-1]` pullbacks,
coefficient embedding, degree-18 scalar algebra and trace are checked inputs.
Keep their original scope; do not replay them merely to fill a worker slot.
Pin the current protected input and any changed dependencies at actual dispatch.

## Assignments and passes

| Owner role | Assignment and output | Receiver and acceptance condition | State |
| --- | --- | --- | --- |
| Coordinator | Pin the target and integrate the bounded outcome | Same source convention, fixed problem, explicit limits | Actual Goal; parent `c6e2e54`; append-only checkpoint 158; Hodge Lab only |
| Constructive lead, reused Pro chat | Test the eighth-power denominator in the full six-component equation | Candidate or exact scoped exclusion | Consumed top-pole handoff; retains every lower sector; delivered matrix binding recorded in the audit |
| Local algebra worker | Derive the order-eight operator and coupled pole condition | Lead retains every lower-sector cancellation; checker verifies source binding | Consumed reduction: 6318 to 5910, det(Ra-8I)=200/3 and tau8=-14r^7+27r; all 5616 lower coefficients free |
| Lean implementer | No assignment in this batch | None until the user restores this role | **Benched** |
| Separate local checker | Reconstruct the fixed new decisive minor | Executed evidence and explicit limits | 34,939,921 entries at 2956 points; determinant 30337 via exact FLINT; three new operator controls detected; delivery binding recorded separately |

Roles may be sequential. Do not create five workers to match five rows.
Construction and algebra can work in parallel after agreeing their interface.
Formalization is currently benched. The checker may inspect proposed
assumptions early, but must distinguish that review from an executed replay.

```mermaid
flowchart LR
  T[Full physical source] --> G[Pro: constructive cancellation]
  T --> A[Algebra: explicit current and remainder]
  A -->|Failure and compatibility consumed| G
  A --> C[Separate exact checker]
  G -->|Concrete candidate or failed family| C
  C -->|Evidence or failed obligation| R[Coordinator: update target board]
  R -->|Remaining question| T
```

The diagram records the active handoff architecture. Mathematical evidence
is in the linked scripts and receipts; the diagram itself proves nothing.

## Handoff and progress record

Use a short entry in the batch note, with a link from this board when executed:

```text
Task / owner / pinned parent / owned files:
Output artifact and revision:
Required identity and assumptions:
Receiving role and concrete acceptance check:
State: ready -> active -> delivered -> consumed -> checked -> integrated
       or blocked / rejected / interrupted, with reason
Receiver's use: downstream step enabled, or exact mismatch:
Target condition discharged or route excluded, with scope:
Remaining obstruction and smallest next action:
```

The state sequence is a coordination record, not a theorem-proving rule.
Never mark `consumed` without the receiver's actual use or `checked` without
the appropriate scoped evidence. A completed supporting lemma can be
integrated while the shared target remains open.

Use the protocol's provisional 45-minute batch and per-process limits unless
the user specifies otherwise; set concrete process limits at dispatch. At
15-minute boundaries, inspect the shared obstruction and the queued handoffs.
If an agent has no usable receiver, reassign it to a named missing step or
stop that redundant work. If an artifact fails, preserve it and repair the
smallest affected dependency. Continue independent work within the budget.

## Three coordination checks before dispatch

These are desk walkthroughs of the policy, not new mathematics or simulations.

- A worker supplies only the already-known scalar trace-zero theorem. The
  receiver records it as reused input; the full form/source obligation stays
  open. Do not commission another scalar-trace review as a substitute.
- A proposed map sends the curve equation to zero but tries to evaluate its
  inverse `G^-1`. The handoff fails its domain check; retain the established
  allowed-domain results and request a valid localization/map specification.
- Geometry and algebra deliver compatible formulas, but a Lean process times
  out. Preserve the partial logs and mark it interrupted, not refuted or
  proved. Resume from the smallest unresolved obligation within a new stated
  budget; do not report a completed team result.

Four-form nonvanishing, source-class/cohomology and connection identification,
a rational primitive, global clearing and the legal certificate remain
separate obligations unless actually established. Publishing uses the existing
ledger-first and verified-readback policy. This board changes coordination;
it makes no new contribution or mathematical claim.

## 2 January 2027 · branch orders and point jets

The [run card](../results/skew-linear-20270102/README.md) records the current
pins. Geometry supplied an interpolation criterion. Algebra checked the
ambient minors at exceptional and strict primes and used a signed coefficient
on the branch to derive the [order restriction](../results/skew-linear-20270102/orders.md).
The test lead used both rows on two-point data. The first grid left only
branch multiples or zero at total weight twelve, so the second grid tested
shorter jets as well. The Fermat control detected a rank increase. No skew
case did. The next construction needs to evade the auxiliary divisor bound.

The [Klein check](../results/klein-five-20270102/README.md) used all unordered
pairs in the seven square outputs. The separate exponent calculation confirmed
the 58 exclusions and the four broader square reductions by rank drops. The
remaining 248 supports enter the next test as unresolved inputs. No Lean or
publication credit follows from either handoff.

## 2 January 2027 · simultaneous high contacts

The geometry handoff reduced the interpolation test to projected multiplication.
The algebra check required full multiplicities and control of the coefficient
ideal at associated primes. The [combined proof](../results/skew-higher-20270102/proof.md)
uses both. The [incidence computation](../results/skew-higher-20270102/directions.json)
verifies the sufficient condition at the all-ones point for all five coordinate
sections. The exceptional line through the other vertex fails that condition.
Several points or configurations with a fourfold incidence remain possible
directions. [Curve centers](../results/skew-higher-20270102/curves.md) use
the earlier auxiliary divisor test separately.

The [Klein calculation](../results/klein-nine-20270102/README.md) consumed
the earlier list of 248 sets, retaining opposite-parity collisions. The next
unresolved layer consists of 107 eleven-sets. The 187 total survivors are
undecided inputs only. Both extracted computational packets replayed.

## 2 January 2027 · several ordinary points

The geometry argument [lifts corrections over a projected point or line](../results/skew-multiple-20270102/multi.md).
The algebra check [replaces the incidence hypothesis](../results/skew-multiple-20270102/exception.md)
on the exceptional pencil. The [explicit triple](../results/skew-multiple-20270102/vertices.md)
uses both inputs, including a check of the plane test in both orders. The
[joining-line experiment](../results/skew-multiple-20270102/jets.md) moves both
points onto the sixfold line itself. There the coprimality argument no longer
applies, and the finite jet test left the all-degree question unresolved.

For [Klein](../results/klein-eleven-20270102/README.md), the previous 107
eleven-sets and 80 larger sets led to a reduction from all 120 coordinates.
A separate symbolic construction and exact rank test confirmed all 261
deletions. The earlier four-weight argument applies at every leaf. Further
support enumeration at degree seven is redundant under these checks.
