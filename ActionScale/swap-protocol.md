# 33D · Before replacing the correlated thermal state

28 December 2026 UTC · [Source 3e90029](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/3e90029f48d04feaead251aa809c00d3cb5ccd0b) · [The paired test](mirror-proof.md)

**Question.** Can two independently equilibrated copies at the same temperature, a successful application of a transition and a swap comparison certify that every active mechanical gap equals $d$? Test the squared Hilbert–Schmidt norm of $\rho T-e^{-\beta d}T\rho$. Compare a one-copy experiment restricted to rotations, the transition, its reverse and label measurements. Investigate how an irrelevant mixed spectator changes the signal.

## Literature assessment

* Ekert et al., [PRL 88, 217901 (2002)](https://doi.org/10.1103/PhysRevLett.88.217901), [Eq. (2)](https://arxiv.org/pdf/quant-ph/0203016), already measure the overlap of independent states by a swap. Elben et al., [PRL 124, 010504 (2020)](https://doi.org/10.1103/PhysRevLett.124.010504), [Eq. (2)](https://arxiv.org/pdf/1909.01282), use common random bases to estimate overlaps without bringing copies together. Access to the hidden basis then changes.
* Girolami, [PRL 113, 170401 (2014)](https://doi.org/10.1103/PhysRevLett.113.170401), [Eq. (2)](https://arxiv.org/pdf/1403.2446), uses a squared commutator with a Hermitian observable for a coherence bound. Here the operator can be non-Hermitian, and a nonunit scalar multiplies the second term. The modular relation itself is [established](mirror-protocol.md).
* Huggins et al., [PRX 11, 041036 (2021)](https://doi.org/10.1103/PhysRevX.11.041036), [Eq. (2) and §II](https://arxiv.org/pdf/2011.07064), use powers of a density matrix in collective measurements. Piani, [PRA 86, 034101 (2012)](https://doi.org/10.1103/PhysRevA.86.034101), [p. 3, channel appending an uncorrelated state](https://arxiv.org/pdf/1206.0231), gives the purity factor in a squared Hilbert–Schmidt distance. This is a known limitation of that distance.
* Searched for thermal correlations, operator conditions, swap, randomized and multiple-copy schemes including more recent work. Indexed records and the named sections only. The primitives are standard. Assess the resource trade in the previously frozen example. No assertion of priority.

## Fixed test

Use the four-level source, independent fresh Gibbs copies at $\beta=\log4$, $d=1$. Test straight, crossed, equal mixture of amplitudes and held-out complex rotation gates. Add a nonunit singular value and a nonnormal, nonprojective contraction. Compare the squared norm, a direct thermal transition sum and actual two-copy swap outcome matrices. Require absolute agreement better than $10^{-11}$. At half the inverse temperature compare the result to the purified experiment. Try a temperature mismatch, correlated copies, and a maximally mixed spectator of size 2, 4, 16 and 64. Try one-copy adaptive sequences of transitions and reversed transitions with clock-only controls. A strictly positive norm on a valid fixed-gap map or a zero on an active wrong gap would defeat the criterion. A discrepancy in one-copy data for the two bijections using only the specified controls defeats the restricted indistinguishability claim.

Use three independent batches of $2^{22}$ pairs. Estimate each term by a signed successful swap, recording failures as zero. Reject a zero squared norm above .004 absolute with combined bias at most .0005. Calculate a finite-sample risk for this single primary rule. If the threshold misses the crossed map, retain the failure. Seed 3304001. Thermal preparation, reciprocity, indistinguishable copies, spectator access and swap readout are assumptions to cost. Standard quantum matrices predict all these scores. Classical transitions have the same probabilities for commuting diagonal data and require a separate implementation of swap or matched-basis sampling.

## Search ledger

~~~text
n7088  two-copy swap test Wigner Yanase skew information lower bound quantum coherence linear Tr([rho,K]^2) measure commutator Girolami observable measure
n7089  measuring commutator norm rho A lambda A rho two thermal copies modular eigenoperator gap detailed balance experimental measurement Hilbert Schmidt thermal state test
n7090  two copies thermal states measuring KMS detailed balance violation quantum channels GNS adjoint thermofield state swap test inverse temperature Hamiltonian learning modular
n7091  swap measurement thermal states imaginary time correlator two independent copies Tr rho A rho B thermofield double desymmetrized spectroscopy Renyi temperature doubling
n7092  quantum coherence skew information tensor product ancilla uncorrelated problem Hilbert Schmidt distance rescaled purity HS metric measurements two copies
n7093  two-copy quantum state overlap swap test operator insertion Tr rho A rho A Hilbert Schmidt inner product randomized measurement cross platform twin interference
n7094  quantum process thermodynamics test quantum detailed balance GNS modular eigenoperator thermal channel individual jump frequency detection experiment 2025 2026
n7095  site:arxiv.org measuring non-linear quantum state functionals Ekert swap test Tr rho1 rho2 direct estimate two copies observable
n7096  site:arxiv.org randomized measurements cross platform verification Elben overlap shared randomness state overlap Tr rho sigma recipe
n7097  site:arxiv.org Piani problem geometric discord Hilbert Schmidt purity ancilla trivial uncorrelated measurements trace norms
n7098  site:arxiv.org virtual distillation two copies thermal states doubling inverse temperature swap Tr rho^2 O symmetry measurements Huggins
n7099  site:arxiv.org Wigner Yanase skew information lower bound commutator measurable coherence two copies detection flaw interferometry Girolami corrigendum
n7100  site:arxiv.org 2026 "KMS" condition observable local test detailed balance witness Gibbs states measurement Hamiltonian learning constraints local modular operator
n7101  "Virtual distillation for quantum error mitigation" PRX DOI Huggins
n7102  "Cross-Platform Verification" randomized Elben DOI 1909.01282 PRL
n7103  "Observable measure of quantum coherence" 2014 DOI Girolami statement erratum coherence
n7104  "The problem with the geometric discord" Piani DOI
n7105  "Direct estimations of linear" Ekert DOI swap
n7106  "thermal" "two copies" overlap swap skew detailed balance eigenoperators commutator Hilbert Schmidt energy scale measurement transition strength null
~~~
