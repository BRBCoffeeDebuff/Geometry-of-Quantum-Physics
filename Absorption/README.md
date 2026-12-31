# 30 · What happens when the light is absorbed?

[Research plan](../RESEARCH_PLAN.md) · [Project index](../README.md) · [One pulse](../ONE_PULSE.md) · [Previous phase and energy tests](../LoopPhase/README.md)

A time shift changes the relative phase of two colors. Interference with a clock can reveal it. These studies ask which clock states, meter energies and histories can coexist when the pulse disappears. They take the quantum input, amplitudes, probabilities and frequency to energy conversion as given. All experiments below are proposals. No physical data were collected.

## Replay

Run from the repository root with Python 3.12.14. Use a disposable environment. The [verifier](verify.py) starts with code and the 30F integer witness in a temporary directory and compares every generated CSV and PNG byte against this branch. Matplotlib rendering can vary with fonts and platform. Direct scripts replace the corresponding local outputs. [Shared code](common.py) includes the exact binomial design and a search for a sufficient sample size, with no claim of minimality.

~~~sh
python3 -m venv /tmp/absorption-env
. /tmp/absorption-env/bin/activate
python3 -m pip install -r Absorption/requirements.txt
python3 -B Absorption/verify.py
~~~

[Core requirements](requirements.txt) pin NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. Optional solver runs are separate because statuses and last digits depend on the solver build. Use a disposable checkout for these. Check the numerical tolerances in each entry.

~~~sh
python3 -m pip install cvxpy==1.7.5 clarabel==0.11.1 scs==3.4.0
OPENBLAS_NUM_THREADS=1 python3 -B Absorption/deposit_cone.py
OPENBLAS_NUM_THREADS=1 python3 -B Absorption/span_cone.py
OPENBLAS_NUM_THREADS=1 python3 -B Absorption/split_cone.py
~~~

## 30A · The same label statistics permit different sharp gains

28 December 2026 UTC · [Source d49dd96](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d49dd96ecdbf2094d3e9066ee9a6161ffa2162f3) · [Frozen comparison a46f5fc](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a46f5fc674cd03a4ccc53a372b3d439951e8a073) · [Closest result and search log](deposit-protocol.md) · [Finding, derivation and test](deposit.md) · [Data](deposit-data.csv) · [Solver](deposit.py) · [Plot](deposit_plot.py)

**Conditional proof and counterexample.** Ahmadi, Jennings and Rudolph §III give the unpriced phase comparison. [Sharp absorption and exact restoration](deposit-proof.md) impose an output energy as well. Two receivers identify 75% without mistakes, taking either 5 or 6 gap units. Exact pure clock restoration removes all sign advantage. A stationary reader and isolated sharp meter are premises. The action scale and the one-excitation input are still assumed.

Run deposit.py then deposit_plot.py. [Energy and phase controls](deposit-control.csv) · [Random conserving operations](deposit-check.csv) · [Optional cone check](deposit_cone.py) and [results including warnings](deposit-cone.tsv) · [Power](deposit-cost.csv). Seeds 3000101–3 in order of random unitaries, power and conic checks. Matrix tolerance $10^{-9}$, conic tolerance $10^{-6}$. Count a correct exclusive report with gain 8 and empty signal. At least 107 of 142 under the stated .003 allowance challenges the closed three-gap model. Ordinary quantum mechanics gives the same bound. Next screen how many independent signs one clock can read without replenishment.

## 30B · A finite clock and a string of arrival labels

28 December 2026 UTC · [Source ec3cf17](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ec3cf17dc290ba0e11f8fbcae045ab94af796a7c) · [Frozen comparison 614e0dc](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/614e0dc76b12376ea7289a3888a6e3e503f18489) · [Closest result and search log](sequence-protocol.md) · [Finding, derivation and test](sequence.md) · [Data](sequence-data.csv) · [Solver](sequence.py) · [Plot](sequence_plot.py)

**Conditional optima and failed independence hypothesis.** Bartlett et al. Eq. (47) and Eldar Theorem 4 supply the full-sector and symmetric message comparisons. Vaccaro et al. Eq. (21) uses commuting shifts. [Proof](sequence-proof.md) imposes two energy boundaries and permanent payments. One perfect report consumes one level of usable support on the uniform surviving branch. With errors allowed, the order of gains changes whole-record accuracy. The count of independent messages matters.

