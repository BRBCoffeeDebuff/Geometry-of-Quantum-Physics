# 33 · What can set an action scale?

[Project index](../README.md) · [Current plan](../RESEARCH_PLAN.md) · [One pulse](../ONE_PULSE.md) · [Previous receiver studies](../Receivers/README.md)

A crest can circle a boundary once per second. To count energy in the passing wave we need a way to turn cycles per second into joules. These studies distinguish the coefficient in the wave equations, differences between allowed energies, the readout of a single trial and the physical origin of a shared scale. All results here are mathematical or simulated.

**[Short guide from a light pulse to one energy unit](route.md)** · [Energy bound](height.md) · [Joint law](ports.md) · [One-unit tangent](silence.md) · [Strongest counterexample](bend.md)

## What the time geometry explains

**What is being minimized?** Fix the parts of two waves already seen at one position. Change the unobserved continuations to make the two complete waves as close as possible. The least difference in wave action equals the cost accumulated by one [causal memory](credit.md). In the [surface picture](boundary.md), the same calculation lets a sheet relax with part of its boundary held fixed. Its extra coordinate controls smoothing. Physical propagation is supplied by the wave equation.

**What would an instrument see?** For known coherent light, a [weighted field measurement](overlap.md) turns that distance into the smallest possible overlap of its two reading distributions. Keeping the best reading now can cost information later. [One projection](retain.md) gives the exact price when the early reading is optimal. The [single peak](onepeak.md) avoids an unnecessary demand on the source. [Fixed bins](bins.md) avoid assuming a linear detector, at a large statistical cost.

**Where does it fail?** A single photon and vacuum can have the same mean field. A pointwise pair rotation and a common broadband phase shift have [different causal properties](blind.md). [Winding](edge.md) and [thermal ordering](order.md) require additional physical input to fix the action scale. None of the calculations supplies an irreversible selection of a detector.

**How does this compare with ordinary quantum mechanics?** The boundary construction identifies the relevant real field direction. Once that direction is known, the conventional coherent-state calculation is shorter. Quantum compatibility supplies the restriction on two retained readings. The classical comparison that fails grants simultaneous access to all the noisy components. No observation has separated this geometric description from quantum theory.

## Replay

Use Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. In a clean copy from the repository root run

~~~sh
python3 -m venv /tmp/action-env
. /tmp/action-env/bin/activate
python3 -m pip install -r Absorption/requirements.txt
python3 -B ActionScale/verify.py
~~~

The [verifier](verify.py) replays each study in a temporary directory and compares all its CSV and PNG files byte for byte. Fonts and package versions can affect rendering. Running a script directly overwrites its own generated files. [Common table and plotting conventions](common.py).

## 33A · Which part of the action unit is fixed by a turn?

28 December 2026 UTC · [Source cfc1ead](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/cfc1ead85cceb80dc157fedc96d519467e96679c) · [Frozen comparison eab7897](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/eab78973b3983907d57bcc3f7ba58341e316682b) · [Closest result and search log](edge-protocol.md) · [Finding, derivation and test](edge.md) · [Data](edge-data.csv) · [Solver](edge.py) · [Plot](edge_plot.py)

[Proof and counterexample](edge-proof.md). Hashisaka et al. Eqs. (1)–(2), Tong §6.1.3 and Kane and Fisher Eq. (2.8) already give the velocity, spectrum and charge calibration. At fixed speed and charge a rescaling of conductance and capacitance varies energy. The compact quantum theory sets a dimensionless level. The common quantum action entered the commutator.

Run edge.py and edge_plot.py, no random inputs. Compare [time evolution](edge-propagate.csv), [voltages](edge-trace.csv), [quantum states](edge-state.csv) and [means](edge-scan.csv) at $10^{-10}$ for integration and resolved matrix checks. [Design](edge-test.csv) rejects equal bounded mean records for a difference above .25 with 1,024 trials per setting and .02 bias per arm. Next compare energy slopes by ordering composite clock transitions.

## 33B · How many clocks reveal a reversed population?

28 December 2026 UTC · [Source aea2dc5](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/aea2dc51d195a17b8b6fb67356cb64191f9f39f7) · [Frozen comparison 5f798cc](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5f798ccbe0965ce43c18c0b04b7fb918a418c962) · [Closest result and search log](order-protocol.md) · [Finding, derivation and test](order.md) · [Data](order-data.csv) · [Solver](order.py) · [Plot](order_plot.py)

