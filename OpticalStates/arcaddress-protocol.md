# 46N · Can two delay patterns test every path of a many-body receiver?

30 December 2026 UTC · [Source 1b87a84](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1b87a84580ed8767efbbfa204e4f7d1194d1ea79) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

[46L](threechecks-proof.md) and [46M](bothways-proof.md) use a bounded interior phase to constrain an optical memory with unknown capture and readout. Now distribute one fixed energy among $d$ named bodies and a possible unmonitored remainder. For each delay pattern a local generator is a known weighted sum of their commuting energies. Can a small number of optical comparisons imply all-or-nothing storage in the named body of **every** path, including all coherent combinations?

* [Quantum gate verification and its application in property testing, §I A and Eq. (1)](https://arxiv.org/pdf/1911.06855#page=2) ([Phys. Rev. Research](https://doi.org/10.1103/PhysRevResearch.2.023306)) uses the normalized Choi state. [Hofmann's complementary bases](https://doi.org/10.1103/PhysRevLett.94.160504) give a simpler substitute for verifying a known unitary on all inputs. [Recent high-dimensional channel certification](https://doi.org/10.1103/nvx7-1727) considers other trust structures. Those tests describe the **outside** operation. Use them as prior work.
* [Davidson and Kennedy, §2.3, Choquet boundary](https://arxiv.org/pdf/1608.02334#page=6) ([Adv. Math.](https://doi.org/10.1016/j.aim.2021.107774)) and [Arveson, Theorem 1.2](https://arxiv.org/pdf/0810.2751#page=2) give the wider setting of uniqueness under positive maps. [Sparse nonnegative super-resolution, Proposition 3 and Thm 4](https://arxiv.org/pdf/1804.01490#page=4) relates recovery to moments. The finite convex geometry needed here is elementary. A point strictly exposed among calibrated vectors cannot be obtained as a nontrivial mixture of them.
* Separating binary labels is a classical coding problem. Also checked spatial phase calibration, optical multipath tests, nonnegative unmixing, sensing and later verification work. Access includes abstracts and excerpts. No priority claim. The step to audit is the connection from external test fidelities through **unknown common recovery** to internal energy coordinates under two bounded local phase patterns. Do not assume equality of those coordinates from the outset.

## Frozen comparisons

1. Use a trusted reference entangled with the optical paths and three optical projections, baseline and two nonnegative profiles on the receivers. Compare an implementation with only ordinary optical inputs. Assume a sharp known energy cap, commuting energy fractions with sum at most one and no access to the profile choice except the specified phase. Try the two Cartesian projections of a quarter circle. Count real controls, phase precision, probe dimension and configurations separately. Compare with binary on or off profiles. Check the smallest dimension, odd sizes, hidden spill, degeneracies and loss of the cap.
2. Derive a finite error estimate and seek a near-indistinguishable false assignment as the number of modes grows. Test channels by propagating states and comparing with a separate convex reconstruction of calibrated coordinates. Use linear programming, an analytic example and deliberately incomplete profiles. Test $d=2,3,4,8$, hold out 5 and 17. Require $10^{-9}$ absolute agreement for resolved cases. Distinguish phase precision and statistical power.
3. Give one finite prospective contrast at $d=4$ for ideal routing versus a single interior path split equally between its neighbors. Use the coordinate with larger predicted gap, fixed before observing data, and all launches on the entangled probe. Assume absolute readout probability bias .0002 per device including all setting and mode errors. Use a threshold with independent binomial tails at most .01 per direction, or report failure. This two-model comparison does not certify universal storage. Compare direct path-specific interference with the full entangled test as a resource check.

## Queries

~~~text
1 quantum certification channel phase masks diagonal unitaries nondegenerate joint eigenvalues optical modes arbitrary dimension phase coding Choi tomography untrusted recovery
2 rigidity positive operator valued measures extremal joint numerical range commuting observables convex hull exposed points Korovkin finite set hyperrigidity quantum channel
3 multimode linear optics programmable phase shifts binary patterns characterization mode routing multiplexing interference quantum chip scalable calibration
4 site:arxiv.org hyperrigidity boundary representing measures finite sets vertices convex hull Choquet extreme points stochastic maps commuting normal operators Arveson Korovkin
5 site:arxiv.org quantum channel unitary Choi fidelity entangled single input projection verification multi-dimensional channels efficient process fidelity test
6 site:arxiv.org quantum optics certify multidimensional interference phase masks spatial light modulator phases Fourier multichannel verification Hadamard gates Walsh binary encoding
7 site:arxiv.org optical interferometer reconstruction classical tomography multimode two phase masks phase-shifting SLM characterisation channel verification phase tomography
8 site:arxiv.org unitary quantum operations unknown channels entanglement gate verification logical operators testing gates in quantum memory stabilizer checks parallel high dimension robustness
9 site:arxiv.org controlled energy local clocks covariant encoding transversality charge conservation quantum error correction generator spectral range approximate logical spatial phases
10 site:arxiv.org unitary gate verification entangled single input Choi test minimal settings unitary process fidelity Zhu Zhang bound random basis
11 site:arxiv.org Arveson hyperrigidity finite commutative Korovkin systems Choquet boundary extreme points convex hull identity measure finite dimensional operator systems
12 site:arxiv.org testing quantum circuits certification unitary channels without entanglement two complementary bases process fidelity Hofmann optimal settings gates
13 site:arxiv.org quantum system identification phases Hamiltonian generator observations after fixed quantum channels maximal spectral width QEC unknown decoder
14 site:arxiv.org minimal separating systems logarithm distinct rows tests binary subset group testing separating family Renyi Katona
15 site:arxiv.org geometric compressed sensing nonnegative sparse recovery convex hull extreme vertices moment curve polytope one sparse two measurements simplex
16 site:arxiv.org exposed points convex hull uniqueness compressed sensing nonnegative sparse support phase unmixing endmembers hyperspectral imaging simplex separability
17 site:arxiv.org diamond norm bound Choi fidelity dimension scaling unitary gate verification worst error coherent tomography orthogonal input projectors 2026
18 site:arxiv.org moment curve positive measurement sparse nonnegative vector extreme rays known sum Fuchs unique Donoho Tanner nonnegative sparse neighborly simplex
19 site:arxiv.org non-negative sparse measures exact recovery Chebyshev system minimum samples first two moments probability distribution variance zero single Dirac dimension
20 site:arxiv.org multiport phase mask classical unitary device verification input channel selective loss internal phases Hamiltonian robust information dimension 2026
21 site:arxiv.org separating systems minimal family ceil log2 binary Renyi Katona separating test cover
~~~