Run sequence.py then sequence_plot.py. [Direct records](sequence-check.csv) · [Controls](sequence-control.csv) · [Power](sequence-cost.csv). Seeds 3000201–2, tolerance $10^{-9}$. At least 13 of 47 complete correct blocks under .003 adverse bias challenges the closed immediate two-level receiver for payments 5,5,6,6. Standard quantum comparison. Next screen sustained use with one mandatory gain and arbitrary finite spectra.

## 30C · One gain on every pulse

28 December 2026 UTC · [Source 45d6705](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/45d6705b32e6563b7e7b37fa5a7598cbda0b1723) · [Frozen comparison 1e8e622](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1e8e622a43608b13c70571e48d12f82012c75f92) · [Closest result and search log](fixed-protocol.md) · [Finding, derivation and test](fixed.md) · [Data](fixed-data.csv) · [Solver](fixed.py) · [Plot](fixed_plot.py)

**Conditional optimum and counterexample.** McMillen Theorem 1.1 gives the decomposition into bands and Marcus et al. chapter 3 the symmetric path spectrum. [Proof](fixed-proof.md) compares all finite spectra at fixed integer span. The midpoint gives the best exponential factor. The conclusion breaks at a span of four-thirds of a gap. Correct labels can restore the clock even when wrong labels disturb it. The criterion and exclusive energy levels are assumptions.

Run fixed.py then fixed_plot.py. [Changed spans and levels](fixed-control.csv) · [Irrational shift](fixed-detune.csv) · [Power](fixed-cost.csv). Seeds 3000301–2, tolerance $10^{-9}$ for probabilities and $10^{-7}$ for spectral checks. At least 25 correct three-pulse blocks in 117 challenges the stated closed 1.10-gap model within the calibration band and .003 allowance. Same quantum comparator. Next screen the replacement of spectral lines by time-translated finite-band pulses. Establish which part of the spectrum can end in a sharp absorbed report before optimizing its timing accuracy.

## 30D · A real bandwidth needs an outgoing energy range

28 December 2026 UTC · [Source ed0c060](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ed0c0604c2cd6d496bc637f0e60daad9714fe8c4) · [Frozen comparison 7d9cc6e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/7d9cc6e04eb99ca645c7cb5bf2080dbc4ad3a06f) · [Closest result and search log](bands-protocol.md) · [Finding, derivation and test](bands.md) · [Data](bands-data.csv) · [Solver](bands.py) · [Plot](bands_plot.py)

**Prior spectral obstruction and conditional scoring formulas.** Janzing Lemma 2 excludes an unmatched continuous-to-discrete shift. [Proof](bands-proof.md) applies it to absorption and uses conditional overlaps of true delayed pulses. Two receivers give identical time scores while only one makes an exact payment. A finite display precision cannot supply physical energy storage. Sharp asymptotic conservation, the initial reference and free rotations inside each sector are premises.

Run bands.py then bands_plot.py. [Phase and bandwidth controls](bands-control.csv) · [Broken grid](bands-grid.csv) · [Continuous clock](bands-clock.csv) · [Power](bands-cost.csv). Seed 3000401, operator tolerance $10^{-9}$ and continuum integration target $10^{-5}$. At least 100 joint reports in 171 challenges the specified combined width of .24 under .005 adverse bias. Same quantum predictions. Next allow all necessary residual energies and optimize the initial clock for a flat band.

## 30E · An exact threshold for the clock that reads a flat band

28 December 2026 UTC · [Source ae35e82](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ae35e829c8fffb2b864d6f775a9c8e27a94f66ce) · [Frozen comparison d721893](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d721893f45d777808eef6080a6dcbf1853b8729c) · [Closest result and search log](span-protocol.md) · [Finding, derivation and test](span.md) · [Data](span-data.csv) · [Solver](span.py) · [Plot](span_plot.py)

**Conditional theorem and sharp counterexample.** Binary unambiguous discrimination at a fixed total is established. [Proof](span-proof.md) optimizes the entire initial energy distribution. Equal coherent endpoint weights win up to half a bandwidth. Above it, three levels can beat any pair. This requires a flat band, a specified delay, a freely engineered conserving reader and accessible outgoing energies. With those supplied, geometry gives a projection proof inside ordinary quantum mechanics.

Run span.py then span_plot.py. [Random spectra](span-check.csv) · [Smooth clock](span-smooth.csv) · [Optional solver](span_cone.py) and [grid optima](span-cone.tsv) · [Power](span-cost.csv). Seeds 3000501–2, operator tolerance $10^{-9}$, cone tolerance $10^{-6}$. A correct count minus four times the wrong count of at least 1,969 in 4,836 challenges a quarter-width clock under .005 mean bias. Next decide if any finite number of levels can attain the optimum above half a bandwidth.

