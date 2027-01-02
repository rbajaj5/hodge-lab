# Working note on adding the central section to many shifts

This secondary argument is kept for review. The results on the explicit triple and the general configurations do not depend on it.

This is a supplement to [the c-axis argument](exception.md). It uses the same definitions. Include the unshifted section $`t=0`$ and a finite number of shifts $`t-u_j`$. Suppose $`z,s,u_j`$ is regular for each shift and $`z,s,u_j,u_l`$ is regular for distinct shifts. Off $`z=s=0`$ assume projectively that $`q\ge j`$ has codimension at least $`j`$ for $`1\le j\le3`$ and $`q\ge4`$ is empty. As before require smooth integral sections.

**First row.** All degrees and orders interpolate. **Both rows** interpolate when all shifts lie in the span of two linear forms $`u,v`$ with $`z,s,u,v`$ regular. This includes any fixed finite number of general shifts from that span together with the central section. For this existence statement, apply the incidence count of the preceding argument where $`(u,v)\ne(0,0)`$. Each noncentral root costs one independent evaluation. A selected central root away from $`z=s=0`$ costs $`s=0`$, is simple and precludes any other multiple root. At $`u=v=0`$ only zero can be selected, with multiplicity at most one by regularity. The regular-sequence requirements are open and nonempty by taking general forms. Smoothness is open and attained at the central section. The second row in this two-dimensional span follows by the free-basis $`\partial_s`$ calculation, as all factors then belong to $`\mathbb C[u,v,t]`$.

For the first row, the cases $`d_0=0,1`$ work as for a pencil. The loci $`q\ge1,2`$ have the expected codimension. At the generic points of the curve $`z=s=0`$ only the central factor is active, so its single-factor calculation handles the extra height-two primes. For $`h=2,3`$, put $`U=U_1=t^r L`$ with $`D=\deg U`$. We show that the class of $`BQ`$ in $`C_h(U)`$ is zero when $`h=\min(d_0,3)`$ and $`2\le d_0\le5`$.

First the class is zero projectively. Outside the curve $`z=s=0`$ this follows immediately for $`h=3`$, and for $`h=2`$ it follows by the old expected-codimension and Hensel argument after localizing away from the curve. Along the curve at most one additional shift is active. After localization all other factors are units modulo $`f`$. Absorb them into $`T`$ and use the pencil proof with the central factor and that one shift. When the central factor is absent from $`U`$, the single-factor calculation on any active shift suffices. Thus the class belongs to $`H^0_{\mathfrak m}(C_h(U))`$ over the ordinary four-variable coefficient ring $`R`$.

## Torsion with a curve of exceptional directions

Let $`F_\bullet`$ be the Buchsbaum–Rim complex presenting $`C_h(U)`$, padded to length four, and write $`M=H_1(F_\bullet)`$. Its homologies have dimension at most two as they are supported on $`q\ge h+1`$. The dimension-shifting argument of the preceding proof shows that the end of $`H^0_{\mathfrak m}(C_h(U))`$ is at most the maximum of the ends of $`H^4_{\mathfrak m}(F_4)`$ and $`H^2_{\mathfrak m}(M)`$. Indeed only at the first step could the map from $`H^2_{\mathfrak m}(I_2)`$ to $`H^2_{\mathfrak m}(K_1)`$ fail to be onto, and its cokernel embeds in $`H^2_{\mathfrak m}(M)`$. The first bound is $`6D-7`$ or the module is zero.

It remains to bound $`H^2_{\mathfrak m}(M)`$. When $`r=0`$ it vanishes by the support bound away from the generic points of the curve. Otherwise let $`M_0`$ be the analogous first homology for $`t^r`$ alone. Write $`P`$ for projected multiplication by $`t^r`$ and $`A`$ for multiplication by $`L`$ on the six-dimensional free $`R`$-module $`R[t]/f`$. The new matrix is $`PA`$. Its determinant factor $`\det A`$ of degree $`6(D-r)`$ is nonzero and a unit at the generic points of every component of $`z=s=0`$, by regularity of each shift. There is a graded map

$$
M_0(-6(D-r))\longrightarrow M,\qquad v\longmapsto \mathrm{adj}(A)v.
$$

It sends cycles to cycles since $`PA\mathrm{adj}(A)=(\det A)P`$. To check boundaries let $`b=6-h`$ be the target rank. On the column space the second differential for $`P`$ is contraction by the exterior product of its $`b`$ rows. Thus

$$
\mathrm{adj}(A)\,\partial_2(P)
=\partial_2(PA)\,(\det A)\bigwedge^{b+1}(A^{-1}).
$$

This identity over the fraction field holds over $`R`$ since the rightmost matrix consists of complementary minors. It follows either by exterior contraction or by Laplace expansion. After inverting $`\det A`$ the map is an isomorphism. Its cokernel has dimension at most one since the only possible dimension-two support of $`M`$ is $`z=s=0`$. Its kernel has dimension at most two. Hence it induces a surjection on $`H^2_{\mathfrak m}`$ by the two exact sequences through its image.

Compute $`M_0`$ initially over the weighted polynomial ring $`\mathbb C[z,s]`$. All homologies there have finite length because $`t=0`$ can be a multiple root only at $`z=s=0`$. The end of this first homology is at most the largest shift in $`F_3(t^r)`$ minus eleven. Indeed $`H^0_{\mathfrak m}(H_1)`$ embeds in $`H^1_{\mathfrak m}(I_2)`$, which embeds in $`H^2_{\mathfrak m}(K_2)`$, a quotient of $`H^2_{\mathfrak m}(F_3)`$ by finite length of $`H_2`$. The third shifts are at most $`6r-1`$ for $`h=2`$ and $`5r`$ for $`h=3`$, by the exterior-power formula. Extend to $`R`$ by graded freeness. A graded composition series becomes a filtration by shifts of $`R/(z,s)`$ whose second local cohomology has end $`5+6-4=7`$ by the two-term Koszul resolution. Consequently

$$
\mathrm{end}H^2_{\mathfrak m}(M)
\le 6(D-r)+
\begin{cases}
6r-1-11+7 & h=2,\\
5r-11+7 & h=3
\end{cases}
\le 6D-5.
$$

The homogeneous class of $`BQ`$ has degree $`k-4\ge W-4\ge6D-4`$, so it vanishes. This proves the first row. For unrestricted span the second row also follows when $`d_0=0`$. The input map to powers one through five still has its expected codimension two, giving $`k\ge6W`$ by the previous input shift calculation. In $`C_3(U_5)`$ the class vanishes projectively since at most one extra factor is active along the curve, and one can use $`\partial_s g`$ after absorbing inactive factors into $`T`$. The same torsion bound is at most $`6D_5-5\le5W-5<k`$. For $`d_0\ge2`$ the second row is automatic. The second row at $`d_0=1`$ for extra shifts of unrestricted span is outside this supplement.
