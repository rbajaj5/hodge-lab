# Coupled Klein · eliminating weights 1, 9 and 11

The previous [pure octic calculation](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-21006800) reduced these three weights to fields with a common factor. We keep the factor throughout the bracket. This gives an exclusion for all three weights over the complex numbers.

Use the earlier [packet](https://github.com/user-attachments/files/37094755/klein-octics.zip) and its conventions. Write $`G=7F`$, $`A=X_0^3Y_0^3`$, $`D=w(G)`$ and $`N=Aw+K`$. Then $`N(G)=AD`$ and $`B=D\,\mathrm{div}\,N-N(D)=0\bmod G`$. Here $`K`$ is a sum of quartic multiples of the Koszul fields for $`\nabla G`$, of field weight $`3+t`$. In each projection we express the bracket in the coordinates $`z_i`$ of $`w`$ and $`k_j`$ of $`K`$. Eliminate the $`G S_{10}`$ and $`z_i k_j`$ columns over the rationals using the earlier code. The remaining row space gives necessary quadrics in $`z`$.

## The 24 possible fields

Let $`t=1,9,11`$ and let $`L=X_0,X_1,X_2`$ respectively. The earlier `partial` run shows every surviving field has factor $`L`$. We enlarge to all 24 such coordinates in the Euler gauge for each weight. Write $`x=(X_0,X_1,X_2,Y_0,Y_1,Y_2)`$. There are 15 diagonal fields

$$
L Y_j x_i \partial_{x_i},\qquad j=0,1,2,\quad i=0,1,2,4,5.
$$

For the other nine, put $`a_{ij}`$ on $`L Y_j^2\partial_{Y_i}`$ for $`i\ne j`$ and $`b_i`$ on $`L Y_jY_k\partial_{Y_i}`$ for $`\{i,j,k\}=\{0,1,2\}`$ with $`j<k`$.

[The script](doublets.py) checks by rational row-space membership that

$$
a_{ij}b_i=0,\qquad 2a_{ij}a_{ik}+b_i^2=0 \quad(j<k)
$$

for each $`i`$, so every $`b_i=0`$. It also checks

$$
a_{01}a_{21}=a_{02}a_{12}=a_{10}a_{20}=0,\qquad a_{ij}^2+a_{ji}^2=0.
$$

For weights 1 and 9 both squares in the pair 01 vanish separately. In particular an active pair has both entries nonzero, and at most one pair is active.

**If a pair is active**, project again on just the 15 diagonal fields and the pair. Extract the rows supported only on products divisible by the first entry of the pair. Divide by that nonzero entry, then repeat for the second entry using the same original projected space. Take a rational basis for the common kernel of the linear relations. Substitute into $`w`$ and recompute the entire projection, including the products with $`K`$. Here and below the final rank is for all monomial multiples in the stated degree.

| Weight | Active pair | Free coordinates | Quadrics | Full rank |
| --- | --- | ---: | ---: | ---: |
| 1, 9 | 02 | 4 | 10 | 20 cubics |
| 1, 9, 11 | 12 | 6 | 16 | 56 cubics |
| 11 | 01 or 02 | 9 | 15 | 1,287 quintics |

These are unconditional contradictions on the indicated branches.

## Diagonal fields

Group the 15 remaining coordinates by the multiplier $`Y_j`$. To isolate a block, put all product columns involving any outside variable first, row reduce over the rationals and retain only rows zero on those columns. This allows the other blocks to take arbitrary values.

**Weights 1 and 9.** Each of the $`Y_1,Y_2`$ blocks gives seven quadrics spanning all 35 cubics by linear multiples. Thus both blocks vanish. Reproject on $`Y_0`$ alone to get eight quadrics again spanning all cubics.

**Weight 11.** We can now justify the earlier tangency pilot as a necessary condition. The ideal $`(G,L)`$ is prime for $`L=X_2`$. In the restriction $`G|_{X_2=0}`$, the $`Y_2`$ term is $`7Y_2^6`$ and the rest is homogeneous, specializing at $`X_0=X_1=0`$ to the squarefree $`7(Y_0^6+Y_1^6)`$. The rest is therefore squarefree too, since a repeated homogeneous factor of positive degree would specialize to zero or a repeated nonconstant factor. Apply Eisenstein in $`Y_2`$ at any irreducible factor of the rest.

In the graded domain $`S/(G)`$ write $`\bar D=L^a\bar H`$ with $`a\ge1`$ maximal. Such an $`a`$ exists since the class is homogeneous and nonzero. Lift to $`D=L^aH+GR`$. Then

$$
N(D)\equiv aL^{a-1}N(L)H+L^aN(H)+ADR \pmod G.
$$

The bracket forces $`N(D)`$ divisible by $`L^a`$ in the quotient. Cancel $`L^{a-1}`$ and reduce modulo $`L`$. Primality and maximality give $`N(L)=0\bmod(G,L)`$. Thus $`K(L)=0\bmod(G,L)`$ since $`Aw`$ has factor $`L`$. This argument handles higher multiplicity of $`L`$ without cancelling the denominator in the certificate.

The linear condition on $`K`$ leaves 185 of 195 coefficients. Project again. The $`Y_0`$ block now gives six quadrics spanning all 70 quartics by quadratic multiples.

For each remaining five-coordinate block, first eliminate over the rationals every $`G S_{10}`$ column and every product involving an outside field coordinate, including all cross-products with the other block. The remaining equations in that block have only $`z_i z_j`$ and $`z_i k_l`$ terms. Multiply them by each of the five coordinates, stacking the five copies. Identify equal products $`z_i z_j k_l`$ across copies by sorting the field indices, then eliminate those columns over the rationals. Both blocks give 30 cubics each, whose multiples span all 70 quartics. This exhausts weight 11.

## Replay and limits

Use `octic.py` and `instance.rec` included in this packet next to these files, or keep the notebook directory layout. Run with assertions enabled on Python 3.11, python-flint 0.9.0 and SymPy 1.14. The earlier `octic.py partial` supplies the common-factor reduction. Compare parsed output to [doublets.json](doublets.json) and [control.json](control.json).

~~~text
python -B -X utf8 doublets.py
python -B -X utf8 control.py
~~~

The final full ranks are computed modulo 1009 on integer equations obtained **after** rational elimination. A full minor lifts to characteristic zero, so all pure powers in the indicated degree vanish. The [control](control.py) compares quartic spans modulo 1009. Each increases from 54 to 70 after imposing tangency for $`Y_0`$ or sharing the products for $`Y_1,Y_2`$ after $`Y_0`$ is removed. The smaller modular ranks alone give no characteristic-zero upper bound.

An initial attempt to share over all 15 diagonal fields reached a 32-second limit. Sharing separately on the three blocks before using tangency gave only modular quartic ranks 54, 47 and 47. We used the smaller successive projections above. This calculation gives no exclusion for mixed-weight denominators, no primitive and no formal verification.
