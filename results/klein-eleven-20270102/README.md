# Coupled Klein · degree seven reduces to four weights

**2 January 2027.** For the [pinned sextic](https://github.com/hodge-computer/sextics/blob/8d14c89b7d19f5c8b79a2b813032ac75c409dee9/data/klein-coupled-character/instance.rec),
every quadratic field in the Euler gauge satisfying the necessary Hessian
condition has support contained in $`\{0,1,9,11\}`$. This covers all **107**
remaining eleven-weight sets and all **80** larger sets. Together with
the [earlier calculation on those four weights](../klein-mixed-20261230/CHECKS.md)
and the [first-equation reduction](../klein-septic-20261230/AUDIT.md),
this excludes degree-seven denominators in the normalized equations over
$`\mathbb C`$. Other degrees and other constructions remain outside this
result. No primitive, Lean proof, protected verification or acceptance
is claimed.

[Shared visualization](../skew-multiple-20270102/search.png). The counts
track the elimination of possibilities. The figure cannot certify the
implications or exclude other degrees.

## Inputs and question

The [last reply](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-21004656)
left [187 exact supports](../klein-nine-20270102/nine.json). We started
with the eleven-sets and tested whether zero products could remove whole
blocks. Extending the test to larger sets led to a shorter calculation
starting with **all 120 coefficients**. It needs no assumption that
any particular weight occurs. It follows the
[second-order test of Josh Diamond](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-20839792)
and earlier work by [Kristoffer Josefsson](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-20323385),
[Benjamin Diamond](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-19869137)
and [Ben Burns](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-19187716).

Write $`G=7F`$, $`A=X_0^3Y_0^3`$ and $`J=(G_i)`$, using weights
$`(1,9,11,0,0,0)`$ modulo 14 for $`(X_0,X_1,X_2,Y_0,Y_1,Y_2)`$.
As in the [prior audit](../klein-septic-20261230/AUDIT.md), $`(J:A)_7=J_7`$.
For a septic denominator the normalized equations require

$$
D=w(G),\qquad N=Aw+K,\qquad D\,\mathrm{div}\,N-N(D)=0\pmod G,
$$

where $`w`$ is a quadratic field and $`K`$ is a cubic combination of Koszul
fields. The Euler gauge removes multiples of $`Y_0`$ from component $`Y_0`$
of $`w`$. This represents weight support modulo $`G`$. Reducing the last
equation modulo $`J`$ kills $`D`$, the components of $`K`$, and terms
differentiating coefficients of $`w`$. Thus

$$
A\,w^\top\,\mathrm{Hess}(G)\,w=0\pmod J.
$$

## Two coefficients and three cases

For coordinate $`a=(t,j)`$ write $`z_a`$ for its coefficient, attached to
$`m_a\partial_{i_a}`$ of weight $`t`$. Within each weight, index from zero
by component and then lexicographically by the two variable indices
listed in nondecreasing order. Let

$$
p=z_{0,9}\quad(Y_1^2\partial_{Y_0}),\qquad
q=z_{0,21}\quad(Y_1^2\partial_{Y_2}).
$$

For every unordered pair of active coordinates summing in weight to $`s`$,
the column for $`z_a z_b`$ is

$$
(2-\delta_{ab})\,A\,m_a m_b G_{i_a i_b} \pmod J
$$

in weight $`3+s`$. We use **all outputs except weight zero**. At each
output, the rows of the gradient matrix are the degree-nine monomial
multiples of the partials. A basis of its right kernel, checked by rank
and multiplication, projects the Hessian terms to quotient coordinates.

A singleton row of the reduced equation matrix forces its one product
to vanish. Equivalently, deleting the corresponding column drops the
rank by one. For a square this kills its coordinate. When a branch
assumes a coefficient nonzero, a zero product with it kills its partner.
Delete every product involving a discarded coordinate and repeat.
Each round uses the active list at its start. A coordinate killed both
ways is counted once under squares.

| Case | Initial coordinates | Rounds | Forced squares | Forced partners | Left |
| --- | ---: | ---: | ---: | ---: | ---: |
| $`p\ne 0`$ | 120 | 9 | 59 | 29 | 32 |
| $`p=0,\ q\ne 0`$ | 119 | 8 | 60 | 27 | 32 |
| $`p=q=0`$ | 118 | 14 | 86 | 0 | 32 |

For example, in the first case the initial products with $`p`$ kill
$`(0,10),(1,3),(9,3)`$. Each case ends with 17 weight-zero coordinates
and the five diagonal indices $`0,1,2,6,10`$ in each of weights 1, 9 and 11.
The 17 weight-zero indices vary by case. There is no inference that a
remaining coordinate can actually occur.

The earlier [four-weight calculation](../klein-mixed-20261230/CHECKS.md)
uses the equation modulo $`G`$ and allows all weights of $`K`$. In
particular it retains the same correction in two output weights for
the final pair. It excludes the residual nonempty supports, using the
[one-weight check](../klein-septic-20261230/AUDIT.md) for the pure
cases. This last inference requires those earlier results. The new
calculation alone proves the support restriction.

## Search record and replay

The [exploration record](coverage.json) gives the 187 previous sets and
the first results on them. In a first pass with all 14 outputs and
exact support required, 27 eleven-sets closed directly and another
77 after a split on one required weight. Three needed a second split.
Their missing weights were $`\{8,11,12\}`$, $`\{4,6,9\}`$ and $`\{1,2,10\}`$.
For larger sets, one split closed 45 of 66 twelve-sets. It left 21
twelve-sets, 13 thirteen-sets and the full support undecided.
The exploratory script skipped a split when each weight still had a
coordinate with no forbidden partners. Testing whether a *single*
coefficient vanishes led to the three cases above, which supersede
the temporary searches. The recorded node counts describe the
exploration only. The final proof uses none of those search results
or earlier counts by size.

Use Python 3.11 and python-flint 0.9.0 with assertions enabled. Place
[eleven.py](eleven.py) beside [instance.rec](../klein-septic-20261230/instance.rec)
or leave the notebook directories in place. Run the following and
compare UTF-8 standard output with [eleven.json](eleven.json).

~~~text
python -B -X utf8 eleven.py
~~~

The program checks the Git blob after LF normalization, transcribes the
polynomials as exponent tuples, and uses exact integer matrices with
common denominators on one FLINT thread. It records all 31 rounds.
To audit a round separately, retain all active columns and delete
just the listed squares and listed products with the nonzero pivot.
The rank drop must equal their total count. Then remove the discarded
coordinates before checking the next round.

## Direct check of the three cases

Run `python -B -X utf8 verify.py` with SymPy 1.14.0 and python-flint
0.9.0. Compare the parsed result with [verify.json](verify.json).
[This check](verify.py) parses the pinned polynomial and differentiates
it symbolically. It constructs the quotient by reducing the gradient
matrix, then verifies each simultaneous rank drop in the original
quotient coordinates. All **261** deletions passed, including 205
squares and 56 partners. It also checks the three branch assumptions,
the pivot monomials and the diagonal form of the surviving nonzero
weight fields. Both programs use FLINT. The audit verifies the new
reduction only.

For the older endpoint checks see the [earlier public packet](https://github.com/user-attachments/files/37092737/klein-seven.zip)
and its [original discussion post](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-21002910).
The saved replay had matched all 13 records. We reused that result and
checked the original input and dependency bindings. The intermediate
nine- and ten-weight exclusions are unnecessary for this argument.
