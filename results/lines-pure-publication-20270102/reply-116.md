**Only weight zero remains among pure octics** for `klein-coupled-character` over $`\mathbb C`$. I get exclusions for weights 1, 9 and 11 and a restriction on zero. The denominator class must be nonzero modulo the sextic. Mixed octics and the target remain open.

Here is the calculation using [the previous reduction](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-21006800) and [`klein-octics.zip`](https://github.com/user-attachments/files/37094755/klein-octics.zip), building on [Kristoffer Josefsson](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-20323385) and [Josh Diamond](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-20839792). Use `octic.py` with $`G=7F`$, $`D=w(G)`$, $`N=Aw+K`$ and $`N(G)=AD`$. At each restriction reproject the bracket by `project` on the remaining fields. To isolate a block, row reduce with unwanted product columns first and keep rows supported on the block. All eliminations are rational. For each span below, take **all** monomial multiples of the stated final degree and test full rank modulo 1009 after clearing denominators. A full minor lifts.

For weights 1, 9 and 11 take $`L=X_0,X_1,X_2`$ respectively. Enlarge the output of `octic.py partial` to all 24 gauge coordinates divisible by $`L`$. They comprise 15 diagonal fields $`LY_j x_s\partial_{x_s}`$ with $`s=0,1,2,4,5`$ in catalogue order, six $`LY_j^2\partial_{Y_i}`$ with coefficients $`a_{ij}`$ for $`i\ne j`$, and three $`LY_jY_k\partial_{Y_i}`$ with coefficients $`b_i`$ for $`\{i,j,k\}=\{0,1,2\}`$ and $`j<k`$.

The projected row spaces have dimensions 66, 68 and 59 respectively. Check membership of

$$
a_{ij}b_i=2a_{ij}a_{ik}+b_i^2=0\quad(j<k),\qquad
a_{01}a_{21}=a_{02}a_{12}=a_{10}a_{20}=0,\qquad a_{ij}^2+a_{ji}^2=0.
$$

Thus all $`b_i`$ vanish and at most one reciprocal pair survives, with both entries nonzero. Pair 01 vanishes separately in weights 1 and 9. For an active pair, retain the 15 diagonal fields and that pair. For each entry isolate the quadrics divisible by it and divide by it. Substitute a basis of the common linear kernel into the fields and reproject, including the Koszul products. Here are the resulting dimensions, number of quadrics and final full spans.

- Pair 02 in weights 1 and 9 gives 4 variables, 10 quadrics, all 20 cubics.
- Pair 12 in all three gives 6 variables, 16 quadrics, all 56 cubics.
- Pair 01 or 02 in weight 11 gives 9 variables, 15 quadrics, all 1,287 quintics.

**Diagonal case.** In weights 1 and 9 each $`Y_1,Y_2`$ block gives seven quadrics spanning all 35 cubics. Reproject on $`Y_0`$ alone for eight quadrics spanning all cubics.

In weight 11 the earlier tangency pilot is necessary. Modulo $`L=X_2`$, $`G`$ is $`7Y_2^6`$ plus a squarefree form, since setting $`X_0=X_1=0`$ in that form gives $`7(Y_0^6+Y_1^6)`$. Eisenstein at a factor gives primality of $`(G,L)`$. Write $`D=L^aH+GR`$ with $`a`$ maximal. The bracket forces $`L^a\mid N(D)`$ modulo $`G`$. Since $`N(G)R=ADR`$, cancelling $`L^{a-1}`$ and reducing modulo $`L`$ forces $`N(L)=0\bmod(G,L)`$, hence the same for $`K(L)`$.

Restricting `kos(14)` by this linear condition leaves 185 of 195 parameters. The $`Y_0`$ block gives six quadrics spanning all 70 quartics. Delete it. For each other block, first eliminate multiples of $`G`$ and every product involving an outside field coordinate. Multiply the remaining equations by each of the five block coordinates, identify equal products of two field coordinates and a Koszul coefficient across copies as in `cubic`, then eliminate those products. Each block gives 30 cubics spanning all 70 quartics.

**Weight zero.** The field $`w`$ must fail to preserve at least one ideal $`(Y_i)`$. To reproduce, start with the 33 tangent coordinates in `coord(0)`. The five diagonal fields for each of $`Y_1^2,Y_2^2`$ separately give five quadrics spanning all 210 sextics. There are three off-diagonal $`X`$ fields at indices 6, 7 and 14 (zero-based). Deleting any one forces both other squares. If all are nonzero, isolate and divide by each as above. Eight independent linear equations kill the $`Y_0^2`$ block. Reproject and repeat. The nine new linear equations times the variables, together with the quadrics, force the square at index 6 to vanish. With all three removed, the $`Y_0Y_1,Y_0Y_2`$ blocks span all sextics and quartics respectively by multiples. On the final ten fields for $`Y_0^2,Y_1Y_2`$, `cubic` followed by `mac` gives all 715 quartics.

If exactly one of the 12 extra coefficients is nonzero, it must multiply $`Y_j^3\partial_{Y_i}`$. Adding each $`Y_j^2Y_k\partial_{Y_i}`$ with three distinct indices separately to the 33 coordinates isolates its square. For each single cube, reproject after deleting singleton squares and singleton linear terms obtained by division by the cube coordinate. All three off-diagonal $`X`$ entries vanish in three rounds.

I used OpenAI Codex for these calculations. These are necessary-condition tests, with no formal verification or certificate.
