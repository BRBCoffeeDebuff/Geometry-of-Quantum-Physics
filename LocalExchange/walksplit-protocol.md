# 89L · Can a single local exchange probe a common scale in time proportional to the band size?

2 January 2027 UTC · [Source 404af263](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/404af263444328dd665117a4ad5352de6e1b84f8) · [Plan](../RESEARCH_PLAN.md)

## Target

Two finite rows of $d$ equally spaced frequencies with independent uniform input labels. A coupling moves one row up and the other down by a single step with the same angular rate on every allowed link. It stops at an independent time uniform in $[0,T]$, then both output labels are resolved. Does the mean squared energy imbalance of the two response functions bound their summed mean squared distance from lines of common slope, with a coefficient independent of $d$ when $T$ is proportional to $d$ in inverse link units? Is that order necessary? The aim is a calibration test with the actual transition kernel. Distinguish an engineered interaction, a wave-array simulation and a closed energy balance.

## Literature checkpoint

* [Nagaj, Appendix A.1, Eqs. A1–A12, Lemma 1](https://arxiv.org/pdf/0908.4219#page=14), [J. Math. Phys.](https://doi.org/10.1063/1.3384661), gives the same path, uniform wait, exact limiting kernel and a stronger stated $O(L/T)$ row convergence bound. This would imply linear time at fixed accuracy. Audit intermediate inequalities A10 and A11 at both spectral edges and in the bulk before invoking the result. Search for corrections and independent derivations found no conclusive resolution. Restrict comments to the accessible arXiv v3. Credit the linear-time claim and distinguish a sufficient bound from the full rate.
* [Godsil, Lemma 4.3](https://arxiv.org/pdf/1103.2578#page=8), public manuscript, gives the same adjacency-path average matrix. The Laplacian walk in Theorem 5.3 has different endpoints. [Richter, Lemma 4.1 and Theorem 4.2](https://arxiv.org/pdf/quant-ph/0609204#page=9), [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.76.042306), treats cycles and products. [Dhamapurkar and Deng, Theorems 0.1 and 0.3](https://arxiv.org/pdf/2309.16352#page=3), [Physica A](https://doi.org/10.1016/j.physa.2023.129252), revisit periodic geometries. Our sectors are open paths of unequal lengths with one common wait distribution.
* [Improvements to the Feynman–Kitaev clock, §4](https://arxiv.org/pdf/1712.07395#page=17), [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.97.062306), compare probability of reading a completed computation. [Frequency-domain walks, p. 2](https://arxiv.org/pdf/1911.04369#page=2), public manuscript, use driven phase modulation. That does not establish a closed opposite-step interaction. Compare [71O](twoledgers.md) on the time generator and energy and [89K](resplit.md) on the independent conditional resplit.
* Searched by walk, mixing kernel, measurement schedule, finite clocks, collision invariants, optical frequencies and energy conservation, including backward and forward references to Richter and Nagaj. Public versions and snippets. The audit cannot cover inaccessible corrections or all later citations. No claim of priority.

## Checks before calculation

Target a squared-imbalance coefficient at least $1/3$ times the summed fit error at a maximum wait of $8(d+1)$ link units. Check every sector by diagonalizing the real open path and integrating the actual propagator, compare to direct time stepping or matrix exponentials with separate quadrature refinement to $10^{-9}$ for small sizes. Compare full quadratic forms for $d=3,5,9,17,33,65$ plus held-out $26$, including fixed short waits, an oscillating residual, opposite slopes, an affine null, zero links, a broken link and a resolved two-site return. Test conservation of the time labels and the energy commutator independently. Check the known long-time kernel and uniform worst-row convergence on growing paths. Separate statistical design from deterministic tolerances. Record instrument assumptions, measurable error and resource cost.

## Search log

~~~text
site:arxiv.org "average mixing matrix" paths Godsil continuous quantum walk path endpoints reflection path exact theorem
site:arxiv.org mixing time continuous time quantum walk path time average finite time O(n) path uniform quantum sampling Richter spectral gap unitary Markov
site:arxiv.org finite time averages quantum walk path uniform spectral gap output distribution ballistic mixing time Markov average path line
site:arxiv.org continuous time quantum random walks path finite mixing time distribution average spectral gap tight path graph linear speed
site:arxiv.org quantum fast forwarding path measured quantum walk randomized time chain spectral gap uniform Markov relaxation finite time continuous
site:arxiv.org "average mixing matrix" "path" eigenvalues spectral gap continuous time measured walk mixing polynomial Chebyshev
site:arxiv.org quantum walk random measurement time transition probabilities Markov chain bound second eigenvalue path graph cycle spectral gap Richter mixing random time Hamiltonian
site:arxiv.org two truncated ladder energy preserving unitary hopping equal spacing excitation exchange tight binding quantum walk adjacent entanglement energy quantum equal sum uniform mixing
site:arxiv.org optical quantum frequency hopping synthetic dimensions single photon two photon correlated frequency bins exchange energy Hamiltonian simultaneous frequency conversion nearest neighbor
site:arxiv.org autonomous frequency exchange two fields energy conservation sum frequency bins two photons Bragg scattering tight binding uniform quantum walk
site:arxiv.org energy conserving unitaries gap collision operator quantum Kac model resonant transitions simultaneous conservation eigenvalues nearest neighbor
site:arxiv.org quantum walk transition kernel time averaged spectral gap Poincare inequality ballistic speedup path graphs
site:arxiv.org "Almost uniform sampling via quantum walks" "Richter" path continuous time mixing measured spectral sampling mixing conjecture
site:arxiv.org "Quantum speedup of classical mixing processes" conjecture proof lattice mixing time continuous time quantum walk spectral gap path torus
site:arxiv.org continuous time quantum walk mixing time on cycles path torus fastest finite average mixing O(n log n) Richter conjecture
site:arxiv.org time averaged quantum walk finite time path sampling distribution distance linear mixing quantum computation Nagaj Wocjan
site:arxiv.org continuous time quantum walks mixing time path graph history Hamiltonian average distribution path arbitrary initial clock Wocjan improving
site:arxiv.org "mixing" "quantum walks" linear time path finite average history state proof Childs Gosset Nagaj Wocjan clock
site:arxiv.org localized initial position continuous quantum walk path fast mixing finite time ballistic limit t/n Markov kernel
site:arxiv.org Markov chain measured unitary evolution quantum eigenvalue gap quantum enhanced MCMC continuous time random measurement time eigenvalue gap
site:arxiv.org "mixing time" "path" "Richter" quantum sampling acceleration measured quantum walk 2025 2026
site:arxiv.org "conjecture" "Richter" mixing quantum walk finite torus graph Chandrashekar cycle 2024
site:arxiv.org "continuous-time quantum walks" "mixing" time path graph finite chain line averaging improved 2026
site:arxiv.org "quantum walk on a line" "Nagaj" mixing time path Hamiltonian computer walking clock random time Feynman O(L)
site:arxiv.org "mixing" "Nagaj" continuous-time quantum walk on a finite line path Hamiltonian computer clock sampling uniform times log
site:arxiv.org quantum computation Feynman clock time average path probability linear time Bessel Jackson Nagaj universal Hamiltonian "mixing"
site:arxiv.org "Quantum walk mixing is faster" periodic faster lattice Richter mixing time 2026 spectral gap paths
site:arxiv.org "mixing" continuous quantum walk open chain finite path ergodicity quantum clock time averaged transition probabilities Fourier initial position
site:arxiv.org tight equilibration bounds quantum walk one dimensional chain local observables random time averaging continuous time quantum walks
"Quantum speedup" Richter path "continuous-time" arbitrarily long chain time average line spectral gap Markov sampling
site:arxiv.org "mixing" "finite line" Nagaj Aharonov  quantum walk mixing L log L clock Hamiltonian
site:arxiv.org "quantum walks" random time sampling mixing path continuous measured 2026 acceleration local walks linear
site:arxiv.org finite time quantum walk equilibration free electron tight binding path Poincare inequality time averaged observables spectral operator
"Nagaj" "mixing" "A10" quantum walks on a line Lemma 1 error bound L/T corrigendum Hamiltonians
"Nagaj" "mixing" convergence "line" quantum walks "error" railroad switch Fast Universal computation correction quantum walks time convergence average
site:arxiv.org "Nagaj" "mixing" error in the proof clock random time quantum walk line log correction
site:arxiv.org "Fast Universal Quantum Computation" "Lemma 1" mixing time quantum walk on line improvement errors time-averaged probability
"Fast Universal Quantum Computation with Railroad-switch" mixing bounds erratum corrections lemma line
site:arxiv.org quantum walks average mixing path continuous time variation distance linear O(L/T) log "path" position initial
site:arxiv.org continuous-time quantum walks Fourier transform total variation bound path graphs time average arbitrary initial vertex open boundaries line spectral gap improvement
site:arxiv.org "quantum walk" "line" "limiting distribution" Nagaj Lemma 1 clock Wocjan correction averaged
site:arxiv.org "mixing" "quantum walk on a line" "Nagaj" improved bound computation complexity time average initial state clock random
site:arxiv.org time average Hamiltonian line quantum walks mixing proof DCT total variation Aharonov O(L/T) energy gap
~~~
