# Projection from the oblique point

Keep $`p=(0,0,1,0,0)`$ and $`q=(1,0,1,0,\mathrm i)`$ in $`(a,b,c,d,e)`$ coordinates. For the reverse projection use

$$
 t=c,\quad x=c-a,\quad E=e-\mathrm i a,\quad
 N=(b,d,E),\quad R=\mathbb C[x,b,d,E],\quad u=b+d.
$$

Thus $`q`$ is the $`t`$-vertex and $`p`$ has $`t=x=1,N=0`$. Set $`H=t^h(t-u)^{12-h}`$ for $`h=0,6,12`$, and $`U_i=H^{i/6}`$ for $`i=1,5`$. The branch polynomial $`f`$ is monic of degree six in $`t`$, with $`f(t,x,0)=t^6`$. Let the input $`g=fQ+HT`$ have degree $`k`$, with multiplicities at least $`m,n`$ at $`p,q`$. Put $`d_0=k-m`$, $`\delta=k-n`$. **Here $`\delta=1`$**, so $`g`$ is linear or constant in $`t`$. Assume $`g\ne0`$. In particular $`f\nmid g`$.

## Three rank checks

[reverse.py](reverse.py) reads the pinned instance, clears the factor seven and uses $`101`$ with $`\mathrm i=10`$. [reverse.json](reverse.json) records the matrix dimensions. All full ranks lift by a nonzero minor. Monic divisions below only use leading coefficients that are units in this reduction.

1. **Input degree.** Set $`N=(1,2,3)`$ and reduce $`x^j,tx^j`$ for $`0\le j<30`$ modulo $`(f,H)`$. These 60 classes are independent in all three cases. Indeed $`f`$ has degree five in $`x`$ with leading coefficient $`-6\mathrm i^5 E`$ and $`H`$ is monic of degree twelve in $`t`$ independent of $`x`$. Thus the quotient has basis $`x^r t^s`$, $`r<5,s<12`$, for every $`E\ne0`$, by first taking the quotient by $`H`$. Independence holds for a dense open set of $`N`$. Since the total line degree is at most $`d_0+1`$, if $`d_0<29`$ the restrictions of $`g`$ to these planes would be identically zero. Hence **$`d_0\ge29`$**.
2. **Triple incidence.** For $`j=0,1,2,3`$ divide $`f`$ by $`t^j(t-u)^{3-j}`$. On $`E=x+2b+3d`$ the three remainder coefficients generate all 105 monomials of degree 13 in $`x,b,d`$ for each $`j`$. Their original ideal in $`R`$ has height three, since adding one linear form gives height four. In particular the locus where $`\deg\gcd(f,H)\ge3`$ on a fiber has codimension at least three. This includes the collision $`u=0`$.
3. **Output in row five.** Write $`r_j=[t^j](U_5\bmod f)`$. On the same linear slice $`r_3,r_4,r_5`$ generate all 153 monomials of degree 16. Thus these forms of degrees $`7,6,5`$ form a regular sequence in $`R`$.

The exploratory checks also used Gröbner bases for the two height calculations and a second plane $`N=(3,5,7)`$ for the input bound. The saved replay uses only the full ranks above.

## Row one

Write $`U=U_1=t^2-\sigma t+\pi`$ and $`f\bmod U=r+s t`$. In $`R[t]/U`$, the possible top coefficients of multiples of $`f`$ form $`(s,r+\sigma s)=(r,s)`$. This ideal has height two. Indeed $`r,s`$ generate the same ideal as $`s`$ and $`f`$ evaluated at one of the roots of $`U`$. That evaluation is irreducible by the smooth section hypothesis and has degree six. The nonzero $`s`$ has degree five.

Modulo $`(r,s)`$ we have $`f=UZ`$ for a monic quartic $`Z`$, and $`U\mid g`$. Thus $`g=0`$ there by its degree in $`t`$. Cancel the monic $`U`$ in $`0=UZQ+HT`$ to see $`U\mid ZQ`$. At any associated prime of $`R/(r,s)`$, necessarily of height two by complete intersection, $`Z`$ is coprime to $`U`$ on the residue fiber by triple incidence. Their resultant is a unit there. Hence $`Q\bmod U`$ vanishes modulo $`(r,s)`$ after localization at all associated primes, and therefore globally. In particular $`BQ`$ for $`B=ad`$ admits a homogeneous representative $`P_0\in R`$ modulo $`(f,U)`$, of degree $`\ell=k-4`$.

We adjust $`P_0`$ at $`p`$. On $`x=1`$ complete in $`N`$. The function $`f_E`$ is invertible modulo $`U`$ since at $`N=0`$ it is $`6\mathrm i^5(t-1)^5`$ and $`U=t^2`$. Differentiating at fixed $`t,x,b,d`$ gives

