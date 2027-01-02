# Coupled Klein · crossing parity at degree seven

**2 January 2027.** The normalized degree-seven denominator, if one
exists, must involve **at least eleven weights** modulo the sextic.
All eight remaining nine-sets and all 53 remaining ten-sets are excluded
by exact rational calculations. This leaves 187 undecided supports.
These tests give no primitive, no formal verification and no claim of
an accepted solve.

## Question and bounds

Can products between the even and odd weight blocks rule out the
remaining nine-sets? The [earlier reply](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-21003742)
used only pairs of the same parity. Use the
[same normalization](../klein-septic-20261230/AUDIT.md) and
[Hessian obstruction](../klein-mixed-20261230/CHECKS.md), following
[Josh Diamond](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-20839792)
and the [earlier work and attributions](../klein-five-20270102/README.md).
Apply the extension to the 53 ten-sets as well, with at most one choice
of a required nonzero coordinate per branch. Stop at size ten.

[remaining.json](remaining.json) copies the 248 exact supports and input
blob from the [previous branch record](../klein-five-20270102/branches.json)
and pins its SHA-256 after CRLF normalization. We tested exactly its first
61 sets, all those of size 9 or 10. The
[fixed instance](https://github.com/hodge-computer/sextics/blob/8d14c89b7d19f5c8b79a2b813032ac75c409dee9/data/klein-coupled-character/instance.rec)
and [earlier exclusions](../klein-five-20270102/README.md) are inputs.
We did not repeat the earlier sweeps. The single-thread calculation
uses integer matrices with common denominators in FLINT.

| Size | Previously undecided | Closed directly | Closed by one split | Still undecided |
| ---: | ---: | ---: | ---: | ---: |
| 9 | 8 | 8 | 0 | 0 |
| 10 | 53 | 28 | 25 | 0 |
| 11 | 107 | — | — | 107 |
| 12 | 66 | — | — | 66 |
| 13 | 13 | — | — | 13 |
| 14 | 1 | — | — | 1 |

[Shared visualization](../skew-higher-20270102/search.png). The support
counts describe coverage. A remaining support gives no evidence that a
denominator exists.

## Exact elimination

Set $G=7F$, $A=X_0^3Y_0^3$, $J=(G_i)$. Use weights
$(1,9,11,0,0,0)$ modulo 14 in variable order $(X_0,X_1,X_2,Y_0,Y_1,Y_2)$.
Write the quadratic field $w$ as a sum of $z_a m_a\partial_{i_a}$,
omitting $Y_0$ multiples in component $Y_0$. The support lists exactly
the nonzero weight blocks of $w$ in this gauge. As before,

$$
D=w(G),\qquad A\,w^\top\operatorname{Hess}(G)w=0 \pmod J.
$$

A product $z_a z_b$ whose weights add to $s$ contributes the column
$(2-\delta_{ab})A m_a m_b G_{i_a i_b}$ of output weight $3+s$.
At each output, multiply by an exact annihilator of all degree-14
gradient multiples, checked by rank and matrix multiplication. Retain
the seven earlier outputs and add six opposite-parity blocks. This uses
all outputs except weight zero. That larger block was slow to construct
in the exploratory run and the other thirteen suffice.

1. Remove products involving discarded coordinates or already known to
   vanish. A singleton reduced row in the remaining matrix forces its
   product to vanish. If $z_a^2=0$, discard $z_a$. Also discard $z_a$
   when all its products with a required weight block vanish.
2. At a fixed point, if $z_a z_b\ne0$, each required block must have
   some coordinate $z_c$ compatible with both $z_a$ and $z_b$. Indeed
   some $z_c$ in that block is nonzero, so $z_a z_c$ and $z_b z_c$
   are both nonzero. When the known zero products preclude such a
   coordinate, discard $z_a z_b$ and return to step 1.
3. If every block still has a coordinate, choose one weight and try each
   of its surviving coordinates as nonzero. Restart steps 1 and 2
   on the reduced coordinates, adding the assumed coordinate as a
   required singleton. A branch closes if any required block empties
   or the assumed coordinate disappears. These branches cover all
   possibilities and may overlap.

**Choice of weight.** For each surviving coordinate count the partners
whose product with it is forced zero. Pick the weight maximizing the
minimum count, then the average, then preferring fewer coordinates and
smaller weight. A preliminary split by smallest block left 14 ten-sets
unresolved with these 13 outputs. The revised rule prioritizes blocks where even
the weakest branch forces many products to vanish. All 123 branches for the final 25 sets close.

## Reproduce

Run the following with Python 3.11 and python-flint 0.9.0. Keep
[nine.py](nine.py) beside [remaining.json](remaining.json) and
[instance.rec](../klein-septic-20261230/instance.rec). The script also
recognizes the notebook's sibling directory for the instance. Compare
UTF-8 standard output with [nine.json](nine.json).

~~~text
python -B -X utf8 nine.py
~~~

The record gives the ranks, removed coordinates by round, counts of
additional incompatible pairs, branch assumptions and contradictions.
Indices are zero-based, first by weight and then by field component
and quadratic monomial in combinations-with-replacement order.
The standalone construction uses exponent tuples throughout. We also
constructed the matrices using the earlier polynomial helpers and
compared the 61 elimination traces. Both runs use FLINT.
