# 89E · How well can a fixed interferometer reject every whole step?

2 January 2027 UTC · [Source 8e69b78e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/8e69b78eb7513098c9dbef00a071bf5938d7a861) · [Plan](../RESEARCH_PLAN.md)

## Exact comparison

In one parallel phase exposure $e^{ixG}$ with spectral width at most $0<W<2\pi$, optimize over any finite path set, initial state, ancilla and fixed output event. Require zero probability on every integer in the known support $[0,M]$. Find the minimum number of distinct delay values for a nontrivial test and the largest guaranteed probability at the half steps. Focus on odd M so the center is itself a half step. Try to bound the response at **all** off-grid x. Distinguish this apparatus from the repeated mixing allowed in [89D](phasewidth.md). Preserve any unresolved even case.

## Overlap

* [Guyon et al., Eq. (1) and the discussion of unitary beam combination, p. 3](https://arxiv.org/pdf/1306.0179#page=3), [PASP 125](https://doi.org/10.1086/671816), optimize optical nulling with a given aperture geometry. [Unambiguous state filtering](https://doi.org/10.1103/PhysRevA.71.042314) concerns given state families. [Minimum energy superoscillations, §2](https://arxiv.org/pdf/1512.00109#page=3), [J. Phys. A](https://doi.org/10.1088/1751-8113/49/33/335202), treat interpolation with an energy norm. Here the design variables include all delays and the zeros are individual distinct inputs.
* [Fourier regression, equivalence Thm. 2.1](https://arxiv.org/pdf/1512.07441#page=4) following Dette and Titoff (2009) relates best approximation to design through squared residuals. The central design argument is classical. [Eremenko and Yuditskii, Eq. (1), Thms. 1 and 4](https://arxiv.org/pdf/math/0604324#page=2) give the relevant odd polynomial approximation and its asymptotic error. See also [their subsequent two-interval generalization](https://doi.org/10.1007/s11854-011-0018-7). Credit the alternation principle and sign approximation to prior work.
* Compare [89C](shortangles.md) on separate probabilities and [89D](phasewidth.md) on optimal contrast. Check whether a central approximation on a frequency arc yields a physically normalized instrument **simultaneously** optimal at the worst half step, with a sensitivity bound away from the integers. Public searches, primary preprint versions and the cited follow-ups. No priority claim.

## Planned checks

At M=1,3,5,7 use a half-cycle, a shorter width and a held-out width beyond a half-cycle. Compare continuous alternation equations in high precision with finite linear programming on two independent grids. Require agreement within $10^{-4}$ in amplitude for the finer grid. Check direct path interference against a separate projection, exact M=1 and a uniformly spaced control. Test all integer zeros to $10^{-10}$ absolute in amplitude and the whole-interval bound to $10^{-9}$, including even caps for feasible designs. Disturb a phase reference and vary the ceiling. Quote a launch or precision budget for a single fixed comparison with independent calibration. Separate algebraic and numerical claims.

## Search log

~~~text
site:arxiv.org optimal unambiguous phase state filtering equally spaced angles oracle unitary discrimination unknown on grid time minimum response dark path interferometry
site:arxiv.org nulling interferometer discrete off axis zeros angular positions optimal throughput amplitude planet suppression sparse aperture number paths
site:arxiv.org nulled array polynomial roots antenna Chebyshev stopband minimum norm weights superdirective interferometer null steering array classical prescribed nulls optimum gain
site:arxiv.org "superoscillations" minimum amplitude bounded uniform norm interval bandlimited interpolation discrete zeros optimal finite point samples amplitude superoscillation spectral norm
site:arxiv.org phase estimation quantum signal processing fixed time exact filtering spectral norm polynomial interpolation unknown phase support zeros quantum eigenvalue filtering
site:arxiv.org optical quantum pulse nulling parity exactly zero at all integers optimal trigonometric polynomial phase measurement dark click binary unitary discrimination time frequency
site:arxiv.org "unambiguous" "phase" mixed states discrimination null measurement optimization unitary channel discrimination time constraint Hamiltonian eigenphase
site:arxiv.org phase discrimination m equally spaced phases unambiguous discrimination probabilistic phase estimation optical weights number state zeros energy
site:arxiv.org unitary channel discrimination unambiguous multiple training unknown parameter bandwidth Bayesian phase query signal processing polynomial coefficients
site:arxiv.org "bandlimited" "minimal extrapolation" interpolation missing middle point integer zeros half integer maximum absolute value finite Fourier transform norm
site:arxiv.org "minimax" "square root" best uniform approximation function z^1/2 on circular arc polynomials optimal frequency delay FIR fractional delay
site:arxiv.org "fractional delay" filters minimax maximally flat half-sample delay odd filter symmetric coefficients equiripple
best minimax FIR half-sample fractional delay filters Chebyshev approximation symmetric odd sign polynomials Parks McClellan
site:arxiv.org best approximation sign function two symmetric intervals odd polynomial exact asymptotic Eremenko Yuditskii
site:arxiv.org "sign" function polynomials two intervals inverse square root approximation uniform odd Chebyshev formula sharp Bernstein
site:arxiv.org minimax approximation sign polynomials Eremenko Yuditskii quantum eigenvalue filtering discrete windows
site:arxiv.org dual best uniform approximation moment measure sign symmetric intervals norms quadrature divided differences sqrt
site:arxiv.org unitary quantum circuit query complexity polynomial method dual function odd Chebyshev sign approximation binary inverse interpolation
site:arxiv.org quantum channel phase distinguishability optimal dark output compact spectral window zeros at integer frequencies sign approximation Chebyshev polynomial dual witness
site:arxiv.org phase filter uniform lower bound sinc sin pi x canonical product divided differences z^alpha Stieltjes representation contour branch cut power function
site:arxiv.org divided differences power functions Stieltjes interpolation branch contour Chebyshev matrix power fractional example negative axis
site:arxiv.org nonharmonic trigonometric interpolation arithmetic progression zero Vandermonde nodes roots unity real exponential sum positive cosine amplitude half integer
site:arxiv.org "Chebyshev alternation" "dual" positive measure best uniform approximation error alternation extrema signed weights duality polys moment matching
site:arxiv.org "alternation theorem" Haar space best uniform approximation uniqueness interval system polynomials Chebyshev signs
"Uniform approximation" "sgn" Eremenko Yuditskii DOI Proc arxiv asymptotic polynomials two point corrections
site:arxiv.org "asymptotics" "sgn(x)" Chebyshev approximation odd polynomials two symmetric intervals Eremenko corrected constant Nazarov Peherstorfer Yuditskii
site:arxiv.org shortest signal unitary discrimination discrete phase detection grouping nearest point minimum frequency variable qubit interferometer phase oracle optimal filter sign approximation
site:arxiv.org query complexity "dual polynomials" shifts integer phase unambiguous support unitary classification sign approximation Bernstein amplitude quantum
site:arxiv.org optimal band-limited discrete-time extrapolation worst-case error total variation finite support fractional samples interpolation minimax sin cardinal
site:arxiv.org superoscillations maximum yield bounded sum coefficients rational exponent interpolation integral cardinal finite zero coefficients extremal function
site:arxiv.org nulling interferometer l1 norm amplitude transmission optimization locations maximum planet contrast baseline dark stellar null multi path zero root
site:arxiv.org construction dual certificates lower bounds via uniform approximation moment matching error sign function optimal support polynomial degree norm threshold phase
site:arxiv.org quantum algorithms approximation sign qsvt Eremenko optimal approximation polynomials fractional powers scalar intervals uniform
site:arxiv.org "Eremenko" "Yuditskii" sign dual measure minimax support sign interpolation approximation moment symmetric intervals
site:arxiv.org T-optimal discrimination Fourier regression nested model designs polynomial equioscillation best approximation trig odd frequencies uniform pair missing constant
site:arxiv.org extrapolation phase interpolation trigonometric polynomials bounded total variation optimal support for fractional shifted samples interval missing integer
site:arxiv.org "uniform approximation of sgn" "2007" Eremenko Yuditskii 2006 algebra Russian
site:arxiv.org optimal design trigonometric regression T-optimal models missing frequencies partial Fourier real approximation dual measure two models residual arcs
site:arxiv.org "shift" optimal recovery sampled data bandlimited fractional delay oversampling uniform optimal interpolation finite sinc frequency domain TV norm measure polynomial
site:arxiv.org phase state quantum oracle optimal projection unambiguous classification spurious zeros signed measures Vandermonde phase response dark state maximum success probability
site:arxiv.org quantum phase estimation superresolution optimal distinguish phase from set one shot polynomial approximation T optimal design Ramsey phase filtering exact zero amplitude
~~~
