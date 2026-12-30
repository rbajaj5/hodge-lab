# Independent check of the degree-seven calculation

The checked input is the [Coupled Klein record](instance.rec), Git blob
`f80ebc9fff5245ba258e6cd9fa1f601060ffc616` with LF line endings. We use
$G=7F$ and $A=X_0^3Y_0^3$. Scaling $F$ by seven and $N$ by its inverse
preserves the normalized test. This audit covers denominators in one
weight modulo 14, over characteristic zero and characteristic 1009.

Run `python -X utf8 check116.py` for [the first-equation and diagonal checks](check116.json).
Once [the main calculation](klein.py) has written [pure.json](pure.json),
run `python -X utf8 audit_pure.py` for [the 17 decisive block checks](audit_pure.txt).
Both scripts use SymPy and python-flint with assertions enabled.
The second script uses the first script's polynomial ring and input binding.
It reconstructs the operators without importing the main implementation.
The two implementations share FLINT for matrix arithmetic.

## First equation and gauge

Write $S_j$ for forms of degree $j$ and $J$ for the gradient ideal of $G$.
Modulo 5 the gradient consists of the six fifth powers times two, permuted.
All degree-25 monomials therefore belong to $J$ modulo 5. A full-rank minor
of that degree lifts to characteristic zero, giving smoothness there.

For a separate irreducibility check modulo 1009, the map
$S_4^6 \to S_9$ given by the six partial derivatives is injective.
This persists over the algebraic closure. A repeated factor would divide
all partials, giving a syzygy of degree at most four by dividing a nonzero
Koszul relation by that factor. For a coprime factorization $G=PQ$,
the signed minors of three columns of the two gradient rows would give a
degree-four syzygy. Some minor must be nonzero. Otherwise Euler contraction
would give $(\deg Q)Q\,dP=(\deg P)P\,dQ$, forcing $P$ to divide all
its own partials, impossible in these characteristics.

The modular ranks of the gradient maps on $S_2^6$ and $S_3^6$ are 126 and
336, both injective. The latter proves independence of the 840 cubic
Koszul multiples by looking in each component. The rank on $S_8^6$ is
6882, hence these 840 relations span its kernel. The same ranks hold over
the rationals by nonzero minors and those independent relations.
Adjoining $AS_7$ gives rank 7548 modulo 1009. Consequently
$(J:A)_7$ has dimension at most $792-(7548-6882)=126$ in either field.
It contains the 126-dimensional $J_7$, proving equality.

For the Euler field $E$ and a linear form $h$, replacing $(D,N)$ by
$(D+hG,N+AhE/6)$ preserves $N(G)=AD$. Modulo $G$ the change in
$D\operatorname{div} N-N(D)$ is
$D(13-7)Ah/6-hAD=0$. Dropping every $Y_0$-divisible monomial in the
$Y_0$ component of the quadratic field removes precisely these six
directions. The diagonal cross-check instead sets the $Y_2$ diagonal
coefficient to zero and obtains the same exclusions.

## Branches and rank transfer

The audit checks the coordinate list against the monomial basis in each
weight and reassembles the coefficient arrays by the product rule.
For weights 0 and 11 it verifies the proposed quadratic identities by
testing every probe against the modular right kernel and adjoining the
probes as columns to the transposed integer matrix. The rational ranks
remain 743 and 534 respectively. Thus the specified identities hold
over both fields.

In weight 0 the identities first force $z_9=z_{12}=z_{10}=z_{14}=0$.
The equation $z_{11}z_{17}=0$ gives two exhaustive cases. In the first,
$z_{11}=0$ forces $z_{18}=0$. In the second, $z_{17}=0$ forces
$z_{21}=0$. Now $z_{19}^2+2z_{18}z_{21}=0$ forces $z_{19}=0$ in both.
The next two tests per case use the original coordinate numbers.

| Case | First five coordinates | Ranks of the two nuisance matrices | Full dimensions in the two tests |
| --- | --- | --- | --- |
| $z_{11}=0$ | 0, 3, 6, 13, 20 | 648 then 565 | 210 then 1365 |
| $z_{17}=0$ | 1, 4, 7, 15, 22 | 632 then 553 | 35 then 1365 |

Each first test treats every quadratic outside the selected five variables
as an independent unknown. Each second test drops the five variables
just proved zero and recomputes the nuisance matrix for the remaining
twelve. In weight 11 the six forced squares leave five variables.

For every block let $B$ include all nuisance columns and $C$ the retained
quadratic columns. The audit checks equal ranks for $B$ over the rationals
and modulo 1009. A maximal minor nonzero modulo 1009 is a unit in the
local ring $\mathbb Z_{(1009)}$. Pivoting there splits off the entire
image of $B$, so every modular left annihilator lifts to an annihilator
over this local ring. The lifted rows applied to $C$ give necessary
quadrics. Their multiples span the full tested degree modulo 1009, hence
also over the rationals by a nonzero minor. No equality of the two ranks
of the projected quadratic matrix is needed. In particular every pure
power of that degree lies in the span, forcing every selected variable
to vanish over either algebraic closure.

This check leaves mixtures of weights open. It supplies no Lean proof,
protected verification or accepted certificate.
