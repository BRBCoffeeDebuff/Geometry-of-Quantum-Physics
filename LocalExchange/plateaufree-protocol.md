# 87R · Does the total transfer also have a density for every finite duration?

2 January 2027 UTC · [Source bc4c9c21](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/bc4c9c215d4be4d61be129ef4ed353b8d3439c71) · [Plan](../RESEARCH_PLAN.md)

## Prior screen

Take [87Q](nonzero.md), including its nonzero asymptotic for the center, and ask whether the central intensity can be pinned at a **positive** constant. If not, check the implications for every later signed total under a fixed common half-turn. These are marginal distributions for a share density.

* [Wellershoff, p. 4 immediately before Eq. (3)](https://arxiv.org/pdf/2202.03733#page=4), [JFA](https://doi.org/10.1016/j.jfa.2024.110403), uses the reflected holomorphic product to compare moduli on a line. Standard Hadamard factorization for entire functions does not directly cover our finite excluded poles.
* [Axler, Bourdon and Ramey, Harmonic Function Theory, Ch. 10, Exercise 1, p. 219](https://www.axler.net/HFT.pdf#page=222), textbook, gives the planar harmonic expansion on an annulus, including the logarithmic term. We will use these established facts in the exterior of a disk with an odd reflection constraint. The feature to check is the polynomial prefactor left by two vanishing links in [87Q](nonzero.md).
* Search included all-pass and reflectionless media, quantum inversion, subsequent phase retrieval and Laurent expansions. Some searches were empty or led to unrelated results. Selected public pages only. The [earlier audit](../PhaseRouting/FollowUp/audit.md) supplies the conditional scalar density argument.

## Design

Use the short baseline of a unitary column evolved without measurements. Test the growth conclusion against the full matrix equation off the real axis with 2, 3 and 8 branches, two time tolerances, a pure delay of constant modulus and a modified flat link. Use $\lambda,2\lambda,4\lambda$ to cancel linear and constant pieces of log magnitude. At the largest triple ending at 1,024 require the inferred power within .10 of its asymptotic value and tolerance refinement below .001. These checks are mathematical. Do not fit to them.

For a physical test fix $p=.7,T=8$, compare shares .10 and .70 with central readings, and reserve $T=4,32$ and a three-branch example. Check 12 half-turn totals directly and against the first reading with tolerance $10^{-7}$. Use a .001 absolute calibration budget on each normalized central fraction. Reject constant intensity if a controlled pair differs by more than .002. Preserve insufficiently resolved pairs.

## Search log

~~~text
site:arxiv.org all pass filter entire function exponential type constant modulus real axis polynomial phase finite support Hadamard phase retrieval
site:arxiv.org holomorphic outside disk zero free exponential type factorization unit modulus real line Laurent polynomial exponential at infinity
site:arxiv.org reflectionless compactly supported potential scattering exactly unit transmission amplitude entire function exponential type forward matrix identity
site:arxiv.org finite pulse no reflection nontrivial compact support potential Zakharov Shabat scattering all-pass modulus
site:arxiv.org Pauli phase retrieval compact support Fourier transform constant modulus entire functions zero-free exponential linear
site:arxiv.org "zero-free" "exponential type" Hadamard factorization exponential function constant modulus
site:arxiv.org singular inner function analytic exterior disk exponential type imaginary direction scattering a(k) bounded away infinity transmission
"annulus" "holomorphic logarithm" zero free winding number factorization z^n exp complex analysis proof lecture notes
site:arxiv.org constant absolute value probability ensemble analytic pulse nonzero finite time constant transition plateau impossibility exact robust composite pulses
site:arxiv.org 2026 time limited reflectionless broadband pulses inverse scattering exact inversion compact support
"Hadamard" "zero-free" entire function exponential type e^az theorem proof lecture notes complex analysis pdf
"annulus" winding number "holomorphic logarithm" nonvanishing function z^n Laurent decomposition proof theorem notes
site:arxiv.org "Hadamard" "exponential type" zero-free bounded real axis entire function factorization phase retrieval Akutowicz Walther
"zero free" "exponential type" exponential polynomial holomorphic exterior domain infinity entire functions factorization finite order complex analysis
site:arxiv.org characteristic function infinitely divisible probability entire zero free exponential type constant modulus point mass Fourier reflection phase retrieval
site:arxiv.org entire function factorization exponential type compact support Hadamard factorisation theorem entire order one z exponential product
site:arxiv.org "annulus" "holomorphic logarithm" winding number monomial function exponential z^k
exterior disk harmonic function Fourier series growth at infinity Laurent expansion annulus harmonic function log term theorem Axler Bourdon Ramey
site:arxiv.org "Laurent" "harmonic" annular region Fourier series logarithm singularity harmonic function growth at infinity 2D
site:arxiv.org harmonic function linear growth outside disk asymptotic expansion logarithmic term exterior 2d theorem
site:arxiv.org 2026 "phase retrieval" Wellershoff modulus line entire functions finite order
site:arxiv.org constant transition probability all detunings generalized quantum scattering holomorphic no go control parameter uniform broadband
~~~
