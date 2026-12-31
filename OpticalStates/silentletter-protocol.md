# 54J · How low can the mean go if a source has internal states at the same energy?

30 December 2026 UTC · [Source 6439d55](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/6439d55b5b5eb9a3b3a29c2586d31f580ef21dcd) · [Plan](../RESEARCH_PLAN.md)

## Scope

Keep [54H](quietqubit-proof.md) except for arbitrary finite degeneracies at each source energy. For an unknown degenerate $d$-level input recoverable exactly from the light, what is the smallest mean photon number? One optical vacuum, common positive frequency, initial vacuum, known pure store, strict energy conservation, fixed blank, unrestricted coherent decoder with no help from the source. Ask whether the [three-quarter control](vacuumcap-proof.md) is sharp, which optical modes are necessary, and how the earlier inequalities change if only a few store levels are degenerate. Distinguish ground-state multiplicity, unrelated energy supplies and input-dependent mean.

## Prior results and overlap

* [Knill and Laflamme, Theorem 3.2](https://arxiv.org/pdf/quant-ph/9604034#page=13), [published](https://doi.org/10.1103/PhysRevA.55.900), [Nayak and Sen, Theorem 2.1](https://arxiv.org/pdf/quant-ph/0605041#page=3), [journal](https://www.rintonpress.com/journals/doi/QIC7.1-2-6.html), already imply the scalar cross products and orthogonal copies. The publication link for the former is corrected in 54G and 54H. The [feedback comparison](solelight-protocol.md) covers known conditional maps.
* [Li, Li and Guo, Eq. (5)](https://arxiv.org/pdf/quant-ph/9910021#page=2), [published](https://doi.org/10.1103/PhysRevA.61.034301), count the smaller squared amplitude of a conditional qubit map. [Sedlák, Bisio and Ziman, supplement just after Eq. (S.1)](https://arxiv.org/pdf/1809.04552#page=2), [published](https://doi.org/10.1103/PhysRevLett.122.170502), use one Bell outcome of probability $1/d^2$ to retrieve an unknown unitary. Compare the [later cost analysis, introduction](https://arxiv.org/pdf/2202.12544#page=1), [published](https://doi.org/10.1103/PhysRevA.105.062451), counting elementary gates. Here the event is optical vacuum in a wholly reversible encoding. The cost includes all outcomes, with no conditioning on a successful measurement. Bell arithmetic and channel reversibility are prior. The target is their consequence for a conserving source and its observable minimum-energy histogram.
* Search also covered constrained communications, energy-limited optical encodings, ancillas and probabilistic teleportation. Only selected papers and citation connections could be checked. No priority claim.

## Checks fixed in advance

Compare with the deterministic one-photon alternative and [54I](vacuumcap.md). Construct explicit energy blocks and send a maximally entangled input through the light decoder. Try $d=2,3,4$ then hold out 5 and 7. Cross-check a vacuum bound by an independent matrix optimization or by stress tests on arbitrary orthonormal optical families. Disable coherence across photon number and reduce the residual rank. Check unequal weights, phases and extra one-photon modes. Require ideal equalities to $10^{-9}$ and inequalities within $10^{-8}$. Specify one prospective comparison with independent calibration. No test on photon numbers alone can imply exact quantum transmission.

## Queries

~~~text
1 perfect quantum communication minimum photon cost reversible channel optical vacuum qubit mean photon number energy conservation degenerate battery 3/4 photon
2 site:arxiv.org quantum communication cost one shot d-dimensional input exact coherent reversible channel vacuum mean energy quantum coding qudit teleportation one free symbol
3 site:arxiv.org exact error correction over erasure low energy quantum messages minimal photon per qubit optical noiseless mixed-state reversible encoding
4 site:arxiv.org reversible quantum channels isometric channels orthogonal ranges ancilla Nayak Sen decomposition quantum channel invertible
5 site:arxiv.org scalar compression rank one operator partial trace over maximally entangled basis quantum channel mixed ancilla bound minimum eigenvalue
6 site:arxiv.org entanglement swapping probabilistic exact teleportation maximally entangled projection optimum probability one outcome 1/d^2 postselection teleportation
7 site:arxiv.org probabilistic teleportation postselection single success event bound 1/d^2 identity channel no communication Nielsen gate teleportation
8 site:arxiv.org number conserving quantum information teleportation vacuum quantum optics passive communication resource one shot vacuum constraints minimal photon transmission
9 site:arxiv.org distinguishability energy constrained prepare and measure vacuum probability shared entanglement optimal encoding d states energy preserving
10 site:arxiv.org quantum communication with bounded energy quantum correlations message vacuum one shot energy constraints entanglement assisted general encoding
11 site:arxiv.org minimum photon number single shot energy quantum error correction coherent encoding resource theory energy flawless universal energy preserving system
12 arxiv single outcome teleportation probability at most 1/d2 probabilistic teleportation entanglement matching quantum postselected success single Bell result
13 arxiv optimal perfect teleportation single outcome probability 1 divided sum inverse Schmidt coefficients matching measurement Agrawal Pati
14 site:arxiv.org teleportation unambiguous Schmidt basis inverse probability single outcome probability entanglement matching general dimensions
15 Knill Laflamme Theory quantum error correcting codes Phys Rev A 55 900 1997 DOI
16 Nayak Sen invertible quantum operations Perfect encryption quantum states publication DOI theorem 2007
17 site:arxiv.org perfect quantum error correction Knill Laflamme 3.2 quantum information environment error correcting code reversible channels 2025
18 site:arxiv.org general probabilistic postselected teleportation probability upper bound Schmidt coefficients map entanglement matching single success 2025
~~~
