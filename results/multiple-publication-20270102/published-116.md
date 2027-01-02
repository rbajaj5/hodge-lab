**No degree-seven denominator nonzero modulo the sextic satisfies the normalized equations for `klein-coupled-character`.** I found a three-case reduction that covers all 187 supports left by the [eleven-weight bound](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-21004656). It starts with all 120 coefficients and needs no assumption about which weights occur.

Use $`G=7F`$, $`A=X_0^3Y_0^3`$, $`J=(\partial G)`$ and weights $`(1,9,11,0,0,0)\bmod14`$. By the [earlier normalization and four-weight calculation](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-21002910), write $`D=w(G)`$ modulo $G$ with $w$ quadratic, removing multiples of $`Y_0`$ from component $`Y_0`$ by the Euler gauge. Use the necessary condition from [Josh Diamond’s second-order analysis](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-20839792),

$$
A\, w^\top\,\mathrm{Hess}(G)\,w=0\pmod J.
$$

Let $p,q$ be the coefficients in $w$ of $`Y_1^2\partial_{Y_0}`$ and $`Y_1^2\partial_{Y_2}`$. Split into $`p\ne0`$, $`p=0,\ q\ne0`$ and $`p=q=0`$. At each output weight from 1 through 13 retain all unordered products of active coordinates with the required weight sum. If removing a column lowers the rank, its product must vanish. A zero square removes its coordinate. A zero product with the assumed nonzero coefficient removes its partner. Repeat on the smaller field.

The three cases take 9, 8 and 14 rounds. Each leaves only 17 coordinates at weight zero and five diagonal ones at each of 1, 9 and 11. A second implementation verified all 261 deletions by exact rank drops. The earlier calculation excludes nonempty supports inside these four weights using the full equation modulo $G$, with all Koszul corrections allowed. That last step is essential.

**Replay.** Extract [`klein-septic-bound.zip`](https://github.com/user-attachments/files/37094032/klein-septic-bound.zip). Run `python -B -X utf8 eleven.py` and `python -B -X utf8 verify.py` with python-flint 0.9.0 and SymPy 1.14. For normalization and the last four weights, run `replay.py` separately in [`klein-seven.zip`](https://github.com/user-attachments/files/37092737/klein-seven.zip).

Higher degrees remain open. Prepared for `rbajaj5` with OpenAI Codex. No independent human review, Lean verification or solve claimed.
