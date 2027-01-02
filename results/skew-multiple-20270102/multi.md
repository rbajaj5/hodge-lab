# Several ordinary points with simultaneous higher contacts

Here is an all-degree exclusion for **any finite number of general collinear points**, including a general pair. The argument also gives a sufficient bound for points on several different lines. It uses [the one-point result](../skew-higher-20270102/proof.md) and [the auxiliary divisor criterion](../skew-linear-20270102/orders.md).

## Hypotheses for points on a line

Use distinct smooth integral hyperplane sections $`V(f,L_j)`$, weights $`(w_j,1)`$ on $`(f,L_j)`$ and orders $`1\le n_j\le w_j`$. Write

$$
 H=\prod L_j^{n_j},\qquad W=\deg H\ge24,\qquad
 U_i=\prod L_j^{\lfloor i n_j/6\rfloor},\qquad D_i=\deg U_i.
$$

Place distinct ordinary points off $`V(fH)`$ on a line $`M`$, with any nonnegative multiplicities. Choose a point $`p`$ of largest multiplicity $`m`$ and a second point $`q`$ of next largest multiplicity $`n`$. All remaining points have orders at most $`n`$. Impose the following hypotheses.

1. The one-point line criterion holds at $`p`$, so on each line through $`p`$ at most three branch intersections counted with full multiplicity lie on the selected hyperplanes.
2. The binary restrictions $`f|_M,H|_M`$ are coprime.
3. Set $`N=\max(6D_1,2D_5)`$. On some plane through $`M`$, take coordinates $`[t:u:s]`$ with $`p,q`$ the $`t,u`$ vertices and $`M=(s=0)`$. In the quotient

$$
 \mathbb C[t,u]/(f(t,u,1),H(t,u,1))
$$

require linear independence of the following $`2N`$ classes.

$$
 u^r,\quad t u^r\qquad(0\le r<N).
$$

Only the case $`k-m=1`$ uses hypothesis 3. The remaining cases allow arbitrary points and orders satisfying 1 and 2.

Then neither row gains rank in any degree. All arguments allow reducible inputs. For fixed contact orders and any fixed number of points these hypotheses hold simultaneously for all choices of the ordered pair of dominant points on a nonempty Zariski open set for the skew sextic, as shown below.

## Input bounds

Use $`g=fQ+HT`$ and $`\ell=k-5+i`$ as in the one-point proof. Multiples of $`f`$ interpolate directly. Assume $`f\nmid g`$, hence $`k\ge W`$. If $`k-m>6`$, the auxiliary divisor $`V(f)+mA`$ has degree less than $`k`$ for a general hyperplane $`A`$ through $`M`$ avoiding every component of $`g`$. It meets all contact and point orders. Write

$$
 d=k-m\in\{0,\ldots,6\},\qquad \delta=k-n.
$$

Put $`\rho=\mathrm{ord}_M(g)`$. In the normal filtration along $`M`$, the associated graded ring modulo $`f`$ is $`(\mathbb C[t,u]/(f|_M))[y_1,y_2,y_3]`$ with $`y_j`$ normal coordinates. Indeed the initial form of a multiple of $`f`$ is the product of the initial forms. By coprimality $`H|_M`$ acts injectively on this ring, so $`T`$ modulo $`f`$ has order at least $`\rho`$. Hence $`\rho\le k-W`$ since $`T`$ has degree $`k-W`$ and is nonzero modulo $`f`$. We may arrange $`Q,T\in I_M^\rho`$ by changing $`T`$ by a multiple of $`f`$, then cancelling $`f`$ in the normal filtration.

Any nonzero coefficient at normal degree $`\rho`$ is a binary form of degree $`k-\rho`$ with multiplicities at least $`(m_a-\rho)_+`$ at all marked points of orders $`m_a`$. Consequently

$$
 \sum_a (m_a-\rho)_+\le k-\rho,\qquad
 \sum_{a\ne p} (m_a-\rho)_+\le d,\qquad
 \delta\ge W-d.
$$

For $`d=1`$ we have the stronger bound $`\delta\ge N`$. Otherwise take a general plane through $`M`$ on which $`g`$ does not vanish identically. The plane independence condition is open, as detailed below. The multiplicities at $`p,q`$ force the powers of $`t,u`$ to be at most $`1,\delta`$ respectively. After setting $`s=1`$, this gives a nonzero linear combination of the tested classes in the ideal $`(f,H)`$, a contradiction.

