# 54H · Can an exactly recovered qubit sometimes emit nothing?

30 December 2026 UTC · [Source de395e6](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/de395e686032eb12789b7294a1480cf395731fdb) · [Plan](../RESEARCH_PLAN.md)

## Claim under test

Replace the [sharp energy input of 54G](solelight.md) by an arbitrary known pure state on a finite nondegenerate ladder. Retain a degenerate unknown input of dimension $d\ge2$, initial optical vacuum, equal frequencies, exact energy conservation, fixed final blank, no other encoding degrees of freedom, unrestricted optical decoding without the store, and exact recovery of entanglement. Investigate (i) pure optical output, (ii) mixed light entangled with a spent store, (iii) whether even the average payment can fall below one step, and (iv) whether the initial and final energy distributions can characterize feasibility without phase tomography. Seek a tiny counterexample with two adjacent occupied source levels, two modes and at most two photons. Keep the mean and the individual outcomes separate.

## Closest results

* [Nayak and Sen, Theorem 2.1](https://arxiv.org/pdf/quant-ph/0605041#page=3), manuscript checked, characterize reversible quantum channels by adjoining a possibly mixed ancilla then applying an isometry. [Knill and Laflamme, Theorem 3.2](https://arxiv.org/pdf/quant-ph/9604034#page=13), [published](https://doi.org/10.1103/PhysRevLett.84.2525), imply a constant complementary output. These do not constrain how that ancilla and the optical number decompose with a particular conserving battery.
* [Marvian and Spekkens, characteristic functions](https://arxiv.org/abs/1104.0018), [published](https://doi.org/10.1088/1367-2630/15/3/033001), and [Ding, Hu and Fan, Theorem 1](https://arxiv.org/pdf/2007.06247#page=2), [published](https://doi.org/10.1103/PhysRevA.103.022403), distinguish pure products from correlations in related resource problems. The store here can be consumed. It is not a catalyst. [Communication without a phase reference](https://arxiv.org/abs/2010.11974) and [the previous screen](solelight-protocol.md) address sector encodings. Perfect recovery now permits a decoder using an independent coherent reference.
* Search included quantum codes, reversible channels, energy conservation and asymmetric resources. Finite searches cannot establish originality. Compare any order condition against ordinary probability couplings and count the assumed degrees of freedom. No claim of a new information law.

For the order comparison see [Strassen, Theorem 11](https://doi.org/10.1214/aoms/1177700153) and [Soo and Wilkens, p. 12](https://arxiv.org/pdf/1702.05168#page=12). The follow-up query was "site:arxiv.org Strassen theorem stochastic order monotone coupling equivalence CDF discrete first order domination quantile proof". This is the familiar monotone coupling criterion.

## Checks

Compare exact export with the pre-existing one-photon solution. Test a correlation-based construction by completing a unitary on each total energy and propagating an entangled pair from the store amplitudes. Independently invert the encoding with a light-only channel. Check coherences of the complementary output as well as its number distribution. Try destroying phase in the store and averaging the receiver reference. For any energy-order criterion compare with an independent linear program and random small marginals including zeros. Require equalities to $10^{-10}$ and feasibility checks to $10^{-8}$. Hold out larger dimensions and sparse state supports. Specify a prospective finite statistical distinction and identify what becomes unobservable if store energy is measured prematurely.

## Queries

~~~text
1 energy conserving quantum encoding exact quantum erasure correction qubit vacuum mixed photon number battery initially coherent decoupled environment exact channel masking energy reference frames
2 quantum information hiding correlation energy conserving reversible channel with catalytic coherence battery output entangled consumes coherence exact finite correlation assistance reference frames photon cost
3 site:arxiv.org general reversible quantum channel mixed environment Knill Laflamme orthogonal isometries energy preserving state transfer exact bosonic codes mixed state quantum masking private subsystem
4 site:arxiv.org correlated catalyst coherence decoupling battery coherent work extraction quantum asymmetry no broadcasting finite energy unitary pure output mixed charges strong symmetry
5 site:arxiv.org quantum error correction code vacuum number average bosonic lowest average energy single loss exact first moment fixed energy compression two dimensional subspace
6 site:arxiv.org quantum battery coherence energy conserving isometries hidden mark single-rail qubit dual rail energy minimization exact quantum communication number variance first moment degenerate eigenstates
7 site:arxiv.org reversible quantum operations mixed state ancilla isometric encoding orthogonal dimension theorem Nayak Sen reversible quantum operation stochastic isometries
8 site:arxiv.org correlated quantum coherence catalytic no broadcasting asymmetry finite dimensions pure mixed output covariant transformations operational Yadin Lostaglio
9 site:arxiv.org bosonic code logical zero superposition vacuum two photons one photon amplitude photon number parity code qubit spin phase damping binomial code no losses average number
10 site:arxiv.org quantum masking exact erasure no hiding theorem subspace information in correlations Bell entanglement environment unitary reversible encodings
11 site:arxiv.org energy constrained passive states compression average photon number exact transfer code energy preserving code degeneracy expectation scalar operator Knill Laflamme bosonic binomial codes minimal photon
12 site:arxiv.org quantum communication no shared phase reference average photon number single qubit secret key fixed phase channel noiseless subsystem classical capacity resource coherent pulse
13 site:arxiv.org charge conserving quantum encoders no-information leakage exact lowest energy expectation conserved quantities reversible quantum operation masking sum rules angular momentum reference frame mean bound vacuum
14 site:arxiv.org photon probability vacuum bound energy conserving isometry perfect channel battery charge superselection no hiding exact residue asymmetry repeated quantum coherence finite battery CPTP
15 site:arxiv.org energy conserving coding perfectly decodable messages identical battery output vacuum population degenerate sectors exact code asymmetry deviations photon number quantum energy information equal marginals table
~~~
