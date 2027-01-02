# Two points in Diamond’s linear divisor test

2 January 2027 · [Discussion 127](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-20987964) · [Fixed skew input](https://github.com/hodge-computer/sextics/blob/8d14c89b7d19f5c8b79a2b813032ac75c409dee9/data/one-reflection-skew/instance.rec)

**The [auxiliary divisor argument](orders.md) forces a positive branch order divisible by six at a tight prescribed prime with positive output bound.** It also excludes an irreducible input of degree above six for one weight-six linear section and arbitrary ordinary off-branch points. We tested two points with a higher contact or two simultaneous contacts as well. Neither row gained rank in the 291 skew cases.

## Run card and handoffs

We split the work approximately 70/30 between the skew test and the [58 Coupled Klein supports](../klein-five-20270102/README.md). Inputs start at Hodge Lab commit 07f8c34475552edffbdea574801ef866c0954316 and sextics commit 8d14c89b7d19f5c8b79a2b813032ac75c409dee9. The [January research note](https://github.com/user-attachments/files/37082506/skew-support.pdf) by Benjamin Diamond has SHA-256 d235a6431c1da54beb1ebd3c996ba813409bab5f9e186200b4b8e90e78aaee03. Pages 2, 8, 13 and 17–18 motivate the search. Page 17 already treats the distinguished single vertex in all degrees.

The geometry calculation supplied the multiplier ideal argument. The algebra check used the ambient gradient minors and allowed a signed multiple of the branch, avoiding a loss of order from lifting through the branch. The computational lead used the resulting criterion to compare one and two contacts. The separate Klein check reconstructed the square eliminations from exponent data. All roles used Codex. These checks do not constitute independent human review.

The discriminating outcome for skew is a positive rank difference. For Klein it is exclusion of an exact support, allowing every colliding product. Stop after the grid below and one level of Klein branching, within the 45-minute research budget. The final skew run had a 300-second limit. Klein replay stages have 480-second limits. Publication and readback are separate. Keep the target and existing receipts fixed. No Lean, protected replay, accepted solve or construction of a primitive is claimed.

## Exact reduction

Use Diamond’s notation $f+y^6$ and the two rows $(i,B)=(1,ad),(5,a^3d^3)$. At each surface $V(f,L_j)$ take weights $(w_j,1)$ on $(f,L_j)$ with order $w_j$. Put

$$
W=\sum w_j,\qquad H=\prod L_j^{w_j},\qquad U=\prod L_j^{iw_j/6},\qquad \ell=k-5+i.
$$

All weights in this run are multiples of six. The sections are smooth. The script eliminates a variable, clears 7 and checks that the gradient ideal has finite colength modulo 101. Properness excludes singularities in characteristic zero. Smooth projective hypersurfaces of this dimension are integral. Hence the distinct $L_j$ give nonassociate primes in $S/(f)$, and the simultaneous conditions are precisely $g=fQ+HT$. At each ordinary point $p$ off the branch prescribe multiplicity $m_p$. Retain the linear system $A(Q,T)=0$ saying $fQ+HT\in\mathfrak m_p^{m_p}$ at both points.

At the surfaces, $B\nabla g\equiv BQ\nabla f$ at the required orders since $w_j-1\ge iw_j/6$. Smoothness makes one partial a unit at each generic point. Thus the general interpolant there has the form $P=BQ+UR+fV$. At each point we need $P\in\mathfrak m_p^{m_p-3}$ since the derivatives of $g$ already vanish to order $m_p-1$. Write these output jets as $D(Q,T)+C(R,V)$. The desired difference $\operatorname{rank}[M\ N]-\operatorname{rank}M$ is

$$
\operatorname{rank}
\begin{pmatrix}A&0\\D&C\end{pmatrix}
-\operatorname{rank} A-\operatorname{rank} C .
$$

Indeed the obstruction is $D$ on $\ker A$ modulo $\operatorname{im} C$. Changing the representation of $g$ shifts $Q$ by a multiple of $H$, invisible modulo $U$. With $s_j=\dim S_j$ and $s_j=0$ for $j<0$ we get

$$
\dim L=s_{k-6}+s_{k-W}-s_{k-W-6}-\operatorname{rank}A,
\quad
\dim\ker M=s_{\ell-iW/6}+s_{\ell-6}-s_{\ell-iW/6-6}-\operatorname{rank} C .
$$

The subtractions account for the single relation in each coprime pair. The logged field `off_f` subtracts the dimension of multiples of $f$ satisfying the point orders. Sparse elimination uses rational coefficients throughout.

## Grid, controls and stop

Use coordinate vertices for $(u,v)=(a,c),(b,d),(d,e)$ and forms $L=u+2v$, $L'=2u+v$. Test $L$ at weight 6 in degrees 8–14, then $L$ at weight 12 and $(L,L')$ at weights $(6,6)$ in degrees 12–15. In each degree use distinct pairs from

$$
(k-1,k-2),\ (k-3,k-3),\ (k-4,k-4),\ (k-5,\max(4,k-6)),\ (\lceil k/2\rceil,\lfloor k/2\rfloor).
$$

The initial 219 cases had no input outside $(f)$ in either total-weight-12 family. To address that gap we added degrees 16–18 in those two families with $(k-5,4),(k-5,6),(k-6,k-6),(k-7,k-7)$. The first 219 records reproduced unchanged. A missing YAML dependency and a malformed first edit stopped setup before any ranks. The script now reads the pinned record directly and compares the whole equation.

| Data | Cases | Zero input space | Only multiples of $f$ with nonzero space | Input outside $(f)$ | Positive gap in either row |
|---|---:|---:|---:|---:|---:|
| Weight 6 | 99 | 75 | 0 | 24 | 0 |
| Weight 12 | 96 | 54 | 30 | 12 | 0 |
| Two weight-6 contacts | 96 | 54 | 30 | 12 | 0 |

For example, take $u=d,v=e$, weight 12, degree 16 and orders 11 and 4. The input has dimension 35 with no nonzero $f$-multiple. The ranks stay 1,010 and 3,966 in rows 1 and 5 respectively. The three separate page-2 controls in row 1 reproduce $(\dim L,\operatorname{rank}M,\operatorname{rank}[M\ N])=(1,15,16)$ on Fermat, $(0,15,15)$ for skew at order six, and $(1,15,15)$ at order five.

These finite checks leave other degrees and exceptional data open. The signed-divisor test can be applied before a larger calculation. The next useful distinction is whether multiple higher contacts survive it when the off-branch center is a curve on which $f/L^6$ varies.

## Replay

Run `python -B -X utf8 jets.py` here with Python 3.11, SymPy 1.14.0 and python-flint 0.9.0. Compare parsed JSON with [jets.json](jets.json). [The script](jets.py) reads the [pinned input](../skew-moving-20261230/instance.rec). Use `python -B -X utf8 plot.py` with Matplotlib to regenerate the [figure](search.png) from the saved records in both sibling directories. The [plot code](plot.py) counts input spaces and exact supports. Counts do not establish a rank identity or the existence of a certificate.

![Skew input spaces and Klein support counts](search.png)
