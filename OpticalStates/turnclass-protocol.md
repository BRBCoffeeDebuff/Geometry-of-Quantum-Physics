# 43U · Can geometry fix the number of common phase turns?

30 December 2026 UTC · [Source f29084e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f29084ef1d07e234ae2c97751becb8e715b9f552) · [Plan](../RESEARCH_PLAN.md)

## Screen

Drop the calibrated common character of [43R](oneport-proof.md). Retain a single continuous controlled **vector** on the complex input sphere, with the weaker requirement that changing the global input phase preserves its output **ray**. Ask what fixes the phase winding, which outputs minimize the total disk cost over bases, and whether a single integer step follows from the number of available output modes. Test the effects of larger outputs, mixed signs and distorted phase references. Seek an actual quantitative estimate at one winding.

* [Neofytidis et al., Theorem 3.3 and proof](https://arxiv.org/pdf/2505.16285#page=13), [published](https://doi.org/10.1007/s00209-026-04156-8), relate fiber degree and pullback of circle bundle Euler classes for equal-dimensional closed oriented bases. The standard Hopf bundle, homotopy sequence and invariance of domain suffice for the injective equal-dimensional case. Topological winding is prior work. It is independent of how uniformly a physical phase advances.
* [D'Angelo, §3, notation before Example 3.1](https://arxiv.org/pdf/1705.06193#page=5), [Illinois J. Math.](https://doi.org/10.1215/ijm/1506067297), uses the homogeneous tensor lift of proper sphere maps. [D'Angelo and Lebl, §4](https://doi.org/10.1016/j.aim.2015.09.007) study proper holomorphic maps between balls. [Millot and Sire, Theorem 4.25](https://arxiv.org/pdf/1307.7015#page=23), [published](https://doi.org/10.1007/s00205-014-0776-3), discuss half-harmonic maps and Blaschke products. A phase loop on one circle by itself need not have uniform speed. Start without an analytic extension and check how much the joint measurement implies.
* [43R](oneport-protocol.md) gives the spherical representation sources. [43S](twomix-proof.md) handles the two balanced axes. [Quantitative rigidity on the two-sphere](https://arxiv.org/abs/2305.17045), preprint version, concerns a different gradient energy. Seek a bound using the measured spread of output rays. Public sources and partial citation trails, with no priority assertion.

## Frozen checks

1. Specify regularity, dimensions, and which phase is controlled. Test all input bases and try the two fixed bases separately at one turn. Seek equality and stability for a joint minimum, including a possible zero Fourier component. Try degree zero, sign reversal, a nonsingular projective distortion and a homogeneous higher winding. Separate the mean, speed and harmonic costs.
2. Compare a degree-one input pair, a degree-two symmetric tensor, and a ray-preserving phase distortion by direct recombination in two input bases. Measure fiber winding independently, recover a projective degree by oriented triangle phases, compare to the joint cost and signs of measured shifts. Test a folded band and refine input and angle resolution separately. Require $10^{-8}$ for resolved polynomial cases. Hold out degree three and carry a near-minimum bound through a smooth perturbation.
3. Primary comparison uses the degree-one identity with and without the same scalar phase factor $\exp(.6i\Re g_1)$ on the output vector of a balanced input with independent phase dials. Use an eight-setting grid per angle. Compare the probability outside the two allowed labels. Set one-sided size and miss .01 at total probability bias below .1 of contrast. State what a ray-only detector misses, how global phase is referenced and whether any universal physical unit was derived.

## Queries

~~~text
1 site:arxiv.org Hopf fibration fiber preserving map sphere degree complex projective space Chern class circle bundle fiber degree equivariant map
2 site:arxiv.org fiber preserving map degree circle bundles Gysin homotopy Chern class n times naturality lift projective space
3 site:arxiv.org continuous injective pure state projective map Hilbert space Wigner theorem invariance domain projective space homeomorphism degree
4 site:arxiv.org proper holomorphic ball maps origin Alexander rigidity continuous boundary sphere CR higher codimension Veronese D'Angelo
5 site:arxiv.org holomorphic proper ball maps invariant under circle homogeneous tensor sphere maps reduced unitary source rank degree
6 site:arxiv.org magnetic monopole Berry phase degree winding sphere band two level tomography Chern number map sphere quantum
7 site:arxiv.org circle bundle degree maps projective spaces equivariant winding Hopf invariant S^3 S^2 fibration topological degree
8 site:arxiv.org harmonic map energy projective space Chern number lower bound minimal holomorphic maps Kähler degree Calabi Veronese
9 site:arxiv.org analytic discs sphere degree harmonic energy Blaschke product winding half-harmonic maps S1 lower bound Fourier Brezis
10 site:arxiv.org geometric phase Berry bundle pure quantum states Wigner symmetries topology Hopf fibration Pancharatnam
11 rigidity unitary maps preserving Hopf circles projective spaces Dirichlet energy extremal homogeneous lift sphere holomorphic Hardy
12 site:arxiv.org monomial proper sphere maps homogeneous normalized Veronese embedding symmetric power complex projective Calabi
13 site:arxiv.org equivariant map between principal circle bundles Euler class Chern fiber degree Proposition multiplication
14 site:arxiv.org proper holomorphic maps balls homogeneous sphere maps D'Angelo  Veronese theorem unitary symmetry group all unitary source norm
15 site:arxiv.org complex projective space cohomology generator first Chern class tautological bundle CPn Hopf fibration
16 site:arxiv.org complex projective space topology homotopy equivalence Chern class degree self map homotopy standard complex conjugation
17 site:arxiv.org  Calabi rigidity Kahler projective spaces Veronese embedding induced metric holomorphic immersion CP1 CPn theorem
18 site:arxiv.org holomorphic proper maps unit sphere one frequency homogeneous H. Alexander automorphism ball circle action
19 site:arxiv.org invariant of bundle maps fiber degree circle fibration Euler class multiples Hammerlindl Proposition sphere
20 site:arxiv.org homogeneous proper maps between balls generalized Whitney 'homogeneous' norm V squared unitary equivalent tensor power D'Angelo
21 site:arxiv.org unitary equivalent homogeneous CR maps sphere ball tensor power homogeneous polynomial Veronese proper map lemma
22 site:arxiv.org torus harmonic complex unit sphere Hardy space positive Fourier components holomorphic invariant Rudin
23 site:arxiv.org projective map CPn Veronese quantum copies pure states phase winding polynomial no cloning
24 proper holomorphic ball map maps complex lines through origin to lines through origin homogeneous classification sphere D'Angelo unit ball maps
25 site:arxiv.org 'complex lines' 'lines' proper holomorphic mappings balls through origin projective planes rigidity rank
26 site:arxiv.org D'Angelo sphere homogeneous maps unitary equivalence polynomial symmetric tensor maps sphere H degree rigidity
27 site:arxiv.org harmonic map sphere preserve Hopf fibers holomorphic homogeneous projective map sphere circle fibers
28 site:arxiv.org quantitative rigidity near holomorphic sphere maps energy projection degree harmonic Hardy sphere vector holomorphic maps Dirichlet stability
29 site:arxiv.org almost holomorphic degree one Chern map lower bound quantum metric sphere energy bubbling conformal harmonic stability
30 site:arxiv.org rank one projection sample covariance concentration line frame bound mean orthogonal deficit state ensemble
~~~
