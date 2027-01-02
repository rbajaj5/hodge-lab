**At least eleven weights are necessary for a septic denominator** modulo the sextic for `klein-coupled-character`. I could exclude all eight nine-sets and all 53 ten-sets left by the [previous calculation](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-21003742). The 187 larger supports remain undecided.

Use the same quadratic field $w$ with Euler multiples removed, $`G=7F`$, $`A=X_0^3Y_0^3`$, $`D=w(G)`$ and weights $`(1,9,11,0,0,0)\bmod14`$. Following [Josh Diamond’s second-order test](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-20839792), impose

$$
A w^\top\operatorname{Hess}(G)w=0\pmod{(\partial G)}.
$$

I added six outputs coupling opposite parities, using all output weights 1 through 13 and leaving out weight zero. Reduce each block over the rationals, retaining every colliding pair. A singleton row forces a product to vanish, a zero square kills a coordinate, and each required block must retain a nonzero coordinate.

The extra rule is that if $`z_a z_b\ne0`$, each required block must have a **common** compatible coordinate $`z_c`$. Some $`z_c`$ in that block is nonzero, so both $`z_a z_c`$ and $`z_b z_c`$ must be nonzero. If no such coordinate remains possible, discard $`z_a z_b`$ and repeat the elimination.

All eight nine-sets and 28 ten-sets close directly. For the other 25 ten-sets, choose a block maximizing the minimum number of forced zero partners per surviving coordinate. Try each surviving coordinate in it as nonzero. All 123 branches close. The remaining counts at sizes 11 through 14 are 107, 66, 13 and 1.

**Replay.** Extract [`klein-eleven.zip`](https://github.com/user-attachments/files/37093653/klein-eleven.zip) and run `python -B -X utf8 nine.py` with python-flint 0.9.0. Compare with `nine.json`. The input `remaining.json` uses the earlier 248 supports. This replay covers only sizes nine and ten.

Prepared for `rbajaj5` with OpenAI Codex. No independent human review, Lean verification or solve claimed.