[Proof](order-proof.md). Skrzypczyk et al. Eqs. (8)–(9) already give the activation interval. With independent Gibbs clocks only an extra passivity rule for angular generators forces a common action. A reversal need not produce mechanical work. Exact finite bounds use neighboring fractions. [Costs](order-cost.csv) make large-group comparisons unattractive. Use local odds under the trusted bath model.

Run order.py and order_plot.py. [Microscopic strings](order-check.csv) through ten clocks at tolerance $10^{-11}$. [One test](order-test.csv) with seed 3302001 and one million groups rejects a clock-order reversal null by a .001 upper tail at .505, given 1% relative calibration per rare pattern. Different temperatures defeat the scale inference. Next check whether unresolved absorption and emission can conceal variable energy transfers.

## 33C · Identical thermal curves and different transfers

28 December 2026 UTC · [Source f4cd15d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f4cd15dce7292af7811357aebb380a00a3dfba01) · [Frozen comparison 2bbf9a4](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2bbf9a48a606629e582709795ca890fd1c7a0e93) · [Closest result and search log](mirror-protocol.md) · [Finding, derivation and test](mirror.md) · [Data](mirror-data.csv) · [Solver](mirror.py) · [Plot](mirror_plot.py)

[Proof and counterexample](mirror-proof.md). The energy match used before the Kennard–Stepanov Eq. (3) cannot be recovered from two rates alone. A crossed four-state map changes every gap while leaving both curves invariant. A reciprocal mean check uses Jensen. Cottrell et al. Eqs. (2.1)–(2.5) motivate a two-copy interference null for the same gap.

Run mirror.py and mirror_plot.py. [Matrices and transition sums](mirror-check.csv) checked within $10^{-11}$. [Multinomial records](mirror-test.csv) seed 3303001, 263 dark successes in 65,536 attempts reject under .001 total bias. Lost contrast and a phase offset each mimic a split. Independent copies and a calibrated purification are different resources. Next try the comparison without a purification.

## 33D · Two independent thermal samples

28 December 2026 UTC · [Source 3e90029](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/3e90029f48d04feaead251aa809c00d3cb5ccd0b) · [Frozen comparison 4b6d732](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/4b6d732fcb547d727c6c05f96029f030c90a85fb) · [Closest result and search log](swap-protocol.md) · [Finding, derivation and test](swap.md) · [Data](swap-data.csv) · [Solver](swap.py) · [Plot](swap_plot.py)

[Proof](swap-proof.md). Ekert et al. Eq. (2) and Huggins et al. Eq. (2) supply the trace techniques. A three-term gap test works without a purification. All [single-sample words](swap-words.csv) in the restricted algebra remain blind. Piani's spectator factor and [correlated controls](swap-controls.csv) expose the limitations.

Run swap.py and swap_plot.py. [Projector outcomes](swap-events.csv) agree with the norm and purified calculations at $10^{-11}$. [Signed estimates](swap-test.csv) seed 3304001. Reject above .004 on the primary design with three batches of $2^{22}$ independent pairs and .0005 total bias. A four-state spectator defeats the decision. Next determine what can safely be excluded from the exchange.

## 33E · Keep only the direct interaction region

28 December 2026 UTC · [Source a5e707a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a5e707a3b0844e91040332ec276c5dd54fbbfb9a) · [Frozen comparison 96f0a17](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/96f0a1731b5874229b045f15aab6163889c91494) · [Closest result and search log](local-protocol.md) · [Finding, derivation and test](local.md) · [Data](local-data.csv) · [Solver](local.py) · [Plot](local_plot.py)

[Conditional proof](local-proof.md). Compare the local support of Bairey et al. Eq. (3) and energy–entropy balance Eq. (33b). Pair the reduced mismatch with the local energy commutator. All spectral terms have one sign. No exterior independence or approximation of a marginal Gibbs state is needed. A missing neighbor or a [stationary preparation](local-broken.csv) defeats the inference.

Run local.py and local_plot.py. Spectral and matrix tolerance $10^{-10}$, seed 3305001, [signed records](local-test.csv). At known range a two-spin exchange rejects above .004 with .0005 absolute bias under the stated independent sampling. Weak coupling .05 is missed. Next test whether a precisely fixed change can produce later motion.

## 33F · Can a sharp change send a signal?