## Preserving jets at the other points

Let $`t`$ be the coordinate along $`p`$, $`R`$ the polynomial ring in the four remaining variables and $`A_f=R[t]/(f)`$ with $`f`$ monic. Write $`U=U_i`$, $`D=D_i`$, $`h=d+i-1`$. The one-point proof gives a representative $`P_0`$ of $`BQ\bmod(f,U)`$ of $`t`$-degree below $`h`$. When $`h=0`$ this is zero and works at all points. For $`h\ge1`$, monic reduction allows us to suppose that the degree is also below six.

For $`1\le h\le5`$, project multiplication by $`U`$ modulo $`f`$ onto powers $`h`$ through five. In the notation of that proof the map is $`E(U)\to F_h`$. The polynomial coefficients of representatives of $`t`$-degree below $`h`$ congruent to zero modulo $`(f,U)`$ are generated locally at the projection of $`M`$ by global homogeneous elements of degrees at most

$$
 a=(7-h)D+h-1.
$$

Indeed they are the remainders of $`U`$ times elements of the kernel. The Buchsbaum–Rim term in degree two maps onto the kernel locally wherever multiplication by $`U`$ is invertible. Its largest shift is

$$
 (7-h)D+\sum_{r=h-1}^5r-\sum_{r=h}^5r=(7-h)D+h-1.
$$

Only local generation near the projection of $`M`$ is needed here. For $`h\ge6`$ simply use the six remainders of $`Ut^j`$, $`0\le j\le5`$, with $`a=D+5`$.

These local arguments need only a low representative from the one-point problem, coprimality on $`M`$ and the marked points off the branch. Secondary points may lie on the hyperplanes.

The line $`M`$ projects from $`p`$ to a point $`x`$ in $`\mathbb P^3`$. Multiplication by $`U`$ is invertible at $`x`$ by hypothesis 2. Hence these homogeneous zero-class representatives span the entire local module of low coefficients there. To kill any prescribed jets through order $`n-4`$ of the coefficients of $`P_0`$, it suffices that

$$
 \ell-a\ \ge\ n-4\qquad\Longleftrightarrow\qquad
 \delta\ge a+1-i.
$$

Indeed expand the desired correction in these local generators and lift each coefficient jet to a global form of its available degree by homogenizing the Taylor polynomial. This makes every coefficient of the new representative vanish at $`x`$ to order $`(n-3)_+`$. In ambient coordinates the representative belongs to $`I_M^{(n-3)_+}`$, which satisfies every other point order. The degree in $`t`$ still ensures the order at $`p`$.

- For $`i=1`$ and $`1\le d\le6`$ the threshold is $`(7-d)D_1+d-1`$. For $`d=1`$ use $`\delta\ge N`$. For $`2\le d\le6`$ use $`\delta\ge W-d`$, $`D_1\le W/6`$ and $`W\ge24`$.
- For $`i=5,d=1`$ the threshold is $`2D_5`$, again covered by $`\delta\ge N`$.
- For $`i=5,d\ge2`$ we give a direct correction below, avoiding any further numerical restriction.

## Two boundary cases

When $`d=0`$, $`g`$ is independent of $`t`$. Normalize $`L_j=t-l_j(x)`$ and put $`F_j(x)=f(x,l_j(x))`$. The integral section identifies $`F_j=0`$ with $`V(f,L_j)`$ by projection. The first derivative $`f_t(x,l_j)`$ is generically nonzero there. Otherwise the twofold-root locus would include the whole projected section, contrary to the codimension-two bound from the one-point proof. On $`V(f)`$ the pullback of $`F_j`$ therefore equals $`L_j`$ times a unit generically along this section. Factoring $`g`$ in $`R`$ shows that $`F_j^{n_j}\mid g`$. All partials then have contact order at least $`n_j-1`$, so $`P=0`$ works at all contacts and points for either row.

For $`i=5,d\ge2`$, take the monic remainder of $`BQ`$ modulo $`f`$. This preserves $`I_M^\rho`$ since the normal variables are independent of $`t`$. Its $`t`$-degree is at most five, within the allowed $`d+3`$. The other point orders are automatic if $`d\le3`$. Otherwise correct in successive normal degrees $`j\ge\rho`$ by multiples of $`f`$, preserving the order at $`p`$. For each normal monomial of degree $`j`$ the correction coefficient multiplying $`f`$ is a binary form of degree $`k-j-6`$ vanishing to order at least $`m-3-j`$ at $`p`$. At the remaining points the total required jet lengths are at most

