# A single-period clock comparison

[Explanation](oneclock.md) · [Prior work and commitments](oneclock-protocol.md) · [Derivation](oneclock-proof.md)

## A proposed instrument

Prepare a known budget $E=b\omega$ at the apparatus entrance. The model can use a resonant quantum source with independently characterized preparation contamination. Isolate the named absorber after capture. Prepare a balanced two-state reference, implement a relative controlled phase $2\pi H_M/E$ and read in the plus and minus basis. Count minus as a response. Use all launched events including transmitted energy and support-only capture. Code missing readouts as no response and include them in the absolute error budget. This is a coherent laboratory analogue if the local Hamiltonian can be accessed in this way. No claim is made that a macroscopic thermal detector offers such a control.

Independently calibrate the zero and nonzero levels, including intermediate energies, with a second energy standard. Verify visibility with the absorber decoupled, compare blocked and reference injections, vary the lamp separately, verify timing and exclude uncontrolled work and leakage. Arbitrary phase errors at untested energies would defeat the conclusion. One needs a bound on the **operator action over the populated range**, not just agreement at its two ends. Verify mode bandwidth and repetitions spaced beyond recovery. Count errors from non-single inputs, unobserved paths, gate failures and missed events against the combined calibration budget.

Null deposits occur at zero or the full budget in any proportions. Under the specified alternative, at least .2 of the launches have a fraction from .25 through .75. Let visibility $V\in[.98,1]$ and total phase deviation have magnitude at most .04 radians. For phase $\phi$ the probability is $(1-V)/2+V\sin^2(\phi/2)$. With residual absolute probability error .003, the null response is at most $.01+\sin^2(.02)+.003=.013400$ rounded up. The alternative gives at least $.98(.2)\sin^2(\pi/4-.02)-.003=.091081$ rounded down.

A [binomial calculation](oneclock-test.csv) gives **156 independent launches**. At least seven responses reject the endpoint model. At most six reject the specified alternative in this comparison. The worst false-alarm and miss probabilities are .005352 and .009770 rounded up, using the unrounded limits. Independent probabilities within the envelopes are bounded by the same binomial tails via coupling. A null constrains only the declared interior mass and calibration. In particular it leaves small fractions near the endpoints unresolved. The phase controls and all other settings in the plots are numerical comparisons only.

For the simple resonant loss model the nominal phase at a given energy is dimensionless. A fractional bandwidth of .001 costs at most .00629 radians in a full turn before other errors. The .04 allowance requires a physical accounting of those other errors. Adding phase to the exterior light alone cannot substitute for the local interaction. A conventional classical probe with a randomly set relative phase and Poisson sampling of intensity could reproduce the mean fringe. The test presumes the local energy-to-phase relation.

## Replay

Use [the replay environment](README.md#replay), Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. No random draws.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/oneclock.py
python3 -B OpticalStates/oneclock_plot.py
~~~

* [Joint propagation](oneclock.py) uses a coherent vector with orthogonal absorber and support labels, a controlled phase and a partial trace. [Gate tests](oneclock-gates.csv) include a phase with no coupling to the local energy, aliasing after two cycles and a budget violation. The latter uses abstract labels outside the passive model. A first run used real storage for complex amplitudes and stopped before producing data. Explicit complex storage fixes the error.
* [Search](oneclock-search.csv) varies the number of delay and readout points separately. Worst-case extrema are computed on continuous deposit intervals, including possible internal minima of the cosine. For $\delta=.25$ the gap error stays near .000603 when increasing delay resolution from 33 to 129 at 49 phase points. Raising phase resolution to 353 gives .000325, then 513 by 1,025 gives $2.31\,10^{-7}$ or less. Direct matrix optimization along the centered setting agrees with the analytic optimum within $10^{-9}$ in probability, including the held-out .4. Zero grid labels denote this continuous refinement.
* [Curve data](oneclock-data.csv) drive the [plot](oneclock_plot.py). [Ideal bounds](oneclock-cost.csv) give 31 necessary and 44 sufficient launches for the declared contrast at directional error .01. The larger calibrated count above does not assert noisy optimality. Grid points are settings, never empirical trials.
