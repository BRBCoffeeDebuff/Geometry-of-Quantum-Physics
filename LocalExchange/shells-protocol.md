# 62A · Can heating the receiver select the optimal crossing?

31 December 2026 UTC · [Source 725ea0be](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/725ea0be1181d105141c2a305ee60577cb3af560) · [Plan](../RESEARCH_PLAN.md)

## Scope and earlier work

Start at [61W](two-minima.md). Require a time-independent contact at a single location, no external drive during transfer and exact conservation of bare energy. Assign the same incident energy to every incoming mode. Allow thermal randomness in the finite ready register, an empty meter and a residual system to carry unused energy. First count how many independent input shapes can succeed at all, then minimize the integrated crossing strength when the count is tight. Distinguish the effects of a finite-temperature distribution, exact energy degeneracy, and a deliberately selected duration. Treat the prepared empty sector as a resource. A wholly thermal apparatus, including the meter, is a different experiment.

* [Mohammady, J. Phys. A (2022), Definition 2, Lemmas 2–4](https://arxiv.org/pdf/2205.10847#page=8), [DOI](https://doi.org/10.1088/1751-8121/acad4a), gives Gibbs invariance and covariance for thermal instruments with a Gibbs apparatus and an energy-compatible pointer. Our initial restriction to ready states and a joint herald on an absorbed input change those hypotheses. [Mohammady and Buscemi, preprint, Theorem 4.2](https://arxiv.org/pdf/2502.14136#page=15) addresses purity preservation for a nontrivial effect. A constant success probability is a trivial effect on the incident subspace.
* [Vom Ende, J. Math. Phys. (2022), Proposition 4(iv), Eq. 4](https://arxiv.org/pdf/2207.11189#page=7), [DOI](https://doi.org/10.1063/5.0117534), studies resonant baths when taking the closure over available thermal operations. [Scharlau and Müller, Quantum (2018), Lemma 8, Eq. 10](https://arxiv.org/pdf/1605.06092#page=8) bounds a qubit transition with a finite bath using energy multiplicities. Here the spectrum and complete accepted sector are fixed and every phase superposition must have a positive success floor.
* The energy block decomposition, rank counts, and the [principal angle estimate](one-link.md) are prior tools. [29G](../LoopPhase/thermal.md) already distinguishes initial thermal weights from subsequent energy gains. [61S](smallest.md) supplies a control with four ready labels. The question left by this limited screen is the joint effect of block dimensions on coverage, minimum angle and the width of payments at fixed apparatus spectrum. Citation and full text access were selective. No priority claim.

## Comparison before simulation

Use four incoming modes of energy $4\Delta$, a ready doublet and exactly two accepted directions. At a split doublet use one accepted direction at each matching total energy. Compare the degenerate case with arbitrarily small nonzero splits and with equal probabilities at infinite temperature. Repeat for a register with two degenerate pairs, one accepted state per energy and chosen inverse temperatures. Check whether a split can forbid uniform success even when the total ready rank would suffice. Predict the optimal angle and worst acceptance when the independent count is exactly four. Check a fixed thermal preparation with fourfold degeneracy and the variable gains of 61S. Vary stopping time, incident basis, coupling and payment scale. No energy resolution or thermometry is to be inferred from a clock using the relation under study.

Test projections of exact Hamiltonian exponentials against singular angles and independent integrations with step or tolerance refinement. Tolerance $10^{-9}$ for ideal identities. Use untrained dimensions including nonuniform degeneracies and randomly rotated contacts. Retain deliberately off-resonant controls. The quantum and classical complex linear evolutions are identical at the amplitude level. Only the former supplies single-mark probabilities.

For a local discrimination illustration, fix one previously calibrated dark direction of the split device. Compare acceptance 0 with 1/8 in the matched degenerate device at a specified time. Use 2,000 independent launches with absolute bias at most 0.01, threshold 1/16 and no dropped trials. Selection of the direction must use independent data. A null applies only to the two named devices. A general dimension test will require coverage of all superpositions.

## Search log

~~~text
site:arxiv.org thermal instruments energy conserving ancilla thermal state measurement post selection dimension degeneracy rank quantum measurement apparatus Mohammady
site:arxiv.org energy conserving unitary measurement absorption quantum detector success probability measurement degeneracy bound heat bath thermal operations rank dimension
site:arxiv.org degeneracy bath energy sector rank partial trace thermal operation nondegenerate reservoir coherent transition maps lost steady quantum 2026
site:arxiv.org thermal operations finite bath degeneracies reachable set energy conservation blocks von Ende Scharlau finite bath
site:arxiv.org quantum instrument thermal operation projective measurement degenerate pointer Hamiltonian Gibbs accuracy purity pointer 2026 Mohammady
site:arxiv.org POVM coarse effects dimension lower bound Gibbs apparatus rank measurement effects energy conservation quantum rank
site:arxiv.org quantum Fisher bath temperature channel rank spectral degeneracy transitions deterministic work dimension subspaces thermal operations finite size bounds
site:arxiv.org symmetry covariant channel Kraus decomposition energy sector degeneracy rank bound measurement POVM covariant Stinespring energy conserving
Thermodynamically free quantum measurements Mohammady DOI 2022 2023 thermal instruments arxiv third law 2025
Which bath Hamiltonians matter for thermal operations DOI von Ende and Scharlau finite heat 2018 Quantum doi
site:arxiv.org thermal instrument rank auxiliary system degeneracy bath effect limitation worst case process conserved energy postselection
site:arxiv.org measurement third law thermal instruments unsharpness full rank 2025 2026 conservation apparatus correlations
site:arxiv.org energy conserving unitary Kraus operators rank limitation finite ancilla degeneracy number partial trace rank projected output work thermal operations
"The thermodynamic trilemma of efficient measurements" doi Mohammady publication
"Quantum measurements constrained by the third law" DOI Mozrzymas Mohammady
site:arxiv.org conservation law thermal energy subspace degeneracy dimension rank condition work extraction equality partial isometry lower bound measurement finite reservoir 2026
~~~
