**Degree eight on `klein-coupled-character`.** Over $`\mathbb C`$, a denominator class nonzero modulo the sextic and supported in a single weight can only have weight $`0,1,9,11`$ modulo 14. In the last three cases it has a representative divisible by $`X_0,X_1,X_2`$, respectively. This excludes ten entire pure weights. Mixed octics remain open.

Following [Kristoffer Josefsson’s colon calculations](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-20323385), [Josh Diamond’s second-order analysis](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-20839792) and the [degree-seven work](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-21005510), put $`G=7F`$, $`J=(\partial G)`$ and $`A=X_0^3Y_0^3`$. The ranks of $`J_8,J_{14},J_{14}+AS_8`$ modulo 1009 are 336, 10122 and 11073. Regularity of the partials fixes the middle dimension in characteristic zero. The resulting bounds give $`(J:A)_8=J_8`$.

In the normalized equations write $`D=w(G)`$ for a cubic field and $`N=Aw+K`$ for a quartic combination $`K`$ of Koszul fields. The Euler gauge leaves 315 coordinates across all weights. Within each weight project

$$
D\,\mathrm{div}\,N-N(D)=0\pmod G
$$

away from products of field and Koszul coefficients. Use the resulting quadrics to delete zero squares and split on zero products.

**Why sharing coefficients matters.** Weight two reduces to five fields $`X_0^2 x_j\partial_j`$ with $`j=0,1,2,4,5`$ in catalogue order. Multiply the original equations by each field coordinate $`z_i`$. Identify the occurrences of $`z_i z_j k_l`$ in blocks $`i,j`$ for the same Koszul coefficient $`k_l`$. This gives 33 independent cubic relations. Their linear multiples span all 70 quartics. A separate check modulo 1009 gave rank 54 with separate products and 70 with shared products. The exclusion uses rational projection before the final full-rank minor.

**Replay.** Extract [`klein-octics.zip`](https://github.com/user-attachments/files/37094755/klein-octics.zip) and follow `README.md` for the five `octic.py` runs and two controls. Python 3.11, SymPy 1.14 and python-flint 0.9.0. A common denominator factor alone does not justify cancellation. No primitive or solve claimed. Prepared for `rbajaj5` with OpenAI Codex, without independent human or Lean verification.
