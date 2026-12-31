# 35 · How does light become a record?

**[Start here · The first number](passive.md)** · [Amount and recipient](action.md) · [Light, time and energy units](route.md) · [Project index](../README.md) · [Research plan](../RESEARCH_PLAN.md) · [From a pulse to a clock and an outcome](../RayGeometry/route.md)

A detector may acquire information about a path and thereby reduce interference. Follow the information into the waves that leave it. How much can they tell a reader? If they carry no useful path answer, can we restore the original wave? Keep both questions separate from what gives a single fact its existence.

## Replay

From the repository root with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8 run

~~~sh
python3 -m venv /tmp/outcome-env
. /tmp/outcome-env/bin/activate
python3 -m pip install -r Absorption/requirements.txt
python3 -B OutcomeGeometry/verify.py
~~~

The [verifier](verify.py) copies scripts to a disposable local directory and compares every CSV table and PNG figure byte for byte. Font and dependency versions matter. Individual scripts write next to their source. Prior inputs are documented in [the preceding record](../RayGeometry/README.md).

## 35A · Can a silent light meter always restore the wave?

29 December 2026 UTC · [Source f18e8af](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f18e8af3c8dd41470f324c80f270e946d9495a62) · [Frozen comparison 7bac8e0](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/7bac8e04f5c36919c12bb643c9261ffc17140baf) · [Closest result and search log](silence-protocol.md) · [Finding, derivation and test](silence.md) · [Data](silence-data.csv) · [Solver](silence.py) · [Plot](silence_plot.py)

[Direct proof](silence-proof.md) specializes the equal-efficiency Gram bound (Eldar Eq. 33), phase-mixture criterion and four-phase cut (Sinjorgo et al. Eq. 57). [Further screen](silence-search.md) found McBee's broader membership test. At action .25 recovery by field measurement and phase feedback fails even without path reports. At .60 it lowers the ideal report rate from 2.213% to 1.269%. These are controlled light probes with a phase reference, not a new prediction beyond quantum optics. [One six-pair score](silence-test.csv) gives 75.7535% versus a phase ceiling of 75% at .25, 300,647 launches with .001 total bias and .01 directional risk. Next hold distances and mean energy fixed while changing the time spectrum.

