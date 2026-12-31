# 29K · How much of a reverse wave must survive?

28 December 2026 UTC · [Source ea6fc81](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ea6fc8135a3b96f197666572405792af4c1db4bd) · [Memory comparison](memory-proof.md)

**Question.** Replace the microscopic reverse by a freshly prepared instrument. Specify exactly the task for which it stands in. Given one use of an unknown forward instrument, what common scale permits the weighted transposed operations with an extra failure result? Compare a wave coherent across all arrival bins, a promise of coherence only within known groups, a classical input, and a single known thermal preparation. Also solve the easier case where the forward matrices are known.

## Prior work and scope

* [Crooks, PRA 2008](https://doi.org/10.1103/PhysRevA.77.034101), [quantum operation time reversal](https://arxiv.org/abs/0706.3749), constructs a reverse relative to an invariant state. [Chiribella, Aurell and Życzkowski, PR Research 2021](https://doi.org/10.1103/PhysRevResearch.3.033028), [Theorem 4, §VII A](https://arxiv.org/abs/2101.04962), rule out a universal symmetry of all operations and discuss a scaled adjoint. [Faist et al., Nat. Commun. 2015](https://doi.org/10.1038/ncomms8669), [Eq. (2)](https://arxiv.org/abs/1211.1037), use the output operator norm on the input support in a work bound. Our scale is a probability normalization, with no conversion into joules.
* [Quintino et al., PRA 2019](https://doi.org/10.1103/PhysRevA.100.062339), [gate teleportation and Theorem 2](https://arxiv.org/abs/1909.01366), give the optimal parallel transposition probability for unknown unitaries, including one use. [Zhu et al., 2026 preprint](https://arxiv.org/abs/2602.05828), §III A, Fig. 1 and Theorem 1, give postselected transposition of a general unknown channel, distinguishing it from the inaccessible universal complex conjugate and adjoint. We use transposed Kraus matrices in spinless endpoint bases. [Li and Cheng, December 2026 preprint](https://arxiv.org/abs/2612.29409), Theorems 1–2, study normalized Petz reversal, a distinct target.
* [Albash et al., PRE 2013](https://doi.org/10.1103/PhysRevE.88.032146), [Eqs. (16)–(17)](https://arxiv.org/abs/1212.6589), and [Rastegin and Życzkowski, PRE 2014](https://doi.org/10.1103/PhysRevE.89.012127), [Prop. 1 and Eq. (32)](https://arxiv.org/abs/1307.5370), give the efficacy and nonunital correction. [Song, Naghiloo and Murch, PRA 2021](https://doi.org/10.1103/PhysRevA.104.022211), [Eqs. (13)–(14)](https://arxiv.org/abs/2102.01089), explicitly give a record-conditioned overlap using a completely mixed input. Apply that existing idea to the fixed weights from [29J](memory.md). Compare [Prech and Potts](memory-protocol.md) on conditional reversal.

Followed the gate teleportation and efficacy results into later channel simulation and process inference papers. Open manuscripts and indexed abstracts, with preprints distinguished from journal versions. The unrestricted and mixed-input constructions are prior work. Check the sharp interpolation for coherent groups, record weighting and a detector application. No priority claim.

## Comparison before calculation

1. Finite visible systems, common dimension n, orthogonal records b, arbitrary trace-preserving instrument when outcomes are summed. Known positive weights fixed independently of the instrument. Demand a physical success/failure measurement with a single input-independent scale c. Preserve subnormalized outputs, with an arbitrary external reference where applicable. Allow one ordinary forward use, independent ancillas and measurements. No inverse access, training or postselection without counting failures. Include replacement channels as a stress case. Compare the best possible c when the matrices are known. A fit to one known mean cannot certify the map.
2. Use n = 6 and partitions 6, 3+3, 3+2+1, 2+2+2 and six singletons. Include rank-one resets with uniform and concentrated intensity, the identity and random complex instruments with several Kraus operators per flag. Compare full density evolution and a separate formula to $10^{-9}$. Break the block promise with a wave crossing two blocks. Check how the estimate changes with the arbitrary basis, phases and hidden memory dimension.
3. For a single thermal reading, try a completely mixed forward input and joint final energy and report. Verify [29I](exchange.md) and [29J](memory.md) using these measurements and compare resource counts. Try a simpler contradiction if a reported change implies a forbidden initial energy. Primary comparison is the whole and quarter devices, complete contact, uniform visible inputs. Use the event that a positive port report has final energy below the claimed unit at that port. One-sided size .01, power .95 and absolute rate uncertainty .001 accounting for calibration and lost records. Other simulations are consistency checks. Look for a case with wrong reports entirely inside the allowed support.
4. Keep a ledger of which assumptions were removed and which observations were added. Distinguish an experiment that implements a reversed map, one that estimates a statistic and a microscopic account of an irreversible event.

## Search ledger

~~~text
m4638  time reversal quantum instruments adjoint unital measurement time-reversed POVM transpose Crooks quantum channel Petz
m4639  probabilistic quantum operation realize time reversal nonunital channel subunital channels adjoint delayed choice Chiribella time flip
m4640  trace non increasing quantum operation adjoint channel success probability largest eigenvalue normalize postselected quantum map Kraus optimal simulation
m4641  weighted adjoint nonunital quantum maps Rényi work cost log norm completely positive map information battery Faist minimal work process eigenvalue
m4642  Jarzynski efficacy measurement quantum channel nonunital correction operator reverse experiment adjoint physically implemented Jarzynski equality nonunital channels Rastegin
m4643  optimal probability of time reversal of quantum operation reverse measurement arbitrary quantum instrument retrodiction maximal scaling POVM
m4644  fluctuation theorem measurement feedback Kraus adjoint summed not unital measurement reverse normalizing factors Petz thermal Kwon Kim
m4645  Chiribella quantum instruments time reversal doubly stochastic operations subunital measurement backward probability adjoint 2025
m4646  quantum simulation postselecting linear operators minimal normalization largest singular value dilation contraction wave optics subunitary SVD
m4647  classical reverse substochastic transition probabilities dephasing max diagonal relative entropy coherence channel nonunitality Jarzynski equally spaced energy measurement
m4648  generating function entropy production backward quantum map experimental adjoint implementation heralded failure rates weighted Kraus channels 2025 2026
m4649  quantum fluctuation theorem arbitrary measurement feedback Prech Potts supplemental measurement POVM adjoint reverse conditional weights success probability
m4650  Jarzynski efficacy parameter measured using maximally mixed state channel nonunital state gamma trace output maximally mixed experimental one time energy measurement
m4651  Jarzynski experimental protocol infer work using infinite temperature initial state maximally mixed final energy readout nonunital map efficacy average
m4652  experimental entropy production infer dissipated work without initial energy measurement nonunital maximally mixed initial state postselected labels feedback reverse protocol efficacy quantum
m4653  weighted quantum instrument reverse efficacy Gibbs average multiplier channel on maximally mixed state coarse energy measurement distribution label fluctuation theorem measurement and feedback work
m4654  optimal cost thermal expectation positive operators arbitrary Gibbs states simulability norm minimization matching mean convex hull excluding coherences
m4655  conditional fluctuation relations measurement with feedback postselection weighted exponential average single energy readout dependence initial thermal states Jarzynski non-unitality
m4656  thermal operations work cost Faist resource theories entropic channel capacity process logarithm maximal eigenvalue map identity quantum channel deterministic reverse work
m4657  quantum time reversal physical operations adjoint map nonunital channel theorem Chiribella Liu mapping all operations backward subnormalized 2026
m4658  measurement of work final energy joint label without initial measurement impossibility work distributions allowed support constraints invalid initial energy final points calorimeter
m4659  Jarzynski effect channel using maximally mixed output endpoint hidden variable measurement error detect forbidden work transitions without initial measurement
m4660  minimal range unbiased estimator black box classical quantum channel linear functional maximally mixed state channel testing semidefinite cost observable norm
m4661  postselection optimal probability adjoint quantum channel normalized by identity nonunital arbitrary CP instrument physics time reversal non-bijective 2026
m4662  optimal probabilistic transposition of unknown quantum unitary single use success d squared Quintino Theorem optimal one query gate teleportation
m4663  universal probabilistic exact transpose quantum channel black box unknown channel optimal success d^2 theorem Zhu Zhen adjoint transpose 2026
m4664  quantum channel transpose restricted input subspace coherent blocks one slot success probability postselected teleportation unknown channel block diagonal classical quantum algebra
m4665  optimal test overlap transpose with unknown state Bell projection probability maximum effect one copy restriction phase independent subspaces entangled effect
m4666  time-reversed channel supermap postselected teleportation heralded transpose known input thermal state diagonal restricted reverse programmable processor success probabilities Kraus operators input memory
m4667  universal channel transposition block diagonal algebra conditional expectation unknown quantum operations channel transpose classical output prior time flip normalized Choi projectors 2026
m4668  Quintino Dong probabilistic exact universal quantum circuits for transforming unitary operations optimal transposition theorem k uses 1909
~~~
