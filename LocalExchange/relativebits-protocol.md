# 69F · Can unreadable markers together give a usable record without a clock?

31 December 2026 UTC · [Source 8207bb1a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/8207bb1a2e8b462c8dc338ceb820c4dcef040d45) · [Plan](../RESEARCH_PLAN.md)

## Claim and observable

Repeat the equal-shift write of [69E](supplyphase.md) on n independent uniform words, with one common supply initially at a known energy. Take the supply away. Permit arbitrary joint but energy-invariant measurements on all the resulting markers, with no route labels disclosed beforehand. Compare information about a particular word, joint quantum information and optimal whole-sequence guessing with fresh independent energy supplies or a fully clocked pure code. Measure the parity of two single-bit routes. Ask what must be supplied to activate the effect.

## Literature

* [Quantum-enabled communication without a phase reference, (1)](https://arxiv.org/pdf/2010.11974#page=1), [PRL](https://doi.org/10.1103/PhysRevLett.126.060502), explicitly resolves a common phase into total-number sectors. [Internal coherence, p. 1 and Fig. 1](https://arxiv.org/pdf/1711.03395#page=1), [PRL](https://doi.org/10.1103/PhysRevLett.120.150602), and [reference frames review](https://arxiv.org/abs/quant-ph/0610030) distinguish within-sector effects and absolute phase. [Optimal relative information, p. 3](https://arxiv.org/pdf/quant-ph/0310009#page=3), [PRA](https://doi.org/10.1103/PhysRevA.70.032321), considers parallel versus opposite unknown spins under rotations. Here the symmetry is a single time translation.
* [On the distinguishability of geometrically uniform quantum states, Lemma 14 and Proposition 15](https://arxiv.org/pdf/2501.12376#page=13), [J. Phys. A](https://doi.org/10.1088/1751-8121/ae0a95), gives the optimal pure group orbit measurement, applicable within each populated sector. [69E literature](supplyphase-protocol.md) includes the shift generator and prior work on correlations from reuse. Expect subextensive loss from a single missing time origin. Check the specific finite ladder code, equal observables for each visible block, individual-label ambiguity and the joint success penalty. Searches include multipulse discrimination, transmission with dephasing and subsequent work. Indexed records and accessible manuscripts, no priority claim.

## Design

Use a single excitation price D and separate identical meter Hamiltonians. Include the initial minimum inventory for guaranteed shifts. Compare a direct fixed-energy source calculation with sector sums and short exact counting. Vary lengths to at least 256, check the symmetric binary law, the four-bit ascending assignment and unequal energy labels. Try a fresh supply or independent phase drift on each trial and one disclosed earlier symbol as controls. Tolerance $10^{-9}$, seed 69006, five standard errors.

One primary test uses two binary markers each raised with probability .25. In the one-excitation sector resolve the symmetric and antisymmetric states, guess the parity accordingly and toss a fair coin on both other sectors. Compare common and independent known-energy supplies. Use 600 independent pairs per modeled preparation, rounded midpoint of predicted success probabilities, absolute bias at most .01 including missing reports. Require both directional binomial errors below .001, else discard the design. Prediction concerns an analogue with trusted phase and route control. No new statistical tests of the earlier certificate.

## Search log

~~~text
site:arxiv.org superselection phase reference many copies accessible information binary phase coherent states no reference multiple signals relative phase Holevo number sectors entropy log n Bartlett Rudolph Spekkens
site:arxiv.org "asymmetry" "Holevo" missing phase reference repeated copies accessible information capacity U(1) logarithm entropy many-copy bound Vaccaro
site:arxiv.org "phase reference" classical capacity bosonic channel global dephasing energy shell block quantum optical communication common phase uncertainty Jarzyna
site:arxiv.org "Holevo" dephasing collective phase multiple BPSK pulses photon number sectors optimal discrimination relative phase detection unmodulated coherent reference
site:arxiv.org differential phase communication optimal measurement entire string relative phases symmetric states discrimination many pulses common phase unknown success probability BPSK
site:arxiv.org common unknown phase optimal discrimination signal strings no shared phase reference phase shift keying success probability symbols collective phase twirling
site:arxiv.org "coherence" "work locking" multiple copies entropy log N time translation asymmetry catalysis
site:arxiv.org "collective" dephasing "accessible information" reference frames relative entropy asymmetry repeated letters many copies number variance 2026
site:arxiv.org quantum communication phase reference error superselection one shot guessing success probability optimal discrimination string common phase relative signs multiple qubits
site:arxiv.org optimal Helstrom distinguishability message states BPSK unknown phase block Holevo sector 2025 2026
site:arxiv.org "reference frame" "Hamming weight" binary phase states relative bits correlation accessible information spin signals no shared phase single photon individual decoding
site:arxiv.org "no shared phase reference" "Holevo" block optical capacity dephasing entropy photon number measurement group covariant classical communication followup 2026
site:arxiv.org "common phase" "Holevo" weak dephasing BPSK communication photon number without phase reference pulse train sector entropy discrete binary letters
site:arxiv.org "relative" information "optimal" discrimination sequence equatorial qubits unknown global phase same and different parity Deutsch collective measurement weight subspace
site:arxiv.org discriminating sequences orthogonal qubits secret phase unknown equatorial identical or opposite no reference frame word probability C(2n,n)
site:arxiv.org asymmetry ensemble shared reference frame "relative information" superselection classical quantum correlations global dephasing entropy coherence communication relational
site:arxiv.org "internal coherence" "entropy" dephasing many copies coherence n energy sectors logarithm Lostaglio
site:arxiv.org "distinguishability" relative signs phase flip BPSK sector states global phase superselection discrimination words optimal sequence Helstrom no phase reference probability correct many bits
site:arxiv.org "group" "geometrically uniform" states discrimination pure mixed symmetric group optimal PGM abelian 2025 2026
site:arxiv.org "coherence" common phase "Holevo information" optical channel phase noise bosonic communication sequences words BPSK indistinguishable all common phase
~~~
