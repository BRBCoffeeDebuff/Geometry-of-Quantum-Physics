# 32Z · What if the source sometimes sends a much higher energy?

[Research record](README.md) · [Frozen test](finiteband-protocol.md) · [Proof](finiteband-proof.md) · [Previous result](ramp.md)

Imagine hearing only the first 384 notes available to a wave on a ring. A very energetic launch can still play several of those notes together. If two are already audible, nothing that happens to the higher notes can turn that report into exactly one. Counting the familiar notes is enough to limit how convincing an unfamiliar launch can be.

**Result for one specific quantum source.** Add one electron to a filled ladder without leaving any vacancies. If an ideal number check reports one collected density oscillation on at least 82% of launches, two independent copies must give opposite-output counts on at least **9.685% of all attempted pairs** under the conditions below. The [earlier calculation](ramp.md) needed a response guarantee extending to arbitrarily high frequencies. The same lower bound survives with 384 calibrated input harmonics. The input may have an unknown mean energy, or even none finite.

![The upper bound falls through the required ceiling before harmonic 384. A counter that reports any number as one gives a very different curve.](finiteband.png)

## What changed

At a fixed energy, count groups of energy steps by [the cycle construction](orbital.md). Each group of size $j$ plays the $j$th harmonic. For a launch above the calibrated range, the expected number collected within that range is at least 1.79269. Large downward fluctuations are limited by the exact variance. This puts a ceiling of 74.046% on the chance of exactly one collected anywhere. That ceiling lies below the last 74.935% score needed in the [interference calculation](finiteband-proof.md). The proof controls coherent combinations too. Simply averaging fixed-energy purities would miss those combinations.

A failed shortcut was to measure the mean energy from finite samples, then dismiss all high grades. A source can send something arbitrarily energetic once in a hundred million launches. [Half a million clean samples](finiteband-outlier.csv) are still likely. Such samples cannot establish an upper bound on an unrestricted mean.

## What would the instrument measure?

On a chiral ring prepare one additional electron above a filled sea with no holes. At harmonics 1–384 split each passing density wave into a collected and a lost mode with the [specified ramp](finiteband-proof.md). Dump higher modes before the number check for a finite downstream calibration. On one set of launches measure the fraction with exactly one collected quantum, preserving its frequency superposition. On independent paired attempts send two such successes into opposite inputs of a balanced mixer. Count pairs with a detection at each output, keeping failed preparations in the denominator with zero coincidences. Use .9 efficiency for each output across all admitted modes. Separately verify number resolution, vacuum noise, matched modes, lack of timing correlations, mixer balance and downstream efficiencies. A simple power meter or threshold click cannot implement this test.

**Example and control.** With everything above 384 blocked and energy 385 steps above the charged ground state, exactly one occurs with probability .36059. An instrument reporting **any** collection as one gives .99738. With the higher modes open the true single probability is .36319. [Fifteen simulated challenges](finiteband-stress.csv) include an irregular response, with 65,536 independent permutations per case. All agree with the recurrence within 1.62 binomial standard errors. The [band scan](finiteband-data.csv) is deterministic. The first cutoff to pass this particular comparison is 376. Smaller cutoffs may work with a tighter inequality.

## Price of a calibration guarantee

For each of 377 nominally blocked or fully open modes require 400,000 independent one-quantum probes with no error. The one-sided binomial error bound is $1-(.001/384)^{1/400000}$. For each of seven partially transmitting modes use a million probes and a two-sided Hoeffding radius $\sqrt{\log(2\cdot384/.001)/(2\cdot10^6)}$. By a union bound the simultaneous error risk is at most .001. Accept the profile only when the sum of observed absolute deviations plus these radii, each divided by harmonic number, is at most .001. This assumes a stable linear response, calibrated probes and accurate count readout. Single probes alone cannot certify independence on multiparticle inputs.

This expensive design takes **157.8 million probes**. The [synthetic calibration](finiteband-calibration.csv) gives .000547 after allowances, including [partial channels](finiteband-partial.csv). Real imperfections can make it fail. The previous [single experimental decision](ramp-test.csv) uses 524,288 independent launches and separately that many independent paired attempts. With other absolute biases bounded by .001 per rate, reject only if measured singles exceed .824 **and** opposite-output coincidences fall below .09285. Under the model one of those two deviations costs at least .003. The false rejection risk is at most $.001+\exp(-2\cdot524288\cdot.003^2)<.001080$ including the profile check. This is one proposed test, shared with 32Y. No experimental data were collected.

A source of identical pure single waves mixed with silence at the same rate gives zero ideal coincidences here. The test targets the specified electron preparation and converter. Conventional quantum theory gives the bound itself. The oscillation ladder and the unit of action entered the calculation at the start.

[Reproduce the results](README.md#replay) · [Exact calculation](finiteband.py) · [Rounded certificate](finiteband-certificate.csv) · [Figure code](finiteband_plot.py)
