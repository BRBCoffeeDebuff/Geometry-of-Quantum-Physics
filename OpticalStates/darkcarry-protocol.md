# 56E · Do two phase differences certify the whole optical qubit?

31 December 2026 UTC · [Source 0e213c8](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0e213c8c5402f0a23630a8021993df203527c7c7) · [Plan](../RESEARCH_PLAN.md)

## Smallest claim

Use the four superpositions and the fixed trace-preserving optical channel of [56D](seenblank.md). Pick one outgoing mode, possibly a calibrated linear combination. Keep the signs and relative angles of its mean quadratures. Measure the **mean** photon number emerging in that mode when the source is set to vacuum. Can its two field differences and the blank mean certify that the target really carries a vacuum and one-photon qubit with its phase coherence, uniformly over unknown dynamics and hidden records? What changes if the blank is counted only as nonempty or empty? Optimize the guarantee for a near-unit response. Distinguish delivery probability, fidelity of the joint output, average energy and information in the environment.

## Closest results and limits

* [Julsgaard and Mølmer, Eq. (20)](https://arxiv.org/pdf/1312.3655#page=5) ([PRA](https://doi.org/10.1103/PhysRevA.89.012333)) give average qubit fidelity in a Gaussian channel in terms of gain and noise. Here use an arbitrary channel. [Gaussian gate witnesses, Theorem 3](https://arxiv.org/pdf/1812.01968#page=4) ([QST](https://doi.org/10.1088/2058-9565/ac051a)) address average fidelity with a probe ensemble, with output energy and higher moments for finite sampling. [Bosonic benchmarking, Theorem 6](https://arxiv.org/pdf/1904.10682#page=13) ([NJP](https://doi.org/10.1088/1367-2630/ab2d3a)) is another average-fidelity witness.
* [Multimode process tomography, p. 1](https://arxiv.org/pdf/1403.0432) ([NJP](https://doi.org/10.1088/1367-2630/17/4/043063)) targets a Fock process tensor. [Memory readout experiment, p. 1](https://arxiv.org/pdf/1310.1228) ([PRL](https://doi.org/10.1103/PhysRevLett.112.033601)) compares counting and homodyne tomography. [December 2026 preprint, Theorems 4 and 5](https://arxiv.org/pdf/2612.07463#page=6) tests whether a target mode contributed to storage under imperfect locality. Successful delivery at the end need not locate the state earlier. This is a test of the output only.
* [Kretschmann, Schlingemann and Werner, Theorems 1 and 3](https://arxiv.org/pdf/quant-ph/0605009#page=6) give the standard information and disturbance relation through dilations. Treat decoupling given perfect transfer as prior. The step of interest is the optimal transfer certificate from a few **mean field** data in an unbounded space. See [56D's prior work](seenblank-protocol.md) on nonlinear-amplifier bounds. Search of public indexes and accessible papers, no priority claim.

## Test before fitting

Use fixed phases $0,\pi,\pi/2,3\pi/2$ relative to a separate oscillator. Keep every release. Compare ideal identity, attenuation, pure dephasing, false blank alarms, and a rare bright contamination with no photon cutoff. Test arbitrary finite isometries with an inaccessible register and analytic examples with unbounded photon number. Compute mean differences independently of the transfer formula, output on a reference-entangled input and information available to an environment. Vary numerical cutoff separately from physical energy. Use $10^{-8}$ deterministic tolerance. Include one prospective precision requirement and a conservative failure condition. The conventional comparator is a quantum channel on a single-rail qubit. Classical fields have no built-in conversion from an amplitude to these four superpositions or a number record.

## Queries

~~~text
1 single rail qubit channel certification vacuum one photon quadrature transfer process fidelity gain vacuum superpositions homodyne quantum memory
2 site:arxiv.org quantum memory single-rail fidelity vacuum single photon qubit quantum channel tomography transfer homodyne off diagonal coherence
3 site:arxiv.org certification quantum channel isometry few state input infinitesimal probes bosonic modes output first moments fidelity unit gain vacuum transfer homodyne
4 site:arxiv.org single photon quantum channel certification few homodyne measurements fidelity witnesses continuous variable fock state single rail photon mode
5 site:arxiv.org continuity of Stinespring dilation information disturbance theorem channel close to unitary KSW
6 site:arxiv.org geometric loss decoherence interference visibility distinguishability Englert environment which path fidelity experiment
7 site:arxiv.org optical quantum channels coherent state process tomography derivative transfer coefficients process tensor Fock representation homodyne quantum storage fidelity single rail
8 site:arxiv.org bosonic channels nondisturbing ground state stability vacuum quantum energy constraint approximate vacuum preserving quantum information coherent transfer single photon vacuum amplitude overlap
9 site:arxiv.org quantum continuous-variable channel verification energy threshold Fock-noise witness process certification 2026 fidelity quantum state transfer
10 site:arxiv.org quantum memory error bounds single-photon transfer phase-sensitive quantum interfaces first moments amplitude non-Gaussian fidelity single-rail qubits transfer efficiency
11 site:arxiv.org bosonic output quantum memory fidelity of qubit encoded vacuum one photon classical gain quadrature strong coherent probe Julsgaard Molmer
12 site:arxiv.org homodyne single rail qubit memory coherent conversion stored single photon vacuum optical parity tomography photon number coherences single mode
13 site:arxiv.org quantum benchmark optical single rail qubits vacuum fock single photon transmission channels gain quadratures non-Gaussian amplifiers photon number witness fidelity
14 Fidelity single-rail encoding vacuum photon quadratures general quantum channel few coherent probes certify transmission single-photon fidelity created from vacuum measurement
15 site:arxiv.org single rail qubit transfer environment leakage coherence without tomography quantum transduction low noise entanglement fidelity photon channel 2025 2026
16 site:arxiv.org robust bosonic channel certification few states homodyne observable correlation measurement output vacuum energy-constrained certification non-Gaussian photon transfer amplitude heralding
17 "quantum memory" "non-Gaussian" fidelity single-rail qubit "gain" channel moment Fock Julsgaard Mølmer 2026
18 site:arxiv.org quantum memory tomography "single-rail" atomic fidelity vacuum single photon entanglement interference single qubit beats channel 2026
19 site:arxiv.org certify bosonic channel Fock qubit target entanglement fidelity fe photon number phase single quadrature displacements quantum transduction single photon memory benchmarking fidelity leakage high energy tails
20 site:arxiv.org "quantum transduction" minimum fidelity coherent four superpositions shot noise transfer efficiency quantum channel gain average noise transducer conversion qubit state fidelity
21 site:arxiv.org capacity transduction efficiency added noise arbitrary non Gaussian unidirectional quantum transducers microwave receivers fidelity entanglement one photon single qubit
~~~
