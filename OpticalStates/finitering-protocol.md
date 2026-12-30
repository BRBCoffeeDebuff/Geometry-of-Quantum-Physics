# 48G · Does the area rule survive a finite optical store?

30 December 2026 UTC · [Source f7cfa8a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f7cfa8aab127766ed4d85ce050f4940288fa5cba) · [Plan](../RESEARCH_PLAN.md)

## Single change in the controlled interaction

Start from the three-path return in [48F](turnmemory-proof.md). Replace the inaccessible displaced oscillator by two inaccessible modes of equal frequency with fixed **joint** excitation $N=2j$. One mode can give energy to the other. The three controlled alternatives are identity and two passive mixers, $U=\exp(-iaJ_y/\sqrt j)$ and $V=\exp(ibJ_x/\sqrt j)$ for Schwinger spin operators. This compares the mark left behind a boundary. It does not claim the earlier external cancellation stage has been built from these two modes. Allow any joint preparation with a retained partner independent of the path, the same message restriction as 48F and path-controlled unitary feedback. No other access, name all resource inputs. The ordinary calculation adds all three output vectors, squares their norm and divides by nine.

**Primary question.** At $a=b=\sqrt\pi$ does a qubit still suffice for perfect correction? Separate exact recovery at finite $N$ from error tending to zero with increasing $N$. Challenge the assumption that the reference contains nearly all the energy by trying a planar squeezed state near equal occupation. Calculate the actual receiver gain separately. Seek a finite dimension bound using the common rotation invariants.

## Literature

* [Ortiz-Gutiérrez et al., §3.5 Eq. (19)](https://doi.org/10.1016/j.optcom.2017.04.011) identify beam splitting with a controlled angular momentum rotation. [Sharma and Wilde, Eq. (16)](https://doi.org/10.1103/PhysRevResearch.2.013126) compare ideal displacements with a coherent environment and a beam splitter. [Guţă and Kahn, Proposition 5.1](https://doi.org/10.1103/PhysRevA.73.052108) give a local high-spin oscillator approximation. None implies uniform convergence over arbitrary input latitudes.
* [Junge, Kim and Kribs, Theorem 3.2](https://doi.org/10.1063/1.1824213) and [Choi and Kribs](https://doi.org/10.1103/PhysRevLett.96.050501) give fixed-point and noise commutant methods. [Aharonov et al., §2](https://doi.org/10.1109/FOCS.2014.34) use quantum expanders to test maximal entanglement with paired conjugate operations. Credit these methods, Schur's lemma and the known shared-pair invariance. The two correction matrices here can be arbitrary and smaller than the inaccessible system.
* [He et al., §III and Eqs. (3.8)–(3.9)](https://doi.org/10.1103/PhysRevA.84.022107) obtain planar squeezed states with a small variance sum and a broadened perpendicular projection. This is the key alternative to a strong reference. Test it directly for finite rotations. The [prior erasure screen](turnmemory-protocol.md) covers message cost. Selected passages, related papers and preprints were checked. No claim of priority for an application to three paths.

## Registered checks

Compare direct spin propagation with the symmetric tensor power of the two-port matrix at small sizes. Check fixed-total and signs, a single filled store, a maximally entangled shared state, equal mean occupations with and without squeezing, a rotation degeneracy, and hidden cases $N=3,7,17$. Require $10^{-8}$ agreement on finite identities. Compute a quantitative lower bound on misses at small dimension. For one numerical experimental design use $N=3$, message at most two levels against a full partner. Bound all biases by .001 and fix risks .01 for the all-start return count. Larger systems test scaling and are separate theoretical controls.

## Queries

~~~text
1 finite local oscillator quantum energy conservation coherent displacement beam splitter effective unitary approximation diamond norm number conserving reference frame
2 site:arxiv.org finite spin displacement Heisenberg Weyl SU(2) contraction oscillator limit coherent displacement number conserving reference mode spin coherent states Holstein Primakoff
3 site:arxiv.org SU(2) two-mode beam splitter Fock fixed total number Schwinger rotation passive optical transformations spin irreducible representation
4 site:arxiv.org finite dimensional memory perfect erasure controlled unitaries common invariant subspace quantum error correction noiseless subsystems fixed point commutant environment assisted entanglement
5 site:arxiv.org generalized purification entanglement fidelity simultaneous unitaries Uhlmann environment controlled unitaries decoherence-free subspace interaction algebra irreducible Kraus
6 site:arxiv.org classical limit high spin coherent state phase shift approximating oscillator quantum information local asymptotic normality LAN rotations oscillator trace norm coherent states
7 site:arxiv.org quantum optical displacement channel approximating beam splitters Sharma Wilde energy-constrained diamond displacement gate
8 site:arxiv.org SU(2) quantum optical interferometer Yurke fixed number particles passive beam splitter rotation generators phase reference Schwinger representation N+1
9 site:arxiv.org finite SU(2) rotational group closure irrational pi rotations universality gates Boykin generators dense even finite subgroups
10 site:arxiv.org fixed points quantum operations unital commutant noiseless subsystem Kraus fixed point Kribs unital
11 site:arxiv.org controlled unitaries quantum erasure incomplete recovery environment assisted measurement commutant channel purity multipath distinguishability record memory
12 site:arxiv.org coherent states SU(2) holographic quantum reference contraction spins oscillator approximation Heisenberg Holstein Primakoff generalized displacement phase reference local asymptotic normality fixed spin
13 site:arxiv.org planar spin squeezing lower bound He Drummond Reid uncertainty relations sum variances new results phase plane qubit interferometry exact asymptotics
14 site:arxiv.org noncommuting small rotations spin approximation oscillator commutators spin planar quantum reference nearly invariant under two rotations uncertainty unitary variance spin coherent IN group contraction
15 site:arxiv.org SU(2) quantum Fisher information displacement joint phases spin squeezing contraction finite energy reference Weyl relations spin coherent quantum reference frame uncertainty
16 site:arxiv.org quantum expanders entanglement testers unitary word maximally entangled state test dimension spectral gap Harrow Montanaro bound Schmidt rank
17 site:arxiv.org fidelity squared less than quantum affinity Tr square roots density matrices Audenaert fidelity inequality Pirandola
18 site:arxiv.org Schwinger spins preparation two unitary entanglement witness spectral gap Bell phase rotations collective random unitary N dimensional self test entanglement expander measurement
19 site:arxiv.org quantum expanders "maximally entangled state" Aharonov Harrow testing maximally entangled state distributed communication EPR
20 site:arxiv.org simultaneous unitary invariance maximally entangled states test quantum expander EPR Harrow communication complexity spread
~~~
