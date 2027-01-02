# 88A · Can the pulse supply its own reference for identifying a winner?

2 January 2027 UTC · [Source 9dac2cc2](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9dac2cc2c1fffd571c6c00590c74a62c2fd4402d) · [Plan](../RESEARCH_PLAN.md)

## Claim under test

Fix the optical experiment of [87Z](unknownchoice.md), equal gains, independent uniform simplex draws, remove the programmed offsets, one photon per gate, no label or share information. Swap the center and normalized common leaf mode at readout. Leave every difference mode untouched. Name the clicked leaf or guess uniformly on the spare output. Does this parameter-free receiver achieve the leading short-duration gain of the best quantum measurement? Test the stronger claim that it stays optimal at finite duration. Compare ordinary direct counting and a reversed sign on the center. Classical unit-power transfer gives the same output fractions as the ideal photon probabilities. Sampling them as clicks uses a separate assumption.

## Closest prior results

* [Zhuang and Pirandola, Eq. (11)](https://arxiv.org/pdf/2007.14566#page=3), [PRL 125, 080505](https://doi.org/10.1103/PhysRevLett.125.080505) formulate channel position finding with one target and identical background channels in a tensor product. Here a photon occupies a direct sum of modes. Even conditioned on one minimum all the other frequencies fluctuate and interact through one center.
* [Dwyer and Paganin, Eqs. (12)–(14)](https://arxiv.org/pdf/2602.14593#page=2), preprint, make a weak contrast linear in intensity by using a reference, aiming at Fisher information for a weak object. [Dalla Pozza and Pierobon, Theorems 1–3](https://arxiv.org/pdf/1504.04908), [PRA 91, 042334](https://doi.org/10.1103/PhysRevA.91.042334), discuss the decision criterion and the Gram-matrix criterion for pure signals. Here the mixed-state optimum uses the symmetry reduction and operator check in [87Z](unknownchoice-protocol.md), which records antecedents. Seek only the coefficient and fixed receiver for the prescribed pulse.
* Searched position finding, coherent optical processing, weak-query search, the cited work and subsequent variants. Public text, title and citation searches, incomplete coverage. No priority claim for the receiver principle or the reduction.

## Predeclared checks

Primary three leaves, $T=1/4$. Keep $T=1/8,1/2,1,2,4,8$ and two and eight leaves for comparisons. For each dimension pair 4,096 independent simplex trials across speeds, seed 8801. Use the exact optimizer **for the symmetrized finite sample** as an upper benchmark, no training for the proposed receiver. Evaluate probabilities from actual mode transforms. Compare the analytic leading coefficient to independent one-dimensional integration and the empirical coefficient to the integrated evolution. At the primary setting require agreement of the scaled advantage with the empirical leading prediction to 2% and of the optimum with the same prediction to 2%. Check unitarity to $10^{-11}$, dual error to $10^{-8}$, adaptive solver and step refinement to $10^{-7}$. Report sampling error separately. Retain wrong signs and longer durations even on failure. Preselect one hardware comparison only after this numerical design stage.

## Search log

~~~text
weak signal near identical pure states optimal discrimination multi hypotheses perturbation unitary tangent space square root measurement interferometer reference single photon
phase contrast microscopy Zernike general optimal wavefront sensor weak phase shift common mode reference Fisher information single photon unitary
discrimination unknown marked location coherent phase oracle weak multiple hypotheses quantum search diffusion operator optimal measurement center optical receiver
quantum state discrimination symmetric mixed permutation invariant optimal receiver pulse position weak coherent common mode Guha near zero photons
permutation symmetric N mixed states minimum error quantum discrimination quantum position finding 2026 channel position finding multiport photon
star Hamiltonian chirped pulse discriminator single photon smallest frequency symmetric detuning small time leaf bright mode central receiver
weak contrast optimal discrimination unknown target laser optics quantum state pulse position Hadamard mode sorting local reference photon counting
site:arxiv.org Zernike quantum limit optimal phase contrast imaging wavefront sensing photon poor
site:arxiv.org pulse position modulation symmetric state discrimination single photon optimal unitaries quantum hypothesis testing receiver 2025 2026
site:arxiv.org quantum channel position finding multiple symmetric hypotheses target weak phase oracle discrimination Grover
site:arxiv.org minimum error detection permutation symmetric mixed states change point single photon receiver Eldar 2026 Zhou
site:arxiv.org unitary perturbation short time continuous time quantum search probability discrimination single query zero time pulse
"Generalized Zernike Phase-Contrast Imaging" Dwyer Paganin publication citations Fisher information 2026
"Ultimate limits for multiple quantum channel discrimination" channel position finding extensions inhomogeneous backgrounds 2026 citation
"On the Optimality of Square Root Measurements" mixed states geometrically uniform 2025 2026 citations
~~~
