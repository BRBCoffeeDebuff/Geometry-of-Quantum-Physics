# 66M · Can a fixed local Hamiltonian realize the finite phase test with positive outgoing energies?

31 December 2026 UTC · [Source 001fd084](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/001fd084da1f3b83a2fe42437d1cd98df57ca19e) · [Plan](../RESEARCH_PLAN.md)

## Screen

The ideal acceptance in [66L](fivefringe.md) uses sharp edges. Test existence of a stationary, local, finite scattering region between two positive-band leads that approximates that experiment. Require explicit bookkeeping for a stable material excitation. Identify what has been built into the contact. Estimate the effect of reading before the field has separated. Treat the leads as extended degrees of freedom. Local hopping on a lattice is not an exact relativistic light cone.

* [Chakrabarti, Fig. 2 and Eq. (8)](https://arxiv.org/pdf/cond-mat/0611211#page=4), [Physics Letters A](https://doi.org/10.1016/j.physleta.2007.02.044), studies side-coupled resonances in a discrete lattice. [Kim, Covaci and Marsiglio](https://doi.org/10.1103/PhysRevB.74.205120), [scattering and transmission near p. 4](https://arxiv.org/pdf/cond-mat/0604261#page=4), propagate lattice wave packets past impurities. Fano reflection and the stationary plane-wave calculation are known.
* [Wang et al., Eq. (10)](https://arxiv.org/pdf/1402.3389#page=3), [PRA](https://doi.org/10.1103/PhysRevA.89.053813), analyze control of single-photon frequency conversion. [Xu et al.](https://doi.org/10.1103/PhysRevA.96.053853) discuss multiple semi-infinite resonator leads. See also [66I's prior art](redexit-protocol.md). The different leads here are linked by a hop accompanied by the raising or lowering of a bit. This is a supplied energy conversion mechanism.
* Searches followed filter, routing and measurement literature through later single-photon work. Check a particular joint target of activation, unspent energy, phase contrast and settling time. No priority claim for scattering or mode sorting. The proposed Fourier delay sorter would introduce long propagation paths and separate conversion contacts. Test the smaller local scatterer first.

## Fixed settings

Use the [66L units and decision](fivefringe-protocol.md) with gap 2.25. An infinite nearest-neighbor lead on each side has hopping magnitude .25. The right band is $[0,1]$ in energy units and the left is shifted up by the gap. Crossing from left to right writes the mark and crossing back erases it. Attach two side states to the last left site at excess energies .611 and .811 with equal hopping .025. Input excess-energy bands are centered at $.011+j/5$ for $j=0,\dots,4$ with half-width .00005, identical cosine amplitudes vanishing at both edges. Phase settings remain referred to .20 turns. No fitted parameters.

Check the 66L calibration envelope directly and use a conservative late reading at a million delay steps after the nominal pulse center. Bound the error on population mathematically. Compare scattering from the joint site equations with elimination of the side states, and integration of the transmitted probability with integrated probability current. Use tolerance $10^{-8}$ and retain grid refinements separately. Remove both side states, move their energies, and broaden the bands as controls. Seed 66013 for illustrative counts. This is a feasibility check of the same decision, with no new rejection rule.

## Search log

~~~text
site:arxiv.org frequency bin demultiplexing Fourier transform optical delay lines DFT 5 arrayed waveguide grating transfer functions discrete Fourier frequencies single photon
site:arxiv.org single photon frequency sorter Hadamard delayed replicas passive frequency comb time bin discrimination Mach Zehnder optical interleaver finite impulse
site:arxiv.org Raman scattering frequency threshold outgoing photon ground metastable energy positive frequency causal Markov approximation breakdown near threshold group velocity
site:arxiv.org "frequency conversion" passive time independent Raman atom scattering single photon lambda band edge channel impedance threshold tight binding exact
site:arxiv.org "energy conservation" "single photon" frequency conversion photonic tight-binding lattice lambda three level emitter quantum frequency router waveguide cosine band
site:arxiv.org Fano resonance one dimensional tight binding local side coupled discrete levels multiple levels transmission identical defects zero single photon scattering formula
site:arxiv.org "frequency conversion" two semi-infinite coupled resonator waveguides unequal frequencies photon routing wideband perfect match three-level Raman frequency shift lattice
site:arxiv.org broadband perfect single photon quantum router arbitrary wavelength coupled resonator waveguides two semi infinite exact transfer hopping Lambda
site:arxiv.org clock Hamiltonian propagation on line perfect transmission applying unitary Feynman clock scattering quantum computation tight binding wavepacket
site:arxiv.org wavepacket ballistic tight binding propagation speed bounds position derivative scattering error single photon finite time discrete quantum walks
site:arxiv.org "wave packets" scattering lattice wave guide transmission finite time errors integral probability current stationary phase Fourier bound site Childs scattering graph
site:arxiv.org "Fano" "side-coupled" multiple defects discrete tight binding perfect reflection transmission formula Fano Anderson chain resonances
site:arxiv.org single photon perfect transmission two bands quantum router hopping coupled resonator waveguides shifted lattice scattering lambda 2025 2026
site:arxiv.org energy conserving lifted unitary work weight translation Hamiltonian battery coherence hopping autonomous measurement excitation storage shift operator
~~~