$$
 \sum_{a\ne p}(m_a-3-j)_+\le d-3.
$$

If any are needed, $`j<\rho+d-3\le k-W+d-3`$, so $`m-3-j>0`$ and the degree after the fixed zero at $`p`$ is $`d-3`$. There is enough room to prescribe the other jets, because $`f|_M`$ is a unit there and a binary form of degree $`d-3`$ interpolates any jets of total length at most $`d-2`$. The higher normal terms of $`f`$ affect only later steps. This proves the claim.

## The plane test is open and attainable

Because $`f|_M,H|_M`$ are coprime, the plane complete intersection has no point at infinity $`s=0`$. Its homogeneous quotient by $`(f,H)`$ has $`s`$ as a nonzerodivisor. Independence in the affine quotient is therefore equivalent to independence after homogenizing the test monomials to a common degree $`N`$ in the graded quotient. The dimension of the degree-$`N`$ ideal part is constant by the two-form complete-intersection Hilbert series, so this is an open rank condition. In particular if it holds on one plane, it holds on a general plane through $`M`$. It is open in the frame and hyperplane parameters as well.

For the skew sextic specialize the plane to $`d=e=0`$ in catalogue coordinates, with $`(a,c,b)=(t,u,s)`$. Thus $`f=t^6+u^6+s^6`$. Specialize every contact form to $`t-s`$, so $`H=(t-s)^W`$. Their restrictions at infinity are coprime. Repetition here is used only to witness an open rank condition. At $`s=1`$ the quotient is

$$
 (\mathbb C[t]/(t-1)^W)[u]/(u^6+1+t^6).
$$

Separate the powers of $`u`$ modulo six. For a fixed remainder $`r`$ we need independence modulo $`(t-1)^W`$ of $`(1+t^6)^j`$ and $`t(1+t^6)^j`$ for $`0\le j\le\lfloor(N-1-r)/6\rfloor`$. Triangular expansion gives the distinct powers $`t^{6j},t^{6j+1}`$. Their number is at most $`2\lceil N/6\rceil\le W`$ since $`N\le5W/3`$ and $`W\ge24`$. The first as many derivatives at $`t=1`$ give a Vandermonde determinant in the distinct exponents, proving the independence.

For fixed finite point and contact lists, the parameter space of a line with marked distinct points and a list of hyperplanes is irreducible. One may include a plane through the line as another flag in that space. The preceding specialization shows each plane-test condition is nonempty open there, separately for every ordered pair. The one-point line conditions are nonempty open by the earlier skew calculation. Coprimality on $`M`$, avoiding the marked points and distinct smooth sections are also nonempty open. Their finite intersection is nonempty. This is a generic conclusion for each fixed order list. It does not certify the plane rank for a specific numerical configuration chosen without checking the hypotheses.

## A sufficient inequality for many projected directions

If the points are not collinear, the local correction step still works. Fix a dominant point $`p`$ satisfying the one-point line criterion. Suppose each line from $`p`$ to a remaining point misses all $`V(f,L_j)`$. Group the other points by their projected direction $`x`$ and write $`n_x`$ for the largest assigned order in the group. For $`h\ge1`$ the same proof suffices if

$$
 \ell-a\ge\sum_x(n_x-3)_+-1.
$$

Indeed one can interpolate jets of lengths $`b_x=(n_x-3)_+`$ in $`\mathbb P^3`$ in degree $`\sum b_x-1`$. At each active point multiply by powers of linear forms vanishing to the required orders at the others and invert their product modulo the jet there before homogenizing. This is only a sufficient inequality. It can be sharpened when the actual interpolation regularity of these projected fat points is smaller.

## Three noncollinear points

The same approach gives an all-degree exclusion for a general triple. Use $`p,q_2,q_3`$ in decreasing order of multiplicity, with $`m`$ at $`p`$ and $`m_j`$ at $`q_j`$. Keep $`W\ge24`$. Make the following assumptions.

- The one-point criterion holds at $`p`$. Each line $`M_j=pq_j`$ misses the contact sections.
- In the plane $`\Pi`$ of the triple every line through $`p`$ has selected branch multiplicity at most one. Equivalently the projected line $`\Lambda\subset\mathbb P^3`$ of this plane misses the locus $`q(x)\ge2`$ in the one-point proof.
- For $`d=1`$ use the plane independence test above on $`\Pi`$ with vertices $`p,q_2,q_3`$ in that order, and with the last two interchanged. Increase its length to

