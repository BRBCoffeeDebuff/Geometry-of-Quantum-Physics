# 48L · Can changing a delay phase expose every hidden second photon at one output?

30 December 2026 UTC · [Source bc50097](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/bc50097d510e9b4bdea2ff867f14ee05eb5c9142) · [Plan](../RESEARCH_PLAN.md)

## Problem

Use [48K's pulse](collectone-proof.md) with $M\ge2$ consecutive times, the unused port in vacuum, one retained output including both end bins, the other port inaccessible. Choose a phase for the delayed copy independently of the state on each trial. Ask for the largest guaranteed probability of counting **two or more** whenever there are at least two incident photons. Allow arbitrary temporal entanglement. Find the fewest phases giving the optimum, and compare other states of polarization and a limited number of detectors. Retain the physical distinction between one output being empty and a device registering one count when two arrive. The candidate settings are three equally spaced phases with equal weights.

## Literature scope

* [Legero et al., Eq. (22)](https://doi.org/10.1007/s00340-003-1337-x), [two temporally separated photons, Fig. 1](https://doi.org/10.1038/srep34805) and [interferometric noise](https://doi.org/10.1103/PhysRevA.104.053704) calculate interference and two-photon probabilities with specified photon inputs. [Single photon benchmarking, Eq. (23)](https://doi.org/10.22331/q-2022-12-13-875) and [rigorous photon statistics bounds](https://doi.org/10.1364/OE.27.005297) constrain sources from detected events. The [previous screen](collectone-protocol.md) covers one fixed collection map.
* Credit beam splitter interference, harmonic averaging and the spectrum of a finite path. The remaining question is the optimized one-port floor at finite length against arbitrary states, allowing the input to exploit the published phase distribution. Search results included related timing and optical instrumentation papers. No evaluation of communication security. Selected passages and citation traces, no assertion of novelty.

## Tests

Take $M=8$, identify the least visible state by direct diagonalization and propagate it through the full two-port device independently. Compare one setting, two opposite phases, a perturbed three-setting choice and a continuous average. Check $M=2,3,5,12$, extra labels, loss, and an input that knows the chosen phase in advance. Check identities to $10^{-8}$. Blindly compare a pure single source with states supported entirely on two or more, registered number response efficiency per photon at least .90, overall bias .002, risks .01. Compute a second design with a further balanced splitter and two threshold detectors as a replacement.

## Queries

~~~text
1 phase randomized unbalanced Mach Zehnder interferometer hidden multiphoton pairs time bins detection coincidence photon number witness arbitrary input same output Franson time energy
2 site:arxiv.org unbalanced Mach-Zehnder delayed interferometer phase randomization arbitrary temporal two photon state coincidence one output detector phase settings security detector efficiency POVM double click
3 site:arxiv.org multiphoton filtering using phase randomized delay line interferometer multi mode temporal phase shifts time bin energy one port monitoring clicks correlation temporal wave two-photon witness
4 site:arxiv.org benchmark single photon purity multiple modes auto correlation bound number photons two click independent loss mode effects Sekatski temporal multiplexed time-bin detectors
5 site:arxiv.org delayed Mach-Zehnder interferometer quantum key distribution lower bound multi-photon detection threshold two-photon time slots phase differences double clicks phase error
6 site:arxiv.org extreme eigenvalues second quantization symmetric tensor product path graphs numerical range adjacency operator magnetic flux two bosons hopping bounds entanglement
7 site:arxiv.org DPS QKD time bin detector delay monitoring double click one photon phase measurement shifts two photon interference detection probability untrusted input
8 site:arxiv.org interferometric phase measurement time bin phase encoding BB84 security arbitrary multimode Fock states probability cross clicks single photon subspace weight lower bound passive interferometer
9 site:arxiv.org Mach Zehnder time bin QKD threshold detectors imbalance linear optics photon number flag state lower bound phase encoding 3 phase settings
10 site:arxiv.org quantum delayed interferometer one output fourth order two photons sum frequencies anti bunching time energy entangled pairs single detector cancellation interferogram HOM Franson
11 site:arxiv.org one port Mach Zehnder time delay photon bunching arbitrary spectrum double clicks phase averaged Hong Ou Mandel two temporally entangled photons
12 site:arxiv.org multiport photonic interference average over phase trine equidistant three phases harmonic isolation Fourier Mach Zehnder coherent heterogeneous input bosons
13 site:arxiv.org Hanbury Brown Twiss single port splitter loss thresholds photon statistics certification arbitrary number quantum non Gaussianity mode dependent efficiencies autocorrelation benchmark
14 site:arxiv.org eigenvalues of adjacency matrix direct tensor product path graph finite square diagonal chains bosonic hopping sum temporal walk
~~~
