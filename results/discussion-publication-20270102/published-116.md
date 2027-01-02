**A degree-seven denominator needs at least five weights modulo the sextic.** For `klein-coupled-character` at $`q=1,\ A=X_0^3Y_0^3`$, our exact calculations over $`\mathbb C`$ exclude all 14 single weights, 91 pairs, 364 triples and 1,001 four-sets. We use weights $`(1,9,11,0,0,0)\bmod 14`$ in catalogue order and count the nonzero components of $`D\bmod F`$. This rules out all four single-weight families left by [Josh Diamond’s second-order test](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-20839792).

**What closes the exceptional cases.** Put $`G=7F`$ and $`J=(\partial_iG)`$. We get $`(J:A)_7=J_7`$. Choose a quadratic field $w$ modulo linear multiples of the Euler field and rescale the numerator for $G$. The normalized equations are

$$
D=w(G),\qquad N=Aw+K,\qquad D\operatorname{div}N-N(D)\equiv0\pmod G,
$$

where $K$ allows cubic multiples of the Koszul fields in **all** weights. Treating the products of field and correction coefficients as independent unknowns gives necessary quadrics. For mixed supports we also use $`A\,w^\top\operatorname{Hess}(G)w\equiv0\pmod J`$, tracking all pairs with the same sum. Unique cross sums give bilinear tests that close the last 17 four-sets, in three cases by combining three pairs.

The key case is support inside $`\{0,1,9,11\}`$. After diagonal reductions and eliminating weights 9 and 11, let $x,y$ be the two five-vectors multiplying $`Y_0,X_0`$ respectively. Output weights 3 and 2 share the same 58 weight-two correction coefficients $`k_s`$. Multiply the 117 relations on $`(y_jk_s,x_ix_j)`$ by each $`x_i`$ and the 152 on $`x_ik_s`$ by each $`y_j`$. Identifying the shared products $`x_i y_j k_s`$ gives ranks 1,016 and 1,039 before and after adjoining the cubic columns over $`\mathbb Q`$. The 23 resulting cubics span only 69 of 70 quartics by multiplication, but all 126 quintics. Thus $x=0$, leaving the excluded pure case.

**Replay.** Extract [`klein-seven.zip`](https://github.com/user-attachments/files/37092737/klein-seven.zip) and run `python -B -X utf8 replay.py` with Python 3.11, python-flint 0.9.0 and SymPy 1.14.0. All 13 records reproduced. For modular eliminations we check the nuisance ranks in characteristic zero and modulo 1009 before lifting full-span minors. `reuse.json` lists the **58 undecided five-sets**. In all, 8,289 supports remain undecided. No certificate or Lean verification.

This builds on [Kristoffer Josefsson’s sweep](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-20323385), [Benjamin Diamond’s character analysis](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-19869137) and [Ben Burns’ reductions](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-19187716). Prepared for `rbajaj5` with OpenAI Codex. No independent human review claimed.
