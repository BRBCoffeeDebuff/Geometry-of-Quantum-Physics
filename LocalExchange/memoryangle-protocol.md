# 80N · How much extra preparation information buys a shorter turn?

1 January 2027 UTC · [Source 0ad7b7c0](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0ad7b7c054fac03eefd906dd038b27bc7bc38b3a) · [Plan](../RESEARCH_PLAN.md)

## Prior work and smallest claim

Use the original uniform preparation and final return of [80L](returncost.md). Now allow the hidden update to know more than the arrow. Under a hard angular cap $L$ ask for the least conditional mutual information between the input label and the new direction given the old one, for the **single** observed probability of a negative return. This is a distributional question. No identification with energy, experimental bit counts or the complete quantum channel is assumed.

* [Le, Tan and Motani, arXiv manuscript, Definition 5, Eq. (11)](https://arxiv.org/pdf/1410.2687#page=3) give conditional rate distortion via conditional mutual information. [Harremoës, Entropy 11 (2009)](https://doi.org/10.3390/e11020222), [Theorem 11](https://arxiv.org/pdf/0901.0015#page=7), solves the uniform compact group problem by a partition function. Here the invariant azimuth circle is coupled to a random height, a hard movement limit and a discontinuous sign loss. Check the reduction and attainment explicitly. The exponential tilt and information inequality are established ideas.
* [Hall and Branciard, PRA 102 (2020)](https://doi.org/10.1103/PhysRevA.102.052228), [section C on one-sided dependence, pp. 8–9](https://arxiv.org/pdf/2007.11903#page=8), optimize information in a Bell scenario. Here there is one qubit and the input and arrow already share information. [Montina, Eqs. (10)–(12)](https://arxiv.org/pdf/1206.2961#page=4) calculates their mutual information. We condition it out. [Montina and Wolf, Theorem 1](https://arxiv.org/pdf/2307.03134#page=6) treat measurement erasure. [Schlösser and Kleinmann, March 2026 preprint, abstract](https://arxiv.org/abs/2603.01255) bound classical communication for preparing and measuring quantum systems, without fixing this hidden input law or a movement limit.
* Followed simulation, information-theoretic cost, causal dependence and compact group literature. No matching turn-versus-extra-information formula was found in this sample. This would be an application of established methods. No priority claim.

## Decisions before computation

Keep the cosine input law and deterministic final sign. Allow arbitrary side memory and independent private randomness. Compare zero side information, unrestricted knowledge and a conditional information budget, distinguishing average information from a fixed memory size. The quantum benchmark is an ignored rank-one projection, negative rate $1/3$. Analyze the least information for meeting or exceeding this rate for $0\le L\le\pi/2$. Treat infeasibility and both endpoints separately. Check a counterexample to inferring a full conditional response from one number.

Check sphere quadrature by direct vector simulation with 240,000 or more draws, seed 80014, absolute tolerance .006 in rate and .012 bit in mean log ratio. Compare an independent finite channel optimization using actual direction grids, refine the mesh and test the coarser binary information bound. Include 35°, 45°, 60°, 75° and a held-out 51°. A feasible channel below the claimed minimum defeats it. For an illustrative separately fixed contrast at 45° and .05 bit, take 9,000 independent launches and reject at 2,700 or more negatives, with .01 total bias allowance. A null result constrains the joint assumptions only.

## Search log

~~~text
site:arxiv.org classical qubit hidden variable ontological models measurement disturbance minimal conditional mutual information amount memory simulation quantum classical channel Montina sign
site:arxiv.org "Kochen-Specker" conditional mutual information hidden variable qubit measurement angular disturbance minimum information memory prepare and measure Montina
site:arxiv.org "ontological" qubit "rate distortion" measure communication cost classical simulation side information preparation signal measurement updates ontic
site:arxiv.org quantum qubit classical simulation cost preparation channel "conditional mutual information" Montina Wolf non Markov measurement invasiveness sign
site:arxiv.org "measurement dependence" information cost quantum settings singlet Hall Branciard minimum mutual information hidden variable local models sign Kochen Specker
site:arxiv.org rate distortion with "side information" at encoder and decoder formula uniform angles sphere translation invariant group source torus distortion
site:arxiv.org rate distortion circle uniform source distortion excess angle probability invariant group Harremoes Haar Gibbs rate distortion compact groups
site:arxiv.org "rate distortion" sphere angle sign mismatch spherical cap source qubit hemisphere side information Bernoulli KL shared axis
site:arxiv.org minimum mutual information conditional probability event binary KL data processing Gibbs tilt information theory conditional rate distortion optimal transport
site:arxiv.org information optimal transport entropy regularized distortion probability spherical caps measurement disturbance invasive qubit
site:arxiv.org classical simulation qubits memory cost stochastic classical channel preparation fidelity mutual information random pure states 2025 2026 measurement model finite ontic
site:arxiv.org minimal measurement invasiveness quantum simulation amount information erased memory qubit Montina Wolf 2026 first measurement
site:arxiv.org conditional rate distortion function side information known both encoder decoder Gray theorem D tilted information conditional source coding nonasymptotic
site:arxiv.org "rate distortion" uniform source circle groups conditional Shannon lower bound explicit rate distortion invariant probability kernel Gibbs measure
site:arxiv.org "rate distortion" uniform angle binary distortion random coding source covering arcs Hamming continuous scalar uniform cap spherical source
site:arxiv.org "Kochen-Specker model" "conditional mutual information" invasiveness communication cost partially informed qubit information hidden process memory extra information ontological simulation 2026
site:arxiv.org "communication cost" "qubit" approximate prepare and measure shared randomness one way fidelity 2025 2026 simulation classical measurements ontological
site:arxiv.org "measurement dependence" binary settings mutual information KL event conditioning entropy data processing one sided source simulation upper and lower optimal 2025 2026
~~~
