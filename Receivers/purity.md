# 32W · What the slow waves know

A source reports one fast quantum. Send that quantum and one from an independent repeat into opposite sides of a balanced splitter. Will they always leave together?

[Counting alone](longring.md) cannot tell us. Suppose every launch has the same energy. If the visible quantum takes more of it, the unobserved slow waves must take less. Those waves can retain a record of the visible frequency, even when no one reads it. A second launch then need not supply the same wave shape.

![Visible count yield versus purity](purity.png)

## A simple way to erase the frequency clue at preparation

List possible visible frequencies down the side of a table. Across the top write the possible leftover energies. In each cell put the amplitude for that combination. If every row is a scaled copy of the first, the leftover wave is the same for every visible frequency. The visible single is then pure.

For an extra electron above a filled edge there is a precise recipe. From the first visible energy upward, multiply each successive electron amplitude by **the same complex number**. Its magnitude sets the decay and its angle shifts the time origin. This makes the rows proportional. The [proof](purity-proof.md) shows it is necessary too, when the lowest harmonic is hidden. Cutting the sequence off generally destroys exact purity.

In the large-ring limit with a fixed positive frequency floor, two optimizations give different results.

| Goal | Probability of one visible quantum per launch | Mean excess energy in threshold units | Purity within visible singles |
|---|---:|---:|---:|
| Maximize the number of singles using the best fixed energy | 82.85% | 2.649 | Tends to zero |
| Require a pure visible single at each ring size and maximize its yield | 52.76% | 2.898 | 1 |

The preparations differ in energy and bandwidth. The pure design starts its geometric sequence at the first visible grade. Preparing the usual voltage pulse would also occupy lower grades and give at most 36.79% visible singles. The pure design is a proposed source state. Its optimized rate assumes infinite spectral support and a perfect low-frequency cutoff. It gives a conditional wave shape, with all failed launches still counted in the rate. The exact result alone does not exclude a better rate for approximately pure waves.

## Same counts, different interference

For a finite example take the first resolved harmonic to be 16. Start the electron at grade 16 with successive probability ratio $e^{-0.5/16}$. Compare repeats sharing a calibrated time origin with repeats shifted **independently** by uniform fractions of one period. The chance of one visible quantum stays 53.50%. In the ideal aligned arm the two visible singles are identical. After independent shifts their average purity is only 2.99%.

A hypothetical instrument first registers the number above the floor without resolving the frequency or destroying a single. Keep both counts in each attempted pair. Only when both are single, swap them to radiation modes and combine on a balanced splitter. Score opposite-output coincidences per **attempted pair**. Both single reports occur on 28.63% of attempts. With .9 efficiency per output, the aligned coincidence rate is zero ideally and the randomized rate is 11.25%. Use separate launch clocks for the randomized arm. A common unknown shift can leave the interference intact.

Independently calibrate the nondestructive number measurement, conversion, splitter balance, relative delay, polarization, loss, dark counts, recovery and coincidence window. Extra distinguishability can imitate impurity. Require total contrast bias at most .005. For 16,384 independent attempted pairs per arm, a randomized minus aligned contrast above .03 rejects equality, with Hoeffding false alarm below .000036 and miss below $2.0\times10^{-43}$ under the stipulated ideal contrast and error budget. The stringent bias assumption would dominate real inference. The [simulated result](purity-test.csv) is .10968. [All pair categories](purity-record.csv) code 2 as two or more. There are no laboratory data here.

## Decision

The table of amplitudes gives an economical explanation of the need for a geometric sequence. In conventional quantum optics it is a rank-one condition on the joint state. The two accounts have identical coordinates and predictions. A common phase reference, quantized states, a specific electron source and the ability to count without revealing frequency are still needed. The next step is a finite-tolerance test of the trade between count and purity.

[Prior work](purity-protocol.md) · [Proof](purity-proof.md) · [Solver](purity.py) · [Finite checks](purity-check.csv) · [Optima](purity-data.csv) · [Curves](purity-curve.csv) · [Reproduction](README.md#replay)
