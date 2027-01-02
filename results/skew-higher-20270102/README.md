# Multiple higher contacts in the skew test

**2 January 2027.** For the five coordinate sections and the all-ones point, [our line criterion](proof.md) rules out a rank increase in either row in every degree. For example, the simultaneous weights and orders $12,18,24,30,36$ are covered for every ordinary point multiplicity at this point. One can vary the weights freely and use any positive orders up to those weights. The same conclusion holds on a nonempty open set for each fixed finite number of hyperplanes.

This treats one point. It leaves several points and special line configurations open. In particular the $c$-vertex example at the end of the proof fails the criterion. That failure does not give a certificate. There is also a [separate argument for two kinds of curve centers](curves.md) with multiple contacts of weight at least twelve, using the [earlier auxiliary divisor result](../skew-linear-20270102/orders.md).

## Run card

The [previous two-point tests](../skew-linear-20270102/README.md) left open how high contact orders interact. Instead of fixing degree bounds, ask whether the interpolation problem reduces to four incidences on a line through a single ordinary point. A line with total selected intersection multiplicity at least four would obstruct this method. A positive rank difference in Diamond’s test would be the desired detection. No such difference is claimed here.

- Start from Hodge Lab `98e04581c12c25ad4147c545ff3d9b16a4d1f4ee` and the [skew record](https://github.com/hodge-computer/sextics/blob/8d14c89b7d19f5c8b79a2b813032ac75c409dee9/data/one-reflection-skew/instance.rec). Use [Diamond’s linear test](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-20987964) and the same branch and rows as before.
- Allocate roughly 70% to this test and 30% to the [eight Klein supports and the size-ten extension](../klein-nine-20270102/README.md). Limit the research batch to 45 minutes. Stop after five section checks, all 70 line tests, the algebraic cases of the proof and at most one Klein split per support through size ten. Archive replay and publication checks are separate. CPU only.
- The geometry work supplied projected multiplication, shift bounds and a local divisibility argument. The checker challenged multiplicities in the low-degree cokernels. The combined proof uses all repeated factors and the coefficient ideal before passing to reduced points. The computational check supplied the missing incidence hypothesis. The curve argument separately uses the signed auxiliary divisor criterion. The Klein work used all nonzero output weights. All work here used Codex. These are mathematical arguments with exact finite checks, without independent human review, formal verification or an accepted solution.

## Reproduce the line tests

Use Python 3.11 with SymPy 1.14.0 and python-flint 0.9.0, assertions enabled. [The script](directions.py) reads the [existing instance](../skew-moving-20261230/instance.rec) or a local `instance.rec`. Compare parsed UTF-8 output with [the record](directions.json).

~~~text
python -B -X utf8 directions.py
python -B -X utf8 plot.py
~~~

All 70 degree-15 matrices of size $1325\times816$ and five degree-17 matrices of size $1820\times1140$ have full column rank modulo 101. Thus full minors lift. This checks the hypotheses of the proof. No degree cutoff on $g$ is inferred from a finite sample of $g$.

[The plot script](plot.py) uses Matplotlib and the two saved JSON runs. The left panel groups the four factors by repetition pattern. The right distinguishes direct exclusions, exclusions needing one split and larger supports left untouched. Neither panel tests existence of a primitive.

![Line incidence ranks by multiplicity and Klein exclusions by size](search.png)