## 30F · Exact optimum and finite precision are different questions

28 December 2026 UTC · [Source 8988316](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/8988316e1b9dab1ddc207e8f60bd371509395e23) · [Frozen comparison 12606a9](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/12606a924a23083c1f3694251e70a0ab95be4cca) · [Closest result and search log](split-protocol.md) · [Finding, derivation and test](split.md) · [Data](split-data.csv) · [Solver](split.py) · [Plot](split_plot.py)

**Conditional proof and failed experimental design.** [Splitting a single level](split-proof.md) rules out exclusively discrete optimal preparations for spans above half a bandwidth through one bandwidth. This is a moving integral of lengths, distinct from the pairwise energies of Balagué et al. The pulse edges, error-free decision rule and availability of continuous residual energies matter. At span .75, 257 levels leave less than .00000927 extra probability available. No evidence of a fundamental continuous clock follows.

Run split.py then split_plot.py. [Standalone integer checker](split_cert.py) · [Witness](split-witness.tsv) · [Optional generation](split_cone.py) and [mesh comparison](split-cone.tsv) · [385 splits](split-check.csv) · [Unused range](split-slack.csv) · [Failed trial design](split-cost.csv). Seeds 3000601–2, $10^{-9}$ in direct checks and $10^{-6}$ for optional solver agreement. Check the integer witness before relying on a numerical optimizer. The zero-wrong rule falls to .28650 power at the stated .00005 misclassification allowance. Withdraw it. Next change the flat spectrum without losing orthogonality of the two arrival states.

## 30G · Rounding a spectral edge reverses the support result

28 December 2026 UTC · [Source 1d88539](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1d88539b70db6bb58c4bff21f8fb0facfda09ec5) · [Frozen comparison 4ebd877](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/4ebd877a1acd757ed33e8e61684a3e78a49cd690) · [Closest result and search log](roll-protocol.md) · [Finding, derivation and test](roll.md) · [Data](roll-data.csv) · [Solver](roll.py) · [Plot](roll_plot.py)

**Conditional optimum and counterexample to extending the flat result.** Nyquist shaping preserves orthogonal times. [Proof](roll-proof.md) uses a supporting projection and an [integer checker](roll_cert.py) to show that at clock span .75 and full roll-off the unique optimal law has exactly three points. This costs twice the input bandwidth at the same delay. [30F](split-proof.md) used discontinuous density edges. The stationary reader knows the pulse phase.

Run roll.py then roll_plot.py. [Certified margins](roll-proof.csv) · [Integration](roll-check.csv) · [Additional levels](roll-sites.csv) · [Failed variants](roll-control.csv) · [Power](roll-cost.csv). Seed 3000701, matrix tolerance $10^{-9}$ and integral tolerance $10^{-6}$. At least 7,360 points in 16,000 launches, +1 correct and −4 wrong, challenges the specified .25 initial span under .005 adverse mean bias. No quantum discrepancy. Next remove prior knowledge of dispersion in transit.

## 30H · A fixed reader on an unknown dispersive path

28 December 2026 UTC · [Source cfb7464](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/cfb746497b02e040869174605c2eabd19dd5908c) · [Frozen comparison 9885bf1](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9885bf18b36b2546b40a12076cd1d93b84b8e596) · [Closest result and search log](chirp-protocol.md) · [Finding, derivation and test](chirp.md) · [Data](chirp-data.csv) · [Solver](chirp.py) · [Plot](chirp_plot.py)

**Conditional dichotomy.** Even-order cancellation in optical coherence tomography and the support test for mixed-state discrimination are established. [Proof](chirp-proof.md) combines the continuous phase orbit with energy matching. For an interval of unknown quadratic phases, purely singular reference laws allow no unambiguous answer. A coherent density and an unresolved memory for the paired offsets suffice for some answers. An unknown cubic can defeat every reference. The result depends on an exact, common guarantee and a reader without the coefficient.

Run chirp.py then chirp_plot.py. [Calibration failures](chirp-control.csv) · [Averaged states](chirp-bound.csv) · [Clock levels](chirp-sites.csv) · [Power](chirp-cost.csv). Seed 3000801, matrix tolerance $10^{-9}$, resolved integration target $10^{-6}$. A correct-minus-wrong sum of 1,280 or more in 16,000 challenges the selected three-site clock under randomized dispersion and .005 adverse bias. It cannot demonstrate a continuous spectrum. Next quantify finite clocks when errors are permitted.

