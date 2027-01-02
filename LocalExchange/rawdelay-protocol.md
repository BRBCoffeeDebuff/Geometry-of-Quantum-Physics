# 72A · Can a bounded positive wait certify unrounded energy readings on a coherent pulse?

1 January 2027 UTC · [Source b6667373](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b6667373e388ea0d42a43b2139d342b033d92602) · [Plan](../RESEARCH_PLAN.md)

## Smallest claim and overlap

With the controlled delay and conditional phase of [71Z](delaycheck.md), seek an explicit finite upper bound on the probability of an unrounded error of at least $J_0\delta$ on reference inputs drawn with the actual level populations. The available probe can instead be coherent. Compare an added common wait with a single randomized controlled delay. Test the dependence on the smallest gap and allow continuous energy reports.

* [John Pike, Probability Theory 1, Lemma 12.2](https://pi.math.cornell.edu/~jerison/math6710/notes.pdf#page=71), lecture notes, bounds a tail at $2/u$ by the average characteristic function deficit with the precise normalization needed for a dephased input. [Busch and Pearson, §II C](https://eprints.whiterose.ac.uk/id/eprint/3609/1/BuschP1.pdf#page=4), [JMP (2007)](https://doi.org/10.1063/1.2759831), define calibration error bars. A population-weighted calibration differs from a worst-case width.
* [Komornik and Loreti, Theorem 1, (1.2) and the remark after (1.3)](https://arxiv.org/pdf/math/0702259#page=1), 2007 preprint consulted, give interval lower bounds for separated exponential sums and weakened gaps including a pair of close frequencies. This already addresses the main analytic obstacle. The reported value can be arbitrarily close to one level. We seek simple **explicit** constants and a common delay law independent of the reading. [Boixo et al., (6) and §II C](https://arxiv.org/pdf/0903.1652#page=4), [2009](https://www.nist.gov/publications/eigenpath-traversal-phase-randomization), supply random-time dephasing.
* See [the phase recovery screen](delaycheck-protocol.md) for Emori and Tajima, Fig. 3 and (22)–(24) of arXiv:2512.22643v3, and for perfect correlation and finite time. The weak-coupling limit, an exact zero and a known list of meter outputs are different from the proposed finite tail guarantee. Searches included follow-ups on observability, calibration, phase estimation and coherent error. No priority claim.

## Before computation

Fix $J_0=1$ in reference units, $\delta=.5$ in inverse time, and minimum angular frequency gap $g=1$. Use a uniform test wait up to $2/\delta$ and a triangular common shift made from two independent waits uniform up to $2\pi/g$. Compare with the same total wait budget spent on one randomly chosen controlled delay, choosing either the triangular shift or that shift plus the test wait with equal probability. Include an exactly dephased comparator. Seek dimension-independent constants by differencing two delays. The quantum comparator is a controlled unitary and a fixed meter with classical feedback. A classical frequency list with the same cosine test supplies the dephased answer.

One predeclared certification target per method. Exclude a population-weighted tail of .10 or more for zero recorded failures, with absolute probability bias .0002 at most. Use 400 attempts for exact dephasing, 600 for the common shift, and 2,400 for the single randomized delay. Require combined false certification risk below .001. Independently verify gap, population, energy standard, joint signal and flag channel, isolation, clocks, phase origins, gate loss and reset. Count missing outcomes against certification. These are design requirements.

Check a perfect meter, a shifted value, a rotation, continuous jitter, a held-out four-level complex meter and a vanishing gap. Seek a fixed-delay alias. Compare deterministic integration of propagated amplitudes and characteristic functions, refine quadrature separately, require final error below $10^{-9}$ and discrete identities within $10^{-10}$. Compare independently drawn continuous delays, readings and outcomes at 5,000 and 80,000 launches with predictions within five standard errors plus one count. Seed 72001. Diagnostic cases have no decision role.

## Search log

~~~text
finite delay Ramsey measurement error quantum controlled unitary meter phase compensation error bound energy resolution wrong outcome frequency separation
quantum measurement error operational irreversibility finite coupling Ozawa Emori Tajima recovery phase probe calibration probability of large error
energy measurements verification phase estimation accuracy incorrect eigenvalues quantum nondemolition finite-time interferometer protocol
angular frequency gap lower bound time average exponentials Hilbert inequality Ingham inequality large sieve Montgomery Vaughan separated frequencies
time shifted exponential sum gap cluster Ingham inequality divided differences observability two close exponents control finite time theorem
probability tail bound characteristic function uniform average 1-cos Chebyshev Esseen Feller sinc energy measurement
Boixo Somma phase randomization spectral gap exact dephasing time support finite distribution calibration eigenvalue measurements
finite time phase estimation single ancilla Ramsey verification spectral measure distance unsharp measurement characteristic functions quantum estimation
"characteristic function" "tail" 1 - Re sinc probability P(|X|>a) lemma continuity theorem probability characteristic functions
"tail" "characteristic function" probability inequalities moment integral one minus cosine Loeve Feller Levy continuity theorem
"discrete Ingham" "weakened gap" inequalities Komornik Loreti theorem exponential sums close frequencies observations
Fourier frames Ingham explicit constants separated frequencies observability triangular window sinc squared lower bound Ingham matrix
classical characteristic function inequalities quantum precision finite time energy measurements quantum phase estimators tail exponential sums clusters divided differences Ingham
"error" "measurement" "irreversibility" "Tajima" 2026 finite coupling Ozawa arxiv feedback recovery bound
accuracy quantum measurement error probability bounds Busch Pearson confidence width calibration error bars unsharp measurements
quantum measurement testing eigenvalues energy measurements spectrometry Lin Tong randomized Hadamard test Talagrand POVM certification measurement concentration
"discrete Ingham type inequalities with a weakened gap condition" Komornik Loreti publication doi
"weakened gap" "Komornik" "Ingham" observability exponential sums clusters separated 2025 theorem gap
"Universal joint-measurement uncertainty relation for error bars" doi Busch Pearson calibration
generalized Hilbert inequality well separated real numbers continuous large sieve Ingham lower bound Montgomery Vaughan 1974 theorem integral
~~~
