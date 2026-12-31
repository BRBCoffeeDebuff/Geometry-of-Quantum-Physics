# 31F · A finite choice of local times without a global energy cutoff

28 December 2026 UTC · [Source 65311ad](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/65311ad1ff2fbdc92e35b306ce667fba2fb73534) · [Continuous schedule](advance.md)

## Claim and comparison

On a certified one-excitation sector the relative pad energy lies in [0,1]. Can finitely many random local advances achieve the same 50% detection floor on every deficit of 1% or more in this sector? Require that all trials, including arbitrarily high other excitations, enter the score. Seek the shortest latest tick on a clock programmable in **half periods**, compare with a different clock spacing and test stability to rounding and timing errors. Do not infer an unbounded-spectrum guarantee from this restricted claim.

* [Gilbert and Smyth, J. London Math. Soc. (2000)](https://doi.org/10.1112/S0024610700001216), abstract, pp. 489–504, state exactly the extremal non-positive interval for zero-mean cosine polynomials on the end of the half-circle. Their unrestricted degree result bounds even our nonnegative-coefficient case. [Kozma and Oravecz](https://arxiv.org/abs/math/0601021), Theorem 2 and discussion of touching zeros, give the same length for consecutive frequencies starting at one. [Local sign changes of polynomials](https://arxiv.org/abs/2301.07031), introduction and references 15 and 17, reviews this link. Treat the sign extremum and extremizers as prior. Give the short proof for these weights including the endpoint and allowing an idle setting. The journal abstract and linked manuscripts were accessible, without a complete search of later applications.
* [31E sources](advance-protocol.md) cover the corresponding unrestricted cosine-transform problem, interferometric control, time randomization and the rodeo algorithm including recent variants. The search added sign uncertainty, negative arcs, extremal trigonometric polynomials and finite-schedule spectroscopy. The application uses the pre-existing [30Z sector guarantee](../Absorption/unit-proof.md) and [31A balance](pad-proof.md), plus an explicit analysis of errors that need only be controlled on the chosen sector. No claim of priority.
* Ordinary quantum mechanics uses a pad Hamiltonian, a coherent control, and a compensated reference. Classical phase arithmetic gives the same port powers conditional on the same rotating frequencies. Unobserved settings and the law relating a pad's energy to its controlled turn are physical assumptions.

## Tests fixed before computation

* Take half periods as ticks and a tolerance of .01 relative energy. Compare schedules with a maximum of 98, 99 and 100 ticks, one full-period-only clock and an alternative spacing. Check a continuous distribution, one fixed time, a uniform menu and sine weights. Check tolerance denominators 2, 3, 8, 20 and 100, holding out 37 and 101. Compare a direct cosine sum with a matrix propagation, independent linear optimization, held-out errors .0137 and .043 and dense checks at two spacings. Test a powered apparatus, an extra energetic population at an alias and coherent mixing between total-energy sectors. Require $10^{-9}$ identities and $10^{-6}$ optimization tolerances. Preserve failed resolutions and calibrations separately.
* Allow at most .010 radians relative phase error on the one-quantum sector at each setting, and .0025 total variation error in independent scheduling. Seek a certified .49 minimum detection probability on that sector. Use all launches, assigning one for no single flag, and the alarm divided by .49 otherwise. Allow .004 additional adverse error in the score mean. With 16,384 independent receiver trials challenge mean at least .130 at observed mean below .095. With 30Z require a lower bound above .48 on correct one-quantum retention within 1% at the marked pad, size below .001 for this receiver comparison and nominal conditional power above .95. Forecast 31E's two devices. Measure the effect of worst-case timing uncertainty separately from the nominal simulation. Simultaneous 99% sampling checks. A precise failure of the design goal is acceptable. All experiments are proposed.


## Search ledger

~~~text
n5942  discrete Logan problem trigonometric polynomials positive definite sign shortest interval last sign change cosine positive coefficients nonpositive outside arc Fejer extremal Gorbachev
n5943  Logan sign uncertainty finite interval first positive zero number Fourier transform positive measure frequency band [a,b] nonpositive finite interval longest zero free interval trigonometric sums
n5944  positive definite entire function longest interval negativity Logan zeros sign change finite interval cosine transform compact support probability Gorbachev Yudin
n5945  one-sided trigonometric polynomials with positive coefficients nonpositive on interval [pi/n,pi] maximal interval negative Dirichlet kernel Fejer extremal
n5946  positive definite trigonometric polynomial sign uncertainty periodic Logan last sign changes discrete circle orthogonal polynomials Jacobi Gegenbauer
n5947  random evolution time finite spectral band suppression bounded spectrum cosine transform optimal discrete time quantum state verification filter eigenphase threshold Half bound positive coefficients weights
n5948  Logan problem trigonometric polynomials nonpositive prescribed interval largest nonpositive arc sign uncertainty Gorbachev Jacobi positive-definite circle weighted
n5949  trigonometric polynomials period positive definite negative [π/(n+1),π] maximal length cosine coefficients Logan power sums extremal problem positive coefficients
n5950  sign uncertainty Fourier transform positive definite functions periodic positive coefficients circle Logan Yudin positivity arc extremal cosine trigonometric polynomial non-positive
n5951  Logan problem zeroes positive definite function nonpositive finite interval support Gorbachev Arestov Yudin extremal negative interval shortest positive definite trigonometric polynomial maximum number zeros
n5952  longest interval of negativity positive definite trigonometric polynomial degree n zero mean gap Benedetto Katsevich Raikov Gorbachev duration negative bandpass signal extremal nonnegative coefficients
n5953  maximum length positive interval cosine sums frequencies band [1,N] equally spaced longest interval trigonometric polynomial Kozma Oravecz zeros spectrum frequency gaps
n5954  Zero mean cosine polynomials which are non negative for as long as possible Gilbert Smyth exact theorem extremal sine coefficients formula cited
n5955  trigonometric polynomial coef positive cosine minimal support non-positive sum Gilbert Smyth Logan trigonometric polynomials Krein gap between zeros Yudin zero interval arbitrary frequencies
n5956  positive harmonic functions shortest zero Fourier transform finite bandpass characteristic function half period largest interval negativity [a,b] positive real char function longest negative interval
n5957  generalization Gilbert Smyth positive interval first root polynomials largest nonnegative intervals 2025 2026 finite frequencies
n5958  Gilbert Smyth zero mean cosine polynomials pdf site:ed.ac.uk zero-mean polynomials nonnegative (n+1)pi cosine
n5959  Dimitrov Merlo nonnegative longest interval zero mean cosine polynomial Chebyshev coefficients extremal polynomial positive cosine coefficients pdf
n5960  quantum phase estimation optimal measurement degree approximation promise gap eigenphase bounded outside P spectral gap randomized evolution schedule quantum eigenstate verification trigonometric filter
n5961  minimax positive measure interval cosine integral Fourier transform at most zero sign constant negative finite interval generalized Logan longest interval cosine transform Yudin bandlimited finite gap
n5962  optimal delay line positive real frequency domain cosine random times suppression error interval shortest window Dolph Chebyshev negative sidelobes -3 dB
n5963  uncertainty principle positive definite function negative on interval finite arc polynomial spectral gap cosine extremal Yudin 2026 non-positive interval Gilbert
n5964  Gilbert Smyth zero-mean cosine polynomial longest interval Theorem Gilbert extremal cosine n Dirichlet sine coefficients arithmetic progressions
n5965  Kozma Oravecz gaps zeros trigonometric polynomials spectral gap polynomial positive related Gilbert Smyth zero DOI 2006
n5966  optimal window time randomized phase test discrete energy eigenstate certificate finite spectrum cosine trigonometric polynomials random evolution upper bounded gaps Choi Rodeo finite times
~~~
