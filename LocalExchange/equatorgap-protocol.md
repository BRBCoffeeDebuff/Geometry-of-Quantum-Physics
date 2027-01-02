# 80G · What can a bound on stretching add to the sixty-degree test?

1 January 2027 UTC · [Source f0017ca2](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f0017ca2ca2e53b679250342accb231e4446b797) · [Plan](../RESEARCH_PLAN.md)

## Screen

Keep the balanced [80E](middlecap.md) memory. Bound the angular displacement of each half by l, and the spherical Lipschitz constants of both maps from an endpoint to the middle by K. Seek a strictly positive quantitative surplus of AA over the protected cap alone at l=30 degrees for every finite K. Check how demanding a resulting measurement would be. No need to limit higher derivatives. The [80F](smoothturn.md) sequence was allowed to vary arbitrarily fast with phase.

* [Polterovich, Letters in Mathematical Physics](https://doi.org/10.1007/s11005-012-0564-7), [p. 3 of the preprint](https://arxiv.org/pdf/1110.5247#page=3), states the familiar fact that an equal-area dividing circle of the sphere cannot be displaced from itself by an area-preserving map. A single intersection with the original equator is all that is needed here. Compare [Polterovich and Shelukhin, arXiv:2610.31940, §1](https://arxiv.org/pdf/2610.31940#page=2) for the different metric of Hamiltonian oscillation.
* [Iyer, Kiselev and Xu, Nonlinearity 27 (2014), Theorem 1.1](https://arxiv.org/pdf/1310.2986#page=2), [DOI](https://doi.org/10.1088/0951-7715/27/5/973), bound a passive scalar mixing norm through the stirring field. [Bruè and Nguyen, Section 3, Eq. (3.16)](https://arxiv.org/pdf/1806.03466#page=18), [DOI](https://doi.org/10.2140/apde.2021.14.2539), discuss Bressan's mixing problem. Here only a single two-gate cell area has to match, under pointwise displacement and stretch caps on the sphere.
* Prior [middle cap screen](middlecap-protocol.md) and [smooth recovery screen](smoothturn-protocol.md) cover speed and regularity separately. Indexed searches and citation sampling were incomplete. No priority claim. Angular comparison by a dot product and propagation by Lipschitz continuity are elementary.

## Checks before computation

Use the usual pair of balanced fresh excitations with two exclusive ideal records versus one uniform closed memory. Compare a finite K to the unrestricted middle cap inequality. Analyze K=1,2,4,8,16 and large K for conditioning. Hold out nonconstant rotations about a horizontal axis whose angle depends on the component along the axis, with angular speed and derivative bounded independently. Check the proposed surplus by adaptive quadrature and two meshes, explicit spherical samples and simple rigid rotations. Use at least 160,000 independent uniform middle states per sampled case, seed 80007, .006 joint tolerance and absolute integration tolerance $10^{-7}$ after refinement. Try removing the stretch limit by comparing the smooth high-frequency controls. No empirical inference from points of a fixed grid.

Use one prospective design at K=2 and l=30 degrees. If the proved surplus is g, allow total mean bias g/5, reject the stretched-memory hypothesis below .25+g/2 and require a Hoeffding one-sided risk of .005 or lower on both sides. Record the required pairs even if impractical. All trials including misses count. A small positive bound is not evidence that the claim is experimentally useful.

## Search log

~~~text
site:arxiv.org quantitative obstruction displacing equator sphere Hamiltonian speed area preserving map bounded Lipschitz constant curves intersection rigidity waist hemisphere
site:arxiv.org "equators" sphere Hamiltonian Lipschitz geometry displacement curve intersections rotation distance transverse area lower bounds fixed point
site:arxiv.org optimal mixing incompressible bounded stretching bi-Lipschitz map quantitative mixing lower bound two colors disks permeability Yao Zlatos Bressan
site:arxiv.org rearrangement bi-Lipschitz scalar mixing sphere bound Lipschitz gradient field velocity step stripe optimal estimate minimum time mixed fraction
site:arxiv.org quantitative near equality sphere triangle inequality almost geodesic endpoint estimates Lipschitz uniform spherical distance midpoint observation caps
site:arxiv.org Hamiltonian diffeomorphism area preserving two hemispheres intersection geometric transfer of area equator nondisplaceability Lipschitz estimates optical mixing time
site:arxiv.org sphere two caps "equator" rotation volume preserving diffeomorphism bounded distortion angular displacement same region half map lower bound
site:arxiv.org speed limit perfect mixing bounded velocity gradient cutoff lower bound intermediate time maximum stretching phase space
site:arxiv.org measure preserving upper bound on stretch mixing Lipschitz flows transport lower bound Bressan mixing cost sharp double shear sphere optimal incompressible flow
site:arxiv.org isoperimetric deformation closed hemisphere equatorial fixed intersection sphere "Lipschitz" area preserving symplectic quantitative Lagrangian nondisplaceability
site:arxiv.org classical Hamiltonian overlap time maximal change rate binary observables speed limit Liouville bound regularity threshold phase space angular probability
site:arxiv.org geometric mixing in symmetric space hemisphere exact two colors 1/2 measure hemisphere sphere equator fixed point finite speed bound gradient
"nondisplaceable" "equator" S2 area preserving diffeomorphisms "area" intersection proof symplectic Hofer sphere
site:arxiv.org "equator" "area" cannot be displaced sphere displaceable sets hemisphere simple example symplectic S^2
site:arxiv.org "Lipschitz" "mixing" optimal cost universal lower bounds Bressan incompressible flow two colors time mixed perimeter
site:arxiv.org "Bressan" "mixing" bi-Lipschitz maps quantitative gradient growth exponential estimate elementary Littlewood Paley torus
site:arxiv.org maximum angular velocity Lagrangian trajectory distance quantitative cone spherical law cosines angular deviation uncertainty reachable sets time rigidity geometric speed limit
site:arxiv.org "Lipschitz" area-preserving map "sphere" displacement diameter hemisphere binary advection correlations finite time equator reciprocal quantitative gap
site:arxiv.org "sphere" quantitative Lagrangian intersection Hamiltonian area displacement Hofer geometry diameter equators 2026 bound angles
site:arxiv.org "sphere" "mixing" maximum transport distance overlap hemispheres initial conditions stretching angular speed limit Lipschitz norm classical detector
~~~
