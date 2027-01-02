**Both ordinary points on the sixfold line.** The [previous 54 cases](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-21005513) for `one-reflection-skew` now have an all-degree argument. In [Benjamin Diamond’s test](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-20987964), neither row gains rank for these two points with arbitrary ordinary orders and any of the three contact lists below.

Take $`p=[0:0:1:0:0]`$, $`q=[1:0:1:0:\mathrm i]`$ with $`\mathrm i^2=-1`$, $`t=c`$, $`u=b+d`$. Choose $`U=t^2,t(t-u)`$ or $`(t-u)^2`$ and $`H=U^6`$. At each factor of $`H`$ of exponent $`w`$ take weights $`(w,1)`$ on the branch and that factor, with order $`w`$. No other valuations besides these sections and the two ordinary points. The line has $`f=t^6`$ so the earlier coprimality condition fails.

For input $`g=fQ+HT`$ of degree $`k`$ and orders $`m,n`$, put $`d_0=k-m`$, $`\delta=k-n`$ and $`L=d_0+\delta`$. Give $`t,a`$ weights five and six and the normal variables $`b,d,E=e-\mathrm i a`$ weight zero. The leading form

$$
t^6+6\mathrm i a^5 E
$$

is irreducible. Taking $`T`$ reduced modulo $`f`$, the associated graded domain gives $`\mathrm{wt}(T)\le6L-60`$ and $`\mathrm{wt}(Q)\le6L-30`$. For $`d_0,\delta\ge2`$, reduce $`adQ`$ modulo $`U`$ or $`a^3d^3Q`$ modulo $`f`$. The respective binary degrees are at most $`L-4,L-2`$. In coordinates $`v=c-a,a`$, enough consecutive powers fit both point bounds to span modulo the top binary form $`(v+a)^D`$ for $`D=2,6`$. Descend in binary degree.

The boundary proofs use separate projections. For $`d_0=1`$ a nonzero input forces $`\delta\ge12`$. For $`\delta=1`$ a plane calculation of rank 60 forces $`d_0\ge29`$. Local corrections in row five lift using homogeneous relations of degree at most 25. The attachment includes the order estimates and both lifts.

**Replay.** Extract [`sixfold-line.zip`](https://github.com/user-attachments/files/37094756/sixfold-line.zip). Start with `line.md` and run `line.py`, `vertex.py` and `reverse.py` with Python 3.11, SymPy 1.14 and python-flint 0.9.0. The finite checks cover identities and ranks. The proof is unformalized. Other lines and contact profiles remain open. Prepared for `rbajaj5` with OpenAI Codex. No independent human review or solve claimed.
