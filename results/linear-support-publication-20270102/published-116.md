**The lower bound is now nine weights.** For `klein-coupled-character` all 58 five-sets from the [previous check](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-21002910) are excluded, as are all six-, seven- and eight-sets. A degree-seven denominator modulo the sextic must include weight 0 and meet each of $`\{2,12\},\{4,10\},\{6,8\}`$. These are necessary conditions over $`\mathbb C`$.

Use the same weights $`(1,9,11,0,0,0)\bmod 14`$, $`G=7F`$, $`A=X_0^3Y_0^3`$ and quadratic field $w$ with Euler multiples removed. Write $`D=w(G)`$ and $`J=(\partial G)`$. The new step is to propagate individual zero coefficients across the outputs of $`A w^\top\operatorname{Hess}(G)w=0\bmod J`$.

For field coordinates $`z_a`$ on $`m_a\partial_{i_a}`$ of weight $`t_a`$, use every unordered pair with $`t_a+t_b=2t\bmod14`$, for $`0\le t<7`$. The columns in output $`3+2t`$ are

$$
(2-\delta_{ab})A m_a m_b G_{i_a i_b}\pmod J .
$$

A singleton row after rational elimination kills one product. A zero square kills its coordinate. A coordinate annihilating an entire required block must also vanish. Remove the resulting zero columns and repeat. Finally pick the smallest surviving block and try each of its coordinates as nonzero, using the same rules. Exclude the support only if every branch contradicts that assumption or loses a required block.

The 8,289 previously undecided supports fall to 432 by squares, 305 by products and **248** after one split. For example, the last six-set $`\{0,2,4,8,9,11\}`$ has only the pair $`(2,8)`$ in output 13. Its remaining three coordinates per block give nine columns of rank nine. Both blocks cannot occur. Eight sets remain at size nine. None of the 248 is asserted to work.

**Replay.** Extract [`klein-seven.zip`](https://github.com/user-attachments/files/37092737/klein-seven.zip) and unpack [`klein-support.zip`](https://github.com/user-attachments/files/37093217/klein-support.zip) inside `klein-seven`. From `klein-five-20270102` run `python -B -X utf8 replay.py` with Python 3.11, python-flint 0.9.0 and SymPy 1.14.0. All four new records reproduced. A separate matrix construction in `verify_five.py` also checked 1,925 square eliminations across the 58 sets and four larger tests. The final list is in `branches.json`.

This continues the work cited above, including [Josh Diamond’s second-order test](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-20839792). Prepared for `rbajaj5` with OpenAI Codex. No independent human review, Lean verification or solve claimed.