## 30I · Finite resolution and the cost of unknown phase

28 December 2026 UTC · [Source 9b320dc](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9b320dc222484be8600594ca36d0423653ced80e) · [Frozen comparison 8a6d0d3](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/8a6d0d3336948229cc45bee9cf944aece6120f0b) · [Closest result and search log](comb-protocol.md) · [Finding, derivation and test](comb.md) · [Data](comb-data.csv) · [Solver](comb.py) · [Plot](comb_plot.py)

**Conditional resource bound.** [Proof](comb-proof.md) combines the 30H phase average with a rounded mirror construction. With fixed positive error allowance and a fixed signed score below .11025885, the initial energy count must grow linearly in the uncertainty range and this order suffices. A continuous residual spectrum and ample hidden records are still assumed. Exact phase cancellation and dispersion broadening have optical precedents.

Run comb.py then comb_plot.py. [Controls](comb-control.csv) · [Order of limits](comb-limits.csv) · [Power](comb-cost.csv). Seed 3000901. The unsplit quadrature failed the $10^{-9}$ target. Splitting at zero passes this and the $10^{-6}$ refinement target. A signed sum at least 6,200 over 65,536 challenges any three initial energies under the specified randomization with .003 adverse mean bias. Conventional quantum predictions agree. Next count unresolved accepted output modes.

## 30J · The cost of two accepted labels

28 December 2026 UTC · [Source a954475](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a9544754f2d64a3eb0bf156499106a46c928e38c) · [Frozen comparison a719a78](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a719a78efc2eafefb49ba6904761fe881191bcf0) · [Closest result and search log](room-protocol.md) · [Finding, derivation and test](room.md) · [Data](room-data.csv) · [Solver](room.py) · [Plot](room_plot.py)

**Conditional bound.** [Proof](room-proof.md) uses the rank and purity method of Malabarba et al., Theorem 1, on the difference of the two phase-averaged inputs. Keeping a fixed small advantage costs linearly many accepted directions as dispersion uncertainty grows, even with arbitrary initial energy laws in a fixed span. A clock and a reservoir with many states behind one visible record are distinct resources. The law is conditional on a conserving closed model including all accepted environmental states.

Run room.py then room_plot.py. [Direct propagation](room-check.csv) · [Growth bounds](room-scale.csv) · [Power](room-cost.csv). Seed 3001001. Matrix target $10^{-9}$ and integrated score refinement target $10^{-6}$. A signed sum at least 5,800 over 65,536 challenges one accepted direction per label per total under the specified randomization with .003 adverse bias. No empirical identification of the rank or fundamental difference. Next relax the sharp payment.

## 30K · Hidden states in the division of energy

28 December 2026 UTC · [Source 51992c9](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/51992c99021dbd4fdfa5939b25ddf387439c3826) · [Frozen comparison c330491](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c330491f8dff0bba1970aab2979e5513bd8e4493) · [Closest result and search log](width-protocol.md) · [Finding, derivation and test](width.md) · [Data](width-data.csv) · [Solver](width.py) · [Plot](width_plot.py)

**Counterexample and conditional bound.** [Proof](width-proof.md) uses the standard finite Fourier concentration trace and the 30J bound. An arbitrarily narrow continuous band can house the pair index without degeneracy per split. A fixed gated advantage requires a growing product of energy width and relative time window. Matching growth is possible using sine modes. The supplied relative time observable differs from propagation time and measurement duration.

Run width.py then width_plot.py. [Width and phase checks](width-control.csv) · [Failed erasure](width-erase.csv) · [Power](width-cost.csv). Seed 3001101, matrix tolerance $10^{-9}$ and integral tolerance $10^{-6}$. A signed sum at least 5,500 over 65,536 tests one channel per energy split and label given .003 adverse bias. No demonstrated hardware or quantum departure. Next remove exclusive outputs as a premise and count coincidences.

## 30L · What enforces exclusivity locally?

28 December 2026 UTC · [Source b0d3e14](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b0d3e145ed71ffdc8fe2ee747dd7b2935eeb9e00) · [Frozen comparison f48c757](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f48c757aea3dd9f801b4f30050930513edf90ffc) · [Closest result and search log](lamps-protocol.md) · [Finding, derivation and test](lamps.md) · [Data](lamps-data.csv) · [Solver](lamps.py) · [Plot](lamps_plot.py)

