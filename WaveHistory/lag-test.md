# 27D · Independent calculations and precision

[Reader explanation](lag.md) · [Proof](lag-proof.md) · [Protocol](lag-protocol.md) · [Reproduce](README.md#reproduction)

## Three routes through the calculation

[Code](lag.py) gives three calculations for the same fixed guide.

1. Propagate the actual amplitudes. At each step rotate into the two eigenpolarizations, shift one array, pad the other and rotate back. Sum squared amplitudes in each final slot. Use this distribution for simulated launches.
2. Calculate the timing observable backwards. Start with the diagonal matrix of final bin numbers, each repeated twice. Pull it back by the isometry of each section. Subtract its trace part and calculate the rank of the span of the calibration observables. Fit the target **operator**, independent of the unknown input, using this span. The removed trace parts determine the intercept.
3. Recover the three complex correlations at each required separation from the scalar means, then update the reduced list. Neither the input amplitudes nor the measured time distribution are supplied to this prediction.

For seed 270400 the [rank checks](lag-rank.csv) covered 24 choices of $N$ and $D$, including zero budget and a single bin. Each measured rank matched the theorem. The smallest nonzero singular value over these constructions was 0.03265 or larger with threshold $10^{-9}$. For $N=4,D=3$ the largest and smallest were 12.703 and 0.144. The inverse need not be well conditioned for arbitrary sizes. The [288 held-out cases](lag-holdout.csv) include mixed and pure preparations and variable-length sequences of polarization axes. The largest checked discrepancy or reconstruction residual was below $3.3\times10^{-13}$ against $10^{-10}$ tolerance. These finite tests address implementation errors. The theorem provides the unrestricted count.

[Relative-sign controls](lag-pairs.csv) deliberately suppress a required lag. They predict the mixture value, missing the coherent answers by half a slot. [Scalar-lag control](lag-invisible.csv) uses seed 270403 for an additional exploration. The [simple exact histogram example](lag-shapes.csv) was chosen after seeing that some random sequences change the shape while keeping the mean fixed. [Plot](lag_plot.py).

## Predeclared contrast

The four-slot input for sampling was a normalized complex Gaussian $8\times3$ array generated with seed 270401, interpreted as three weighted amplitudes. The three target sections used unit axes parallel to $(1,2,3),(2,-1,1),(1,1,-1)$ in order. Each shifted its positive polarization by one step. No state-dependent calibration fit was made. Each of 16 calibration settings and the separate target used 30,000 fresh observations drawn from its exact time probabilities with seed 270402. Counts include every slot, including the late outputs. For an ideal single excitation, total time-bin measurement is complete and there is no missing or double event.

Write the contrast as $a+\sum_i w_i\hat\mu_i$, including the target with coefficient $-1$. The coefficients and intercept are fixed by the operator comparison. Let $L_i=3+\sum d_i$ be the maximum possible slot in the corresponding setting. For independent observations, one preselected comparison has a two-sided 99% bound

$$
 r=\sqrt{\frac{\log(200)}{2N_{\rm trials}}\sum_i w_i^2 L_i^2}
    +0.003\sum_i |w_i|.
$$

This applies Hoeffding to all weighted individual measurements together. It requires an independent calibration bounding the residual error in each mean by 0.003 slot. Reject the common calibrated model if the absolute contrast exceeds $r$. There is no simultaneous coverage claim for targets selected afterwards. The predeclared precision goal is a radius of 0.15 slot or less.

| Result | Slots |
|---|---:|
| Predicted from calibration means | 2.83212 |
| Separate observed mean | 2.83827 |
| Exact input calculation, for audit | 2.84268 |
| Contrast | −0.00615 |
| Sampling allowance | 0.10612 |
| Calibration allowance | 0.02326 |
| Total radius | 0.12938 |

[Raw counts and coefficients](lag-counts.csv) · [Decision](lag-test.csv). The precision goal is met. At least 21,033 observations per setting suffice for this bound with the stated calibration. The synthetic contrast is consistent with the prediction. It is no independent evidence of a law of propagation.

## Laboratory meaning and limits

An optical implementation can use a common slot spacing such as 1 ns, two polarizations, a calibrated short input pulse shape in each occupied slot and time-independent delay lines. A 0.003 slot allowance would mean 3 ps per mean including bias in bin assignment, relative delay, unitary rotations, losses, preparation drift and time origin. Characterize these with bypass, prepared polarization and single-bin references. Include uncertainty in the coefficients when evaluating the net bias. For a physical clock with overflow or ambiguous events use an expanded support bound, or charge each unresolved event the full allowed range and verify that a nominal outcome exists. Include failed launches and report the complete time histogram separately. The comparison is local and has no remote setting. A failure would first challenge the shift, phase, calibration and stationarity premises. Either ordinary coherent waves or quantum mechanics can produce these predictions.
