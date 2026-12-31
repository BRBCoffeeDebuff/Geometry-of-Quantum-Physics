# 68Q · What can the complete record of two alternating filters ever distinguish?

31 December 2026 UTC · [Source 7d0fedf3](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/7d0fedf3161d422ddcfa5ec500580a9fbbe731e2) · [Plan](../RESEARCH_PLAN.md)

## Scope and prior work

Start in the accepted subspace of fixed binary P. Alternate Q,P,Q,P with ideal branch projection and a stable reference. Record the actual answer bits, allowing any of them to be missing. Compare all such records with a classical fixed random angle and independent draws. Seek the converse for every finite length with arbitrary outcome-dependent final erasures. Erasure here does not change the physical operation. Contrast a controller programmed to make exactly two repeats in four transitions, uniformly among the six patterns, revealing each actual answer with probability .90 independently. No claim that this controller is an ideal measurement.

* [Marriott and Watrous, Fig. 2, (4)–(5) and sequence formula](twoexits-protocol.md) establish the binary reduction. This part and the ordinary direct sum construction are prior mathematics. [Leonetti, Theorem 3](https://arxiv.org/pdf/1603.08442#page=4), [journal version](https://doi.org/10.1007/s13171-017-0123-5), characterizes finite Bernoulli exchangeability with a positive mixing measure. [Bassler, Appendix B](https://arxiv.org/pdf/2504.13646#page=5), [journal DOI](https://doi.org/10.1103/qxx1-xr44), uses the truncated Hausdorff problem in a different physical model. These distinguish permutation symmetry from the existence of a mixture of independent flips.
* [Vovk, §2 p. 2](https://arxiv.org/pdf/2305.05284#page=2), arXiv version, discusses bounded-mean scores under exchangeability. [Fan et al., Theorems 3.1–3.2](https://arxiv.org/pdf/2503.16098#page=14), arXiv version, use transport and duality for incomplete observations. The finite completion argument is an application of standard convex separation and selection, related to Strassen and Artstein. Unlike a fixed missing-at-random model we allow every deletion pattern conditional on the complete word. Search included later projection, detection-loophole and temporal-correlation work. Retrieved sources and indexing only, no priority claim.

## Before solving

Derive a necessary and sufficient population criterion and a single usable event score. Withhold the identity of the hidden angle. Count an incomplete trial if every compatible completion has two repeats. Compare the power available from complete trials only on the same launches. Keep every attempt. Budget .01 total unconditional score error, false and miss below .001. Freeze decision threshold using exact enumeration before random trials. Include deliberately selective loss and behavior that changes the retained dynamics, all missing, commuting limits, complex changes of basis, coherent input, and a held-out longer word. Compare direct matrix paths against classical draws and an independent linear program over observation completions. Refine continuous angle grids and random sampling separately. Tolerance $10^{-9}$ on identities and five standard errors on grouped diagnostics, seed 68017. Decide whether any longer two-setting trial could break the equivalence under the assumptions.

## Search log

~~~text
site:arxiv.org alternating binary sequential quantum measurements two projectors outcomes "exchangeable" classical hidden process de Finetti quantum measurement
site:arxiv.org two projectors "Jordan's lemma" classical simulation sequence of projective measurements fixed two projectors transition probability
site:arxiv.org temporal binary projective measurement sequences classical simulation flip probabilities Markov chain repeatability qubit two axes unlimited
site:arxiv.org alternating projectors measurement sequences outcomes agree disagree random independent hidden angle Marriott Watrous version eigenbasis measurement
site:arxiv.org finite exchangeable Bernoulli mixture extendibility Hausdorff truncated moment problem positive semidefinite necessary sufficient Hankel binomial Wood
site:arxiv.org mixture binomial finite moment Hankel conditions convex set truncated Hausdorff finite extendibility de Finetti sequences
site:arxiv.org exchangeable sequences mixture of bernoulli moments necessary and sufficient infinite extendibility diagonal finite probability distributions
site:arxiv.org 2026 temporal process probability mixture binomial projectors two dichotomic sequential measurements classical simulation
site:arxiv.org "truncated Hausdorff" H(n) positive matrices necessary sufficient odd even Curto Fialkow moment sequences 0 1
site:arxiv.org Hankel moment conditions Hausdorff [0,1] finite "binomial" mixture Bernoulli exchangeable sequence necessary sufficient PSD
site:arxiv.org characterizing infinite extendibility mixture Bernoulli moment problem Leonetti finite exchangeability theorem matrix
site:arxiv.org equalities between quantum probability sequence two projectors classical probability measurement histories alternating A B A B
site:arxiv.org "quantum" "projective measurements" temporal classical finite-state machines correlations two observables deterministic dimension bounds model quantum trajectories Kraus mixing
"Finite Partially Exchangeable Laws are Signed Mixtures of Product Laws" Leonetti publication DOI
site:arxiv.org tracial alternating projective measurement memory mixtures repeated transition finite "Bernoulli" de Finetti test two orthogonal projections
site:arxiv.org exchangeability exchangeable Bernoulli mixture e variables betting against exchangeability binomial distribution validity iid incomplete missing outcomes model
site:arxiv.org Bernoulli "mixture" arbitrary censorship lower bounds missing data partial identification domination moment cone tests Manski
site:arxiv.org e-values testing exchangeability binomiality maximum power Bernoulli counts universal inference finite exchangeability Vovk
site:arxiv.org detection loophole incomplete event efficiency bound linear programming temporal sequential quantum projection selective detection fair sampling
site:arxiv.org Strassen theorem coupling supported on relation finite set Hall inequalities optimal transport marginals test stochastic domination
site:arxiv.org random sets partial identification moment inequalities incomplete observations selection Artstein theorem random closed sets
site:arxiv.org partial data identification convex hull support functions random sets missing data bounds multinomial
site:arxiv.org incomplete data testing probabilities measurement outcomes erasures hiding correlations no detection loophole linear programs
~~~
