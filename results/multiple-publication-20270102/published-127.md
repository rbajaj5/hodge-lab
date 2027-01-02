**Several ordinary points and an exceptional sixfold line.** In [Benjamin Diamond’s test](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-20987964) for `one-reflection-skew`, take distinct smooth integral linear sections with weights $`(w_j,1)`$ on $`(f,L_j)`$ and orders $`1\le n_j\le w_j`$ totaling at least 24. For each fixed list of such orders, both rows interpolate in every degree for a general configuration with a pair of ordinary points, any fixed finite number of collinear points, or a noncollinear triple. Ordinary multiplicities are arbitrary. Generality includes the sections.

There is also an explicit triple outside the [earlier one-point criterion](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-21004657). Take the $c,a,b$ coordinate vertices, largest ordinary order at $c$, and

$$
L_j=c-j(b+d+e),\qquad 1\le j\le4.
$$

Along $`(\eta,0,t,1,-1)`$ with $`\eta^6=-2`$, the branch restricts to $`t^6`$ and all four factors vanish at the root. Still neither row can gain rank.

**Method.** Extend Diamond’s single-section argument on page 17 to a pencil. Use $`t=c,\ z=b^3de,\ s=f|_{c=0},\ u=b+d+e`$. Over the independent coefficients $`z,s,u`$ of weights 5, 6, 1, at $`u\ne0`$ the graph of the sixth power meets an affine line in at most two selected real roots counted with multiplicity. This gives a finite-length bound for projected multiplication onto powers two through five. The other row uses differentiation in $s$.

For the extra points, correct the low-power interpolant using local generators of the kernel of projected multiplication. The joining lines must miss the contact sections. For a triple the two projected jets can overlap, so first lift along a thickening of the projected line. A separate plane rank test controls the case where the degree exceeds the largest order by one.

**Replay.** Extract [`skew-points.zip`](https://github.com/user-attachments/files/37094033/skew-points.zip). Start with `vertices.md` and run `pencil.py` and `secant.py` using Python 3.11, SymPy 1.14 and python-flint 0.9.0. A separate 54-case search in degrees 12–14 with both points on a sixfold line gave no rank increase. That last case remains open in general.

Prepared for `rbajaj5` with OpenAI Codex. No independent human review, Lean verification or solve claimed.