**Conditional sharp bound.** [Proof](lamps-proof.md) removes the exclusive-output premise. For a single incident excitation, perfect local vacuum silence forbids a double record. The balanced upper bound with symmetric vacuum and one-excitation calibrations holds even with entangled devices and is attained with a common switch. Tsang Eq. (21) provides the stronger four-probe separability check. Source number and the quantum probability rule remain inputs.

Run lamps.py then lamps_plot.py. [Four records](lamps-records.csv) · [Recovery and contamination](lamps-counter.csv) · [Calibration and power](lamps-cost.csv). Seed 3001201, local tolerance $10^{-9}$, optimization tolerance $10^{-6}$. Two tests with .003 adverse bias and .01 family allocation. At least 600 double flags in 8,192 calibrated plus trials challenges independence. At least 512 signed points in 16,384 randomized probe trials challenges separability. Next test the single-excitation premise.

## 30M · How much one-photon input is necessary?

28 December 2026 UTC · [Source e721a6f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e721a6f0e9d8a6c7c400992426b0013593606c35) · [Frozen comparison 60a16f7](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/60a16f766f9546d588b2ea5263e9801a4bad68a8) · [Closest result and search log](triple-protocol.md) · [Finding, derivation and test](triple.md) · [Data](triple-data.csv) · [Solver](triple.py) · [Plot](triple_plot.py)

**Conditional count benchmark.** [Proof](triple-proof.md) combines the established two-copy geometry and threshold counting with a two-port test. One or two active bases miss a physical pair. Three orthogonal analyzer axes give the best minimum double rate. The loss curve of Sekatski et al. Eq. (62) bounds the weaker score for arbitrary numbers. The input number description and detector model are assumed.

Run triple.py then triple_plot.py. [Calibrated inference](triple-infer.csv) · [Loss check](triple-loss.csv) · [Blind-mode and setting controls](triple-break.csv) · [Power](triple-cost.csv). Seed 3001301. Probability tolerance $10^{-9}$ and optimization target $10^{-6}$. At efficiency .8 a signed sum at least 45,000 over 65,536 trials challenges at most .8 one-photon weight under .005 mean bias. Next compare local responses to continuous wave fractions.

## 30N · Local field responses with shared randomness

28 December 2026 UTC · [Source acd7511](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/acd7511c73eab612b3e21ef389e7d5e7cc0d0b5c) · [Frozen comparison 5149643](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5149643253ab6be1fa4392ba72406bf158a1bc0a) · [Closest result and search log](locality-protocol.md) · [Finding, derivation and test](locality.md) · [Data](locality-data.csv) · [Solver](locality.py) · [Plot](locality_plot.py)

**Sharp conditional classification and failed isolation check.** [Proof](locality-proof.md) applies the known triangle obstruction, pair counting and fixed-size sampling. A local field response can imitate every imperfect single report exactly if and only if the efficiencies sum to at most two. It may exploit arbitrary prior shared randomness. Hidden partner information breaks the premise even with unchanged timing histograms.

Run locality.py then locality_plot.py. [Exact areas and sampling](locality-splits.csv) · [Records and controls](locality-records.csv) · [Power](locality-cost.csv). Seeds 3001401 and 3001402. Area target $10^{-9}$, optimizer $10^{-6}$ and 99% joint sampling allowance. A sum of at least 1,240 over 2,048 challenges the four-site local model with .02 adverse score bias. Narrow claim only. Next investigate hiding tiny partner tags from the local receiver.

## 30O · Limiting hidden tags on a receiving surface

28 December 2026 UTC · [Source ebc5a95](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ebc5a954f3ecf25fc0f101d3f186026ad2330678) · [Frozen comparison 63759cc](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/63759ccb63429265556defbb55387baa1f0d3bae) · [Closest result and search log](shuffle-protocol.md) · [Finding, derivation and test](shuffle.md) · [Data](shuffle-data.csv) · [Solver](shuffle.py) · [Plot](shuffle_plot.py)

**Conditional sharp bound and failed finite substitute.** [Proof](shuffle-proof.md) combines uniform sphere averaging with the common part of shifted distributions. The four-site score has an exact ceiling with independent hidden unitaries and bounded spread of input log energy at fixed common variables. A finite rotation menu can leave disjoint supports. This is an ideal model comparison. It requires stronger physical control than agreement of measured moments.

Run shuffle.py then shuffle_plot.py. [Angular checks](shuffle-angular.csv) · [Overlap ranges](shuffle-range.csv) · [Broken controls](shuffle-break.csv) · [Power](shuffle-cost.csv). Seeds 3001501–3. Probability and matrix target $10^{-9}$, refinement $10^{-6}$ and 99% joint sampling coverage. A sum at least 2,560 over 4,096 challenges the stipulated local field law given .02 adverse bias. Withdraw hardware inference without independently justified isolation and mode assumptions. Next test a measured limit on detector resolution.

