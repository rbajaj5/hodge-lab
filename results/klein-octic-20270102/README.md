# Coupled Klein · pure degree-eight denominators

**2 January 2027.** Over the complex numbers a nonzero octic denominator
class in one weight for the [fixed sextic](https://github.com/hodge-computer/sextics/blob/8d14c89b7d19f5c8b79a2b813032ac75c409dee9/data/klein-coupled-character/instance.rec)
must have weight **0, 1, 9 or 11** modulo 14. In the last three cases
the class has a representative divisible by $`X_0,X_1,X_2`$, respectively.
The calculation excludes the other ten pure weights. It puts no such
restriction on the individual components of a mixed octic.

The question after [degree seven](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-21005510)
was whether the Jacobian reduction still works in degree eight and whether
one can find a primitive there. We use [Josh Diamond’s second-order analysis](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-20839792)
and the full bracket method from [our first calculation](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-21002910).
See also [Kristoffer Josefsson](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-20323385),
[Benjamin Diamond](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-19869137)
and [Ben Burns](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-19187716).

## From the first equation to a cubic field

Let $`G=7F`$ for the recorded form, $`A=X_0^3Y_0^3`$, $`g_i=\partial_iG`$,
$`J=(g_i)`$, and $`S_j`$ the forms of degree $`j`$. Write $`E`$ for the Euler field.
Use weights $`(1,9,11,0,0,0)`$ on $`(X_0,X_1,X_2,Y_0,Y_1,Y_2)`$
and opposite weights on the partial derivatives. As in the
[normalization](../klein-septic-20261230/README.md), rescale the numerator
by $`1/7`$. For an octic $`D`$ coprime to $`G`$, the certificate congruence
$`AD^2-DN(G)+G B(D,N)=0\bmod G^2`$ implies $`N(G)=AD+GH`$ for
$`H\in S_8`$. Here $`B(D,N)=D\,\mathrm{div}\,N-N(D)`$. Subtract $`HE/6`$
from the degree-nine field $`N`$. Since $`B(D,HE)=6HD`$, we now require

$$
N(G)=AD,\qquad B(D,N)=0\bmod G.
$$

[The colon calculation](colon.json) gives ranks $`336,10122,11073`$
for $`J_8,J_{14},J_{14}+AS_8`$ modulo 1009. These give lower bounds
in characteristic zero. The partials form a regular sequence there.
Indeed modulo five they are twice a permutation of the fifth powers,
so their degree-25 multiples span that entire degree, a property lifting
by a nonzero minor. Hence their first relations are Koszul and the
quartic multiples of the 15 generators are independent since second
relations require coefficients of degree at least five. Thus
$`\dim J_{14}=6\dim S_9-15\dim S_4=10122`$. Consequently
$`\dim(J:A)_8\le1287-(11073-10122)=336`$. Inclusion gives equality
with $`J_8`$.

It follows that $`D=w(G)`$ uniquely for a cubic field $`w`$, and $`N=Aw+K`$,
where $`K`$ is a sum of quartic multiples of $`g_j\partial_i-g_i\partial_j`$.
The change $`w\mapsto w+hE/6`$ adds $`hG`$ to $`D`$ for $`h\in S_2`$.
The change in the bracket modulo $`G`$ is $`AhD-hN(G)=0`$.
Remove the $`Y_0`$-divisible monomials from component $`Y_0`$ of $`w`$.
This leaves 315 coordinates. If the class has weight $`t`$, this unique
representative has weight $`t`$ since the gauge respects weights.
Project onto bracket weight $`2t+3`$, so only $`K`$ of weight $`t+3`$ matters.

## Projection and the cubic refinement

Write $`z_i`$ for field coordinates and $`k_l`$ for Koszul coefficients.
In each round form all degree-16 bracket columns, keeping the products
$`z_i z_j`$ and projecting modulo the nuisance columns $`GS_{10}`$ and all
$`z_i k_l`$ columns. This treats the latter products as independent.
A solution must annihilate the resulting quadrics.
The script eliminates nuisance columns by sparse integer pivots, reduces
the retained columns using exact rational arithmetic, and clears row
denominators. A singleton in rational row reduction forces its product
to vanish. Delete a coordinate for a zero square and rebuild the system.
For a zero product branch on whether one factor vanishes.

| Pure weight | Outcome | Record |
| --- | --- | --- |
| 5, 7 | Repeated removal of zero squares finishes both | [Odd](odd.json) |
| 3, 13 | Product splits give two and five terminal branches respectively, all zero | [Odd](odd.json) and [last](last.json) |
| 4, 6, 8, 10, 12 | Five coordinates remain, and multiples of the quadrics span all 35 cubics | [Even](even.json) |
| 2 | Five coordinates remain and require the refinement below | [Even](even.json) |
| 1, 9, 11 | 20, 20 and 24 coordinates remain after zero squares, each with the stated factor | [Partial](partial.json) |
| 0 | 45 coordinates after the Euler gauge. No exclusion | [Colon](colon.json) |

At weight two, the five remaining fields are $`X_0^2 x_i\partial_i`$
for $`i=0,1,2,4,5`$ in the variable order above. The four projected quadrics
give only 20 independent linear multiples out of 35 cubic monomials modulo
1009. Instead multiply the **original** bracket by each $`z_i`$ and stack
the five blocks. A column of $`z_i z_j k_l`$ now occurs in blocks $`i,j`$
with the $`z_j k_l`$ and $`z_i k_l`$ coefficients respectively, or once if
$`i=j`$. Share that column across the blocks. Allow independent $`GS_{10}`$
corrections in each block. The 3,180 nuisance columns have rank 2,719.
The 35 cubic columns add 33 dimensions. Multiplying the resulting cubics
by the five coordinates spans all 70 quartics, forcing every coordinate
to vanish. For each final span test the code takes the integral equations
obtained **after** rational projection and checks full rank modulo 1009.
A nonzero minor lifts, so the conclusion holds over the complex numbers.

## A control on how the variables are identified

In [sharing.py](sharing.py) we constructed the weight-two columns again by directly differentiating the vector fields, keying each product by its sorted coefficient indices. For comparison we also kept the multipliers in separate blocks independent. Both runs start with the same five diagonal coordinates. The [modular control](sharing.json) gives the following ranks.

| Weight-two model over the field of 1009 elements | Nuisance columns | Nuisance rank | Cubic rank | Quartic rank |
| --- | ---: | ---: | ---: | ---: |
| Separate multipliers | 4,700 | 3,370 | 20 | 54 of 70 |
| Same product in both blocks | 3,180 | 2,719 | 33 | 70 of 70 |

The second implementation is a check modulo 1009. Only the rational projection followed by a full minor proves the characteristic-zero exclusion. A first sparse implementation with a fixed pivot order timed out after 50 seconds. Choosing pivots by incidence made both controls practical.

For weights 1, 9 and 11 we also [tried](tangent.py) requiring the component of $`K`$ normal to the common coordinate hyperplane to vanish modulo $`G`$ and that coordinate. This is an extra ansatz here. The [results](tangent.json) gave 56, 56 and 59 projected quadrics and no new singleton squares. No exclusion follows from this pilot.

## Replay and limits

Starting notebook commit `6e929d925687a061acb11636b0cbf95f2f8bb9a4`.
Use [octic.py](octic.py) with the [input](../klein-septic-20261230/instance.rec)
in its repository location or next to the script. The script checks its
Git blob. Use Python 3.11, SymPy 1.14 and python-flint 0.9.0 with
assertions enabled. Run beside the supplied JSON files. Compare parsed standard output to the corresponding
JSON file. The script adapts [check116.py](../klein-septic-20261230/check116.py)
and adds a sparse rational quotient and shared cubic columns.

~~~text
python -B -X utf8 octic.py colon
python -B -X utf8 octic.py even
python -B -X utf8 octic.py odd
python -B -X utf8 octic.py last
python -B -X utf8 octic.py partial
python -B -X utf8 sharing.py
python -B -X utf8 tangent.py
~~~

We used the smaller CPU-only part of the joint batch, with bounded
processes. A dense rational rank pilot hit a 35-second limit.
The sparse elimination replaced it. The exploratory Hessian-only
calculation modulo 1009 produced no singleton squares at the start
except in weights 7 and 12. Weight zero also gave no initial singleton
square in the modular full bracket. Further exploratory product splits
in weights 1, 9 and 11 stalled with 15–17 coordinates on some branches.
The main elimination stops at the common factors in these three weights.
Cancelling a denominator factor would require a compatible numerator
argument. We have no such descent here.

[Shared visualization](../skew-line-20270102/bounds.png) summarizes the
finite tests. It cannot settle the remaining weights, mixed denominators
or higher degrees. No primitive, formal verification or accepted solve
is claimed.
