# 88G · When do lost photons change the best possible pass law?

2 January 2027 UTC · [Source 6f759f90](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/6f759f9007951a482f66034959ebad066694a971) · [Plan](../RESEARCH_PLAN.md)

## Physical claim and prior

A scheduled call applies the whole programmed transformation or its inverse to one carrier, then independently erases that entire carrier with known probability $\epsilon$. The receiver sees the erasure flag and keeps only other systems. Every visit, including a failed one, costs one. Allow noiseless memory, feedback, known controls and replacement photons. No environmental record, access to a protected control inside a call or cost-free parallel use. For the binary [88F](zzpasses.md) sign under a uniform prior, seek matching bounds in the pass cap $n$ and in $\epsilon$ up to 1/2. Test whether the two costs $1/n$ and $\sqrt{\epsilon/n}$ describe the best mean error up to constants. Include a receiver that can switch to shorter attempts after losses. Assess the stronger assertion that one fixed long loop remains sufficient.

* [Demkowicz-Dobrzański and Maccone, Eq. (15)](https://arxiv.org/pdf/1407.2934), [PRL](https://doi.org/10.1103/PhysRevLett.113.250801), and [Kubica and Demkowicz-Dobrzański, Appendix B, Eqs. (B18)–(B19)](https://arxiv.org/pdf/2004.11893#page=9), [PRL](https://doi.org/10.1103/PhysRevLett.126.150503) bound quantum Fisher information for erasure, including arbitrary adaptive operations. Use that bound locally along the actual unitary curve. A derivative bound alone does not state an integrated decision risk or provide a uniform finite-budget receiver.
* [Hayashi, Liu and Yuan, Theorem 1](https://arxiv.org/pdf/2110.01844#page=4), [Quantum Sci. Technol.](https://doi.org/10.1088/2058-9565/ac5d7e), already identify the inverse-use threshold in a global phase problem with phase damping. See also [the coherent measurement and earlier optical sources](zzpasses-protocol.md). Here erasures are flagged and the target is one binary decision across a crossing. Search included noisy amplitude estimation, optical loss, adaptive metrology and fault-tolerant sensing. Some empty or tangential results. No claim to the generic threshold or metrological information bound.

## Design and controls before testing

Primary 70/30 at 4. Hold out equal gains at 4 and 25/75 at 2. Use a descending list of sine-weighted phase attempts with $M=2^j-1$ modes and $2M-1$ calls for $j\ge2$, ending with a one-call array. Stop the list at the first surviving attempt, fair guess if all lost. Choose the largest list fitting the cap with maximum attempt at most $1/\epsilon$. Repeat independent lists to fill the guaranteed budget, majority with a fair tie. Compare loss confined to the longest attempted path, fresh array copies and the ideal order bounds. Count the maximum and mean calls and the mean replacement sources. Test fixed .005 loss, loss $1/n$, zero loss and a larger .1 loss at caps ranging from tens to thousands. Verify sign amplitudes by direct phase integration or the independently checked 88F formula. Refine integrated errors to $10^{-5}$ absolute. Verify the survival recursion with an independent stochastic simulation at one primary cap, seed 8807, tolerance five standard errors. Report a hardware check using the full record.

## Search log

~~~text
site:arxiv.org quantum erasure noisy metrology Demkowicz Dobrzanski channel extension bounds loss adaptive strategies Fisher information erasure beta Kraus
site:arxiv.org noisy quantum metrology optimal sequential adaptive ancilla erasure channel phase estimation channel extension bound QFI Kraus 2025 2026
site:arxiv.org erasure channels Fisher information estimation arbitrary unitary adaptive channel quantum metrology lossy unitary asymptotic tight
site:arxiv.org noisy quantum amplitude estimation erasure noise coherent state preparation query lower bound depolarizing 2026
site:arxiv.org noisy quantum search approximate counting fault ignorance amplitude estimation erasure flag noisy oracle lower bound
site:arxiv.org optimal noisy phase estimation minimal probability of error sign classification uniform prior quantum Fisher information metrology decision boundary sign testing
site:arxiv.org quantum channel discrimination erasure noise loss metrology sequential adaptivity fidelities Kraus derivative channel distance bound unitary estimation
site:arxiv.org loss phase estimation optical lossy interferometer multipass photon pass single photon Demkowicz optimal passes loss information Fisher
site:arxiv.org erasure correction quantum sensing metrology Heisenberg scaling loss code Hamiltonian not in Lindblad span noise photon
site:arxiv.org sequential quantum query unitary derivative bound average prior risk classification threshold amplitude noisy quantum estimation O(1/sqrt n)
site:arxiv.org "erasure" "adaptive" asymptotic precision metrology channel extension Sekatski Kurdzialek 2025
site:arxiv.org "elusive Heisenberg limit" "erasure" Kołodyński Demkowicz-Dobrzanski channel extension limit
site:arxiv.org "Using Entanglement Against Noise in Quantum Metrology" erasure adaptive loss upper bound
site:arxiv.org "Noisy quantum metrology" "adaptive" asymptotically equivalent parallel strategies Kurszynski Kurdzialek
site:arxiv.org "erasure" "Adaptive" "Quantum Metrology" classical simulation particle loss channel "Kraus" bound depolarization Kołodyński
site:arxiv.org "Heisenberg" noisy amplitude estimation lower bound Regev 2026 Chan van Apeldoorn
site:arxiv.org erasure channel adaptive Bayes loss metrology fixed erasure probability phase estimation Bayesian tight bounds 2026
site:arxiv.org "Heisenberg" scaling vanishing noise 1/N global phase estimation erasure unknown phase adaptive multiscale
site:arxiv.org noisy phase estimation minimax interpolation Heisenberg standard quantum limit erasure O(sqrt noise) optimal quantum sensing schedule multipass adaptive phase unwrapping
site:arxiv.org optimal quantum algorithms noisy amplitude estimation adaptive lower bounds O(sqrt gamma) noisy oracle noise floor depth estimation query approximate counting phase granular
site:arxiv.org quantum phase estimation block size O(1/p) erasures retry Heisenberg survival geometric resource counting Loschmidt echoes metrology
site:arxiv.org expected phase error limited quantum depth noisy phase estimation QPE multiscale robust Bayesian global phase 2026 vanishing loss
site:arxiv.org erasure noise "Heisenberg" global phase estimation photon losses adaptive Hayashi maximum likelihood fixed scaling 1/n
~~~
