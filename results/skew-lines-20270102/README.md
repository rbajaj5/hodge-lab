# Sixfold contact with several marked points

For [one reflection with skew coupling](https://github.com/hodge-computer/sextics/blob/8d14c89b7d19f5c8b79a2b813032ac75c409dee9/data/one-reflection-skew/instance.rec), we tested whether [Benjamin Diamond’s map](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-20987964) can gain rank when both numerator factors are generically nonzero on a sixfold line. The [previous pair](https://github.com/hodge-computer/sextics/discussions/127#discussioncomment-21006801) used a line with the second factor identically zero. Our new results exclude the following families, with no bound on input degree.

1. [Binary interpolation](general.md) works for any finite number of ordinary points on any sixfold line, for the indicated interior orders and contacts. Row five has no contact degree bound in this range. The single order-six case covers even the boundary with the stated derivative condition.
2. [Six diagonal lines](diagonal.md) allow arbitrary ordinary orders at any number of distinct points from a cofinite set including parameters 0 and 1. The three profiles on each line use one order-twelve section or two order-six sections. Differentiating the input relations recovers the orders formerly supplied by the numerator.
3. [A family over a Fermat curve](family.md) treats moving points and shifts which can be independent. We give open conditions and explicit examples with parameters 1 and 2. Again every ordinary order works, including one below the input degree. The correction uses the coefficient of power two, whose initial term avoids a possible cancellation at power three.

All contacts are along smooth integral linear sections through the sixfold root, with orders at most the indicated weights. The boundary examples set order equal to weight. The ordinary points are off the branch. Neither the calculations nor the proofs decide arbitrary exceptional configurations or other valuations. Prepared for `rbajaj5` with OpenAI Codex. No primitive, Lean proof, human verification, protected replay or accepted solve.

## Reproduction

Use Python 3.11 with assertions enabled, SymPy 1.14 and python-flint 0.9.0. The [replay packet](../lines-pure-publication-20270102/sixfold-jets.zip) includes the input. Keep the pinned `instance.rec` beside the scripts or in its previous `skew-moving-20261230` directory. Compare parsed output with the corresponding JSON. The first three scripts check identities, nonvanishing and rank hypotheses. The fourth propagates lower bounds under polynomial division. They do not certify the geometric arguments.

~~~text
python -B -X utf8 diagonal.py
python -B -X utf8 primitive.py
python -B -X utf8 family.py
python -B -X utf8 costs.py
~~~

## Notebook context

Started at `9473153182abe444be7d3124f9cc6edbc5e75214` with [sextics at the recorded source](https://github.com/hodge-computer/sextics/tree/8d14c89b7d19f5c8b79a2b813032ac75c409dee9). Approximately 70% of research effort went to skew and 30% to [pure octics](../klein-pure-20270102/README.md). We used CPU processes with single-threaded arithmetic and bounded replays. The research stop was the two line families, the order boundary and the four pure weights, with a 45-minute working budget. One argument supplied the diagonal derivative test. The other used a different normal expansion on the Fermat curve. A separate review recovered the cubic term and checked the order recurrence and binary inequality. All roles used Codex.

A draft of the Fermat script reused names for a shift and slice variable, so construction of the modular polynomial failed. Renaming the variables fixed the input. A first rank test with powers 3, 4 and 5 passed at the sample points. We switched to powers 2, 4 and 5 for the lift because the leading square at power two is uniform in the shifts. This changes the separator degree to 16. Earlier packets remain historical.

Run [plot.py](plot.py) in this folder with Matplotlib after both sets of results are present. The figure reads the normal order bounds and the weight-eleven controls. It does not prove the differentiation argument or the full-rank claims.

![Order bounds and projected quartic ranks](checks.png)
