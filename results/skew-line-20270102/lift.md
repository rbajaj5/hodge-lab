# Lifting row five from the oblique point

Continue [the reverse projection](reverse.md). Use $`\delta=1`$, $`x=c-a`$, $`t=c`$ and $`B=(t-x)^3d^3`$. In particular $`d_0=k-m\ge29`$ for a nonzero input. Write $`f=t^6+F`$, $`F=\sum_{j=0}^5 f_jt^j`$ and

$$
R_*=\sum_{j=0}^5r_j t^j=U^5\bmod f,\quad
C=[t^5](BQ\bmod f),\qquad I=(r_0,\ldots,r_5).
$$

We know $`C\in I`$ globally. We must cancel it without introducing terms of order below $`m-3`$ at $`p`$. All local calculations are on $`x=1`$ in the power series ring $`\mathcal O`$ in $`N=(b,d,E)`$ at the origin. Order means ordinary order there, or its quotient filtration when indicated. The point $`p`$ has $`t=1`$. It suffices to retain order $`m-3`$ coefficientwise. Negative lower bounds are vacuous. For $`m\le3`$ use the global representative directly.

By [the double degree bound](line.md), $`T=\sum T_jt^j`$ has coefficient orders at least $`l=m-3`$, and $`BQ\bmod f`$ has orders at least $`m+1`$. We construct a local correction, then show how to realize its required Taylor terms globally.

## Three local generators

Let $`S=r_4`$, $`Z=r_5+5r_4`$ on this chart. Write $`U^5=t^{10-h}(t-u)^h`$ with $`h=0,5,10`$ and $`u=b+d`$. Monic reduction gives

$$
R_* \equiv (-t^4 F\bmod t^6)\pmod{N^2}.
$$

The linear part of $`F`$ is $`6\mathrm i(t-1)^5 E`$. Modulo $`E`$, the quadratic part is $`(8\mathrm i/7)(t-1)^4bd`$. In reducing $`U^5`$, the shifted terms of normal degree one contain $`t^9`$, so do not change the linear part of the remainder. They contribute only multiples of $`E`$ in degree two. Thus $`S`$ has initial form $`6\mathrm i E`$ and $`Z`$ has initial quadratic $`-(8\mathrm i/7)bd`$ modulo $`E`$. These are a regular sequence. Successive quotienting by elements with nonzero-divisor initial forms gives

$$
\mathrm{gr}(\mathcal O/(S,Z))=\mathbb C[b,d]/(bd).
$$

In this graded ring $`u`$ and $`J=b^6+d^6`$ are nonzero divisors.

Work now modulo $`S,Z`$. Write $`c_j=(-1)^j\binom hj`$, with out-of-range terms zero. In this quotient $`E,bd`$ have order at least five, or six for $`h=0`$. Indeed $`F`$ is a combination of $`E,bd,J`$, and the two equations $`r_4=r_5=0`$ have an invertible coefficient matrix on $`E,bd`$ at the origin from the calculation above. With $`E,bd,J`$ formally suppressed the only terms in those equations are $`c_6 u^6,c_5 u^5`$. This calculation uses $`bd`$ as a named product throughout, including in the mixed term of $`f`$.

For $`h>0`$, $`f_j`$ have order at least five, and the equations give

$$
 f_1=c_5u^5+O(N^6),\qquad
 f_0=(c_6-c_1c_5)u^6+O(N^7).
$$

Assign temporary weights one to $`t,u`$ and use normal orders on coefficients. The weight-six part of $`f`$ is therefore $`t^6+c_5u^5t+(c_6-c_1c_5)u^6`$. Division cannot decrease this weight. In particular $`r_3`$ starts with $`\kappa u^7`$ where $`\kappa=-15,-11880`$ for $`h=5,10`$, respectively, and $`r_j`$ for $`j<3`$ have order at least eight. Also $`[t^5](H\bmod f)`$ starts with the same $`\kappa u^7`$ since $`H=U^5 U`$.

