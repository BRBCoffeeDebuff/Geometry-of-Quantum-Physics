# 57P · What does a minimum-information record for noisy binary measurements allow?

31 December 2026 UTC · [Source 855c0be](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/855c0be7ea5ea1e5e701f02074b9036e23772f93) · [Plan](../RESEARCH_PLAN.md)

## Scope and prior work

Replace exact binary projective probabilities by the isotropic binary law of visibility $0<\gamma<1$. Require every analyzer to use the same classical preparation-dependent record, with an independent later setting. At the least possible uniform-input mutual information, determine which additional qubit measurements can be simulated. Ask whether even small nonzero contrast forces extra information for a trine at that same contrast.

* [44N](contrastcost-proof.md) derives an optimal smooth hemisphere density by spherical rearrangement and a bounded test kernel. [44L](bias-proof.md) separates its entropy and rearrangement losses. [44M](lean-proof.md) studied ideal binary stability. Check equality anew here. [Montina & Wolf, PRA (2014), Theorems 1 and 2](https://arxiv.org/pdf/1402.6299) gives duality and optimality conditions for classical simulation. [44N screen](contrastcost-protocol.md) records nearby finite planar work. No fresh claim for the binary information curve.
* [57O](extrarecord-proof.md) required perfect binary measurements for the quantitative bound. [57L](shadowmedian-proof.md) uses cosine-transform injectivity for the ideal recording law. Here its even part is smooth. Use spherical harmonics and prove the required nonzero Legendre coefficients. [Drake & Wright, §2.4](https://arxiv.org/pdf/2001.04557) concerns expansions of smooth radial kernels on the sphere in a different problem. Standard moment and compactness facts are mathematical tools.
* Searched by noisy classical cost, information, angular transforms, steering and compactness. Some query results were unrelated. Public manuscripts and earlier citation trails only. No claim of priority for an identity or its application.

## Decision before calculation

Compare conventional binary probabilities $(1+\gamma x\cdot y)/2$ and an additional trine at visibility $v$ with the best record for the binary family. Seek the maximal $v$ at that information budget, and a **strict** increase in the infimum for any larger fixed $v$ if warranted. Do not infer a positive gap merely from lack of an attaining model. Attempt a limit through more complicated records, accounting for measurability. Treat zero contrast and the ideal endpoint separately.

Check normalization and Legendre signs by two methods, independent hemisphere, noisy trine and nearest-label rates at $\gamma=.1,.5,.9,.99$. Require deterministic agreement to $10^{-8}$ absolute in resolved integrals and report conditioning as noise increases. Direct samples use seed 55716 and six standard errors plus five counts. One angular grid cannot establish a statement about every direction. Reject any numerical claim of a resolved lower bound on the extra bits without an explicit stability inequality.

## Queries

~~~text
1 minimum mutual information classical simulation noisy qubit channel depolarizing Werner projective measurements POVMs trine visibility Montina spherical optimal axially symmetric exponential cost
2 site:arxiv.org communication channel qubit simulation minimum mutual information noisy projective Werner state Montina lower bound entropy arbitrary POVM noise visibility binary projective trine
3 site:arxiv.org 'minimum' 'communication cost' depolarized qubit Werner visibility partial entanglement asymptotic simulation classical capacity Kochen Specker hidden variables exact
4 site:arxiv.org spherical harmonics Legendre coefficients kernel 'multiquadric' sphere sqrt positive plus dot product squared zonal coefficients finite moment Funk Hecke generalized cosine transform odd even injectivity
5 site:arxiv.org minimum quantum simulation classical information compactness lower semicontinuity mutual information probability kernel randomization prepare and measure hidden variable beliefs
6 site:arxiv.org lower bounds classical simulation qubit POVM noisy measurement exact hemisphere trine 'Werner' Montina 2026
7 site:arxiv.org Legendre polynomials integral (1-x^2)^j Gegenbauer connection Jacobi Pochhammer coefficient positive even spherical harmonics kernel generating function
8 site:arxiv.org classical quantum channel cost mutual information Montina noise qubit sphere direction non-projective measurements 2025 2026 cost classical simulation optimal protocol depolarized
9 site:arxiv.org weak lower semicontinuity relative entropy probability compact space variational formula KL weak topology lower semicontinuity probability dependent pair
~~~