## 30P · What it costs to hide field differences

28 December 2026 UTC · [Source 064d82d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/064d82d336c2e21fc388cc613fcda9064df45f4c) · [Frozen comparison 89432e2](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/89432e22312c9dec50f92ee0ad8d1ef6e8938cc8) · [Closest result and search log](noise-protocol.md) · [Finding, derivation and test](noise.md) · [Data](noise-data.csv) · [Solver](noise.py) · [Plot](noise_plot.py)

**Conditional separation. Hardware inference withdrawn.** Combine Cohen et al. Lemma 4 with the thermal no-click rule of Mogilevtsev et al. Eq. (3), allowing for noise after loss. An independent displacement can hide small shifts while preserving a gap. A copy of the drive restores the tag without changing any noise histogram.

Run noise.py then noise_plot.py. [All flags](noise-records.csv) · [Power](noise-cost.csv). Deterministic, no seed. Probability target $10^{-9}$, refinement $10^{-7}$. Score at least 2,620 over 4,096 challenges the stated field hypothesis at .02 adverse bias only given conditional input and isolation assumptions. Next measure the cost of regular payments from a shared wave.

## 30Q · The gross energy needed to keep the lamps paid

28 December 2026 UTC · [Source 3909cbc](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/3909cbc3bef132c46d852a9574b7f843b2c954d8) · [Frozen comparison 27a3296](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/27a329664438376a2951018d9e26e4bb0a9a110d) · [Closest result and search log](balance-protocol.md) · [Finding, derivation and test](balance.md) · [Data](balance-data.csv) · [Solver](balance.py) · [Plot](balance_plot.py)

**Conditional exact rate.** [Proof and test](balance-proof.md) specialize the Ghomrasni–Łochowski corridor minimum. Given one real half payment per side, one whole paid mark and one unit of storage per side, fair independent destinations require gross traffic of one sixth per launch asymptotically. A random alternating order has fair marginals without traffic. A separately powered marker evades the premise.

Run balance.py then balance_plot.py. [All small optimizations](balance-checks.csv) · [Histories](balance-paths.csv) · [Readout](balance-flags.csv) · [Power](balance-test.csv). Seeds 3001701–3. Deterministic target $10^{-8}$ and 99% joint sampling coverage. Reject the stipulated .03 flow budget above 260 reconstructed units per 4,096 gates subject to the calibration limits. Next count how many histories can minimize traffic.

## 30R · How many least-transfer histories survive?

28 December 2026 UTC · [Source aa1466e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/aa1466e92dc3b1204624cb54645f0becfebaa04a) · [Frozen comparison 638a55e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/638a55e6395b4590c271e7738593be989a6be270) · [Closest result and search log](histories-protocol.md) · [Finding, derivation and test](histories.md) · [Data](histories-data.csv) · [Solver](histories.py) · [Plot](histories_plot.py)

**Conditional rate and counterexample.** [Proof](histories-proof.md) uses the known running sum constraint and weighted graph entropy formula. With one unit stored per side, 190 of 4,096 twelve-bit records have zero traffic. Fair alternation and independent ordering of opposite pairs are both minima with different entropy. No minimum alone picks the law.

Run histories.py and histories_plot.py. [Counts](histories-counts.csv) · [Weighted walks](histories-weights.csv) · [Power](histories-test.csv). Deterministic, no seed. Rates to $10^{-9}$ and derivatives to $10^{-6}$. At least 75 equal triples out of 600 challenges zero flow under the specified storage, payment and readout controls. Next price distance along the time axis itself.

## 30S · Pricing distance between detector histories

28 December 2026 UTC · [Source d377f7d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d377f7df077e6a68afa4863ed9b0c58d0147b926) · [Frozen comparison 6081118](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/60811187f19596df42b337e4c9aebdcf73ba8ef1) · [Closest result and search log](routes-protocol.md) · [Finding, derivation and test](routes.md) · [Data](routes-data.csv) · [Solver](routes.py) · [Plot](routes_plot.py)

**Counterexample and conditional classification.** [Proof and proposed test](routes-proof.md) apply unbalanced transport and signal causality. Cheap temporal exchange between the two lines lets later settings flip an earlier observable. Forward-only settlement gives deterministic stronger-arm wins. The assumed physical fractions, unit payment and effective temporal length are inputs.

