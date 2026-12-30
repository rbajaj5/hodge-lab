# Coupled Klein · degree seven in a single character

**30 December 2026.** For the [fixed sextic](https://github.com/hodge-computer/sextics/blob/8d14c89b7d19f5c8b79a2b813032ac75c409dee9/data/klein-coupled-character/instance.rec), our exact computation excludes a certificate with a homogeneous degree-seven denominator in **any one** of the fourteen weight spaces below, over the complex numbers. This includes all three reported curves and the entire 24-parameter class containing the mixed-$Y$ family. A general sum of weights and higher degrees remain open. No existence claim, Lean verification or acceptance.

[Josh Diamond’s report](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-20839792) supplied the surviving families and a four-point test. It builds on [Kristoffer Josefsson’s sweep](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-20323385), [Benjamin Diamond’s character analysis](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-19869137) and [fqlx’s reductions](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-19187716). We read the archive’s README and curve driver for context and wrote independent implementations. Our test keeps the full second equation modulo the sextic, freeing products involving unknown correction coefficients to obtain a **necessary** linear system. Even this relaxation fails uniformly.

## Exact reductions

Use variable order $(X_0,X_1,X_2,Y_0,Y_1,Y_2)$, weights $(1,9,11,0,0,0)$ modulo 14, source $A=X_0^3Y_0^3$, $q=1$ and $F$ equal to **seven times** the recorded polynomial. Scaling the defining polynomial by 7 is compensated by dividing the numerator field by 7. Write $S_j$ for degree $j$, $J$ for the gradient ideal and $E$ for the Euler field. The [contract](https://github.com/hodge-computer/sextics/blob/8d14c89b7d19f5c8b79a2b813032ac75c409dee9/formal/README.md) requires $D$ coprime to $F$ and

$$
F^2\mid AD^2-D N(F)+F B(D,N),\qquad B(D,N)=D\operatorname{div}N-N(D).
$$

Here $D$ has degree 7 and $N$ has components in $S_8$. Reduction modulo $F$ gives $N(F)=AD+FH$. Subtract $HE/6$ from $N$. Since $B(D,HE)=6HD$ for $H\in S_7$, we obtain

$$
N(F)=AD,\qquad B(D,N)=0\pmod F.
$$

For $D$ of weight $t$, keep only the vector-field component of weight $t+3$ (its $i$th polynomial has weight $t+3+w_i$). Projecting the two equations to weights $t+3$ and $2t+3$ proves this loses no possible solution.

[check116.py](check116.py) computes [all fourteen graded blocks](check116.json) modulo 1009. Here is why the needed conclusions also hold in characteristic zero.

* The maps $S_j^6\to S_{j+5}$ pairing with $\nabla F$ are injective for $j=2,3$ (126 and 336 columns). Nonzero maximal minors lift. For $j=8$ the summed rank is 6,882 in 7,722 columns. The 840 cubic multiples of the Koszul fields $F_j\partial_i-F_i\partial_j$ are independent by the degree-three injectivity applied componentwise, where $F_i=\partial_i F$. This gives a matching upper bound over $\mathbb Q$. Hence these fields span the kernel.
* Appending the columns $A S_7$ gives rank 7,548. The increase is at least 666 over $\mathbb Q$, and at most $792-126=666$ because $J_7$ lies in $(J:A)_7$. Thus $(J:A)_7=J_7$. Both conclusions persist over $\mathbb C$.

Consequently $D=w(F)$ for a quadratic field $w$, and $N=Aw+K$ for an arbitrary permitted Koszul correction. Modulo Euler multiples, set the coefficients of $Y_0$ times a linear form in $w_3$ to zero. Indeed $D\mapsto D+LF$ together with $N\mapsto N+ALE/6$ preserves both normalized equations. Modulo $F$, the change $-ALD$ cancels $+ALD$. The zero parameter vector after this gauge would mean $F\mid D$, disallowed.

## The relaxed test

Number the remaining coordinates $z_i$ from zero in component order, then descending lexicographic order of the quadratic monomials. [pure.json](pure.json) lists each coordinate as a component and exponent tuple. Put $D=\sum z_iD_i$, $Aw=\sum z_iN_i$, $K=\sum k_aK_a$. In the degree-14 coefficient space form two matrices.

* $B_0$ has columns $B(D_i,K_a)$ for all active $i,a$ and all monomial multiples $F S_8$ of the required weight.
* $C$ has columns $B(D_i,N_i)$ and $B(D_i,N_j)+B(D_j,N_i)$ for $i<j$.

A solution requires $C(z_i z_j)_{i\le j}$ in the column span of $B_0$. We deliberately forget that the first coefficients there must factor as $z_i k_a$ up to sign. In a block test for $S$ we also move every column involving a variable outside $S$ into $B_0$. Previously forced zero coordinates are removed entirely before each test, including their correction columns.

[**klein.py**](klein.py) computes the exact integer-matrix rank of this enlarged $B_0$ and verifies equality with its rank modulo 1009. A maximal minor is therefore a unit over $\mathbb Z_{(1009)}$. Eliminating that block over the local ring kills every remaining entry of $B_0$ below it by the rational rank bound. The resulting quadratic rows reduce to a spanning set for the modular relations computed by RREF. Every modular relation thus has a lift to a rational necessary relation. Multiplying by all monomials of degree $d-2$ gives a Macaulay matrix. Full rank on all degree-$d$ monomials modulo 1009 lifts by a minor, forcing every variable in $S$ to vanish over $\mathbb C$. This argument does not assume modular inconsistency alone transfers.

## Where the large families fail

The first tests restricted $D$ to $\ell\,\delta F$ with diagonal field $\delta$. For $\ell=X_0,X_1,X_2$ we got 8, 8, 7 quadrics, each spanning all 35 cubics after multiplication by linear forms. For $\ell$ any linear combination of the three $Y$ variables, the 37 resulting forms fell five dimensions short at bidegree $(3,3)$ but reached all 700 monomials at $(3,4)$, ordered as coefficients of $\ell$ then diagonal coefficients. The separate diagonal check in [check116.json](check116.json) sets the last diagonal coefficient to zero and recovers the full ranks modulo 1009.

For the larger spaces the direct cubic tests in weights 1 and 9 each give 39 quadrics spanning all 286 cubics after multiplication. In weight 11 the first cubic and quartic attempts fell short by 27 and 30. In weight 0 the initial 68 quadrics reached only 1,503 of 2,600 cubics. These exploratory shortfalls motivated branching. The saved calculation goes straight to the decisive reductions.

To certify a proposed equation, append its row of quadratic coefficients to $[B_0\ C]$ with zeros in all $B_0$ positions. Equal ranks before and after stacking prove the row is a necessary relation. We checked this **separately** over the rationals and modulo 1009.

* **Weight 11.** Stacking the six squares with indices $3,4,5,7,8,9$ leaves rank 534. Those variables vanish. Rebuilding on the remaining five gives seven quadrics spanning all 35 cubics after linear multiplication.
* **Weight 0.** Stacking the following eight forms leaves rank 743. All eight must vanish.

$$
\begin{gathered}
z_9^2,\quad z_{12}^2,\quad z_{10}^2+2z_9z_{11},\quad z_{14}^2+2z_{12}z_{17},\\
z_{11}^2+z_{18}^2,\quad z_{17}^2+z_{21}^2,\quad z_{11}z_{17},\quad z_{19}^2+2z_{18}z_{21}.
\end{gathered}
$$

The first four force indices $9,10,12,14$ to vanish. Since $z_{11}z_{17}=0$, either indices $11,18$ or indices $17,21$ vanish. Either option forces $z_{19}=0$. This leaves 17 coordinates in each branch. Eliminating five more at a time closes both.

| Branch | First five indices | First span | Remaining twelve |
| --- | --- | --- | --- |
| $z_{11}=0$ | 0, 3, 6, 13, 20 | 5 relations span all 210 sextics after multiplication | 27 relations reach all 1,365 quartics |
| $z_{17}=0$ | 1, 4, 7, 15, 22 | 7 relations span all 35 cubics after multiplication | 28 relations reach all 1,365 quartics |

The ten smaller spaces close directly in degree 3 for weights $2,4,6,7,8,10,12$ and degree 4 for weights $3,5,13$. Thus every single-weight test forces the zero class modulo $F$. The argument also works over the algebraic closure of the field with 1,009 elements. For sums of different weights, cross terms in the second equation can lie in the same weight as a square. Applying the result to each summand separately would be unjustified.

![Cubic rank shortfalls and decisive degrees across the seventeen blocks](ranks.png)

[Rebuild both plots](../skew-moving-20261230/figures.py) · [Batch record](../../notes/research-batch-20261230.md). Blue shows the cubic rank fraction within each tested block. Orange marks a deficit at degree three. The final rank in the degree printed over each bar equals the whole dimension in that degree. This diagram cannot test mixed weights or replace the rational rank comparison.

## Reproduce and audit

Use a scratch copy of this directory and Python 3.11.9 with python-flint 0.9.0 and SymPy 1.14.0. Keep assertions enabled.

~~~text
python -X utf8 check116.py
python -X utf8 klein.py
python -X utf8 audit_pure.py
~~~

The first command prints [check116.json](check116.json). The second regenerates [pure.json](pure.json) and accepts optional integer weights to run selected tests without writing. The third compares the full run with a second implementation using SymPy expansion, transposed exact matrices and modular nullspaces. See [audit_pure.txt](audit_pure.txt) and the [audit notes](AUDIT.md) for all 17 final ranks and the input checks. Both implementations rely on FLINT. This is a computational exclusion in an independent research notebook. The original target remains open in this work.
