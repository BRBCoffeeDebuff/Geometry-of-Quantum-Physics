# 89G · Does a two-state probe still suffice for the best response between three exact zeros?

2 January 2027 UTC · [Source 4166e5a6](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/4166e5a6ab36604e86cec24bd224a7512544e040) · [Plan](../RESEARCH_PLAN.md)

## Question and comparator

Keep the [89F](mixeddial.md) controlled generator, now with x in $[0,2]$, a common per-launch shift, and the same event dark at 0, 1 and 2. No auxiliary record of x. Vary the integrated spectral width $0<W\le2\pi$. Look for one program attaining the largest response at every noninteger in the two gaps. Try a single constant two-state generator, then alternating phase controls. Separate a finite pulse train from an arbitrary measurable schedule. State the conventional coupled-wave calculation and identify what remains undetermined in action units.

## Nearest work

* [Ganzburg, §3, Properties 3.1–3.4, especially (3.9)](https://arxiv.org/pdf/1901.04400#page=13), [JFAA](https://doi.org/10.1007/s00041-019-09720-x), gives Levitan periodization and the quadratic approximation bound. The bounded approximation technique is prior work. Check the exact frequency limit in one dimension and explicitly repair the prescribed zeros.
* [Nagy and Révész, Thm. 12](https://arxiv.org/pdf/2309.06083#page=17) on the weighted periodic extremal problem and [Bergman and Rubin, §2](https://arxiv.org/pdf/2309.02047#page=8), [JAT](https://doi.org/10.1016/j.jat.2024.106048), on a vanishing weight, are neighbors of the classical weighted polynomial alternation used in [89E](darkdial.md). Compare [Demirtas](https://arxiv.org/abs/1608.03161) on filter design with prescribed magnitude criteria. Check specifically whether exterior alternation bounds the unused gaps and yields a simultaneous upper envelope even for complex responses.
* [Motlagh and Wiebe, Thms. 3–4](https://doi.org/10.1103/PRXQuantum.5.020368) and [Taherpour et al., Thm. 1](https://arxiv.org/pdf/2611.10146#page=2), preprint, give finite synthesis. Use the explicit argument of [85Q](numberturn.md), including its compactness proof if a limit of controls is needed. [89F protocol](mixeddial-protocol.md) reviews spin selectivity and sine-type interpolation. Its two-zero optimal drive has a bright center.
* Scope of screening was public text, preprints and linked predecessors. Some query hits were only snippets. An exact equivalence may have escaped the search. No priority inference.

## Precommitted checks

Compare finite programs at doubled degrees through at least 16 with the direct construction and a separate discretized linear optimization without assuming oddness, at the midpoint and an off-center point. Check exterior and interior extrema independently. Demand maximum response violations below $10^{-9}$ and finite comparison agreement to $10^{-4}$ in amplitude at the fine mesh. Include $W=\pi$, a shorter held-out width, one above $\pi$, zero and a full turn. Compile at least one practical two-level sequence, propagate projectors directly and compare to the designed curve to $10^{-8}$ in probability. Include a mistuned pulse, the prior two-zero setup, a direct constant-drive attempt and the repeating response outside calibration. Give a launch budget for a single midpoint comparison with allowance for error. Grids count as diagnostics only.

## Search log

~~~text
extremal trigonometric polynomial prescribed zeros minimax "Zolotarev" Akhiezer two zeros maximum amplitude odd weighted sine polynomial extremal alternation
Chebyshev extremal trigonometric polynomials with prescribed zeros sup norm on real circle vanishing at three points Markov two zeros
site:arxiv.org polynomials prescribed zeros Chebyshev extremal trigonometric polynomials weight vanishing outside interval harmonic prescribed point Zolotarev
site:arxiv.org "prescribed zeros" "trigonometric polynomials" extremal norm Bernstein Kalmykov Totik Chebyshev
site:arxiv.org "prescribed zeros" "Chebyshev polynomials" restricted norm prescribed root on interval minimizing weighted alternation constraint leading coefficient
site:arxiv.org entire functions Bernstein space pointwise extremal norm gap three prescribed zeros interpolation Remez entire type sine-type alternation conformal comb
site:arxiv.org extremal bounded polynomials weights Bernstein conditions roots interior three consecutive zero samples extrema trigonometric minimax amplitude filter
site:arxiv.org "entire functions" "comb" Chebyshev prescribed critical values conformal mappings MacLane alternation sine cos Pell Zolotarev
site:arxiv.org maximally deviating polynomial prescribed zero interval single prescribed zero bounded unilateral Chebyshev least deviation Akhiezer Zolotarev
site:arxiv.org "Chebyshev" Zolotarev polynomials weighted "fixed zero" roots co-dimension constrained polynomial minimum norm point interpolation
site:arxiv.org continuous time quantum signal processing arbitrary bounded entire function exponential type realizable measurable Hamiltonian compactness interpolation
site:arxiv.org continuous quantum signal processing controllable bandlimited functions qubit control Hamiltonian transfer functions all response synthesis
site:arxiv.org bandlimited quantum signal processing infinite product qubit characterization arbitrary entire functions Bernstein space phase estimation
site:arxiv.org interpolation bounded entire functions modified trigonometric polynomial approximation exact interpolation constraints endpoint Levitan polynomials sinc Bernstein approximations sine series
site:arxiv.org "Bernstein space" uniform approximation trigonometric polynomials bounded real line local norm periodization Levin Levitan polynomials
site:arxiv.org discrimination Hamiltonian bounded control phase estimation three unwanted detunings exact null selective excitation minimax rotation Rabi pulse control optimal
site:arxiv.org "quantum signal processing" minimax fixed zeros stopband interpolation exact roots phase discrimination multi angle optimal polynomials measurement
site:arxiv.org optimal selective pulses three spins offsets multi sensor discrimination amplitude contrast three zero detunings Rabi time-optimal
"Levitan polynomials" "entire functions" trigonometric exponential type approximation sinc squared Fourier real zero constraints
site:arxiv.org "Levitan polynomials" entire exponential type approximations sin^2 kernel
"Levitan" "polynomials" "Bernstein" bounded entire trigonometric sine approximation sine squared 1/n
"prescribed zeros" "least deviation" Chebyshev polynomials prescribed root extremal Akhiezer trigonometric
"prescribed zero" "least deviation" "polynomials" Chebyshev root extremal polynomial
"restricted zeros" Chebyshev polynomials Zolotarev prescribed root Markov weighted polynomials alternation
"Zolotarev" "snake" Chebyshev polynomial three fixed zeros bounded derivative Bernstein inequalities polynomial constrained real values gap
"extremal polynomials" "prescribed zeros" "Chebyshev" sup norm Nagy Bojanov Markov
site:arxiv.org "Lagrange" "Markov" Chebyshev trigonometric interpolation additional zeros vanishing polynomial supremum
site:arxiv.org "weighted Chebyshev" isolated zeros orthogonality generalized alternation theorem weighted polynomial roots endpoint
site:arxiv.org "optimal" "Levitan" polynomials trigonometric approximation exponential type bounded Bernstein extremal weighted approximation constant
site:arxiv.org alternate extrema constrained trigonometric polynomials bandlimited subinterval bounded Bernstein inequalities minmax exact roots Dolph Chebyshev zero prescribed filter
site:arxiv.org "alternation" optimal trigonometric FIR filter constraints exact zeros nulls fixed frequency arbitrary interleaved phases equiripple linear phase filters minimax
"equiripple" "prescribed zeros" minimax FIR filters phase exact zeros null constraints
site:arxiv.org quantum signal processing arbitrary bounded trigonometric polynomial phase response state discrimination binary exact nonnegative parameter
site:arxiv.org continuous time quantum query complexity limit polynomials phases compactness controls Bernstein functions single qubit nonperiodic
site:arxiv.org nonperiodic quantum signal processing entire functions Hamiltonian phase probe bandwidth arbitrary spectral response design inverse scattering quantum ensemble
site:arxiv.org spin ensemble control inverse scattering unitary matrix functions compactly supported pulse entire functions pulse design SU2 time support
~~~

## Single-drive discrimination

Ask for the stronger failure of **any** constant affine two-state generator attaining the simultaneous envelope, allowing an arbitrary input and output event. Use standard Bloch rotations (compare [selective pulses, §2](https://arxiv.org/pdf/1810.07134#page=3)) and the sharp finite difference inequality [Bernstein, as quoted in Eq. (5.2)](https://arxiv.org/pdf/1003.3982#page=17) to check that at least two saturated responses survive a limit. A proof for a simultaneous optimizer would leave optimization at a single point separate.

~~~text
site:arxiv.org real trigonometric Bernstein Szego inequality cos n theta pointwise bound sharper f'(t)^2 sharp derivative polynomial sin
site:arxiv.org "Bernstein-Szego" inequality trigonometric polynomial exact derivative pointwise Duffin Schaeffer
site:arxiv.org constant control two-level ensemble different detunings exact same rotation time simultaneous reachability three spins offset Bloch selective rotation axis
site:arxiv.org spin ensemble resonant inversion at distinct offsets constant pulse frequency selective excitation analytic no go Bloch projection arbitrary 3 offsets controls
site:arxiv.org qubit single rotation multi frequency selection constant drive exact discriminate offsets simultaneous zeros integer pulse optimal unitary channel
site:arxiv.org "three" "detunings" rectangular pulse Rabi transition selectivity optimal unitary SU(2)
site:arxiv.org constant Hamiltonian affine parameter qubit simultaneous control exact orthogonality inversion frequency selectivity single pulse broadband
~~~