Run routes.py and routes_plot.py. [Train matchings](routes-trains.csv) · [Flags](routes-flags.csv) · [Power](routes-test.csv). Rational checks and full linear programs within $10^{-8}$, no random seed. With independently locked first records, fewer than 96 agreements in 128 challenges the primary minimum model. Investigate higher scores as possible apparatus failure. Next check whether calibrated local random biases repair both the early marginal and the full pair law.

## 30T · Local random costs and the order of the marks

28 December 2026 UTC · [Source f25e356](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f25e35628d866807f1894a8d95b3b19ffb395468) · [Frozen comparison 1462245](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/14622456670c07b35eb98eae68a96d893717e566) · [Closest result and search log](bias-protocol.md) · [Finding, derivation and test](bias.md) · [Data](bias-data.csv) · [Solver](bias.py) · [Plot](bias_plot.py)

**Conditional exclusion.** [Proof](bias-proof.md) uses calibration and event inclusion with arbitrary joint hidden costs at fixed law. Two distant controls at 2.25% imply a 4.5% upper bound for the same destination at short distance versus 50% for independent photons. Changing the random cost law breaks the inference. Fully calibrated local costs leave an unconditional dependence of the first answer on the later setting.

Run bias.py and bias_plot.py. [Atoms](bias-atoms.csv) · [All flags](bias-flags.csv) · [Power](bias-test.csv). Seed 3002001, $10^{-8}$ integral tolerance and 99% simultaneous sampling coverage. At least 614 points in 8,192 blocks challenges this fixed-law hypothesis with .02 adverse mean error. Next seek a metric-independent causality check.

## 30U · A one-way memory and a loop of settings

28 December 2026 UTC · [Source 69ecf16](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/69ecf1676be7ac7d97e8edb8dbe75f1db2c8a203) · [Frozen comparison 520a09e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/520a09e5a3c5534d06447bb6ad2bad0b8e974338) · [Closest result and search log](looptest-protocol.md) · [Finding, derivation and test](looptest.md) · [Data](looptest-data.csv) · [Solver](looptest.py) · [Plot](looptest_plot.py)

**Established mathematics and conditional exclusion.** [Proof](looptest-proof.md) applies cyclic monotonicity to any hidden cost for every history, provided each knob changes only the reward for its own visible mark. Causal one-way copying passes all two-setting versions but exceeds the twenty-setting ceiling by .125 per trial. A controller that writes a new output after choosing a history is outside the model.

Run looptest.py then looptest_plot.py. [Complete settings](looptest-settings.csv) · [Sampling](looptest-sample.csv) · [Power](looptest-test.csv). Seed 3002101. Exact target $10^{-9}$ plus 99% joint sampling coverage. A sum of 512 in 8,192 challenges the single minimum with .015 adverse bias. Identifying real controls with costs requires an independent physical law. Next test causal propagation between two recording surfaces.

## 30V · Two recording surfaces and an unknown action scale

28 December 2026 UTC · [Source edf1ebf](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/edf1ebf539feab8e19cab7dbed5fe106ca850023) · [Frozen comparison 40a1059](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/40a10598cb8d643cae2564f3d56b83a11d067f5d) · [Closest result and search log](surface-protocol.md) · [Finding, derivation and test](surface.md) · [Data](surface-data.csv) · [Solver](surface.py) · [Plot](surface_plot.py)

**Known ambiguity applied to causal propagation.** [Proof](surface-proof.md) uses de Gosson §3 and the separation of retarded response from occupation noise. The spare port can be reconstructed, but common Gaussian response and quadrature records fit every positive action step up to a ceiling. A pure Gaussian reference would add information.

Run surface.py then surface_plot.py. [Thermal sums](surface-fock.csv) · [Random trials](surface-sample.csv) · [Test](surface-test.csv). Seed 3002201, matrix target $10^{-8}$, refinement $10^{-6}$, simultaneous 99% sampling coverage. Mean square above .66 in 512 trials challenges only the .50 port model with .02 adverse variance error. Next check a non-Gaussian input and finite statistical witnesses.

## 30W · A bounded comparison at each end of the action interval

28 December 2026 UTC · [Source 512560d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/512560d53077d18681d18f16d2e1ae1bda3cb58a) · [Frozen comparison 57d1fe9](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/57d1fe9e060f4c738d701865be626f02cc9801fb) · [Closest result and search log](bracket-protocol.md) · [Finding, derivation and test](bracket.md) · [Data](bracket-data.csv) · [Solver](bracket.py) · [Plot](bracket_plot.py)

