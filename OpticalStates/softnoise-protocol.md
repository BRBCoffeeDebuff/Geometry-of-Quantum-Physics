# 47F · Can a small correlation pay for itself?

30 December 2026 UTC · [Source db889cc](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/db889cc83be77fe2b2c3936babcdfe7efaaab142) · [Plan](../RESEARCH_PLAN.md)

## Question and scope

[47E](copyheat.md) showed a costly correlated preparation. Test the opposite claim for $N\ge2$ receivers with one equal-frequency oscillator each, identical thermal marginals, no squeezing, a common calibrated temperature, equal magnitude difference displacements, local record target $r$ each and retained visibility at least $\exp(-Nrd/2)$ with $d>1$. Optimize frequency as well as correlations. Count reversible preparation from fresh equilibrium and conditional signal energy. Assume ideal Hamiltonian control with a bath before encoding. Compare the sharp independent optimum. Exclude record recovery.

## Neighbors checked

* [Bruschi et al., (6)](https://arxiv.org/pdf/1409.4647#page=3), [published](https://doi.org/10.1103/PhysRevE.91.032118), separate free energy and correlation work. [Bakhshinezhad et al.](https://doi.org/10.1088/1751-8121/ab3932) study optimal correlation creation under unitaries. Our thermal operation allows bath contact and a cyclic change of Hamiltonian. The mutual information price is established.
* [Wißmann and Breuer §III, (27) onward](https://arxiv.org/pdf/1310.7722#page=3), preprint consulted, use collective quadrature characteristic functions to probe correlated environments. Related [dephasing and objectivity](https://doi.org/10.3390/e24020304) and [collision-model work, Eq. (9)](https://arxiv.org/pdf/2505.05433#page=6), [published](https://doi.org/10.1088/1367-2630/ae1b31), treat correlations and memory. See also the [47E energy and redundancy screen](copyheat-protocol.md).
* Missing combination in the material checked is an optimization paying both terms at fixed local record and fixed contrast with passive mixtures of thermal modes. Preprint and excerpt coverage only for some works. No priority conclusion.

## Decision before calculation

Look for a strict benefit with all costs included and a general reduction or counterexample. Check a held-out large array and small $r$, the zero-correlation optimum of 47E, changing displacement signs, and whether large arrays actually permit fixed contrast. Use independent covariance computations and a dense search to check cost to $10^{-6}$ or report convergence. Primary design $N=2,r=1,d=2$. Size a sign-reversal fringe check at .01 errors, .002 absolute bias, with no fitting to those trials. Diagnostic only. A cost saving need not be measurable with the same apparatus.

## Queries

~~~text
1 thermodynamic work cost creating Gaussian correlations thermal marginals optimal work cost passive bosonic modes fixed local temperature
2 site:arxiv.org thermodynamic work cost correlated thermal states Gaussian states bosonic modes mutual information Huber Friis optima
3 site:arxiv.org correlated environmental noise coherence visibility nonlocal memory effects dephasing thermal bosonic modes photon polarization
4 site:arxiv.org cost of creating correlations mutual information noisy Gaussian channels displacement energy thermal quantum Darwinism common environment collective dephasing
5 site:arxiv.org Gaussian common bath anticorrelated noise collective dephasing two qubits mutual information optimal environment correlations decoherence control photon path
6 site:arxiv.org tradeoff reversible work energy thermal Gaussian correlations records observers visibility quantum Darwinism multiple fragments
7 site:arxiv.org bosonic bath 'nonlocal memory effects' correlated Gaussian environments Breuer Laine Wißmann decoherence function squeezing
8 site:arxiv.org gaussian correlations optimal work cost bound creating correlations marginals thermal arbitrary temperature Landauer Huber 2015
9 site:arxiv.org correlated thermal ancillas non markovian quantum Darwinism initial correlations decoherence redundant environments 2026
10 site:arxiv.org thermal Gaussian non-Markovian environments correlated classical bath coherent states negative noise visibility collective dephasing
~~~