Run silence.py and silence_plot.py as in [Replay](#replay). [Receiver](silence-reader.csv) · [Scan](silence-curve.csv) · [Crossings](silence-crossings.csv) · [Number cutoff](silence-grid.csv) · [Independent membership](silence-independent.csv) · [Search](silence-search.csv) · [Controls](silence-controls.csv). Seed 350011. Matrix checks to $10^{-10}$.

## 35B · Can the same temporal distances give opposite answers?

29 December 2026 UTC · [Source 3403b8f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/3403b8fb6bf064998dbddf70bc5078a9cbcb2750) · [Frozen comparison e10dd92](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e10dd92acde42ded965e261699079d082848ea45) · [Closest result and search log](delays-protocol.md) · [Finding, derivation and test](delays.md) · [Data](delays-data.csv) · [Solver](delays.py) · [Plot](delays_plot.py)

[Proof](delays-proof.md) applies the known triple phase freedom (Jozsa and Schlienz Eq. 11) to time translates of two clocks with the same six minimum costs, action and two energy moments. Recovery on silence fails for one and succeeds for the other. [The analyzer](delays-test.csv) gives 57.38% versus 50% within ordinary optics, 3,779 launches per wave at .002 bias and .01 directional risk. A full distance curve fixes the phase using positivity of frequency. Next check the cost of restricting the observed interval.

Run delays.py and delays_plot.py as in [Replay](#replay), with silence.py available. [Real boundary grid](delays-grid.csv) after extrapolation and [photon calculation](delays-number.csv) agree with their analytic targets within $10^{-10}$. [Tone weights](delays-tones.csv) · [Curves](delays-curve.csv) · [Fourier inversion](delays-invert.csv). Deterministic.

## 35C · Can a full interval of measured distances still be insufficient?

29 December 2026 UTC · [Source af47c76](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/af47c763e4fac0bc7ba40d86978b992cf0a83121) · [Frozen comparison ffd365e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ffd365eb475b668b2a957e2d79b218fc03e5632e) · [Closest result and search log](span-protocol.md) · [Finding, derivation and test](span.md) · [Data](span-data.csv) · [Solver](span.py) · [Plot](span_plot.py)

[Proof](span-proof.md) uses nonunique correlation extensions (Jorgensen and Niedziałomski Example 7.14) and a subtraction as in Lucarini et al. Eq. 8. Positive spectra with common energy and distances throughout a delay window can give distinct phases within it. The short-delay ambiguity is at most cubic in relative delay and this power is attained. Exact compact bandwidth changes uniqueness. The [computed test](span-test.csv) gives a tiny .000763 contrast and needs 66,896,476 attempts per setting at .0001 bias and .01 risk. Poor first experiment. Next supply the missing energy information locally in delay.

Run span.py and span_plot.py as in [Replay](#replay). [Spectral quadrature](span-grid.csv) agrees with the spline and singular integral to better than $10^{-8}$. [Spectra](span-spectrum.csv) · [Plot samples](span-curve.csv) · [Mismatched energies](span-controls.csv) · [Cubic check](span-bounds.csv). Deterministic.

## 35D · Can a measured energy area give the missing phase?

29 December 2026 UTC · [Source b0a28f4](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b0a28f48cebc36464f435b1255af8b425fee2c03) · [Frozen comparison 5bb883f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5bb883f310264f911b4e67ed4f6fd11bd326e1b3) · [Closest result and search log](scan-protocol.md) · [Finding, derivation and test](scan.md) · [Data](scan-data.csv) · [Solver](scan.py) · [Plot](scan_plot.py)

[Proof](scan-proof.md) specializes the phase derivative (Yang et al. Eqs. 3–4) by a direct Fourier interferogram (Naylor et al. Eq. 1). Integrating the output energy difference gives the coherent overlap phase for the same translation. Equal mean scans also occur with definite number one or zero and two with different quantum control scores. The [primary test](scan-test.csv) predicts 100% versus 65.48% with 175 launches per source, .01 bias and .01 risk. The law needs an energy histogram premise. Next ask whether weak taps generate it.

Run scan.py and scan_plot.py after the earlier scripts as in [Replay](#replay). [Power](scan-power.csv) · [Controlled delay](scan-curve.csv) · [Finite sums](scan-grid.csv) · [Continuous spectra](scan-band.csv) to $10^{-7}$ · [Alias](scan-alias.csv) · [Synthetic shot noise](scan-sampled.csv), seed 350041.

## 35E · Can many weak transfers generate a coherent mark?

29 December 2026 UTC · [Source 88757cb](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/88757cb1cbe30809e20c761a83202a6247558a39) · [Frozen comparison 07d599f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/07d599fcda1b5b53c71390ac03d0c053a8052a20) · [Closest result and search log](weak-protocol.md) · [Finding, derivation and test](weak.md) · [Data](weak-data.csv) · [Solver](weak.py) · [Plot](weak_plot.py)

[Proof](weak-proof.md) uses the beam-splitter overlaps of Nair Eqs. 11–17 and the known coherent limit of weak rotations. Concentration of total input number suffices for the limiting complex path kernel. Shared fluctuations can defeat it. The tap alone can be phase blind even with exact agreement of count laws and unread path statistics. [Homodyne comparison](weak-homodyne.csv) at fixed number versus coherent preparation gives 50% versus 80.676% in the programmed pair test. [225 attempts per source](weak-test.csv) at .01 total bias and .01 risk. Next return part of the retained beam.

Run weak.py and weak_plot.py with silence.py available as in [Replay](#replay). Independent number recurrences to $10^{-10}$ and [quadrature densities](weak-curve.csv) integrated to $10^{-11}$. Deterministic.

## 35F · How much retained light needs to come back?

29 December 2026 UTC · [Source 64daf05](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/64daf05d7c663369bf29ede5ee96d4c4c2f85aae) · [Frozen comparison c8ed936](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c8ed9360249ff0bf0679dee5345aab45a7e6e290) · [Closest result and search log](slice-protocol.md) · [Finding, derivation and test](slice.md) · [Data](slice-data.csv) · [Solver](slice.py) · [Plot](slice_plot.py)

[Proof](slice-proof.md) specializes Miatto et al. Eqs. 4–6 and resolves the accessible number sectors. Returning 1/64 of the retained beam raises the best plus score from 80.21% to 95.90% at 64 incident photons and one mean diverted. Any inaccessible fraction forbids exact silent recovery with only definitive path reports at finite size. The observable penalty can be extremely small. [Test](slice-test.csv) uses 983 attempts per setting, .01 total bias and .01 directional risk. Next ask whether a single dark-output calibration suffices for the unread evolution.

Run slice.py and slice_plot.py with silence.py available as in [Replay](#replay). [Three-mode states](slice-direct.csv) and [full access](slice-full.csv) to $10^{-9}$. [Asymptotic results](slice-asymptotic.csv) · [Plot samples](slice-curve.csv). Deterministic.

## 35G · Can a single quiet fraction certify the limiting path geometry?

29 December 2026 UTC · [Source 20d7e25](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/20d7e2573431c918db453c5c14856cfe1e174c15) · [Frozen comparison 4b7a2c2](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/4b7a2c244b584d0218db665dd2732079ef7bdbf3) · [Closest result and search log](floor-protocol.md) · [Finding, derivation and test](floor.md) · [Data](floor-data.csv) · [Solver](floor.py) · [Plot](floor_plot.py)

[Proof](floor-proof.md) starts with the fixed-mean convexity argument in Nair Eqs. 49–52. A complex extension gives a sharp pair coefficient. The [preselected comparison](floor-test.csv) uses 20,970 calibration shots, .001 bias and .01 risk. The exploratory optimal threshold .72179375417845 for the six-pair score at mean 64 has an [integer certificate](floor_certificate.py) with [endpoints](floor-certificate.csv). Next remove the mean.

Run floor.py, floor_certificate.py and floor_plot.py as in [Replay](#replay). [Linear programs](floor-lp.csv) · [Number propagation](floor-propagate.csv) to $10^{-9}$ · [Two-count mixtures](floor-pairs.csv) · [Scaling](floor-asymptotic.csv). Deterministic.

## 35H · Can two quiet fractions replace calibration of the mean?

29 December 2026 UTC · [Source 896d591](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/896d59137e1e660f3942e69c50828e8c67334bfa) · [Frozen comparison 12222a7](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/12222a7e8b43db25e503b0b34ec112ad5e8330ca) · [Closest result and search log](pair-protocol.md) · [Finding, derivation and test](pair.md) · [Data](pair-data.csv) · [Solver](pair.py) · [Plot](pair_plot.py)

[Proof](pair-proof.md) specializes the general linear-program comparison on p. 6 of [Fundamental limits](https://arxiv.org/pdf/2503.17480#page=6). A change of weights gives both a tangent score and the sharp infimum over all photon distributions. A single threshold without a mean fails. [Calibration design](pair-test.csv) uses 153,118 independent paired readings, .001 bias and .01 risk. [Losses](pair-fake.csv) can invalidate it. Next test whether splitting laws justify a count model.

Run pair.py and pair_plot.py with floor.py available as in [Replay](#replay). Deterministic [optical propagation](pair-optical.csv) to $10^{-10}$, [linear programs](pair-opt.csv) to $10^{-8}$ at the largest cutoff, [far-tail solutions](pair-tail.csv) including failed attempts.

## 35I · Can splitting a beam into many ports force an integer count?

29 December 2026 UTC · [Source e3ea543](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e3ea5431284a570008af754e13df2629f0977714) · [Frozen comparison 7cceb69](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/7cceb698d5f62e68f3b4ff62d7d0adb05edb23a7) · [Closest result and search log](divide-protocol.md) · [Finding, derivation and test](divide.md) · [Data](divide-data.csv) · [Solver](divide.py) · [Plot](divide_plot.py)

[Proof](divide-proof.md) uses the established Kallenberg Theorem 12.12 and Baslingker–Dan Theorem 3. One unequal splitter gives an exact TV separation against every integer mixture. A uniform approximation over all fractions is closest at adjacent powers. [Design](divide-test.csv) uses 74,827 launches with .002 bias and .01 risk. [Calibration failure](divide-controls.csv) gives an exact false match. No common energy per mark follows. Next add calibrated calorimetry.

Run divide.py and divide_plot.py as in [Replay](#replay). Deterministic [mask enumeration](divide-groups.csv), [subset inversion](divide-extend.csv) to $10^{-10}$, [independent linear programs](divide-uniform.csv) within $10^{-8}$ at the finest resolution.

## 35J · Can one finite splitter check the amount per mark without counting them?

29 December 2026 UTC · [Source 1f83918](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1f8391832f557cc1cda162c97cf2e502f35c224c) · [Frozen comparison bf9726c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/bf9726c0d9f18ccfd7c3a7a8b2f1b275c412370a) · [Closest result and search log](portion-protocol.md) · [Finding, derivation and test](portion.md) · [Data](portion-data.csv) · [Solver](portion.py) · [Plot](portion_plot.py)

[Proof](portion-proof.md) adds joint emptiness and total energy to established partition variance and the response moments of Saldanha et al. Eqs. 4–9. Two bounded scores vanish together exactly at one common amount under conditional independent routing. [Design](portion-test.csv) uses 35,642 launches for two specified controls, bias .002, family risk .01. [Large inputs](portion-tail.csv) and [loss](portion-loss.csv) limit the inference. Next replace the packet model with regrouping of actual readings.

Run portion.py and portion_plot.py as in [Replay](#replay). Deterministic [subset allocation](portion-outcomes.csv), [quantum amplitudes](portion-number.csv) to $10^{-9}$ and [varying amounts](portion-curve.csv).

## 35K · Can regrouping energy meters replace independently routed marks?

29 December 2026 UTC · [Source 2edad66](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2edad6675556b00fc5f5ebf8c3724c3eac258ee5) · [Frozen comparison 5fc2ffa](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5fc2ffaacfd516a00f12e2531ffe86aafaa8a015) · [Closest result and search log](refine-protocol.md) · [Finding, derivation and test](refine.md) · [Data](refine-data.csv) · [Solver](refine.py) · [Plot](refine_plot.py)

[Proof and finite bound](refine-proof.md) specialize Kallenberg's representation of processes with interchangeable increments, 1973, using a collision argument. Conditional on the symmetry, two observed means determine unit sizes without an input photon distribution. [Design](refine-test.csv) uses 27,868 attempts, .002 total bias per mean and .01 family risk for [two specified controls](refine-controls.csv). [A smear inside each cell](refine-hidden.csv) defeats any finite hierarchy. Next seek a dynamical reason for the equalities.

Run refine.py and refine_plot.py as in [Replay](#replay). Deterministic enumeration to $10^{-9}$ through 16 cells and [finite discrepancies](refine-depth.csv) through 131,072 cells.

## 35L · Can the same time geometry predict both count and energy fluctuations?

29 December 2026 UTC · [Source 36884d7](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/36884d7f79548029757c4623aa67f61c4e214f52) · [Frozen comparison ff41601](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ff41601a9c719aa779fda15bfb7cd30a22a700bc) · [Closest result and search log](curvature-protocol.md) · [Finding, derivation and test](curvature.md) · [Data](curvature-data.csv) · [Solver](curvature.py) · [Plot](curvature_plot.py)

[Proof](curvature-proof.md) combines the established energy-variance speed relation and partition noise comparison of Takeoka et al. Eqs. 1–3 with the 35K hierarchy. No supplied count law or Poisson preparation. Interchangeable arrays and calibrated spectral response remain. [Test](curvature-test.csv) uses 1,932 and 308 independent launches, bias .003 and .01 family risk. A hidden power source preserves the phase and changes the absorbed energy imbalance. Next drop interchangeability.

Run curvature.py and curvature_plot.py with weak.py available as in [Replay](#replay). Deterministic [array enumeration](curvature-cells.csv) and [creation amplitudes](curvature-number.csv) to $10^{-9}$. [Phase and tap steps](curvature-curve.csv).

## 35M · Are interchangeable cells necessary for integer energy readings?

29 December 2026 UTC · [Source 994adc5](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/994adc5a37de3bb92cce7affd5d394e642946e0a) · [Frozen comparison 6f4e85d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/6f4e85d0620d425a814d73357f9665e93f1e3617) · [Closest result and search log](local-protocol.md) · [Finding, derivation and test](local.md) · [Data](local-data.csv) · [Solver](local.py) · [Plot](local_plot.py)

[Proof](local-proof.md) uses the elementary second-moment bound and relates it to Daley–Vere-Jones Eq. 9.3.17. The order of the finite rounding error is sharp. Exact one- and two-address statistics need not determine triples, as expected from the prior realizability results. [Design](local-test.csv) uses 44 trials at .02 bias and .01 risk. Next test if a smooth source path can supply a guaranteed single unit.

Run local.py and local_plot.py with weak.py available as in [Replay](#replay). [Resolution controls](local-bounds.csv), [missed small signals](local-threshold.csv) and exact address enumeration with independent optical amplitudes to $10^{-9}$.

## 35N · Can an amplitude path from vacuum reach a sure single unit?

29 December 2026 UTC · [Source 6772277](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/6772277b33a355780e3fb739713978633ae0dfb6) · [Frozen comparison d104b99](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d104b99b9625c799fa73163226bb78d6a2c51415) · [Closest result and search log](ramp-protocol.md) · [Finding, derivation and test](ramp.md) · [Data](ramp-data.csv) · [Solver](ramp.py) · [Plot](ramp_plot.py)

[Proof](ramp-proof.md) uses Ito–Dechant Appendix A to extract the complete scalar law, with a bounded exponential error estimate. One common change permits [invisible correlations](ramp-joint.csv). A box of separate controls suffices. [Comparator](ramp-controls.csv) and [test](ramp-test.csv) use 1,029 attempts, .003 bias and .01 directional risk, conditional on path calibration. Next reduce the number of controls.

Run ramp.py and ramp_plot.py as in [Replay](#replay). Deterministic [step refinement](ramp-steps.csv) and mode cutoff tests to $10^{-9}$, [mean errors](ramp-near.csv) and [plot samples](ramp-curve.csv).

## 35O · How many timed comparisons fix a joint energy law?

29 December 2026 UTC · [Source e83915a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e83915a9f0c3c059f554e0396ad8d54bd03ccef6) · [Frozen comparison 2689bbb](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2689bbbd2e4492192e2b293f1643adad02793ca9) · [Closest result and search log](paths-protocol.md) · [Finding, derivation and test](paths.md) · [Data](paths-data.csv) · [Solver](paths.py) · [Plot](paths_plot.py)

[Proof and scope](paths-proof.md) use Tanguy et al. Theorems 1–3 and the quantitative Heppes Proposition 2.3. Distinct laws matching all projections can agree with the full control conditions. [Test](paths-test.csv) uses 35,978 launches, .002 bias and .01 risk. [Resolution](paths-gaps.csv) and [swap counterexamples](paths-swaps.csv). Next remove the supplied unit.

Run paths.py and paths_plot.py with ramp.py available as in [Replay](#replay). Independent displaced modes, cutoffs to 64 and [full tilted responses](paths-tilt.csv). Halving the final derivative step to .000005 gave error below $10^{-9}$.

## 35P · Can the detector tell us the size of a quantum?

29 December 2026 UTC · [Source 6fc2924](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/6fc292431eacf81215a3ad31b1b60b505bfd1ad0) · [Frozen comparison 4355598](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/4355598bad4b7a44d406f163fff7bc1d6f76c095) · [Closest result and search log](meter-protocol.md) · [Finding, derivation and test](meter.md) · [Data](meter-data.csv) · [Solver](meter.py) · [Plot](meter_plot.py)

[Proof](meter-proof.md) integrates the known speed bound of Nicholson et al. Eq. 9. The finite score gives a lower bound on discrepancy at a fixed action. [Test](meter-test.csv) uses 741 trials, .003 bias and .01 directional risk. [Gamma controls](meter-gamma.csv) pass endpoint calibration. Next replace efficiency by observed splitting conditions.

Run meter.py and meter_plot.py with ramp.py available as in [Replay](#replay). Adaptive integration, [support and chord refinement](meter-steps.csv) to $10^{-9}$ and $10^{-4}$ respectively. [Mode calculation](meter-score.csv) agrees within $10^{-9}$.

## 35Q · Can watching rejected light reveal a common action scale?

29 December 2026 UTC · [Source 49574fd](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/49574fd43db27dd6531ed5ff85c0667c7224580e) · [Frozen comparison 3ac48d7](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/3ac48d718fad76fd2d9d68aacb19ccfeb78db341) · [Closest result and search log](quiet-protocol.md) · [Finding, derivation and test](quiet.md) · [Data](quiet-data.csv) · [Solver](quiet.py) · [Plot](quiet_plot.py)

[Proof](quiet-proof.md) uses Nunn et al. Eqs. 1–7 and separates the energy response from a source condition. [Curves](quiet-curve.csv) show a false match. [Test](quiet-test.csv) uses 303 launches, .003 bias and .01 directional risk. Next split a second time, retaining all launches.

Run quiet.py and quiet_plot.py with weak.py available as in [Replay](#replay). Independent creation amplitudes and [support checks](quiet-steps.csv) to $10^{-9}$.

## 35R · Can splitting a second time force whole payments and their destination?

29 December 2026 UTC · [Source 8bb7350](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/8bb73506c6a2f6f07ad24cdb31e11920ad2dce6e) · [Frozen comparison cdba7b4](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/cdba7b4f53c91b1692bd56570ef683fe77d23dfb) · [Closest result and search log](retap-protocol.md) · [Finding, derivation and test](retap.md) · [Data](retap-data.csv) · [Solver](retap.py) · [Plot](retap_plot.py)

[Proof](retap-proof.md) uses the Bernoulli obstruction in Albeverio et al. §4.1 Eq. 9. The [polynomial bound](retap-cert.csv), [missing setting](retap-min.csv) and [hidden totals](retap-mixed.csv) separate exact and finite claims. [Design and controls](retap-check.md) give [30,291 launches](retap-test.csv), .003 bias and .01 risk. Next remove the parallel assumption.

Run retap.py and retap_plot.py with weak.py available as in [Replay](#replay). Optical calculation to $10^{-9}$, decimals to 94 significant digits. [Linear program](retap-grid.csv) retained with failed normalization checks and independently recomputed errors.

## 35S · Do ordered quiet rates and route equivalence already force equal payments?

29 December 2026 UTC · [Source e8b33c9](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e8b33c90768ba2c951eb03426500ba26c69e9886) · [Frozen comparison b6bfabb](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b6bfabbe103678e2848becfe2bbb0aed78cd0e23) · [Closest result and search log](order-protocol.md) · [Finding, derivation and test](order.md) · [Data](order-data.csv) · [Solver](order.py) · [Plot](order_plot.py)

[Proof](order-proof.md) distinguishes the prior affine result of Krühner and Larsson Prop. 5.1. [Pairings](order-pairs.csv) and a [flat-response control](order-flat.csv) test strict order. [Direct design](order-test.csv) uses 16,134 launches, .002 bias and .01 risk. [Rare branches](order-rare.csv) can make recursive testing impractical. Next connect the result to the action scale of a wave comparison.

Run order.py and order_plot.py with weak.py available as in [Replay](#replay). Exact rational order bounds, exhaustive permutations to level 8 and [independent optical modes](order-modes.csv) to $10^{-9}$.

## 35T · Do the time drawing and energy steps agree?

29 December 2026 UTC · [Source 316b72b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/316b72bbb3e6ec14c99372d51b2cb12f54a342db) · [Frozen comparison a30aaa2](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a30aaa25b92f11f423b4dd0a8fd37b2dea1ac4b9) · [Closest result and search log](compare-protocol.md) · [Finding, derivation and test](compare.md) · [Data](compare-data.csv) · [Solver](compare.py) · [Plot](compare_plot.py)

[Proof](compare-proof.md) uses existing Fourier spectroscopy, including Eq. 2 in the screen. [Controls](compare-controls.csv) break the inference by a shared threshold. Loss can exactly imitate a different step. [Finite-tap design](compare-test.csv) requires a third factorial moment bound, 39,240 launches, .02 slope bias and .01 risk. Next test two occupied inputs.

Run compare.py and compare_plot.py with weak.py available as in [Replay](#replay). [Harmonic solver](compare-sheet.csv) within $10^{-4}$ relative error, [occupation support](compare-cutoff.csv) to $10^{-9}$ absolute error and separate [tap refinement](compare-steps.csv).

## 35U · Can the same splitting rule predict what happens when both inputs carry light?

29 December 2026 UTC · [Source f565c90](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f565c907465e9b8d15d88784c66674e5946e0d55) · [Frozen comparison f651d94](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f651d942fcec80426d32f41c63a23aaf24c0ac0b) · [Closest result and search log](reverse-protocol.md) · [Finding, derivation and test](reverse.md) · [Data](reverse-data.csv) · [Solver](reverse.py) · [Plot](reverse_plot.py)

[Proof](reverse-proof.md) contrasts Karczewski et al. Eq. 6, PRA 100 Eq. 14 and the quantum factorial moments. [Binary failure](reverse-binary.csv), [three-port](reverse-joint3.csv) and [four-port](reverse-joint4.csv) comparisons. [Joint design](reverse-check.md) requires [1,774 launches](reverse-test.csv), .002 bias and .01 risk. Next compare phase-randomized preparations.

Run reverse.py and reverse_plot.py as in [Replay](#replay). Number-state propagation through eight units, exact small permanents, probability tolerance $10^{-9}$.

## 35V · Can scrambling phases explain the joint probabilities missing at three ports?

29 December 2026 UTC · [Source 709456e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/709456eb1df29a4bedb83283ba1fa6b1457b4fa3) · [Frozen comparison 025d944](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/025d944f58e623e30f4cc35ea552bff54251ba87) · [Closest result and search log](scramble-protocol.md) · [Finding, derivation and test](scramble.md) · [Data](scramble-data.csv) · [Solver](scramble.py) · [Plot](scramble_plot.py)

[Proof](scramble-proof.md) uses the established mixture equations and phase quadrature. [Rank](scramble-rank.csv), [phase](scramble-phases.csv), [power-grid](scramble-grid.csv) and [hidden-label](scramble-label.csv) controls. [Design](scramble-check.md) requires [60,960 launches in each group](scramble-test.csv), .002 bias in each and .01 directional risk. Next test a geometric alternative to assuming preparation equivalence.

Run scramble.py and scramble_plot.py with reverse.py available as in [Replay](#replay). Independent wave and number calculations agree within $10^{-9}$.

## 35W · Can a distance condition supply the missing link between phase and joint outcomes?

29 December 2026 UTC · [Source 1943c56](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1943c56142826203382fc2d0a0abf0739d54b99e) · [Frozen comparison cdff046](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/cdff046eabd2b66d722c2457f811bdc7e9567978) · [Closest result and search log](gram-protocol.md) · [Finding, derivation and test](gram.md) · [Data](gram-data.csv) · [Solver](gram.py) · [Plot](gram_plot.py)

[Proof](gram-proof.md) combines the classical Euclidean criterion, Gretton et al. Lemma 6 and calibrated wave comparisons. [Checks](gram-check.md), [24 labels](gram-pairs.csv), [weights](gram-weights.csv) and [quadratic comparison](gram-line.csv). [Test](gram-test.csv) needs over 10 billion launches at .01 directional risk under severe bias control. Prefer the narrower joint observation for that particular rival. Next relate this distance to the time sheet.

Run gram.py and gram_plot.py with reverse.py and scramble.py available as in [Replay](#replay). Independent creation amplitudes and eigenvalue checks, $10^{-9}$ tolerance.

## 35X · Can the wave-history distance generate the geometry of individual records?

29 December 2026 UTC · [Source 02b454b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/02b454b40e582cf6b314352212b81ee76da202d4) · [Frozen comparison 3a96983](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/3a9698376fd1807e19255999da34cc3eb030de75) · [Closest result and search log](labels-protocol.md) · [Finding, derivation and test](labels.md) · [Data](labels-data.csv) · [Solver](labels.py) · [Plot](labels_plot.py)

[Proof](labels-proof.md) starts from the known phase-averaged Bessel formula of Allevi et al. Eqs. 1–4. Independent low-brightness comparisons identify a fixed labeling. [Balanced false pass](labels-mix.csv), [restricted positive range](labels-away.csv), [binary imitation](labels-binary.csv), [high levels](labels-low.csv) and [rotated bases](labels-rotation.csv). [Design](labels-check.md) uses [21,099 pairs](labels-test.csv), .002 bias and .01 risk. Next test the physical need for saturation.

Run labels.py and labels_plot.py with reverse.py, ramp.py and weak.py available as in [Replay](#replay). Separate [cutoff](labels-cutoff.csv) and [phase quadrature](labels-angles.csv) checks to $10^{-9}$. All studies through 35X reproduced 145 tables and 24 figures byte for byte.

## 35Y · Can a second receiver give a symbol its number?

29 December 2026 UTC · [Source 6a5c30e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/6a5c30eca226054b65a28f9a9854915973888d13) · [Frozen comparison 37daecd](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/37daecdd27e2aa292f81aef583c230d567c18731) · [Closest result and search log](receiver-protocol.md) · [Finding, derivation and test](receiver.md) · [Data](receiver-data.csv) · [Solver](receiver.py) · [Plot](receiver_plot.py)

[Proof](receiver-proof.md) combines the grouping theorem in 35I and the optical identities of Zambra et al. Eq. 1 and Grygar et al. Eqs. 3–5. [Hidden and ordinary responses](receiver-wave.csv), [signed failure](receiver-signed.csv), [cell resolution](receiver-cells.csv), [finite bounds](receiver-bounds.csv), [separate numerical refinements](receiver-refine.csv). [Quiet test](receiver-test.csv) requires 630 launches at .002 adverse bias and .01 directional risk. Next try passive composition without the thermal comparison.

Run receiver.py with ramp.py available and receiver_plot.py as in [Replay](#replay). Deterministic, $10^{-9}$ tolerance. All 152 tables and 25 figures through 35Y replayed byte for byte.

## 35Z · Can ordinary passive division supply the missing positivity?

29 December 2026 UTC · [Source 49fd109](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/49fd109a489f19c8dcc2de3e9c6a6d37e879037b) · [Frozen comparison f357209](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f35720948eacd3aac9be441b4bf67474ec18a0a3) · [Closest result and search log](passive-protocol.md) · [Finding, derivation and test](passive.md) · [Data](passive-data.csv) · [Solver](passive.py) · [Plot](passive_plot.py)

[Proof](passive-proof.md) uses the known Laguerre filter, Eqs. 4–5 of arXiv:1512.08844, and full bunching, Spagnolo et al. Eqs. 4–5. [Checks](passive-check.md), [phase scan](passive-phase.csv), [cutoff](passive-cutoff.csv), [joint successes](passive-fusion.csv), [noise](passive-leak.csv), [negative prediction](passive-signed.csv). [Primary contrast](passive-test.csv) needs 68,971 launches per setting at .0005 adverse bias and .01 risk. Next try phase-sensitive comparisons.

Run passive.py and passive_plot.py as in [Replay](#replay). Independent creation paths and polynomial tests to $10^{-9}$. All 159 tables and 26 figures through 35Z reproduced byte for byte.