**Prior exact spectrum and finite test.** [Proof](bracket-proof.md) uses Bröcker and Werner §V and the homodyne vacuum pattern. The joint record of a divided .95 one-photon mixture fits [.9,1] exactly within the calibrated model. Single arms have no positive lower bound. Two bounded scores target (.70,1.25) without assuming a pure source under test. No individual payment follows.

Run bracket.py and bracket_plot.py. [Hermite integration](bracket-basis.csv) · [Broken controls](bracket-controls.csv) · [Power](bracket-test.csv). Seed 3002301, exact target $10^{-8}$, refinement $10^{-6}$ and 99% simulation coverage. On 65,536 pairs, f below −.048 and g above .556 exclude the respective outer ranges under calibration. Next replace continuous random angles by a finite grid.

## 30X · Bounding the effect of a finite phase menu

28 December 2026 UTC · [Source f4c8622](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f4c8622d16beed7181c4fe23f0d289bcf54a1dad) · [Frozen comparison af47e6c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/af47e6c2cc5c850ad62c83011f53823862bfd3a7) · [Closest result and search log](grid-protocol.md) · [Finding, derivation and test](grid.md) · [Data](grid-data.csv) · [Solver](grid.py) · [Plot](grid_plot.py)

**Conditional uniform bound.** [Proof](grid-proof.md) combines positive Husimi smoothing with a variation bound around each angular orbit. Modified scores retain both endpoint tests at 8,192 common angles without an energy cutoff. If the source learns the reference setting it can imitate the wrong conclusion. Variable relative error remains outside the proof.

Run grid.py then grid_plot.py. [Gaussian identities](grid-smear.csv) · [Stress tests](grid-stress.csv) · [Samples](grid-sample.csv) · [Design](grid-test.csv). Seed 3002401. Exact $10^{-8}$, refinement $10^{-6}$, joint sampling 99%. Lower mean below −.035 and upper above .800 in 131,072 independent pairs test the outer scales with .005 mean uncertainty. Next assess independent angle errors at the two screens.

## 30Y · When the reference axes do not track

28 December 2026 UTC · [Source c67374b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c67374b4636d0fc5dbc6872193bce32924450c5d) · [Frozen comparison bbece52](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/bbece52dd578345c72af069f539375829f664a80) · [Closest result and search log](mismatch-protocol.md) · [Finding, derivation and test](mismatch.md) · [Data](mismatch-data.csv) · [Solver](mismatch.py) · [Plot](mismatch_plot.py)

**Counterexample and conditional repair.** [Proof](mismatch-proof.md) uses an alarm on individual late projections before subtraction. Arbitrarily small relative angle errors can produce a false low score at unbounded coherent amplitude. A bound on the probability of large observed projections controls both score errors. It does not bound the mean energy. A silent monitor fails.

Run mismatch.py then mismatch_plot.py. [Alarm bound](mismatch-tail.csv) · [Power](mismatch-test.csv) · [Readings](mismatch-sample.csv) · [Rare extremes](mismatch-rare.csv). Seed 3002501. Exact $10^{-8}$, refinement $10^{-6}$ and 99% simulation coverage. Require at most four alarms in 262,144 pairs, then compare the complete means with −.044 and .800. Next relate homodyne statistics to the occupation of one excitation at a still uncertain action scale.

## 30Z · One excitation across the surviving action scales

28 December 2026 UTC · [Source b888008](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b88800867e645c77d7303096a264721de49c4ed4) · [Frozen comparison dfc5b25](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/dfc5b251babb0a443b26caf777b681945de15c03) · [Closest result and search log](unit-protocol.md) · [Finding, derivation and test](unit.md) · [Data](unit-data.csv) · [Solver](unit.py) · [Plot](unit_plot.py)

**Conditional bound and counterexample.** [Proof](unit-proof.md) uses phase-averaged number patterns and commuting projectors as in Morin et al., p. 2. Allowing an unknown common oscillator scale, a passing pair of field records can still certify over .626679 probability of one in the signal and zero in the spare. Continuous matched angles and independent absolute calibration are required. The same flags allow zero capture.

Run unit.py and unit_plot.py. [Basis checks](unit-basis.csv) · [Limits](unit-bound.csv) · [Receivers](unit-receiver.csv) · [Power](unit-test.csv). Seeds 3002601 and 3002602. Targets $10^{-8}$, refinement $10^{-6}$ and 99% simulation coverage. All four means must pass on 524,288 pairs, with .005 adverse bias each. Next determine which receiver outputs must be measured to certify a retained energy.
