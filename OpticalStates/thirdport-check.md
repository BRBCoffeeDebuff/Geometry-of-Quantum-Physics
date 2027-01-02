# Probing the entire output channel

[Reader](thirdport.md) · [Proof](thirdport-proof.md) · [Literature and protocol](thirdport-protocol.md)

Run in OpticalStates under the [pinned environment](README.md#replay).

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B thirdport.py
OPENBLAS_NUM_THREADS=1 python3 -B thirdport_plot.py
~~~

[175 rows](thirdport-data.csv) directly apply local gates to the tensor product of a signal, a reference copy and two shared control words. Control words stay orthogonal. All signal occupations, the reduced state including an external register, and the joint environment projection are retained. Seed 54024 gives complex probes. The code separately applies all single-site raising matrices to the reference wave and checks the rank of their columns, including its loss for two sites. The incidence matrix of the normalized pair sums has Gram matrix $(m-2)I+\mathbf 1\mathbf 1^T$. Seven preparations, five gate choices and five inputs are exact tests, without time steps or sampling. Largest density matrix Frobenius discrepancy for controlled exchanges was below $4\times10^{-16}$ at tolerance $10^{-9}$. Agreement on these examples checks the implementation. The projection proof establishes necessity.

An alternating half rotation between the light and its copy preserves the matched binary wave. At 60/30/10 it gives only 80.2% reference environment return and 12% probability of zero or two terminal units even for the matched input. With 70/29.9/0.1 the return is 99.76907%. This is a useful warning about a weak third mode.

### A proposed out-of-sample test

Use the engineered 60/30/10 source, coherent inverse preparation for the signal and, separately, for the store. The middle phase reversal gives $r=(0.6-0.3+0.1)^2=0.16$. Calibrate $A=P(1\mid 1)$ by injecting only arm one. Predict recombination success $S=0.16+2.1(1-A)$ with no further fit. A classical table of replacements can reproduce local rates. The conventional coherent calculation uses superpositions and predicts the full channel. A thresholded counter alone cannot certify the prepared state.

For one primary pair of settings use 4096 independent launches per setting. Reject the specified prediction at 1% if $|\hat S+2.1\hat A-2.26|$ exceeds $0.02+\sqrt{(1+2.1^2)\log(200)/(2\cdot4096)}$ by two-sided Hoeffding with combined calibrated bias at most 0.02. Keep every failure, multiple receipt and lost trial. Bound the contribution of unresolved records conservatively. Calibrate mode and phase references, isolation, losses, source contamination and projectors independently. For $A=0.90$ the prediction is 0.37 versus 0.16 for pure transmission with the corresponding reference. This comparison tests a specified response law under an assumed ideal calibration. A rejection may expose inaccurate reference preparation or return. A finite sample cannot establish exact purity. No physical experiment or violation of quantum mechanics is reported.
