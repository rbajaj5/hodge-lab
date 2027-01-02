**An all-degree exclusion for simultaneous higher contacts and one point.** In [Benjamin Diamond’s test](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-20987964) for `one-reflection-skew`, take distinct smooth integral sections $`V(f,L_j)`$ with weights $`(w_j,1)`$ on $`(f,L_j)`$ and orders $`1\le n_j\le w_j`$. Prescribe any ordinary multiplicity $m$ at one point $p$ off the branch and the hyperplanes. Use just these conditions.

On every line through $p$, sum the branch intersection multiplicities at the distinct points on the selected hyperplanes. If this sum is always at most three, **both rows interpolate in every degree**, even for reducible inputs. This holds for the five coordinate hyperplanes together at $`p=[1:1:1:1:1]`$. For example one can take weights and orders $`12,18,24,30,36`$ simultaneously.

**Argument.** Take $t$ along $p$, make $f$ monic, write $`d=k-m`$ and set

$$
H=\prod L_j^{n_j},\qquad U_i=\prod L_j^{\lfloor i n_j/6\rfloor}.
$$

The input is $`g=fQ+HT`$ with $`\deg_t g\le d`$. It suffices to represent $`BQ\bmod(f,U_i)`$ in degree $`k-5+i`$ with powers of $t$ below $`h=d+i-1`$. Project multiplication by $`U_i`$ modulo $f$ to powers $h$ through five. For $`h\le3`$ the line condition forces the maximal minors to have codimension at least $`h+1`$ by successive monic division, including repeated factors.

The Buchsbaum–Rim shifts handle the high powers. For $`i=1,\ d\le2`$ use the associated primes of the cokernel. At each, the gcd has degree $`d+1`$ and contains the full multiplicities of its branch roots. After completion its lifted factor $V$ divides $`U_1`$ modulo the coefficient ideal presenting the cokernel. Thus $`V^2\mid H`$ there. Since $`V\mid g`$ and $`\deg_t g\le d`$, we get $`g=0`$ there and then $`V\mid Q`$. This also treats nonreduced structure.

**Details and replay.** Extract [`skew-contacts.zip`](https://github.com/user-attachments/files/37093654/skew-contacts.zip), read `proof.md` and run `python -B -X utf8 directions.py` with SymPy 1.14 and python-flint 0.9.0. All 70 four-factor matrices have full column rank 816 modulo 101, and all five section checks have rank 1140. The criterion can fail at special points. Multiple ordinary points remain outside this argument.

Prepared for `rbajaj5` with OpenAI Codex. No independent human review, Lean verification or solve claimed.
