# 37E · Can one local noise comparison certify every energy reading?

29 December 2026 UTC · [Source c925aa7](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c925aa7d9241aa5c728875f5c56768f32f5521fb) · [Measurements from optical states](mixing.md) · [Earlier filter test](../OutcomeGeometry/meter.md)

## Small claim

Take as given the reconstructed optical instrument rules for a finite set of modes and a real meter with all branches retained. Do **not** assume sharp values, phase blindness of the meter or number-diagonality. Prepare a coherent pulse with independent uniform phases and positive mean occupations. Vary its harmonic filling depth $u$ by attenuating each amplitude by $e^{-\omega u}$. Does the mean, its local slope and a single noise comparison at one setting determine the entire measurement, including on other inputs? Test necessity of independent phases, known occupation calibration, shared scale and full support. Distinguish a meter law from actual energy conservation and a dynamical record.

## Prior results

* [35P](../OutcomeGeometry/meter-protocol.md) already uses the smoothing curve, speed inequality and its equality case, citing [Nicholson et al., Eq. 9 and saturation](https://arxiv.org/pdf/2001.05418#page=4). [35S](../OutcomeGeometry/order-proof.md) obtains whole steps by ordered responses and recursive splitting. The local score identity is standard estimation theory. [Optimal quantum thermometry with coarse-grained measurements, 2011.10513, Eqs. 3 and 17](https://arxiv.org/pdf/2011.10513#page=4) compares full energy variance with information after binning. Here the tested family has independent Poisson occupations, the score is fixed by the supplied filter and the unknown is a whole detector measure.
* [Pietrzycki and Stochel, 2103.09964, Theorem 1.1](https://arxiv.org/pdf/2103.09964#page=2) review the characterization of compactly supported sharp measures by equality of their first two operator moments. [Busch, Lahti and Werner, 1312.4393](https://arxiv.org/abs/1312.4393) address the limits of rms measurement error, including noncommuting observables. [Buscemi, D'Ariano and Perinotti, quant-ph/0310041, Eqs. 14–15](https://arxiv.org/pdf/quant-ph/0310041#page=3) already separate repeatability and sharpness in infinite dimension. Give an elementary control preserving the mean.
* [Tomography of continuous-output detectors, 1502.07649, Eq. 2](https://arxiv.org/pdf/1502.07649#page=3) uses a diagonal detector and ordinary coherent probes. Our question uses a phase-averaged **input**, sharpness only at equality and a single local change of intensity rather than full inversion. These are differences in assumptions and scope. The mathematics of positivity, Fisher efficiency, operator moments and optical tomography is prior. Preprint locations and the local citation trail were checked. Some other results are abstract-only. No priority claim.

## Before computing

1. Try to break the claim with a repeatable mean-preserving meter, a classical continuous payout, hidden loss and two degenerate modes with correlated phases. Compare a single frequency and two or more frequencies in inverse time units. Derive the error as a weighted mean-square discrepancy if possible. Include a finite-level error bound on arbitrary superpositions or explain the obstruction.
2. In action units one, primary angular frequency 1 and mean occupation 2, compare the sharp rule with rounding odd occupations at random to the two neighboring even levels. Both give the same mean for every input. The predeclared physical record is whether the reported energy is within .2 of an odd integer, using a separately calibrated scale. Use the midpoint with .005 absolute adverse bias per probability and directional error .01. Count all launches. Include no signal, imperfect resolution, .8 transmission and mean-corrected losses. Report which physical rule could be rejected.
3. Held-out two-color case $\omega=(1,2)$, $\lambda=(.7,.4)$ and a degenerate equal-frequency pair. Use independent phase averaging and a common-only phase control. Check moments, slopes and residuals by independent Poisson enumeration and formulas with truncation and depth-step refinement separately. Targets $10^{-9}$ exact arithmetic checks after truncation and $10^{-5}$ slope agreement after refinement. Quantify what inference costs in the tail and how one finite step can fail. Do not equate grid points to trials.

## Search ledger

~~~text
n9102  POVM first two moments intrinsic noise operator sharp spectral measure unbounded variance state dependent faithful state zero variance moment Kadison equality dilation number observable
n9103  phase insensitive photon counting coherent state detector tomography variance Poisson quantum noise limit uniqueness of photon number POVM unbiased measurement saturation single coherent probe
n9104  optical quantum measurement universal energy quantization detector calibrated mean coherent states noise minimum photon number detector shot noise moment operator energy measurement POVM first moment variance
n9105  repeatable measurement unsharp repeatability POVM non-discrete infinite-dimensional quantum observable repeatable nonprojective instrument degenerate outcomes efficiency
n9106  quantum measurement calibration error bound distance to projection valued spectral measure number operator Wasserstein approximate measurement root mean squared error noncommuting observables coherent light
n9107  coherent state process tomography unbounded operators Berezin symbol expectation of number operator coherent vectors determines quadratic form moment operator
n9108  site:arxiv.org POVM characterization spectral moment measures variance intrinsic noise sharp operator monotone moments equality two moments operators Kiukas unbounded operators
n9109  site:arxiv.org projection valued measure first two moments self adjoint operator variance Naimark dilation sharp observable unbounded noise operator theorem Pietrzycki Stochel
n9110  site:arxiv.org repeatability POVM non orthogonal measurements infinite dimension repeatable coarse graining Ozawa unbiased repeatable measurements
n9111  site:arxiv.org photon-number detector tomography coherent states moment variance dark counts POVM noise Poisson calibration characterization model independent photon counting number resolution
n9112  site:arxiv.org coherent probe measurement equality noise photon number measurement operator first moment sharp photon number resolving tomography shot noise Fisher information efficiency
n9113  site:arxiv.org unbounded Berezin quantization coherent states determine operator expectation diagonal coherent vectors unbounded symbols
n9114  site:arxiv.org phase randomized coherent states Poisson photon number statistics quantum Fisher information attenuation efficiency equality optimal measurement photon number resolving sufficient statistic loss
n9115  site:arxiv.org Cramer Rao bound equality at single point efficient estimator discrete Poisson complete sufficient statistic derivative scoring linear in sample measurement estimation quantum efficient
n9116  site:arxiv.org optimal loss estimation bosonic simultaneous attenuation optical modes phase randomized coherent probe quantum Fisher information information photon counting optimal monochromatic spectroscopy
n9117  site:arxiv.org variance saturation phase randomized coherent input response slope photon statistics calibrated detector noise Poisson photon transfer curve gain estimation detector tomography derivative error power
n9118  site:arxiv.org noise resolution photon number resolving photodetector phase randomized coherent states data inversion POVM bolometer input Fock mixtures
n9119  site:arxiv.org full rank probe zero noise measurement error projection valued observable Ozawa faithfulness unbiased POVM variance single state moment noise unbounded outcome
n9120  site:arxiv.org calibration error measurement uncertainty eigenstates Wasserstein distance POVM approximate photon number measurement rms operator Busch Lahti Werner
n9121  site:arxiv.org temperature thermometry optimal measurement thermal equilibrium single state full rank saturation Fisher information energy eigenbasis degeneracy observable thermometer classical postprocessing energy variance SLD
n9122  site:arxiv.org quantum Cramer Rao bound equality conditions full rank spectral projections SLD Barndorff Nielsen Gill efficient estimator single parameter attainability full rank
n9123  site:arxiv.org estimation temperature thermal equilibrium optimal measurements finite resolution quantum thermometry coarse graining energy eigenstates spectral measurement temperature Cramer Rao saturation
n9124  site:arxiv.org exact optimality quantum thermometry optimal observable energy basis equality Cauchy Schwarz temperature Fisher information energy thermodynamic uncertainty efficient estimator single parameter
~~~
