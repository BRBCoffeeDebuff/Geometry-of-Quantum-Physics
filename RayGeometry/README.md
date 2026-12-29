# 34 · How much of the quantum state does the clock determine?

[Short guide](route.md) · [Project index](../README.md) · [Active plan](../RESEARCH_PLAN.md) · [From a light pulse to one energy unit](../ActionScale/route.md)

An energy histogram describes one preparation. An interference experiment compares two. What extra information is needed to go from one to the other? We seek an explanation with fewer physical inputs, counting the assumptions independently of numerical agreement.

## Replay

From the repository root with Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8 run

~~~sh
python3 -m venv /tmp/ray-env
. /tmp/ray-env/bin/activate
python3 -m pip install -r Absorption/requirements.txt
python3 -B RayGeometry/verify.py
~~~

The [verifier](verify.py) uses a disposable directory and compares all data and plots byte for byte. Versions and fonts matter. The individual scripts write their own files next to the source. See the [prior action and energy calculations](../ActionScale/README.md#replay) for the input results.

## 34A · Energy and a bound on arbitrary changes of shape

29 December 2026 UTC · [Source c22d050](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c22d05026b12563e571e9e16d934ea60a914459e) · [Frozen comparison 0794877](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/07948778765f98cded058bb362abb18e8aec95d5) · [Closest result and search log](clock-protocol.md) · [Finding, derivation and test](clock.md) · [Data](clock-data.csv) · [Solver](clock.py) · [Plot](clock_plot.py)

[Conditional theorem](clock-proof.md). Energy saturation for every regular input plus the full chord bound and a single advancing clock imply holomorphicity, then Calabi rigidity fixes all overlaps. See Avdoshkin–Popov §VI, Eqs. 37–39. No independent port clocks or common-offset probability required. [Failure cases](clock-checks.md) include a twist preserving every separate clock path. Run clock.py then clock_plot.py. Deterministic [number cutoff](clock-cutoff.csv), [speed refinement](clock-speed.csv), [phase transport](clock-transport.csv) to $10^{-8}$ for the stated transport checks, [shape scan](clock-scan.csv) and [one swap decision](clock-test.csv), 172 pairs at .005 bias and .01 errors. A faster twist passes one pair. Next assess ensemble calibration and finite precision.

## 34B · One ensemble mean and a rare calibration failure

29 December 2026 UTC · [Source 95eda21](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/95eda21d1da52fa45f5c2846719fefaab179bd97) · [Frozen comparison 80b3540](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/80b35403450c8dc0034fa82fa5d5f17d7ac6e4a9) · [Closest result and search log](ensemble-protocol.md) · [Finding, derivation and test](ensemble.md) · [Data](ensemble-data.csv) · [Solver](ensemble.py) · [Plot](ensemble_plot.py)

[Exact reduction](ensemble-proof.md) to full-support sampling on a sphere via the monotone deficit in 33U Eq. 4. An arbitrary small mean shortfall can hide large losses as dimension grows. [Simulation](ensemble-mc.csv) normalizes complex Gaussian vectors with seed 3402001. [Projection and expansion](ensemble-control.csv), [unequal frequencies](ensemble-depth.csv) and quadrature of the clipping mean to relative $10^{-10}$ use ensemble.py and ensemble_plot.py. [Directed design](ensemble-test.csv) takes 177 launches at .005 bias and .01 errors. Next check whether finite saturation in basis directions determines the one-unit tangent even when it misses some large inputs.

## 34C · A finite basis fixes the first excitation

29 December 2026 UTC · [Source 3a7ee1e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/3a7ee1eab9aaf059b1908a12616775a84be09c21) · [Frozen comparison 0c84e0a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0c84e0a769a764d0a9e1f15591db68abaa91f44f) · [Closest result and search log](basis-protocol.md) · [Finding, derivation and test](basis.md) · [Data](basis-data.csv) · [Solver](basis.py) · [Plot](basis_plot.py)

[Conditional proof](basis-proof.md) via Hilbert-space centroids and the axial spectral lemma 33V. Distinct from coherent process tomography Eq. 12 in the protocol, the derivative is deduced for a nonlinear preparation family. Exact basis means suffice for a linear one-unit tangent. Finite strength can fail. Run basis.py and basis_plot.py. [Cutoff check](basis-cutoff.csv) and independent projection within $10^{-8}$, [flag guarantee](basis-precision.csv) and [directed vacuum decision](basis-test.csv), 222 launches at .005 bias and .01 errors. Next test approximate mean calibrations and false flags.

## 34D · Finite error erases the tangent but leaves a finite-strength bound

29 December 2026 UTC · [Source 0d083bc](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0d083bcee13fbd66483029d123ad69fca97a538a) · [Frozen comparison f7a8e76](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f7a8e7643983a3c6a0166aa440115a133b945b61) · [Closest result and search log](window-protocol.md) · [Finding, derivation and test](window.md) · [Data](window-data.csv) · [Solver](window.py) · [Plot](window_plot.py)

[Counterexample and bound](window-proof.md). A [dead zone](window-dead.csv) defeats the limiting claim even under uniform absolute calibration. The known number moment bound, PRA 101, 053815 Eq. 13, and the Hilbert centroid give a finite-strength window with a common frame. Run window.py and window_plot.py. [Scan](window-scan.csv), [complex checks](window-check.csv), seed 3404001 and mean error below $10^{-12}$. [Energy test](window-test.csv) requires 61.875 billion launches by a sufficient variance-only estimate at .00001 bias and .01 errors. Next examine the physical basis of the global distance condition.

## 34E · What can a force reversal certify?

29 December 2026 UTC · [Source 062f2b4](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/062f2b43ccefc0d7888630c26b4b2f011a128231) · [Frozen comparison 22abdaf](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/22abdaf529ea6210202901364f0eebb321b554ad) · [Closest result and search log](force-protocol.md) · [Finding, derivation and test](force.md) · [Data](force-data.csv) · [Solver](force.py) · [Plot](force_plot.py)

**Conditional theorem and source test.** The [proof](force-proof.md) uses Hangleiter et al. Eq. 12 and the variational principle. A quadratic equilibrium energy supplies both the mean and the excess after a switch. A unit gap converts that excess into a distance bound. Affine control and clock rotation remain physical inputs. A [nonlinear calibration](force-twist.csv) and a [third level](force-link.csv) defeat weaker readings. Run force.py and force_plot.py under [Replay](#replay). No random draws. The [basis check](force-cutoff.csv), [ramp](force-time.csv) and [time refinement](force-steps.csv) reach the frozen tolerance after doubling the longest grid. For the [one comparison](force-test.csv), 618 independent reversals separate ground probabilities 0.368 and 0.5 at cutoff 0.43394 with bias ≤0.005 and each one-sided error ≤0.01. No new quantum prediction. Next screen exact static response without a gap bound.

## 34F · What does a perfect spring conceal?

29 December 2026 UTC · [Source b543ab8](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b543ab8f51cded5ce6716170d2e654a7f48ac547) · [Frozen comparison 68316e6](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/68316e66667ee5e20f4982ee22920f5503f25811) · [Closest result and search log](ladder-protocol.md) · [Finding, derivation and test](ladder.md) · [Data](ladder-data.csv) · [Solver](ladder.py) · [Plot](ladder_plot.py)

**Theorem and counterexample.** [Proof](ladder-proof.md) using the Schur complement in Damanik et al. Prop. 2.14. For one level at each integer a linear rotating drive and quadratic response fix the oscillator links. A connected repeated-level chain with one downward step refutes this inference even with exact response at all forces. Run ladder.py and ladder_plot.py under [Replay](#replay), deterministic to $10^{-8}$ at the last [cutoff](ladder-cutoff.csv). A lost phase in the first formula failed a [quarter turn](ladder-pairs.csv) and was corrected. [Preselected test](ladder-test.csv) at 0.5 requires 2,716,650 independent free vacuum reports for threshold 0.7769595, bias ≤0.00092064, error ≤.01 per model. The larger contrast at one is exploratory. Next test spectra restricted to excitations produced by the force.

## 34G · A whole ladder from one dark rotation

29 December 2026 UTC · [Source 517d4d2](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/517d4d2921e2c62cacd674ac39eee6d1e8e3b6a6) · [Frozen comparison 45bdc16](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/45bdc16815d3469ef69f00437cc3a2a15a607f42) · [Closest result and search log](dark-protocol.md) · [Finding, derivation and test](dark.md) · [Data](dark-data.csv) · [Solver](dark.py) · [Plot](dark_plot.py)

**Conditional theorem.** [Proof](dark-proof.md) separates the established moment bounds of You and He Eqs. 3.4–3.7 from a one-bias inverse argument. Exact absence of every lowering transition, stationary preparation, vacuum overlap and a linear drive with one exact free frequency force oscillator links on the vacuum sector. No prior static parabola, fixed driven gap or full ladder required. Run dark.py and dark_plot.py under [Replay](#replay). The [line list](dark-lines.csv), [missing weight example](dark-missed.csv), [cutoff](dark-cutoff.csv) and [step refinement](dark-step.csv) distinguish finite resolution from numerical error below $10^{-8}$ on the checked identities. No random draws. [Comparison](dark-test.csv) at 0.5 needs 1,608 independent scans under the stated noise law, midpoint 0.015139, bias ≤0.0075695 and each error ≤.01. It cannot certify a mathematical zero. Next bound finite errors in released energies.

## 34H · Predicting a histogram from a nearly dark drive

29 December 2026 UTC · [Source 4fbbd37](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/4fbbd37e04b78e918c2202fff6d45c8cf120c326) · [Frozen comparison 10187b5](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/10187b52f4bd2593f2bbc347b300dee473b72eb3) · [Closest result and search log](counts-protocol.md) · [Finding, derivation and test](counts.md) · [Data](counts-data.csv) · [Solver](counts.py) · [Plot](counts_plot.py)

**Quantitative theorem and failed extrapolation.** The [proof](counts-proof.md) feeds a projected ground-state equation into Röllin Eq. 2.2. With calibrated response and mean, twice radius times the square root of the lowering strength bounds variation at that setting plus explicit calibration errors. An [avoided crossing](counts-cross.csv) breaks extrapolation at arbitrarily small coupling. [Scan](counts-scan.csv), [per-bin witness](counts-bins.csv) and [refinement](counts-cutoff.csv) via counts.py and counts_plot.py under [Replay](#replay), deterministic with $10^{-8}$ checks. [Finite test](counts-test.csv) allocates .01 across four calibrations and the comparison as described in the note, including 9,247 releases. Under the example bounds the predicted zero fraction must be within .013 of .7788. No click law follows. Next generalize the exact inverse argument to several frequencies.

## 34I · One clock and several frequencies

29 December 2026 UTC · [Source f077613](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f07761320e89d59b3f1fe8dbb7e0298e5cdf87e6) · [Frozen comparison e0be773](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e0be7733f9bbe433c419a77648ca2156755fcdbd) · [Closest result and search log](tones-protocol.md) · [Finding, derivation and test](tones.md) · [Data](tones-data.csv) · [Solver](tones.py) · [Plot](tones_plot.py)

**Conditional inverse result and two failures.** [Proof](tones-proof.md) compares Man’ko et al. §12 and Hall p. 11. A single nonzero bias with separate exact lowering nulls forces product coefficients when no energy sums coincide. It leaves off-family operators unidentified. The [equal-frequency](tones-equal.csv) and [1 to 2](tones-phase.csv) controls defeat extrapolation. Use tones.py, tones_certificate.py and tones_plot.py under [Replay](#replay). [Cutoffs](tones-cutoff.csv) reach $10^{-8}$ on the specified comparisons. The [integer trial vector](tones-vector.csv) and [certificate](tones-certificate.csv) include the omitted edges, tightened from level 14 to 18. [Finite resolution](tones-resolution.csv) limits interpretation. [Reversal test](tones-test.csv) distinguishes 0.606531 and 0.593880 at 230,220 independent releases, bias ≤0.0031625 and error ≤.01 each side. Next try an energy budget on the force channels in place of spectral separation.

## 34J · A pulse source and a minimum on its boundary

29 December 2026 UTC · [Source 4f97e9f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/4f97e9f2f4b1de17c9855c8117eec62fbd67c1cb) · [Frozen comparison cd53672](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/cd536723098106d5bf6c270298d6cd92a84545ad) · [Closest result and search log](budget-protocol.md) · [Finding, derivation and test](budget.md) · [Data](budget-data.csv) · [Solver](budget.py) · [Plot](budget_plot.py)

**Conditional inverse theorem.** [Proof](budget-proof.md) compares van Hove Theorem 2.6 in the cited semiclassical analysis. A lower-channel energy inequality, additive clock and exact cost at two calibrated forces give the complex coherent overlap even on a continuous spectrum. The [strong-link and weak-link controls](budget-controls.csv) separate the conditions. [Soft modes](budget-soft.csv) defeat a uniform energy tolerance. Run budget.py and budget_plot.py under [Replay](#replay). The [two-mode](budget-modes.csv), [frequency](budget-band.csv) and [smoothing](budget-depth.csv) calculations meet $10^{-8}$ at refinement, without sampling. [Pulse test](budget-test.csv) predicts a match probability 0.353455 at shift one. Use 11,775 independent comparisons for .020 tolerance, bias ≤.005 and two-sided risk .01. Same quantum prediction. Next ask whether an independently motivated source stability principle entails the energy budget.

## 34K · A stability test for the energy bound

29 December 2026 UTC · [Source 342617e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/342617e769123dc7497ecfea00651a3d92a4462e) · [Frozen comparison 7d763a4](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/7d763a4671792fd485bed6f61c07af847a26d848) · [Closest result and search log](probe-protocol.md) · [Finding, derivation and test](probe.md) · [Data](probe-data.csv) · [Solver](probe.py) · [Plot](probe_plot.py)

**Equivalence and failure of separate tests.** [Proof](probe-proof.md) uses Schur elimination and the ordinary Jaynes–Cummings block of Hwang and Plenio Eq. 1. Stability of the empty state for all simultaneous exchange probes is equivalent to the operator inequality. Product states and even all individual directions can miss the failure. Under [Replay](#replay), probe.py and probe_plot.py compare direct spectra to $10^{-10}$, [cutoffs](probe-cutoff.csv), [charge leakage](probe-broken.csv), [energy scan](probe-scan.csv) and [a high-level counterexample](probe-high.csv). [Signed energies](probe-test.csv) +0.334 versus −0.913, 24 independent estimates, bias .02 and scale .5 give each one-sided error ≤.01. Switching costs work. No general thermodynamic derivation. Next move to probabilities for filtered pulses.

## 34L · Energy distributions from silent measurements

29 December 2026 UTC · [Source d2cf2dd](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d2cf2ddb1ec511f1860b04ab248e2053e3f0d3e4) · [Frozen comparison a61baf1](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a61baf1fa0f2e32d19f27bcc9006dbbc5fc829bd) · [Closest result and search log](quiet-protocol.md) · [Finding, derivation and test](quiet.md) · [Data](quiet-data.csv) · [Solver](quiet.py) · [Plot](quiet_plot.py)

**Conditional reconstruction and finite ambiguity.** [Proof](quiet-proof.md) extends the familiar photon generating function and Nunn et al. Eqs. 1–3 to the boundary pulse. Conditional means and a joint survival rule fix an energy law. Substituting the quantum conditioned mean carries equivalent information for this observable. Run quiet.py and quiet_plot.py under [Replay](#replay). [Bins](quiet-bins.csv), [cutoff](quiet-cutoff.csv), [loss](quiet-loss.csv), [continuous mixture](quiet-pulse.csv), [alternatives](quiet-compare.csv) and [integration grid](quiet-grid.csv) separate the ambiguities from $10^{-8}$ numerical targets. [Held-out silence test](quiet-test.csv) compares .165299 and .156227 at transmission .1, 184,159 launches, bias ≤.001, risk ≤.01 per model. Next try to infer the instrument rule using compatible measurement orders.

## 34M · A local path label and a selective tap

29 December 2026 UTC · [Source 959f77e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/959f77ed14c62dd09f99ad6a1df0fa0f9016a55b) · [Frozen comparison 306d291](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/306d291eac761896eadefcd53c6924b24fb96bae) · [Closest result and search log](order-protocol.md) · [Finding, derivation and test](order.md) · [Data](order-data.csv) · [Solver](order.py) · [Plot](order_plot.py)

**Restricted proof and finite-precision counterexample.** [Derivation](order-proof.md) credits Han and Choi Eqs. 5–9. Agreement of the two joint orders, amplitude updates, fresh instruments and symmetry force squared odds. The [half tap](order-periodic.csv) misses a periodic variation. [Refinement](order-near.csv) defeats any uniform continuity-only tolerance for a second fixed tap. [Endpoint](order-end.csv) regularity can close the gap. Run order.py and order_plot.py under [Replay](#replay). Direct dilations agree to $10^{-10}$. [Single test](order-test.csv) compares contrasts 0 and .10 at 2,879 launches per ordering with bias .01 and each risk ≤.01. No event mechanism has been derived. Next check the physical reference needed for an overlap test.

## 34N · The phase reference for recognizing an original pulse

29 December 2026 UTC · [Source 17e23a1](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/17e23a1ac755fbc14a2f031e516a53357338550e) · [Frozen comparison 711eb68](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/711eb68e7bfa3143da96c4a90b2686baebe8b553) · [Closest result and search log](reference-protocol.md) · [Finding, derivation and test](reference.md) · [Data](reference-data.csv) · [Solver](reference.py) · [Plot](reference_plot.py)

**One-sided reference bound.** [Proof](reference-proof.md) uses Andersson et al. Eq. 3, total-number sectors and Berry–Wiseman Eq. 10. The best coherent-reference excess scales as inverse mean number. General number superpositions attain inverse square order, also necessary. Timing and mode sorting remain available. Under [Replay](#replay) reference.py and reference_plot.py include a [mode circuit](reference-network.csv), [three-mode expansion and tail control](reference-cutoff.csv), $10^{-8}$ final tolerance and [imperfect acceptance](reference-slack.csv). At mean four compare .435178 versus .404947, [22,503 trials per design](reference-test.csv), bias .005 and each error ≤.01. Next impose conservation of actual energy.

## 34O · A discretely spaced clock and an energy continuum

29 December 2026 UTC · [Source ce9aa33](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ce9aa331f8c0839949e7f123d2574dd2d34729b4) · [Frozen comparison 47904cb](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/47904cb0458fdf49a238e640490f590a255a7520) · [Closest result and search log](energyref-protocol.md) · [Finding, derivation and test](energyref.md) · [Data](energyref-data.csv) · [Solver](energyref.py) · [Plot](energyref_plot.py)

**Sharp spectral-type bound.** [Proof](energyref-proof.md) uses the matched-total method of our earlier band work and the conservation premise of Kuramochi and Tajima Theorem 1. The vacuum remains distinguishable in total energy for any singular clock. The 58.61% floor is an infimum, whereas a continuous band can approach 35.35%. Run energyref.py and energyref_plot.py under [Replay](#replay). [Integration](energyref-grid.csv), [independent check](energyref-check.csv) and [windows](energyref-window.csv) reach $10^{-6}$. [Binning](energyref-bin.csv) can give a false improvement. [Line widths](energyref-width.csv) give a finite relaxation. [One test](energyref-test.csv) uses 5,296 true and 11,775 shifted launches at combined risk .01 under the stated calibrations. Next restrict to a buildable optical comparison and optimize its reference spectrum.

## 34P · Shaping the reference at fixed energy

29 December 2026 UTC · [Source e4e5b0e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e4e5b0e77e4f3d3339cee87e37d0868be1c33f19) · [Frozen comparison eba6f47](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/eba6f4700184b5bdaaf3ec8dc2bcb2fbc6110918) · [Closest result and search log](shape-protocol.md) · [Finding, derivation and test](shape.md) · [Data](shape-data.csv) · [Solver](shape.py) · [Plot](shape_plot.py)

[Proof](shape-proof.md) extends standard coherent nulling (Sedlák et al. Eq. 4.1) by a constrained allocation over colors. Conditional optical optimum and causal approximation. A degree-256 transfer law misses 58.41% of unit shifts against 59.45% for an equal-energy copy. Degree four fails, and the copy wins at shift two. The reference is independently prepared. Synchronization, monitoring time, losses and detector physics remain additional assumptions. No physical trial. [Test](shape-test.csv) needs 103,544 independent shifts per design at .0005 bias and .01 directional risk. Next compare joint conservation with separate color conservation.

Run shape.py and shape_plot.py as in [Replay](#replay). Deterministic. [Grids](shape-grid.csv) · [Adaptive check](shape-check.csv) to $10^{-6}$ · [Independent optimization](shape-sqp.csv) · [Filter checks](shape-filter.csv) · [Coefficients](shape-taps.csv) · [Spectra](shape-bands.csv) · [Loss and timing](shape-loss.csv).

## 34Q · Energy, count and color resolution

29 December 2026 UTC · [Source aa09534](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/aa095341a048b5ebf1143968d185db1c506dbb72) · [Frozen comparison e8a537b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e8a537b76eaf3a50a763e88049f642fd312c4fe8) · [Closest result and search log](joint-protocol.md) · [Finding, derivation and test](joint.md) · [Data](joint-data.csv) · [Solver](joint.py) · [Plot](joint_plot.py)

[Proof](joint-proof.md) uses the sector comparison of WAY Eqs. 10–12 and [34O](energyref-proof.md) with two commuting totals. Counterexample to the passive limit for joint operations. Coherent tests at fixed number and energy lower the copy rate by .00482502. They require extra access to the relative frequencies. A single binary environmental record destroys most of the pair advantage. Two colors alone give no gain. [Test](joint-test.csv) needs 629,518 independent shifts per design for ideal laws, .0005 absolute bias and .01 directional risk. Slight original rejection seriously weakens the conclusion. No implementation or measured difference from quantum theory. Next examine how much of a detector interaction the source geometry fixes.

Deterministic joint.py, joint_certificate.py and joint_plot.py in [Replay](#replay). [Sector table](joint-sector.csv) · [Refinements](joint-grid.csv) to $10^{-7}$ · [Control data](joint-loss.csv) · [Rational enclosure](joint-certificate.csv) from the [certificate](joint_certificate.py) · [Derivation](joint-proof.md#4-a-rational-enclosure-for-the-primary-comparison).

## 34R · A matching source can still transfer a different amount

29 December 2026 UTC · [Source f4c6d5d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f4c6d5d3309aea9472dd9a505623de3a44742581) · [Frozen comparison 76ae655](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/76ae6554f8cdeec874745f59af8b3687936d607e) · [Closest result and search log](exchange-protocol.md) · [Finding, derivation and test](exchange.md) · [Data](exchange-data.csv) · [Solver](exchange.py) · [Plot](exchange_plot.py)

[Proof and minimum condition](exchange-proof.md) extend the symmetric compression idea of Bhat et al., Proposition 6. For a fully saturated equal-frequency family, matched resonant links give ordinary exchange into an empty oscillator memory. A one-level extension changes unequal exchange while passing every static preparation. The adjoint can escape the prepared span. [Test](exchange-test.csv) separates the two specific laws in ten calibrated two-excitation trials at .01 combined bias and .01 directional risk. A number-state input and endpoint meter are additional physics. [Coherent control](exchange-coherent.csv) also differs. No physical data. Next ask how to match unequal frequencies.

Run exchange.py and exchange_plot.py in [Replay](#replay). Deterministic. [Static controls](exchange-static.csv) · [Integration](exchange-solver.csv) within $10^{-9}$ · [Timing](exchange-curve.csv) · [Fourth-order excess](exchange-weak.csv). The [failed eigensolver check](exchange-proof.md#5-checks-controls-and-errors) is preserved.

## 34S · Collecting different frequencies at a common sheet depth

29 December 2026 UTC · [Source f438335](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f438335c73d0212f01016881eb94c3c2cb8b708a) · [Frozen comparison 88357bc](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/88357bc90dbfe094d7e878bae3818c7bd9607671) · [Closest result and search log](collect-protocol.md) · [Finding, derivation and test](collect.md) · [Data](collect-data.csv) · [Solver](collect.py) · [Plot](collect_plot.py)

[Proof](collect-proof.md) uses the known single-mode envelope (Dive et al. Eq. 17). Common harmonic smoothing protects the exchange of one saturated band-limited signal into an empty boson memory. In a finite set of modes it is necessary for universal path protection within the stated real resonant controls. Access to every color and a known memory are essential resources. [Band and time limits](collect-bands.csv) quantify the low-frequency cost. For a specified hidden extension the [test](collect-test.csv) needs 221 trials per schedule at .005 bias and .01 directional risk to distinguish 78.57% from certainty. Conditional theorem and simulations only. Next remove the assumption of known bosonic memory.

Run collect.py and collect_plot.py in [Replay](#replay). [Time profiles](collect-time.csv) · [Independent unitary integration](collect-step.csv) agrees within $10^{-7}$. Equal pulse areas are insufficient. The held-out near-zero ripple error at the end conceals a trajectory error.

## 34T · Full energy with a strict state-transfer ceiling

29 December 2026 UTC · [Source 9dc933f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9dc933f9ed7caedc2b129b2947e7c65f37f22d3e) · [Frozen comparison 4be8590](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/4be8590a4cf7378e2c43399c7ac09b611bddd02d) · [Closest result and search log](relay-protocol.md) · [Finding, derivation and test](relay.md) · [Data](relay-data.csv) · [Solver](relay.py) · [Plot](relay_plot.py)

[Proof](relay-proof.md) applies the standard invariant-sector overlap bound (Eq. 7 in the protocol) to two systems satisfying the same equilibrium rules. At ratio 3, complete energy transfer coexists with a sharp .75 pair ceiling under every direct schedule. One [ordinary oscillator bank](relay-bank.csv) restores the transfer in two stages. [Analyzer test](relay-test.csv) calls for 175 independent trials per design at .01 bias and .01 directional risk. A projection on the prepared state is an extra resource. No physical evidence for the additional level. Next try assembling storage from independent small receivers.

Deterministic relay.py and relay_plot.py as in [Replay](#replay). [Sector weights](relay-invariants.csv) · [Step checks](relay-check.csv) within $10^{-8}$ · [Single excitations](relay-single.csv) · [Ratios](relay-ratio.csv).

## 34U · A finite array in place of a trusted oscillator bank

29 December 2026 UTC · [Source 90096ba](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/90096ba4f8b5765e4188a1779cf82c6f5af9619d) · [Frozen comparison c36a703](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c36a703bfdbc552d92b0313ff102db59c1b708e8) · [Closest result and search log](array-protocol.md) · [Finding, derivation and test](array.md) · [Data](array-data.csv) · [Solver](arraybank.py) · [Plot](array_plot.py)

[Proof](array-proof.md) uses the prior multilevel Holstein–Primakoff mapping, Eqs. 8–12, and bounds the full time-dependent error for independent elements with unknown higher levels under a common lowering budget. [Worst-case bound](array-bound.csv) is weak at small sizes. Eight specified single-occupancy elements give .981743 exact recovery against a .75 direct ceiling for a particular pair. [Test](array-test.csv) needs 206 independent attempts per design at .01 bias and .01 directional risk. One intermediate extended system with [a pair-only pulse](array-pair.csv) suffices for this single input. No general write follows from that shortcut. No data from a physical apparatus.

Deterministic arraybank.py and array_plot.py in [Replay](#replay). [Graph comparison](array-check.csv) within $10^{-8}$ · [Concentrated coupling and mixed sites](array-control.csv). Independent, empty, coherently coupled elements and the final state projection remain physical assumptions. Next make the element occupancy readable.

## 34V · A readable bank and two levels of detail

29 December 2026 UTC · [Source b34c60e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b34c60ea88de59d8fca70a84412639382f8c4310) · [Frozen comparison 1dcd554](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1dcd554ae7424f9f12440374efc54cac70dea3f1) · [Closest result and search log](marks-protocol.md) · [Finding, derivation and test](marks.md) · [Data](marks-data.csv) · [Solver](marks.py) · [Plot](marks_plot.py)

[Proof](marks-proof.md) builds on Renes Eq. 16. On the equal array, the [joint limit](marks-curve.csv) on fixed recovery is sharp for lower bounds on site and assignment accuracy, including incompatible measurements. At eight sites recovery falls from 98.17% to 3.51% for perfect set marking and 1.75% for full marking. [Trial design](marks-test.csv) requires 50,305 independent attempts per configuration at .002 bias and .01 directional error. A phase kick with no record gives zero recovery. This fixed decoder has no access to the record. A failure need not mean the stored wave is irrecoverable. Next allow a new decoder, and account for what it leaves behind.

Run marks.py and marks_plot.py as in [Replay](#replay) after the 34U table. [Step checks](marks-grid.csv) to $10^{-8}$ · [Independent measurement searches](marks-lp.csv), seed 340221 · [Biased controls](marks-bias.csv).

## 34W · Which parts of a marked wave can still be read?

29 December 2026 UTC · [Source fbf90e6](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/fbf90e6cad7572f4ed2bd25af115f7a2fdfa8cf6) · [Frozen comparison 8973700](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/8973700b9bdb7282817a7705e51fa3e117350a44) · [Closest result and search log](decode-protocol.md) · [Finding, derivation and test](decode.md) · [Data](decode-data.csv) · [Solver](decode.py) · [Plot](decode_plot.py)

[Proof](decode-proof.md) specializes known quantum error correction and trace-norm recovery (Bény and Oreshkov Theorem 3, Miatto et al. Eqs. 4–6) to finite auxiliary space and site labels. Eight blank states restore an unknown two-tone excitation perfectly with a site-only mark and identical site probabilities, but at most half the joint phase-sensitive score with full tone information. The register carries three bits of reset entropy. [Test](decode-test.csv) uses 40 independent attempts per setting, .01 bias and .01 directional risk. This changes the input and decoder from 34V. No outcome selection follows. Next challenge a stochastic law for the selection itself.

Run decode.py and decode_plot.py as in [Replay](#replay), tolerance $10^{-9}$. [Nonuniform](decode-bias.csv) · [Mismatched sites and sorting failure](decode-spatial.csv) · [Vacuum](decode-vacuum.csv) · [Singular-value checks](decode-random.csv), seed 340231.

## 34X · Can wandering shares explain the choice?

29 December 2026 UTC · [Source 1507fa0](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1507fa0df24145c22eba0fd28ecda77de0ea43cb) · [Frozen comparison 695f1f1](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/695f1f1eddb7471addfcf6fe28da917d253e9486) · [Closest result and search log](diffusion-protocol.md) · [Finding, derivation and test](diffusion.md) · [Data](diffusion-data.csv) · [Solver](diffusion.py) · [Plot](diffusion_plot.py)

[Proof](diffusion-proof.md) uses Nagaoka Eq. 7.31 and the prior Wright–Fisher proposal of Li Eq. 12. All groupings at a common rate force neutral diffusion under the stated continuous Markov hypotheses. It selects a vertex with the initial shares, but using its instantaneous shares for a physical wave forces immediate complete dephasing if mixtures agree. Fixed phases give an 8.326 point contrast for equal density matrices. The [test](diffusion-test.csv) uses 3,087 independent attempts per mixture, .003 total bias and .01 directional risk. This excludes a readout model under stated assumptions. The apparatus may have hidden variables. Next allow jumps.

Run diffusion.py and diffusion_plot.py as in [Replay](#replay). [Refinement](diffusion-grid.csv) compares backward eigenfunctions with a finite transfer chain to within $10^{-5}$ on the primary contrast. [Three shares](diffusion-vertices.csv) · [Visibility curves](diffusion-curve.csv). Deterministic.

## 34Y · Does an abrupt choice escape the interference obstruction?

29 December 2026 UTC · [Source fc9c6ea](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/fc9c6eab7f7adbb74700dca4165423e177b31477) · [Frozen comparison be74714](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/be747142ebbb3a1b541da8d4f96d5e482f949133) · [Closest result and search log](jumps-protocol.md) · [Finding, derivation and test](jumps.md) · [Data](jumps-data.csv) · [Solver](jumps.py) · [Plot](jumps_plot.py)

[Proof](jumps-proof.md) uses a nonnegative squared distance between two normalized amplitude directions. With aligned phases the full grouping and mixture promises allow only the initial shares or one complete selection. A Markov clock then makes the waiting time exponential. Random signs after a population update hide intermediate changes from the mean wave, in line with the known nonuniqueness of measurement histories (Piñol et al. §4.1). It remains to test whether such changes could be the state inferred from an actual record.

Run jumps.py and jumps_plot.py as in [Replay](#replay). [Direct and geometric computations](jumps-curve.csv) agree to $10^{-11}$. [Finite-grid search](jumps-search.csv) and [witnesses](jumps-witness.csv) test sensitivity. No seed. The [trial design](jumps-test.csv) assumes matched devices and phase preservation, 4,077 independent trials per arrangement, 7.32 point contrast, .003 bias and .01 directional risk.

## 34Z · What can the meter actually tell us?

29 December 2026 UTC · [Source 9717068](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/97170689f66b1f17a2121fb92a6b8728d9053ed4) · [Frozen comparison 7998fba](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/7998fba6e4b449ab1b4aa7d794a62b27f09daffa) · [Closest result and search log](meter-protocol.md) · [Finding, derivation and test](meter.md) · [Data](meter-data.csv) · [Solver](meter.py) · [Plot](meter_plot.py)

[Proof](meter-proof.md) uses the known Bayesian recursion (Bauer, Benoist and Bernard §3) and Nagaoka's covariance characterization. Three prior settings identify exact revelation or no information on two paths. For many labels use each against a mixture of the rest. If shares are actual forecasts, regrouping their covariances alone now suffices. The [two-draw control](meter-history.csv) fails and a meter naming two candidates [passes pair tests](meter-many.csv). This assumes an existing record and a fixed likelihood law. Next test the physical cost of retaining a wave when a light pointer stays silent.

Run meter.py and meter_plot.py as in [Replay](#replay). [Reports](meter-log.csv) · [Ratios](meter-curve.csv) · [Cross-checks](meter-random.csv) to $10^{-11}$, seed 340261 · [Finite search](meter-search.csv). [Test](meter-test.csv) uses 15,446 launches per prior, normalized difference 4/17, .01 bias and .01 directional risk.
