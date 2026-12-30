# Reusing the four-weight checks

The [17 decisive blocks](mixed_four.json) from the [four-weight supplement](FOUR.md)
exclude **289 additional exact supports**. This updates its larger-support counts.

| Support size | Previously open | Newly excluded | Still open |
| --- | ---: | ---: | ---: |
| 5 | 126 | 68 | 58 |
| 6 | 628 | 131 | 497 |
| 7 | 1775 | 90 | 1685 |

All other sizes retain their prior counts. Of 16,383 nonempty supports,
8,289 remain open. The smallest remaining size is five.

Each [Hessian test](CHECKS.md) only needs its selected weights to be present
and its required sums to have exactly one unordered contributor modulo 14,
counting repeated weights too. For a bilinear block we check the cross sum
and every endpoint square used for diagonal reduction or extra quadrics.
For an unrestricted triangle we check all three cross sums. These checks
preserve every input to the saved obstruction, even when the support differs
elsewhere. We use only the final successful block per original four-set.

Run `python -B -X utf8 reuse.py` here to print the [saved enumeration](reuse.json).
The [script](reuse.py) replays the prior count, independently counts its
unresolved supports, and records the first applicable witness for each
additional exclusion. Indices are zero-based in the order of
`mixed_four.json` results. The file lists all 58 remaining five-sets.
No matrices were recomputed. This extends the scope of the earlier checks
in characteristic zero and 1009. It supplies no solution certificate.