28 December 2026 UTC · [Source 1f66697](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1f66697b9a94f0fce491c6d8ebebca5d6901d49a) · [Frozen comparison 02bc4ee](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/02bc4ee49f6c033d42599db7cfa30d67e3435d38) · [Closest result and search log](arrival-protocol.md) · [Finding, derivation and test](arrival.md) · [Data](arrival-data.csv) · [Solver](arrival.py) · [Plot](arrival_plot.py)

[Proof](arrival-proof.md). Time-translation symmetry as in Lostaglio et al. Eq. (6) forbids unconditional influence for a complete local channel of definite shifts under the same generator. A thermal estimate bounds finite-time changes. [Waiting longer](arrival-times.csv) breaks a uniform approximate claim. A different generator and an [unchecked complementary branch](arrival-broken.csv) transfer signals.

Run arrival.py and arrival_plot.py. [Branch comparisons](arrival-check.csv) to $10^{-10}$, [finite calibration](arrival-budget.csv), [source and receiver counts](arrival-test.csv) seed 3306001. Positive control over .20 with .02 per-arm bias in 4,096 trials per arm. This concerns total interacting energy. Next return to the action of a broadband light wave and whether it admits a causal geometry.

## 33G · One time boundary gives a minimum and a phase turn

28 December 2026 UTC · [Source 9149a28](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9149a2887fe39c3836ed31c3e6aeadf028fb45f7) · [Frozen comparison 491d1b7](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/491d1b736265387065a2065869e852fd6aedb415) · [Closest result and search log](boundary-protocol.md) · [Finding, derivation and test](boundary.md) · [Data](boundary-data.csv) · [Solver](boundary.py) · [Plot](boundary_plot.py)

[Proof](boundary-proof.md). Gross §3.1, Caffarelli and Silvestre Eq. (3.7) and the temporal quadratures in PRA 100, 023833 Eqs. (13)–(16) supply the geometry. With the primitive of a traveling waveform as boundary, the minimum squared slope equals wave action. The harmonic conjugate gives the quarter turn. Disjoint histories are not additive. Physical propagation, the power calibration and the quantum unit remain inputs.

Run boundary.py and boundary_plot.py. [Frequency and time](boundary-check.csv) agree to $10^{-6}$, [minimum](boundary-grid.csv) within .046%, [phase](boundary-phase.csv), [scaling](boundary-scaling.csv), [low-frequency failure](boundary-infrared.csv). [Counting example](boundary-test.csv) seed 3307001, reversed minus same above .05 for 65,536 trials per arm under the stated detector and mean bounds. Next find the causal lower bound from the past alone.

## 33H · What the past already guarantees

28 December 2026 UTC · [Source 5679f72](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5679f72f41fc495bb46a32fc6b18cc9b23ced820) · [Frozen comparison bb25d9e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/bb25d9e7ced1e4ea626eb6908ea5d0ba9bb0433f) · [Closest result and search log](credit-protocol.md) · [Finding, derivation and test](credit.md) · [Data](credit-data.csv) · [Solver](credit.py) · [Plot](credit_plot.py)

[Theorem and endpoint cases](credit-proof.md). Glasgow et al. Eqs. (14), (41)–(42) give the optical recovery precedent. For the inverse-frequency action the accumulated squared causal half integral is the sharp infimum over admissible futures. A finite-energy minimizer exists precisely when the filter ends at zero. Assume finite start, bounded past and unrestricted finite-energy, integrable futures with zero total field integral and finite action.

Run credit.py and credit_plot.py without random inputs. [Deadline checks](credit-check.csv) and [inverse checks](credit-energy.csv) to $10^{-7}$, [optimization](credit-grid.csv) within .545% at the primary setting. [Finite continuation](credit-continuation.csv) and [test](credit-rejection.csv) reject an early full payment above .01 excess with .005 uncertainty per reading. [A scaled replica](credit-test.csv) alone lacks the required margin. Next ask whether a causal account can be insensitive to common phase.

## 33I · One real history and a common turn

28 December 2026 UTC · [Source b373683](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b3736838f845b3f0b503eded1bee5691bcdd415f) · [Frozen comparison 44102fd](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/44102fd26cb90776423b55cb251843d623016e9e) · [Closest result and search log](blind-protocol.md) · [Finding, derivation and test](blind.md) · [Data](blind-data.csv) · [Solver](blind.py) · [Plot](blind_plot.py)

