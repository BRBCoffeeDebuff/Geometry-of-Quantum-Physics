# 51R · Can the clock comparison be certified and tested on a finite grid?

30 December 2026 UTC · [Source d072564](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d07256488f8324d83d435e4750e93bdbab74152e) · [Plan](../RESEARCH_PLAN.md)

## One primary design

$B\le1/2$ above a known floor, arbitrary spectrum, $m=2$, $K=4096$ hidden cycles, 16384 equally spaced midpoint cells per half cycle, uniform independent choice of sign and cell. No early list, quantum memory or timestamps in the retained classical record. Allow at most 0.008 absolute advantage from all other imperfections together, conditional on independent calibration. Require a rigorous late error floor of 0.08 or report failure. Use 300 independent all-launch trials and the largest lower-tail binomial cutoff with probability at most 0.025 at that floor. Reserve 0.025 for simultaneous calibration failure. Report power at error 0.04. All other variants exploratory. No laboratory data.

## Literature and overlap

* [Temple inequality and extensions, §5.1](https://arxiv.org/pdf/2108.03663#page=10), [published](https://doi.org/10.1007/s00023-022-01178-w), [recent spectral Galerkin lower bounds, §2](https://arxiv.org/abs/2607.04247). Use standard residual and projection estimates to make the [51P](clockarc-check.md) and [51Q](foldclock-proof.md) numbers auditable. This is a certificate for this example, with no claim of a new eigenvalue method.
* [Discrete-to-continuous transition](https://doi.org/10.1103/PhysRevA.96.032319), abstract and §I, warns that a finite phase prior changes which covariant rules work. Here allow arbitrary decoding and pay explicitly to compare time steps by continuity. [Energy-constrained preparations](https://doi.org/10.22331/q-2017-11-18-33), abstract, and [leakage-aware random number generation](https://arxiv.org/abs/2612.03494), abstract, are neighboring tasks. An energy cap alone does not force preparations to be a free time orbit. Search limited to indexed and accessible texts.

## Frozen checks

Use an independent rational certificate for $m=2$ with at most 512 coefficients. Check the infinite tail analytically and the finite calculation without floating point. Seek $0.1044<e_*(1/2)<0.1045$. Include a deliberately incorrect vector, the known early orthogonal control, a small-grid failure and a direct binomial sum. Round error allowances outwards. Distinguish a numerical optimization from the integer proof. Give the smallest experimental interpretation consistent with the assumptions.

## Queries

~~~text
1 rigorous eigenvalue enclosures Temple Kato residual verified lower bound spectral gap self adjoint operator Toeplitz infinite numerical Lin Lehmann Behnke
2 site:arxiv.org rigorous lower eigenvalue enclosure infinite matrix Temple error residual compact resolvent analytic rational eigenfunction Schur complement spectral gap Temple
3 site:arxiv.org quantum phase estimation confidence experiment lower bound measurement uncertainty canonical phase likelihood energy coherent postmeasurement information calibration errors sample size time estimation optimal photon
4 site:arxiv.org energy constrained semi device independent random number generator optical phase overlap energy constraint hidden degrees of freedom experimental measurement compatibility photon average pulse preparations
5 site:arxiv.org phase uncertainty confidence interval quantum measurement discrete sampled time phase continuous approximation quantum speed observable mean energy average photon number
6 site:arxiv.org Kato Temple inequality lower bound spectral residual Rayleigh quotient theorem Hilbert space bound rigorous certified gap
7 site:arxiv.org quantum phase estimation discrete prior vs continuous prior average quantum energy constraint speed time discretization distinguishability total variation angle 2026
8 site:arxiv.org semi device independent energy bounded preparation games photon upper bound phase discrimination imperfect implementation 2026 finite sample
~~~
