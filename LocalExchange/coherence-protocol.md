# 63O · Do relative timestamps and passive delays exhaust the information in every measurement without a clock?

31 December 2026 UTC · [Source b29d8476](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b29d8476a1e43e0bc020c06553eccedc0f20db70) · [Plan](../RESEARCH_PLAN.md)

## What is prior

[63N](twobands.md) used the sums of occupied frequencies for a **pure** pulse. Try to replace them by the differences of frequencies with nonzero coherence, for scalar positive-frequency mixed pulses. Give each labeled pulse its own freely set delay and phase before counting. Only differences of arrival times can be used. Compare **equality of complete tables** across repeated trials with indistinguishability by every common-translation-invariant effect at a given number of copies. Separate this from equality of single-shot success rates. Try to recover the density operator up to time translation from three copies under a connectivity condition.

* [Jaming and Kolountzakis, Eqs. 2.3–2.4 and Lemma 2.1](https://nyjm.albany.edu/j/2003/9-12.pdf#page=5), NYJM 9, prove that scalar correlation phases have one common slope and a constant per component with additive constraints. This **is** the phase argument to adapt. [Kakarala, Theorem 2](https://arxiv.org/pdf/0902.0196#page=7), [JMIV](https://doi.org/10.1007/s10851-012-0330-6), treats compact groups and invertible Fourier coefficients. [Edidin and Satriano, Proposition 2.7 and Theorem 1.1](https://arxiv.org/pdf/2306.00155), [SIAM](https://doi.org/10.1137/23M1577808), discuss orbit recovery for band-limited functions on classical groups. [Functional multi-target detection](https://arxiv.org/abs/2605.31579), December 2026 preprint version, applies bispectrum inversion to another observation model.
* [Marvian and Spekkens before Proposition 1](https://arxiv.org/pdf/1312.0680#page=5), [PRA](https://doi.org/10.1103/PhysRevA.90.062110), distinguish coherence modes from populations. [63M](third-protocol.md) supplies the delayed measurement without compact-group averaging. Treat Weyl operator tomography, the von Neumann bicommutant theorem and separation of trace-class states by observables as standard.
* Remaining comparison concerns a physical measurement family, an operator-valued input, continuous noncompact time translations and a mixed-state example with connected frequency power. Public sources and citations were sampled, without a comprehensive forward search or priority claim.

## Predeclare the challenge

Use equal power across adjacent unit bands with a strictly positive frequency offset. Leave coherence between the lowest and highest bands, with relative sign $\pm$, randomizing interior bands independently of them. Compare a fully coherent filling. Use three and four bands, holding out five. Check all invariant effects by a discrete total-frequency decomposition against delay-only observations. For the continuous example use the [63N](twobands.md) cosine score with separation in widths equal to the number of bands minus one. Test zero contrast for too few returns, equality at touching supports, loss of one phase setting and breaking the zero-sum condition on timing weights. Compare positive-frequency lattice calculations and the continuous Fourier formulas within $10^{-8}$ when shifts align. Separately test informational rank with and without the complete local settings on a finite nonperiodic energy ladder.

For the three-band source score the cosine of the difference of two arrival times in width units, two relative signs, coherent and incoherently filled preparations, on 10,000 independent pairs per rate. Bound systematic mean error by 0.01. Reject any of four deviations above 0.06. All invalid events score zero. This tests the predicted difference between identical power spectra with and without interior coherences.

## Search log

~~~text
site:arxiv.org vector valued bispectrum orbit recovery multiplicity abelian representations almost complete invariants spherical harmonics generalized bispectrum phase recovery 2026
site:arxiv.org complete invariants translation group orbit recovery abelian group Fourier support bispectrum multiplicities compact group Kakarala generalized compact groups
site:arxiv.org multichannel signal recovery cross bispectrum multiple signals common shift continuous real line support gaps triple correlation vector-valued functions
site:arxiv.org quantum reference frames asymmetry invariant tomography many copies orbit separation symmetric measurements coherence superselection phase no reference frame unknown time
site:arxiv.org "modes of asymmetry" quantum states time translations frequency modes tensor products convolution tomography pure mixed energy coherence multiplicity 2026
site:arxiv.org reconstructing density matrix invariant measurement quantum reference frame orbit tomography group invariant multi copy quantum observables relative states
site:arxiv.org generalized higher order spectra moments stationary stochastic process finite vector shift invariant complete invariants translation functions separating orbits 2026
site:arxiv.org quantum phase retrieval temporal-mode tomography arrival-time differences two photon spectrograms relative clock temporal density matrix delayed interferometers multiple copies
"bispectrum" multi-reference alignment compact group orbit recovery heterogeneous vector valued signals multiplicity support frequency abelian group invariant separating degree energy
site:arxiv.org quantum state tomography group invariants multi-copy measurements orbit recovery invariant tensors phase time translations 2026
site:arxiv.org abelian compact groups "bispectrum" frequency marching complete invariants higher multiplicities orbit recovery support separated
site:arxiv.org phase retrieval tomography ambiguity function Weyl operators density matrix optical interferometry time frequency photon mixed density matrix phase space ambiguity interferometric method
site:arxiv.org density operator Weyl characteristic function continuous variables trace class inversion tomography optical time frequency 2026
site:arxiv.org "bispectrum" vector signals signal reconstruction multiple channels cross-bispectrum group representation invariants 2026
site:arxiv.org group testing quantum state symmetry "invariant measurements" group pure compact group tomography multiple copies asymmetry 2026
"The bispectrum as a source" Kakarala DOI 2012 Theorem 2
site:arxiv.org "Weyl operators" characteristic function trace class state unique continuous inversion tomography translation displacements quantum phase space Hilbert Schmidt
site:arxiv.org observables relative position commute translations von Neumann algebra generated momenta relative coordinates reference frames
site:arxiv.org photon time-frequency chronocyclic Wigner function ambiguity function interferometer measurement displaced spectral time operator frequency shift density photon tomography
~~~
