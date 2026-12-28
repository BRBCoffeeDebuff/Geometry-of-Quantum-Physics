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

## Reproduction

Use a disposable copy. Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. No random numbers. Keep assertions enabled. The absolute target on final moments and coherence is $10^{-8}$. Last digits and plot rendering can vary by library.

~~~sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r PhaseRouting/requirements.txt
export OPENBLAS_NUM_THREADS=1
python3 -B Matter/free.py
python3 -B Matter/focus.py
python3 -B Matter/plot.py
git diff --stat -- Matter
~~~

**Next step.** Screen how much of the bound oscillator spectrum follows from rotation of the measured phase plane. Check which extra assumptions fix spacing, the half-step and actual counts. Keep the tunneling and exchange tests in the plan.
