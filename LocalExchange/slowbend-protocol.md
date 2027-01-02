# 69S · Which receiver changes least as the ray turns?

31 December 2026 UTC · [Source bd078e04](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/bd078e04ca1b689f324c350961bcde2b1030efae) · [Plan](../RESEARCH_PLAN.md)

## Target

Keep a smooth nowhere-zero response as in [69R](skyport.md) with arbitrary direction-dependent gains. Normalize the entire success vector to a ray in finite-dimensional complex projective space. Minimize the largest rate of change of this ray in Fubini–Study angle per radian of propagation direction. Does degree two alone then force the ordinary three-component polarization overlap rule? Does minimizing mean squared change do the same? Evaluate the effect of restricting to two success amplitudes and the distinction from a physical selection law.

## Screen

* [Mera and Ozawa, Proposition 3 and Theorems 1–2](https://arxiv.org/pdf/2103.11583#page=5), [PRB](https://doi.org/10.1103/PhysRevB.104.045104), and [companion paper](https://doi.org/10.1103/PhysRevB.104.045103), relate Chern number, projective volume and holomorphicity. [Instanton example](https://arxiv.org/pdf/1209.3861#page=2), [Phys. Status Solidi RRL](https://doi.org/10.1002/pssr.201206394), treats minimum mean square hopping range. See [recent calibrated geometry preprint](https://arxiv.org/abs/2612.06307), abstract. These treat band geometry. The local inequalities are standard.
* [Calabi, Ann. Math. 58, pp. 1–23](https://doi.org/10.2307/1969817), [summary of local rigidity, p. 2](https://www.math.stonybrook.edu/~blaine/Calabi.pdf#page=2), already give the uniqueness of a full isometric holomorphic embedding. [Geometry of spin coherent states, §IV](https://arxiv.org/pdf/1710.11326#page=7), [J. Phys. A](https://doi.org/10.1088/1751-8121/aab349), gives the coherent sphere context. Use a direct polynomial or power-series proof in degree two.
* [Proposition 2.1, p. 3](https://msp.org/agt/2014/14-1/agt-v14-n1-p14-s.pdf#page=3), Algebr. Geom. Topol., cites Olivier and Gromov on the minimum Lipschitz constant of sphere maps of degree at least two in absolute value. Apply the factor of two between Bloch angles and ray angles. The premise is different from [68M](meridians.md), which uses the wave-shape sphere with an orthogonal antipode.
* Treat the ingredients and the resulting rigidity as established geometry. The test concerns explanatory usefulness for an optical boundary. Screen includes antecedents, later citations, indexed abstracts and accessible texts. No priority claim.

## Comparison before calculation

Use the degree two helicity on the *direction* sphere, with both complex conjugation conventions. Compare a full circular vector, a two-component squaring map, unequal weighting of three components, nonuniform reparametrization and a direction-dependent scalar. Test rates from independent normalized increments and analytic derivatives, projected solid angle and the mean squared derivative. Hold out perpendicular equatorial directions, antipodes, pole charts and random pairs. Refine angular steps separately. Seed 69019, algebra tolerance $10^{-9}$ and five standard errors on simulated means.

One test of the proposed minimum worst rate. For illumination first along x and a matched analyzer for y, register all accepted launches through that analyzer. Efficiency including gain and final readout .8 independently calibrated, absolute rate error .01 and a rival giving .01 true acceptance. Reject the minimum-rate rule at 65 or fewer matches from 600 independent launches. Missed signals are nonmatches. Require both directional errors below .001 and account for angle mismatch and calibration drift. No claim to establish optimality from one pair.

## Search log

~~~text
site:arxiv.org quantum metric Berry curvature inequality Kähler maps holomorphic Chern band flat ideal quantum geometry CPn topological volume Ozawa Mera
site:arxiv.org rigidity Calabi Veronese theorem holomorphic curves CP1 into complex projective space constant curvature degree two spherical metric spin coherent states
site:arxiv.org spin coherent states quantum geometric tensor metric curvature sphere helicity Veronese map minimal speed Chern bound
site:arxiv.org band geometry Chern number skyrmions Bogomolny bound CP n instantons quantum metric equality trace inequality topological action
site:arxiv.org degree 2 maps S2 to S2 Lipschitz constant minimal dilatation sharp bound topology antipodes Gromov
site:arxiv.org optimal Lipschitz constants degree two sphere maps lower bound Gromov 2026
site:arxiv.org "Veronese" "quantum" sphere geometry spin coherent states overlap Fubini Study metric Born rule 2026
Calabi 1953 isometric imbedding complex manifolds theorem rigidity projective space Veronese holomorphic Kähler CP1 constant curvature complex projective space
"constant curvature" holomorphic curves complex projective space unique Veronese theorem Calabi rigidity sphere rational normal curve Fubini Study
"degree 2" "dilatation" sphere "Lipschitz" Hopf Olivier Gromov lower bound even antipodes degree two sphere 2
"quantum metric" "Veronese" coherent states Chern bound complex projective line sphere spin embedding ideal bands
"Berry curvature" "Lipschitz" topological Chern number speed limit spin vector eigenstate overlaps 2026
"quantum volume" Chern metric 2026 equality holomorphic embedding CP1 isotropic rigidity calibrated bands lower bound
"even degree" "dilatation" map between spheres Olivier Borsuk Lipschitz constant two ratio minimal
"sphere" "degree 2" "Lipschitz constant" Olivier Gromov lower bound Borsuk-Ulam dilatation even theorem
"Olivier" "even degree" mapping sphere dilatation "2" antipodal degree result reference
Calabi 1953 "Isometric imbedding" theorem 9 DOI Annals projective complex manifold holomorphic embedding Veronese rigidity
"spin coherent" "Veronese" mapping CP1 Majorana states overlap coherent states phase 2026 quantum metric
site:arxiv.org "Chern" "quantum metric" "rigidity" equality bound 2026 quantum states Kähler ideal physical sphere responses
site:arxiv.org "quantum metric" "polarization" "helicity" photons Chern number spin coherent 2026
~~~
