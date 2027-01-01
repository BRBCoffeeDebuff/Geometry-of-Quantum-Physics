# 80C · Can an analytic reset match every listed setting exactly?

1 January 2027 UTC · [Source 5b290ab0](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5b290ab0c6be105731a5ab2fa7b51647e02cda9c) · [Plan](../RESEARCH_PLAN.md)

## Screen before deriving a finite comparison

Keep the same two-mode memory as in [80B](onetongue.md), one fixed first probability and a finite menu of distinct late settings known when designing the map. The later **choice** remains hidden until after the map. Test whether analytic area-preserving Hamiltonian corrections can enforce all the joint probabilities exactly while leaving a band with only two crossings per latitude.

* [Michor and Vizman, Acta Math. Univ. Comenianae 63 (1994), theorem part (4), p. 221](https://www.mat.univie.ac.at/~michor/n-trans.pdf) show finite transitivity even for global real analytic Hamiltonian symplectomorphisms. Point interpolation alone does not prescribe intersection areas. The relevant common idea is using enough independent infinitesimal motions.
* [Reddiger and Poirier, Theorem 1](https://arxiv.org/pdf/1906.03330#page=18), [journal DOI](https://doi.org/10.1142/S0219887823501372), gives a time-dependent transport theorem on submanifolds with corners. [Mosovsky and Meiss, Eq. (2.8)](https://arxiv.org/pdf/1005.0566#page=10), [journal DOI](https://doi.org/10.1137/100794110), compute lobe areas via action differences along special bounding trajectories. Here a fixed cap cuts a moving disc. We need the instantaneous flux through its fixed latitude arc and exact control of the other listed arcs.
* [80A](latitude-protocol.md) and [80B](onetongue-protocol.md) cover disc transport and polynomial approximation. Compare [Memory cost of temporal correlations, abstract](https://arxiv.org/abs/1902.06517) for a general operational setting. Ours allows continuous memory with unbounded precision and addresses just two fresh probes. No exact finite menu interpolation statement located in the sampled sources. Citation searches and publication checks are incomplete. The mathematical ingredients are old. No priority claim.

## Registered comparison

Standard independent single-excitation preparations give AA rate $qp$ for each late split. For the threshold alternative the required values are cap intersection areas. Any exact interpolation eliminates all statistical power beyond size for this pair-only comparison. Require an analytic map with a Hamiltonian realization, no dependence on outcomes or the realized choice and a check on other cap areas after each correction. Distinguish an analytic final map from any stronger claim on the time profile of the controls.

Start numerical checks with the rounded analytic test discs of 80B at sharpness 24. Use q=.25 at .2, .5 and .8. Hold out q=.37 at .16, .34, .55 and .79. Test polynomial angular flows by integrating the boundary and by transporting a uniform sample directly, seed 80003, at least 150,000 points. Separate boundary mesh and integration step refinement. Target deterministic overlap errors below .00001, sample errors below .006 and undesired off-diagonal response below .001. Remove one compensating zero as a broken control. Evaluate unlisted settings and reverse a flow. No choice of settings from simulation. These tests concern the correction stage only.

## Search log

~~~text
site:arxiv.org Hamiltonian perturbation change area intersection of two discs surfaces crescents flux integral Poisson bracket boundary endpoints cap overlap transverse curves
site:arxiv.org Hamiltonian diffeomorphism transverse curves area change flow integral differences endpoints variation surface action difference lunes Hofer norm
site:arxiv.org analytic symplectomorphism interpolation finite point jets sphere Hamiltonian real-analytic volume preserving finite sets transitive Michor Vizman Hamiltonian group approximation
site:arxiv.org analytic Hamiltonian diffeomorphism approximating smooth map exact area constraints finite moments symplectic approximation Moser implicit function theorem
site:arxiv.org analytic area preserving perturbation keep circles invariant finite harmonic Lagrange interpolation latitude sphere real analytic Hamiltonian flux exact
site:arxiv.org prescribe joint probabilities two observables symplectic manifold sphere crossing finite family cap intersection measures independent thresholds time evolution
site:arxiv.org Liouville equation flux change subset area moving domain surface Hamiltonian vector field Reynolds theorem transport turnstile area lobe endpoint action differences
site:arxiv.org area preserving point transitivity compact manifold real analytic Hamiltonian interpolation finite energy periodic orbits finite constraints on measure
site:arxiv.org Kolmogorov finite partition exact independence volume preserving analytic approximation symplectic finite time smooth sphere latitude cells events
site:arxiv.org analytic maps Hamiltonian volume constraints approximation with interpolation simultaneous level sets finite constraints parametric Moser real analytic flows
site:arxiv.org "real analytic" "Hamiltonian" n-transitive "analytic" transitivity approximation interpolation symplectic actions
site:arxiv.org hidden variables finite settings measurement partitions cap single qubit memory finite probability temporal correlations deterministic analytic Hamiltonian dependence
"n-transitivity" "real analytic" Michor Vizman Hamiltonian symplectic manifolds n-transitivity groups analytic diffeomorphisms
"area between" Hamiltonian trajectories flux regions angular Hamiltonian difference endpoints incompressible lobe area action transport turnstiles theorem Meiss
site:arxiv.org "lobe" "action" "flux" area Hamiltonian transport surfaces action-flux formula exact volume-preserving time dependent
site:arxiv.org sphere real analytic Hamiltonian area interpolation map "transitivity" "symplectic" Michor Vizman automorphisms infinite theorem real analytic
site:arxiv.org "Reynolds transport theorem" manifolds integral moving smooth domain general theorem boundary flux vector field differential forms
site:arxiv.org "transitory" transport Hamiltonian area "action" lobe integral Mosovsky Meiss flux endpoints
site:arxiv.org "Memory cost of temporal correlations" causal memory structure finite settings correlations theorem sequence
site:arxiv.org Crystalline finite dimensional Hamiltonian control joint probabilities prescribed partition overlaps finite precision sampling ontological models simulation restricted measurements thresholds
~~~
