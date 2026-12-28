# 32G · Does the nearest-port qubit model extend to three paths?

28 December 2026 UTC · [Source 0cee8f2](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0cee8f2ccc567d7dbe623bb8476b78781a5aad28) · [32F](hemisphere.md)

Fix one pure target preparation in three complex path modes. Before the setting, draw an arbitrary hidden optical state. A lossless analyzer changes basis. One unit ends in exactly one of three pads. Minimize the amount moved by choosing a port of greatest incident energy. Allow the choice to depend on the entire basis, and arbitrary tie breaking. Can a single ensemble reproduce all projective probabilities? Check the physical meaning of assuming a pure versus mixed hidden wave and of sampling a finite set rather than the full group.

## Screen

* **Direct precedent.** [Terry Rudolph, manuscript quant-ph/0608120](https://arxiv.org/pdf/quant-ph/0608120), §III, Qutrit model I, Eq. (6), Fig. 1 and discussion on p. 4, already uses exactly the largest squared overlap for a hidden rank-one projector. A cutoff cosine family fails numerically. He explicitly identifies forbidden outcomes for cutoff below 2/3 and considers what happens at 2/3. Credit this observation. Seek a distribution-independent proof, a finite witness and a quantitative tolerance rather than optimizing his distribution.
* [Aaronson, Bouland, Chua and Lowther](https://arxiv.org/pdf/1303.2834), Corollary 3, Theorems 1 and 2, rule out symmetric maximally nontrivial epistemic models in dimension at least three. We allow one arbitrary probability measure with no symmetry, density or imposed overlap with the preparations for other quantum states. Their no-go result has a different hypothesis on preparations. The [Kochen–Specker comparison](../COMPARISON.md) concerns context independence. The test here allows a different outcome on changing the other vectors.
* [Wiseman, Jones and Doherty, PRL 98, 140402](https://doi.org/10.1103/PhysRevLett.98.140402), [Eqs. (14)–(15)](https://arxiv.org/pdf/quant-ph/0612147), use the largest overlap and harmonic-number average for isotropic-state steering. Treat the Haar constant and optimal choice as known. The present quantity is actual movement of one energy unit, with unresolved optical modes as in [32E](axes-proof.md). [Prior project pictures](../PhaseRouting/FollowUp/pictures.md) contrast a fixed nearest endpoint on a trine with the minimum-adjustment race. A trine is a different apparatus.
* Searched qudit ontological models, approximation, finite contextual tests, later developments and citation neighbors. Some references available only as indexed summaries. These sources preclude attributing the basic model or the cutoff observation to the present study. No priority claim.

## Frozen comparison

1. Prove or refute a no-go result for **all** pre-choice distributions of pure hidden directions. Check an arbitrary positive coherency matrix separately. Establish what minimizing the mean over all bases actually entails. Cover complex phases, contextual ties and measure-zero settings. Seek an explicit finite family of basis choices and a lower bound on trial error or excess movement. Include loss, missed trials and imperfect alignment. Keep distinct the finite family test of a pointwise rule and any assertion true only Haar-almost-everywhere.
2. Explore bases containing one direction orthogonal to the preparation and a challenging two-mode rotation of the target into a perpendicular port. Try amplitudes .05, .10, .15 and .20, holding out .08, plus a value selected analytically if helpful. Choose any finite witness parameters by proof before simulation. Use matrix evolution against analytic probabilities, adversarial hidden directions, a separate optimization or exhaustive check, seed 3207000. Identities within $10^{-9}$. Include the mixed-field and programmed-response failure controls. Compare an independently sampled Haar limit. State what is merely numerical.
3. If a finite witness exists, freeze its exact settings, errors and rejection rule in an additional checkpoint before running a Monte Carlo comparison. Score every trial and specify the required calibration precision and power. The proposed test can exclude this classical winner rule only. No empirical data or claim against general contextual models.

## Search ledger

~~~text
n6701  qudit Kochen Specker hidden vector largest overlap measurement outcome argmax projective measurement Born rule exact impossibility psi epistemic qutrit symmetric models deficiency
n6702  Kochen Specker qudit extension hidden variable vector measurement largest overlap Born rule no go symmetry qutrit 2025 2026
n6703  Werner local hidden state model argmax squared overlap Haar projective measurement isotropic steering d-dimensional harmonic number saturating visibility response
n6704  finite test contextual hidden variable largest outcome random quantum state projective measurement ontic space quantum states no-go maximum overlap eigenvector bases Haar models
n6705  Aaronson Bouland symmetry maximally nontrivial psi epistemic qutrit hidden variables deficiency cap 1/2 radius complex projective spaces proof counterexample correction
n6706  classical simulation arbitrary qudit channels sphere random vector max Born rule shared randomness closest state higher dimensional generalizations one qutrit Kochen Specker
n6707  "largest overlap" "Kochen-Specker" hidden variable approximating quantum probabilities ontic vector measurement basis support qutrit three dimensions Born rule response Voronoi
n6708  ontological qubit qutrit "maximum overlap" response function measurement basis ontic states Montina generalized Kochen Specker model according largest projection three dimensions
n6709  ontological model largest component basis response quantum projective higher dimension Kochen Specker qudit extension Bell model closest vector contextual deterministic no go
n6710  solution to Aaronson Bouland Conjecture nontrivial psi epistemic models higher dimensions symmetric unitary invariance 2025 qubit geometric cutoff largest overlap response
n6711  isotropic state steering model projective maximum overlap hidden state construction harmonic numbers Wiseman Jones Doherty Almeida Haar largest component basis
n6712  qudit largest component hidden vector projective measurement convex cap probability classical simulation qudit Kochen Specker extension arbitrary dimension maximal overlap ontological Montina
n6713  finite experiment approximate symmetric psi epistemic theories tests higher dimensions Kochen Specker extension Bouland psi-ontological covariant models 2026 qutrit
n6714  active measurement Haar averaged maximum amplitude classical fidelity random unitary measurement steering threshold H_d projective isotropic Appendix Wiseman harmonic
n6715  Kochen Specker noncontextual projective ray vector nearest outcome Born rule sphere deterministic ontological model discrete theorem hidden variable largest absolute inner product 3 dimension response contextual approximate
n6716  Luders quantum mechanical foundation classical statistical model measurement ontic vector greatest component noncontextual hidden vector Voronoi partition Kochen Specker 2026
n6717  "Ontological Models for Quantum Mechanics and the Kochen-Specker theorem" Rudolph qutrit Model I closest qutrit extensions no-go consequences support Montina deficiency
n6718  Rudolph marble qutrit closest hidden ontic states symmetry qutrit no go probability density response function closest higher dimensions psi epistemic counterexample models 2026
n6719  Wiseman Jones Doherty steering entanglement nonlocality EPR paradox harmonic projective DOI Aaronson symmetry psi epistemic quantum information computing doi
n6720  "Rudolph" Kochen Specker nearest qutrit model epistemic extension no go finite orthogonality bases triangle support approximation simulations contextuality
n6721  "Rudolph" qutrit ontological model closest Kochen Specker psi epistemic symmetric Born spherical caps models maximal overlap distinction qudit
n6722  measurement contextuality ontological models preparations symmetry largest overlap impossibility test finite precision response functions pure qutrit 2026
~~~
