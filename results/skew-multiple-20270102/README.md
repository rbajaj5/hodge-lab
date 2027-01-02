# Multiple points and exceptional lines

**2 January 2027.** In [Benjamin Diamond’s linear test](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-20987964) for `one-reflection-skew`, we obtain all-degree exclusions for several configurations. The aim was to find an input where the output rank increases. We found no such input.

## Scope of the results

Use the two rows $`(i,B)=(1,ad),(5,a^3d^3)`$. At distinct smooth integral linear sections prescribe weights $`(w_j,1)`$ and orders $`1\le n_j\le w_j`$. For the several-point arguments take $`W=\sum n_j\ge24`$.

- [Multiple-point proof](multi.md). For fixed contact orders, a general pair, any fixed finite number of general points on a line, and a general noncollinear triple interpolate in both rows in every degree. Generality concerns the configuration including the sections. The ordinary orders are arbitrary. A separate inequality handles more projected directions in some cases.
- [Exceptional projection](exception.md). The $`c`$-vertex can select a sixfold root. A weighted polynomial calculation covers simultaneous sections from a pencil and also general shifts for one point. This extends the single central section of [Diamond’s January note, p. 17](https://github.com/user-attachments/files/37082506/skew-support.pdf). The [additional central-section note](central.md) is a working extension with a remaining row-five case. None of the other results needs that extension.
- [An explicit triple](vertices.md). For $`L_j=c-j(b+d+e)`$ with $`1\le j\le4`$, use the $`c,a,b`$ vertices with largest ordinary order at $`c`$. A sixfold line violates our [previous one-point hypothesis](../skew-higher-20270102/proof.md). The new argument still excludes a rank increase. The proof also gives the $`c,a`$ pair in either order. See the [four section tests and plane matrices](pencil.json).
- [Both points on a sixfold line](jets.md). Here a separate coprimality hypothesis fails. In [54 exact tests](secant.json) over the Gaussian rationals, none gave a rank increase. Only 15 had inputs beyond multiples of $`f`$. The result is limited to the specified degrees, orders and sections.

## Run card and dependencies

Start with Hodge Lab `d4f05e00cd85521ffc9470ba0c31a119b041f1de` and [sextics `8d14c89`](https://github.com/hodge-computer/sextics/blob/8d14c89b7d19f5c8b79a2b813032ac75c409dee9/data/one-reflection-skew/instance.rec). The intervening display fix affected no mathematical inputs. The working budget is 45 minutes for research, approximately 70% for skew and 30% for [Coupled Klein](../klein-eleven-20270102/README.md), followed by replay and publication checks. Use bounded CPU runs and no GPU.

The geometry work supplied local jet lifts along a projected point or line. The algebra work replaced the failed one-point line bound at the $`c`$-vertex using weighted coefficients. The combined check put these arguments on the same explicit triple, checked both orderings of the secondary vertices, and tested a pair on the exceptional line itself by adapting the [two-point code](../skew-linear-20270102/jets.py). The separate Klein calculation reduced the question to three cases. A second implementation checked the required rank drops. These roles all used Codex. The proofs are unformalized and the finite calculations address specific hypotheses. There was no independent human review, protected verification, primitive construction or accepted solve.

We stopped the skew search at the general and explicit configurations above and the weight-12 two-point grid through degree 14. The remaining challenge includes arbitrary points on bad joining lines. For Klein the large-support question ended once all three cases reduced to the earlier four weights. The computations here do not address new denominator degrees.

## Replay and visualization

With Python 3.11, python-flint 0.9.0 and SymPy 1.14.0, leave assertions enabled and compare the parsed output of [pencil.py](pencil.py) and [secant.py](secant.py) with the matching JSON records. Use Matplotlib for [plot.py](plot.py) after the two result folders are in place.

~~~text
python -B -X utf8 pencil.py
python -B -X utf8 secant.py
python -B -X utf8 plot.py
~~~

The left panel shows actual input dimensions after removing branch multiples. The right tracks the three cases of the Klein calculation, splitting on the coefficients of $`Y_1^2\partial_{Y_0}`$ and $`Y_1^2\partial_{Y_2}`$. The plot describes the finite tests. It cannot establish either the lifting argument or the four-weight endpoint.

![Dimensions on the sixfold line and surviving coordinates by round](search.png)
