# Coupled Klein · forcing coordinates by weight

**2 January 2027.** A degree-seven denominator for
[Coupled Klein](https://github.com/hodge-computer/sextics/blob/8d14c89b7d19f5c8b79a2b813032ac75c409dee9/data/klein-coupled-character/instance.rec)
must use **at least nine weights** modulo the sextic. It must include 0 and
meet each of $\{2,12\},\{4,10\},\{6,8\}$. The tests leave 248 exact
supports undecided. We found no primitive. This is an exact computational
obstruction over $\mathbb C$. No formal or protected verification or
acceptance is claimed.

## Inputs and question

The [earlier discussion update](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-21002910)
left 58 five-weight supports after [reuse of prior checks](../klein-mixed-20261230/REUSE.md).
This work follows [Josh Diamond's report](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-20839792)
and the work of [Kristoffer Josefsson](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-20323385),
[Benjamin Diamond](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-19869137)
and [Ben Burns](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-19187716).

Can we force individual coordinates to vanish even when several pairs share
an output? Test all 58 sets, extend the same calculation to the 8,289
previously unresolved supports and stop after one level of branching.

Use the [original gauge and reduction](../klein-septic-20261230/AUDIT.md).
Write $G=7F$ and $J=(G_i)$ in $R=\mathbb C[X_0,X_1,X_2,Y_0,Y_1,Y_2]$,
with weights $(1,9,11,0,0,0)$ modulo 14. Here $A=X_0^3Y_0^3$. A
degree-seven denominator class has the form $D=w(G)$ for a quadratic
field $w$ with the $Y_0$ multiples removed in component $Y_0$. Its exact
support consists of all nonzero weight blocks of this gauged field.
The [necessary Hessian condition](../klein-mixed-20261230/CHECKS.md) is

$$
A\,w^\top \operatorname{Hess}(G)\,w=0 \quad \text{in } (R/J)_{14}.
$$

## How the test works

Index coefficients by $(t,j)$ in the zero-based ordering of
[fields](../klein-mixed-20261230/opposite.py) at weight $t$. Write
$z_a$ for a coefficient and $m_a\partial_{i_a}$ for its field.
In output $e=3+2t$ each unordered product $z_a z_b$ whose weights sum
to $2t$ has column

$$
(2-\delta_{ab})A\,m_a m_b\,G_{i_a i_b}\pmod J.
$$

Using $t=0,\ldots,6$ sees every square and every like-parity pair.
Each column is evaluated by a basis of the annihilator of the degree-14
gradient multiples of weight $e$, checked by multiplication and rank.
There are 66 independent equations for $e=3$ and 67 each for the other
six outputs. The new tests use rational row reduction via FLINT integer
matrices with common denominators.

* **Squares.** Remove products involving a coefficient already known to
  vanish. A singleton reduced row on $z_a^2$ forces $z_a=0$. Iterate
  across the seven outputs. [five.py](five.py) records the discarded
  indices by round for [all 58 sets and four larger tests](five.json).
  Each five-set loses a whole weight. No weight needs to be present for
  the deductions themselves. Starting with all weights except 0 leaves
  only $\{1,9,11\}$ after seven rounds. Starting with all weights except
  the two in any one of the three pairs above leaves only
  $\{0,1,9,11\}$ after 13 rounds in each case. The earlier checks exclude
  every nonempty subset of those final blocks.
* **Products.** A singleton row on $z_a z_b$ makes that product zero.
  If every product of $z_a$ with a surviving coefficient in a required
  weight is zero, $z_a$ vanishes. Here all weights in the tested set
  must occur. [pairs.py](pairs.py) applies both rules until a required
  weight disappears or no more coefficients disappear. Its [record](pairs.json)
  lists each removed index with the required weight used. The index's
  own weight denotes a forced square.
* **Last six-set.** For $\{0,2,4,8,9,11\}$, squares alone leave
  indices $1,2,4$ in weight 2 and $0,2,5$ in weight 8. Only this pair
  contributes to output 13. The nine surviving columns have rank nine.
  All nine products vanish, impossible with both weights present.
* **Branches.** [branches.py](branches.py) picks the smallest remaining
  block by coordinate count, breaking ties by weight. Some coordinate
  in it must be nonzero. Assume each in turn, removing also any
  coefficient whose product with that coordinate vanishes. This reason
  has code $-1$ in the [record](branches.json). A branch closes upon
  losing the assumed coordinate or a required weight. We stop at the
  first unresolved branch. For the seven-set of all even weights, and
  for each of the seven eight-sets left by the product check, the three
  assumptions in weight 2 (indices $1,2,4$) all close.

## Coverage

[sweep.py](sweep.py) reconstructs the previous support list and checks
the [earlier count](../klein-mixed-20261230/reuse.json). It applies the
four larger exclusions and then tests the remaining supports directly.
Its [record](sweep.json) encodes direct witnesses as hexadecimal support
mask (bit $t$ for weight $t$), slash, and smallest missing weight in hex.

| Size | Prior | Squares | Products | One split |
| ---: | ---: | ---: | ---: | ---: |
| 5 | 58 | 0 | 0 | 0 |
| 6 | 497 | 1 | 0 | 0 |
| 7 | 1,685 | 4 | 1 | 0 |
| 8 | 2,576 | 13 | 7 | 0 |
| 9 | 2,002 | 45 | 24 | 8 |
| 10 | 1,001 | 126 | 74 | 53 |
| 11 | 364 | 160 | 119 | 107 |
| 12 | 91 | 69 | 66 | 66 |
| 13 | 14 | 13 | 13 | 13 |
| 14 | 1 | 1 | 1 | 1 |
| **Total** | **8,289** | **432** | **305** | **248** |

[Shared visualization](../skew-linear-20270102/search.png). The support
counts track the reach of these tests. A surviving support gives no
evidence of existence.

An exploratory projection onto one weight at a time modulo 1009 left
deficits. Several six-variable blocks missed 37 quintics' worth of
dimension. Tracking individual zero coordinates across outputs avoided
that loss. A scratch cross-term probe reused a variable name and stopped
after the first pair. The exact six-set test above and the final sweep
run independently of that probe.

## A limit on starting the square test at full support

Even with **all** outputs, the linear span of the projected Hessian
quadrics on the full gauged space contains no square of a nonzero linear
form. Here is a separate algebraic argument.

The Euler identity $\operatorname{Hess}(G)x=5\nabla G$ lets us pull
a hypothetical square $L^2$ back to the space of all quadratic fields
before taking the gauge. Polarization would give a functional $\phi$
on $(R/J)_{14}$ with

$$
L_i(m)L_j(n)=\phi(A G_{ij}mn),\qquad L_i(m)=L(m\partial_i),
$$

for all quadratics $m,n$. Choose $k,b$ with $L_k(x_b^2)\ne0$. Such
a pair exists because $L_k(x_a x_b)^2=L_k(x_a^2)L_k(x_b^2)$.
Put $\lambda_i=L_i(x_b^2)$ and $p_a=L_k(x_a x_b)/\lambda_k$.
Comparing two decompositions of $x_a x_c x_b^2$ in components
$(k,k)$ first gives $L_k(x_a x_c)=\lambda_k p_a p_c$. Using
$L_i(x_a x_c)L_k(x_b^2)=L_i(x_b^2)L_k(x_a x_c)$ then gives
$L_i(x_a x_c)=\lambda_i p_a p_c$. Here $p_b=1$. Vanishing on
Euler multiples gives $\lambda^\top p=0$.

Products of quadratics span the quartics. Substitute $G_{rs}$ for $mn$
by linearity and interchange $G_{ij}$ and $G_{rs}$ to obtain

$$
\lambda_i\lambda_j G_{rs}(p)=\lambda_r\lambda_s G_{ij}(p).
$$

Taking $i=j=k$ makes the Hessian at $p$ a scalar multiple of
$\lambda\lambda^\top$. Consequently $5\nabla G(p)=0$, impossible.
Modulo five the gradient entries are twice a permutation of the monomials
$x_i^5$ by the [pinned input check](../klein-septic-20261230/check116.py).
The resultant is therefore nonzero modulo five and hence in characteristic
zero. This concerns squares in the **linear span** only. Higher-degree
consequences, the full second equation and restrictions to smaller supports
remain available.

## Replay

Use Python 3.11 with python-flint 0.9.0 and SymPy 1.14.0. Place this
directory beside the two earlier Klein directories, keeping the pinned
input and earlier JSON files. From here run the following and compare
UTF-8 standard output with the same-stem JSON files. The sweep checks
the first calculation again. Each later script reads the previous output.

~~~text
python -B -X utf8 five.py
python -B -X utf8 sweep.py
python -B -X utf8 pairs.py
python -B -X utf8 branches.py
~~~

[replay.py](replay.py) runs these four checks and compares each JSON
record. We replayed all four in an isolated copy of the published input
directories. As a separate check, [verify_five.py](verify_five.py) rebuilds
the seven output blocks from exponents and verifies all 1,925 discarded
coordinates across the four broad tests and 58 five-sets by rank drops.
[Recorded output](verify_five.txt). This uses the same FLINT library. It
does not independently check the later product and branching stages.
