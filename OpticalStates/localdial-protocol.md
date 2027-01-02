# 49F · Can independent local dials mimic the entire three-sign table?

30 December 2026 UTC · [Source 9bc0c38](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9bc0c38fda8ab7c261a89d8a7eb543aa6dc7a471) · [Plan](../RESEARCH_PLAN.md)

## Prior and smallest claim

Keep the exact [49E target](twodials-proof.md), three independently chosen local equatorial angles and all sign and marginal probabilities. Drop the projected-arrow rule. Require a shared variable whose distribution may depend on the fixed preparation but is independent of all settings. Local response may be an arbitrary probability function of the instrument's own angle and the shared variable.

* [Cavalcanti et al., Theorem 1, multipartite extension and Example 3](https://arxiv.org/pdf/1512.00277#page=2), [published](https://doi.org/10.1103/PhysRevLett.117.190401), pass from finite measurement polytopes to continuous simulations, including noisy GHZ and W inputs. [Rational polytope construction and Appendix D](https://arxiv.org/pdf/2302.04721), [published](https://doi.org/10.1103/PhysRevResearch.5.043059), discuss exact certificates. [Symmetry reduction around Eqs. 13–16](https://arxiv.org/pdf/2310.20677#page=3), [published](https://doi.org/10.1103/PhysRevA.109.022205), uses orbit averages of deterministic strategies. The methods are prior work.
* [Tóth and Acín](https://doi.org/10.1103/PhysRevA.74.030306) give other three-qubit entangled states local for projective measurements. [Vértesi, Laskowski and Pál](https://doi.org/10.1103/PhysRevA.89.012115) show that certain triples of separable marginals can force nonlocality. The present pair data also fit separable products, so the latter implication cannot be assumed. Search limited to selected indexed sources and earlier and later references. No priority claim.

## Tests and stop rules

For this particular equatorial correlation tensor seek an exact construction on a circumscribed rational polygon, starting with a square and an octagon. Failure on unphysical vertices does not imply a Bell violation on the circle. If needed increase angular resolution or use a different ansatz. Check feasibility with a numerical program, then verify by exact arithmetic including every marginal. Compare the resulting rule against complex Kraus propagation for held-out independent angles, aligned and rotated dials, and erasure at efficiency .90. Check normalization and no-signaling at $10^{-8}$ or better, seed 4906. Include an incorrect extension of the projection law, a coarse approximation or a damaged certificate as negative controls. If predictions coincide, no sample size separates the models for those records. Reassess the prior proposed experiment accordingly.

## Queries

~~~text
1 Bell local hidden variable models multipartite qubits separable pair marginals entangled symmetric 3 qubit states local models equatorial correlations algorithm polytope
2 site:arxiv.org Bell local polytope finite measurements shrinking factor polygon equatorial local hidden variable exact rational certificates Hirsch Cavalcanti algorithm 2016
3 site:arxiv.org Bell locality fully symmetric three qubits local models multipartite projective measurements polytope shrinking factor GHZ W states 2025 2026 Frank Wolfe
4 site:arxiv.org local hidden variable model for multipartite state pairwise separable reduced states three qubit equatorial projection asymmetric response product signs depolarized W Dicke correlations cloner
5 site:arxiv.org symmetric three-qubit states local hidden-variable model genuine multipartite entanglement mixtures Dicke symmetric spin projective measurement all settings 2026
6 site:arxiv.org exact rational LHV decomposition Bell polytope verification finite multipartite correlations all equatorial measurements GHZ symmetry Designolle Frank Wolfe 2025
7 site:arxiv.org locality of qubit states finite shrinking factor local polytope algorithm exact local models separable marginal symmetric states three qubits projective measurements numerical certificate
8 site:arxiv.org 'fully local' 'symmetric' entangled three qubits all projective measurements GME Bowles Tóth local model 2016 2025 geometric
9 site:arxiv.org local hidden variable model phase covariant cloning Bell correlations equatorial spin clone-clone multi-receiver output qubits three parties extensions marginal
10 site:arxiv.org 2026 exact hidden variable models local polytope 3 qubits multipartite quantum Bell locality rational all projective measurements symmetric state finite measurement
11 site:arxiv.org polytope local hidden state equatorial qubit measurements regular polygon sec pi/2m localization shrink factor dimension 2 dichotomic measurements Werner LHV
12 site:arxiv.org Bell nonlocality witness third-order equatorial correlations Dicke separable marginals planar qubit LHV locality 2026
~~~
