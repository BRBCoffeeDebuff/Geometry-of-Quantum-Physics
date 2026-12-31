# 44X · What does the shortest complete exit select?

30 December 2026 UTC · [Source 0189871](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0189871c9e60ac81cb7c3a09c9de2dd242f833b4) · [Plan](../RESEARCH_PLAN.md)

## Known result and missing step

In [44W](lineclock-proof.md) offset frequencies $x=\pm1$ in units of $\Omega$ were sorted by a passive complex envelope transfer. The optimum for the *sum of endpoint group delays* has a tail of unbounded duration. Change the objective to impulse span $B$ in units $1/\Omega$. Ask what happens to the powers at every intermediate frequency, including with loss, endpoint errors and a weak late tail.

* [41I §2](halftime-proof.md) already applies the Bernstein derivative bound to the centered response of a unitary continuous optical transfer of prescribed span. The equal-arm comparison and the angle lower bound are established in the repository. [Its screen](halftime-protocol.md) includes interleaver design and [Pesenson, §2.3](https://arxiv.org/abs/2512.21262). Compare [44B](localangle-proof.md) on propagation of an angular constraint along a chain. The remaining issue is the output curve, its rigidity and stability for a single column without reversible transmission at every frequency.
* [Olevskii and Ulanovskii, Lemma 4.1, Eq. (14)](https://arxiv.org/pdf/1304.0648#page=15) and their reference [8] give the cosine lower bound from an attained peak for a bounded bandlimited function. The sharp real Bernstein inequality of Duffin and Schaeffer is classical. Use a direct zero-count proof or approximation to account for the precise frequency convention. [Time-optimal quantum transformations](https://doi.org/10.22331/q-2021-05-27-462) and [unitary discrimination, Theorem 1](https://doi.org/10.1016/j.physa.2022.127863), compare operator costs. A worst delay of a passive wave and a Hamiltonian budget are different assumptions.
* Also searched phase estimation, finite pulse filters, frequency routing and subsequent Bernstein inequalities. Compare [phase estimation bounds, Theorem 1.2](https://doi.org/10.22331/q-2026-06-15-2140) on a different error criterion. Access to some sources limited to indexed excerpts and manuscripts. No priority claim.

## Comparison before computation

1. Keep the two prescribed perfect outputs. Allow arbitrary finite vector measures of span $B$ and a contractive transfer over the real detuning line. Test whether equality requires both actual pulse taps, or just the power curve. Compare the minimum-group-delay resonance with the shortest complete exit. Check a nonzero front time, a merely truncated observation, an invisible output and small leakage. Distinguish a bound on late amplitudes from a bound on late energy.
2. Bound each intermediate rate given excess span and endpoint uncertainty. Test a passive cascade, a known sharp case and a chopped tail independently on dense grids. Compare root fidelity geometry with direct propagation and at least one finite-dimensional optimization. Use $10^{-7}$ deterministic tolerance on resolved low-dimensional identities. Do not use sampled grids as proof over a continuum.
3. Primary decision reserves $x=-1/2$ for a comparison of $B\le\pi/2+.01$, endpoint bad power at most $10^{-5}$, against the specific 44W single pole. Include every trial and aggregate probability bias .005 each way. Seek size and miss below .01. Preserve failures when the response duration is a measurement gate instead of a support condition.

## Queries

~~~text
1 site:arxiv.org sharp Bernstein inequality entire functions exponential type real axis |f|² derivative squared Duffin Schaeffer comparison cosine sin bound sharp
2 site:arxiv.org cosine bound entire functions Bernstein space real value maximum one inequality derivative Duffin Schaeffer inequality bandlimited peaks frequency
3 site:arxiv.org minimum delay FIR frequency discrimination unitary scattering bandlimited power transfer time separation perfectly orthogonal cosine bound bandwidth interferometer
4 site:arxiv.org perfect discrimination unitary channels duration time two frequencies Hamiltonian discrimination quantum clock shortest orthogonal states Mandelstam Tamm winding phase range
5 site:arxiv.org quantum speed limit Bhatia optimal time duration shortest orthogonal states spectral width geodesic differential interferometry arbitrary controls bandwidth Bures angle minimum time
6 site:arxiv.org Bernstein inequality real entire functions phase estimation quantum bounded queries polynomial method amplitude estimation lower bound orthogonal discrimination change rate trigonometric polynomial
7 site:arxiv.org quantum speed limit finite delay passive optics arbitrary cascades polynomial bandwidth orthogonal states entire functions bandlimited control
8 sharp Bernstein inequality exponential type bounded real entire functions Duffin Schaeffer applications cosine pulse peak interpolation frequency representation filters
9 site:arxiv.org perfect discrimination many distinct known Hamiltonians optimal time Hamiltonian identification equally spaced frequencies quantum adversary control spectral spread minimum time
10 site:arxiv.org exact discrimination equally spaced frequencies pure states time duration unitary oracle Hamiltonian eigenvalue identification continuous time adversary multiple frequencies Feynman query complexity
11 site:arxiv.org bandlimited functions perfect classification interpolation orthonormal vectors discrete samples entire functions bounded norm perfect separation equally spaced N channels transfer functions
12 site:arxiv.org optical frequency interleaver M-channel minimum optical path difference FIR lattice multiple channels equally spaced sorting design time span Fourier DFT arrayed waveguide
13 site:arxiv.org Landau Pollak entire functions interpolation nonnegative trigonometric polynomials unit ball equispaced nodes unit vector bounded norm interpolation length quantum phase measurement
14 site:arxiv.org sampling Bernstein spaces sharp sampling inequality cosine Duffin Schaeffer entire pointwise derivative radial real valued max theorem
15 site:arxiv.org quantum Hamiltonian discrimination minimum time distinguish unknown frequencies N time dependent control oracle optimization discrimination Fourier phases continuous estimation lower bound
16 site:arxiv.org perfect discrimination three frequencies minimum interaction time symmetric Hamiltonians unitary phase discrimination quantum clock duration 3 angles equally spaced orthogonal frequencies
17 site:arxiv.org sharp phase derivative Bernstein inequality entire functions |f'(x)| sqrt norm squared minus f(x) squared real Bernstein space zero cosine pointwise Duffin Schaeffer
18 site:arxiv.org frequency response real trigonometric polynomials range Duffin Schaeffer pointwise inequality van der Corput Schaake Bernstein
19 site:arxiv.org Hamiltonian discrimination unitary optimal control brachistochrone two unitary perfect distinguish quantum speed limit Acin orthogonal equivalence continuous
~~~
