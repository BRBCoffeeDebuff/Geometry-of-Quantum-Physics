# 80X · Can an independent clock come from the same disk as the new arrow?

1 January 2027 UTC · [Source e3253863](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e325386382dabf294fe63c5175a78ec0e63b3a01) · [Plan](../RESEARCH_PLAN.md)

## Comparison and sources

Keep the [perpendicular initial state](midline.md) and last-axis freedom. Drop the uniaxial rate bound. Try two actual rotations. A first rotation about the known preparation direction aligns the transverse disk radius with the selected pole. A second rotation around the pole chooses the outgoing longitude. Compare a fresh random longitude, a longitude determined by the old arrow, and a quantized clock. Can every time bin predict the same pure later sign table? What regularity of a deterministic update on the sphere would force extra variables? Use ordinary projectors given the same clock and independent future analyzer as the shortest comparator.

* [Physically Based Rendering, 4th ed., §A.5.3, Malley's method](https://pbr-book.org/4ed/Sampling_Algorithms/Sampling_Multidimensional_Functions) gives cosine-weighted sampling by lifting the uniform disk. [80Q](freeaxis.md) already exploited independent spherical coordinates. [Ruebeck, Lillystone and Emerson, Eq. (16)](https://arxiv.org/pdf/1812.08218#page=6), [Quantum (2020)](https://doi.org/10.22331/q-2020-03-16-242), provide the fresh cosine reset.
* [Montina, Phys. Rev. Lett. 108 (2012)](https://doi.org/10.1103/PhysRevLett.108.160501), [Eq. (6) and subsequent invasive construction](https://arxiv.org/pdf/1108.5138#page=2), studies time-correlated classical noise for a qubit. The time in that formula labels two interventions. Here we register the rotation duration itself. [His earlier dimension theorem, §V](https://arxiv.org/pdf/0711.4770), [Phys. Rev. A (2008)](https://doi.org/10.1103/PhysRevA.77.022104), treats Markov simulation of quantum transformations. We ask about retaining an additional clock in a particular two-dimensional model.
* [Negro, Commun. Stat. Theory Methods (online 2022)](https://doi.org/10.1080/03610926.2022.2116284), [Theorem 3.2 in the open version](https://arxiv.org/pdf/2110.01441#page=5), states the classical area formula counting preimages. Combine it with the [pure-state sign inversion](../Receivers/hemisphere-proof.md). Test a finite number of time bins separately from a continuous timestamp. [Watanabe and Han](https://arxiv.org/abs/1904.09782) survey the interval algorithm, relevant to reusing uniform variables. Explore that link separately.
* The angular sampling, multiplicity theorem and state update problem are known. We did not locate this combined clock and hemisphere comparison in the searches below. Searches cover a sample of papers, including later citations and neighboring subjects, without establishing priority.

## Checks before computing

Generate at least 300,000 incoming arrows (seed 80024), compare Rodrigues rotations to a disk variable calculation and correct joint timing and later sign probabilities to .004 absolute. Resolve two, four and sixteen timing intervals. Test ordinary rates and held-out tilted axes including .41 radians. Deliberately use the same continuous angle to decide both time and longitude, and remove preparation knowledge by trying a tilted input. Check the fate of the [80W](earlytilts.md) comparison. Compare integrated Jacobians by refined finite differences where applicable. Include an explicit finite trial design only for a specified false rule. Distinguish time bins and the physical completion clock. No new evidence that a qubit contains any of these variables.

## Search log

~~~text
site:arxiv.org Kochen Specker qubit model deterministic update after measurement uniform disk projection sphere hidden vector measurement reset latitude longitude
site:arxiv.org "Kochen-Specker" model qubit "disk" uniform projection hemisphere transitive rotation measure postmeasurement update spin measurement sequential flower
Kochen Specker model determinism classical qubit spin measurement "uniform disk" hidden variable measurement model hemisphere new state update rotation cosine law
site:arxiv.org sequential measurements qubit simulation hidden variables rotation hidden Bloch sphere vector sign measurement update projective ontological model Kochen Specker time
site:arxiv.org classical simulation single qubit projective measurement update hidden variables deterministic rotation axis prepared state cosine hemisphere resetting deterministic angles
site:arxiv.org cosine-weighted hemisphere sampling projection unit disk uniform radius Malley method area preserving direction transformation
site:arxiv.org classical spin measuring deterministic rotation stopping time noncontextual Kochen Specker sphere hidden variable angular speed rotation measurement threshold
site:arxiv.org qubit "state update" Kochen-Specker sphere model qubit ontological models Montina deterministic post-measurement update simulation physical states
site:arxiv.org sequential qubit measurements classical simulation time evolution rotation quantum probability hidden variable Montina classical memory entropy cost
site:arxiv.org sequential spin measurement hidden variables deterministic dynamics apparatus angular waiting time rotation Bell qubit ontic state update
site:arxiv.org general qubit hemisphere response cosine weighted initial hidden variable independent uniform clock azimuth phase Kochen Specker 2025 2026
site:arxiv.org hidden variables "Kochen-Specker model" deterministic dynamics qubit measurement "state update" measurement transformation repeatability 2025 2026
site:arxiv.org Kochen Specker hidden variable disk "chord" qubit measurement deterministic state change affine rescaling unit interval qubit update repeated measurements
site:arxiv.org hidden measurement qubit uniform "chord" "disk" rescaling hidden variable measurements projection simplex Sassoli Bianchi Aerts
site:arxiv.org sampling Bernoulli probabilities by interval rescaling deterministic adaptive arithmetic decoding uniform variable exact random number generator Knuth Yao
site:arxiv.org "interval algorithm" "Han" simulation uniform random number arithmetic coding inverse transform conditional uniform random process
site:arxiv.org deterministic hidden variable model sequential measurements qubit uniform deterministic simulation arithmetic decoding interval renormalization affine map measurement probabilities
site:arxiv.org area preserving transformation disk qubit Kochen Specker deterministic classical simulation repeated spin measurement subsequent probability state rotation
site:arxiv.org hemispherical Kochen Specker model qubit geometric projection deterministic state update after measurement transformations classical apparatus pointer state memory
site:arxiv.org q-bit ontological state deterministic reset qubit Kochen Specker 2026 sequential measurement transformation Montina memory hidden variables
site:arxiv.org qubit measurement simulation conditional rank angle Lüders protocol ontological state qubit sequential measurement deterministic reset 2026 update memory fresh randomness
site:pbr-book.org Malley method cosine weighted hemisphere sampling projected disk
site:arxiv.org area formula countable fibers locally Lipschitz maps same dimension finite cardinality a.e. rectifiable sets change of variables Federer
site:arxiv.org Lipschitz pushforward absolutely continuous equal dimension almost everywhere finite to one preimage area formula metric measure rectifiable
site:arxiv.org deterministic splitting continuous random variable independent functions Lipschitz maps independent measurable atomless output dimension no go bit splitting
site:arxiv.org qubit ontological models ontic dimension equal dimension stochastic map smoothness information Montina no shrinking random variable response Kochen Specker deterministic updates
site:arxiv.org quantum measurement models recorded continuous variable ontic dimension entropy hidden variable instrument projecting pure states distribution independence no shrinking
site:arxiv.org deterministic measurement random clock time independence hidden variable temporal quantum instruments dimensionality pure state qubit
site:arxiv.org area formula Lipschitz functions countably many preimages equal dimension random samples exact source dimension impossibility lipschitz generators generative models absolutely continuous
site:arxiv.org "area formula" Lipschitz multiplicity functions cardinality sets dimension probability density random variable theorem Negro Federer
"Sample distribution theory using Coarea Formula" Negro DOI published
~~~
