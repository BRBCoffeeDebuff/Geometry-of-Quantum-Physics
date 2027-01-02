# 75R · What energy spread lets one fixed law reproduce any finite list of arms?

1 January 2027 UTC · [Source 31b8abb6](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/31b8abb63cafb51c59755134a36935a5d05c856f) · [Plan](../RESEARCH_PLAN.md)

## Claim to check and prior work

Use fresh launches from one source, one fixed joint generator and a fixed visible qubit with an arbitrary partner, no reversal and no access to the partner. The visible state is specified only at distinct known times separated by at least $\delta$. Test exact realizability of every finite list, allowing the Hamiltonian to depend on the whole list. Seek the smallest universal upper bound on the required standard deviation in units $1/\delta$. Test whether binary arm choices alone can force a matching lower bound.

* [Manos, Weilenmann and Navascues, §II A, Eqs. (5)–(6)](https://arxiv.org/pdf/2507.06912#page=4), arXiv v2, explicitly show arbitrary approximation via a clock and adjustable measurements. The general conclusion about finite observations without energy assumptions is prior work. Here keep all visible analyzers fixed, aim for exact state interpolation in finite dimension and price the worst list. Their [variance hierarchy](rmsclock-protocol.md) is the comparator.
* [Ehm, Gneiting and Richards, Trans. AMS 356, 4655–4685](https://doi.org/10.1090/S0002-9947-04-03502-0), Theorem 5.1 and Eqs. (51)–(54) of the [public report](https://citeseerx.ist.psu.edu/document?doi=75594857443678ec8145b86f19c2c31f183fffb6&repid=rep1&type=pdf#page=25) credit Bohman and Papoulis for the one-dimensional minimum variance at compact support of the characteristic function. The continuous extremal constant and cosine pulse are known. [Bayer and Teichmann, Corollary 2](https://www.wias-berlin.de/people/bayerc/files/tchakaloff.pdf#page=3), [Proc. AMS](https://doi.org/10.1090/S0002-9939-06-08249-9), give positive finite quadrature for integrable functions without compact support.
* [Haagerup and de la Harpe, Theorem 2.1](https://www.isibang.ac.in/~soumyashant/misc/collected-works-of-haagerup/1990s/1992_The_numerical_radius_of_a_nilpotent_bounded_operator_on_a_Hilbert_space.pdf) recalls Fejér's coefficient bound. [Margolus, Propositions 4–7](https://arxiv.org/pdf/2111.00297#page=4), arXiv v4, and [our clock comparisons](turncost-protocol.md) discuss many distinct states and regularly spaced ticks. Here a single fixed binary detector need not resolve the times from one another.
* Searched previous and subsequent work on clock dilations, interpolation, orthogonality spacing, positive functions, classical spectral moments and the explicit variance constant. Some prior work was accessible through public report excerpts and indexes. No priority claim. The possible contribution is the sharp finite-record statement with the binary constraint and a concrete finite approach to the limit.

## Checks fixed before computing

Try a finite construction on the five irregular stops and mixed targets from 75M including the endpoints. Independently verify the visible reductions and orthogonality by direct propagation and spectral phases to $10^{-8}$. Test an unseen interruption and a schedule collision. Compare the bound against regular samples, an analytic spectral distribution, and a deliberately invalid clock. For a finite lower bound try many required zeros of a positive trigonometric polynomial using a sine window. Check finite and limiting formulas independently. Retain any failure under approximate readings and quantify the precision needed.

For one prospective comparison preselect the first feasible small schedule from the analytic proof that excludes a calibrated root mean square spread of $1.8/\delta$ with a positive error allowance. Use a family risk at most .001 for a single test of all arm labels, temporal and readout calibration bias included. State the sample size before generating the synthetic trials. Use 20,000 tests, seed 75018. Other schedules explore the limit only.

## Finite design chosen from the analytic bound before sampling

Use the two gaps $\delta$ and $3\delta/2$ from the first feasible window, $n=2,m=3$. Collect the initial-arm or opposite-arm target at times $0,1,2,3.5$ in units of $\delta$, with labels $0,1,0,1$. Use the tangent lower bound on cosine instead of its weaker global quadratic. At mean variance at most $1.8^2/\delta^2$ at least one wrong-arm probability must exceed .000006. Allow absolute error .000001 per wrong-arm probability including timing and missed records. With 2,000,000 independent launches per time, reject only on zero wrong events at **all four** times. The worst-case size is at most $\exp(-10)<.001$ because at least one time must be bad. Test a noiseless alternative, a small error alternative, the statistical least-favorable relaxed null, and a false control that drops wrong events. This is an intentionally stringent design. A different schedule could need far less precision.

## Search log

~~~text
"Timed demolition measurements" arbitrary measurement times orthogonal no energy constraint arbitrary datasets proof
arbitrary times quantum evolution clock orthogonal states prescribed nonuniform times Hamiltonian finite spectrum distinct reading moments measurement
orthogonal clock states bandwidth quantum speed limit multiple mutually orthogonal times evolution Margolus Levitin average gap minimal energy variance orthogonal signals
"arbitrary" "time-independent Hamiltonian" quantum clock arbitrary prescribed trajectory quantum dynamics autonomy Hamiltonian on larger system exact discrete time dilations
quantum simulation autonomous control Hamiltonian clock arbitrary time dependent Hamiltonian dilating to time independent finite time observations
sampling nonuniform time orthogonality arbitrary spaced exponentials positive weight Fourier zero gap energy bandwidth Ingham measure
quantum speed limits many orthogonal states equally spaced moments variance minimum energy Margolus distinct states clocks 2026
"variance" "compactly supported characteristic" minimum variance Fourier support Boas Kac characteristic function π Gneiting
"minimum variance" bandlimited probability distribution compactly supported characteristic function root Poincare Ehm Gneiting Richards
"bound" samples orthogonal states separated nonuniform spaced quantum evolution bounded variance minimum time spectral zeros arbitrary target states clock
clock resource cost arbitrary sequence measured bit labels Hamiltonian "orthogonal" energy bandwidth nonuniform time data binary time series
Tchakaloff Richter theorem noncompact positive quadrature integrable arbitrary functions moments finite atoms Bayer Teichmann Corollary
"compactly supported" "Gneiting" "variance" Ehm theorem second moment characteristic functions lower bound one real line Bohnenblust
"Fejér" trigonometric polynomial first coefficient cosine nonnegative degree eigenvalue Boas Kac positive definite functions point values real line Kolountzakis Revesz
"π" "Lukacs" minimal variance "characteristic function" support compact Gorbachev uncertainty
Bayer Teichmann arxiv proof theorem Tchakaloff corollary noncompact support integrable functions
prescribed zeros characteristic functions minimum variance extremal probability measure trigonometric moments quantum speed limit multiple orthogonal times bandwidth
"Convolution roots" "second" "Ehm" extremal curvature zero probability density theorem 5.1 5.2 J Boas Kac Krein
"Convolution Roots of Radial Positive Definite Functions" pdf theorem Gneiting Ehm minimum second moment
"variance" "Boas" "Kac" characteristic function second moment minimum pi squared positive definite pdf Smith inequality
"Ehm" "convolution roots" Gneiting Richards transactions DOI S0002 theorem compact support eigenfunction
"Fejer's inequality" coefficients cos pi first coefficient trigonometric polynomial degree n numerical radius nilpotent Haagerup de la Harpe arxiv theorem 1
"finite" "arbitrary" quantum clock evolution distinct states orthogonal spacings binary times "energy" interpolation autonomous evolution Hamiltonian universal history state
"Bohman" "Papoulis" "Convolution roots" Theorem 5.1 5.2 4655 "minimizing" π2 lower bound
"time" "Bohman" "Papoulis" quantum speed limit minimal variance orthogonal time states energy spectral clock cost
"Timed demolition measurements" "arbitrary" dataset Hamiltonian state orthogonal times section II constraint unbounded energies Manos overlap realizations
arxiv "set of all" "timelines" compatible Hamiltonian bounded energy exact arbitrary state signals time translation dilation interpolation Fourier qubit 2026
~~~
