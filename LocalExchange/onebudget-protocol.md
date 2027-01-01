# 81L · Can the calibration signals live on the same reserve as the target?

1 January 2027 UTC · [Source 5551e13e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5551e13ef1e29e1d31dc38ee54aa88045f28094a) · [Plan](../RESEARCH_PLAN.md)

## Claim and comparison before calculations

[81K](raterestriction.md) attained 83.1554% average overlap with a receiver that sometimes needs more than one spare pulse on checks. Now always impose [81G's payment rule](priceofchoice.md). A recorded pair of nonnegative reserves totaling at most one must precede a private choice. Apply the **same** fixed credits to all inputs, no later additions. Require a full local payment on each target and probe for either choice. Keep the two plus rates $l$, the perfect earlier prediction on the target, and the matched probe answers. Study affordability ties explicitly. What is the maximum mean auxiliary overlap with the target? Can a smaller test use only the two plus probes without assuming a target rate?

## Literature

* [Ballester, Wehner and Winter, Theorem 2.1](https://arxiv.org/pdf/quant-ph/0608014#page=5), [DOI](https://doi.org/10.1109/TIT.2008.928276) recall the binary Helstrom limit. [Fuchs–van de Graaf, as stated in Lemma 8](https://arxiv.org/pdf/1803.09989#page=7), [DOI for the cited treatment](https://doi.org/10.1103/PhysRevLett.123.170501), relate trace distance to fidelity. Treat discrimination and the overlap test as known. [81I](targettime-protocol.md) describes independent coincidence calibration.
* [Carmeli et al., Theorem 2](https://arxiv.org/pdf/1804.09693#page=6), [DOI](https://doi.org/10.1103/PhysRevA.98.012126) relate discrimination with later information to guessing lists. [Heinosaari et al., Example 2 and Eq. 27](https://arxiv.org/pdf/1610.07319#page=14), [DOI](https://doi.org/10.1007/s11128-017-1541-y) concern programming measurements. The earlier [81J](separateprobes-protocol.md) and [81K](raterestriction-protocol.md) searches cover programming and compatibility. An energy cap can eliminate a simultaneous guess. A late setting may still change the output.
* Energy costs such as [measurement, §5.2](https://arxiv.org/pdf/1609.06981) concern different resources. Here the local reserve and the payment threshold are independent specifications of a driven apparatus. Searches cover references and neighboring problems with accessible text. No priority claim.

## Failure tests

Try reducing the early record to a binary discrimination of plus probes. Test different allocations of the shortfall, delayed quantum memory, exact affordability, nonzero overlap, and a readable preparation label. A successful first test must expose a bound even without reconstructing inaccessible answers. For the full overlap price compare reduced effect optimization with explicit realizability as separate steps. Use complex random states, pure and mixed tags, spectral checks and a direct simulation. Seed 81012, matrix tolerance $10^{-9}$ and frequency tolerance .004. Give a single finite-error decision with all trials retained, one-sided .01. Distinguish the receiver controls from evidence about individual photons.

## Search log

~~~text
site:arxiv.org quantum state discrimination with post measurement information forbidden guess strings later labels measurement perfect classification false positives unambiguous overlap
site:arxiv.org qubit two binary observables joint measurement "mutually exclusive" effect A+B less than identity rank one exclusion orthogonality compatibility
site:arxiv.org "exclusive" positive effects qubit measurement coexistence pairwise "jointly measurable" joint distribution exclusivity orthogonality POVM
site:arxiv.org quantum programming spin measurements three outcomes postprocessing shared outcome program states orthogonality unambiguous
site:arxiv.org quantum detector with energy budgets reservoirs preload detection coin two incompatible measurements positive operator forbidden simultaneous answer unambiguous state discriminator
site:arxiv.org program quantum measurement two orthogonal bases post-processing optimal programs pure input leakage BB84 distinguishability joint measurement forbidden outcomes
site:arxiv.org unambiguous quantum state discrimination discrimination error price fixed pure outcomes orthogonal resources fidelity joint POVM cost three outcome qubit states prior information
site:arxiv.org "state discrimination with post-measurement information" "incompatible" optimal distinguishability restrictions postprocessing joint measurement zero error partial prior information
site:arxiv.org quantum programmable multimeter post processing assisted programming maximal fidelity sharp observables program states disjoint effects optimal incompatible Pauli measurements 2026
site:arxiv.org "sharp observables" "post-processing" "programming" 2025 2026 qubit states joint measurement three outcome explicit constructions
site:arxiv.org "Helstrom" "HOM" pure photon distinguishability fidelity trace distance binary quantum states overlap coincidence additional modes
site:arxiv.org overlap constraint pure input dimension witnesses compatible measurements unambiguous discrimination forbidden outcome energy payment late choice
site:arxiv.org guessing probability quantum state discrimination fidelity upper bound error pure mixed ensembles trace distance Fuchs van de Graaf Helstrom review equation
site:arxiv.org "orthogonal supports" perfect quantum distinguishability states guessing probability trace norm binary states discrimination review theorem
site:arxiv.org "two-outcome" "three-outcome" product pure states quantum programs postprocessing approximate sharp observables qubit 2025 2026
site:arxiv.org sequential quantum measurement energy cost guessing probabilities readiness battery quantum measurement distinguishable detectors energy exchanges measurement conservation
site:arxiv.org joint measurement "A+B" effects normalized binary PVM joint measurability exclusivity sum smaller identity criterion qubit mutually exclusive effects
~~~
