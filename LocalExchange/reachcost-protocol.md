# 85K · Does smooth local travel reduce the reference budget even without a sharp propagation front?

2 January 2027 UTC · [Source b5f59ffe](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b5f59ffec0834d28f23b3cae852a588fd14c79fd) · [Plan](../RESEARCH_PLAN.md)

## Prior result and missing comparison

[85J](depthrows.md) solved the count-only circuit. [85H](occupiedrefs.md) and [85I](threemessages.md) treated physically separate receivers. Now permit a common period of passive signal propagation along a line followed by local reference measurements. Compare the coherent photon to the uniform site lottery and to a blank. Keep the reference independent of the choice, with mean photon budget $B$, and require local number symmetry at readout. Measure interaction time in units of inverse maximum neighbor coupling. Do not equate this to detection latency.

* [Perfect transfer speed limit](https://doi.org/10.1103/PhysRevA.74.030303) concerns end-to-end transfer on spin chains. [Propagation speed](https://doi.org/10.1007/s11005-021-01397-y) addresses Schrödinger propagation. [Ilyin et al., Eq. (1.1)](https://arxiv.org/pdf/1502.01572#page=1) recall the classical Carlson sequence inequality relating absolute sums, squared mass and a spatial second moment. These are prior ingredients. Use an elementary weighted version here.
* [Optical interferometry with quantum networks](https://doi.org/10.1103/PhysRevLett.123.070504) and [recent multi-parameter work, Thm. 1](https://arxiv.org/pdf/2609.10111#page=2) treat weak light estimation with ancillary resources. The target here is a single-launch probability difference under simultaneous travel-time and mean reference restrictions. Searched earlier and later propagation, control, interferometry and resource results, using public versions and selected abstracts. No priority claim.

## Fixed checks

Use tridiagonal time-dependent one-particle Hamiltonians in frequency units with bounded off-diagonal entries. Seek matching orders in time, number of sites and reference budget for bounded thermal background. Test time-independent uniform chains, disordered modulated chains and smooth controlled circuits on lines of several lengths, with a nonlocal generator as a broken control. Compare a full matrix integrator to a distinct unitary method, refine separately, check exact constructed output fractions at $10^{-8}$ or tighter. At $\eta=.6,\mu=.25$ give finite examples with and without reference light, a single preselected detector test, error sources and the comparator. Hold out an odd number of sites.

## Search log

~~~text
single particle finite speed bound commutator position tight binding operator norm maximal velocity propagation moment quantum walks lattice hopping occupancy
site:arxiv.org moments tight binding propagation wave packet commutator position velocity lattice bounds Abelian light cone group velocity ballistic expansion
site:arxiv.org optimal speed quantum state transfer one particle single excitation W state synthesis 1D bounded coupling shortest time nearest neighbor controlled chain
site:arxiv.org "discrete" Sobolev inequality sharp l1 l2 weighted sequences Carlson inequality integer lattice constants norm moment
site:arxiv.org "Carlson" inequality for series integer magnetic Sobolev sequence weighted moment sharp constant
site:arxiv.org "W state" time optimal nearest neighbor preparation single excitation local control quantum speed limits circuit
site:arxiv.org distributed optical interferometry lower bound time ancilla tradeoff quantum networks coherent collection telescope beam splitter Fisher photon limits phase references
site:arxiv.org "optical interferometry" "resource" coherent transport entanglement references telescope array baseline locality optical interferometry quantum light weak thermal
site:arxiv.org linear optics shallow depth "light cone" continuous propagation local lattice time-dependent interferometer Lieb-Robinson photons state transfer
Carlson inequality sum a_n squared 2 pi weighted series sharp point evaluation Fourier periodic magnetic Ilyin Laptev Loss Zelik
site:arxiv.org "Carlson" "Ilyin" series sharp constants multiplicative inequalities magnetism Fourier
site:arxiv.org "maximal speed" discrete Schrödinger equation propagation bound localization position commutator velocity operator time-dependent
site:arxiv.org "velocity operator" "tight binding" quantum walks ballistic transport bounds time commutator nearest neighbor norm
optical phased array single photon sensing spatial compression apertures finite coherence thermal noise aperture synthesis linear time evolution mixing detection depth bound
site:arxiv.org "Speed" "quantum state transfer" position observable gradient hopping operator commutator time dependent Kay
~~~
