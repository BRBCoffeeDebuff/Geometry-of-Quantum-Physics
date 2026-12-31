# When two detectors share a signal

Research notes 13–17 · 27 December 2026 · [Project index](../../README.md) · [Research plan](../../RESEARCH_PLAN.md) · [Note 12](../README.md)

[Illustrated introduction](pictures.md) · [Joint data](joint.csv.gz) · [Summary table](summary.csv) · [Reproduction](#reproduction)

These results are mathematical or simulated. No detector data have been collected.

**Two deposits reveal a finite-time obstruction.** Under the stated binary model at least p(1−p)/T of all uniform inputs give neither meter more than 75% of the initial action, even without knowing the winner. Both meters can also be low because the center kept the wave. At 70/30 and T = 32 a separate interval calculation certifies that **47.0336% to 47.2504%** of inputs give each port between 20% and 75% (outer rounding). At T = 8 all inputs do. At T = 1 none of the sampled inputs does. The 20% cutoff is our explicit reporting choice.

![The measured shares, including the center](tie.png)

## Working record and decisions

Start a future run here. Inspect local status, [the baseline revision](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/tree/8caa1f03749b374b620ab6678238eb12812c4a89), [pre-computation plan](initial-plan.md), [primary-source map](literature.md) and [search terms](queries.md) before extending a claim. [Earlier control 00](qubit-control.md) remains a separate known qubit benchmark. [Reader figures](pictures.md) include the calibration and assumption ledger. The following entries and linked notes together are the cumulative record.

### 13 · Observable cap and genuine sharing — proved under stated assumptions

[Proof and failure cases](deposits.md) · [Interval results](certified.csv) · [Validation](checks.csv) · [Profiles](profiles.csv) · [Crossings](crossings.csv)

Note 12 §5 plus Takahashi (6–8) suffice for the comparison. Removed the need to identify the hidden winner. Retained equal links, fixed offsets, calibrated scale, no loss and the ensemble. Both numerical statistics agree on the nominal grids. At T = 2048, 61/6400 pass. There is no general equivalence. Short sweeps can leave almost everything at the center. The stronger joint bound uses a fixed tie reference and an error-controlled computation. Numerical grid, exact interval cover and confidence calculations are separate. See [experimental A](experiments.md) for the 400-launch rejection rule and assumptions.

### 14 · Duration and resolution — conditional asymptotic proof and numerical cross-check

[Derivation](edge.md) · [Reduced profiles at test values](doublet.csv) · [Bracketing widths](width.csv)

Yatsenko et al. (51) anticipate the two-level scaling. For the full quadratic star the probability decays as T to power −4/5. Changing the link to a linear taper gives −2/3. The inverse-duration floor is valid but does not describe the actual asymptotic width. A single central crossing pair fails to count all capped inputs at 32. The integral in the theorem allows extra components. The limiting root estimates do not certify uniqueness. [Note 17](boundary.md) subsequently enclosed the complete limiting set, including the unbounded tail.

### 15 · Dynamics, ties, waiting and topology — proof audit and counterexamples

[Full audit](audit.md) · [Return controls](controls.csv) · [Offset scan](phase.csv) · [Winding checks](zeros.csv) · [Baseline full dynamics](../canonical.csv)

The canonical signs and fixed-input rates in Note 12 survive. A tie has a bright sum and silent differences. A winner boundary has no compulsory physical singularity. The measurable cancellation of the reset phasor is a different effect (O’Holleran et al., p. 3041). Even adaptive duration in this family requires infinite mean time for a guaranteed >75% deposit. Phase invariance permits other ensembles and orderings. Omitting the reset preserves all forward deposits. Continuous rescaling rules out a universal nonzero action unit here. No irreversible readout is derived.

### 16 · Measurement proposals — conditional forecasts, no fundamental discrimination

[Protocols, noise budgets and decisions](experiments.md) · [Clock CDFs](delay.csv) · [Counter records](clicks.csv) · [Sample sizes](design.log)

An angle scan tests coherence. The latency test additionally needs a separately calibrated physical clock. Do not reduce the number of residual modes in response to a remote choice: in the clock extension that can signal through delay and misses. Kadri’s selector is prior work. The ordinary counter comparator uses Sekatski et al. (1–2). The classical proposal predicts no click law, so count differences remain unidentified. No signal beyond standard physics was established. With a common calibrated linear generator the geometric model is more elaborate for outcome rates but its bright/dark picture explains control sensitivity.

### 17 · All limiting crossings — computer-assisted proof

[Proof and explanation](boundary.md) · [Prior work and test plan](followup-plan.md) · [Root enclosures](root-bounds.csv) · [Cell cover](root-cells.csv) · [Checks](root-checks.csv)

Both tapers have exactly one positive threshold in the limiting equation. At 70/30 the original pulse has a leading probability coefficient between 4.2849 and 4.2866 multiplying T to power −4/5. This resolves the unknown contribution of separate limiting islands. It gives no finite-time remainder estimate. Use [boundary.py](boundary.py) and [boundary_checks.py](boundary_checks.py) as described in the note. The full run also executes both checks. The first useful next check for a finite-duration design is to bound the full pulse directly over measured parameter tolerances. The remaining physical questions require a clock or a microscopic readout.

**Smallest next physical step.** Start with known shares at the tie and T = 32. Calibrate the three intensities, repeat at offsets (0,0) and (0,π), then restore the original links on the inverse. This is a test of the reset and meters. Next randomize blinded shares for the 400-launch test if calibration supports it. For fundamental progress specify a microscopic action scale that breaks the rescaling symmetry and a readout mapping to single-event records, or provide independent clock calibration. Fitting a threshold after observing a tail cannot settle the question.

## Reproduction

The baseline is [8caa1f0](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/tree/8caa1f03749b374b620ab6678238eb12812c4a89), dated 26 December 2026. The scripts read the original Note 12 tables from the parent directory. [Expected hashes](regression.sha256) pin the reference files. Use a clean checkout for any run that regenerates tracked results.

### Check the saved record

From the repository root, using Python 3.12, NumPy and GNU coreutils, run

~~~bash
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r PhaseRouting/FollowUp/pinned.txt
cd PhaseRouting/FollowUp
python3 verify.py
~~~

The verifier checks the reference files, local documentation links, all 179,200 grid records and the stored certificates and controls. To recompute from this directory on Linux with Bash, g++ and OpenMP, run

~~~bash
bash run.sh
python3 controls/qubit.py
~~~

The runner rewrites tables, logs and figures in this directory, including both Note 17 checks. The standalone qubit control uses seed 73219. Other tests are deterministic. To rerun only the integer proofs, run `python3 certificate.py` and `python3 boundary.py` with normal Python assertions enabled. Never use `python3 -O` for validation.

### Original regression

For the original sweep use a separate worktree because the Note 12 scripts rewrite their input reference tables. Starting at the repository root, with the pinned environment active, run

~~~bash
record="$PWD/PhaseRouting/FollowUp"
git worktree add --detach ../note12-copy 8caa1f03749b374b620ab6678238eb12812c4a89
cd ../note12-copy
export OPENBLAS_NUM_THREADS=1
python3 PhaseRouting/check.py
python3 PhaseRouting/plot.py
sha256sum -c "$record/regression.sha256"
git diff --stat
~~~

[Log](regression.log) · [Hashes](regression.sha256) · [Sweep table](../sweeps.csv) · [Tie table](../ties.csv) · [Original figure](../routing.png). These files and canonical.csv matched the originals byte for byte locally. Other platforms may differ in final digits or rendering. At 16,384 three-port inputs and T = 2048, the means are .59998435, .30002884, .09998681 and the ≥99% rate is .95733643. Across 36 controls the worst torque mismatch was 8.93×10⁻¹³, population discrepancy 3.18×10⁻⁶ and maximum sampled step-refinement change across sweep grids 5.59×10⁻⁶.

### Numerical details

[Exact environment](pinned.txt) includes NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. Tested with Python 3.12.14 and g++ 14.2.0.

* [run.sh](run.sh) compiles [star.cpp](star.cpp) and calls [binary.py](binary.py), [certificate.py](certificate.py), [edge.py](edge.py), [tests.py](tests.py), [figures.py](figures.py) and [verify.py](verify.py). [model.py](model.py) binds the Taylor kernel and provides DOP853 propagation, torque and reset. No baseline solver is imported. The Note 17 checks use [integer enclosures](boundary.py) and an [independent spinor solver](boundary_checks.py).
* Original step ≤.25 versus .125 on selected cells. Here Taylor order 18, step ≤min(.8,T/40), halved independently on 32 inputs per setting, DOP853 rtol 3×10⁻¹² and atol 10⁻¹⁴. Norm tolerance 10⁻⁸ and comparison tolerance 10⁻⁷. Worst half-step difference below 1.3×10⁻¹⁴, worst tie comparison below 7.7×10⁻¹². These checks are numerical diagnostics. Only the integer certificate provides controlled enclosures. The reduced edge equation uses separate tolerances, cutoff checks and a second taper.
* [Joint table](joint.csv.gz) columns p, T, n (grid size), X, q0, q1, q2, unweighted midpoints nested by configuration. Each p,T,n block is one complete quadrature, never pool grids as trials. [Summary](summary.csv) reports unconditional fractions. M75 is the measured cap, hidden75 uses the score winner, both20 means each ≥.20, M75_both20 their measured intersection, M75_center_gt05 the cap with center above .05, wrong_gt75 the off-target >.75 event. Margins are the nearest sampled distances to cutoffs. See [the designs](experiments.md) for experimental uncertainty instead of treating grid size as sample size.

**Clean replay completed.** From a separate directory with only sources, notes, retained reference files and the pinned virtual environment, the suite regenerated all independent CSVs, joint.csv.gz, all three PNGs and design.log byte for byte. [Certificate log](certificate.log) records the underlying vector error bounds before display rounding. The baseline and its detached rerun were clean at close.
