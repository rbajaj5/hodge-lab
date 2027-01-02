# The endpoint with ordinary order one below the degree at the c-vertex

Use the two points and three lists of contacts in the [earlier tests](../skew-multiple-20270102/jets.md). This argument proves interpolation in **every degree** when the first order is $`m=k-1`$. There is no restriction on the second order $`n`$.

Write $`x=a`$, $`t=c`$, $`E=e-\mathrm i x`$, $`I=(b,d,E)`$ and $`u=b+d`$. The line is $`I=0`$. At $`p`$ the $`t`$ coordinate alone is nonzero. At $`q`$ we have $`x=t=1`$ and $`I=0`$. In the coefficient ring $`R=\mathbb C[x,b,d,E]`$ put

$$
z=b^3de,\quad s=f|_{t=0},\quad f=t^6+zt+s,\quad
U=t^{2-r}(t-u)^r,\quad H=U^6,\qquad r=0,1,2 .
$$

Write $`B_1=xd`$ and $`B_5=x^3d^3`$. As in [the one-point reduction](../skew-higher-20270102/proof.md), write the degree-$`k`$ input as $`g=fQ+HT`$ with $`T`$ reduced modulo the monic $`f`$. Assume $`f\nmid g`$, hence $`T\ne0`$ and $`k\ge12`$. If $`f\mid g`$, taking $`P_i=B_i(g/f)`$ already works at both points and all contacts. Put $`d_0=k-m=1`$ and $`\delta=k-n`$. Thus $`\deg_t g\le1`$. It suffices to find homogeneous forms satisfying

$$
\deg P_i=k-5+i,\quad P_i\equiv B_iQ\bmod(f,U^i),\quad
\deg_t P_i<i,\quad P_i\in I^{n-3},\qquad i=1,5 .
$$

Indeed the bound on $`t`$ gives the required order $`m-3`$ at $`p`$ and the last condition gives order $`n-3`$ at $`q`$. Nonpositive order conditions are void.

## Input estimates

Use ordinary $`I`$-order for coefficients. The initial forms of $`s,z`$ are

$$
s_1=6\mathrm i^5 x^5 E,\qquad z_4=\mathrm i x b^3d .
$$

The two coefficients of $`g`$ have order at least $`n-1`$ by expanding the linear polynomial at $`t=x`$ on the chart $`x=1`$. Give $`t`$ weight $`1/6`$ and the normal variables weight one. The associated graded ring modulo $`f`$ is the quotient by $`t^6+s_1`$. Indeed this is a principal relation, and the initial form of any multiple is a multiple of its initial form. The graded quotient is a domain since $`t^6+s_1`$ is primitive and linear in $`E`$. For expressions reduced in $`t`$ the weighted order is the minimum of the term orders, since no polynomial of $`t`$-degree less than six is a nonzero multiple of this initial form. Now $`H`$ has initial form $`t^{12}`$ of weight two, so $`g=HT\bmod f`$ gives

$$
T=\sum_{j=0}^5 T_j t^j,\qquad T_j\in I^{n-3}.
$$

For clarity write $`A_j`$ for the remainder of $`Ht^j`$ modulo $`f`$, and $`D_j`$ for the remainder modulo $`f`$ of the **negative quotient** in this same division. Thus $`g=\sum T_jA_j`$ and $`\bar Q=\sum T_jD_j`$ represents $`Q\bmod f`$. The following identities use $`I`$-orders on all coefficients.

$$
[t^2]A_2=s^2+O(I^3),\quad [t^2]A_0,[t^2]A_1\in I^5,\quad
D_j\in I R[t],\quad
[t](D_j\bmod U)=2s\,\mathbf{1}_{j=1}+O(I^2).
$$

For the first two identities a term $`u^v t^{12+j-v}`$ reaching $`t^2`$ after $`h`$ reductions, $`l`$ of them using $`-zt`$, satisfies $`v=10+j-6h+l`$. Its coefficient has order at least $`v+h+3l`$. The last two follow by expanding $`t^6=f-zt-s`$ modulo $`f^2`$. To first order in $`I`$, the coefficient of $`f`$ in $`t^{12+j}`$ is $`-2st^j`$ after reduction. Among the other terms only the $`ut^{11}`$ term for $`j=0`$ can contribute to first order, and its $`f`$ coefficient is proportional to $`ut^5`$, which contributes zero to first order in the linear remainder modulo $`U`$. In particular $`\bar Q`$ has coefficient orders at least $`n-2`$.

