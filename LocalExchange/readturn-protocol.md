# 80J · How far must a projective reading move a hidden arrow?

1 January 2027 UTC · [Source ea7b6fb0](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ea7b6fb099ed161b7fc92ac04fb61f005e8980aa) · [Plan](../RESEARCH_PLAN.md)

## Prior work and scope

Switch from two freshly prepared inputs to **two successive measurements on one qubit**. The setting $a$ is uniform independent of an initial unit arrow. The first answer is a sign Y. Let the arrow change before a fresh independent second setting $b$, with the second response given by hemisphere membership. Can a directly measured disagreement with the pole $Ya$ certify a mean angular movement, even without an assumed initial distribution? For a uniformly distributed first arrow and the usual sign rule, find a sharp mean and worst-case spherical movement consistent with the full qubit table. Restrict this first construction to a pair from the maximally mixed state. Try a third reading.

* [Kochen and Specker, J. Math. Mech. 17](https://doi.org/10.1512/iumj.1968.17.17004) via [Leifer, Example 4.6](https://arxiv.org/pdf/1409.1570#page=19) gives the sign response with cosine density. [32F](../Receivers/hemisphere-proof.md) uses inversion of the odd part and positivity to show uniqueness in the pure case. [Gautier and Le Pennec, Proposition 5](https://arxiv.org/pdf/1106.3503#page=5) gives the relevant hemisphere transform structure. Neither the classical qubit representation nor the inversion is new.
* [Ruebeck, Lillystone and Emerson, Quantum 4, 242 (2020)](https://doi.org/10.22331/q-2020-03-16-242), [§4.1.1, Eq. (16)](https://arxiv.org/pdf/1812.08218#page=6), redraw from the new cosine law independently of the incoming point. This works for arbitrary projective sequences. [Montina and Wolf, Theorem 1](https://arxiv.org/pdf/2307.03134#page=6) study entropy loss. [Tezzin, Amaral and Hance](https://doi.org/10.1103/65zd-1lys), [counterfactual Lüders argument](https://arxiv.org/pdf/2502.15615#page=15), consider conditional updating. We allow actual motion with no restriction to Bayes conditioning and measure displacement of an arrow, not entropy.
* Random hyperplane disagreement equals angle divided by π, a classical fact used e.g. in [Plan and Vershynin, §1](https://arxiv.org/pdf/1111.4452). The monotone transport of one angular coordinate is standard, see [Annals of Probability, Eq. (2.1)](https://arxiv.org/pdf/1310.0924#page=6), [journal DOI](https://doi.org/10.1214/12-AOP812). Compare [79E](hiddenplans.md) on a different cost for random instructions.
* Searches included hemisphere sampling, sequential measurements, transitions, minimum intervention, transport and sphere geometry, including subsequent work. No exact matched angular-cost test was located. Incomplete citation and full-text access. No priority claim.

## Frozen comparison

Use a maximally mixed qubit, rank-one measurements, no intervening rotation, two independent uniform axes. Record signs Y and Z. Primary observable is the fraction $D$ for which $Z\ne Y\,\mathrm{sgn}(a\cdot b)$. Treat unscored or missed records as disagreements for a conservative lower bound on movement. Compare a passive arrow, a minimum-motion update on a uniform initial ensemble, the known independent redraw and the projection law. Also use a fixed first axis with a different initial ensemble to challenge the need for randomized first settings. Hold out a third reading after two identical settings and a final tilt of 60 degrees.

Use a sphere simulation and independent two-component projector calculation, seed 80010, at least 200,000 pairs. Tolerance .006 for empirical probabilities and .005 radian for mean angular cost. Compare a discrete assignment and quantile integration on at least two resolutions, absolute numerical tolerance .002 radian for the refined optimum. Include the unmodified arrow as a broken control. At 6,000 independent physical pairs with absolute total bias .01, reject a **passive** sign model below a disagreement rate of .284 only if one-sided false rejection risk is below .005. Do not claim this gives experimental access to the hidden trajectory or rejects standard quantum mechanics.

## Search log

~~~text
site:arxiv.org "Kochen-Specker model" qubit measurement update rule disturbance hemisphere sequential projective measurement angular distance optimal transport distribution
site:arxiv.org hidden variable "qubit" "disturbance" sequential measurements ontological models Kochen Specker minimum invasiveness spherical angular distance state change
site:arxiv.org "Wasserstein" ontological models disturbance quantum measurements epistemic hidden variables Bloch sphere convex minimal motion
site:arxiv.org minimal ontic disturbance Leggett-Garg spin deterministic sphere reset projection Kochen-Specker model state update sequential measurement
site:arxiv.org "minimal measurement invasiveness" Montina qubit Kochen Specker entropy amount disturbance hidden variables classical spin measurements disturbance sequential
site:arxiv.org ontological models qubit measurement update uniqueness deterministic response hemisphere pure qubit postselection Lüders transformations Kochen Specker measurement update
site:arxiv.org "hemisphere" "measurement update" Kochen Specker model qubit ontological contextual projective instrument state-update qubit
site:arxiv.org "angular distance" "qubit" disturbance optimal classical model hidden variable Kochen Specker response sphere measurement change latitude
"Kochen-Specker" model "cosine" qubit after measurement hemisphere square root law update deterministic latitude disturbance
site:arxiv.org "hemispherical transform" inversion zonoids odd measures sign kernel projection random coefficients hemisphere uniqueness Funk Hecke
site:arxiv.org uniform hemisphere cosine weighted hemisphere minimally moving sampling uniform solid angle optimal transport angular measure radial hemisphere graphics sampling square root disk
site:arxiv.org "optimal transport" Lambertian distribution from uniform distribution hemisphere one dimension sphere displacement geodesic monotone rotationally symmetric normal distribution coupling
site:arxiv.org hemispherical sign tomography Kochen-Specker qubit optimal ontological measurement response unique model maximally mixed hemisphere post measurement contextuality
"Understanding sequential measurements" psi-epistemic models update Kochen Specker model Hamiltonian spin Wallach Ruebeck Lillystone Emerson
site:arxiv.org "ψ-epistemic" "state update" "Kochen-Specker" qubit sequential measurements resetting psi epistemic
site:arxiv.org "state update" ontological models qubit rank one measurement outcome disturbance Kochen Specker sequential 2026
site:arxiv.org "minimal" "ontological" hidden disturbance total variation Kochen Specker spherical representation quantum qubit measurement post measurement disturbance invasiveness model
site:arxiv.org "measurement disturbance" "qubit" sphere hidden variables model hemisphere measurement angle deterministic Kochen-Specker system Malus Law
site:arxiv.org hidden-variable model measurement sequential spin qubit disturbance minimal rotation Zanghi Bloch sphere cosine Kochen Specker hidden direction Montina
site:arxiv.org "hemisphere" optimal sampling cosine density Lambertian transformation uniform point hemisphere square root inverse sampling
site:arxiv.org "Wasserstein" "quantile" one-dimensional monotone rearrangement convex cost optimal angular measure p infinity all powers
site:arxiv.org "Wasserstein" "Kochen-Specker" ontic measurement disturbance least information erasure ontology maximally epistemic hidden variables quantum foundations single qubit
site:arxiv.org "minimal measurement" "invasiveness" single qubit hidden state optimal Bell sphere update projective measurement axial
site:arxiv.org classical simulations sequential projective qubit state update "memory" "Montina" ontological models 2026 next state reset disturbance measurement single qubit
site:arxiv.org "cosine" "Kochen-Specker model" unique qubit hemisphere measurement law maximally epistemic preparation simulation pair pure states
Ruebeck Lillystone Emerson "ψ-epistemic" "State Update" qubit Kochen Specker arXiv 2019 2020
site:arxiv.org Ruebeck Lillystone Emerson psi epistemic state update fails reproducing state update qubit Kochen Specker model exception rank 1
site:arxiv.org "Kochen-Specker" "state-update" qubit transition rule contextual ontic disturbance projection measurements ontological model reset
site:arxiv.org "Kochen-Specker model" measurement transformation qubit hidden disturbance deterministic sequential spin 2026 contextual
site:arxiv.org "Wasserstein" "quantile functions" L∞ one-dimensional transport rearrangement convex costs theorem optimal coupling
"Kochen-Specker" "square root" "hemisphere" qubit measurement update "disturbance" hidden models rotate geometric distance optimal classical measurement cost
site:arxiv.org "representation of quantum" deterministic sequential hidden variable qubit Kochen Specker convex-linear update quantum instrument disturbance ontological models single qubit simulation
site:arxiv.org "Kochen-Specker" "measurement" hidden variable qubit minimal change memory reset minimum disturbance sequential spherical optimal coupling Montina 2026
site:arxiv.org quantitative "Lüders" ontological model evidence rule Bayes no-go theorem new loophole incompatible projective spin response 2026
site:arxiv.org random hyperplane sign distance angular qubit hidden variables probability disagreement hemisphere spin expected outcomes projective measurements temporal correlations minimum disturbance uniform axis
site:arxiv.org "measurement disturbance" "ontological" sequential random projective qubit observables state change angles Leggett Garg metric probability sign
site:arxiv.org "disturbance" "Kochen-Specker model" minimal invasiveness ontic transition kernel contextual support rank 1 arbitrary preparation reset qubit Ruebeck
site:arxiv.org "random hyperplane" probability angle pi sign Goemans Williamson angular distance binary embedding theorem
site:arxiv.org temporal qubit spin "Leggett-Garg" minimal disturbance amount of change measurement hidden variable memory geometric angle averaged random setting
site:arxiv.org qubit correlation measurement induced disturbance average angle sign comparison optimal classical 1-π/4 spin hidden variable
site:arxiv.org angular distance cone sign probability Kochen-Specker hemisphere passive rotation qubit stochastic disturbance Montina Wolf 2025 2026
~~~
