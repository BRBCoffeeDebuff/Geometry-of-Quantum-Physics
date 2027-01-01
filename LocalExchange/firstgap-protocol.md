# 76U · Which returned energies matter most?

1 January 2027 UTC · [Source 017e9b1c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/017e9b1c8078ea3880f4d59793e97591befbeed0) · [Plan](../RESEARCH_PLAN.md)

## Difference from prior work

For a fixed energy conserving unitary on a finite signal and memory with matched spectra, estimate the mean square hidden transfer error from conditional returned mean energies. Look for best possible coefficients for a linear upper bound that vanishes at perfect exchange. Include arbitrary gaps and degeneracies. Test the less familiar step of sorting separately at each joint energy. Ask which preparation assumptions are doing work.

* [76T and sources](energyranks-protocol.md) give the three-level weights and prior passivity and finite thermal bath results. [Skrzypczyk, Silva and Brunner, p. 1 and Eq. (3)](https://arxiv.org/abs/1412.5485), [PRE](https://doi.org/10.1103/PhysRevE.91.052133), describe population ordering and virtual temperatures. Allow equality of occupations throughout here. [Hoffman majorization, Thm. 2 and Thm. 3](https://arxiv.org/abs/2012.11626), [PR Research](https://doi.org/10.1103/PhysRevResearch.3.033091), examines orders and channels with passive outputs.
* [Operational temperature, Eqs. (5)–(7) and the matching two-level probe](https://arxiv.org/pdf/2205.00017#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.130.040401), tests energy exchange via accessible population ratios. [Sonkar and Johal, lemma on p. 4](https://arxiv.org/pdf/2601.04905#page=4), preprint, consider extremal virtual temperatures for adjacent pairs. The readout here concerns transport of an unknown label into the inaccessible memory. Treat sorting, resonant tests and temperature comparisons as established. Public texts and indexed searches, no priority claim.

## Decisions before testing

Compare reversible permutations, generic complex unitaries, ordinary exchange and a partial exchange with known probabilities. Prove sharpness or present a better certificate. Derive assumptions on the old energy blocks and check degeneracy, coherences, unequal gaps, scaling, inversions, near-zero populations and loss of closure. Use independent numerical optimization for short spectra. Tolerance $10^{-9}$ except for linear programming $10^{-7}$, seed 76021.

One held-out comparison with four levels 0, 1, 2, 4. Test mean square error at least .30 against an exchange with .005 probability weight on leaving levels unmoved, independent memory probabilities .4, .3, .2, .1. Use 50,000 independent runs per input, a .01 systematic score allowance, .001 sampling and .001 calibration risks. Seek power .95, 20,000 synthetic campaigns. All other examples diagnostic.

## Search log

~~~text
passive states stochastic dominance energy conserving collision thermal bath energy transfer probability quantum shell ordering
higher moments heat passive bath energy conserving unitary global passivity deformation stochastic order cold hot bodies
"stochastic dominance" thermal operations passive states energy conserving collision heat exchange populations stochastic order
quantum energy preserving charge transfer error from mean energies hidden reservoir bound thermal swap optimal coefficients
arxiv "passive states" "virtual temperatures" resonant gaps energy conserving swap cooling qudit passive qubit
arxiv energy conserving unitaries "energy shells" directional heat flow degeneracy stochastic dominance
arxiv heat exchanges higher moments bath passive initial states single shot reversal cold finite energy conserving
passivity virtual temperatures selective population inversion "gaps" cooling work passive states energy conserving interactions accessible transitions
arxiv "passive" cooling bath qudit "energy gaps" thermal operations ordering virtual qubits stochastic majorization
"passive" "heat" "resonant" virtual temperatures qubits thermodynamics population inversion hot cold transition necessary sufficient bath arxiv
site:arxiv.org heating cooling effective temperatures resonant gaps quantum systems Lipka-Bartosik operational temperature
arxiv relative passivity quantum system heat flow energy preserving unitary interaction stochastic ordering higher moments microbath
site:arxiv.org global passivity observables finite size thermodynamics bounds higher heat moments passive expectation Uzdin
site:arxiv.org "stochastic dominance" energy distributions ordering majorization passive state thermal operations
site:arxiv.org "passivity" resonant gap cooling "Hoffman" energy populations thermal order
site:arxiv.org 2026 thermalizing collisions higher moments heat exchange unitary temperatures spectral virtual temperatures absorption refrigeration
"optimal" "mean energy" "passive" one-shot bath transport error estimate linear collision thermalization hidden memory inequality
site:arxiv.org "passive" temperature operational definition hot cold thermometer ground energy conservation both systems
site:arxiv.org "energy-preserving" "energy shells" thermal operations passivity energy transfer 2025
~~~
