# 35W · Is the missing phase equivalence a consequence of distances?

29 December 2026 UTC · [Source 1943c56](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1943c56142826203382fc2d0a0abf0739d54b99e)

[35V](scramble.md) needs equality between two preparations at the level of records. Replace it by a geometric condition on matched tests. Let $P_{ij}$ be the chance that preparation $i$ passes the measurement matched to $j$. Use reciprocal tests with unit diagonal and perfect distinction within an occupation basis. Ask whether $1-P_{ij}$ being a squared Euclidean distance forces the missing probabilities with only one-input wave calibrations. Is a triangle comparison enough? Work without a preassigned many-body Hilbert space, density matrices or a completeness assumption on the all-together probes.

## Closest work

* [Bavaud, Theorems 1–2](https://arxiv.org/pdf/1004.0089#page=3) on squared Euclidean distances, going back to Schoenberg and Young–Householder. [33R](../ActionScale/divide-protocol.md) used these for ratios of a vacuum response. [Gretton et al., JMLR 2012, Lemma 6](https://www.jmlr.org/papers/volume13/gretton12a/gretton12a.pdf#page=6) expresses a squared distance of ensemble means as a combination of within- and between-ensemble similarities. See [quantum embeddings](https://arxiv.org/pdf/2001.03622) for Hilbert–Schmidt distances. These identities and their kernel positivity are known.
* [Niestegge, Theorem 3](https://arxiv.org/pdf/2312.13213#page=13) derives an inner product giving the transition probabilities under order-unit assumptions, extra geometry and symmetric transitions. [Bit symmetry, Theorem 1](https://arxiv.org/pdf/2411.18589#page=6) takes a different symmetry route. These works assume a physical structure on a state space. Reciprocity alone for a limited list of instruments cannot assume their conclusions. [Coherent spin-state tomography](https://arxiv.org/abs/quant-ph/9906099) is precedent for probe spans under the Hilbert model. [35V](scramble-protocol.md) covers phase mixtures, optical inference and phase designs.
* Searched kernel representations, measurement geometry, self-dual probabilistic theories, coherent-state probes, mean embeddings, indistinguishable particles and later citations. Selected articles and preprints, with some indexed extracts. No priority claim. The limited task concerns one saturated ensemble comparison, a finite negative control from 35U, and error amplification for an observable test.

## Frozen comparison

1. Evaluate an ensemble of phase-shifted divided inputs against itself and against the corresponding sharp mixture. Use their centroid and test whether it can have different overlap with any other matched preparation. Compare centered positivity with full Gram positivity and ordinary triangle inequalities. Check which implication uses reverse calibration and assess a residual bound using only pairwise probabilities. State what is physically assumed by the new distance rule. Include phase under-sampling, zero response, orthogonal inputs, coincident points and hidden labels.
2. Reuse [35V's power vector](scramble-test.csv) $(.788675\ldots,.211325\ldots,0)$ with four phases, three units and the fixed mixer. Use two complete ten-state occupation bases (input and output) and four divided preparations. Construct the full probability matrix by independent optical amplitudes and by the one-input formulas where applicable. Substitute the rival of 35U only across the two occupation bases and its transpose. Check all triangles, minimum centered eigenvalue and the explicit negative contrast. Include three phases with a .37 offset, two phases, equal powers, the unshifted grid and a dense check. Require probability and analytic identities to $10^{-9}$. Use exact expressions where possible. Keep a failure case if ordinary triangle tests detect it.
3. For an operational witness use the difference of ensemble weights combined with a scalar multiple of the six-outcome sign contrast. Choose the scalar minimizing the unnormalized quadratic form for the predeclared rival. Normalize its positive and negative parts as two ensembles. Sample two independent signs uniformly, and for each sign draw one preparation or matched test accordingly. Score the product of signs times the pass flag. Use the midpoint between zero and the rival mean to test the distance inequality. Set bias to one tenth of the absolute rival mean and risk .01 per direction, with every launch counted. Compare with testing the phase equivalence directly. No laboratory data.


## Search ledger

~~~text
n8448  positive definite kernel transition probabilities quantum mechanics pure states reconstruction geometry self-dual generalized probabilistic theories frame functions
n8449  positive semidefinite transition probabilities operational states squared distances negative type Schoenberg quantum state reconstruction pure preparations reciprocity projective geometry
n8450  quantum tomography projectors coherent states symmetric bosons informational completeness SU(d) P representation signed pure state diagonal reconstruction spin coherent states kernel Gram matrix
n8451  self-dual cones properties transition probability Hilbert space states Gram matrix quantum foundations generalized probabilistic theories symmetric sharpness orthogonality orthotracial
n8452  geometry bosons noninteracting identical particles beyond quantum approach transition matrices positive semidefinite multiport generalized probability framework self duality
n8453  quantum mechanics reconstruction "positive definite" "transition probability" kernel orthogonality transition probability spaces Landsman generalized state spaces self dual
n8454  symmetric transition probability Hilbert space norm cone quantum mechanics self-duality Niestegge finite dimensional Hilbertian dephasing bit symmetry convex bodies
n8455  signed mixture representation spin coherent projectors dual basis reconstruct quantum states coherent states operators Weigert Amiet P functions coherent state tomography Gram
n8456  multimode bosonic SU(d) coherent state projectors span observables tomography particle separable bosonic states coherent decomposition signed ensembles Fock basis finite interpolation
n8457  measured transition probability kernel positivity negative type squared distances operational reconstruction quantum mechanics reciprocal state matching Gram matrix probability Born law positive definite
n8458  matched test transition probabilities mixtures Gram probability theory self dual operational postulate statistical overlap tracial inner product positivity spectrality Niestegge
n8459  operational equivalence ensembles Hilbert Schmidt distance classical shadows randomized fidelity overlap mean kernel maximum mean discrepancy positive definite quantum kernel preparations fidelity witnesses
n8460  multiphoton transition probabilities indistinguishable particles generalized probabilistic theories positive definite self-duality mutual constraints self-overlap theory beamsplitter time reversal
n8461  quantum probability distinguishability mixed state HS distance bounds measurement probability a given effect Cauchy ensemble equality density operators Bloch state projective measurement
n8462  Gretton A kernel two sample test Lemma 4 equation MMD JMLR 2012 squared maximum mean discrepancy pdf
n8463  "Quantum transition probability in convex sets" journal doi Theorem 3 Niestegge self dual
n8464  quantum embeddings for machine learning Gretton Hilbert Schmidt distance MMD kernel fidelity quantum states equivalence mixtures theorems quantum samples
n8465  operational transition probability state double stochastic matrices Gram Hilbert Schmidt overlaps transition probability self dual finite geometry quantum
~~~
