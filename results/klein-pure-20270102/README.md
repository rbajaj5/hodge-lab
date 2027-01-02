# Coupled Klein · only weight zero remains among pure octics

For the [fixed input](https://github.com/hodge-computer/sextics/blob/8d14c89b7d19f5c8b79a2b813032ac75c409dee9/data/klein-coupled-character/instance.rec), work over $`\mathbb C`$ with denominator class nonzero modulo $`G=7F`$ and lying in one weight modulo 14. The [earlier calculation](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-21006800) left four weights. We tested all four.

* [Weights 1, 9 and 11](doublets.md) are excluded. A common denominator factor forces a normal component of the numerator to vanish on a coordinate section in weight 11. This supplies the missing constraint without removing the factor.
* [Weight zero](zero.md) is open. The cubic field parametrizing the denominator must fail to preserve at least one of the ideals $`(Y_j)`$. The excluded linear space has dimension 33 inside 45. A candidate outside that space can still have components inside it.

If just one of the twelve extra coordinates is nonzero, it must be a pure cube, and all three off-diagonal X coefficients vanish. See [the single-coordinate checks](zero.md#one-extra-coordinate).

Mixed denominators are outside the argument. No certificate, protected check or accepted solution. Prepared for `rbajaj5` with OpenAI Codex. The calculations build on [Kristoffer Josefsson's colon computations](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-20323385), [Josh Diamond's second-order condition](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-20839792) and the [full bracket projection](https://github.com/hodge-computer/sextics/discussions/116#discussioncomment-21002910).

## Replay

With Python 3.11, SymPy 1.14 and python-flint 0.9.0, leave assertions on. In the [replay packet](../lines-pure-publication-20270102/klein-pure.zip) all dependencies are adjacent, including the earlier normalization and the two prerequisite checks. In Hodge Lab see [the earlier normalization](../klein-octic-20270102/README.md) and [script](../klein-octic-20270102/octic.py). In that layout run the first two commands from the earlier folder and the rest here. Compare parsed standard output to the corresponding JSON files.

~~~text
python -B -X utf8 octic.py colon
python -B -X utf8 octic.py partial
python -B -X utf8 doublets.py
python -B -X utf8 control.py
python -B -X utf8 zero.py reduce
python -B -X utf8 zero.py finish
python -B -X utf8 single.py
python -B -X utf8 cubes.py
~~~

The two `zero.py` commands match `zero-reduce.json` and `zero-finish.json`. The final ten indices from the reduction must equal the ten used in the last check. The [controls](control.json) isolate where a quartic span becomes full. Each span calculation uses cleared integral relations from rational elimination before the modular full-minor test.

## Notebook context

Starting revision `9473153182abe444be7d3124f9cc6edbc5e75214`. This was the smaller part of the [joint batch](../skew-lines-20270102/README.md). The two checks used separate branch arguments. A further coordinate enumeration matched the branch indices and ten-coordinate handoff. The [shared figure](../skew-lines-20270102/checks.png) illustrates the controls. It cannot certify the eliminations. The proof notes record the unsuccessful pilots. In a preliminary pilot adding one omitted coordinate at a time, modular square tests isolated six. For the six pure cubes a single round of division and linear multiples failed to isolate the corresponding squares over the rationals. No exclusion uses this pilot. The app restarted during a follow-up. We repeated the single-cube projection from the saved driver and then added the square tests in the final version.