[Proof](blind-proof.md). Yafaev Eqs. (1.2)–(1.4) supply the dense block of the turn. For one real broadband history, a causal invariant continuous deadline statistic is constant, even on an action ball. A nonnegative action-bounded assignment vanishes without continuity. There is no uniform approximate version for an unspecified target on a ball. Long tails and the particular common phase operation matter.

Run blind.py and blind_plot.py, deterministic. Compare [pulse](blind-pulse.csv), [delay scan](blind-delay.csv), [two channels](blind-channels.csv) and [grid](blind-grid.csv) to independent calculations, absolute tolerance $10^{-6}$ for refined profiles and relative $10^{-10}$ for inverse costs. At .1 delay, the causal account changes by .05418. Reject invariance for a measured difference above .02 if each error is bounded by .01. Next fix the target before tolerances are allowed.

## 33J · A prescribed past at finite phase tolerance

28 December 2026 UTC · [Source 064ec54](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/064ec54f28c4a10e63afcea02551645142dbb369) · [Frozen comparison 35ca01d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/35ca01d6e64824b75dfecc399da6724fdd1f65e8) · [Closest result and search log](ceiling-protocol.md) · [Finding, derivation and test](ceiling.md) · [Data](ceiling-data.csv) · [Solver](ceiling.py) · [Plot](ceiling_plot.py)

[Proof](ceiling-proof.md). The Pasch–Hausdorff envelope in Gutev p. 6 applies to a graph of paired pasts. Priced quadratic controls and feasible [comparison paths](ceiling-path.csv) bound the optimum. For the primary past at .05 absolute tolerance two turns give .13293. A higher oscillation rate permits full credit. The envelope is sharp for one deadline on a real action ball. No frequency or power limit, no quantum readout identification.

Run ceiling.py and ceiling_plot.py, deterministic. [Independent checks](ceiling-check.csv), [brackets](ceiling-bracket.csv), [resolution](ceiling-grid.csv) and [all lengths](ceiling-scan.csv) meet $10^{-5}$ absolute tolerances. [Proposed pairs](ceiling-design.csv) reject .05 symmetry above .054 given simultaneous .002 report errors. Next check whether the causal distance itself is an operational quantum overlap.

## 33K · What can be learned from the distance between two pasts?

28 December 2026 UTC · [Source 2545a32](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2545a325b5d9b5a9ad8ce0d1de91e3604d878a1b) · [Frozen comparison 23bf6af](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/23bf6af7282d020f65147546c5eed5de28753974) · [Closest result and search log](overlap-protocol.md) · [Finding, derivation and test](overlap.md) · [Data](overlap-data.csv) · [Solver](overlap.py) · [Plot](overlap_plot.py)

[Proof](overlap-proof.md). Local Quantum Metrology Prop. 5.2 and the Gaussian fidelity Eq. (1) supply projection and measurement precedents. The least continuation action divided by $\hbar$ equals minus log minimum squared overlap for a known coherent pair. A single permitted field smear reaches it in the ideal closure. The [photon](overlap-number.csv) and [one-guess](overlap-controls.csv) controls fail extensions.

Run overlap.py and overlap_plot.py, deterministic. Compare [voltage Gram matrix](overlap-covariance.csv) within $10^{-6}$, [independent receivers](overlap-grid.csv) within .02 in exponent, and [time scan](overlap-curve.csv). [Design](overlap-test.csv) with [511 weights](overlap-smear.csv) uses 2,463 Gaussian readings per input per transmission, two contrasts, .02 systematic, reject above .10 at 1% family risk. Next ask whether an early record can be retained at the later optimum.

## 33L · Can the best readings at two deadlines coexist?

28 December 2026 UTC · [Source 1ee1280](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1ee12800c25e7c65b0da5dec28867367abacf8ad) · [Frozen comparison cf0448e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/cf0448e8b130653160c01b0eb17c798c6718f2af) · [Closest result and search log](retain-protocol.md) · [Finding, derivation and test](retain.md) · [Data](retain-data.csv) · [Solver](retain.py) · [Plot](retain_plot.py)

[Proof](retain-proof.md). Lu and Wang Eqs. (5)–(6) bound two normalized information losses. The two effective amplitude directions result here from causality. Projecting the incompatible component into the later past gives an attainable .951014 total fraction after retaining perfect early information. Assumes coherent displacement, a common one-copy record, regular scores and ideal accessible field measurements.

