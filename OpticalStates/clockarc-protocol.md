# 51P · Can one connected arc describe the entire finite-energy frontier?

30 December 2026 UTC · [Source b156454](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b1564547bd95d6eb386161fd8429cc0e700081fa) · [Plan](../RESEARCH_PLAN.md)

## Fixed task

Keep [51O](clockrate-proof.md). Compare arbitrary possibly disconnected decision regions with an arc followed by nearest-candidate decoding. Try to obtain the exact error curve for every mean from one lowest eigenvalue on nonnegative harmonics. Determine whether any budget requires classical mixtures. Primary numerical target $m=2$, $B=1/2$, with $m=3,7$ at the same mean for comparison. Check larger budgets separately. For two, compare the two-level clock, the finite converse, and the two-sided shift control.

## Prior tools

* [Burchard and Hajaiej, Thm 2, Eq. 1.4](https://arxiv.org/pdf/math/0506336#page=4) on the sphere, and [Baernstein](https://doi.org/10.1080/17476938908814351) on the circle give the required rearrangement for a bounded kernel. Ordinary rearrangement of the amplitude alone, as in [51D](halfprice-proof.md), can destroy the one-sided spectrum.
* The operator is known in a different subject. [Gérard, Kappeler and Topalov, p. 4](https://arxiv.org/pdf/2006.11864#page=4), paragraph preceding the eigenbasis construction, state simplicity and nonnegative excess gaps of the periodic Benjamin–Ono Lax operator. See [Gérard, §2](https://doi.org/10.2140/tunis.2023.5.593) on the shift. Reprove the needed bounded case. A constant shift removes the mean potential.
* [Qian and Gagatsos, Eqs. 10–12](https://arxiv.org/pdf/2606.18169#page=3) use nonnegative cosine weights after a minus sign. An interval cost has signs of both kinds. [51E](softprice-proof.md) gives the supporting-line method with a different operator and a finite perfect endpoint. [Phase estimation references in 51O](clockrate-protocol.md) treat nearby concentration problems. Treat eigenvalue optimization, rearrangement and Carleson's formula as prior. The question is their consequence for the freely sorted classical record. Coverage restricted to accessible material.

## Audit

Require a proof over all records before interpreting a finite matrix. Check the eigenvalues by the shift identity, the error by independent phase integration, and the truncation by an analytic tail bound. Target $10^{-8}$ absolute residual on independent integrations and $10^{-4}$ absolute enclosure width for the primary task. Compare low-energy perturbation, a deliberately fragmented decoder and the early rotating measurement. A truncation witness is valid for its displayed energy only. No extrapolation from a finite basis to claim zero error.

## Queries

~~~text
1 Lax operator Benjamin Ono sharp step potential positive Fourier spectrum number compact resolvent eigenvalue perturbation shift simple ground state Hardy space
2 site:arxiv.org Benjamin Ono Lax operator periodic profile spectrum simple eigenvalues interlacing shift 1 theorem Hardy compact resolvent
3 site:arxiv.org symmetric decreasing rearrangement circle convolution Riesz inequality log f energy Dirichlet Carleson Hardy integral outer function Pólya Szegő
4 site:arxiv.org phase estimation Toeplitz lower bounded number energy ground optimal probe confidence interval phase error discriminator covariant Toeplitz operator step function
5 site:arxiv.org quantum phase estimation general cost covariant measurement optimal phase ground state support negative Fourier coefficients Hayashi representation 2026
6 Baernstein convolution circle rearrangement Baernstein Taylor inequality circle Riesz rearrangement strict on circle DOI
7 site:arxiv.org rearrangement inequality circle Baernstein Taylor Riesz kernel decreasing spherical functions theorem circle monotone rearrangement
8 site:arxiv.org Benjamin Ono periodic Lax operator discontinuous step profile piecewise constant spectrum explicit formulas eigenvalues eigenvectors step function asymptotic 2026
9 site:arxiv.org phase estimation optimum cost covariant confidence windows angle states minimum mean energy Toeplitz smallest eigenvalue confidence optimal qubit phase shift generator 2026
10 site:arxiv.org uncertainty relations angle number canonical phase minimum mean energy general cost optimal measurement geodesic distance Werner optimal uncertainty pairs error bar
~~~
