# Testing the spare-mode argument and its tolerance

[Reader](wholeframe.md) · [Proof](wholeframe-proof.md) · [Screen and protocol](wholeframe-protocol.md) · [696 cases](wholeframe-data.csv) · [Calculation](wholeframe.py) · [Plot](wholeframe_plot.py)

Run from OpticalStates in the [pinned environment](README.md#replay). Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B wholeframe.py
OPENBLAS_NUM_THREADS=1 python3 -B wholeframe_plot.py
~~~

## Checks

The program forms complete events from the two-by-two minors for a filled pair, the symmetric two-particle amplitude with collision normalization for two identical photons initially one per input, products for two distinguishable particles and powers for a steady field or pure wave. It also mixes outcomes continuously with their mean. The split and aligned configurations are built separately from amplitudes. Raw products are summed over records. An independent projection formula predicts the ideal second moments in a held-out complex basis. The tomography fit of 57Z is never used to generate or analyze the records.

Seed 55801. Two geometries, 12 wave orientations and 29 preparation variants give 696 cases. The original 600 checks were extended with 96 pure replacement controls. The largest error in the full-to-split second-moment identities was $5.11\times10^{-15}$ or less at tolerance $10^{-9}$. Every regular example satisfied the aligned bound and the individual squared-distance bound. For the distorted tetrahedron the identities still passed. We did not prove the regular error constants for that case. No time discretization or Monte Carlo event estimation is involved. Trials in the table are numerical configurations.

| Input in the regular analyzer | Probability outside the six allowed records |
|---|---:|
| Filled pair | 0 |
| One distinguishable item per input | 1/6 |
| One identical photon per input, otherwise matched | 1/3 |
| Steady equal powers giving four halves | 1 |

The conventional independent collision probability is $\sum_i |U_{i1}U_{i2}|^2=1/6$ here. Symmetric addition doubles it and antisymmetric addition cancels it. At total two, the simulated score of [§5](wholeframe-proof.md) is 0, 2, 4 and 10 respectively. Even tiny continuous dilution of ideal records makes the probability of an exact pattern drop to zero. The score goes to zero smoothly in that limit. Thus the left panel counts exact records for the three replacement series only. The right uses the continuous error bound.

## Conditional precision and rejection test

Use five or more physically addressable modes and a fixed rank-two preparation. Calibrate the unit from an independent total measurement. Verify dark channels, amplitude and phase response, linearity, cross talk, stability and the ability to change the unused outputs. Read analog levels or separately resolved occupation numbers, retaining zeros and over-range events. A saturating single-click meter cannot test this claim. The score bounds require the assumptions in the proof. A calibration of electronic uncertainty does not justify physical loss or setting-dependent preparation.

In each initial record evaluate the nonnegative score whose mean is $D$ in §5. It is at most 21 since the three unweighted terms are bounded by 2, $1/2$ and 4 respectively. The middle bound is the elementary symmetric mean inequality for four nonnegative numbers of sum two. Count a failure unless independent calibration and the reading interval certify a true score at most 0.001. Include every invalid or missing record as a failure.

For $100{,}000$ independent calibration trials, zero such failures gives an exact one-sided binomial upper bound $1-0.005^{1/100000}$ on the failure probability with error 0.005. Then

$$
D\le0.001+21(1-0.005^{1/100000})<0.002113.
$$

The root mean square error from one in any full direction is at most 0.03981. At one preselected output of a held-out mixer the chance of a true reading between 0.4 and 0.6 is at most $8D/(3\cdot0.4^2)<0.03522$ by Markov's inequality. With another 100,000 independent launches reject the combination of premises and calibrations if the fraction **certified inside** this interval exceeds $0.03522+\sqrt{\log(250)/(2\cdot100000)}$, about 0.04048. Count uncertain and missing records as outside for this lower test. Reserve 0.001 for simultaneous failure of the independent calibration intervals and 0.004 for held-out sampling, giving at most 0.01 overall including the initial test. This is one preselected comparison. Scanning many outputs needs a revised budget.

These are demanding proposed tolerances. No experiment has been run. A nonzero count of calibration failures invalidates this particular zero-failure shortcut. The direct score or a general binomial interval can still be used. A null result supports no inference of a universal action quantum.
