# 61M · Can three age intervals bound the response of the best possible waveform?

31 December 2026 UTC · [Source 0399d79b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0399d79b65e0a82afa4bd10595defaac085d9a5c) · [Plan](../RESEARCH_PLAN.md)

## Target

Use the positive trace-one half-line response of [61K](purity.md). Seek a finite upper bound on its largest eigenvalue from three age masses and a finite set of delay inequalities. Seek a corollary in terms of excess mean lag alone under the full continuum assumption. Test whether the limit in 61K has a quantitative proof using only projection geometry. The response of an arbitrary unit pulse is at most this largest eigenvalue.

## Prior work

* [Anderson, Shorted Operators, SIAM J. Appl. Math. 20 (1971)](https://doi.org/10.1137/0120053), definition by the generalized Schur complement, and [Moslehian et al., Theorem 5.1, Remark 5.4](https://arxiv.org/pdf/1904.08680#page=8) give the established projection principle. When a new group of vectors is added, the least squared norm after using the old vectors to cancel it is the squared distance from their span. Use this directly, without an inverse for an infinite-dimensional block.
* [Van Enk, Eqs. 37–46](https://arxiv.org/pdf/1705.09033#page=5) and [Raymer and Banaszek, Eqs. 5–12](https://arxiv.org/pdf/2008.09280#page=4), publication details in [61J](coherent-protocol.md), analyze temporal modes and efficiency. [61H](memory-protocol.md) gives the scalar distribution benchmark. The [61L](two-windows.md) comparison only constrains two prescribed probes. Here a single estimate must cover superpositions across all times.
* Indexed searches by block positivity, successive orthogonalization, eigenvalue bounds and time-domain selection, including recent optics work, are incomplete. The projection and norm estimates are standard. No priority claim.

## Fixed checks

Compare with exactly ordered infinite sequences of discrete bins, built from shifted coherent modes. Split the later half of the first unit interval into $N$ equal bins. Use the measured fractions of trace in the first small bin, the later half and the first unit interval. Independently verify by spectral computation on finite compressions. Control unobserved tails analytically. Vary $N$, phase, width and truncation separately. Retain $w=1/4$ with held-out 0.81. Include a model with unchanged interval masses but hidden interference if order is dropped. Check both exact and finite-precision bounds. Numerical tolerance $10^{-9}$ for algebraic identities. Do not count a handful of individual pulse readings as a complete trace.

## Search log

~~~text
positive trace class operator trace norm block diagonal estimates off diagonal blocks Schur test square root trace bounds trace inequality compressed projection localization quantum measurements
sharp bounds maximum eigenvalue time resolution quantum detector POVM optimum lag response causal contraction time operator temporal modes selectivity purity arrival-time
stable near equality positive kernels deterministic shifts trace class speed limits decoherence continuous spectrum finite partition pinching Hilbert Schmidt norm Gerschgorin block matrix
site:arxiv.org block positive semidefinite matrix Cauchy Schwarz trace norm gentle measurement operator matrix off diagonal bounds projection pinching inequality
site:arxiv.org 2026 time frequency localization coherent filter operator temporal selectivity detection maximum eigenvalue tradeoff pulse purity click timing
noncommutative Markov shift semigroup inequalities positive trace kernel observation delay operator minimum first moment density discrete sampling stability near optimum
operator Gram Schmidt distance linear span earlier vectors Schur complement Schur residual Gram matrix determinant squared distance innovation prediction time series finite Gram
Anderson Trapp shorted operator largest positive operator bounded by projection compression Schur complement range positive block residual theorem shorted gram matrix
positive semidefinite Gram matrix ordered rows bound operator upper triangular orthogonal component bounded distance Gram Schmidt residual norm eigenvalue estimates near orthogonal Bessel sequence
temporal pulse mode measurement order response weighted shift approximate orthogonal family upper bound frame Bessel quantum optical response 2025 2026
"shorted operator" projection infimum Krein Anderson Trapp theorem Hilbert space positive sigma Schur variational equation arxiv
~~~
