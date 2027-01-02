# 91K · Does one harmonic clock spend phase speed efficiently?

2 January 2027 UTC · [Source 816e2737](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/816e2737238a88f08bad0a4e65e0e2c559fb439b) · [Plan](../RESEARCH_PLAN.md)

## What if all the phase programs are free?

[91J](manyflashes.md) prescribes equally spaced harmonics. Keep a common temporal envelope and require that every **pairwise** phase difference changes at no more than one cycle per time unit, also between flashes. Ask whether the harmonic optimum survives. Look for a universal lower bound on elapsed time, whether the bound can be attained as flashes get short, and an observable for imperfect records. Include a finite peak example. A continuum envelope and a sum of point masses are physically different controls.

## Prior results

* [Cui et al., Green Machine, public manuscript Fig. 1c](https://arxiv.org/pdf/2310.05889#page=2) use the established binary-phase Hadamard code and unitary optical receiver. [An earlier communication application](https://arxiv.org/abs/1711.02521) uses structured optical receivers. The code and readout are prior work. The issue here is the cost of getting from one column to the next under a continuous **relative** phase limit.
* [King and Mixon, July 2026 preprint, §1 and Theorem 2](https://arxiv.org/pdf/2607.15386#page=5) study length lower bounds for closed spherical design curves with normalized arclength. [Related later work](https://arxiv.org/abs/2611.01895) treats manifolds. Here the curve is open with arbitrary nonnegative exposure, and only its complex second matrix must match the identity after normalization. [91H](earliestcolor.md) and [91I](fastphase.md) give the binary overlap and phase-speed comparisons. Current searches covered signaling, speed limits, design curves and frame measures. I found no basis for claiming priority or for assuming conventional physics fails.

## Fixed comparison

Test 4 programs at pair speed one with common minimum on-time .60. Compare the shortest [harmonic](manyflashes.md) program allowed at this speed to a coded phase train with positive-duration illumination. Check lengths 2, 4, 8 and 16 with direct waveform overlaps, and held-out random paths and exposure measures. Include three labels, dark phase resets and a change in the speed convention. Optimize the lower-bound comparison kernel independently over discrete weights and refine the grid. Verify identities to $10^{-8}$ with quadrature and sampling treated separately. Seed 91011.

Primary short-window falsification control uses four coherent paths carrying the four programmed phases for one cycle total and a randomized static compensating phase taken from the same menu of times. Measure return to the equal superposition. Test the derived lower bound with 20000 independent launches at one-sided risk .005, .02 total adverse bias in probability, keeping all missed and ambiguous gates. Compare both single-photon and classical wave readout at the same settings. A phase jump across a dark gap is the deliberate violation.

## Search log

~~~text
orthogonal constant envelope phase modulation continuous phase signals orthogonal code minimum phase slew rate time bandwidth Walsh Hadamard orthogonal CPM
finite time unit modulus functions orthogonal phase coding derivative bounds minimum bandwidth orthogonal orthonormal unimodular Lipschitz functions Hadamard sequences
site:arxiv.org quantum speed limit m orthogonal states distinguishable continuous query phase oracle parallel discrimination minimum time Hadamard Walsh interferometer
orthogonal quantum frequency clock distinguishability phases Hadamard code pairwise Hamiltonian norm spectral range time optimal unambiguous discrimination phase sequence
site:arxiv.org Hadamard coded binary phase shift keying pulse position modulation green machine one photon coherent receiver Guha interferometer
site:arxiv.org completely distinguishable orthogonal states trajectory time bandwidth packing quantum speed limit Margolus orthogonal degrees minimum time
minimum length tight frame curve continuous isotropic measure projective space unit sphere curve visit orthogonal states minimum length Welch bound projective design
site:arxiv.org shortest curve through isotropic measure tight frame continuous t design curve sphere lower length 2 design orthogonal projective distance
site:arxiv.org curves mean quantum state maximally mixed orthogonalization time speed limit time averaged purity correlation quantum state path length
site:arxiv.org "curve" "isotropic measure" length unit sphere John decomposition shortest arc tight frame design lower bound length
"spherical design curves" lower length t 2 sphere linear dimension Ehler Gräf arc length positive quadrature curve shortest isotropic designs
quantum evolution time states "time-averaged" "orthogonal" time quantum clock quantum speed limit number distinct states purity Hilbert space Margolus Levitin classical bound
~~~
