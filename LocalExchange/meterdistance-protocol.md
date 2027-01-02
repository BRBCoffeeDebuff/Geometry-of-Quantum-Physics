# 71G · How much can finite spacing change the joint table?

1 January 2027 UTC · [Source 5ead7144](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5ead71441e4ebc669c114fbfe302557900191eb9) · [Plan](../RESEARCH_PLAN.md)

## Minimal claim

Under [71F](threebins.md), with bounded effects in equal-time-centered double cones of radius r and spatial spacing d, seek an operator-norm error bound for the joint table relative to its infinite-separation limit. Need a bound uniform over the local apparatus effects. Do not assume conformal covariance for the unknown meter, or a mass gap. Check the role of **weak** locality against real Wick polynomials.

## Originality and closest steps

* [Fredenhagen and Jörß, CMP 176 (1996), 541–554](https://doi.org/10.1007/BF02099249) developed the chiral conformal cluster bound. [Jörß, pp. 3–4](https://arxiv.org/pdf/hep-th/9506016#page=3) discusses its charged extension. These treat a conformal theory with an energy threshold.
* [Buchholz, D'Antoni and Longo, CMP](https://doi.org/10.1007/s00220-006-0127-9), [§3.1, especially Proposition 3.1 and the length formula p. 9](https://arxiv.org/pdf/math-ph/0603083#page=9), give the exact product of modular quarter powers for nested intervals in positive-energy Möbius representations. Their inner distance is the log radius ratio for concentric intervals.
* [Longo, Morinelli, Preta and Rehren, AHP (2019)](https://doi.org/10.1007/s00023-019-00820-4), [Proposition 3.8, §4 pp. 15–16 and Corollary 4.3, (4.8)](https://arxiv.org/pdf/1806.04967#page=14), give the free standard-subspace machinery, double-cone duality and weights $h+k+1$ for helicity h. These apply to the **comparison** field, not a postulate of a Maxwell apparatus net.
* Looked at the original and later free helicity and modular references, spatial clustering and interval distances. Partial access to older texts. The intended use here is projecting weakly localized, scale-weighted meter vectors onto the ordinary Maxwell real spaces and converting the bound to a joint sampling budget. No priority claim.

## Predeclared quantitative controls

Enlarge both equal cones toward half the center distance, test whether each contributes a factor $(2r/d)^2$ in the first excited sector. Check the resulting singular-value perturbation with threshold .06, 30,000 independent pairs and .01 total bias as in [71F](threebins-protocol.md), reserving .003 for instruments at $d/r=6$. Test a smaller spacing where this conservative budget cannot be claimed.

For a separate check take the equal-time magnetic component along separation smeared with the unit-integral radial profile proportional to $(1-|x|^2)^3$ inside the unit ball. Compute normalized covariance at d=2.1,3,4,6 and held-out 10. Compare Fourier spherical integration with direct real-space averaging, two resolution levels each. Target absolute disagreement below $10^{-8}$ at refinement. Check ordinary Gaussian sign and even readings, two random sample sizes, five-standard-error tolerance, seed 71007. Challenge applicability by adding a common classical electronic variable outside the field. This is a test of the assumptions, not a counterexample within them.

## Search log

~~~text
site:arxiv.org conformal cluster theorem conformal nets higher dimensions Fredenhagen Jorss cluster estimate two point Casini Buchholz
"conformal cluster theorem" conformal field theory spacelike two-point bound conformal energy gap interval radius chiral nets
site:arxiv.org "cluster" "conformal Hamiltonian" double cones 4 dimensional conformal QFT correlation decay Buchholz norms conformal energy scaling
site:arxiv.org modular theory standard real subspaces conformal cluster estimate relative angle locality double cones conformal net circle rotation
site:arxiv.org Longo Xu mutual information distance bound conformal quantum fields double cones split property conformal Hamiltonian nuclearity Maxwell helicity partition
site:arxiv.org 4 dimensional "conformal" "cluster" correlation bound scaling dimensions smallest h conformal energy double cones Haag duality weak localization fields
site:arxiv.org massless helicity representations Maxwell field conformal Hamiltonian restriction Möbius lowest weight 2 double cone modular localization
site:arxiv.org "Maxwell" "standard subspace" double cones duality finite helicity modular localization BGL conformal group spacelike complements
"cluster estimates" "conformal" "Araki" modular operator correlation bounded operators higher dimensions Fredenhagen Jörß relative entropy
"conformal cluster" "Jörß" theorem cluster estimate real conformal field
"sharp" "conformal cluster" "standard subspaces" correlations conformal nets 2026
site:arxiv.org "conformal cluster" 4d cluster bound conformal QFT correlation spacelike operator norms
site:arxiv.org "Nuclearity and Thermal States in Conformal Field Theory" inner distance modular conformal Hamiltonian logarithmic product delta quarter
site:arxiv.org conformal Hamiltonian modular double cones delta 1/4 inner distance Buchholz D'Antoni Longo conformal net nuclearity separation
site:arxiv.org "duality" Maxwell double cones free field intersection wedge subspaces Maxwell Haag duality conformal invariance Leyland Roberts Testard
site:arxiv.org "Maxwell" "double cones" Haag duality proof Maxwell problem duality Lledo Brunetti modular localization real subspaces
site:arxiv.org "Haag duality" "finite helicity" double cones free field massless Cauchy subspace wedge duality Tomita Fock
site:arxiv.org standard subspaces conformal group conformal distance modular compactness inner distance norm correlation localization operator bounds Longo 2026
site:arxiv.org "cross ratio" "conformal Hamiltonian" "modular" inclusion compactness radial quantization double cone split property correlation entropy
~~~
