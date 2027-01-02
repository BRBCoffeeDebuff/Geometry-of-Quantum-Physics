# 77F · Can continuous energy readings reveal a common increment without assuming photons?

1 January 2027 UTC · [Source 13f185c0](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/13f185c054293dd7293942100f15a32d5fe6639a) · [Plan](../RESEARCH_PLAN.md)

## Question

Start again before [77E](unknownunitary.md). For a known two-quadrature label $z$ allow **any** finite nonnegative meter reading $Y_z$ with a weakly continuous law and a zero blank. Require no Hilbert space and no exact probability of zero on nonblank pulses. Compare the full distribution of the sum of two independent readings before and after a fixed balanced sum and difference mixer for all pairs of incident labels. Ask whether three bounded exponential scores of a single pooled pair spanning both quadratures can force a common positive spacing across every phase. Try to defeat the claim with deterministic drift, arbitrary jump laws, correlated meters or fewer scores. Separate the histogram claim from a spectral or event-by-event explanation.

## Nearest results by 1 January 2027 UTC

* [Gnedin and Pitman, Thm. 4.1, Eq. (4.6), Cor. 4.2](https://arxiv.org/pdf/math/0602091#page=6), [IMS Collections](https://doi.org/10.1214/193940307000000374). Their representation gives the moment sequence of increments of the Laplace exponent, including drift. The one-atom case of moment rigidity is elementary. Compare [Curto, Fialkow and Möller, Thm. 1.3](https://arxiv.org/pdf/math/0610882#page=3), arXiv version, on extremal moment matrices. [Aguech and Jedidi, Thms. 3–4](https://arxiv.org/pdf/1511.08345#page=8), preprint version, discusses recognition from integer data. No new general moment theorem is sought.
* Quadratic dependence from the parallelogram identity is classical. See [Passer, §1 and references](https://arxiv.org/abs/1305.3546), [LMA](https://doi.org/10.1080/03081087.2013.844234) for the norm version. [Saldanha et al., Eqs. (5)–(9)](https://arxiv.org/pdf/1602.03150#page=4), [NIM A](https://doi.org/10.1016/j.nima.2017.02.086) uses charge moments and illumination assumptions for calibration. Here the readings may have infinite variance. We look for a relation between physical input directions and a common jump measure.
* [26L](../Fields/ladder.md) assumes pure quantum states and a phase clock. [37K](../OpticalStates/split.md) assumes a quantum meter. [37N](../OpticalStates/symbol-proof.md) uses a fixed blank probability and tests a specified atom. [63Z](clusters.md) concerns integer records. The present target allows continuous signal drift and infinite activity. Sources limited to indexed and accessible texts. No priority inference.

## Test before computation

Use orthogonal equal-length labels with pooled mean count parameter one under the reference model. Score a pooled reading in units $J_*$ by $2^{-kY/J_*}$, $k=1,2,3$. Compare a fixed jump $J_*$ with alternatives matching the first two averages. Reserve a mixture of jumps with score values .1 and .9 and rates fitted analytically to those two expectations. Include smooth, drift, phase-sensitive and correlated controls. Test the sum rule by explicit independent input and output simulations including nonorthogonal, unequal and zero labels. Check limiting weak inputs and transform inversion against an independent sum over events. Aim for .005 absolute accuracy at largest sample. Vary grid and sample counts separately. Seed 77006.

One laboratory decision against the **specified** unit-rate reference using only the third pooled score on 30,000 fresh independent pairs, total mean bias .002 with .001 calibration risk, one-sided sampling risk .001. Reject for low score. Seek power .95 against the reserved mixture. Missing reports score zero. Other cases illustrative. Discuss finite errors, independent identification of physical action, the absence of a trusted zero bin, and whether a one-parameter pulse scan can certify the assumptions.

## Additional control, before simulations

For a meter satisfying the three score checks for all pairs, try replacing the true distribution of the score by a two-node quadrature for each launch. [NIST DLMF §3.5(v)](https://dlmf.nist.gov/3.5#v) gives Gaussian quadrature, and [Bayer and Teichmann, Thm. 2](https://arxiv.org/pdf/math/0502473#page=5), arXiv version, covers positive finite measures. The purpose is to challenge the full distribution premise, with exact equality in the measured scores.

## Search log

~~~text
subordinator characterization Poisson process by three Laplace transform values Bernstein function finite differences zero variance Levy measure
completely alternating sequences Levy Khintchine Hausdorff moments first difference drift Bernstein function integer values rank one Hankel Poisson fixed jumps
photon energy quantization test compound Poisson distribution calorimeter decompounding detector gain variable Laplace transform jumps pedestal energy resolution
photon transfer curve cumulants gain fluctuations compound Poisson two light levels tests charge quantization Poisson fixed jump distribution
Gaussian quadratic form parallelogram equation distribution invariance balanced beam splitter independent output sum photon counts classical Poisson compound
test Poisson law among nonnegative infinitely divisible distributions Laplace transform moment characterization equality variance of increments
site:arxiv.org Bernstein functions completely alternating sequences minimal Laplace transform subordinator Hausdorff moments
site:arxiv.org photon charge measurement model independent low light gain characterization single photoelectron distribution compound Poisson
site:arxiv.org Model Independent Approach Measurement Single Photoelectron Response Photomultiplier Saldanha laser background estimation
site:arxiv.org Bernstein functions integral representation subordinator drift Levy measure theorem Bernstein functions Schilling
site:arxiv.org characterization infinitely divisible distributions three moments cumulants Poisson fourth moment theorem centered Poisson
"completely alternating sequences" Gnedin Pitman DOI moment sequences convex distribution functions theorem differences
site:arxiv.org Laplace transform characterization Bernstein functions bounded completely alternating sequence moment difference integers Aguech Jedidi
site:arxiv.org quadratic functional equation Jordan von Neumann parallelogram law polarization theorem
matrix valued Bernstein functions positive semidefinite Levy Khintchine representation Hanyga matrix measure completely monotone
matrix Hausdorff moment problem nonnegative Hermitian matrix measure Hankel rank one flat extension finite support matrix valued moments Dirac measures
quantum optical phase insensitive measurement beam splitter convolution phase sensitive noise characterization compound poisson pulse charge infinitely divisible
Hankel determinant equality single atom discrete distribution Hausdorff moment problem rank finite support Curto Fialkow flat extension theorem
site:arxiv.org matrix valued complete Bernstein functions integral representation Hanyga matrix positive semidefinite measure
site:arxiv.org positive Hankel matrix rank finite atomic measure flat extensions Curto Fialkow theorem finite support
site:arxiv.org quadratic functional equation parallelogram identity positive quadratic form Jordan von Neumann real vector
two point Gauss quadrature first three moments exact probability distributions Jacobi matrix Golub Welsch theorem nodes support
Tchakaloff theorem positive cubature measure finite moments exact degree finite support Bayer Teichmann arxiv
~~~
