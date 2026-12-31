# 43Y · Binary law checks and one prospective test

[Physical picture](threepoints.md) · [Theorem](threepoints-proof.md) · [Protocol](threepoints-protocol.md)

Use the [pinned environment](README.md#replay). From the root run

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/threepoints.py
python3 -B OpticalStates/threepoints_plot.py
~~~

[Code](threepoints.py) · [Curves](threepoints-data.csv) · [Plot](threepoints.png)

## Deterministic and randomized checks

1. [Harmonic gap](threepoints-gap.csv) integrates squared three-term sums for normalized zonal harmonics with independent Legendre recurrence, Gauss heights and uniform longitude. At 110 by 256 and 150 by 320 nodes, maximum discrepancy up to degree 100 from the spectral prediction is below $1.64\,10^{-13}$, within $10^{-10}$. The proof controls higher degrees. Coarse results are retained.
2. [Stress tests](threepoints-stress.csv) use NumPy generator seed 43025, fresh Haar trines, noncoplanar tests and separately drawn triples, with prefixes of 300, 3,000 and 30,000. A direct symmetric eigensolver tests contrast matrices. Violation means the scalar defect exceeds $10^{-9}$. With 30,000 settings the plateau table violates the four-setting condition on 84.95% of these draws, estimated standard error 0.21 percentage points. Its held-out defect is 0.133975 and its minimum held-out eigenvalue is $-0.06440$. The proof establishes all triples. The cube, fifth and held-out eleventh Legendre laws have no observed violations but miss the mean. The circle example fails on the sphere. The missed-event control sets 4% of attempts to no independently, giving 0.24 at 120°, diagonal contrast 0.92 and scalar defect 0.1344. Conditioning on success would obscure the error.
3. [Continuous distortions](threepoints-bias.csv) use the latitude twist of [43W](raycost.md), whose global arrow representation ensures the premise. The average match at 120° is integrated independently from the mean squared prediction error on two uniform inputs, where the difference in longitude is integrated analytically. At twist strength 0.1, mean excess is about 0.00025. The squared probability error averages 0.000222 against a bound of 0.192. The instability of using an exact calibration with finite data matters. These are quadratures, separate from the stress sampling.
4. [Detector calculations](threepoints-pairs.csv) evaluate a spinor and a tensor cube with an explicit parity operator. At 30°, the one-copy rate is 0.933013, the cube gives 0.824760 and the plateau gives 0.75. The latter is a table, with no proposed fundamental device.

## What a binary instrument can test

Use one calibrated two-level system per trial. Prepare a direction and measure along a second at 120° with a fresh common uniform rotation. The binary aligned projector is $(I+t\cdot\sigma)/2$. The standard one-copy trace prediction is 0.25. The comparator uses three independently prepared identical systems in the same trial, the same analyzer on each and the product of their signed answers. Its mean contrast is $(-1/2)^3$ and the positive rate is $7/16$. Classical wave polarimetry gives intensity fraction 0.25 on one arm. A classical sampler of signed outcomes with that same law also gives the parity rate. The resources and readout of the comparator are different. This is a test of response laws, with a conventional positive control.

Calibrate the separation, preparation fidelity, common rotations and sign discrimination independently. Monitor hidden repetitions, missing records, analyzer leakage and drift, scoring missed or invalid launches as no. To use the primary rule, bound total probability error by 0.01875 for each hypothesis. Even the simulated 4% general erasure can exceed this budget on high-rate settings. For independent launches reject the one-copy prediction toward the specified alternative at **75 or more yes readings in 219**. [Worst-case binomial tails](threepoints-sampling.csv) give size 0.00972 or less and miss 0.00870 or less. All other variants are deterministic or simulated controls.

A rate near 0.25 does not by itself certify any other angle. Most importantly, the plateau passes that test. Estimating the four-setting inequality requires separately prepared binary pairs with confidence intervals for all entries. Global validity cannot be established by a finite grid alone. A failed calibration challenges the stipulated apparatus or the conjunction of assumptions. There is no observed departure from conventional physics.
