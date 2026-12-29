# 38M · Drop the calibration and retain the vacuum histogram

29 December 2026 UTC · [Input 71241b6](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/71241b6c310655febe1ba2074c3779cd71801b92) · [38L](payment-proof.md)

## Small claim

Take a single specified output mode and an initially empty input. Fix only the signal fraction. Require that the **unconditional** outgoing quadrature distribution on this preparation be vacuum, or close in total variation. Drop the rest of the calibration and do not require a nondemolition instrument on all states. Can the signal always accompany exactly one excitation? Bound its best possible one-excitation fraction, the mean occupation needed for near attainment and a directly measurable histogram discrepancy. Keep operational costs separate from energy stored in that mode.

## Prior results

* [Ozols, Roetteler and Roland, ITCS 2012](https://doi.org/10.1145/2090236.2090261), [§3, Lemma 1 and Appendix A](https://arxiv.org/pdf/1103.2774#page=5), optimize capped amplitudes under an overlap constraint. [Fauß and Zoubir, IEEE TSP 2016](https://doi.org/10.1109/TSP.2016.2600505), [Thms. 2–4](https://arxiv.org/pdf/1510.04524#page=3), treat least favorable distributions in density bands. [Block and Polyanskiy, preprint, Example 4 and Lemma 32](https://arxiv.org/pdf/2302.04658#page=29) show the total-variation obstruction from excess mass over a likelihood cap. Credit the clipping, fidelity and excess-mass methods to prior work.
* [Gendra et al., PRA 2013](https://doi.org/10.1103/PhysRevA.88.012128), [Eq. 34 and discussion of the coincidence set](https://arxiv.org/pdf/1306.4861#page=6), study constrained amplitudes in quantum estimation with abstention. [Elouard and Jordan, PRL 2018, Eq. 3](https://arxiv.org/pdf/1801.03979#page=2) smooth a two-outcome filter to limit energy. [38L sources](payment-protocol.md) give the gradient and fidelity bounds. Distinct question here is the effect of the *other*, blank output at a continuous contact with the cap, including how the least occupation grows with required accuracy.
* [Appel et al., PRA 2007](https://doi.org/10.1103/PhysRevA.75.035802), [Eqs. 13–14 and surrounding discussion](https://arxiv.org/pdf/quant-ph/0610116#page=2), connect vacuum-normalized homodyne noise and equivalent optical loss. Use a separately calibrated loss channel and test a tail on all attempts. The assumed efficiency model is not implied by a variance check alone.
* Searched earlier and later work on rejection, heralding, bounded-amplitude filters, kinetic cost, quantum metrology and homodyne statistics. Public indexed literature and open manuscripts through the date above. No priority claim. Seek a precise specialization or a failure of the proposed physical premise.

## Frozen comparisons

1. Primary rate $p=1-1/\sqrt2$. Hold out .1, .5, .8 and endpoint limits. Compare unconstrained wave replacement, the 38L fixed law, the best free law and a smoothed approximation at the **same** rate. Test the extreme case of an exact vacuum histogram, then positive total-variation slack. Test whether exact attainment implies finite energy. Seek matching upper and lower growth near optimum for the zero-slack case. Preserve failures. Try phase variation and inaccessible extra modes.
2. Compare Gaussian tail formulas with independent quadrature and an optimization on a histogram. Verify normalization, total-variation slack, stationarity bounds, and an explicit finite-cost sequence. Vary smoothing width, integration, tail and histogram resolution independently. Target $10^{-9}$ absolute on resolved analytic identities. Treat any asymptotic slope fit as diagnostic.
3. Primary observation is the **unconditional** frequency of a symmetric homodyne tail with net efficiency .8 on the outgoing mode. Choose the threshold where the subdensity forced by exact single-excitation signals crosses the vacuum density. Compare a calibrated rate at least $p$ of perfect single-excitation signals against an undisturbed unconditional histogram. Ignore no launches. Use a midpoint test if the separation exceeds .004, .002 adverse error per hypothesis and risk .01. Include losses and failed releases. Treat other settings as diagnostics. A histogram test by itself is not a certification of purity or a test of quantum theory against a geometric alternative.

## Search ledger

~~~text
n9674  optimal probabilistic pure state preparation postselection amplitude filter clipping fidelity success probability min max deterministic approximate quantum rejection sampling water filling
n9675  upper bound maximum Hellinger affinity density bounded from above dominating distribution clipping optimal truncated likelihood ratio robust estimation classical normalized density
n9676  quantum state transformation probabilistic fidelity optimal quantum rejection sampling Ozols Roland Roetteler resampling capped water filling
n9677  measurement induced Fock state preparation one photon heralding by QND quadrature nonlinear Gaussian vacuum filter one excitation bounded approximate noiseless amplifier optimal filters finite energy
n9678  smooth binary measurement discriminating one photon success probability optimal quadrature-preserving Kraus multiplication filters maximum conditional single photon fidelity
n9679  site:arxiv.org optimal postselection approximate rejection sampling target distribution total variation excess mass truncation smooth max relative entropy hockey-stick divergence
n9680  site:arxiv.org quantum rejection sampling state conversion heralding photon optimal rate clipping target amplitudes acceptance probability filter subsequent work
n9681  site:arxiv.org homodyne quadrature one photon vacuum distribution loss detection single-photon state efficiency dark noise verification
n9682  site:arxiv.org fidelity constrained filtering abstention quantum optimal fidelity obstacle variational action amplitude cap finite resources phase estimation
n9683  kinetic energy cost smooth optimal filter regularized probability clipping square root derivative logarithmic divergence hard edge finite success fidelity bound
n9684  quantum probabilistic transforms optimal fidelity state estimation abstention obstacle problem Euler Lagrange contact set logarithmic boundary cost clipping amplitude
n9685  Hellinger projection density band clipped likelihood ratios robust testing f divergence uncertainty band Lagrange multiplier clipping
n9686  optimal measurement energy cost Elouard Jordan sharp boundary transition Kraus measurement wavefunction gradient finite energy
~~~
