# 39M · Finite action and finite energy together

29 December 2026 UTC · [Source 70c16e7](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/70c16e7ae9471e1979523bb5280642a7b111c687) · [Why action alone failed](ending.md)

## Claim and closest results

Same unit box, unit available return time and real signed integrals as 39L. Put an upper bound on the ordinary energy of the entire wave. Find the optimal action, quantify the error against the continuum problem and compare a two-level solution using exactly the same energy.

* [39L](ending-protocol.md) gives the unconstrained limiting density. [Kaltenbacher, Rendl and Resmerita, JIIP (2016)](https://doi.org/10.1515/jiip-2015-0087), [§3.1, Eqs. (19)–(21)](https://arxiv.org/pdf/1509.03093#page=5), treat quadratic optimization in a norm ball in the context of Ivanov regularization. Here the objective itself is a convex quadratic after removing the mean. This is standard constrained least squares.
* [Clason, Kaltenbacher and Wachsmuth, Inverse Problems (2016)](https://doi.org/10.1088/0266-5611/32/10/104004), [Proposition 3.1](https://arxiv.org/pdf/1507.08077#page=10), bound errors using residuals for quadratic regularization. [Feischl, Gantner and Praetorius, CMAME (2015)](https://doi.org/10.1016/j.cma.2015.03.013), [Theorem 3.1](https://arxiv.org/pdf/1408.2693#page=5), give estimates for weakly singular boundary equations. Try an explicit objective gap in this interval geometry using the Hilbert transform of the complete signal and the elementary cell Poincaré inequality. This is an application of residual estimation.
* [Costanzo et al., PRL 116 (2016)](https://doi.org/10.1103/PhysRevLett.116.023602), [Eq. (1)](https://arxiv.org/pdf/1506.00523#page=1), discuss a zero-area temporal mode around a resonance. Our area is the signed real field integral at zero absolute frequency, with an imposed history and return window. The two preparations cannot be interchanged. Screened regularized potential theory, trust regions, optical shaping, numerical control, citations and later indexed work. Available web and literature indexes only. No claim of priority.

## Fixed comparison

* Cap total energy at 2.25 in 39L units, leaving 1.25 for a return with area $-1$. The simple competitor returns at a stronger negative level for the first quarter of the return window and a weaker negative level over the last three quarters. These levels are fixed by the area and energy. Reverse their order as a broken control. Also compare to the lower-energy flat return and to the 39L staircase which might exceed the budget.
* Primary engineering criterion is action within 0.03 of the true optimum at the cap after adding 0.005 absolute measurement error on the simple return. Retain a failure. Give independent numerical and continuum errors. Aim for a continuum objective gap below 0.001 at the primary budget. No sampled inference. Diagnose total budgets 2, 2.01, 2.1, 2.5, 3, 4 and an infeasible budget. No switching among variants for the primary comparison.
* Compare a spectral multiplier solve and direct optimization, refine cells separately, use an independent kernel or Fourier check and give a feasible waveform. Try a finite optimum with no active energy constraint. Do not identify an energy-limited solution with a maximum instantaneous power limit. Explain the physical cost of control.

## Search ledger

~~~text
n10149  "logarithmic kernel" Fredholm second kind Symm integral equation regularization constrained L2 norm logarithmic potential conductor capacity regularization boundary arc endpoint singularity
n10150  energy constrained pulse minimum action inverse frequency photon number prescribed history continuation recoverable energy field finite horizon H -1/2 norm bounded L2
n10151  Robin energy logarithmic potential minimization arcsine equilibrium measure L2 regularization surface resistance boundary integral first kind endpoint singularities Symm equation
n10152  trust region Hilbert space quadratic residual a posteriori error bound gap strong convexity regularization Lagrange multiplier norm constraints discretization convergence functional
n10153  site:arxiv.org Ivanov regularization trust region constrained least squares Hilbert space norm inequality optimality conditions quadratic functional error bounds residual
n10154  site:arxiv.org "Symm" weakly singular integral equation logarithmic kernel capacity open arc residual estimate Galerkin L2 interval endpoint
n10155  site:arxiv.org "Ritz" "Ivanov" regularization functional a posteriori error estimators inverse problems duality gap Morozov Kaltenbacher
n10156  site:arxiv.org minimal photon number waveform broadband signal unipolar pulse energy budget zero integral temporal electromagnetic field slow compensation infrared 2026
n10157  site:arxiv.org mean photon number constraint energy quadratic band spectrum optical pulse inverse angular frequency pulse duration uncertainty principle minimizing photon wavepacket localized temporal optical
n10158  "Computing quasisolutions" Kaltenbacher Rendl Resmerita doi trust regions nonlinear inverse problems
n10159  site:arxiv.org logarithmic single layer acoustic open arc boundary integral residual a posteriori error Galerkin Symm integral equation residual weighted weakly singular potential equation H 1/2 theorem
n10160  site:arxiv.org trust region subproblem linear constraints least squares Hilbert space convex quadratic strong duality Lagrange dual norm ball explicit KKT theorem regularization 2026
n10161  "Hilbert transform" "Symm" Galerkin integral equations piecewise constants a posteriori derivative L2 logarithmic kernel Poincare inequality interval open segment energy Rudolf Kress
n10162  "residual" "logarithmic" single layer potential boundary element error upper bound Symm integral equation residual derivative local Poincare constant open arc a posteriori estimate theorem
n10163  site:arxiv.org logarithmic potential derivative finite Hilbert transform L2 Wirtinger inequality Symm residual single layer operator Laplace approximation error BEM 2026
n10164  site:arxiv.org "Reliable and efficient a posteriori error estimation" weakly-singular integral equations residual theorem derivative Gantner
~~~