Run retain.py and retain_plot.py, deterministic. [Grid](retain-grid.csv), [tail](retain-tail.csv), [constrained direction](retain-mode.csv), [illustration](retain-wave.csv) and [bounds](retain-limit.csv) meet the $10^{-5}$ primary target. The [Gaussian design](retain-test.csv) fails to separate the balanced predictions at guaranteed .007 response accuracy. Its primary pair requires 630,356 launches. Next change the shape under a stated resource constraint.

## 33M · Test the source as well as the record

28 December 2026 UTC · [Source 13820da](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/13820da267a72015e9efd1f924792b21bca653ff) · [Frozen comparison d29b8de](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d29b8de86518f81c9bdc6b9088aacc8bc8813288) · [Closest result and search log](tent-protocol.md) · [Finding, derivation and test](tent.md) · [Data](tent-data.csv) · [Solver](tent.py) · [Plot](tent_plot.py)

Negative design result. Bertola et al. Theorems 3.10, 3.12 and 3.15 motivate adjacent interval transfer. The [parabolic baseline](tent-reference.csv) and all seven specified triangular pairs fail either the guaranteed sensitivity gap or the unit-source peak constraint. The primary response cutoff .99372 is too high to guarantee rejection with .007 errors. No exclusion of all possible profiles.

Run tent.py and tent_plot.py, deterministic. Compare [grids](tent-grid.csv) and [source waveform](tent-wave.csv). Direct overlap and time-domain energy agree with the analytic kernels to $10^{-5}$. Next allow a continuous nonzero center and distinguish the energy of a narrowing dip from that of the undipped waveform.

## 33N · One peak suffices

28 December 2026 UTC · [Source 4babd1a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/4babd1aec7d738d121749077a01082568b3d0114) · [Frozen comparison e07cbd1](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e07cbd19bd3b03ea0b0fef42d936a329e2381a4b) · [Closest result and search log](onepeak-protocol.md) · [Finding, derivation and test](onepeak.md) · [Data](onepeak-data.csv) · [Solver](onepeak.py) · [Plot](onepeak_plot.py)

[Proof](onepeak-proof.md). The Hilbert overlap and Lu–Wang tradeoff from 33L apply without forcing the input to vanish at the first deadline. The [narrowing dip](onepeak-notch.csv) retains a full unit-template energy even as its action goes to zero. Compare the transmission-line scaling in Eqs. (37)–(40) of the cited PNAS article. A single continuous peak meets both template bounds. The ideal early meter has infinite mean frequency.

Run onepeak.py and onepeak_plot.py, deterministic. Energy and overlap checks at $10^{-5}$. [Finite meters](onepeak-meter.csv), [weights](onepeak-weights.csv), [waveform](onepeak-wave.csv), [joint check](onepeak-joint.csv). At 315,178 Gaussian launches per sign, .007 simultaneous accuracy separates the .98602 upper and .98881 lower limits for the weaker normalized response. Only the classical jointly accessible model is distinguished from standard quantum physics. Next remove the transfer-linearity and Gaussian noise assumptions if possible.

## 33O · Finite histograms without a detector slope assumption

28 December 2026 UTC · [Source b96320b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b96320bb1d71bb4ba7310590f99df7b784c8fd34) · [Frozen comparison 32d4f58](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/32d4f58731886ae8ef8bf004920119971ee4e270) · [Closest result and search log](bins-protocol.md) · [Finding, derivation and test](bins.md) · [Data](bins-data.csv) · [Solver](bins.py) · [Plot](bins_plot.py)

[Proof](bins-proof.md). Coherent-probe derivatives after Eq. (10) of Rahimi-Keshari et al. and Lu–Wang Eqs. (5)–(6) are precedents. Two bounded scores with a finite central interpolation give a quantum upper bound of 1.917120 versus 1.974513 for the specified simultaneous classical outputs. No linear Gaussian detector premise is needed on the quantum side. Source calibration and causality remain. The sign and lowest-order designs fail.

Run bins.py and bins_plot.py, deterministic. [Matrix and truncation checks](bins-grid.csv) within $10^{-6}$. [Predicted histograms](bins-distributions.csv). [Prospective allocation](bins-test.csv) of 281,564,133 launches, .005 systematic allowance and 1% risk per model for the primary comparison at the midpoint 1.9458165. This is a sufficient bound with high sampling cost. Next check whether a direct finite-preparation compatibility test is cheaper.