$$
 N'=\max(6D_1,\lceil 5D_5/2\rceil).
$$

These conditions hold on a nonempty open set. Indeed the locus $`q(x)\ge2`$ has codimension at least two by the one-point argument and a general projective line avoids it. The same Fermat plane specialization as above works for each ordered triple separately, since $`2\lceil N'/6\rceil\le W`$ for $`W\ge24`$. To see the bound, $`N'\le25W/12+1`$ so $`2\lceil N'/6\rceil\le25W/36+7/3`$. The earlier open-set argument applies with three ordered noncollinear points as the irreducible parameter space for the points.

The cases $`d>6`$ and $`d=0`$ have the same proofs as before. Write $`\delta_j=k-m_j`$. For each $`M_j`$ the binary argument gives $`\delta_j\ge W-d`$, improved to $`\delta_j\ge N'`$ for $`d=1`$ by varying a plane through $`M_j`$. Put $`\sigma=\mathrm{ord}_{\Pi}(g)`$. Use $`t,u,v`$ along the three vertices and $`y_1,y_2`$ transverse to $`\Pi`$. Denote the projected coordinate points of $`q_j`$ by $`x_j`$. For each $`M_j`$ and for $`\Pi`$ the restrictions of $`f,H`$ are coprime, since a common curve on $`\Pi`$ would meet $`M_j`$. Reduce $`T`$ modulo the monic $`f`$ in $`t`$ once and for all. For each of these subspaces the normal filtration argument puts $`T`$ modulo $`f`$ in the corresponding normal ideal power to the order of $`g`$. Monic reduction preserves each of those powers as the normal variables exclude $`t`$. Thus $`T`$ and then $`Q`$ belong simultaneously to all three powers. In particular their coefficients in $`t`$ have order at least $`(m_j-d)_+`$ at $`x_j`$, since $`\mathrm{ord}_{M_j}(g)\ge m_j-d`$.

The degree of $`T`$ is $`k-W`$, so the degree in $`y_1,y_2`$ of every monomial of $`T`$ is at least $`m_2+m_3-k+W-2d`$. Indeed the two point bounds on its projected coefficients count each $`y`$ twice and $`u,v`$ once. For $`d=6`$ the pairwise bounds give $`\delta_j\ge W-6>6`$, so $`p`$ is the unique largest point. Let $`D_0`$ be the divisor of the nonzero monic remainder of $`H`$ modulo $`f`$, with degree $`W`$, all contact orders and order at least $`W-5`$ at $`p`$. For a general hyperplane $`A`$ through the triple use the auxiliary divisor

$$
 (1-\varepsilon)V(f)+(m-\varepsilon(W-5))A+\varepsilon D_0.
$$

Its degree is $`6+m-\varepsilon=k-\varepsilon`$. Small positive rational $`\varepsilon`$ preserves all orders, keeps every coefficient on a component of $`g`$ strictly below its multiplicity and gives the result.

Henceforth $`d<6`$, so $`g`$ is the monic remainder of $`HT`$. Thus $`\sigma\ge m_2+m_3-k+W-2d`$.

For $`d=1`$ there is a stronger estimate

$$
 \sigma\ge m_2+m_3-k+N'-1.
$$

A nonzero coefficient of $`g`$ in normal degree $`\sigma`$ is homogeneous of degree $`b=k-\sigma`$ on $`\Pi`$, with powers in $`t,u,v`$ at most $`1,\delta_2,\delta_3`$. It belongs to $`(f|_\Pi,H|_\Pi)`$ by the simultaneous normal reduction. In the chart $`v=1`$ it is divisible by $`u^{\max(0,b-1-\delta_3)}`$, a unit in the plane quotient since $`M_3`$ misses the contacts. Removing this factor leaves a nonzero form of $`t`$-degree at most one and $`u`$-degree at most $`\delta_2+\delta_3-b+1`$. Plane independence proves the estimate.

### Correcting in two projected directions

For $`1\le h\le5`$ use the low representative $`P_0`$ as before. Put $`b_j=(m_j-3)_+`$, $`a=(7-h)D+h-1`$, $`L=\ell-a`$. We need only consider $`b_2,b_3>0`$, as a single active direction was handled above. Set

