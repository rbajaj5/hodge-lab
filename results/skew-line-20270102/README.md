# The sixfold line with two prescribed ordinary points

**2 January 2027.** The [54 earlier tests](../skew-multiple-20270102/jets.md) on this line covered degrees 12–14. We now have an all-degree argument for the same three contact profiles and every pair of ordinary orders. Neither of the two rows of [Benjamin Diamond’s test](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-20987964) can gain rank. This closes a specific family that failed the earlier coprimality hypothesis. Other points, other contact profiles and other valuations remain open.

In catalogue coordinates on `one-reflection-skew` take the $`c`$ vertex and $`[1:0:1:0:\mathrm i]`$. The joining line meets the branch only at $`c=0`$, with multiplicity six. Take $`c`$ or $`c-b-d`$ with order and weight 12, or both with order and weight six each, in addition to the point conditions. Write $`d_0=k-m`$ and $`\delta=k-n`$ for degree minus the respective ordinary orders.

| Range | Argument |
| --- | --- |
| Either difference zero | [Projection of each section](line.md#boundary-cases) |
| Both differences at least two | [Weighted leading form and simultaneous correction](line.md#why-the-common-root-helps) |
| $`d_0=1`$ | [Projection from the vertex](vertex.md) forces $`\delta\ge12`$ for a nonzero input |
| $`\delta=1`$ | [Projection from the oblique point](reverse.md) forces $`d_0\ge29`$. [The final lift](lift.md) imposes the other point in row five |

**Where the variables matter.** The point conditions bound powers in the coordinates $`v=c-a,a`$. In the projection from the oblique point we keep $`x=v`$ but use $`t=c`$. With $`t`$ fixed, increasing $`x`$ changes $`a`$ too. An initial draft treated $`p`$ as the $`x`$ vertex in these coordinates. In fact $`p`$ has $`t=x=1`$ and $`N=0`$. The safe bound on the $`x`$ degree is $`d_0+1`$ when $`\delta=1`$, so rank 60 gives 29 in place of the draft's 30. This still suffices for all homogeneous lifts. The reverse argument also keeps separate names for coefficients in the ambient ring and their classes after imposing the two local equations.

## Checks and limits

Start with [the exact input](https://github.com/hodge-computer/sextics/blob/8d14c89b7d19f5c8b79a2b813032ac75c409dee9/data/one-reflection-skew/instance.rec). Its Git blob is `2eb2d72427b8cca49a49029c930fe4aa88b81720`. The scripts use Python 3.11, SymPy 1.14 and python-flint 0.9.0 with assertions enabled. Keep `instance.rec` next to the scripts or in the earlier `skew-moving-20261230` folder. Compare parsed standard output to the corresponding JSON.

~~~text
python -B -X utf8 line.py
python -B -X utf8 vertex.py
python -B -X utf8 reverse.py
~~~

- [line.py](line.py) checks the two leading forms and the constants in [lift.md](lift.md). Each section’s partials span degree 17 modulo 101, so a nonzero minor lifts to characteristic zero, excluding projective singularities. A smooth surface hypersurface in projective three-space is integral since components would intersect. A Gröbner basis pilot reached a 30-second limit. The [saved ranks](line.json) use direct homogeneous spans instead.
- [vertex.py](vertex.py) checks the coefficient identities and the two nonzero [determinants](vertex.json) used at the vertex.
- [reverse.py](reverse.py) checks [three affine ranks and seven height tests](reverse.json) modulo 101. Only the full ranks are lifted. The scripts do not certify the local lifting proof or a sextic solution.

## Run card and figure

Start from Hodge Lab `6e929d925687a061acb11636b0cbf95f2f8bb9a4`. Try to find a rank increase on the previously exceptional line or bound the family in all degrees. Use roughly 70% of the research effort here and 30% on [pure octics](../klein-octic-20270102/README.md). Use short CPU-only processes, at most 60 seconds each for the calculations, with a 45-minute research budget. Stop at these contact lists and the octic pure-weight tests, recording unresolved cases. The vertex and reverse calculations supplied separate boundary arguments. The combined proof uses their checks with the weighted bound, the corrected coordinate convention and the local-to-global lift. All roles used Codex. No independent human review, Lean check, protected replay or acceptance.

Run [plot.py](plot.py) from the notebook with Matplotlib after generating both sets of results. The left panels show how many binary monomials fit both bounds in one example. The right panel compares the initial and remaining single-weight coordinates and the effect of sharing coefficient products in weight two. The figure cannot establish the all-degree argument or exclude mixed octics.

![Binary powers in the skew correction and pure octic weights remaining](bounds.png)
