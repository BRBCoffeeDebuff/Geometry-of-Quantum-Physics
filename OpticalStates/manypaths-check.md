# A failed many-path design and a better direct control

[Reader](manypaths.md) · [Proof](manypaths-proof.md) · [Literature and protocol](manypaths-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B manypaths.py
OPENBLAS_NUM_THREADS=1 python3 -B manypaths_plot.py
~~~

The [deterministic table](manypaths-data.csv) uses $c=2$. For a pair with an added quarter per path the squared norm is $m/16+5$. The dark rate tends to $(1-e^{-1/8})/2$, about 5.88%. The [angle simulations](manypaths-sample.csv) separately sample 20,000 actual vectors per size, including 127 and 1,024 paths. They use seed 5222, with projected zero-sum versions as controls. Direct normal quadrature agrees within $3.4\times10^{-16}$ against $10^{-9}$. The maximum standardized discrepancy of the sampled overlaps was below 1.99. Different waveforms share angles here and are not independent data sets.

[Planned comparison](manypaths-power.csv). A calibrated device would apply independent small phase changes to physical modes in a controlled branch before recombination. Check the joint angle distribution, especially common-mode suppression, against an external reference. Require a validated distributional and readout error of at most .0005 in probability including missed controls. Under at least 10% weight one quarter or more from the nearest integer, the dark rate is at least .00537515 after allowance. For an ordinary first-path pair on 1,024 paths the worst allowed dark rate is .00439104. Missing controls count as dark.

Reject the stated contamination with at most **39 dark in 10,000** independent trials. Size is below .02158 with .025 reserved for calibration, but power is **only .257**. Even 50,000 launches fall short of .9 in this calculation. The registered design fails.

For comparison the dark probability on a single controlled $2\pi$ turn is $\mathbb E\sin^2(\pi Q_1)$. Under the same null it is at least .05, and it vanishes for integer orders. With the same absolute bias and an accurately realized whole turn, at most 15 dark in 500 independent launches would have conditional size below .0223 and power over .999. This is a separate alternative. Without a spectral bound a small angle error need not be a small probability error. Neither finite test proves exact integrality.
