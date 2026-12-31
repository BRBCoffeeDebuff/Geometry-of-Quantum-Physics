# 46V · Does one sufficiently short exposure fix the circular array?

30 December 2026 UTC · [Source 1ab5c60](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1ab5c60414a8d352982d8321911493566b172d1b) · [Plan](../RESEARCH_PLAN.md)

## Prior work

Keep the two equally spaced nonnegative quarter-circle profiles of [46U](anchorpaths-proof.md) and a uniform mean cap. Vary their common angle $q>0$. Distinguish a design with one predetermined duration from tests of the **same** isometry for a family of durations tending to zero. Allow spectra without a known ceiling.

* [Chefles, Jozsa and Winter, Lemma 2 and Theorem 2](https://arxiv.org/pdf/quant-ph/0307227#page=3) ([IJQI](https://doi.org/10.1142/S0219749904000031)) give the Gram matrix criterion for compatible state transformations. [Coherent control of quantum channels](https://doi.org/10.22331/q-2020-09-24-333) distinguishes operations that have the same channel under ordinary access. This is relevant to a hidden output shared by several phase settings.
* [Winter, Theorem 6](https://arxiv.org/pdf/1712.10267#page=7) gives energy-constrained continuity of a fixed grounded Hamiltonian group. [Becker et al., Theorems 1–2](https://arxiv.org/pdf/2006.06659#page=3) ([PRL](https://doi.org/10.1103/PhysRevLett.126.190504)) treat discrimination and speed. A continuity bound on unitary channels does not establish uniform differentiability across unknown energy distributions. [46R](averageclock-proof.md) already records the extreme tail problem for one bypass.
* Screened short time Hamiltonian learning, covariance and dephasing representations, unbounded generators and recent optical certification. Some access limited to excerpts or preprints. The comparison concerns mean-preserving **simultaneous** false channels on two spatial profiles, and what additional information from changing duration actually forces. No claim of priority.

## Comparison

1. Attempt to break the two circular tests for every predetermined $0<q\le\pi/2$ using a single fixed array size. Try common phase fluctuations with rare large levels, preserving all correlations necessary for one decoder. Give explicit spectra or a class for which shortening provably works. Allow completely unmonitored spill but include it in total energy. Check the pointwise limit on one device with finite first moment. Attempt to infer both location and total in that limit. Compare finite readout tolerance. State which quantities are uniform over devices.
2. Propagate small blocks directly and compare with Gram identities. Check half, quarter, .25 and .01 radians and held-out .001 and .37. Retune nothing in the second exposure of each device. Test finite and missing high levels, distinct phase offsets and a broken decoder. Use absolute $10^{-9}$ on state-vector identities. Avoid deriving general claims from finite grids.
3. For a device matched to the quarter turn, expose it with a half-strength repeat and compare ideal Choi return with that device alone. Assume .0002 probability bias and .01 maximum binomial errors per direction. If the separation fails report the required precision. Distinguish energy scale calibration from a prediction of a universal action unit.

## Queries

~~~text
1 mean energy and unitary channel inference hidden energy cost short duration positive generator finite phase exposure optical phase masks correlation cone quantum inverse scattering
2 site:arxiv.org unitary gates Choi fidelity infinitesimal covariance charge conservation approximate Eastin Knill local transformation small time Hamiltonian generator estimate
3 site:arxiv.org Hamiltonian learning short time controlled evolution moment error variance energy constrained diamond continuity unbounded operators generator derivative energy bounded only first moment
4 site:arxiv.org phase response shortest duration channel indistinguishable shared Gram state transformation diagonal quantum operation environment Stinespring coherent state transitions Gram matrix general quantum inputs
5 site:arxiv.org speed limit spectral measure average energy unitary trace autocorrelation positive time non-commuting perturbations approximate stability overlapping Hamiltonians energy bandwidth 2026
6 site:arxiv.org almost multiplicative channel approximate representations common unitary generator positive costs finite dimension hyperrigidity moment stability operator semigroup
7 site:arxiv.org inverse phase modulation optical measurement two unknown common phases energy constrained product unitary gate loss unital dephasing tomography hidden apparatus
8 site:arxiv.org Lindblad operators dephasing representations phase exponential Gram covariance Gaussian generator coherent measurements finite time isometric embedding real cone conditionally positive maps
9 site:arxiv.org quantum simulation identity energy constraint time evolution continuity Holder inequality Shirokov Winter convergence unbounded Hamiltonians
10 site:arxiv.org quantum optics short phase test unitary coherent probes entanglement fidelity Wigner Smith inverse energy gate sensitivity target 2026
11 site:arxiv.org transformations between sets quantum states Gram matrices Uhlmann Jozsa Chefles Winter necessary sufficient probabilistic transformations
12 site:arxiv.org energy constrained diamond norm continuity unbounded Hamiltonians Becker Datta Winfried short time geodesic Holder continuous one parameter unitaries
13 site:arxiv.org single phase characteristic function positive energy fixed expectation convolution alias tomography quantum multiple unitary relative gate phase unknown common recovery adversarial probe
14 site:arxiv.org harmonic moments distribution compact semidefinite phase energy constraints translated measure projective correlations Fourier coefficient finite 2026
15 site:arxiv.org quantitative stability Stinespring complementary channel distance recovery pure state overlap simultaneous embedding energy short time action coefficient
~~~
