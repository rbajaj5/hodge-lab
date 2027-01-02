# The exceptional c-axis in Diamond's divisor test

Use the notation of the earlier Hodge Lab result on [projected multiplication](../skew-higher-20270102/proof.md), based on [Diamond's linear test](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-20987964). The point is now the c-axis. Write $`t=c`$ and

$$
f=t^6+zt+s,\quad z=b^3de,\quad s=f|_{c=0}\in R=\mathbb C[a,b,d,e].
$$

The coefficients $`z,s`$ are coprime. Denote the ordinary order by $`m`$ and set $`d_0=k-m`$. As before prescribe weights $`(w_j,1)`$ over the smooth integral sections $`f=L_j=0`$, where $`L_j`$ are distinct and monic in $`t`$, with positive input orders $`n_j\le w_j`$. Use $`H=\prod L_j^{n_j}`$, $`U_i=\prod L_j^{\lfloor i n_j/6\rfloor}`$, $`W=\deg H`$, $`D_i=\deg U_i`$.

Two configurations **always interpolate in both rows** for all degrees and all such orders.

1. Take a pencil $`L_j=t-\alpha_j u`$ with a linear form $`u\in R`$ such that $`z,s,u`$ is a regular sequence. Use any finite set of distinct real numbers $`\alpha_j`$, including zero if desired. More generally the numbers can be complex if no three distinct selected points on $`v=x^6`$ are collinear and no tangent at one of them contains another. This includes simultaneous contacts at the section $`t=0`$ of Diamond's page 17 and arbitrarily many other sections.
2. Take any fixed finite number of general shifts $`L_j=t-u_j`$ with $`u_j`$ linear forms in $`R`$. Explicit incidence conditions are given below.

**Explicit pencil.** Take $`u=a`$ and any finite selection of distinct $`\alpha_j\in[-1,1]`$. Modulo $`a`$, $`z=b^3de`$ and $`s=b^6+d^6+e^6`$ are coprime, as required. On $`t=\alpha_j a`$, normalize the maximum coordinate modulus in $`(a,b,d,e)`$ to one. At a coordinate attaining it the pure sixth powers contribute a derivative of modulus at least six, since $`1+\alpha_j^6\ge1`$. The mixed derivative has modulus at most $`3+1+2/7`$ for $`a`$, $`1+3+2/7`$ for $`b`$, and $`1+1+4/7`$ for $`d,e`$. Hence every such section is smooth and therefore integral.

These configurations have lines where **all six** intersection multiplicities are selected. For a single shift such lines already occur over $`z=s=u_j=0`$ in $`\mathbb P^3`$. The old bound of three on each line is therefore unavailable. These exclusions concern the two specified rows, without a claim of solving the target.

## Algebra used in both cases

The previous reduction gives $`g=fQ+HT`$ with $`\deg_t g\le d_0`$ and asks that $`BQ`$ be represented by terms of $`t`$-degree $`<d_0+i-1`$ modulo $`(f,U_i)`$. Here $`B=ad`$ or $`a^3d^3`$, independent of $`t`$. Let $`C_h(U)`$ be the corresponding cokernel of multiplication by $`U`$ modulo $`f`$, with target powers $`t^h,\ldots,t^5`$. Work with homogeneous pieces, allowing the coefficient ring to have positive weights. As in the earlier proof, the support is where $`\deg\gcd(f,U)>h`$ on the fiber. A zero input or $`f\mid g`$ is immediate. For nonzero $`g`$ we have $`d_0\ge0`$. The first row needs work only for $`0\le d_0\le5`$, the second only for $`d_0=0,1`$.

**A torsion bound.** Over a weighted polynomial ring $`A`$ of dimension $`N`$ and maximal homogeneous ideal $`\mathfrak m`$, consider a free complex $`F_N\to\cdots\to F_0`$ whose homology in every positive position has dimension at most one. Then $`H^0_{\mathfrak m}(\mathrm{coker}(F_1\to F_0))`$ is a subquotient of $`H^N_{\mathfrak m}(F_N)`$. Indeed write $`I_j`$ and $`K_j`$ for image and kernel of the differential out of $`F_j`$. The sequences for the images, and vanishing below $`N`$ on the free terms, give the first step into $`H^1_{\mathfrak m}(I_1)`$ and injections
$`H^j_{\mathfrak m}(I_j)\to H^{j+1}_{\mathfrak m}(K_j)`$ for $`1\le j<N`$. At each step $`H^{j+1}_{\mathfrak m}(I_{j+1})`$ surjects onto $`H^{j+1}_{\mathfrak m}(K_j)`$ because $`K_j/I_{j+1}`$ has dimension at most one. The last step uses $`F_N\to I_N`$. The end degree is bounded by the largest shift in $`F_N`$ minus the sum of the variable weights, by the Laurent monomial description of top local cohomology.

Apply this to the Buchsbaum–Rim complex of the previous proof, with $`N=h+1`$. Its positive homologies are supported on the maximal-minor locus, since outside it the map splits onto its target. For $`D=\deg U`$ the bounds needed here are

| $`h`$ | variable weights | largest last shift | upper end degree of torsion |
|---|---|---|---|
| 1 | $`5,6`$ | $`6D`$ | $`6D-11`$ |
| 2 | $`5,6,1`$ | $`6D-1`$ | $`6D-13`$ |
| 3 | $`1,1,1,1`$ | $`6D-3`$ | $`6D-7`$ |

If the support of the cokernel has dimension zero the bound applies to the entire cokernel.

**One factor, with the others absorbed into the multiplier.** Suppose $`L=t-u`$ occurs to power $`n`$ in $`H`$. The identity $`g=fQ+L^n T'`$ follows by absorbing all other factors into $`T'`$. Work first over the polynomial ring $`A=\mathbb C[z,s,u]`$ when $`z,s,u`$ is regular. For $`u=0`$ use $`A=\mathbb C[z,s]`$ instead. The ambient coefficient ring is graded free over $`A`$ by lifting a homogeneous vector space basis modulo its parameters and comparing regular-sequence Hilbert series, as on Diamond's p. 17. In each basis component, if $`\deg_t g\le5`$, every nonzero $`Q`$ component has weighted degree at least $`n-6`$. Indeed a component of $`g`$ in weight below $`n`$ would be a multiple of monic $`f`$ and would vanish, with its $`Q`$ component.

Let $`r=\lfloor n/6\rfloor`$. When $`u\ne0`$ the universal $`C_2(L^r)`$ is supported only at the origin. A triple root of $`t^6+zt+s`$ forces that root and both coefficients to vanish, and a root of $`L`$ then forces $`u=0`$. Its end degree $`6r-13`$ is below $`n-6`$. Thus $`Q`$ maps to zero in $`C_2(L^r)`$. For the unshifted $`L=t`$ the universal $`C_1(t^r)`$ is supported only at $`z=s=0`$ and $`6r-11<n-6`$, giving vanishing already in $`C_1`$. The case $`r=0`$ is immediate. For row five, formal differentiation by $`s`$ in each basis component gives $`\partial_s g\equiv Q\bmod(f,L^n)`$ and does not raise $`t`$-degree. This is a coefficientwise operation on a free module, used only for factors independent of $`s`$.

## A whole pencil including the unshifted section

Expand all coefficients in the same free basis over $`A=\mathbb C[z,s,u]`$. Then $`f,H`$ belong to $`A[t]`$, so all input identities and low-power conditions split by basis component. Row five follows directly from $`\partial_s g`$, since all of $`H`$ is independent of $`s`$. For row one it suffices to represent $`Q`$ before multiplying by $`B`$.

Let $`q`$ be the sum of the full multiplicities of the distinct selected roots of the fiber sextic. At $`u\ne0`$ scale $`t=u x`$. Selected roots are points where $`x^6`$ equals the affine function $`-zx/u^5-s/u^6`$. Away from $`z=s=0`$ no root has multiplicity at least three. Two distinct selected roots or one selected double root determine the affine function, so $`q\ge2`$ has codimension at least two. The hypotheses on the $`\alpha_j`$ imply $`q\le2`$ here, by strict convexity for real parameters. At $`u=0`$ the only possible selected root is zero, and it is multiple only at $`z=s=0`$. Thus $`q\ge3`$ occurs only on $`z=s=0`$, and $`q\ge1`$ has codimension at least one.

For $`d_0=0,1`$ the Buchsbaum–Rim complex for $`C_{d_0}(U_1)`$ is exact in positive degrees by the expected codimension. Its associated primes have height $`d_0+1`$. Where $`q=d_0+1`$ the low-power Hensel argument of the previous proof applies unchanged, since $`U_1^6\mid H`$. At the remaining possible height-two prime $`(z,s)`$, only $`L=t`$ can meet the fiber. All shifted factors are units modulo $`f`$ after localization by the unit resultant. The single-factor calculation for $`C_1(t^r)`$ above applies.

For $`2\le d_0\le5`$, use $`C_2(U_1)`$. Its support is contained in $`z=s=0`$, and away from the origin the same unshifted calculation kills $`Q`$ there. Hence the class lies in homogeneous torsion. Its nonzero component degrees are at least $`W-6`$ by the same monic argument applied to $`H`$ in place of $`L^n`$. Since $`W-6\ge6D_1-6>6D_1-13`$, the torsion bound kills the class. Reassemble the basis components and multiply by $`B`$.

## Arbitrarily many general shifts at the same vertex

Work now in the original four variables with ordinary grading. Assume the $`q\ge j`$ loci have affine codimension at least $`j`$ for $`j=1,2,3`$. Assume projectively $`q\ge4`$ occurs only on $`z=s=0`$ with exactly one $`u_j=0`$, and that $`z,s,u_j`$ is regular for each $`j`$.

These conditions hold on a dense open set of shifts. Outside $`z=s=0`$ the fiber has at most one multiple root, of multiplicity two. Indeed a nonzero multiple root $`\tau`$ gives $`z=-6\tau^5`$ and $`s=5\tau^6`$, determining $`\tau`$ uniquely. The multiple-root locus is a proper closed subset of dimension at most two in $`\mathbb P^3`$. For any fixed base point and distinct selected roots, each selected root costs one independent linear equation on a different shift, with finitely many assignments. On the simple-root locus $`q\ge j`$ requires $`j`$ such equations. On the double-root locus it requires at least $`j-1`$. Thus for general shifts both have dimension at most $`3-j`$. The curve $`z=s=0`$ meets a general shift in finitely many points and no two general shifts there vanish together. This proves the incidence conditions. Smoothness of the sections is also open and attained at $`t=0`$.

For row one and $`d_0\le2`$, the expected codimension gives the same associated-prime reduction. Where $`q=d_0+1`$ use the earlier low-power proof. The only extra case is $`d_0=2`$ at a sixfold point with one selected shift. All other factors are units modulo $`f`$ locally. The single-factor $`C_2`$ calculation kills the class.

For row one and $`3\le d_0\le5`$, $`C_3(U_1)`$ has support of dimension at most one. At each projective point of the support the single-factor $`C_2`$ calculation applies, so $`BQ`$ represents homogeneous torsion in $`C_3`$. Its degree $`k-4\ge W-4\ge6D_1-4`$ exceeds the end bound.

For row five and $`d_0\le1`$, the input Buchsbaum–Rim calculation of the previous proof still applies, since it only needs $`q\ge d_0+2`$ of codimension at least $`d_0+2`$. Thus $`k\ge5W-4`$. In $`C_3(U_5)`$ the single-factor $`\partial_s g`$ calculation kills the class at every projective support point since $`B`$ is independent of $`t`$ and $`d_0\le1`$. Again the class is homogeneous torsion, and $`k\ge5W-4>6D_5-7`$ finishes.

These arguments extend the special unshifted section on p. 17 of Diamond's January note and reuse the earlier projected multiplication proof. They do not treat every special collection of shifts or additional ordinary points.
