# 53P · Which clock must a switch supply to reproduce its gate and spectrum?

30 December 2026 UTC · [Source 6f6177b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/6f6177b22c5a8b2d8a2d1956b23db99da43af43e) · [Plan](../RESEARCH_PLAN.md)

## Question

Replace the prescribed drive in [53O](spectralprice.md) by energy-conserving coupling to a ladder in a quantum state. Input light occupies one frequency and one path. Specify the full path-resolved frequency probabilities and the [middle gate](switchgate-proof.md) in the second path. Use a finite set of outgoing tones to avoid a hidden infinite source of energy. Compare (i) a driver that effects the same amplitude shifts at every available energy and (ii) arbitrary energy-dependent dynamics with the same input and readouts. A trusted timing reference is available at readout, isolated until the light leaves. Can a finite coherent driver distinguish these hypotheses, and can a different implementation fake the same two observations with less coherence? No repeatability or catalyst return unless separately tested.

## Screen

* [Åberg, Eq. 1](https://arxiv.org/pdf/1304.1060#page=2), [published](https://doi.org/10.1103/PhysRevLett.113.150402) gives the shift construction. [Berry and Wiseman, Eqs. 9–10](https://arxiv.org/pdf/quant-ph/0009117#page=2), [published](https://doi.org/10.1103/PhysRevLett.85.5098) give the sine state. See [battery-assisted qubit gates, Appendix D](https://arxiv.org/pdf/2506.11855#page=16), preprint, for a related finite battery metric.
* [Lostaglio et al., Eqs. 4–6](https://arxiv.org/pdf/1410.4572#page=3), [published](https://doi.org/10.1103/PhysRevX.5.021001), give the mode restriction. [Gour and Spekkens, Lemma 2 and Theorem 3](https://arxiv.org/pdf/0711.0043#page=5), [published](https://doi.org/10.1088/1367-2630/10/3/033023) treat invariant operations and pure conversions. [Agler decomposition, Theorem 2](https://arxiv.org/pdf/1609.06068#page=2), [published](https://doi.org/10.23919/ACC.2017.7963462), factors sparse positive matrices on chordal graphs. These tools are established.
* Recent adjacent comparisons include [phase-locked amplification, Eqs. 2–4](https://arxiv.org/pdf/2606.20306#page=2), [journal DOI](https://doi.org/10.1088/1367-2630/aeb4e6), and [autonomous pump work, §III](https://arxiv.org/abs/2608.00638), [journal DOI](https://doi.org/10.1103/p981-hg24), the latter inspected for scope. Selective citation coverage. The remaining application concerns simultaneous diagonal data and a gate of the specified switch, with adjustable versus identical energy blocks.

## Tests

Try a two-tone example and a finite approximation to the 53M trial, keeping signed orders $-4$ through 4 and normalizing once across paths as a new preparation target. Report any omitted mass. Apply the same gates without conditioning or renormalizing observed trials. Compare with classical random drive phase and direct coherent propagation. Try the extremes of one, two and many consecutive occupied initial ladder levels. If two fail, try a short larger window. Construct actual joint states with conserved energy and partial trace independently. Check support, norms, all spectral bins and middle reading within $10^{-10}$, plus a held-out second temporal harmonic. Compare each bound to the ideal programmed gate and the 53N tolerance. Preserve quantitative failures.

## Queries

~~~text
1 quantum energy preserving frequency converter finite drive coherence battery shift sideband photon energy modulation phase clock catalytic coherence
2 site:arxiv.org catalytic coherence Aberg energy conserving shift dilation ladder battery implements unitary exact reservoir coherence
3 site:arxiv.org energy conserving unitary finite battery energy number support optimal sine state coherent control gate fidelity resource conversion phase reference
4 site:arxiv.org optimal clock state sine maximum phase sharpness cos pi Pegg Barnett Berry Wiseman reference quantum information phase
5 site:arxiv.org quantum coherence modes shift co-variance thermo-dynamics unspeakable coherence transfer Marvian Spekkens Lostaglio mode asymmetry
6 site:arxiv.org sidebands optical electro optic modulator quantized microwave drive photon statistics phase coherence entanglement reduced state frequency comb
7 site:arxiv.org electron light interaction PINEM photon coherent number state sidebands same spectrum energy coherence time resolved phase reference attosecond
8 site:arxiv.org 2026 finite quantum battery coherence precision implementing unitaries battery state shift operator energy constrained reference frames
9 site:arxiv.org finite size quantum reference frame U1 shift sine state phase clock average fidelity Berry Bužek energy conserving catalytic coherent battery quantum computing 2026
10 site:arxiv.org 'sine state' energy conserving quantum batteries Chiribella quantum resource implement unitary gates
11 site:arxiv.org time-energy entanglement quantized drive frequency comb reduced coherence battery tridiagonal phase contrast in electro optical quantum modulation
12 site:arxiv.org PINEM free electron interaction coherent versus Fock phase lost electronic density matrix coherence fluctuating field spectrum
13 site:arxiv.org energy-preserving operations tight bounds visibility coherence resource shift battery symmetric conversion probability distributions finite coherence clock
14 site:arxiv.org maximum nearest neighbor coherence fixed diagonal banded matrix positive semidefinite chordal decomposition tridiagonal energy coherence modes reference frame clock
15 site:arxiv.org decomposition positive semidefinite banded chordal graph theorem Agler Helton McCullough Rodman positive matrices sum cliques
16 site:arxiv.org banded density matrices quantum coherence width coherence rank energy gaps limited time translational asymmetry pure state conversion convolution U(1) Gour Spekkens
17 site:arxiv.org state conversion coherence number d energy quantum phase battery finite support tridiagonal nearest neighbor coherence matching bipartite probability optimal
18 site:arxiv.org chordal decomposition 'Agler' chordal positive semidefinite sparse matrices sum cliques theorem sparse semidefinite programming Zheng
19 site:arxiv.org quantum reference frames U1 pure state conversions gapless Gour Spekkens shift probability distribution theorem 2008
20 site:arxiv.org saturation maximum coherence Hermitian state given diagonal tridiagonal witness dimension time energy Franson entanglement visibility certifying Schmidt number adjacent bins
~~~
