# 61K · Can a detector with finite total mode sensitivity reach the fastest protected lag?

31 December 2026 UTC · [Source 0fbef821](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0fbef821578cf1a5b7b421d78410dd9a9bb12d49) · [Plan](../RESEARCH_PLAN.md)

## Hypothesis

Use [61J](coherent.md) on the causal half-line with a positive trace-class quadratic response $Q$ of unit trace. Each unit-energy temporal mode gives a relative analog response. The trace is total sensitivity over a complete orthonormal family. Require ordering for every input and every delay in a continuous interval. Test whether [61H's shortest mean](memory.md) for the normalized sensitivity over ages can be reached, or reached in the limit while retaining a positive response on even one optimized temporal mode. Preserve the cases of one fixed delay and a finite time grid as separate controls.

## Literature and scope

* [Van Enk, PRA 96, 033834 (2017), Eqs. 37–46](https://arxiv.org/pdf/1705.09033#page=5) explicitly integrates coherent mode effects over time and uses the purity of a normalized effect for the effective number of modes. [Raymer and Banaszek, Eqs. 5–12](https://arxiv.org/pdf/2008.09280#page=4) give the mode decomposition. These constructions and interpretations are prior work. See [61J](coherent-protocol.md) for publication details. [Gouzien et al., PRA 98, 013833 (2018), Eqs. 8–9](https://arxiv.org/pdf/1807.00722#page=3), [DOI](https://doi.org/10.1103/PhysRevA.98.013833), use timing weights diagonal in arrival time. Such a continuum multiplication effect can have infinite trace.
* [Tellgren, Kvaal and Helgaker, PRA 89, 012515 (2014), Theorems III.1–III.2](https://arxiv.org/pdf/1310.1246#page=3), [DOI](https://doi.org/10.1103/PhysRevA.89.012515), treat diagonal densities of trace-class kernels via factorization in another setting. We define the time density by a spectral expansion, avoiding evaluation of an arbitrary integral kernel on its null diagonal.
* [61H](memory-protocol.md) records the older scalar staircase optimum under two-sided constraints. [61I](remaining.md) treats the one-sided tails. Neither a scalar extremum nor the absence of a finite-rank solution decides the approach to that extremum by infinite-rank trace-class responses. Indexed searches across temporal mode selectivity, positive semigroups, shifts and density operators, including recent optics papers, are limited. No priority is claimed.

## Before computing

Prove or break a vanishing-purity statement for **all** near optimizers. Test an explicit family of coherent windows mixed over time, comparing direct response matrices with a distinct overlap integral. Use $w=1/4,D=1$ and hold out $w=0.81$. Refine windows separately from time sampling and tail truncation. Require eigenvalue/sign checks within $10^{-9}$ on exact finite models. Show what fails if only one delay is tested. State explicitly whether any precision conclusion follows for a finite experimental error in the mean.

## Search log

~~~text
optical temporal mode POVM finite trace detection operator trace arrival time purity tradeoff single photon temporal jitter mixed time translated response function
operator-valued temporal density positive kernel shift domination trace class operator unilateral right shift order survival semigroup observation time minimal mean delay
trace class operator positive integral kernel vanishing diagonal zero trace representation trace measure localized density expectation time position basis quantum optics compact multiplication operator
one sided translations positive trace class operators staircase optimal density mean no attainment semidefinite constraints translation invariant shift ensemble
trace class positive kernel inequality subinvariant state shift semigroup excessive operators Stein equation controllability gramian positive discrete shift
linear systems detector positive convolution amplitudes no enhancement near perfect efficiency instantaneous incoherent versus coherent optical photodetection time bin mode 2025 2026
site:arxiv.org single photon detector time jitter purity POVM effective dimension continuous modes finite trace response filter measurement purity uncertainty
site:arxiv.org purity and efficiency tradeoff passive quantum filter optical time resolution temporal modes optimal measurement projection bandwidth photodetection non attainment
site:arxiv.org trace positive trace class density operators integral kernel diagonal position density wavefunctions Cauchy Schwarz rho(t,t) quantum density matrix
site:arxiv.org positive density matrix kernel trace class diagonals density lemma Hilbert Schmidt representation quantum position-space diagonal
site:arxiv.org time diagonalization limit measurement repeated projections trace norm continuous open quantum system decoherence purity vanishing continuous spectrum
site:arxiv.org 2025 2026 detector measurement effects temporal rank purity photodetector time dependence time selectivity causal switching
~~~
