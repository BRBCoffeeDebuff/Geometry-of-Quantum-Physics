# 68O · Can uneven illumination imitate the return from a reset?

31 December 2026 UTC · [Source c6e6f9a7](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c6e6f9a7c16a325fc9ea560af0c88298cf6ccbb2) · [Plan](../RESEARCH_PLAN.md)

## Scope and prior work

Keep [68N](backfilter.md), three equal rank orthogonal filters P,Q,M and the four measured fractions. Replace illumination $P/r,Q/r$ by fixed density matrices supported on P and Q respectively. Compare two independent bias bounds, equal spectra, conditioning a **single common incident state** on the two filters, and a source commuting with all the filters. Seek a quantitative sufficient calibration from scaled purity, and an exact failure reproducing the reset readings. Test the smallest ranks. Do not infer a reset from failure of a preparation assumption.

* [Budroni et al., (7)–(8)](https://arxiv.org/pdf/1302.6223#page=3), [PRL 111, 020403](https://doi.org/10.1103/PhysRevLett.111.020403), give the sequential projection trace and moment approach with an arbitrary initial density. Here the question is what a common illumination or a measured purity buys for one particular four-path comparison. [Vidick, (2)–(3)](https://arxiv.org/pdf/2103.02468#page=2), [JMP](https://doi.org/10.1063/5.0056512), discusses the tracial structure underlying synchronous correlations. Our local filters have no synchrony test.
* [Coles, Cerezo and Cincio, (4)–(6)](https://arxiv.org/pdf/1903.11738#page=1), [PRA 100, 022103](https://doi.org/10.1103/PhysRevA.100.022103), give dimension and rank comparisons between trace and Hilbert–Schmidt distances. Use their elementary dimension inequality on the known preparation support. The [previous screen](backfilter-protocol.md) covers equal-rank overlap triples, isoclinic subspaces, moment bounds and alternating projections. Follow-up searches included temporal correlations, robust self-testing and mixed-state uncertainties. Indexed sources and accessible texts only. No priority claimed.

## Design before derivation and sampling

Keep the 4,11,9,9 weights and the .25, .745, .745, .25 reset example of 68N, .002 total unconditional instrumental bias, .001 error targets each. Try $r\operatorname{tr}(\rho^2)\le1.0001$ on each prepared subspace with larger values as stress tests. Distinguish preparation losses, conditional weights and downstream misses. Use a single primary test including rejected attempts. If an exact alternative survives under a common incident state, look for a weaker calibration or a geometry experiment avoiding a third probe. Compare conventional quantum trace and direct classical fields with same apparatus. Check separate eigenstate illumination, coherent illumination, unitary change of basis, a fully dark channel and nearly degenerate angles. Use seed 68015, five standard errors for simulated diagnostic means, $10^{-9}$ for identities and independent refinement where there is a mesh.

## Search log

~~~text
site:arxiv.org biased source illumination sharp projector overlaps tracial inequalities purity bound return probability sequential nonuniform mixed projection quantum principal angles
site:arxiv.org weighted states non maximally entangled synchronous correlations approximate tracial state Vidick overlap robustness
site:arxiv.org inequality tracial state trace norm distance from maximally mixed state purity trace distance sharp bound
site:arxiv.org weighted Ky Fan maximum sum eigenvalues projection state trace bound subspace majorization purity expectations
site:arxiv.org quantum source preparations equal overlap inequalities uncertain biased mixed preparations purity weighted subspace binary quantum filter transmissions classical waves
site:arxiv.org conditional probabilities sequential repeatability Lüders projections biased maximally mixed preparation same prior state quantum projection inequality
site:arxiv.org quantum measurements isoclinic conditional projection preservation switching order angles commuting density conditional states entropy norms
site:arxiv.org 2026 bounds purity trace norm trace overlap inequality noisy preparation quantum self testing
site:arxiv.org "trace distance" "maximally mixed" purity rank bound Schatten 2 trace norm Eq tight
site:arxiv.org "purity" norm trace distance quantum states Hilbert Schmidt rank bound Coles trace distance
site:arxiv.org same initial state sequential projective measurements constraints temporal correlations semidefinite hierarchy Budroni arbitrary Hilbert space
site:arxiv.org "synchronous" tracial projections representation finite dimensional Paulsen lemma trace
site:arxiv.org sharp uncertainty relations purity maximal probability many outcomes variance Hilbert Schmidt linear entropy state purity projector
site:arxiv.org robust inequalities using preparation trace distance error bounds witness context independent probability overlap tracial Klyachko states
site:arxiv.org Coles Cerezo "Upper Bound on the Trace Distance" rank Hilbert Schmidt distance
site:arxiv.org quantum correlations assumption common source measurement sequence temporal semidefinite Russell tracial projection 2025 2026
Coles "Hilbert-Schmidt" rank trace distance tight bound arXiv quantum information Cerezo 2019
site:arxiv.org "Hilbert-Schmidt distance" bound trace distance rank "Coles" tight states quantum tomography 2019
~~~
