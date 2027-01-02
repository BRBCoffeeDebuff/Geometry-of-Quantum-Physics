# 62K · Can a passing wave leave one local bit set?

31 December 2026 UTC · [Source 4796bda5](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/4796bda5a0ba3e2b299047a6fb43740b7c3b8122) · [Plan](../RESEARCH_PLAN.md)

## Screen and scope

Test the apparent conflict in [62J](release.md) between a vanishing wave on every bounded set and a finite memory readable on demand. Use a line of hopping sites with a single gate on one link. Compare the same undisturbed propagation with no gate, a partial rotation and a flip controlled by an input label. Distinguish perfect late one-time readability, reversible correlations, and an individual permanent event.

* **This mechanism is prior.** [De Falco and Tamascelli, arXiv version, Eqs. 1, 3, 14, 31 and the paragraph following Eq. 29](https://arxiv.org/pdf/quant-ph/0604067#page=6) give the gate on a link, the conditional state and the reduced register. [Their earlier Eqs. 2, 9–10](https://arxiv.org/pdf/quant-ph/0504024#page=3) treat idle sites and completion, following Feynman and Peres. [Later finite clocks, §4](https://arxiv.org/pdf/1712.07395#page=18) discuss idling. The Coleman–Hepp track detector is a related spin-record precedent, see [this review of the setup, introduction](https://arxiv.org/pdf/2104.08746#page=2). Version references indicate preprint text consulted. No priority claim. The useful step here is applying this established mechanism to the compactness question, spelling out what fails as a detector and testing a finite return.
* Use the unit hopping [62F chain](spectrum.md), a degenerate memory initialized to zero and the sixth bond. Compare the Bessel calculation with direct evolution on 48, 96 and 192 sites, plus a reflecting 12-site control. Test reversal and a conditional mark on a coherent equal superposition. Hold out time 20. Require probabilities within $10^{-9}$ after refinement. No clock, postselection or fitted loss. The ideal apparatus reads the memory once on each fresh trial.
* For eight binary settings at the held-out time, allocate 5,000 preparations per setting. Include independently bounded 0.01 absolute bias and 0.04 sampling error. Flag only discrepancies above 0.05. Coherent waves and standard single-excitation quantum mechanics give the same population test. In the latter, a pointer still requires the measurement rule. Next vary the memory energy, keeping the hopping fixed.

## Search log

~~~text
site:arxiv.org Feynman quantum computer clock register Hamiltonian quantum walk cursor speed computation completed semi infinite chain Peres
site:arxiv.org infinite chain cursor Feynman Hamiltonian "register" controlled NOT switch computation telomeric chain
site:arxiv.org spin detector record particle passing Hepp Coleman quantum measurement autonomous Hamiltonian spin flips local chain pointer
site:arxiv.org clock Hamiltonian history unitary equivalence Feynman Kitaev gate gauge transform quantum walk padding identity variance 2025
site:arxiv.org tight binding local qubit spin flip quantum walker scattering bond spin measurement irreversible record detection reversible walk
site:arxiv.org cursor quantum walk computation Bessel function infinite time register probability de falco completion 2026
~~~