## 33P · Two actual inputs and a virtual prefix

28 December 2026 UTC · [Source 84cd312](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/84cd3126fbe05c1ff50cb09ed0bf8868610cf2d0) · [Frozen comparison c66b0d1](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c66b0d14863275c1dada5ff4ba49b59535629990) · [Closest result and search log](three-protocol.md) · [Finding, derivation and test](three.md) · [Data](three-data.csv) · [Solver](three.py) · [Plot](three_plot.py)

[Proof](three-proof.md). Chefles et al. Theorem 3 gives the finite Gram decomposition. Causality supplies a third early marginal. Its complex loop phase permits a direct lower bound of 3.660370 versus 3.654552 for the specified classical recorder. A commuting realization with the same distances exists at zero phase. The early sharp cut is a limit. No physical copy of it is sent.

Run three.py and three_plot.py. [Cells](three-cells.csv), [integration](three-grid.csv), [controls](three-controls.csv), [Gram checks](three-random.csv) with seed 3316001, tolerance $10^{-6}$ for joint tables and $10^{-9}$ for positivity. The [decision design](three-test.csv) uses a fixed 3.84 million launches at 1% risk per model under a $4.08\times10^{-5}$ distributional allowance. Next ask what fixes the phase of the kernel.

## 33Q · A conditional derivation of the quarter turn

28 December 2026 UTC · [Source 55ed2f8](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/55ed2f80372a0ed416ddf4c0913ab7976f556865) · [Frozen comparison cd45487](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/cd4548794baedd613fb1a0f29fd5894b6e362460) · [Closest result and search log](rigid-protocol.md) · [Finding, derivation and test](rigid.md) · [Data](rigid-data.csv) · [Solver](rigid.py) · [Plot](rigid_plot.py)

[Proof](rigid-proof.md). Compare the prescribed twist of the optical Schell model Eq. (1), the Gaussian feature map of Theorem 3.10 and the assumed symplectic form in Segal quantization Eq. (1.1). Gaussian transition probabilities on a ball force a bilinear phase after gauge fixing. A lower-bounded advancing clock fixes that phase on moving modes. No beam splitter is required. The Gaussian law, Hilbert rays and clock action are assumptions. Stationary directions remain free.

Run rigid.py and rigid_plot.py. No random data. [Grids](rigid-grid.csv), [number cutoffs](rigid-cutoff.csv), [aliasing](rigid-alias.csv), [nonlinear phases](rigid-phase.csv) and [negative direction](rigid-vector.csv), refined errors below $10^{-8}$. The [test design](rigid-test.csv) distinguishes a zero phase using 3,415 triples at .005 bias and 1% risk, while .9 of the conventional phase is unresolved at unit intensity. Next replace the assumed Gaussian law by a smaller set of probability symmetries.

## 33R · Two tests for the probability law

29 December 2026 UTC · [Source 86118da](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/86118da7e1960868cc8555fd8e94d2e2a67d7ec9) · [Frozen comparison b9e0026](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b9e00269fafc3d06120f3d655fac96954d5aceff) · [Closest result and search log](divide-protocol.md) · [Finding, derivation and test](divide.md) · [Data](divide-data.csv) · [Solver](divide.py) · [Plot](divide_plot.py)

Conditional [local proof](divide-proof.md) using Pólya's characterization as precedent and Schoenberg's Hilbert distances. Equal division of the vacuum probability plus common offsets preserve midpoints. A continuous quadratic cost follows, with the time response and absolute scale open. [Harmonic control](divide-cutoff.csv), [excited reference](divide-displace.csv), [failed variants](divide-controls.csv), [small-scale instability](divide-near.csv) and [numerical conditioning](divide-midpoint.csv) retain the failures. Run divide.py then divide_plot.py in this directory or the verifier above. Seed 3318001 for the midpoint only, basis error below $10^{-8}$. [Swap design](divide-test.csv) uses 8,490 pairs, .005 bias per arm, single .116272 threshold at 1% risk. A ninth harmonic passes. Next check whether a unique ground replaces division.

## 33S · A rotating plane with a simple ground

29 December 2026 UTC · [Source 5fa225e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5fa225e8eb7bdb70f8130c7f337f958ff06f53ae) · [Frozen comparison b3ec100](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b3ec10058434e1d2f2219b49d7f0b11733add3dd) · [Closest result and search log](ground-protocol.md) · [Finding, derivation and test](ground.md) · [Data](ground-data.csv) · [Solver](ground.py) · [Plot](ground_plot.py)

