# 51F · What is the best accuracy when all reference photons count?

30 December 2026 UTC · [Source a4a4424](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a4a4424ae5fe1b199e76d71f9f72675a1b1ab07d) · [Plan](../RESEARCH_PLAN.md)

## Comparison

Keep the charged clock of [51E](softprice-proof.md) at arbitrary mean photon number. Condition on $k$ photons only to prove a bound, then score all launches. Use every single-pass order $-k$ through $k$. Compare an arbitrary measurable answer for each axis with an angular estimate and semicircle decoder. First check the two-photon case, then optimize the distribution of total count with only its mean specified. Determine whether a rare bright signal saves light. Verify ability to realize any proposed sector profile using signal and reference modes. No hidden clock or herald selection.

## Exact overlap found

[Abreu and Speckbacher, **Theorem 2.1**, p. 3](https://arxiv.org/pdf/2607.19192#page=3) states the full circle interval concentration theorem for analytic polynomials of degree at most $N$ and measurable sets of any fixed length. [The available v1](https://arxiv.org/abs/2607.19192) is explicitly preliminary, 21 July 2026. Use this as a **conditional external input**, do not claim the extremal-set theorem. Multiplication by a common phase makes the symmetric order band analytic. [Quantum 10, 2193, §2](https://doi.org/10.22331/q-2026-08-19-2193) already relates phase confidence to the discrete prolate sequence. [51E](softprice-protocol.md) covers the group optimization. Searches for corrections and eigenvalue convexity were limited to the available index. The remaining problem is the photon-price interpolation across different degrees, including whether a nearest-integer mixture is optimal. Separate any independent proof for the sector curve from reliance on the preprint.

## Tests

Calculate fixed half-window eigenvalues independently by a Fourier matrix and polynomial moments, including arbitrary high precision through at least 12 photons. Verify the direct angular distribution at two photons, a disconnected control and a count-mixture optimization by linear programming. Compare numerical errors to $10^{-9}$ absolute, track loss of relative accuracy at large order. If the concentration theorem is unavailable or fails, retain only the claimed performance of a specific receiver and unconditional bounds.

## Queries

~~~text
1 highest eigenvalue concentration trigonometric polynomials arbitrary measurable set half circle of fixed measure interval largest prolate eigenvalue Fourier extremizer Slepian conjecture
2 site:arxiv.org bandlimited functions maximum concentration sets fixed measure interval conjecture Fourier transform energy prolate eigenvalue Faber Krahn
3 site:arxiv.org discrete prolate matrix largest eigenvalue arc circular concentration polynomials Remez sharp half measure arc L2 inequality
4 site:arxiv.org antipodal half circle optimal sets sign concentration trigonometric polynomials eigenvalue Dirichlet kernel Fourier Slepian discrete half band
5 site:arxiv.org optimal quantum phase estimation square confidence interval measurement restricted photon number concentration discrete prolate spheroidal sequences confidence
6 site:arxiv.org trigonometric polynomial L1 L2 extremal odd sign wave maximizing first and third Fourier coefficients bounded functions Schur Caratheodory Fejer
7 site:arxiv.org largest eigenvalue Toeplitz matrix real symbol sharp L infinity bound Caratheodory Fejer Schur conformal map strip alternating signs arc Bourgain
8 site:arxiv.org extremal Fourier coefficients real bounded functions Hankel Toeplitz strip Caratheodory-Fejer third coefficient Schwarz lemma sign functions
9 site:arxiv.org Slepian prolate maximizer measurable subsets circle prolate interval optimal 2026 bandlimited concentration
10 "Optimal concentration in the Paley-Wiener space" "circle" corrections Abreu Theorem proof 2607.19192 gaps
11 site:arxiv.org discrete prolate spheroidal sequences first eigenfunction nonnegative unimodal tridiagonal matrix spectral concentration lemma top eigenvector
12 site:arxiv.org largest discrete prolate eigenvalue extremum approximate exponential decreasing bandwidth fixed 1/4 pointwise strict convexity log concavity
~~~
