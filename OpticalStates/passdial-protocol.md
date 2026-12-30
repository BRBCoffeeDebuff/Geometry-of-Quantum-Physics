# 44T · Can a passive reference arm force the fringe?

30 December 2026 UTC · [Source 36e3eae](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/36e3eae41ebbd29aa3dba3fb7caea4364f21fc3f) · [Plan](../RESEARCH_PLAN.md)

## Smallest claim and prior work

Replace the unit arrow of [44S](freerim-proof.md) by a passive, one-directional complex response $F$ with zero constant term. The binary contrast is assumed to be its real part. Test whether perfect matching and the usual *upper* quadratic rate of deterioration at the match force the pure first harmonic. Ask for an integrated error bound at nonzero slack, an aperture or attenuation test and a sharp counterexample to extrapolation to an isolated angle. Distinguish a causal stationary transfer from a scanned setting and from the intensity of a transfer.

* [Osserman, Eq. (1)](https://arxiv.org/abs/math/9712280), [Proc. AMS](https://doi.org/10.1090/S0002-9939-00-05463-0), [Ren and Wang, Theorems 1.1–1.3 and Eq. (1.3)](https://arxiv.org/pdf/1502.02369#page=2) and [a later account of Julia–Carathéodory, pp. 2–3](https://arxiv.org/pdf/2412.13901#page=2) address disk self-maps at a boundary fixed point. The complex angular derivative inequality and its extremizers are prior. The observed data here constrain just one *real* channel. Check whether it suffices without differentiability of the hidden quadrature.
* [Bolotnikov, Theorem 1.3](https://doi.org/10.1090/S0002-9939-07-09126-5), [27W](../WaveHistory/comb-protocol.md) and [31R](../Retention/colors-protocol.md) cover complex boundary matching, arbitrary rational interpolation at finitely many points and delayed passive networks. [Schur realization, Eq. (1.1) and following](https://arxiv.org/pdf/1908.01850#page=2) gives an isometric realization of a Schur function. [Schuld, Sweke and Meyer, §II](https://arxiv.org/pdf/2008.08605#page=2), [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.103.032430), obtain differences of generator frequencies in expectation values. Thus a nonnegative spectrum for the amplitude does not guarantee the same for measured products.
* Compare [44B](localangle-proof.md) on three-setting distances, [36H](clock-proof.md) on harmonic continuation and [43K](foldcopies-proof.md) on two quadratures at fixed degree. Indexed search also covered Wigner–Smith delay, passive resonators, signal processing and recent boundary rigidity studies. Open manuscripts or excerpts were used for some papers. No priority claim.

## Checks fixed before calculation

1. Treat the complex contraction, zero constant and the interference readout separately. Compare the conventional balanced combiner fed by a passive optical arm with a binary experiment, recording every port and loss. Test the real-only bound, additive calibration errors, antipodal reversal and the case of a nonzero bypass. Seek a bound on mean squared yes error over uniform phase, with equality family. Test a scanned nonlinear phase and a bounded intensity response obtained from causal amplitudes.
2. Use passive recirculating arms as independent controls, solving their mixing equations directly and comparing with the analytic and Fourier formulas. Inspect a held-out 30° angle, a phase-randomized average and an attenuated value at $r=1/2$. Refine resolution and distinguish an unresolved resonance from a proof. Target deterministic $10^{-8}$ on resolved identities. Test the 44S scalar optimum for compatibility with bounded analytic completion.
3. Propose one finite primary decision at $r=1/2$ between a unit delay and the first odd extremal model with slope limit $L=1.5$. Allow absolute .005 probability error, conditional size and miss below .01. All other tests diagnostic. Compare readout and timing premises to the standard quantum amplitude rule.

## Queries

~~~text
1 site:arxiv.org sharp boundary Schwarz lemma Osserman Julia lemma holomorphic disk self-map boundary derivative coefficient F(0)=0 equality stability
2 site:arxiv.org Julia Caratheodory theorem angular derivative boundary regular fixed point disk Poisson integral boundary contact order Schwarz inequality boundary rigidity
3 site:arxiv.org Schur function angular derivatives lower bounds contact attenuation at interior point near equality boundary Schwarz lemma
4 site:arxiv.org passive linear optical circuit scattering phase shifter amplitude feedback Schur transfer function unitary colligation optical time delay causality
5 site:arxiv.org interferometer phase response quantum optics passivity Blaschke product Julia inequality phase shift group delay matched detector transition probability
6 site:arxiv.org two-path interferometer multipass phase shift harmonic degree optical phase estimation trigonometric polynomial probabilities transfer functions which path histories
7 site:arxiv.org quantum signal processing Laurent polynomials detector expectation values powers qubitization phase harmonics positive negative multipass interferometry
8 site:arxiv.org optical passive network scattering transfer function Wigner delay negative frequencies causality response magnitude Schwarz lemma slow light transfer modulus
9 probability Born law boundary Schwarz lemma unit disk analytic phase response Fisher information binary contrast Malus Law Julia angular derivative optics
10 site:arxiv.org Schur functions boundary angular derivative norm reproducing kernel 1 minus absolute value de Branges norm Ahern Clark formula integral Clark measure derivative
11 site:arxiv.org Schur class transfer function passive discrete systems unitary colligations disk transfer function D z C I zA inverse B bounded matrices
12 site:arxiv.org optical network universal linear interferometers single phase unitary Fourier series probabilities negative harmonics data reuploading Schuld spectrum quantum models
13 site:arxiv.org quantum algorithms unitary signal processing Laurent F polynomial generalized QSP implementation arbitrary bounded polynomial amplitude unit circle
14 site:arxiv.org arcs angular derivative bound Schwarz theorem real part deficit angular second derivative contact probability |f|^2 disk boundary rigidity Julia Wolff coefficient integral formula
15 site:arxiv.org all pass filters feedback optical network passive causality Schur transform coherent optical ring critical coupling backward transfer attenuation delay Mach-Zehnder sweep
16 Osserman 2000 A sharp Schwarz inequality on the boundary DOI Proceedings american mathematical society estimate boundary 2
17 site:arxiv.org sharp boundary Schwarz derivative real part first coefficient Osserman Unkelbach inequality extremal functions Re f'(0) unit disc equality Xiaoping Wang
18 site:arxiv.org boundary Schwarz lemma sharp derivative real part inequality unit disk self mapping Osserman Cowen Pommerenke boundary coefficients 2019
19 site:arxiv.org integral Schwarz lemma positive harmonic function boundary values deficit real part norm difference 1-f Julia Clark formula sharp
20 site:arxiv.org Wigner Smith dwell time scattering stored energy lossless waveguide normalized graph discrete time transfer function Schur angular derivative network colligation
21 site:arxiv.org boundary Schwarz lemma angular derivatives reproducing kernel energy internal state observable discrete linear system unitary transfer realization Carathéodory Julia derivative system theory
22 site:arxiv.org phase estimation number queries expected number query weight quantum algorithm angular derivative state complexity adversary Las Vegas amplitude transducer query cost
~~~
