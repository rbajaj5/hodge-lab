# Moving points and two independent contact shifts on a Fermat family

For [Benjamin Diamond's linear test](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-20987964) take the fixed branch

$$
f=a^6+b^6+c^6+d^6+e^6+bde(a^3+b^2c+a(d^2-e^2)/7).
$$

Let $`1+\beta^6+\gamma^6=0`$ with $`\beta\gamma\ne0`$. Use

$$
t=c,\quad N=(B,D,E)=(b-\beta a,d-\gamma a,e),\quad M=(N=0),\quad
p_\lambda=(\lambda,\beta\lambda,1,\gamma\lambda,0).
$$

Then $`f|_M=t^6`$, while $`ad`$ is nonzero at its sixfold root. Choose $`U=(t-u)(t-v)`$ with $`u,v`$ linear forms in $`N`$, possibly equal or zero. As in [the collinear argument](general.md), use $`H=U^6`$, order and weight equal to the exponent at each distinct factor, and arbitrary ordinary orders at any finite number of distinct $`p_\lambda`$. Only these valuations are imposed.

**Both rows interpolate in all degrees** under the tests below. They hold on a nonempty Zariski open set. In particular take $`\beta=1`$, any $`\gamma^6=-2`$, and any of

$$
U=t^2,\quad (t-B)^2,\quad (t-B)(t-D-E),\quad t(t-B).
$$

For each choice the admissible parameters include $`1,2`$ and all but finitely many $`\lambda`$. The parameters may also be restricted to the common cofinite set. This is an exclusion of configurations from the search for a rank increase.

## Tests and witnesses

From each marked point project by writing $`a=x+\lambda t`$, keeping $`N`$ fixed. Write $`f=t^6+F`$ with $`F=\sum_{j=0}^5 f_jt^j`$, and $`R=U^5\bmod f=\sum_{j=0}^5r_jt^j`$ using monic remainders. Require the following.

1. The selected sections are smooth. At both shifts the evaluations of $`f_t`$ are nonzero polynomials.
2. At $`N=(1,2,3)`$ the coefficient of $`x^5`$ in $`f`$ is nonzero and the 60 classes $`x^j,tx^j`$ for $`0\le j<30`$ are independent modulo $`(f,H)`$.
3. On $`E=x+2B+3D`$, for each $`0\le j\le3`$ the three coefficients of $`f\bmod (t-u)^j(t-v)^{3-j}`$ span degree 13 by homogeneous multiples. On that slice the three coefficients **$`r_2,r_4,r_5`$** span degree 17 by multiples.
4. On $`x=1`$ solve $`f_0=f_1=0`$ in $`D,E`$ as series in $`B`$ near zero. Require that the cubic term of $`f_2`$ be nonzero.

[The replay](family.py) and [output](family.json) use $`107`$ with $`\gamma=23`$ for the rank tests. Section partials span all 1,140 monomials of degree 17, hence have no projective common zero. Smooth hypersurface sections in projective three-space are integral since any components would intersect. The other ranks are 60, 105 and 171. Imposing $`H`$ first, then the quintic in $`x`$ with constant nonzero leading coefficient, gives the 60-dimensional basis $`x^r t^s`$ with $`r<5,s<12`$. On the slice, full spans imply that the respective triples have height three in four variables. Nonzero minors lift since the divisions only use units at the indicated reduction. The polynomial $`X^6+2`$ is Eisenstein at two, so the checks apply at all six conjugates.

For test 4 put $`A=1+\lambda t`$. Write $`f=t^6+\sum_{j=1}^6 s_j A^{6-j}+t\sum_{j=1}^5 z_j A^{5-j}`$ with coefficients homogeneous of normal degree $`j`$. Here $`z=b^3de`$, so $`z_1=\beta^3\gamma E`$. The Jacobian determinant of $`f_0,f_1`$ in $`D,E`$ at the origin is $`6\beta^3\gamma^6`$. On their common zero locus $`s_1=-\sum_{j\ge2}s_j`$ and $`\sum z_j=\lambda\sum_{j\ge2}(j-1)s_j`$. Thus $`E`$ starts in degree two and $`z_j`$ in degree at least $`j+1`$. The degree-two part of $`F`$ cancels by $`A^4-A^5+\lambda t A^4=0`$. For $`\beta=1`$ the script solves through degree three exactly in $`\mathbb Q[\gamma]/(\gamma^6+2)`$, giving

$$
F=-\tfrac{45}{4}\lambda^2 t^2(1+\lambda t)^3 B^3+O(B^4).
$$

All tests are open on the indicated parameter space (fix any equality pattern of the shifts being used). The witnesses give the claims including the cofinite assertion, since the excluded nonzero minors for a fixed line and shifts can fail at only finitely many slopes.

## Boundary reduction and row one

By [the collinear argument](general.md) only a point of order $`k-1`$ remains. Use it for the projection. Take $`g=fQ+HT`$ with $`\deg_t T<6`$, $`T\ne0`$, so $`\deg_t g\le1`$. Write $`n`$ for the largest other order. Test 2 gives $`k-n\ge29`$. Indeed otherwise $`g`$ has binary degree at most $`1+k-n\le29`$ and vanishes on every affine slice in a dense open set of $`N`$ by independence there. Put $`l=\max(0,n-3)`$. On $`x=1`$ the coefficients of $`T,Q\bmod f`$ have orders at least $`l,l+1`$ respectively when $`l>0`$. When $`l=0`$ only global membership is needed.

For row one write $`U=t^2-\sigma t+\pi`$ and $`f\bmod U=r+st`$. As in [the diagonal argument](diagonal.md), $`(r,s)`$ is a complete intersection. Indeed $`s`$ is nonzero by the independent linear parts of $`f_0,f_1`$, and $`r+su`$ is irreducible of larger degree. Modulo this pair $`f=UZ`$ and $`g=0`$ since $`U`$ divides it. At every associated prime of the pair, of height two, $`Z`$ is coprime to $`U`$ on the fiber by test 3. Cancelling the monic $`U`$ gives $`ZQ=-U^5T`$, so $`Q=0\bmod U`$ over this quotient by localization at the associated primes. Therefore the linear coefficient of $`adQ\bmod U`$ lies in $`(r,s)`$, the ideal of linear coefficients of multiples of $`f`$ modulo $`U`$. This gives a global constant-in-$`t`$ representative.

Locally start from $`ad(Q\bmod f)\bmod U`$ of order at least $`l+1`$. The independent linear parts of $`r,s`$ make them formal coordinates, so the linear coefficient can be removed with multipliers of order at least $`l`$ on $`(t-\sigma)f,f`$. The local constant still has order at least $`l`$. Constants representing zero are multiples of $`r(r+\sigma s)+\pi s^2`$ by the Koszul relation. Homogenize the Taylor terms of the difference multiplier through degree $`l-1`$ to degree $`k-16`$ using $`x`$. The bound $`k-n\ge29`$ suffices. This imposes all remaining point conditions.

## Row five and the normal orders

Write $`C=[t^5](a^3d^3Q\bmod f)`$ and $`I=(r_0,\ldots,r_5)`$. The [global minors argument](diagonal.md#the-fifth-row-at-bound-one) applies verbatim. Test 3 gives codimension at least three for the rank drop of

$$
M_{ij}=[t^{i+2}](Ht^j\bmod f),\qquad 0\le i<4,\quad 0\le j<6.
$$

Its kernel is generated by the alternating vectors of maximal minors, and $`MT=0`$ in coefficient notation. All entries lie in $`I`$ since $`U^5\mid H`$. Thus $`T`$, and by monic division $`Q`$, have coefficients in $`I^4`$, so $`C\in I`$. As there, each $`r_j`$ is the top coefficient of $`W_j=R\lfloor f/t^{j+1}\rfloor\bmod f`$ using the polynomial part. These represent zero in the required quotient.

Now suppose $`l>0`$. Complete at $`N=0`$ on $`x=1`$. The linear parts of $`r_4,r_5`$ are $`-f_0,-f_1`$ to first order. Pass to the quotient by $`r_4,r_5`$, a power series ring in $`B`$. In this quotient the orders of $`f_j`$ are at least

$$
(5,4,3,3,3,3).
$$

Here are details. If all $`f_j`$ start in order $`h\ge1`$, two or more substitutions $`t^6\mapsto-F`$ cost at least $`2h`$. In the first substitution of $`t^{10}`$ the two coefficients are $`-f_0,-f_1`$ and shifted terms cost at least $`h+1`$. Unreduced terms at these powers have orders at least five. Hence both $`f_0,f_1`$ have order at least $`\min(2h,h+1,5)`$. By test 4 and the cancellation through degree two, in formal coordinates $`f_0,f_1,B`$ every $`f_j`$ belongs to $`(f_0,f_1,B^3)`$. Applying the estimate for $`h=1,2,3`$ gives orders at least four for $`f_0,f_1`$. In $`r_4`$ the first shifted term involves a shift times $`f_1`$, giving the improvement to five for $`f_0`$.

Consequently $`f_2`$ has order exactly three. The coefficients $`r_0,\ldots,r_3`$ have order at least six and $`r_2`$ begins with $`f_2^2`$ to order six. For power two a single substitution costs at least seven, two substitutions at cost six require two copies of $`f_2`$ in reducing $`t^{10}`$, and three cost at least nine. Thus locally $`I=(r_2,r_4,r_5)`$.

## Differentiate before taking the quotient

Differentiate the four identities $`MT=0`$ twice with respect to $`f_1`$ at fixed $`f_0,B`$ **before** imposing $`r_4=r_5=0`$. The shifts can vary under this derivative. The [order calculation](costs.py) gives the following lower bounds in the quotient. The first two columns give row minima.

| Row $`i`$ | $`M`$ | $`M'`$ | $`M''`$ in columns 0 through 5 |
|---|---:|---:|---|
| 0 | 8 | 4 | 0, 1, 2, 3, 3, 4 |
| 1 | 7 | 3 | 0, 0, 1, 2, 3, 3 |
| 2 | 6 | 3 | 0, 0, 0, 1, 2, 3 |
| 3 | 6 | 2 | 0, 0, 0, 0, 1, 2 |

For reproducibility, a shift coefficient at distance $`j`$ from the leading term costs $`j`$ before differentiation, losing at most one per derivative down to zero. Use the orders just proved for the $`f_j`$, allow arbitrary derivatives of $`f_2,\ldots,f_5`$ of order zero, and use $`f_0'=0`$, $`f_1'=1`$. Apply the product rule at each monic substitution, retaining the minimum cost. The [full tables](costs.json) also give the quotient bounds below.

The first four columns of $`M''`$ are lower triangular modulo the maximal ideal with diagonal 2. Indeed two derivatives on $`F^2t^j\bmod f`$ give $`2(F')^2 t^j\bmod t^6`$ at the origin, and $`F'`$ starts with $`t`$. A term with one differentiated shift leaves $`t^{11+j}`$ before reduction and a single $`F'`$ then starts at power $`6+j`$, zero modulo $`t^6`$. Two differentiated shifts without a differentiated $`F`$ give zero there too.

Give columns the required gains $`b=(3,2,1,1,0,0)`$. The table says $`\mathrm{ord}(M''_{ij})+b_j\ge b_i`$. In $`M''T=-2M'T'-MT''`$ the right hand side has orders at least $`l+b_i`$, since the ambient derivatives of $`T`$ cost at most one order each. Columns four and five already satisfy the bounds on the left. On the first four columns, conjugate by dividing row $`i`$ by $`B^{b_i}`$ and multiplying column $`j`$ by $`B^{b_j}`$. The new matrix is integral with unchanged unit determinant. Thus $`T_j`$ has order at least $`l+b_j`$ in the quotient.

Finally $`Q=-\sum_j T_j\,\mathrm{quo}_t(Ht^j,f)`$. The remainders of these six quotients have coefficient orders at least $`(1,2,3,3,4,5)`$ by the same substitution, recording the quotient at each step. Multiplication by $`a^3d^3`$ and reduction cannot lower coefficient order. Hence $`C`$ has order at least $`l+4`$ modulo $`r_4,r_5`$.

## Lifting the correction

Divide $`C`$ by $`r_2`$ in the quotient. The multiplier has order at least $`l-2`$ and can be lifted with that order. In the ambient completion $`W_2`$ has order at least two since the linear part of $`R`$ uses only powers four and five. Its correction therefore has order at least $`l`$. The remaining top coefficient belongs to $`(r_4,r_5)`$ and has order at least $`l`$. These two formal coordinates give multipliers of order at least $`l-1`$, enough because $`W_4,W_5`$ vanish at the origin. This kills the top coefficient locally with the required orders.

For the homogeneous adjustment use the complete intersection argument of [the diagonal lift](diagonal.md#local-correction-and-homogeneous-lift), now with degrees $`8,6,5`$. The quotient by a regular linear form has last nonzero degree $`7+5+4=16`$. Thus degree 16 separates the marked local component from all others. Multiplying each redundant generator by a separator of degree 16 puts it in $`(r_2,r_4,r_5)`$ globally. The resulting relations and the Koszul relations generate the syzygies locally and have degrees at most 26. Adjust a global expression for $`C`$ by their multiples to match the local expression through order $`l-1`$. Homogenization is possible since $`k-5-26\ge l-1`$ by $`k-n\ge29`$. Subtracting the adjusted combination of the $`W_j`$ produces the desired degree-$`k`$ representative of $`t`$-degree at most four. This finishes the proof.
