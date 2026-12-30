# 44Q · Can the least information principle predict the unmeasured angles?

30 December 2026 UTC · [Source 09982e3](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/09982e3106f05f44e8e42d384b4d881e78fdb88e) · [Plan](../RESEARCH_PLAN.md)

## Literature checkpoint

Remove the global qubit probability table of [44L](bias-proof.md). Keep exact matching and opposition, isotropy and an exact short-angle calibration at every setting. Compare a local quadratic calibration alone to agreement on entire endpoint neighborhoods. Does minimization of classical mutual information select the rest of the cosine law? Look first on the two-sphere with hemisphere answers. Separate any lower bound valid for all records from optimization within this family.

* [De Raedt et al., Eqs. (11)–(13)](https://arxiv.org/pdf/quant-ph/0512233#page=3), [Computer Physics Communications](https://doi.org/10.1016/j.cpc.2005.12.013), and [44B](localangle-protocol.md) cover Fisher information and a triangle constraint. A minimum over classical records is a different optimization.
* [32F](../Receivers/hemisphere-protocol.md) tracks the known cosine model, [Aaronson et al.](https://doi.org/10.1103/PhysRevA.88.032111) on symmetry and [Gautier and Le Pennec, Prop. 5](https://arxiv.org/pdf/1106.3503#page=5) on hemispherical inversion of the odd part. Full data determine much more than a narrow band. Test the restricted radial problem by direct Abel integration.
* [Bloch sphere colourings, Theorem 1](https://arxiv.org/pdf/1307.6839#page=4), [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.90.062124), [Globe-hopping, Theorems 12 and 22](https://arxiv.org/pdf/2001.06442#page=8), [Proc. R. Soc. A](https://doi.org/10.1098/rspa.2020.0038), and a [recent manuscript](https://arxiv.org/abs/2603.08579) concern uniform launches on antipodal sets. The fixed-angle inequality for a step dividing a half-turn is prior. Compare [44K](region-proof.md). Check a relative entropy version using data processing.
* Related information measures include [Hall and Branciard, §IV C](https://arxiv.org/pdf/2007.11903#page=9), [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.102.052228) on one-sided dependence for CHSH, and [Banik et al., pp. 6–7](https://doi.org/10.1088/1751-8113/45/20/205301), with a .28-bit singlet model. Here the record is for a preparation and a single later analyzer. Search and citation trails include excerpts, abstracts and preprints. No priority claim.

## Comparison fixed before computation

1. Keep binary unconditional answers, no missed events, rotations and antipodal reversal. Use the standard spherical kernel $(1+\cos\theta)/2$ and the same intensity calculation plus Bernoulli readout for an ordinary wave. Challenge it by changing only the density deep inside the answering hemisphere. Try to prove the least information in this restricted class and give a bound without the shape restriction. Identify precisely where the triangle condition enters. Search for failure even under a smooth change of the density away from zero.
2. Use a primary endpoint band of radius $\pi/12$ and hold out $\pi/3$. Refine the width to zero, include $\pi/2$ and a straight uniform hemisphere. Compare direct integration, sampled independent directions and an inverse calculation, with deterministic resolved agreement $10^{-7}$. Keep a broken density control. Test the limit for a local quadratic response without assuming uniformity of the remainder.
3. For the held-out binary rate allow total absolute systematic error .005 on either model and seek conditional size and miss probabilities below .01 using all trials. Other widths and angles are diagnostics. Do not identify this classical optimization with a dynamical principle.

## Queries

~~~text
1 site:arxiv.org classical qubit simulation Kochen Specker model uniqueness covariant radial response Born rule partial angles hemisphere epistemic model min information
2 site:arxiv.org derive Malus law information minimization quadratic local small angle rotational invariance Fisher information binary Born law counterexample
3 site:arxiv.org minimal information capacity simulation qubit orthogonal distinguishability entropy fixed response hemisphere hidden variables great circle Kochen Specker comparison
4 site:arxiv.org non Born probability transfer minimum Fisher information binary angular reconstruction continuity Stern Gerlach Malus detector simulations locality
5 site:arxiv.org covariant hidden variables Bloch sphere hemispherical transform inversion odd functions local injectivity support theorem Rubin spherical cap hemisphere
6 site:arxiv.org hemispherical transform Abel inverse few angles Radon sphere truncated data local support hemisphere transform probabilistic binary choice model identification
7 site:arxiv.org sphere Kochen Specker generalized epistemic hidden variable model continuous isotropic qubits arbitrary preparation preserving orthogonal measurement
8 Minimum information state estimation angular local Fisher information Malus law quadratic postulates Tsirelson Born rule angular correlation derivations sphere
9 site:arxiv.org Rubin hemispherical transform odd cosine transform Radon support Abel spherical odd cap data dual pairs
10 site:arxiv.org Malus law derivation Fisher information De Raedt robustness Stern Gerlach angular correlation minimum Wootters qubit
11 site:arxiv.org normalized Haar measure hidden variable reproduces qubit outcome hemispherical quantum states uniform random sign Bell linear angular correlation hemispheres
12 site:arxiv.org cost minimum classical simulation partial quantum channel qualitative Kochen Specker psi epistemic qubit channel simulation mutual information
13 site:arxiv.org uniqueness qubit Kochen Specker model maximally nontrivial symmetric Aaronson Bouland Chua Lowther
14 site:arxiv.org constant Fisher information mixture binary outcomes finite angular constraints partial theta qubit probabilities
15 site:arxiv.org information lower bounds chained Bell inequalities measurement dependence local simulations deviation classical isotropic probability mismatch relative entropy data processing Branciard Hall
16 site:arxiv.org simulate singlet relaxing measurement independence minimum mutual information fixed settings Braunstein Caves angle chaining Hall Banik
17 site:arxiv.org maximally psi epistemic qubit classical channel near orthogonal information lower bound locality measurement dependence unidirectional secret bit
18 site:arxiv.org 0.279 bits one sided measurement dependence for singlet correlation minimal mutual information Hall Branciard spherical classical model quantum qubit communication Gisin
19 site:arxiv.org measurement dependence one sided minimal information CHSH chained arbitrary singlet qubit 0.27865 proof geometrical lower bound 2026
20 site:arxiv.org optimal 0.279 bits measurement dependence cost singlet classical lower bound one side all projective correlations angular distribution classical simulation 2025
21 site:arxiv.org maximal classical deviations hemispherical colouring angle fixed grasshopper sphere antipodal lawns fixed distance 2026
~~~