$$
 BQ\equiv B g_E/f_E\pmod{(f,U)}.
$$

The coefficients of $`g`$ have $`N`$-order at least $`m-1`$ since $`g`$ is linear in $`t`$ and vanishes to order $`m`$ at $`p`$. The local representative on the right modulo $`U`$ has both coefficients of order at least $`m-2`$.

Here $`r`$ has initial form $`-6\mathrm i E`$. The initial quadratic of $`s+5r`$ reduces to $`(8\mathrm i/7)bd`$ modulo $`E`$. Indeed the terms of $`f`$ through normal degree two, ignoring quadratic multiples of $`E`$, are

$$
 t^6+6\mathrm i(t-1)^5E+(8\mathrm i/7)(t-1)^4bd.
$$

Reduction of $`t^6`$ modulo $`U`$ has coefficients of order at least five. The two displayed initial forms are a regular sequence. Thus a top coefficient of order at least $`m-2`$ in $`(r,s)`$ can be written $`rA+(s+5r)C`$ with $`A,C`$ of orders at least $`m-3,m-4`$. To see this, cancel any lower-order leading relation using the Koszul relation of the initial forms lifted to the actual pair, raising its minimum order until the bound holds. Since $`tf`$ has top coefficient $`r+\sigma s`$ modulo $`U`$, we can subtract a multiple of $`f`$ with coefficients of order at least $`m-4`$ to kill this top coefficient. The resulting local constant representative has order at least $`m-3`$.

The constant representatives of zero are precisely multiples of $`J=r(r+\sigma s)+\pi s^2`$. Indeed a linear multiplier of $`f`$ must annihilate the top row $`(s,r+\sigma s)`$, whose syzygy is generated by the Koszul relation as $`r,s`$ are regular. The degree of $`J`$ is twelve and its local order is two. Thus the difference between $`P_0`$ and the local representative is $`J`$ times a local series. Homogenize its Taylor polynomial through degree $`m-6`$ using $`x`$, to degree $`\ell-12=k-16`$, possible by $`d_0\ge29`$. A negative jet cutoff means zero. Subtract $`J`$ times this polynomial from $`P_0`$. The result has order at least $`m-3`$ at $`p`$, remains independent of $`t`$ and therefore meets the order $`n-3`$ at $`q`$.

## Global representative in row five

Let $`A=R[t]/f`$ and $`I=(r_0,\ldots,r_5)`$ from check 3. Reduce $`T`$ modulo $`f`$ and change $`Q`$ accordingly. This leaves $`BQ\bmod(f,U_5)`$ unchanged. Multiplication by $`H`$ in $`A`$, projected onto powers $`2,\ldots,5`$, gives a $`4\times6`$ matrix over $`R`$. The vector of coefficients of $`T`$ lies in its kernel. The map is onto on fibers where $`\deg\gcd(H,f)\le2`$ since constants and linear polynomials span the quotient by such a gcd. Hence its maximal minors have the expected grade three by check 2, or generate the unit ideal. Thus the kernel is generated by the alternating vectors of four-row minors on each five-column subset.

Here is the short exactness argument for this size. For the matrix $`M`$ assemble the signed complementary four-row minors into a skew matrix $`D`$ of size six using the exterior product orientation. Laplace expansion gives $`MD=DM^\top=0`$. Wherever a maximal minor is invertible, elementary basis changes reduce $`M`$ to a projection and $`D`$ to the complementary invertible two-by-two skew block up to a unit, giving exactness at both middle terms of the complex with maps $`M^\top,D,M`$. Globally $`\ker D`$ equals the image of $`M^\top`$ because the unique solution over the fraction field has no pole at any height-one prime and $`R`$ is factorial. Thus the cokernel of $`D`$ has a free resolution of length at most two. No prime of height at least three is associated to it by the depth lemma. The possible homology $`\ker M/\mathrm{im}\, D`$ is a submodule supported in that higher codimension, so is zero.

Since $`U_5\mid H`$, every matrix entry is in $`I`$. It follows that all coefficients of $`T`$ belong to $`I^4`$.

Monic division gives $`Q`$ as the negative quotient of $`HT`$ by $`f`$ since $`\deg_t g\le1`$. Thus $`Q`$ also has coefficients in $`I^4`$. In particular $`[t^5](BQ\bmod f)\in I`$ for $`B=a^3d^3`$. The ideal of top coefficients of multiples of $`U_5`$ in $`A`$ is exactly $`I`$, because the pairing given by the coefficient of $`t^5`$ on products of basis powers has zeros below total power five and ones at total power five. This yields a global representative of degree $`k`$ with $`t`$-degree at most four. Imposing the extra jets at $`p`$ needs the separate local argument.
