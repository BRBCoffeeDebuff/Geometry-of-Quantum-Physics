# 44U · Do two minimum delays determine all output powers?

30 December 2026 UTC · [Source b1c2dfa](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b1c2dfa7c9e9c6d8a4075610167a4f9b85961394) · [Plan](../RESEARCH_PLAN.md)

## Scope and literature

Use a stationary passive network in units of a calibrated delay slot $\tau$. Its transfer for a single input is a complex column $h(z)$, $z=e^{i\omega\tau}$, contractive in the disk. Perfect transmission to mutually orthogonal outputs occurs at $z=\pm1$. Test whether the sum of the measured group delays at those settings determines the deviation from the ordinary two-path interferometer on the entire circle. Seek an equality for integrated error and a held-out power test. Contrast the [44T](passdial-proof.md) intensity counterexample. This is a causal delay model, with no new clock for detection and no optimization over hidden trial labels.

* [Discrete-time all-pass interpolation, Eq. (4), Theorem 1 and §4.3](https://arxiv.org/pdf/2210.14015#page=4), [Signal Processing](https://doi.org/10.1016/j.sigpro.2022.108839), uses full matrices and group-delay data in a boundary Pick matrix. [Agler and Young, Theorem 2.1](https://arxiv.org/pdf/0905.4759#page=3), [Math. Z.](https://doi.org/10.1007/s00209-010-0696-3), covers scalar singular interpolation. [Ball and Bolotnikov, Theorem 1.2](https://arxiv.org/pdf/1611.07097#page=5) gives matrix interpolation context. Positivity and extremal interpolation are standard. Derive any singular case for a single input directly.
* [Bickel, Pascoe and Sola, Eq. (27), pp. 35–36](https://arxiv.org/pdf/1703.04198#page=36), [Proc. London Math. Soc.](https://doi.org/10.1112/plms.12072), refer back to Richter and Sundberg, Lemma 3.2 on local Dirichlet integrals. Compare [higher orders](https://arxiv.org/abs/2008.13310), public manuscript. Check a difference of two quotient functions for an exact residual formula under unequal delays, unobserved ports and dissipation.
* [Patel and Michielssen, Eqs. (42)–(44)](https://arxiv.org/pdf/2003.06985#page=5), [IEEE Trans. Antennas Propag.](https://doi.org/10.1109/TAP.2020.3008650) and [Böhm et al., p. 2](https://doi.org/10.1103/PhysRevA.97.021801) address delay matrices and stored fields. [Belovs and Yolcu](https://arxiv.org/abs/2301.02003) link state conversion and weighted oracle use. [27W](../WaveHistory/comb-protocol.md) studies bounded degree and complex agreement at a comb. Here only two endpoint routes and their scalar delays are specified.
* Checked related work on boundary derivatives, optical filters, local norms, state conversion and time delay. Some sources were accessible only as manuscripts or indexed passages. No priority claim. The goal is a simple optical diagnostic with explicit slack and assumptions.

## Fixed comparisons

1. Compare the common balanced combiner $(1\pm z)/2$ with arbitrary passive analytic columns. Include loop feedback, unmonitored output, nonorthogonal endpoints, prompt paths, unknown phases, a removed common delay and finite duration. Check group delay units, sign, dependence on reference planes and what happens when the setting is merely scanned. Distinguish the sum and product minima. Challenge any stability at a single angle.
2. Check an integrated identity by independent complex derivatives, time-domain coefficients, direct spectral averages and a feedback implementation. Vary grid density separately from duration and slack. Aim at absolute $10^{-8}$ for resolved cases. Include the previously built five-delay device and a control with the wrong delay origin. Retain failed controls.
3. Main observable is the mean of a bounded power comparison at random phases, with no discarded ports. Test a claim of total normalized delay at most 1.01 and perfect opposite endpoints against a specified alternative made by giving the delayed arm three visits. Allow .005 systematic error per frequency of positive responses. Seek size and miss below .01. Check whether exact endpoint calibration can be relaxed and separate an integrated claim from a point prediction.

## Queries

~~~text
1 site:arxiv.org Nevanlinna Pick boundary vector interpolation ball maps disk angular derivatives singular solution orthogonal boundary points de Branges vector transfer functions Pick matrix
2 site:arxiv.org boundary Schwarz Pick inequality holomorphic disk into unit ball two boundary points angular derivative equality Julia vector maximal geodesic
3 site:arxiv.org boundary interpolation tangential operator Schur matrix unitary unique solution singular Pick matrix derivatives Bolotnikov Sudbery Ball
4 site:arxiv.org unitary quantum algorithms Las Vegas query lower bound phase oracle binary orthogonal states angular derivative equality transducer state conversion one query
5 site:arxiv.org passive interferometer Wigner Smith delay stored energy scattering derivative analytic passive networks group delay orthogonal ports phase shifter bounds
6 site:arxiv.org minimum delay lossless filters matched ports boundary interpolation minimum group delay optical interferometry two frequencies derivatives passive transfer unitary vector
7 site:arxiv.org derivative two boundary regular points product angular derivatives Cowen Pommerenke equality rigidity Julia ball boundary Schwarz lemma two fixed points
8 site:arxiv.org minimum delay scattering matrix phase derivative distinguished unitary outputs orthogonal states zero transmission phase plate delay time sum lower bound optical
9 angular derivative vector disk boundary interpolation group delay sum minimum orthogonal channels passive two endpoints Schur contractive column
10 site:arxiv.org angular derivatives at two points holomorphic function disk to ball Pick Schwarz estimates for boundary point holomorphic mappings unit balls vector multipliers
11 site:arxiv.org matrix valued boundary Nevanlinna Pick Bolotnikov Ball Biswas derivative subspace unit disk interpolation angular derivative equality theorem
12 lossless discrete time matrix allpass filters tangential boundary interpolation singular Pick matrix phase derivative delay constraint control design tool operator colligation Ball Gohberg
13 site:arxiv.org Wigner-Smith time delay matrix electromagnetics theory energy derivatives waveguides Patel Michielssen group delays eigenmodes
14 site:arxiv.org Beurling barycentric formula rational inner functions vector unit disk boundary interpolation fixed values matrix directional angular derivatives angular interpolations
15 site:arxiv.org Schur ball multipliers unit disk vector valued angular derivative kernel Julia Caratheodory Rudin Jafari vector row
16 site:arxiv.org passive minimal interpolation lossless filter tangential group delay Wigner Smith Pick positive semidefinite two frequencies intrinsic minimum trace group delays Blaschke vector Allen
17 site:arxiv.org two boundary regular points Schwarz Pick deviation derivative estimate near equality unit disc multiplier Cauchy kernel stability rigidity angular derivative two angular points
18 site:arxiv.org Las Vegas query complexity expected time state conversion phase oracle orthogonal outputs query weight two state sum inequalities transducers unitary signal scattering
19 "Design of discrete-time matrix all-pass filters" group delay DOI Signal Processing first theorem
20 site:arxiv.org local Dirichlet integral at boundary point disk inner function angular derivative Richter Sundberg formula vector valued local Dirichlet space norm difference quotient
21 site:arxiv.org de Branges Rovnyak norm two boundary derivatives kernel difference local Dirichlet integral vector valued inner function divided difference reproducing kernel energy
22 site:arxiv.org matrix allpass identity group delay difference spectral leakage sensitivity L2 error derivative sum interpolation angular derivative squared frequency norm passive Fourier error bound
23 site:arxiv.org boundary interpolation Schur functions multipoint higher order local Dirichlet integral difference quotient Pick matrix norm extension point energy near extremizer
~~~
