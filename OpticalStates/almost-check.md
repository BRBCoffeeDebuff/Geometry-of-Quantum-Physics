# 41C · A difficult calibration and an independent stress test

[Reader](almost.md) · [Frozen comparison](almost-protocol.md) · [Proof](almost-proof.md)

## Conditions on the instrument

For each launch prepare three initially filled free chiral ladders in the open-line representation. Apply one smooth pointwise special-unitary mixer with $1-p\le10^{-6}$ and $S-p\le10^{-6}$. These are properties of the prepared state. No favorable outcome is selected. Measure the number of neutral quanta as in [41B](wavecount-check.md) with any **fixed** linear transfer into initially empty modes. Include zero, one, many and invalid records, scoring only a valid single as one. Verify the number resolution with independent sources. Saturation, added photons and conditional feedback can all violate the assumed effect. Varying the filter to maximize a data-dependent rate invalidates the single-test risk.

Under the model the one-count rate is below .70. An independently calibrated single-boson signal transmitted to the same counter with probability at least .95 and no extra excitations gives at least .95. These are different preparations in ordinary quantum mechanics. A conditionally Poisson detector fed classical intensity has single probability at most $1/e$, assuming no dead time or merged counts. A different direct coupling to charge need not respect any of these density-wave limits.

**One decision.** With a separate absolute bias allowance of .01 on each model's single rate, use [175 independent launches](almost-test.csv). A total of 145 or more singles rejects the .70 ceiling and fewer reject the .95 guarantee. The midpoint is .825. Either Hoeffding bound is $\exp[-2(175)(.115)^2]<.01$. This conditional separation does not establish whether the source or the receiver caused a failure. Other diagnostics carry no statistical decisions.

**The calibration could dominate.** The relevant quantities are the reference probability and the unconditional mean $\mathbb E(N-1)_+$, where $N$ counts fermions promoted above the initial edge across **all** channels. Calibrate on separate copies by particle and vacancy spectroscopy, including missing bands, or by bounding the complete complex drive and initial occupations independently. Check temperature, interactions, reset, mode mixing, gain, missed and false counts and acquisition time. Control the full determinant phase, not only its winding. No such calibration is supplied.

Even an ideal Bernoulli reference check with zero failures needs $\lceil\log(.01)/\log(1-10^{-6})\rceil=4,605,168$ independent trials to put the one-sided 99% upper endpoint at $10^{-6}$. An upper bound on the probability of multiple promotions alone does not give the same upper bound on their **mean excess**. Rare large events require a tail bound, a justified model for the full distribution or independent energy and bandwidth constraints. Calibration failure probabilities add to decision risk. The comparison is most useful as a mathematical exclusion at present.

## Replay and retained failures

~~~sh
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg
python3 -B OpticalStates/almost.py
python3 -B OpticalStates/almost_plot.py
python3 -B OpticalStates/verify_counts.py
~~~

Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8. NumPy generator seed 12941. The combined replay reproduced 54 tables and eight figures for 40V through 41C byte for byte in a disposable directory. [Analytic bounds](almost-data.csv) and [curve](almost-curve.csv) use no samples. The [solver](almost.py) uses both an angular propagation of occupied modes and a Fourier crossing matrix.

* [216 polynomial loops](almost-loops.csv) mix dimensions two to four, a near-complete first promotion and a perturbation of frequency one, two or four. Direct determinant probabilities and the crossing singular values agree on their common checks within $10^{-8}$. In one three-channel test [disk quadrature](almost-disk.csv) with a single radial node misses the norm by .056. Six nodes suffice to machine precision. The anti-diagonal average includes zero entries outside the retained polynomial degrees.
* **A fixed clock fails.** In dimension two, perturbation frequency one, strength .001, zero-based trial two, the first chosen clock gives squared overlap .99991409. The lower guarantee for **some** clock is .99992222. Estimating a shift of modulus .0021554 from the dominant orbital and recomputing the determinant gives .99992338. We retained both columns. The method tries the original and a local maximum of normalized kernel overlap. These trial directions can be worse than the optimal one. In all sampled cases at least one of them achieved the analytic guarantee within tolerance.
* **Changing width and resolution.** For an exact [moving clock](almost-clock.csv) at real disk coordinate $b=.975$, the original template has overlap squared $(1-b^2)^2=.002438$ despite perfect preparation. The matched template gives one. A $d$ by $d$ block retains $(1-b^{2d})^2$ of the crossing trace. At depth 12 and 64 samples even that partial trace is wrong by .115 from aliasing. Depth 384 and 8192 samples recover the full trace to $10^{-8}$.
* **Variable determinant.** Take the two [unequal clocks](almost-broken.csv) at zero and $b$ from 41A. At a common real coordinate $x$ the best possible squared overlap is $(1-x^2)^2(1-b^2)/(1-bx)^2$ since the channel directions can be matched independently. For complex $x$ use absolute values, with the optimum on the positive ray by the triangle inequality. Differentiation gives $x=b/(1+\sqrt{1-b^2})$, the hyperbolic midpoint. Even at $S=p=1$ this best squared overlap tends to zero as $b\to1$. The issue is a varying determinant, although the net winding is zero. This disproves common-clock stability without the determinant constraint. It does not by itself prove a violation of the count ceiling for those drives.
