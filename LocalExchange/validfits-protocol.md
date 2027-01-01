# 79G · What survives when a fitted rate must be a valid probability and respect calibration?

1 January 2027 UTC · [Source 4b75a46e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/4b75a46e1d3442ac4bd3762360d90c0c2fb14e5b) · [Plan](../RESEARCH_PLAN.md)

## Claim and nearest prior work

In [79E](hiddenplans.md) the best fit to a hemisphere can exceed certainty. Repeat the problem using all two-mode affine rates between zero and one. Then impose unit total response for opposite settings, or require the ensemble of fitted rates to match the known poles. Check whether a simpler physical interpretation survives. Use all binary instruction sets with the known response, not only caps. Physical analogues use a lossless two-mode splitter. The probability fit is a surrogate for an instruction. Do not assume these fitted probabilities can be read out one by one.

* [Kent and Pitalúa-García, Eq. 2 and §III](https://arxiv.org/pdf/1307.6839#page=2), [PRA 2014](https://doi.org/10.1103/PhysRevA.90.062124), take antipodal colorings and study their correlations at fixed angles in a Bell comparison. That objective differs from a single-sphere mean square fit. [32F](../Receivers/hemisphere-proof.md) and [79F](movetheanswer.md) address action in two receiver pads. [79E, search](hiddenplans-protocol.md) covers convex order, clipped responses and known constructions.
* [D’Ariano, Lo Presti and Perinotti, Thms. 2–3](https://arxiv.org/pdf/quant-ph/0408115#page=3), [J. Phys. A 2005](https://doi.org/10.1088/0305-4470/38/26/010), characterize extreme measurements. Rigidity of an ensemble averaging to a sharp projector is standard. Here it takes only the two pole inequalities. [Oszmaniec et al., supplementary pp. 8 and 13](https://arxiv.org/pdf/1609.06139#page=8), [PRL 2017](https://doi.org/10.1103/PhysRevLett.119.190501), discuss simulating two-outcome measurements by projective measurements. Requiring a fitted affine rate is a different restriction on the approximation problem.
* Screened subsequent work on colorings, operational approximation, contextual models, hemisphere costs and probabilistic fits. No exact solution to this constrained variant found in accessible material. No claim of priority. A cap bound or a sharp-effect extremality argument by itself is familiar.

## Comparisons before tests

Use the same uniform analyzer settings, rates, reference axis, independence and mean square criterion as [79E](hiddenplans.md). Fit each instruction separately when calibration is free. Test the extremal cap reduction using only the admissible range, its dependence on the allowed constant term and the attainable clipped response. Seek exact and finite-error bounds with independently imposed endpoint calibration. Check the ordinary probability and classical intensity comparators and distinguish an assumption about per-draw response from a requirement on averages.

Before simulation, require a direct constrained numerical fit within $10^{-7}$ in objective value of the one-cap result, a signed-angle or direct sphere check under spatial refinement to .001, and separate integration of the predicted optimum within $10^{-8}$. Include noncaps, limiting cuts, trialwise reversal and a deliberately violated range or calibration. Use seed 79007 for at least 100,000 draws at each selected ensemble, .007 tolerance for rates, and test a family approaching calibration. Record any unobservable comparison as such.

## Search log

~~~text
site:arxiv.org qubit nearest effect L2 approximation deterministic binary response function Bloch sphere classical simulation hidden variables hemisphere average squared error
site:arxiv.org coloring sphere hidden variable function dichotomic qubit nearest quantum measurement effect affine probability minimum mean square distance Gleason stability
site:arxiv.org spherical cap best bounded affine fit deterministic response qubit mixture measure contextuality spherical harmonics probability Bloch ball
site:arxiv.org Kochen Specker qubit approximation effect calibration classical threshold minimum error average randomized measurement noncontextual hidden model 2026
site:arxiv.org saturation optimal hidden variables affine distance qubit effects approximation preparation contextuality Marvian hidden measurement responses
site:arxiv.org projective simulation qubit classical deterministic binary spherical thresholds closest valid POVM least squares approximation bounded effects Born measurement outcomes
site:arxiv.org L2 distance indicator function hemisphere best bounded linear function approximation sphere rounding quantum Grothendieck singlet qubit
site:arxiv.org qubit response closest probability positive affine function ontological model Born measure identifiability hidden linearity randomized measurement
site:arxiv.org minimum average distance classical binary threshold qubit sphere random access code nearest affine effect target indicator spherical cap approximate
site:arxiv.org mean squared deviation affine Gleason response binary ontological model approximation contextuality hidden states density operators measurement deterministic Montina qubit 2026
site:arxiv.org "Bloch sphere colourings" hemisphere authors antipodal lawn probability jump for qubits 2026
site:arxiv.org Bloch sphere extreme effects convex extremal two outcome POVM extremal projector qubit average hidden effect sharp observables
site:arxiv.org cost least squares approximation dichotomic spherical function by qubit pure projective Born law physical affine linear model classical polarization action transfer
site:arxiv.org hidden polarization pure states Leggett analyzer Malus law depolarization one-party inequality qubit hidden state classical pure marginals probability conditional
site:arxiv.org epistemic wave function deterministic qubit approximation best bounded linear model hidden variable theory response vector model frame function
site:arxiv.org hemisphere extremal weighted cut approximating Born probability Bloch sphere colouring antipodal stochastic answers spherical isoperimetric 2025
~~~
