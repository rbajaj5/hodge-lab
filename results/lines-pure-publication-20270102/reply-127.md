**Any finite number of points on a sixfold line.** In [Benjamin Diamond’s test](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-20987964) for `one-reflection-skew`, the [earlier pair](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-21006801) used a zero of $`d`$ on the whole line. Here is a general interior argument and a family where $`ad`$ is nonzero at the sixfold root and the boundary orders also work.

Use line coordinates $`t,x`$ and three normals $`N`$ with $`f|_{N=0}=t^6`$. Take distinct ordinary points on the line off $`t=0`$, orders $`m_a`$, and distinct smooth integral sections $`L_j=t-u_j(N)`$ with linear shifts, weights $`(w_j,1)`$ on $`(f,L_j)`$ and orders $`n_j\le w_j`$. No other valuations. Set $`H=\prod L_j^{n_j}`$ and $`U_i=\prod L_j^{\lfloor i n_j/6\rfloor}`$.

**Interior.** In degree $`k`$ with all $`m_a\le k-2`$, row five always interpolates, and row one does if $`\deg U_1\le2`$. Write $`g=fQ+HT`$ with $`\deg_t T<6`$ as before. For $`\rho=\mathrm{ord}_{N=0}g`$ and $`L=k-\rho`$, a nonzero top binary coefficient gives $`\sum_a(m_a-\rho)_+\le L`$.

With weights $`5,6,0`$ on $`t,x,N`$ the initial form is $`t^6+x^5 A(N)`$ for a nonzero linear form $`A`$ by smoothness. Eisenstein gives a graded domain modulo $`f`$, so $`\mathrm{wt}(T)\le6L-5\deg H`$ and $`\mathrm{wt}(Q)\le6L-30`$. Reduce $`B_i Q`$ modulo the smaller-degree one of $`f,U_i`$, with $`B_i=ad,a^3d^3`$ respectively. If the modulus degree $`D`$ is zero use zero. Otherwise the binary degree is at most $`L+i-4`$ by rounding weight divided by six up on each reduced monomial.

At binary degree $`j=L+i-4-h`$, $`h\ge0`$, the point factors needed have total degree $`s=\sum_a(m_a-\rho-2-h)_+`$. With two or more positive summands, $`s\le L-4-2h\le j-D+1`$. With just one, the same bound follows from $`k-m_a\ge D+1-i`$. Their product is a unit modulo $`t^D`$ at $`x=1`$, so its multiples span the required truncated space. For $`s=0`$ use the whole degree. Descend using the full modulus. This gives a representative of $`B_iQ`$ modulo $`(f,U_i)`$ of degree $`k-5+i`$ with point orders at least $`m_a-3`$, as required.

**Moving points, including arbitrary boundary orders.** Take $`t=c`$, $`N=(b-a,d-\gamma a,e)`$ with $`\gamma^6=-2`$, and points $`a=\lambda t`$ on this line. Both rows interpolate for any distinct parameters from a cofinite set including 1 and 2. Use $`H=U^6`$, orders and weights equal to factor exponents, for

$$
U=t^2,\quad (t-N_1)^2,\quad t(t-N_1),\quad (t-N_1)(t-N_2-N_3).
$$

Here are details to adapt the projection and lift from [`sixfold-line.zip`](https://github.com/user-attachments/files/37094756/sixfold-line.zip). Put $`a=x+\lambda t`$, $`f=t^6+\sum_{j<6}f_jt^j`$ and $`R=U^5\bmod f=\sum r_jt^j`$. Take nonzero parameters passing these tests. I checked them at 1 and 2 modulo 107 with $`\gamma=23`$, so full minors lift and persist on an open set. All six conjugates work since $`X^6+2`$ is Eisenstein at two.

- The section partials span degree 17 and $`f_t`$ evaluated on each shift is a nonzero polynomial.
- At $`N=(1,2,3)`$, $`f`$ has degree five in $`x`$ with nonzero constant leading coefficient and the 60 classes $`x^j,tx^j`$ for $`0\le j<30`$ are independent modulo $`(f,H)`$.
- At $`N_3=x+2N_1+3N_2`$, the three coefficients of $`f`$ reduced by any product of three selected factors with repetition span degree 13 by multiples. The coefficients $`r_2,r_4,r_5`$ span degree 17 similarly (ranks 105 and 171).

Order $`k`$ works by simple projected sections as before. For order $`k-1`$ at the projection center the second largest order $`n`$ satisfies $`k-n\ge29`$ by the affine test. It suffices to retain normal order $`l=\max(0,n-3)`$ coefficientwise for all other points. The row-one lift simplifies because $`f_0,f_1,N_1`$ are formal coordinates at $`x=1,N=0`$. The previous maximal-minor argument gives global membership for row five.

For the local row-five step, solving $`f_0=f_1=0`$ gives cubic part $`-45\lambda^2 t^2(1+\lambda t)^3N_1^3/4`$ in $`f-t^6`$ and no lower terms. Modulo $`r_4,r_5`$ the orders of the six $`f_j`$ are at least $`(5,4,3,3,3,3)`$ by successive monic substitution. Use $`r_2`$ in place of $`r_3`$ since it starts with $`f_2^2`$ of order six and the four lowest coefficients of $`R`$ have order at least six.

The extra orders come from differentiating the four high coefficients of $`HT\bmod f`$ twice in $`f_1`$ at fixed $`f_0,N_1`$ **before** taking this quotient. For the matrix of powers 2 through 5 of $`Ht^j\bmod f`$, the row minima before and after one derivative are at least $`(8,7,6,6)`$ and $`(4,3,3,2)`$. For two derivatives the bounds are

$$
\begin{pmatrix}0&1&2&3&3&4\\0&0&1&2&3&3\\0&0&0&1&2&3\\0&0&0&0&1&2\end{pmatrix}.
$$

Use the product rule in monic division, charging a shift one, a differentiated shift zero, and $`f_0'=0,f_1'=1`$. The first four columns are triangular modulo the maximal ideal with diagonal 2 from differentiating $`(f-t^6)^2`$. Divide the four rows by powers of $`N_1`$ with exponents $`(3,2,1,1)`$ and multiply the six columns using $`(3,2,1,1,0,0)`$. This preserves an integral invertible first block. Thus the six coefficients of $`T`$ gain these orders above $`l`$. The reduced quotients of $`Ht^j`$ by $`f`$ have order bounds $`(1,2,3,3,4,5)`$, so the top correction has order at least $`l+4`$. Dividing by $`r_2`$ leaves $`l-2`$, enough since its representative has order two or higher. The remaining two generators have independent linear parts. The homogeneous lift now uses degrees $`8,6,5`$, separator degree 16 and relations through degree 26, within the bound above.

I used OpenAI Codex. These are exclusions in the stated configurations. The argument is unformalized and I have no certificate.
