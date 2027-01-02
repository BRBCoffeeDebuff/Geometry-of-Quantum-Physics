# Checking angular refinement

[Reader](neardark.md) · [Protocol](neardark-protocol.md) · [Proof](neardark-proof.md)

Run [neardark.py](neardark.py) and [neardark_plot.py](neardark_plot.py) per [Replay](README.md#replay). Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8. Six CSVs and the PNG reproduced byte for byte in a fresh directory. For an optimizer-independent check of the saved construction, from OpticalStates run

~~~sh
python3 -B -c 'from neardark import proof; print(proof()[0])'
~~~

* [Numerical fits](neardark-data.csv) start with a 15-degree grid and concentrate nodes at offsets of 2.25 and .405 degrees around 30, 90 and 150 degrees. Half-angle tangents are rounded on a grid of $10^{-8}$. HiGHS feasibility tolerances $10^{-9}$. These values are exploratory. A further exploratory 30-axis floating run suggested a gap around $5\times10^{-8}$ with very little numerical slack. It was excluded from inference. For the extension run the same fit with knots(3). The [uniform grid](neardark-grid.csv) checks the analytic conversion. It fails to exclude the ideal state.
* The [stored law](neardark-rules.csv) and [tangents](neardark-nodes.csv) reconstruct the [budget](neardark-budget.csv) exactly. The optimizer uses only ordered representatives. The verifier sums all permutations before dividing out the number of distinct orders. It rounds probability costs upwards in units of $10^{-14}$. Using an uncorrected floating solution would leave small errors and would fail as an exact certificate.
* [Arbitrary angles](neardark-test.csv) compare local integrations plus repairs with the complex quantum channel, including the dark triple, an offset of .001 radian, equal dials and twelve held-out triples with seed 4908. Maximum error over eight probabilities below $1.6\times10^{-15}$ against $10^{-8}$ tolerance. This check includes the full subset expansion. The exact proof covers the continuum.

## What could we measure?

Use [49E's apparatus](twodials-check.md) and [49G's replacement control](switches-check.md) with the specified replacement rate. Analyze every launch, recording missed detections, all signs and timestamps before comparing settings. Both laws have identical independent erasure statistics and unconditional local marginals. No sample size or sign test distinguishes them. The earlier arrow test remains the appropriate test of projected arrows. Nothing here predicts hidden response times.

As a precision scale only, at the dark triple and independent .90 efficiency the new three-minus rate is $.9^3/(4\times10^6)$ per launch. Seeing none in 26 million independent launches has probability below .01 under either description of the diluted source. This would challenge that calibrated rate only. Background, phase drift, detector errors and the replacement apparatus must be measured independently to comparable absolute precision. This is an ideal sensitivity calculation, not a proposed run. At any setting, dilution changes the ideal distribution by at most two parts per million in total variation. A detector mechanism with a different noise law need not satisfy this equivalence.
