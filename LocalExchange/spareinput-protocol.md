# 79P · What can an empty third input tell us about the same meter?

1 January 2027 UTC · [Source 361d2177](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/361d21774b415fad33273c458faa277da99048af) · [Plan](../RESEARCH_PLAN.md)

## Claim to test

Switch between a random two-mode analyzer and a random three-mode analyzer with one empty input, after the input pulse is fixed. Read **one** specified output with one unknown response to the share of the original pulse reaching it. Can the change of its mean reveal how much would have to move in the two-path experiment? Can one then recover the mean alignment using the two-mode angular slope? Use pure individual classical pulses of fixed action. Do not assume monotonicity, simultaneous additivity across different outputs or linear response to known probes.

## Literature checkpoint

* [Dunkl et al., Corollary 2 on p. 4](https://arxiv.org/pdf/1104.2760#page=4), [J. Phys. A 2011](https://doi.org/10.1088/1751-8113/44/33/335301), give the uniform simplex under a complex random unitary. [Conditional Scale Invariance, Theorem III.1](https://arxiv.org/pdf/2612.36218#page=2), preprint, studies the related independence of normalized blocks from their weights. The dimension change of a single marginal is elementary prior geometry.
* [Busch's theorem on p. 1](https://arxiv.org/pdf/quant-ph/9909073#page=1), [PRL 2003](https://doi.org/10.1103/PhysRevLett.91.120403), and the subsequent [Wright and Weigert Theorem 3, Eq. 21](https://arxiv.org/pdf/1808.08091#page=10), [J. Phys. A 2019](https://doi.org/10.1088/1751-8121/aaf93d), use consistency of probabilities on effect collections. We never ask for a probability assignment on every effect at fixed hidden input. [Aaronson et al., Theorem 1](https://arxiv.org/pdf/1303.2834#page=11), [PRA 2013](https://doi.org/10.1103/PhysRevA.88.032111), concerns strongly symmetric maximally nontrivial models in dimension at least three. Here the third input is empty, the preparation is restricted and the detector assumption is different.
* [Zambra et al., Eq. 1](https://arxiv.org/pdf/quant-ph/0502060#page=1), [PRL 2005](https://doi.org/10.1103/PhysRevLett.95.063602), use the known no-click law with variable efficiency to recover photon statistics. [45D](../OpticalStates/thirdbeam.md) tests interference sums on known signals. [78A](threeports.md) counts all three threshold marks. [79I](justtheshares.md) already gives the relation between two-mode action cost and mean alignment for a fixed response. [79O](replaybeam.md) uses a bypass.
* The narrow remaining comparison is to infer that cost and alignment from binary records after changing the distribution of a random projection. The search covered arXiv, related indexed papers, earlier results cited by the above papers and subsequent work by keyword. It was not an exhaustive citation index search. No originality claim.

## Comparison and failure conditions

Under ideal one-photon projection along the intended input, or conventional linear fractional power, the means are 1/2 and 1/3 and the signed two-mode slope is one. Preserve the actual tilted input separately as a conventional control. Test the [79J](oneknob.md) recipes against the old direct costs .281495203809 and .309310059125 without supplying either number to the response. Also test a nonmonotone response, a constant background, a threshold, a changed meter, an impure input and a deliberately correlated preparation. Compare the raw movement, the binary estimate and the slope identity separately. Use direct complex random projections in dimensions two and three, independent integration or an alternative construction via a two-dimensional projection and diversion with density $2c$ on power transmission. Seed 79016, at least 300,000 launches per dimension per retained recipe, raw rates and movement agreement within .005, slope agreement within .017. Retain all controls. Check quadrature refinement on smooth profiles to $10^{-8}$.

For one possible test, take $a=.88$. Write $Y_2,Y_3$ for separate signed monitored records and $z$ for the two-dimensional analyzer height. For 100,000 independent pairs of independent trials reject the common response with $0\le A\le a$ if both the mean of $(z-a)Y_2+aY_3$ exceeds .019 and that of $zY_2$ exceeds .1. Require absolute systematic bias at most .004 in either score and verify a size bound below .01. Price the illustrative alternative of a nominal one-photon affine response of contrast at least .96. Include missed trials, model contamination and calibration requirements. No photon evidence can be inferred from this computation.

## Search log

~~~text
site:arxiv.org attenuation intensity dependence qubit hidden variables analyzer polarization malus one arm probability add vacuum mode linear photon response threshold detector
site:arxiv.org splitting a projector with ancilla vacuum port Gleason theorem qubit POVM probabilities frame functions Busch weak assumptions noncontextual
site:arxiv.org no go theorem qubit classical models quantum random direction spherical detector response Malus law depolarizing independent threshold efficiency response projective measurement ontological model
site:arxiv.org optical detector tomography calibration attenuation variable beam splitter vacuum one monitored port classical response no click photon self calibration measurement
site:arxiv.org add one empty mode vacuum photon-splitting Gleason optical Born rule Saunders Zurek probability refinement Deutsch symmetry
site:arxiv.org intensity linearity Malus law hidden variables tests beam splitter attenuator classical radiation quantum contextuality vacuum
site:arxiv.org quantum state ontological model symmetry qubit arbitrary POVM no go theorem classical qubits noisy simulation Kochen Specker responses unsharp POVM projective simulability
site:arxiv.org detector state tomography random Haar pure states polarizer self calibration nonlinear attenuation gauge output probability moments
site:arxiv.org unitarily invariant squared coordinate random Haar qudit Beta distribution simplex numerical shadow complex pure states
site:arxiv.org qubit simulable measurements Gleason projection additivity convex decomposition mixing projective measurements Caves Busch Wright Weigert frame functions
site:arxiv.org attenuation single detector tomography reconstruction no-click on/off Rossi varying quantum efficiency thermal probes tomography
site:arxiv.org ontological models measurement noncontextual POVM responses modified Kochen Specker single qubit lossy inefficient measurement effect proportional projector
site:arxiv.org covariant response functions symmetric psi epistemic qubit POVM modified detection inefficiency random overlap
site:arxiv.org Born rule detector intensity response simple test hidden variables optical attenuation partial polarizer degree of polarization noncontextual rank-1 qubit effects
"detector self-tomography" "attenuation" polarized Haar qubit detectors threshold response no click angular polarized source hidden variables 2026
site:arxiv.org response "Kochen-Specker model" qubit extension POVM all projective measurements epistemic model detection loophole context 2026
site:arxiv.org Haar random basis two dimensions three third empty mode beta moments single response nonlinear detector depolarization random analyzer one port qubit hidden variables
site:arxiv.org "self-calibrating" "polarization" Haar random unitary tomography two different dimensions ancillary vacuum detector nonlinear depolarization source SPAM
site:arxiv.org randomized measurements optical modes empty inputs random beamsplitters vacuum ancillary modes photon probabilities Dirichlet overlap threshold detector certification
site:arxiv.org symmetry psi epistemic qubit extension three dimensional higher sphere Kochen Specker projective measurement empty basis wave function maximal nontrivial Montina
site:arxiv.org Haar randomized measurements moments unitary twirl classical shadows qubit spin mean polarization estimator nuisance detector calibrate ancilla dimension unoccupied
"projective-simulable" "Gleason" qubits Wright Weigert 2025 2026 relative projective noncontextual simulation measurements
site:arxiv.org nonlinear detector response calibrated uniform variable transmittance integration using attenuation quantum tomography photon polarization Malus
site:arxiv.org free auxiliary optical modes vacuum degree of polarization passive random unitary square amplitude density invariant Beta input random mode detection
site:arxiv.org uniform simplex one extra coordinate weighted sampling size-biased Dirichlet Beta moments random uniform dimension increase
site:arxiv.org average cost redistribution total variation one outcome hidden detector quantum polarization least distance hidden variables classical transfer probability
site:arxiv.org elementary probability Dirichlet size biased sampling beta splitting urn finite uniform simplex conditional one dimension Palm
site:arxiv.org Haar pure states detector statistics change of dimension tensor integration identity size biased density Born rule distribution random projector additional empty mode
site:arxiv.org probabilistic models polarization threshold classical wave detector energy transfer time action winner Port calibration Malus Kochen Specker real variables
~~~
