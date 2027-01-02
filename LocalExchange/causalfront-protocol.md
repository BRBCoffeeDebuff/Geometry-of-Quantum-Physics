# 70M · Does a finite signal front force the light law?

31 December 2026 UTC · [Source f16189b3](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f16189b39e8e7c59b3ce97df965ff1f37da0b9b8) · [Plan](../RESEARCH_PLAN.md)

## Claim and comparison

Test locality as a replacement for maximal boundary coherence in [70L](jitterwave.md). In a homogeneous isotropic lossless scalar system on three-space take one nonnegative continuous angular frequency per wave vector with the two time signs. Require finite propagation of the **velocity impulse response**, including at arbitrarily small positive times. Does a tight front speed c determine the frequency? Test a massive wave with the same c and distinguish the local impulse response from a single frequency sign in the overlap experiment. Try weakening exact support to an approximate estimate.

## Screen before calculation

* [Stalker, Theorem 3, pp. 3–4](https://arxiv.org/pdf/1407.1900#page=4), preprint, proves a stronger one-time compact-support result for the pair of fundamental solutions of a positive self-adjoint scalar convolution equation on a line. This largely anticipates the scalar classification by restriction to lines. We will use short-time support of one kernel and an elementary [Bernstein estimate, p. 7](https://mathweb.ucsd.edu/~jsterben/240C/FT_on_Lp.pdf#page=7) for an error test. Infer signs from the nonnegative frequency square directly.
* [Johnston, §3.1, Eqs. (17)–(18)](https://arxiv.org/pdf/1411.2614#page=5), [CQG 2015](https://doi.org/10.1088/0264-9381/32/19/195020), gives the retarded massive scalar kernel including its interior tail. [Gavassino et al., pp. 2–3](https://arxiv.org/pdf/2307.05987#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.132.162301), discuss the failure of individual branches to propagate compact data causally. Later related results include [microcausality without Lorentz invariance, §5](https://doi.org/10.1007/JHEP07%282025%29188) and [Creminelli et al., Eq. (2.9)](https://arxiv.org/pdf/2611.17407#page=7), preprint on complex pole bounds. Their general settings need not have a single scalar branch.
* Checked local and nonlocal wave propagation, earlier and later causality work, Huygens tails, cosine families, distribution estimates and [our previous sign discussion](../Fields/sign.md). Accessible full texts, abstracts and citation links. No originality claimed for the counterexample or the basic classification. Remaining comparison connects these results to one observable on the expanding sphere.

## Fixed test

Use [70L](jitterwave-protocol.md) shells, weights, timing law, calibrated angular units c one, and an independently measured front. Against the massless hypothesis take a rest angular frequency of four. Compare positive-branch overlaps on the same shells. At calibrated gain .8 and total absolute per-launch bias .0005 reject below 840 matches in 24,000 independent launches, including all misses. Require both directional binomial errors below .001 for this pair. Check angular, timing and shell calibration outside the test. Derivative and tail variants are diagnostic.

Check finite propagation on smooth compact initial data with an independent space and time evolution and the retarded integral or Fourier solution. Refine space, time and angular integration separately. Test a nonlocal control. Target final field error below .002 in peak-normalized units, algebra and refined quadrature $10^{-9}$, five standard errors for sampling. Seed 70013.

## Search log

~~~text
site:arxiv.org finite speed propagation implies dispersion relation second order wave equation Klein Gordon multiplier compact support cosine theorem Paley Wiener
site:arxiv.org "finite propagation" "dispersion relation" nonlocal wave equation convolution Klein Gordon second order compactly supported solution peridynamics
site:arxiv.org "dispersion relations" "microcausality" free field single pole dispersion relation Klein Gordon 2025
site:arxiv.org causality dispersion relation "Paley-Wiener" local field theory COMmutator Klein Gordon compact support sine
"finite propagation speed" "peridynamics" compact support forces wave equation constant coefficients scalar cosine function generator
site:arxiv.org finite propagation speed derivative wave group second order operator local Peetre cosine family characterization
site:arxiv.org Klein-Gordon retarded propagator massive Huygens Bessel inside light cone explicit Green function 3+1
site:arxiv.org positive frequency single particle Klein Gordon Hegerfeldt causal localization propagation wave compact support
microcausality in Lorentz violating theories dispersion laws single pole Paley Wiener Creminelli Hui Nicolis 2026
site:arxiv.org "peridynamics" finite speed propagation linear equation Ross Stalker almost finite speed
site:arxiv.org "Paley-Wiener" "dispersion" "microcausality" preferred frame single particle
"finite speed of propagation" "convolution" cosine operators polynomial wave Klein Gordon peridynamics John Stalker
"finite propagation speed" "Peetre" elementary proof second order local operator cosine family wave equation
site:arxiv.org "retarded" Klein Gordon propagator dimensional reduction Huygens massive Bessel tail "light cone" Green function derivative Born Infeld
"Almost finite speed of propagation" Stalker multidimensional higher dimension finite range nonlocal convolution wave operator 2026
"finite propagation speed" "dispersion" Klein Gordon unique Lorentz causality scalar linear response finite speed support Stalker cosine wave
site:arxiv.org single pole real dispersion relation local quantum field complex momentum microcausality group velocity Creminelli causality Gavassino
site:arxiv.org "Huygens" "tail" massive Klein-Gordon retarded scalar field four dimensions Bessel functions Green Poisson Minkowski
"Bernstein's inequality" finite propagation speed wave group Fourier multiplier bounded cosine family dispersion relation second difference support quadratic
"Bernstein inequality" "dispersion" microcausality scalar commutator propagation finite speed bound derivative group velocity Klein Gordon spectrum compact support Fourier
site:arxiv.org Bernstein inequality entire functions of exponential type norm bounded derivative real axis Paley Wiener finite differences
site:arxiv.org Klein Gordon "Bernstein" finite speed cosine propagator sin multiplier compact support quadratic dispersion
~~~
