# When the joining line itself has sixfold contact

The preceding lifting argument requires the joining line to miss the selected sections. To test its failure take $`p=[0:0:1:0:0]`$ and $`q=[1:0:1:0:\mathrm i]`$, with $`\mathrm i^2=-1`$. Along their line $`f=c^6`$. Prescribe orders equal to the weights, taking $`c`$ alone with weight 12, $`c-b-d`$ alone with weight 12, or both with weight six each. The sections are smooth by the finite colength test on the partials over the field of 101 elements. Both meet this line at the sixfold root.

## Reproduction

Use `python -B -X utf8 secant.py` with Python 3.11, SymPy 1.14.0 and python-flint 0.9.0. Compare parsed output with `secant.json`. The two-point implementation uses coordinates sending $`a,c`$ vertices to $`q,p`$ respectively by substituting $`c\mapsto c+a`$ and $`e\mapsto e+\mathrm i a`$. Thus the labels `c` and `a` in the record give the two orders in that order. The two numerators $`ad,a^3d^3`$ are unchanged.

For $`k=12,13,14`$, take $`(m_p,m_q)`$ in

$$
(k-5,4),\ (k-6,5),\ (k-6,6),\ (k-5,k-5),\ (5,k-5),\ (k-7,4).
$$

Use the union of all monomials violating either order as the input jet rows $`A`$ on $`fQ+HT`$. For output orders reduced by three use rows on $`BQ+UR+fV`$, where $`U=H^{i/6}`$ and $`i=1,5`$. Write $`C`$ for the columns of $`R,V`$ and $`D`$ for those of $`Q,T`$ in the output. The rank increase is

$$
\mathrm{rank}\begin{pmatrix} A & 0\\ D & C\end{pmatrix}
-\mathrm{rank}\, A-\mathrm{rank}\, C.
$$

Indeed it is the rank of $`D`$ on the kernel of $`A`$ modulo the image of $`C`$. The congruence follows by differentiating $`g=fQ+HT`$ at the sections, where a branch partial is a unit. At each point the derivatives of $`g`$ already meet the output bound. The common relation between $`f,H`$ changes $`Q`$ by a multiple of $`H`$ and is invisible. To compute ranks over the Gaussian rationals each entry $`a+b\mathrm i`$ is replaced by the two rows $`(a,-b),(b,a)`$ and the rational rank is divided by two.

Both gaps were zero in every case. Of 54 inputs, 24 spaces were zero, 15 contained only multiples of $`f`$ but were nonzero, and 15 contained inputs outside $`(f)`$. In the two-section case $`k=14`$ with orders nine and four, all seven input dimensions survive modulo $`f`$. The two ranks stay 578 and 2622. The sixfold line is therefore a genuine failure of the earlier sufficient condition. This finite test leaves the general situation on such lines open.