Conditional [proof](ground-proof.md). Nearby common offsets are imposed only on transition probabilities. A unique ground fixes the constant term and hence a circular average, giving both probability and phase without division on a single plane. [Extra stationary modes](ground-modes.csv) defeat the implication. Run ground.py and ground_plot.py, no seed. [Independent angular integration](ground-angular.csv) agrees within $10^{-8}$. [Excited control](ground-log.csv) loses accuracy at zeros. [Swap design](ground-test.csv) needs 13,005 blocks at .005 aggregate bias per arm with one .07071038 threshold at 1% risk. Next test the open time axis.

## 33T · The open time axis defeats one-tone uniqueness

29 December 2026 UTC · [Source 605763c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/605763c1f488e3c01e31323be91e30a6fd41304d) · [Frozen comparison e7125ec](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e7125ec70169ce99e24760a9c09e24265510e662) · [Closest result and search log](pulse-protocol.md) · [Finding, derivation and test](pulse.md) · [Data](pulse-data.csv) · [Solver](pulse.py) · [Plot](pulse_plot.py)

[Counterexample](pulse-proof.md) using the standard Gaussian plus symmetric compound-Poisson characteristic exponent (Fageot et al. Eq. 41) and ordinary coherent modes. Every common offset, unique ground and fixed-direction weak test passes, yet the finite probability cost bends. [Compression](pulse-squeeze.csv) defeats uniform linearization. Run pulse.py then pulse_plot.py, deterministic quadrature within $10^{-8}$, [Fourier audit](pulse-clock.csv) keeps the box zero mode separate. [Swap comparison](pulse-test.csv) uses 31,474 blocks, gap .09805, .005 aggregate bias and one .049025 threshold at 1% risk. Next examine independently calibrated energy.

## 33U · An energy ceiling on the harmonic sheet

29 December 2026 UTC · [Source 63eb76f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/63eb76fcd986702b8097877a4b280a45c7899538) · [Frozen comparison e37ffa3](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e37ffa3fe4d6d9160b7d657eb4f11a344fa0589c) · [Closest result and search log](height-protocol.md) · [Finding, derivation and test](height.md) · [Data](height-data.csv) · [Solver](height.py) · [Plot](height_plot.py)

[Conditional theorem](height-proof.md) via observable speed limits and normalized imaginary-time flow, García-Pintos et al. Eq. 3 and Hackl et al. Eqs. 158–159. Upper bounds on ray speeds under translation and harmonic smoothing give a mean energy ceiling. One saturated mean fixes the vacuum probability along that entire smoothing path. [Counterexamples](height-checks.md) isolate the inputs. Run height.py and height_plot.py without seeds. [Mapped circle](height-circle.csv) passes $10^{-8}$, [periodic box](height-line.csv) misses by $9.17\,10^{-6}$, [stability bound](height-stability.csv) is loose. [Energy comparison](height-test.csv) needs 47,847 launches for a gap .15250 at .01 bias, variance 2.1 and .01 errors. Next extract all information about energy measurements implied by equality.

## 33V · A full spectral law from saturation

29 December 2026 UTC · [Source 85ba9ca](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/85ba9ca4954b7f90c8f83617ba490ba2249dfa66) · [Frozen comparison fcada83](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/fcada83ef2d7f2d210e8bb4372eeb6ff491eeef9) · [Closest result and search log](spectrum-protocol.md) · [Finding, derivation and test](spectrum.md) · [Data](spectrum-data.csv) · [Solver](spectrum.py) · [Plot](spectrum_plot.py)

[Conditional derivation](spectrum-proof.md) of the standard compound-Poisson energy law, cf. Bondarenco Eq. 4 and connected moments Eqs. 1–2. Uses 33U and a spectral measurement. It fixes neither counts nor a unit of action. [Three levels](spectrum-control.csv) match initial speeds, first two moments and zero probability but break a deeper bound. Run spectrum.py and spectrum_plot.py. [Transform and cutoff](spectrum-score.csv) agree within $10^{-10}$, [simulation](spectrum-mc.csv) uses seed 3322001. [Primary test](spectrum-test.csv) separates scores by .03625 at .005 bias with 13,366 launches at 1% errors. Next test access to partial energies in independently delayed channels.

## 33W · Resolve energy at two ports