**In fact $`\delta\ge12`$.** Otherwise $`\deg T_j=k-12-j\le n-1-j`$, so $`T_j=0`$ for $`j\ge3`$. Since $`[t^2]g=0`$, the displayed estimates imply $`T_2`$ has order at least $`n`$ and hence vanishes. For $`T_0,T_1`$ use the rows of $`A_0,A_1`$ in powers two and three. Their determinant modulo $`u`$ is $`z^4`$, since $`t^{12}=(zt+s)^2\bmod f`$. This is nonzero modulo $`b+d`$, so both remaining coefficients vanish, a contradiction.

## Local orders and homogeneous lifts

On the chart $`x=1`$, the initial forms of any $`S=s+\lambda u^6`$, $`Z=z+\mu u^5`$, and $`u`$ form a regular sequence at the origin in the three normal variables. Up to constants they are $`E,b^3d,b+d`$. In the associated graded ring modulo $`S`$ or modulo $`S,Z`$, one can thus compute orders by quotienting by the corresponding initial forms. This follows successively because multiplication by each next initial form is injective. In particular multiplication by $`Z`$ modulo $`S`$ adds four to the order, and multiplication by $`u`$ modulo $`S,Z`$ adds one.

Whenever a homogeneous polynomial has order at least $`h`$ modulo $`S,Z`$ on this chart, we can achieve that actual order by subtracting $`S`$ and $`Z`$ times local multipliers. Only their Taylor terms up to degree $`h-2`$ can matter as both vanish at the origin. When the available multiplier degrees are at least $`h-2`$, homogenization by $`x`$ gives global corrections of the required degrees. The actual order on the chart equals homogeneous $`I`$-order for each homogeneous coefficient. The same argument works with $`S`$ alone.

## First row

Write $`U=t^2-vt+w`$, $`f\bmod U=\alpha t+\beta`$ and $`B_1\bar Q\bmod U=C_0+t C_1`$. Here $`\alpha=z+\mu u^5`$, $`\beta=s+\lambda u^6`$. We first check $`C_1\in(\alpha,\beta)`$ globally. In the quotient by $`\alpha,\beta`$, the polynomial $`U`$ divides $`f`$, hence divides $`g`$, forcing $`g=0`$ there. For $`r=0`$ we have $`f=t^6`$ there and $`\bar Q`$ vanishes modulo $`U`$ by $`fQ=-HT`$. For $`r=1,2`$ write $`f=UK`$. The values of $`K`$ at the roots of $`U`$ are $`u^4,5u^4`$ for $`r=1`$, and $`15u^4`$ at the repeated root for $`r=2`$. The element $`u`$ is a nonzero divisor modulo $`\alpha,\beta`$, since $`\alpha,\beta,u`$ generate $`(z,s,u)`$ of height three. Indeed modulo $`b+d`$ the two forms $`z,s`$ are coprime, by the pure $`x^6`$ term in the original coordinates and $`z=-b^4e`$ there. Thus multiplication by $`K`$ modulo $`U`$ has nonzero-divisor determinant. Cancelling the monic $`U`$ in $`fQ=-HT`$ gives $`Q=0\bmod U`$ in this quotient as well.

Choose homogeneous $`Y_0,Y_1`$ of degrees $`k-10,k-11`$ with $`C_1=\alpha Y_0+\beta Y_1`$. Both $`C_j`$ have order at least $`n-1`$. Modulo $`\beta`$, $`C_1`$ has order at least $`n`$ by the last identity for $`D_j`$, using $`s=-\lambda u^6`$ and the factor $`B_1`$. Hence $`Y_0`$ modulo $`\beta`$ has order at least $`n-4`$. Adjust $`Y_0`$ by subtracting $`\beta`$ times a multiplier of degree $`k-16`$, and $`Y_1`$ by adding $`\alpha`$ times the same multiplier. The lift is possible since $`k-16\ge n-6`$. We obtain actual orders at least $`n-4`$ for $`Y_0`$ and then $`n-2`$ for $`Y_1`$ by the equation for $`C_1`$. Subtracting $`f(Y_0+(t-v)Y_1)`$ and reducing modulo $`U`$ gives the desired constant representative

$$
P_1=C_0-\beta Y_0+(v\beta+w\alpha)Y_1.
$$

## Fifth row

Let $`C=[t^5](B_5\bar Q)`$. All coefficients of $`B_5\bar Q`$ have order at least $`n+1`$. We must erase the top one without losing too much order at the other point. Write

$$
U^5=\sum_{j=0}^{10}c_j u^j t^{10-j},\quad
Z=z-c_5u^5,\quad S=s-(c_6-c_1c_5)u^6,\qquad R_*=U^5\bmod f .
$$