For $`h=0`$, $`r_4=r_5=0`$ gives $`f_0,f_1`$ of order at least twelve by reducing $`t^{10}`$ twice. In degree six the constant and linear coefficients of

$$
6\mathrm i E(t-1)^5+(8\mathrm i/7)bd(t-1)^4+J
$$

vanish. Thus to that order $`6\mathrm i E=-4J`$ and $`(8\mathrm i/7)bd=-5J`$, so $`f_2,f_3`$ begin with $`10J,-20J`$. In degree twelve $`r_3`$ is $`2 f_2f_3`$ to leading order, hence starts with $`-400J^2`$. Indeed the second reduction uses $`t^{j-2} F f_j`$ for $`j\ge2`$. The lower coefficients $`r_0,r_1,r_2`$ have order at least twelve, with degree-twelve parts scalar multiples of $`J^2`$.

It follows that $`I\mathcal O=(S,Z,r_3)`$ in all cases. In the graded quotient by the first two generators, the initial form of $`r_3`$ has degree $`s=7`$ or $`12`$ and is nonzero on both axes. Its multiples fill every degree greater than $`s`$, since both source and target graded pieces then have dimension two. At degree $`s`$ the lower coefficients are already in its span. Successive cancellation in the complete ring proves the assertion. In particular the three generators are a regular sequence.

## The extra order in the input

We show that $`C`$ has order at least $`l+s-2`$ modulo $`S,Z`$. This extra cancellation is needed since dividing by $`r_3`$ can lose twelve orders.

For $`h>0`$, the power-five equation for $`g=HT\bmod f`$ shows that $`T_0`$ has order at least $`l+1`$ modulo $`S,Z`$. Indeed $`[t^5](Ht^j\bmod f)`$ has order at least $`7+j`$ by the temporary weights, with nonzero-divisor initial coefficient for $`j=0`$. For the correction use

$$
Q=-\sum_{j=0}^5 T_j\,\mathrm{quo}_t(Ht^j,f).
$$

The quotient in term $`j`$ has temporary weight at least $`6+j`$. Multiplying by $`(t-1)^3`$ and reducing modulo $`f`$ cannot lower weight, so the top coefficient has order at least $`1+j`$. Including $`d^3`$ gives order at least $`l+5`$. This equals $`l+s-2`$.

For $`h=0`$, modulo $`S,Z`$ the remainder of $`H=t^{12}`$ is $`F^2\bmod f`$. The coefficients at powers four and five in normal degree twelve are $`100J^2,-400J^2`$ and lower powers vanish to that order. Using the same two powers in $`g`$ gives
$`T_0,T_1`$ of order at least $`l+1`$ modulo $`S,Z`$, since the resulting triangular system has diagonal $`100J^2`$.

In fact every $`T_j`$ gains one order in this quotient. Before passing to the quotient, the normal-degree $`l+2`$ terms in powers two through five of $`g`$ are the corresponding coefficients of

$$
(6\mathrm i E)^2(t-1)^{10}\sum_j T_j^{[l]}t^j \bmod t^6 ,
$$

where brackets denote homogeneous normal parts. They vanish. Cancel $`E^2`$ first, then pass to $`\mathbb C[b,d]/(bd)`$, where the first two parts $`T_0^{[l]},T_1^{[l]}`$ vanish as just proved. The constant coefficient of $`(t-1)^{10}`$ is one, so all the other parts vanish recursively. Finally each $`\mathrm{quo}_t(t^{12+j},f)\bmod f`$ vanishes when $`F=0`$ and hence has order at least six modulo $`S,Z`$. Including $`d^3`$ gives $`C`$ of order at least $`l+10`$ there.

Thus in both cases the bound we use is

$$
\mathrm{ord}_{(S,Z)} C\ \ge\ l+s-2 ,
$$

