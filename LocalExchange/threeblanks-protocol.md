# 73J · If several states look empty, what can the inverse still recover?

1 January 2027 UTC · [Source 168c376d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/168c376db847926c0c0b93d560d4cb3bb31e7874) · [Plan](../RESEARCH_PLAN.md)

## Claim to screen

Keep the [finite separation model](earlyreturn.md), with the outgoing marginal G for uniform code inputs, a local acceptance effect E and an independent, possibly mixed fresh replacement T. Seek the sharp lower guarantee for joint acceptance and Bell return. Compare a known thermal mixture to a degenerate ground space, an unknown embedding in the memory, and the cost of an implementation. Can three ordinary, independent label readings bound the return for a specified diagonal acceptance rule without assuming the entire outgoing state is diagonal? Distinguish this measurement from a quantum test on multiple copies.

* [Schumacher §4.2, Eq. (10)](https://arxiv.org/pdf/quant-ph/9604023#page=15), [PRA](https://doi.org/10.1103/PhysRevA.54.2614), gives the entanglement fidelity as a sum of squared traces. A successful replacement is a trace-decreasing operation. The same sum follows directly by keeping the success branches. Credit the overlap identity to this conventional calculation. See [§4.3](https://arxiv.org/pdf/quant-ph/9604023#page=15) on ordinary state fidelity and [environment-assisted correction](https://doi.org/10.1103/PhysRevLett.99.180501) for a different decoder.
* [Ekert et al. Eqs. (3–4)](https://arxiv.org/pdf/quant-ph/0203016#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.88.217901), measure spectral moments by cyclic shifts. This is distinct from collisions of independently measured classical labels in a specified basis. [73E](blankspace.md) treats a rank constraint and a maximally mixed reference. [73F](blankmode.md) gives a sharp two-rate statement with a pure reference. Use the earlier no-hiding, Schmidt and dephasing comparisons.
* [Faist et al., Fig. 2 and accompanying text](https://arxiv.org/pdf/1211.1037#page=4), [Nature Communications](https://doi.org/10.1038/ncomms8669), already distinguish work costs of operations with identical output distributions. The example here asks only which physical expenditures can be inferred from reversal records, with no specified bath or claim to determine a minimal thermodynamic cost.
* Remaining comparison is attainability of the full-state lower bound by an actual code-only Bell test over unknown writes with a fixed marginal. Test a simple measurable consequence under an explicit preparation and meter. Screened backward and later citations, fidelity, recovery, thermal reset, fractional tests and mixed ancillas. Several articles have only indexed excerpts accessible. No priority inference.

## Predeclared comparison

Use a two-state code, a known outgoing basis, arbitrary independent receiver, unitary write and its exact adjoint with a fresh blank. Count joint successes per launch. Compare the purification calculation, propagation through the full circuit and the reduced channel. Seek equality for arbitrary positive matrices including noncommuting ones. Challenge the label calculation by dropping diagonality, merging physical labels, correlating trials, and copying the input label outside the retained memory. Check two and three outgoing states, nonuniform and degenerate levels, random bases, zero acceptance and mixed receivers. Compare thermal probabilities to the arithmetic progression of energies. Show separately whether work can be inferred. Deterministic tolerance $10^{-9}$.

Primary design with two outgoing states has populations .85 and .15, inverse temperature times gap $\log(17/3)$, independent replacement with the same weights, and programmed acceptance probabilities .9 and 1. Test a calibration on three independent draws against a new entangled reference and a copied-label control. Include misses. Use seed 73010 and 5,000 then 100,000 groups. Test direct counts to five standard errors plus .0001. Use one-sided exact binomial limits with .001 total sampling error split equally between calibration and Bell return, .003 absolute bias per arm. Reject only if the upper recovery limit is below the lower prediction. Keep the memory benchmark separate from the falsification test. Define measurement overhead and power against the copied control. No physical evidence is presumed.

## Search log

~~~text
site:arxiv.org quantum channel replacement "entanglement fidelity" inverse unitary mixed environment swap original marginal purity recovery reset
site:arxiv.org Schumacher entanglement fidelity Kraus trace formula quantum operations maximally mixed input entanglement preservation
"entanglement fidelity" "replacement channel" mixed state output purity formula overlap rho sigma rho
"entanglement fidelity" "third moment" rho cubed replacement channel Renyi3 environment eigenvalues
"entanglement fidelity" reset channel recovery fixed state tr rho^3 inverse  quantum error correction maximally mixed depolarizing
site:arxiv.org universal recovery random unitary channel environment discard then reverse upper bounds Loschmidt echo fidelity purity OTOC
site:arxiv.org no hiding theorem mixed thermal environment erasable quantum information fidelity memory recovery inverse postselection
thermal equilibrium erasure reset costs system energy replace mixed reference degenerate ground state work resource theory quantum Landauer bound
site:arxiv.org energy constrained optimization quantum thermodynamics quantum state preparation average work relative entropy Gibbs state costs Reeb Wolf Landauer thermal operations
site:arxiv.org thermodynamic cost of resetting quantum memory arbitrary mixed state work relative entropy equality reversible preparation nonequilibrium free energy
site:arxiv.org optimal work entanglement processing quantum thermodynamics degenerate memory mixed thermal Gibbs state replacer Faist Renner
site:arxiv.org measurement third moment of quantum states swap test cyclic shift spectrum density matrix expectation direct ancilla controlled SWAP ekert
"Schumacher" entanglement fidelity "Kraus" complement trace operation entanglement fidelity postselection formula subnormalized
site:arxiv.org quantum error correction recoverability mixed state information leakage channel complementary coherent erasure correction U inverse recovery using replacement state
site:arxiv.org "entanglement fidelity" "thermal" state reset random unitary scrambler reverse Hayden Preskill observer partial access mixed state environment
site:arxiv.org qubit erasure memory recovery no-hiding work cost thermal reset single swap purification no hiding thermodynamics fermionic
Schumacher sending entanglement through noisy channels entanglement fidelity Eq. trace rho A_i formula 1996 DOI eq
"entanglement fidelity" "replacement" "channel" "tr" optimal channel fidelity replacer depolarizing Schumacher quantum benchmark
"entanglement fidelity" "replacement channel" constant pure state preparation density operator Kraus input eigenvalues fidelity
"entanglement fidelity" "constant channel" trace sigma rho squared input
"entanglement fidelity" "completely depolarizing" replacer channel trace squared fidelity maximally mixed purification ideal decoding bound
quantum "recovery" "blank" inverse memory postselected quantum no-hiding conditional entanglement fidelity equality extreme thermal
"Rényi" "entanglement fidelity" purity thermal mixed state cubic fidelity swap reset decoder OTOC postselection quantum memory
"entanglement fidelity" lower bound inverse decoder knowledge environment trace overlap teleportation Hayden Preskill thermal purification ancillary
"mixed ancillary" "information bleaching" no hiding thermal masking unitary quantum erasure purification mixed ancilla
quantum hypothesis testing minimal trace accepting measurement fixed probability minimum weighted exchange quantum Neyman Pearson projectors theorem q operator
"entanglement fidelity" "work cost" erasure mixed ancilla state thermal reset operational test dissipation measured quantum detector heat
~~~
