# Mixed degree seven on Coupled Klein

These checks use the [pinned target](../klein-septic-20261230/instance.rec)
and [first-equation and gauge calculation](../klein-septic-20261230/AUDIT.md).
Write $G=7F$ and $J=(G_i)$. The degree-seven denominator modulo $G$ has a
quadratic lift $D=w(G)$ with Euler gauge removed. A normalized numerator
has the form $N=Aw+K$, where $K$ is a cubic combination of the Koszul fields.
The support consists of weights of nonzero components of the denominator
class. All weights are modulo 14.

## Tests using the gradient ideal

Modulo $J$ the second equation becomes
$-A w^\mathsf{T}\operatorname{Hess}(G)w=0$. Indeed, $D$ and each component
of $K$ lie in $J$, as do the terms differentiating the coefficients of $w$
in $N(D)$. In weight $3+2t$ only pairs summing to $2t$ contribute.

* [Isolated squares](hessian.json). If $(t,t)$ is the only such unordered
  pair, each $t$ outside $\{0,1,9,11\}$ is excluded. Injectivity on quartic
  gradient coefficients makes the quartic Koszul multiples independent,
  giving a rational upper bound on the relevant rank of $J_{14}$. The
  modular lower bound reaches it.
* [Opposite weights](opposite.json). If the only additional pair is
  $(t+7,t+7)$, make its coefficients independent nuisance variables.
  The test excludes $t=2,4,6,7,8,10,12$. For the isolated weights $1,9,11$
  the same file verifies six forced off-diagonal squares per weight.
  Only five diagonal parameters remain, multiplying $X_0,X_1,X_2$
  respectively.
* [Midpoint tests](triples.json). Suppose the only extra pair at $2t$ is
  $(a,b)$ with distinct $a,b$ from $1,9,11$, and both endpoint squares
  are isolated. The preceding test forces both endpoint fields to be
  diagonal. Their mixed terms therefore lie in the span of the 15 products
  $A X_k X_l x_i x_j G_{ij}$ with endpoint factors $X_k,X_l$ and
  $i\le j$ omitting the gauge component. Freeing these products excludes
  each midpoint weight. Only the three stated weight conditions are used.

## The four exceptional weights

In the remainder the support is contained in $\{0,1,9,11\}$. All four
squares are isolated. Work modulo $G$, allowing every cubic Koszul
field of the appropriate weight. For output weight $v$ each denominator
block of weight $u$ contributes columns from $K_{v-u}$, including fields
whose weight does not belong to the support.

The [weight-zero test](zero_block.json) examines output weight 3.
The unstacked rank modulo 1009 and the rational rank after appending
eight proposed identities both equal 748. Hence these identities hold
in both fields. The two branches are those of the earlier audit.
In each block test, all quadratic terms outside the chosen block enter
as independent nuisance columns.

* The left branch uses twelve variables. Its 23 quadrics span 1358 of
  1365 quartics. A functional annihilating their quintic multiples
  gives twelve quartic functionals by restriction to multiples of each
  variable. Each belongs to the seven-dimensional quartic kernel.
  These restrictions must agree on $x_i x_j m$ for every cubic $m$.
  The 24,024 compatibility equations have rank 84 on the $12\cdot7$
  coefficients. Every restriction vanishes, so the original functional
  vanishes. This proves full span of the 4368 quintics.
* The right branch has seven selected variables and full span of the
  210 quartics. Both branches eliminate all nine off-diagonal
  coordinates. The separate tests for the $Y_1$ and $Y_2$ diagonal
  blocks each span 35 cubics, leaving only $Y_0$ at weight zero.

The [direct checks](check_reverse.json) eliminate weights 9 and 11 with
all four diagonal blocks present. Nuisance ranks are 375 and 467. Seven
quadrics span all 35 cubics in each case. The [additional diagonal tests](check_diagonal.json)
include a separate calculation with $Y_1,Y_2$ instead of $Y_0$. Its
incomplete 20-dimensional cubic span at weight 1 has no role in this
inference.

For weights 0 and 1 only, let $x,y$ denote the five parameters multiplying
$Y_0,X_0$ respectively. Output weight 3 retains terms $y_j k_s$ and
$x_i x_j$, where $k_s$ runs over the 58 weight-two Koszul coefficients.
Output weight 2 has no quadratic source and retains $x_i k_s$. Multiply
the first equations by each $x_i$ and the second by each $y_j$.
The products $x_i y_j k_s$ must agree. Relaxing them as 1450 independent
unknowns gives a matrix of rank 1016 on those columns and 23 residual
cubics. Their quartic span has rank 69 out of 70, and their quintic span
has rank 126 out of 126. Thus $x=0$. The [single-weight calculation](../klein-septic-20261230/pure.json)
excludes the remaining pure case.

## Scope and reproduction

The same-stem Python scripts for the linked JSON records use Python UTF-8
mode, assertions enabled, SymPy and python-flint. They reuse the sibling
pure calculation for the input and ring utilities. Modular projection
tests use matching nuisance ranks in both fields and the local-ring
argument from the earlier audit. The last compatibility calculation in
[check_reverse.py](check_reverse.py) is an independent modular reconstruction
with Koszul coefficient first in the shared tensor. [cubic.py](cubic.py)
uses rational elimination for the characteristic-zero conclusion. The two
implementations share FLINT. These computations establish exclusions within
the indicated support conditions. They provide no solution certificate or
formal verification.
