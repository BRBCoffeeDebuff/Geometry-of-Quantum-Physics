# Matter and motion

[Research index](../README.md) · [Plan](../RESEARCH_PLAN.md) · [Prior work on joint systems](../Composition/README.md)

**[What makes a free particle spread?](free.md)** A wave can match every measured width and every interference experiment built from one kick size with integrated path readout, yet move according to a different energy law. Adding a known phase makes the discrepancy visible.

![Three simulated waves, their refocusing and the wings missed in a narrow field of view](free.png)

## Research record

**25A · Free flight, 28 December 2026.** [Source a0793c6, prior results and frozen comparison](free-protocol.md) · [Follow-up from 5a750b4](focus-protocol.md) · [Derivations, limitations and experimental budget](free.md)

* **Prior and conditional results.** Rigolin Eq. 44 on Galilean covariance, Al-Hashimi and Wiese Eqs. 2.4–2.7 on general packet spreading, Almira Corollary 1 on two differences. With multiplicity one, unitary translations and full projective Galilean symmetry the quadratic kinetic term follows. The mass calibration, action scale and intensity rule remain inputs.
* **Counterexample and remedy.** A strictly convex alternative of equal rest curvature matches the unchirped grid observations. A calibrated phase plate tests a fixed candidate. Two auxiliary input shapes and three base images measure the residual of the best affine velocity. For Gaussian spectral density that residual bounds the error of every later event for that density.
* **Independent checks.** [Free code](free.py) · [Moments](packets.csv) · [Profiles](profiles.csv) · [Recoil](kicks.csv) · [Trace distances](prediction.csv) · [Refinement and coarse failures](free-refinement.csv) · [Focus code](focus.py) · [Cropped wings](focus.csv) · [Images](focused-images.csv) · [Plot code](plot.py).
* **Operational comparison.** A 0.3586% change in the velocity contrast survives in the convex example. Missing wings can spoil the alternative one-image test. [Systematic and sampling limits](free.md#an-instrument-and-a-rejection-rule). Ordinary waves and single-particle quantum theory agree at the same generator. No measurements made.

**25B · Motion in a trap, 28 December 2026.** [Reader's guide and proofs](orbit.md) · [Prior work and protocol from 57e7caa](orbit-protocol.md)

* **Conditional proof.** A displaced Gaussian following the exact rotation as a ray forces every adjacent generator spacing on the scalar line, given autonomous unitary dynamics. Janszky et al. on the circle span and Mayer and Knill Theorem 1 on input sets are close precedents. With noisy measurements, a sharp error conversion on a Poisson circle and randomized observation times imply common spectral intervals. [Illustration](orbit.png).
* **Failures.** Sixteen equally spaced readings can miss a level shift that causes 39.48% failures under the randomized schedule. Pure loss invalidates the unitary bound. Scalar offsets drop out. The action scale, individual transition and detector record are still separate.
* **Checks.** [Code](orbit.py) · [Sharpness](orbit-sharp.csv) · [Haar checks](orbit-random.csv) · [Angular refinement](orbit-grid.csv) · [Loss](orbit-loss.csv) · [Time comparison](orbit-time.csv) · [Numerical checks](orbit-accuracy.csv) · [Motion](orbit-path.csv) · [Conditional confidence calculation](orbit-bands.csv) · [Plot](orbit_plot.py). Seed 250002 for 216 Haar matrices. Tolerance $10^{-9}$ for final absolute probability checks and $10^{-4}$ relative for sharpness. One 95% upper limit on a hypothetical binary failure rate supplies all spectral guarantees. No physical data.

**25C · A hill and a gap, 28 December 2026.** [Explanation, proof and test](barrier.md) · [Literature and frozen design from 365fd87](barrier-protocol.md)

* **Prior work and conditional advance.** Mierczyński Prop. 1.1 gives the basic growth inequality. Visser Eq. 46 bounds transmission from below. Boonserm and Visser Eqs. 75–77 give the transfer geometry. Keeping the first term in a positive ordered integral gives a quantitative penalty for an unmatched profile. It bounds the difference in resonant phase slopes of mirrored slabs with the same source and detector positions. Priority open.
* **Failure.** The same forbidden thickness gives 7.07% or 100% transmission as a gap opens. Two gaps give the same carrier amplitude and differ in phase slope by 8.68 scaled time units. A finite packet can miss the narrow resonance. This is ordinary coherent wave physics. No physical timing or counting data.
* **Checks.** [Code](barrier.py) · [Single barriers](slabs.csv) · [Gap scan](resonance.csv) · [Delay and density checks](phase-delay.csv) · [Refinement](barrier-checks.csv) · [Bandwidth](bandwidth.csv) · [Figure](barrier.png) · [Plot code](barrier_plot.py). Seed 250003, 256 random stacks. Targets $10^{-8}$ amplitude, $10^{-9}$ bound checks and $10^{-6}$ delay. [Instrument, bias budget and one primary rejection rule](barrier.md#calculations-and-prospective-test).

## Reproduction

Use a disposable copy. Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. Free flight uses no random numbers. Seeds for the oscillator and barrier checks are above. Keep assertions enabled. The absolute target on final moments and coherence is $10^{-8}$. Last digits and plot rendering can vary by library.

~~~sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r PhaseRouting/requirements.txt
export OPENBLAS_NUM_THREADS=1
python3 -B Matter/free.py
python3 -B Matter/focus.py
python3 -B Matter/plot.py
python3 -B Matter/orbit.py
python3 -B Matter/orbit_plot.py
python3 -B Matter/barrier.py
python3 -B Matter/barrier_plot.py
git diff --stat -- Matter
~~~

**Next step.** Screen the origin of spinor rotations, interferometric signs and exchange. Separate the choice of representation in the state space from what a pair of identical particles must do. Keep the photon dip and fermion exclusion as checks.
