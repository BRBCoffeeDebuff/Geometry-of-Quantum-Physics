# Testing the blank contrast

[Reader guide](swapped.md) · [Proof](swapped-proof.md) · [Prior work and frozen design](swapped-protocol.md) · [Code](swapped.py) · [Graph](swapped_plot.py)

Run these commands from the root with the [optical environment](README.md#replay). Four tables and the figure replayed byte for byte. All tests are calculations without experimental data.

~~~sh
python3 -B OpticalStates/swapped.py
python3 -B OpticalStates/swapped_plot.py
~~~

**Numerical audit.** [Sector ranges](swapped-blocks.csv) use the diagonal occupation probabilities. The tail is bounded by the largest loss raised to the next photon number, falling below $10^{-12}$ for every chosen design. [Circuit checks](swapped-circuit.csv) independently exponentiate the two-mode rotation generator on each sector up to 18. The off-diagonal strength between adjacent occupations is $\sqrt{(k+1)(n-k)}$. Unitarity, the single-input curve, the two-input bound and the saturated two-photon case are checked to $10^{-8}$ or better. The grids are deterministic. At mean loss .9 and half-difference .04, the single-input extremum is .04799 at 21 photons, far above $.04^2=.0016$. The general spectral bound peaks at .05034 at 20. This invalidates a low-number extrapolation. No claim that this larger spectral bound is achievable with the same source at two rotation angles.

**Primary experiment.** Independently prepare one excitation with vacuum in the other input. Use aligned and balanced splitter settings, matched efficiencies .8 and independent dark probability .002 per gate. Use externally timed launches, randomize the order, retain all four records with timestamps, and use a period longer than recovery. Calibrate the mixing angles, spectral and temporal overlap, leakage, efficiency drift, mistiming, accidental counts and multiphoton fraction separately. The aggregate error must be at most .005 absolute per blank rate. The standard single photon predicts .1992008 at both settings. Independent decisions with the very same marginals predict .1992008 and .35856144. [The full records](swapped-record.csv) also include two photons in one input, one in each, and a coherent field of mean number one under Poisson detection.

With 500 independent launches at each setting, reject the specified one-photon model if the balanced blank count exceeds the aligned count by at least 40. [Exact binomial convolution](swapped-test.csv) gives worst-case false alarm .00315 and miss .00601 or smaller at the adverse calibration endpoints. At 400 the miss bound exceeds .01. This is one planned contrast. Other curves are diagnostics. Failure of the combined model could be a source or loss mismatch. A null result at the quoted precision would exclude the specified independent decisions with high power, without deciding why a particular detector records the pulse.

For the separate swap check use a physical input switch, record its setting and bound any extra arm-dependent loss before pooling. Relabeling software bits cannot change a double blank. The analytic mismatch allowances are additional to other budgets if the detectors are unequal. In particular a .005 allowance can by itself exhaust the nominal bias budget in a comparison involving arbitrary two-input states.