where the order on the left is measured in the normal filtration of the quotient. Since $`C\in I`$, it is a multiple of $`r_3`$ modulo $`S,Z`$. The initial form of $`r_3`$ is a nonzero divisor, so we can choose the multiplier of order at least $`l-2`$.

## A local correction of the right order

Each $`r_j`$ is the top coefficient of an explicit element $`W_j`$ of $`(U^5)`$ in $`R[t]/f`$. Use $`R_*`$ times the polynomial part of $`f/t^{j+1}`$, reduced modulo $`f`$. Indeed the top coefficient is the coefficient of $`t^{-1}`$ in the product divided by $`f`$ expanded at infinity. All $`W_j`$ vanish to order at least one. In particular $`W_3=(t^2+f_5t+f_4)R_*\bmod f`$ has order at least two because the linear part of $`R_*`$ uses only powers four and five.

In the ambient local ring $`r_3`$ has order at least two, with quadratic term a multiple of $`E`$. In reducing $`t^{10}`$ the first reduction has no power three and the next involves two coefficients of $`F`$. For the shifted terms only the $`ut^9`$ term can contribute in degree two, again with a factor $`E`$. Thus choose a linear form $`D`$ so $`V=r_3-DS`$ has order at least three. Its representative $`W_3-DW_4`$ still has order at least two.

Choose the multiplier of $`V`$ as above with order at least $`l-2`$. After subtracting its contribution from $`C`$ the remaining coefficient belongs to $`(S,Z)`$ and has order at least $`l+1`$. The regular initial forms give a representation by $`S,Z`$ with multipliers of orders at least $`l,l-1`$. Indeed cancel the lowest homogeneous part in the initial ideal and iterate in the completion. Use $`W_4,W_5+5W_4`$ for these two terms. Together the subtractions kill the top coefficient, and the whole correction has order at least $`l`$.

## From local coefficients to global forms

It remains to respect homogeneity. The global and local representations of $`C`$ by the six $`r_j`$ differ by a local syzygy. We show that these syzygies are locally generated by homogeneous relations of total degree at most 25. A relation of degree $`D'`$ has multiplier degree $`D'-(10-j)`$ on $`r_j`$.

By the [rank test](reverse.md), $`r_3,r_4,r_5`$ cut out a projective complete intersection of degrees $`7,6,5`$ in $`\mathbb P^3`$. Every section of its degree-15 twist lifts to a form. To see this, choose a linear form avoiding the finite scheme. It is regular on the graded complete intersection ring, and the quotient by it has Hilbert series

$$
(1+\cdots+z^6)(1+\cdots+z^5)(1+\cdots+z^4).
$$

The dimensions therefore stabilize at the length by degree 15. Restriction is injective by regularity of that linear form, hence onto. Choose a degree-15 form $`A`$ restricting to $`x^{15}`$ on the local scheme at the marked projection $`N=0`$ and zero on all other components. For $`j=0,1,2`$, $`Ar_j`$ vanishes on the complete intersection since $`r_j\in(S,Z,r_3)`$ locally there at the marked point. Thus $`Ar_j\in(r_3,r_4,r_5)`$ globally by the same injectivity. These three relations have degrees at most 25 and $`A`$ is a local unit. Eliminating those three entries leaves only syzygies of a regular sequence, generated by its Koszul relations of degrees at most 13.

Express the local difference in these generators. Taylor polynomials through order $`l-1`$ of the multipliers can be homogenized to degrees $`k-5-D'`$ using $`x`$, since $`k-m\ge29`$ gives $`k-30\ge m-1`$. Add the resulting global syzygy to the global representation of $`C`$. The new correction by $`W_j`$ has degree $`k`$, exactly cancels the top coefficient globally, and agrees with the local correction modulo $`N^l`$. The resulting $`P`$ has $`t`$-degree at most four, ensuring the order at $`q`$, and has order at least $`l=m-3`$ at $`p`$. This proves row five.

[Symbolic checks](line.py) verify the constants in the leading polynomials. The argument about completion and the homogeneous lifts is mathematical and unformalized.
