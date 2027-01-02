# 80A · Can one smooth reset hide the first answer throughout a whole experimental range?

1 January 2027 UTC · [Source 9a69a1f2](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9a69a1f2bdf868a6333f7030afca006a469cc6c7) · [Plan](../RESEARCH_PLAN.md)

## Smallest claim and originality screen

For fixed first split q and known minimum resolvable cap area $\epsilon>0$, seek one smooth Hamiltonian diffeomorphism of the two-mode sphere, independent of the realized next setting, making the threshold records exactly independent at **every** $p\in[\epsilon,1-\epsilon]$. Compare with [79Y](polememory.md) for the open interval and [79Z](twowindows.md) for a calibrated edge. No autonomy, duration or size bound on the Hamiltonian. No new random update, extra mode or outcome control.

* [Cristofaro-Gardiner, Humilière and Seyfaddini, arXiv:2102.04404 v3](https://arxiv.org/pdf/2102.04404#page=12), listed there as to appear in JEMS. Lemma 2.1 and its proof move equal-area discs on the sphere, with disjointness for the quantitative energy claim. Equal-area disc transport is standard. Our target disc need not be disjoint and must have exactly specified intersections with a continuum of nested caps. We seek an explicit transport and do not claim a new general extension theorem.
* Compare the [Knothe–Rosenblatt rearrangement, discussion on p. 3](https://arxiv.org/pdf/1205.1099#page=3) and the [cotangent lift of a diffeomorphism and vector field, §2](https://arxiv.org/pdf/0901.4586#page=2). Use monotone rearrangement of the first coordinate with inverse derivative scaling of the other coordinate. Both techniques predate the question. For an alternative route to correcting Jacobians see [Teixeira, Theorem 1](https://arxiv.org/pdf/1608.06213#page=2), [journal DOI](https://doi.org/10.3934/dcds.2017173).
* [Proposition 2.20 of arXiv:1611.06621](https://arxiv.org/pdf/1611.06621#page=10), [ETDS](https://doi.org/10.1017/etds.2017.132), approximates block slides on tori by analytic measure-preserving maps off small exceptional sets. Here require exact integrated frequencies on a restricted interval on a sphere, with smooth controls. [79Y](polememory-protocol.md) covers sequential qubit measurement and smooth dynamics. No exact detector statement located in the sampled literature. Citation and journal searches are incomplete. The claim may be a direct application of known geometry.

## Decision and checks before computation

Same ideal single-excitation inputs, mixer, no losses, independent settings, two registered labels and uniform memory area as in 79Z. Standard quantum and fresh classical predictions give four probabilities $qp,q(1-p),(1-q)p,(1-q)(1-p)$. A smooth deterministic map matching these on the whole range defeats any two-launch test there without an independent restriction on the map. To qualify, prove a global smooth extension with no jump at a seam or pole and check all nested areas, including both ends of the specified range. Hold q fixed between repetitions. Do not infer unlimited reuse.

Use q=.25 with $\epsilon=.02$ and hold out $\epsilon=.0002$ covering both 79Z settings and a second first probability .37. Compare independent integration of slices with a forward transformation of at least 200,000 uniform samples conditional on the first patch, seed 80001. Check angular support, Jacobian by finite differences away from the tips, inverse consistency and normalized areas at two resolutions. Target absolute errors below .0001 for deterministic overlapping probabilities, .002 for local Jacobians and .006 for empirical conditional CDFs. No fitting to records. Remove the area compensation near the poles as a broken control. Probe below the guaranteed range where 79Y requires failure. A proof of exact equality rules out any power beyond size on the specified interval even at infinite precision.

## Search log

~~~text
site:arxiv.org sphere area preserving diffeomorphism embedded disk same area transitive symplectic maps closed disks Hamiltonian isotopy equal area surfaces Moser
site:arxiv.org Hamiltonian equivalence smooth discs on a surface sphere displaceable discs same area embedded curves ambient isotopy Moser Jordan curves
site:arxiv.org area preserving diffeomorphism same enclosed area smooth curves sphere symplectic isotopy equal area Jordan curves simple closed curve S2 Hamiltonian
site:arxiv.org equivalence area preserving diffeomorphism parallel arcs curves equal area invariant measured Reeb graph surfaces area sphere classification Morse functions
site:arxiv.org sphere area preserving map two coordinates independent events latitude circle conditional cap probability all thresholds finite interval smooth measure preserving rearrangement
site:arxiv.org smooth mixing at prescribed finite scale perfectly mixed area fractions uniform slice conditional expectations subgraph symplectomorphism exact folded map marginals passive scalar exact equidistribution
site:arxiv.org Hamiltonian diffeomorphisms measured partitions redistribution probability exact finite equal masses equator sphere latitude S2 patch overlap independent
site:arxiv.org continuous coincidence of quantum and classical sequential detector probabilities deterministic classical model compact symplectic manifold smooth projective observable classical distributions cap measurements memory finite precision
site:arxiv.org "equator" Hamiltonian diffeomorphisms sphere smooth embedded circle area bisecting equator Hofer displacement isotopy
site:arxiv.org Hamiltonian packing equal area discs surface transitivity sphere shrinking disk "same area" area preserving curves Moser symplectomorphism
site:arxiv.org "Dacorogna-Moser" prescribed Jacobian support correction domain smooth area volume preserving transport theorem extension boundaries ambient isotopy
site:arxiv.org classical fluid rearrangement symplectomorphism diffeomorphism sphere exact independence two components marginals bistochastic smooth rotation caps latitude sector equipartition
site:arxiv.org Moser "same area" smooth embedded closed discs area preserving diffeomorphism Hamiltonian transitive sphere equal volume surface "disc" equator classification
site:arxiv.org exact transport by Hamiltonian smooth rearrangement equimeasurable functions sphere measure preserving "Rosenblatt" marginals symplectic rectangle area-preserving disk
site:arxiv.org "cotangent lift" interval infinitesimal generators Hamiltonian flow time-dependent compact support smooth cutoff diffeomorphism formula p coordinate base inverse pullback
site:arxiv.org "smooth" exact realization independent events smooth volume preserving transformations rectangles partitions Bernoulli diffeomorphisms block slides conditional distributions
site:arxiv.org "block-slide" volume preserving diffeomorphisms torus boundary independent finite partitions approximation by conjugation Banerjee transformations
site:arxiv.org symplectic "prescribed" joint distribution two functions independent moment map single Poisson manifold classical mechanics smooth sphere uniform conditional level sets
site:arxiv.org geometric mixing passive scalar transport smooth perfectly mixed fixed scale balls exact volume proportions regularity mixing unmixed strip
site:arxiv.org sphere probability detector contextual deterministic hidden variable model quantum measurement memory correlation smooth independent sequential measurement settings sphere cap
~~~
