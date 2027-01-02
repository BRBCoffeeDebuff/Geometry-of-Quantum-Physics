# 61S · Does the smallest absorbing sector fix the payment on each success?

31 December 2026 UTC · [Source 9498e915](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9498e9152a17d0c753563fc4614d7505f604228f) · [Plan](../RESEARCH_PLAN.md)

## Target and prior results

Use the [four-mode setting of 61Q](mixed-ready.md) with a flat effect $PI$ for every incident superposition. Specifically take $P=1/8$ and minimize the total dimension of the accepted output sector, allowing any mixed ready state independent of the input. An initially empty meter and a residual system together receive the energy of one incoming excitation. Require a time-independent, bare-energy-conserving interaction. Read the meter and the acceptance projection jointly. For every input ask for the same conditional mean payment. Does that force the same amount on each accepted trial?

* [60A](fork.md) and [59Z](../OpticalStates/paidclock-proof.md) give counterexamples with matching means and histories. They leave open imposing a **minimal physical acceptance dimension** and matching every incident waveform. [61Q](mixed-ready-protocol.md) and [54J](../OpticalStates/silentletter-proof.md) already give the squared inverse dimension for one accepted direction. Treat it as prior.
* [Werner, J. Phys. A 34 (2001), Theorem 1, Eqs. 4–5 and 10](https://arxiv.org/pdf/quant-ph/0003070#page=5), [DOI](https://doi.org/10.1088/0305-4470/34/35/332), gives the correspondence of orthogonal maximally entangled vectors and orthogonal unitaries. Using separate Bell projections for equal, input-independent probabilities is known. We need only two rows, with a fully specified residual energy for each.
* [Massar, PRA 76, 042114 (2007), Eqs. 7–8](https://arxiv.org/pdf/quant-ph/0703036#page=2), [DOI](https://doi.org/10.1103/PhysRevA.76.042114), separates the variance of the first moment operator and the intrinsic measurement variance. [Earlier moment screen](../OpticalStates/steps-protocol.md). [Mohammady and Romito, Quantum 3, 175 (2019), Eqs. 10–11](https://arxiv.org/pdf/1809.09010#page=4), [DOI](https://doi.org/10.22331/q-2019-08-19-175), discuss conditional energy expectations. Here the initial local energy is sharp and the final histogram is measured.
* [Sarkar et al., Theorem 2](https://arxiv.org/pdf/2505.16851#page=6), manuscript, vary extraction maps. Here one fixed contact acts on all pulses. Searches on battery fluctuations, instruments, compression and teleportation, with selected earlier and later papers, are incomplete. No priority claim.

## Frozen comparison

Use four degenerate incoming single-excitation directions with total bare energy $4\Delta$, $\Delta>0$, at one contact. No frequency separation of the incident modes. Demand exactly two accepted directions in each candidate device. Compare one meter energy $2\Delta$ and two energies $\Delta,3\Delta$ at equal weights. Count all residual degrees of freedom in the accepted space and include the failed branch. Give the residual energies, time generator and control requirements. Compare transfer, first and second moments, and complex history overlaps. Check with direct exponentiation and a different integration method with refinement, $10^{-9}$ tolerance for final ideal identities. Include altered ready weights, a rotated incident basis, zero coupling, and held-out sizes $N=3,5,8$. Distinguish the case of a ready rank smaller than $N$. Inspect the two-energy threshold as $P$ varies.

One proposed experiment uses 2,000 independent trials at the first maximum. Count the **joint** occurrence of acceptance and a meter reading outside $(1.5,2.5)\Delta$. Missing or ambiguous events count adversely. Require combined absolute bias at most 0.01. Use the midpoint $1/16$ as a fixed decision threshold, leave equality undecided. Standard quantum theory on the same source and contact supplies both predictions. Classical mode rotations reproduce the intensity calculation with no automatic count law.

## Search log

~~~text
site:arxiv.org quantum measurement mixed initial state ancilla projection rank energy conserving isometry constant mean outcome variance conditional fixed work measurement nonfluctuating
site:arxiv.org state independent probabilities quantum measurement instrument Bell projector maximally mixed ancilla unitary error basis postselection teleportation distinguishable outcomes Werner classification
site:arxiv.org quantum thermodynamics fixed work exact deterministic extraction fluctuations same average work energy conserving battery 2025 2026
site:arxiv.org work fluctuations energy conserving unitaries ancillary system final battery spread fixed mean deterministic energy transfer no fluctuations quantum thermal operations
site:arxiv.org measurement of energy with rank one effects fixed average outcome operator POVM variance noiseless first moment Ozawa measurement sharpness
site:arxiv.org compressions quantum codes scalar operator higher rank numerical range all states fixed expectation value measured variance Knill Laflamme
site:arxiv.org mixed environment unitary representation POVM rank one Bell states stochastic unitary maximum entanglement probabilistic quantum operation conditional acceptance 2025 2026
site:arxiv.org thermodynamics quantum detector energy cost fluctuations mixed initial states optical measurement pointer instrument energy conservation absorption single photon
site:arxiv.org minimal dilation size quantum operation constant conditional expectation minimal physical dimension mixed ancilla measurements stochastic energy transfer
site:arxiv.org maximally entangled bases Werner tight quantum teleportation dense coding Hilbert-Schmidt orthonormal unitaries 2025 newer
~~~