The first three coefficients from the top of $`R_*`$ are $`-Z`$, $`-S-c_1uZ`$, and $`\kappa u^7\bmod(S,Z)`$ respectively. The constants $`\kappa`$ for $`r=0,1,2`$ are $`0,-15,-11880`$. The top coefficient of $`t^jR_*\bmod f`$ for $`j=0,1,2`$ equals $`[t^{5-j}]R_*`$ since $`t^6,t^7`$ reduce below power five. Thus homogeneous combinations of these three multiples give top coefficients $`S,Z`$ and, for $`r>0`$, $`u^7`$. All lower coefficients of these representatives lie in $`I`$. The ideal of **all** top coefficients of multiples of $`U^5`$ reduced modulo $`f`$ equals

$$
J=(S,Z)\quad(r=0),\qquad J=(S,Z,u^7)\quad(r>0).
$$

Indeed every coefficient of $`R_*`$ belongs to the stated ideal, by homogeneity after substituting $`S=Z=0`$ for $`r>0`$, and by $`R_*=-zt^5-st^4`$ for $`r=0`$.

To see $`C\in J`$, use the [one-point argument](../skew-multiple-20270102/exception.md). The regular sequence $`s,z,u`$ makes $`R`$ graded free over $`\mathbb C[s,z,u]`$ by lifting a homogeneous basis modulo this sequence and comparing Hilbert series. Differentiate $`g=fQ+HT`$ with respect to $`s`$ coefficientwise in this basis, keeping $`z,u,t`$ fixed. This gives $`\partial_s g\equiv Q\bmod(f,H)`$ with $`t`$-degree at most one. Multiplying by $`B_5`$, which involves no $`t`$, shows that the top coefficient $`C`$ is in $`J`$.

For $`r>0`$ there is an extra estimate. In $`R/(S,Z)`$ the coefficient $`[t^i]A_j`$ is a constant times $`u^{12+j-i}`$. This follows from homogeneity in $`t,u,z,s`$ of respective weights $`1,1,5,6`$. Use $`[t^4]g=[t^5]g=0`$, cancelling $`u^{12-i}`$ in each equation on the chart at the origin. The resulting constant matrices on the first two entries of $`(T_0,uT_1,\ldots,u^5T_5)`$ are respectively

$$
\begin{pmatrix}55&-85\\-15&55\end{pmatrix},
\qquad
\begin{pmatrix}97515&-383680\\-11880&97515\end{pmatrix}.
$$

Their determinants are $`1750`$ and $`4951056825`$. Consequently $`T_0,uT_1`$ have order at least $`n-1`$ modulo $`S,Z`$ there, as do the remaining entries. Since $`[t^5]D_j`$ becomes a constant times $`u^{1+j}`$, the factor $`B_5`$ now gives $`C`$ order at least $`n+3`$ modulo $`S,Z`$.

Write $`C=SY+ZV+u^7X`$ homogeneously, omitting the last summand when $`r=0`$. The degrees are $`k-11,k-10,k-12`$ for $`Y,V,X`$. In the shifted cases $`X`$ has order at least $`n-4`$ modulo $`S,Z`$. Replace $`X`$ by $`X-SA-ZD`$, adjusting $`Y,V`$ by $`u^7A,u^7D`$. The multipliers have degrees $`k-18,k-17`$, both at least $`n-6`$, so the lift gives actual order at least $`n-4`$ for $`X`$. Now $`SY+ZV`$ has order at least $`n+1`$ in all three cases. Modulo $`S`$ this gives order at least $`n-3`$ for $`V`$. Adjust $`V`$ by a multiple of $`S`$, compensating with the corresponding multiple of $`Z`$ in $`Y`$. Degree $`k-16`$ for the multiplier suffices to give $`V`$ actual order at least $`n-4`$. It follows that $`Y`$ has order at least $`n-1`$.

Finally subtract the three representatives with top coefficients $`S,Z,u^7`$ multiplied by the adjusted $`Y,V,X`$ from $`B_5\bar Q`$, omitting the third when $`r=0`$. This leaves a representative $`P_5`$ of $`t`$-degree at most four with every coefficient of order at least $`n-3`$. Both rows therefore interpolate.

[Symbolic replay](vertex.py) and [constants](vertex.json) check the polynomial identities and matrices used above. Run `python -B -X utf8 vertex.py` with SymPy 1.14 and compare the parsed JSON. The computation does not check the proof of the order estimates or the geometric reduction.
