# 43S · Do two input bases suffice to constrain the preparation?

30 December 2026 UTC · [Source b457a1d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b457a1d2345a04ef8db46b2f091f45d063f59978) · [Plan](../RESEARCH_PLAN.md)

## Question and prior work

Keep the calibrated vector map, coherent register, independent phase dials and continuous inputs of [43R](oneport-proof.md). Restrict to two complex coordinates. Use the ordinary basis and a fixed balanced mixer on the inputs. How much of the squared distance to a complex linear map can be seen in the average fraction of readings outside the two single shifts? Try to pass both tests with nonlinear maps at arbitrarily high degree. Separate harmonic resolution from the number of bases and the number of sampled inputs.

* [Hokamp, Theorem 2.6](https://arxiv.org/pdf/2011.05272#page=3), manuscript quoting Nagel and Rudin, gives the sphere decomposition in [43R](oneport-protocol.md). [Haagerup and Schlichtkrull, §2 and Theorem 2.1](https://arxiv.org/pdf/1201.0495#page=3), [Ramanujan Journal 33](https://doi.org/10.1007/s11139-013-9472-4), give the spin polynomial rotation and bounds on its coefficients. A balanced mixer permits direct coefficient extraction. The general bounds can address fixed nonzero misalignment at high spin.
* [Miyadera and Imai, Theorem 2](https://arxiv.org/pdf/0707.4450#page=4), [PRA 76](https://doi.org/10.1103/PhysRevA.76.062108), bound the sum of probabilities of two projections by one plus the product norm. This inequality and the rotation matrices are prior work. The issue is the exact overlap for the **two central weights** in every nonlinear sector, measured via calibrated phase paths, and whether extremal sectors are approximated by norm-one preparations.
* [Yuncken, Question 1.2](https://arxiv.org/pdf/0811.2273#page=2), manuscript, raises a general compact-subgroup question about decay of such overlaps. [Angular momentum uncertainty relations](https://doi.org/10.1088/1367-2630/17/9/093046) also address spin component incompatibility. Public index, manuscripts and citation trails only. No inference of priority.

## Fixed tests

1. Test two equal-weight basis choices, identity and the real Hadamard. Use all continuous Fourier labels and uniform sphere inputs for a theorem. Compare an arbitrary nontrivial two-mode mixer, an input relabeling and repeated identical bases. Estimate the best constant or report a gap. Challenge each finite-grid version separately, especially four phases per arm and unknown high modes.
2. Independently exponentiate angular momentum matrices up to at least order 20, comparing central singular values with polynomial coefficients to $10^{-10}$. Test actual norm-one nonlinear preparations in path space, including the 43R cubic, the fifth degree map, a held-out high harmonic and a failure for finite control. Refine Fourier samples, input integration and any random sampling separately. Keep failed grids. Compare analytic and independent resolved probabilities within $10^{-8}$ for polynomials.
3. Primary experiment uses fresh uniform two-component inputs, the basis independently set to identity or Hadamard with equal probabilities and five paths per independent angle. Test the 43R cubic against a linear isometry using all exterior events. One-sided size and miss .01, absolute total bias below a tenth of the predicted contrast. Identify the physical assumptions and limits of inferring linear behavior from finite data.

## Queries

~~~text
1 site:arxiv.org spin uncertainty projections eigenvalues plus minus one half Jx Jz Wigner d matrix central entries powers
2 site:arxiv.org spin 1/2 Wigner d functions Jacobi polynomials angular momentum matrix elements d 1/2 1/2
3 site:arxiv.org uncertainty relations angular momentum measurements half integer spin subspaces Wigner d entropic incompatible outcomes bounds
4 site:arxiv.org Fourier modes unit sphere two bases maximal torus SU(2) spectral gap angle projections U(1) representation
5 site:arxiv.org two projections norm sum orthogonal projections Landau Pollak subspaces principal angles uncertainty relation
6 site:arxiv.org alternative product projections compact quantum groups essential orthotypicality angle subgroups SU(2) two tori
7 site:arxiv.org Wigner rotation matrix central entries half integer orthogonal axes Wigner d functions exact absolute bounds Jacobi polynomial majorization
8 site:arxiv.org SU(2) Krawtchouk polynomials beam splitter 50 50 angular momentum Schwinger two photon binomial coefficients
9 SU(2) low spin sectors mutually unbiased angular momentum representation restricted to two maximal tori spectral gaps projection theorem
10 site:arxiv.org complex sphere polynomial Fourier test complex linearity two bases restriction two coordinates holomorphic maps finite families lines torus
11 site:arxiv.org unitary invariant subspaces on spheres H(p,q) SU(2) spin complex harmonics bidegree representation
12 site:arxiv.org Wigner d measurement Jx Jz maximum overlap angular momentum interferometry central indices legendre polynomials uncertainty
13 site:arxiv.org essential orthotypicality compact Lie groups subgroups Yuncken SU(2) compact operator angle
14 site:arxiv.org Jacobi polynomial matrix coefficients SU(2) Haagerup Schlichtkrull inequality Jacobi polynomials matrix elements
15 site:arxiv.org maximal eigenvalue sum two projections norm sum of projections “Duncan” Taylor
16 site:arxiv.org Landau Pollak inequality orthogonal projection norm two arbitrary projection operators Miyadera Imai
17 site:arxiv.org restriction to complex lines sphere SU(2) representations irreducible representations harmonic polynomials degree homogeneous
18 site:arxiv.org balanced beam splitter Hong Ou Mandel multiphoton Krawtchouk amplitude recurrence SU(2) transition probabilities
19 site:arxiv.org essential orthotypicality compact Lie groups generate Yuncken Fourier operators subgroups product theorem
20 site:arxiv.org two measurements angular momentum Wigner d Jacobi polynomials optimal overlap balanced two bases 2026
21 Haagerup Schlichtkrull inequalities Jacobi polynomials published DOI 2014
~~~