$$
 r=\max(0,b_2+b_3-L-1)
   =\max(0,m_2+m_3-k+a-i-2).
$$

In the cases $`i=1,d=1,\ldots,5`$ and $`i=5,d=1`$, the preceding inequalities imply $`\sigma\ge r`$. For $`d=1`$ use $`N'-1\ge a-i-2`$. For $`2\le d\le5`$ use $`W-2d\ge (7-d)D_1+d-4`$. We also have $`L\ge b_j-1`$ by the earlier individual bounds.

First make $`P_0`$ vanish to order $`r`$ along $`\Lambda`$, meaning that its coefficients all have that order. This is vacuous for $`r=0`$. Write $`P_0=BQ-UA`$ modulo $`f`$. On the order-$`r`$ thickening of $`\Lambda`$, $`A`$ belongs to the kernel of projected multiplication because $`BQ`$ vanishes there. The projection $`E(U)\to F_h`$ is surjective along $`\Lambda`$ by the second hypothesis. Its Buchsbaum–Rim resolution is therefore locally split there and stays exact on every thickening. On the thickening the kernel section lifts to the degree-two term $`B_2(\ell)`$, provided

$$
 \ell-r+1\ge a_3-1,\qquad a_3=(8-h)D+h-3,
$$

when the degree-three term exists. Indeed $`a_3`$ is the largest shift in $`B_3`$. The successive layers of the thickening are sums of $`\mathcal O_\Lambda(-j)`$ for $`0\le j<r`$, so $`H^1(B_3(\ell))`$ on it vanishes. The same follows for every quotient of $`B_3(\ell)`$ by dimension one. Thus the kernel section lifts. Each section of a twisted line bundle on this thickening lifts to $`\mathbb P^3`$ by expanding in the two normal variables, so we may subtract the lifted kernel element from $`A`$. This changes the low representative by a zero-class representative and imposes the desired order $`r`$.

For $`h=1`$ the degree-three term is absent. Otherwise the displayed bound when $`r>0`$ reads $`\delta_2+\delta_3\ge a+a_3-2i+1`$. For $`i=5,d=1`$ this is $`5D_5-3`$, covered by $`2N'`$. For $`i=1,d=2,\dots,5`$ use $`2(W-d)\ge (15-2d)D_1+2d-5`$.

Now at $`x_j`$ use the same local zero-class generators as before. A local right inverse exists, so the desired coefficient jets of lengths $`b_j`$ can themselves be taken to vanish to order $`r`$ along $`\Lambda`$. These jets lift simultaneously to global polynomials of any degree $`l\ge L`$. In fact a monomial witnessing overlap of the two prescriptions would have exponents of $`u,v`$ at least $`l-b_2+1,l-b_3+1`$, with $`y`$-degree at least $`r`$. Their sum is at least $`2l-b_2-b_3+2+r>l`$. Thus the prescribed monomials are disjoint, and the individual bounds $`l\ge b_j-1`$ suffice. This completes these rows.

### Second row with $`2\le d\le5`$

Take $`P_0`$ the monic remainder of $`BQ`$. At each projected point $`x_j`$ its coefficients have order at least $`(m_j-d)_+`$, and they have order at least $`\sigma`$ along $`\Lambda`$. We correct by $`fV`$ preserving the order at $`p`$. At each $`q_j`$ on the affine chart with the corresponding coordinate $`u`$ or $`v`$ set to one, prescribe the Taylor jet of $`-P_0/f`$ through order $`b_j-1`$ where $`b_j=(m_j-3)_+`$. This operation preserves the stated coefficient and line orders since $`f`$ is a unit there. Only powers $`t^e`$ with $`0\le e\le d-4`$ can occur in these jets. If $`d\le3`$ nothing further is needed.

The coefficient of $`t^e`$ in $`V`$ has degree $`l=k-6-e`$ and requires projected jet lengths $`(b_j-e)_+`$. The individual degrees suffice since $`\delta_j\ge W-d`$. If both lengths are positive the preceding monomial argument works, because

$$
 (b_2-e)+(b_3-e)-l-1=m_2+m_3-k-e-1\le\sigma .
$$

Thus $`V`$ exists, and $`\deg_t(fV)\le d+2`$ keeps the point condition at $`p`$. This completes the all-degree exclusion for the general triple.
