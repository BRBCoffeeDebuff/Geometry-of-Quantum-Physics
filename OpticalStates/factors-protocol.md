# 36P · Can we remove the special source in a multimode test?

29 December 2026 UTC · [Source 22fcfbf](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/22fcfbf7c399738b5512c32fdee3c850c366ef58) · [Source requirement](silent-proof.md#where-the-extra-input-comes-from)

Allow one unknown multimode preparation per test and any independent ordinary reference waves, vacuum, passive circuits, displacements and threshold outputs. Use the already derived integral and weak-tap inequalities. Can these circuits force positivity of a candidate optical table when its support is known to be finite? Does the proof extend when the input has an infinite tail? Keep separate projection on a restricted input space, synthesis of a state in the whole space, and consistency under independent copies of an unknown preparation.

## Prior work

* [36A literature](rays-protocol.md) and [Aralov et al., PRX Quantum 7, 020323 (2026), Theorem 1 and Lemma 1](https://arxiv.org/pdf/2507.19397#page=4) give the Waring decomposition and coefficient selection through a product of linear forms. This is exact synthesis with additions and additional projections. [Pregnell Ch. 3](https://arxiv.org/pdf/quant-ph/0508088#page=40) covers coherent auxiliary retrodiction in one mode. Reuse their polynomial methods openly. Ask what a product itself can do when the high degrees in its input are unoccupied.
* [Multiphoton, multimode classification, class of linear factors p. 3](https://arxiv.org/pdf/2502.05123#page=3), [multimode stellar geometry, factorization p. 7](https://arxiv.org/pdf/2511.02076#page=7), [orbits and factorization, introduction](https://arxiv.org/pdf/1807.03663) and [stellar representation and distance, preprint](https://arxiv.org/abs/1907.11009) cover factorization and robustness questions. Treat geometric fidelity witnesses, analytic evaluation in Fock space, Rouché's theorem and polarization of powers as prior. Distinguish fixed-degree algebraic nonfactorization from approximation with arbitrarily many factors. [36L screen](screen-protocol.md) covers the real probability representation and Husimi derivatives.
* Searched optical retrodiction, photon addition, coherent references, projections on truncated Fock spaces, polynomial products modulo degree, affine factors, closure via analytic zeros, Waring powers, later work and rank witnesses. Some papers accessible only by abstract or indexed page. No priority claim.

## Frozen tests

1. Try matching coefficients up to degree $N$ by correcting one homogeneous degree at a time. Check a zero constant, several modes and nonfactorable quadratics including $1+xy$. Test direct optical paths and higher-degree terms, a complex held-out case and a lower bound on the cost of unwanted tails. Identify precisely what assumption an occupation cutoff adds.
2. For the infinite case try proving a positive distance in Fock norm from products of arbitrarily many affine factors times a coherent exponential. Use a simple curved zero set such as $x+y^2/\sqrt2$. If a gap survives, test a thermally damped separating form as a counterexample for **one unknown input and ordinary reference waves**. Check positivity of all recorded patterns including displaced tests and marginalizations. Seek a failure with an additional nonclassical source. Do not extrapolate to arbitrary copies or nonlinear feedback. Target $10^{-8}$ absolute on converged tests.
3. Primary comparison. In the total-occupation-at-most-two space test the plus and minus superpositions of vacuum and one in each of two modes with a polynomial proportional to $1+xy$, a real reference of amplitude one and passive mixing. Require the matched first-mark pattern on designated outputs and quiet elsewhere. Use unit efficiency in the defined plane, midpoint, adverse bias at most one percent of the nominal gap and .01 directional risk. Compare a finite on/off approximation as a diagnostic. All other variants exploratory.


## Search ledger

~~~text
n8792  passive linear optics coherent ancilla arbitrary multimode finite superposition projection retrodictive state generation photon counting no single photon source polynomial Fock truncated
n8793  multimode stellar representation completely factorized polynomials affine factors projection finite Fock subspace stellar rank quantum optics preparation without single photons
n8794  approximation arbitrary finite jet holomorphic polynomial product of affine linear forms multivariate truncated power series logarithm Waring rank local ring products constants
n8795  bosonic quantum optics coherent ancilla linear passive no-go approximation multimode state projection factorizable decomposable homogeneous polynomial product constraints proof fidelities
n8796  phase space positive density matrix all passive linear optical photon counting coherent displacements Husimi hierarchy positivity entanglement witness bosonic indistinguishable separable testing
n8797  multivariate polynomial factorization modulo degree truncated ring product affine linear factors formal power series match jets log product Waring
n8798  site:arxiv.org stellar formalism multimode polynomials linear optics products photon addition projections arbitrary quantum state degree coherent addition passive circuits
n8799  site:arxiv.org projection arbitrary Fock states multimode coherent ancilla projective measurement linear optics retrodictive state engineering coherent probes photon counting
n8800  site:arxiv.org finite support truncated coherent state projections multimode zeros varieties product linear forms bosonic approximate non-Gaussian fidelity bounds
n8801  site:arxiv.org Husimi positivity quantum phase space all multimode derivatives displaced states passive linear optics analytic quantum characterization non-positive operators
n8802  limits products of affine linear forms several variables uniform compact entire functions zero set hyperplanes Laguerre Polya multivariate factorization smooth complex hypersurface Hurwitz
n8803  stellar rank multimode irreducible entire zero sets hyperplanes photon addition products linear forms closure fidelity trace distance quantum optics
n8804  factorable polynomials arbitrary projection single photon optics projectors nonclassical states witness fidelity entanglement product of affine creation operators zeros fundamental theorem algebra
n8805  multimode quantum state preparation passive linear optics photon addition product affine linear forms irreducible no go approximation fidelity maximum photon catalysis Chabaud linear factorization states
n8806  "product of linear forms" "truncation" polynomial any prescribed Taylor polynomial homogeneous parts Chow rank arithmetic circuits factorization approximative
n8807  product of linear forms elementary symmetric polynomials arbitrary coefficient truncation arithmetic complexity Ben-Or Waring representation symmetric gate products sums powers polynomial homogeneous component
n8808  site:arxiv.org retrodictive preparation arbitrary multimode state linear coherent single photon low Fock projection factorable polynomial rank states hyperplanes photon catalysis identical
n8809  site:arxiv.org stellar representation trace distance approximation stellar hierarchy closed states zero set Hurwitz non Gaussian witness geometric product several variables
n8810  site:arxiv.org stellar robustness inner product upper bound fidelity distance trace norm witnesses class non Gaussian photon added CV multivariate polynomial
~~~