29 December 2026 UTC · [Source 7874a1e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/7874a1eb78d662b145280eb8607a4228b85e5bd4) · [Frozen comparison 6a5945a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/6a5945aed2b2fe66f940feea3670bfc9fa316821) · [Closest result and search log](ports-protocol.md) · [Finding, derivation and test](ports.md) · [Data](ports-data.csv) · [Solver](ports.py) · [Plot](ports_plot.py)

[Conditional joint law](ports-proof.md) requires commuting independent delays, empty-branch endpoints, and common and partial smoothing controls. The conventional product statistics are prior. The Hajdu–Tijdeman Thm. 1 control preserves complete marginals and total while changing conditional first-port allocation to .626109. [Cutoff](ports-cutoff.csv), [filtered failures](ports-filter.csv) and [detector records](ports-record.csv) use ports.py and ports_plot.py, deterministic tail below $10^{-10}$. The [primary number-resolving test](ports-test.csv) uses 13,924 launches, gap .06144 and .005 bias at .01 errors. Equal-efficiency threshold records miss it. Next ask whether a one-unit vector exists in the weak limit and distinguish this from preparing one.

## 33X · The one-unit direction at the vacuum

29 December 2026 UTC · [Source 377c23d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/377c23df135d0253c610764215fa64861ffac330) · [Frozen comparison 6a5d6e4](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/6a5d6e4ef8753b77c18092f79edfc52b44180309) · [Closest result and search log](silence-protocol.md) · [Finding, derivation and test](silence.md) · [Data](silence-data.csv) · [Solver](silence.py) · [Plot](silence_plot.py)

[Proof](silence-proof.md) reconstructs the two-mode coherent kernel on the reachable polydisk and its first derivative. It entails neither a herald nor a numerical action calibration. Daiss et al. Fig. 3 supplies experimental context. Run silence.py and silence_plot.py, deterministic [sector convergence](silence-cutoff.csv) and [tangent residual](silence-tangent.csv) below $10^{-8}$ at final refinement. [Records](silence-record.csv) and [primary comparison](silence-test.csv) require 547 launches at .005 aggregate bias and .01 risk for a .26973 difference. A parity flag with any fixed false-positive rate fails in the weak limit. Next test whether observer symmetry fixes the time ruler.

## 33Y · The scalar action ruler and a finite-resolution loophole

29 December 2026 UTC · [Source e2550c7](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e2550c7387b82ffb25cbbfbb4255861fa9377bf5) · [Frozen comparison 2032ede](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2032ede321070632102930d651f860f1435a3349) · [Closest result and search log](boost-protocol.md) · [Finding, derivation and test](boost.md) · [Data](boost-data.csv) · [Solver](boost.py) · [Plot](boost_plot.py)

[Proof](boost-proof.md) on real test primitives specializes the Gross and affine-group precedents. Time translation and exact collinear boost invariance fix a quadratic spectral metric up to one action scale per scalar channel. [Near periods](boost-approx.csv) break the finite inference. Run boost.py and boost_plot.py, deterministic [grid](boost-grid.csv) within $10^{-8}$ on refinement, [ratio scan](boost-scan.csv). [Vacuum comparison](boost-test.csv) needs 4,644 launches, gap .16369 and .005 bias at .01 errors. Next challenge quadraticity directly on the surface.

## 33Z · A smooth nonlinear response on the same surface

29 December 2026 UTC · [Source 88e5431](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/88e54312e13dc15206caaab2bd5ce021c5e5e056) · [Frozen comparison be491df](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/be491df54fee839db3ad2c93c13232ff90b22887) · [Closest result and search log](bend-protocol.md) · [Finding, derivation and test](bend.md) · [Data](bend-data.csv) · [Solver](bend.py) · [Plot](bend_plot.py)

[Counterexample](bend-proof.md) combines the continuous wavelet isometry with a circle, using the affine area measure of Bacry–Muzy §2.1 and the nonexpansion principle of Mallat Prop. 2.5. Every local distance and all shifts and scalings survive. A finite bend reduces energy. Run bend.py and bend_plot.py without seeds. [Refinement](bend-refine.csv) to $10^{-8}$, [finite windows and wrong area](bend-window.csv), [scan](bend-scan.csv) and [vacuum test](bend-test.csv) with 3,964 launches at .005 bias and .01 errors. [Assessment](route.md). Next check whether energy equality for a whole family can also fix phase without finite offset assumptions.
