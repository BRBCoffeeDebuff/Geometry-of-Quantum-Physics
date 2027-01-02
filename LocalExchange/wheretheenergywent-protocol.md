# 76R · Does hiding an input force an exact copy of its energy?

1 January 2027 UTC · [Source 1e5695f1](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1e5695f1f327f7d815b42948463b78b200b6dd92) · [Plan](../RESEARCH_PLAN.md)

## Claim to screen

One unitary hides arbitrary inputs from a returned system of the same size. The initial memory can be coherent, mixed and rank deficient. Its dimension equals the minimum in [76Q](roomforlabels.md). Do additive endpoint conservation and replacement suffice to move every sharp input energy into the physical memory with a common offset and multiplicities? Full state transfer would be stronger. Test it too. No infinite translation-invariant circuit, stationary bath or assumptions about thermalization.

## Prior results and boundary

* [Braunstein and Pati, Eqs. (2)–(5)](https://arxiv.org/pdf/gr-qc/0603046#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.98.080502), recover the quantum input from an enlarged purifying environment. A physical memory may initially be mixed. A passive reference can be part of that environment. [Ding et al., §3 Prop. 5](https://arxiv.org/abs/1608.04750), [JHEP](https://doi.org/10.1007/JHEP12%282016%29145), discuss completely depolarizing marginals and decoding in scrambling unitaries with a maximally mixed second input.
* Closest physical theorem is [Bertini, Kos and Prosen, Appendix B](https://arxiv.org/abs/1909.07407), [SciPost](https://doi.org/10.21468/SciPostPhys.8.4.067), followed by [charged dual-unitary circuits, Eqs. (12)–(15), (A1)–(A8)](https://arxiv.org/pdf/2407.21786#page=5), [PRX Quantum](https://doi.org/10.1103/PRXQuantum.6.010324). An additive local charge propagates as an operator in a special circuit whose gates are unitary also when read across space. [Fundamental charges, Thm. 1](https://arxiv.org/abs/2312.14148), [Quantum](https://doi.org/10.22331/q-2025-01-30-1615), treats finite-range charges. [Impurities, App. discussion of scattering on p. 30](https://arxiv.org/pdf/2611.18435#page=30), later preprint. See also [76Q sources](roomforlabels-protocol.md).
* The fully mixed, equal-size case is expected to overlap directly. Check the implication from replacement for one arbitrary memory state to transport on the accessible subspace. Search through indexed papers and public text only, no priority conclusion.

## Checks set before testing

Compare conventional unitary evolution, a reversible permutation of sharp levels and a literal exchange. Diagnose via normalized reference states, independent matrix elements, direct input-conditioned memory populations and a coherence test. Include degenerate and unequal spectra, unknown coherent states with missing support, a larger memory, broken conservation, imperfect hiding and a phase-modified exchange. Numerical tolerance $10^{-9}$. Energy units one fixed spacing. If the prediction survives, test a calibrated input label against the final memory with no conditioning. For 1,000 independent shots reject a joint exact model at one-sided .001 against 10% mismatch after allowing .01 total probability of apparatus error with independent .001 calibration risk. Seek power above .95. One test, other variants diagnostic, seed 76018. A finite precision version of the hypothesis will require a separate screen.

## Search log

~~~text
charged dual unitary gates theorem conserved single site solitons unitary circuits each charge swaps
site charges conservation dual unitary circuits must move solitons one-site operators Claeys Lamacraft 2025 2026
quantum channel replacer constant output minimal mixed environment energy preserving dilation must be swap spectrum
no hiding theorem mixed ancilla conserved charge transfer depolarizing channels energy conserving unitary minimum dimension
minimum bath dimension thermal replacement swap thermal operations perfect thermalization channel energy preserving coherent ancilla
characterization completely depolarizing quantum channels mixed ancilla unitary realization maximally mixed dual unitary
dual unitary gates arbitrary rectangular subspace partially dual unitary memory dimension different local spaces charge conservation
"dual-unitary" "charges" solitons symmetry arxiv Bertini 2024
"charged" "dual-unitary" arxiv dynamical charge fluctuations solitons one-site additive charges theorem
"dual-unitary" energy conservation "SWAP" charges operator infinite temperature Floquet conserved densities
arxiv perfect thermalization "swap" minimal thermal bath unitary energy conservation finite ancilla thermalization
arxiv dual unitary one way depolarizing channels perfect scrambler environment dimension completely depolarizing
arxiv "no-hiding" mixed states bleaching process mixed environment quantum information minimal dimension
arxiv conservation law quantum erasure entropy landauer swap erasure minimal ancillary dimension catalytic energy
arxiv "dual unitarity" "different" local dimensions biunitaries rectangular gates
"conservation" "solitons" charged dual-unitary one gate quantum channels theorem protected transport additive 2026
"Solitons" "dual-unitary" automatic propagation conserved densities one site proof additivity theorem generalized dual-unitary
arxiv unitary representation completely depolarizing channel ancilla maximally mixed "dual unitary" unistochastic channel duality
"no hiding" theorem Braunstein Pati mixed ancilla environment correlated reference
"energy" perfect erasure unitary swap quantum thermalization smallest bath energy spectra Landauer thermal operations replacement
"replacer channel" "energy-preserving" unitary bath dimension states
"minimum" "energy" "reservoir" replacement unitary swap thermal dimension bounds quantum homogenization
site:arxiv.org Braunstein Pati quantum information cannot be completely hidden in correlations theorem
site:arxiv.org Bertini Kos Prosen "Chaotic Dual-Unitary Circuits" conservation charge
site:arxiv.org "conservation" "dual-unitary" "solitons" 2026 current charge fluctuations dual unitarity results
~~~
