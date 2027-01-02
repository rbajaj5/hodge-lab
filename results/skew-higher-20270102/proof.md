# Several higher contacts and one ordinary point

Work over $\mathbb C$ in [Benjamin Diamond’s linear test](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-20987964), [Theorem 1 and p. 13](https://github.com/user-attachments/files/37082506/skew-support.pdf). Let $F_0=V(f)$ be a smooth sextic in $\mathbb P^4$. Choose a finite nonempty list of distinct hyperplanes $L_j$ cutting smooth integral sections of $F_0$, and a point $p$ off $F_0$ and all the hyperplanes.

At each generic section use the monomial valuation with weights $(w_j,1)$ on $(f,L_j)$, for any positive integer $w_j$, and input order $1\le n_j\le w_j$. Its discrepancy is $w_j$ by the weighted blowup in the two transverse parameters. Also prescribe ordinary multiplicity $m\ge0$ at $p$ (discrepancy three). Use only these conditions.

**Line criterion.** On each line through $p$, add the intersection multiplicities with $F_0$ at the distinct points lying on one or more selected hyperplanes. Count a shared point once with its full branch multiplicity. Suppose this sum is at most three on every line.

**Claim.** For every degree $k$, every homogeneous input $g$ satisfying these prescriptions, $i=1,5$ and any $B$ of degree $i+1$, there exists $P$ of degree $\ell=k-5+i$ such that every component of

$$
B\nabla g-P\nabla f
$$

meets the output orders $n_j+\lfloor iw_j/6\rfloor-w_j$ and $m-3$, respectively. Nonpositive orders are vacuous. Negative degree spaces are zero. Thus neither row $(1,ad)$ or $(5,a^3d^3)$ can gain rank here, even for reducible inputs.

## Reducing the jets

Take $S=R[t]$, $R=\mathbb C[x_0,x_1,x_2,x_3]$, with $p$ the $t$-vertex. Scale $f,L_j$ to be monic in $t$ (rescale $P$ accordingly). Put

$$
H=\prod_j L_j^{n_j},\quad W=\deg H,\quad
U_i=\prod_j L_j^{\lfloor i n_j/6\rfloor},\quad D_i=\deg U_i,\quad d=k-m.
$$

Assume $g\ne0$, so $d\ge0$ and $\deg_t g\le d$ by the point condition. The surface inputs mean divisibility by $L_j^{n_j}$ modulo $f$ because $n_j\le w_j$. In $S/(f)$ these are powers of pairwise nonassociate prime elements. Thus divisibility at the generic points suffices and the factors combine. Write homogeneously $g=fQ+HT$. If $f\mid g$, use $P=B(g/f)$ since $f$ is a unit at $p$ and the remaining derivative terms have a factor of $f$. Otherwise $k\ge W$.

Each surface output is at most $\lfloor i n_j/6\rfloor\le n_j-1$ since $n_j\le w_j$. Differentiating $HT$ loses at most one copy of $L_j$, and the derivatives of $g$ at $p$ have order at least $m-1$. It therefore suffices to solve

$$
P\equiv BQ\pmod{(f,U_i)},\qquad \deg_t P<h,\qquad h=d+i-1.
$$

Indeed $\ell-(h-1)=m-3$. For $h=0$ use only zero. For $h\ge6$ use the remainder modulo $f$.

## Projected multiplication

For a product $U$ of the $L_j$ of degree $D$, let $C_h(U)$ be $S/(f,U)$ modulo the $R$-span of $1,\ldots,t^{h-1}$ (empty for $h=0$). We need the class of $BQ$ to vanish there. Monic reduction modulo $f$ gives a graded free presentation by multiplication by $U$ followed by projection to powers $h$ through five,

$$
E(U)=\bigoplus_{j=0}^5 R(-D-j)\longrightarrow
F_h=\bigoplus_{j=h}^5 R(-j)\longrightarrow C_h(U)\longrightarrow0.
$$

On a fiber over $x$ the first map fails to be onto precisely when $\deg\gcd(f,U)>h$ in the univariate fiber ring. This follows by quotienting by the gcd and counting the low powers.

Write $q(x)=\deg\gcd(f,(\prod_j L_j)^6)$ on that fiber. For $1\le s\le4$, the affine locus $q\ge s$ has codimension at least $s$. Indeed take the finite union over multisets of $s$ factors, allowing repetition, whose product divides the fiber sextic. Test each tuple by successive monic linear divisions, keeping the remainders of degrees $6,5,\ldots,7-s$ in $x$. Extend the tuple to four factors. By the line criterion the four equations have only the origin in common. The height theorem then gives height $s$ for the first $s$ equations. This handles both colliding linear roots and multiple roots of $f$.

For $0\le h\le3$ the maximal minors thus have at least the expected codimension $h+1$. The [Buchsbaum–Rim resolution, formula (2.4)](https://www.cs.hioa.no/~jank/papers/determModul.pdf) applies. For a unit minor ideal the complex is split locally and the cokernel is zero. Otherwise its length is $h+1$ and every associated prime of the cokernel has height $h+1$ by localization and the depth formula. In homological degree $j\ge2$ the term is

$$
\bigwedge^{6-h+j-1} E(U)\otimes
\operatorname{Sym}^{j-2}(F_h^\vee)\otimes\det F_h^\vee .
$$

For $h=3$ the cokernel has finite length. The largest shift in homological degree four is $6D+15-2\cdot3-(3+4+5)=6D-3$. Top Koszul homology on the four variables is the socle shifted up by four. The same fourth Tor is computed by this possibly nonminimal resolution. Hence

$$
C_3(U)_b=0\quad\text{for }b>6D-7.
$$

For $h\ge3$ the cokernel is a quotient of $C_3(U)$.

## Using the shifts

For $i=1$ and $d\ge3$, use $\ell=k-4\ge W-4\ge6D_1-4$. For $i=5$ and $d\ge2$ we already have $h\ge6$.

For $i=5$ and $d=0,1$, the reduction of $T$ modulo $f$ gives a nonzero element of degree $k$ in the kernel of $E(H)\to F_{d+1}$ since $HT\equiv g$ and $\deg_t g\le d$. The term in homological degree two generates this kernel. Its smallest shift is

$$
(6-d)W+\sum_{j=0}^{5-d}j-\sum_{j=d+1}^5 j
=(6-d)W-d(5-d).
$$

Consequently $\ell=k\ge5W-4>6D_5-7$. This suffices in both cases.

## Low powers in the first row

Let $i=1$, $h=d\in\{0,1,2\}$ and $U=U_1$. If $C_d(U)$ is nonzero, it suffices to show that the class of $BQ$ vanishes at each associated prime. Each has height $d+1$, so in its residue field

$$
d+1=\deg\gcd(f,U)=q.
$$

Indeed the locus $q\ge d+2$ has higher codimension. Thus the gcd contains the **full** multiplicity of every root of $f$ supported on $U$ and is coprime to the complementary factor.

Pass to the faithfully flat completion $A$ of the local ring at this prime. Hensel lifting gives $f=VZ$ with $V$ monic of degree $d+1$ lifting that gcd and $Z$ coprime to both $V$ and $U$. The $Z$-summand vanishes upon quotienting by $U$. In $A[t]/V$ modding out by low powers amounts to taking the coefficient of $t^d$. Thus the completed cokernel is $A/J$, where $J$ is generated by those top coefficients of multiples of $U$ reduced modulo $V$. This is precisely the ideal of **all** coefficients of the remainder of $U$ modulo $V$. The top coefficient pairing on $1,\ldots,t^d$ is perfect, with ones on the antidiagonal and zeros where the sum of the exponents is less than $d$.

Work now in $(A/J)[t]$. We have $V\mid U$, so $V^2\mid H$ because $U^6\mid H$. Hence $V\mid g$ and $\deg_t g\le d$ forces $g=0$ there. In $VZQ=-HT$ cancel the monic $V$ to get $V\mid ZQ$, whence $V\mid Q$. Therefore $BQ$ maps to zero in the completed cokernel, even when $J$ is nonradical. This proves the claim.

## Specialization to the skew sextic

Use catalogue coordinates $(a,b,c,d,e)$ here, with $F=f+y^6$. Choose all five coordinate hyperplanes and $p=[1:1:1:1:1]$. The script `directions.py` substitutes $(t,t+x_0,t+x_1,t+x_2,t+x_3)$ in $7f$, with leading coefficient 49. For each of the 70 four-element multisets the successive remainders of degrees $6,5,4,3$ span the full degree-15 piece after multiplication by monomials of complementary degrees. All 70 matrices have rank 816 out of 816 columns modulo 101. The five section gradient ideals similarly fill degree 17 with rank 1140 out of 1140. A full minor modulo 101 remains nonzero in characteristic zero. This proves the line criterion and smoothness of the sections, which implies integrality in this dimension.

In particular the five orders $(12,18,24,30,36)$ with these same weights work simultaneously in the exclusion, as do arbitrary positive weights with orders up to the corresponding weights. For **any fixed finite number** of general hyperplanes at this $p$, the criterion holds on a nonempty open set. The finite list of full minor conditions is open and holds when every slot is specialized to $a$. Intersect that open set with the dense open set of distinct smooth sections.

The criterion can fail. At the $c$-vertex take the section $c=0$ and the line $(1,0,t,0,\eta)$ with $\eta^6=-1$. The affine restriction is $t^6$, giving sum six. This only defeats the sufficient condition. Several ordinary points, higher orders than the contact weights, and exceptional line configurations remain outside the result.
