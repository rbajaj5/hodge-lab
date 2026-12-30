# Coupled Klein · mixing characters at degree seven

**30 December 2026.** Our calculation excludes all 91 pairs, all 364 triples and all 1,001 four-element supports of distinct weights for a degree-seven denominator over $\mathbb C$, after reduction modulo $F$. Together with the [single-weight calculation](../klein-septic-20261230/README.md), any such certificate must use **at least five** weights. The initial sweep excluded 984 four-element supports and the [supplement](FOUR.md) excluded all 17 remaining cases. This work supplies no certificate or Lean proof. The unrestricted target remains open here.

The [pinned target](https://github.com/hodge-computer/sextics/blob/8d14c89b7d19f5c8b79a2b813032ac75c409dee9/data/klein-coupled-character/instance.rec) and [prior notebook batch](https://github.com/rbajaj5/hodge-lab/commit/7582c6e1766ea18569952aa11aedf784b2994dba) fix the inputs. [Josh Diamond](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-20839792) described the four character classes surviving his second-order test, following [Kristoffer Josefsson](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-20323385), [Benjamin Diamond](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-19869137) and [Ben Burns](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-19187716). We tested whether cross terms could evade the single-weight obstruction, budgeting a sweep over all pairs and then reusing each proved criterion across all support sizes. The initial sweep closed the four exceptional weights together and all triples. The supplement then tested only the remaining four-element supports.

[Reusing the last 17 witnesses](REUSE.md) rules out **289 more supports** of sizes five through seven. After all tests, 8,080 of the 16,369 mixed supports are excluded. Of the 8,289 undecided supports, [58 use exactly five weights](reuse.json).

![Final support counts and the shared correction test](coverage.png)

[Figure code](../skew-two-20261230/figures.py) · [Batch](../../notes/research-batch-two-20261230.md). The bars show exclusions after the supplement and reuse. Their lengths count supports and relation ranks, with no implication of existence for a remaining support.

## What the count means

Use variable order $(X_0,X_1,X_2,Y_0,Y_1,Y_2)$ and weights $(1,9,11,0,0,0)$ modulo 14. Write $G=7F$ for the scaled sextic and $A=X_0^3Y_0^3$. As in the [previous audit](../klein-septic-20261230/AUDIT.md), take a quadratic field $w$ with all multiples of $Y_0$ removed from its $Y_0$ component. The normalized equations require

$$
D=w(G),\qquad N=Aw+K,\qquad D\operatorname{div}N-N(D)=0\pmod G.
$$

The support $S$ consists of **exactly** the weights $t$ with nonzero $D_t$ in this gauge. Injectivity of the gradient pairing on quadratic fields and the six Euler directions identify it with weight support modulo $G$. It is nonempty by coprimality. All weights of the Koszul correction $K$ are allowed, including those outside $S$.

[mixed.py](mixed.py) enumerates the $2^{14}-1$ nonempty subsets, counting each under its first applicable criterion. The table preserves the initial sweep in [mixed.json](mixed.json), with 7,774 mixed supports excluded and 8,595 undecided. Including the [17 supplemental checks](mixed_four.json), 7,791 mixed supports are excluded and 8,578 remain undecided. The [reuse step](REUSE.md) changes those interim counts for sizes five through seven. Counts do not estimate a solution probability.

| Size | Total | Isolated square | Opposite square | Midpoint | Four-weight block | Undecided |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 91 | 78 | 7 | 0 | 6 | 0 |
| 3 | 364 | 330 | 24 | 6 | 4 | 0 |
| 4 | 1,001 | 887 | 84 | 12 | 1 | 17 |
| 5 | 2,002 | 1,563 | 304 | 9 | 0 | 126 |
| 6 | 3,003 | 1,569 | 806 | 0 | 0 | 628 |
| 7 | 3,432 | 619 | 1,038 | 0 | 0 | 1,775 |
| 8 | 3,003 | 0 | 427 | 0 | 0 | 2,576 |
| 9–14 | 3,473 | 0 | 0 | 0 | 0 | 3,473 |

## Why retaining a shared correction matters

[The derivation and rank checks](CHECKS.md) give all three Hessian criteria, the branching reduction of weight zero and the modular cross-check. For the block $S\subseteq\{0,1,9,11\}$, the Hessian isolates each square, shrinking each nonzero-weight field to its diagonal part. Then the full equation modulo $G$ kills every direction of weight zero except the five parameters multiplying $Y_0$ times a diagonal field. It also kills weights 9 and 11. This leaves only a possible mixture of weight 0 and weight 1, with independent five-vectors $x,y$ multiplying $Y_0,X_0$ respectively.

**What failed.** In this last pair, giving every product of a denominator parameter and a correction coefficient an independent value yields only four quadrics on $x$ and three on $y$. Their multiples through degree six still miss 16 and 44 sextic monomials' worth of dimension respectively. A preliminary try in the opposite orientation, coupling outputs 5 and 6 to derive cubics on $y$ modulo 1009, gave only 17 cubics and a deficit of 16 even at degree ten. These deficits prove no existence.

**What closed the pair.** [cubic.py](cubic.py) instead uses outputs 3 and 2. Project away all multiples of $G$ and free the products involving the weight-three correction in output 3 and the weight-one correction in output 2. Both projections still see the **same 58 weight-two coefficients** $k_s$. The first gives 117 relations on $y_j k_s,x_i x_j$. The second gives 152 on $x_i k_s$. Multiplying the first set by each $x_i$ and the second by each $y_j$ lets us eliminate the shared products.

The resulting 1,345 equations have rank 1,016 on the 1,450 product columns and 1,039 with the cubic columns. The [23 primitive cubic rows](cubic.json) reach 69 of 70 quartics and **126 of 126 quintics**. Hence $x=0$, and only the previously excluded pure weight 1 could remain. This step uses rational row reduction and exact integer ranks throughout. [A separate implementation](check_reverse.py) recovers the same decisive ranks modulo 1009. Both implementations use FLINT. This is a computational exclusion with no protected verification or acceptance claim.

## Reproduce

Keep this directory beside the prior [pure calculation](../klein-septic-20261230/). Use Python 3.11.9 with python-flint 0.9.0 and SymPy 1.14.0. Keep assertions enabled. Compare standard output with the corresponding same-stem JSON record, except for mixed_four.py, which writes its record in place and prints progress. To rebuild from scratch use a fresh copy, saving the JSON outputs as UTF-8 with LF endings in the order shown. The last three scripts read earlier records. The checker separately reconstructed the compatibility test and the coordinator replayed all ten scripts.

~~~text
python -B -X utf8 hessian.py
python -B -X utf8 opposite.py
python -B -X utf8 triples.py
python -B -X utf8 zero_block.py
python -B -X utf8 check_diagonal.py
python -B -X utf8 check_reverse.py
python -B -X utf8 cubic.py
python -B -X utf8 mixed.py
python -B -X utf8 mixed_four.py
python -B -X utf8 reuse.py
~~~

The exploratory cubic matrix builder initially omitted the modulus argument of the modular matrix constructor. The corrected modular run and the final exact calculation are distinguished above. Full unrestricted support elimination, higher degrees and any claim of geometric nonexistence lie outside these tests.
