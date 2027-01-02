# 56F · Can a single bit of the quadrature certify transfer without measuring blank energy?

31 December 2026 UTC · [Source feaa8e7](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/feaa8e7e01ab7a1ee5f585739280c87edd72d683) · [Plan](../RESEARCH_PLAN.md)

## Claim

At each trial draw a uniform optical reference phase. Send a coherent superposition of vacuum and one photon with that relative phase and read the sign of the outgoing matched quadrature. Equivalently reconstruct the first angular coefficient with the earlier four inputs and a scanned analyzer. Can this bounded measurement alone certify the outgoing optical qubit in a fixed target mode and rule out the [rare bright failure](darkcarry.md), with no photon cutoff, Gaussian assumption or blank test? Optimize the worst indistinguishable occupation pair. Separate assumed source and trusted receiver from the intervening unknown channel.

## Closest work

* [Tsirelson, Eq. (1.2)](https://arxiv.org/pdf/quant-ph/0611147#page=3), preprint, uses three rotating half-plane events for one oscillator. [Zaw et al.](https://doi.org/10.1103/PhysRevA.106.032222) generalize precession tests. [A later study of their dynamical assumptions](https://arxiv.org/pdf/2509.03166) emphasizes the need for calibrated motion. Discrete and continuous angle sampling need not agree.
* [Morin et al., p. 3](https://arxiv.org/pdf/1206.5734#page=3) ([PRL](https://doi.org/10.1103/PhysRevLett.110.130401)) average linked local phases for an entanglement witness. [Ho et al., p. 2 and Fig. 1](https://arxiv.org/pdf/1406.0381#page=2) ([NJP](https://doi.org/10.1088/1367-2630/16/10/103035)) give the exact $\sqrt{2/\pi}$ sign visibility on the first two levels and use population information for higher sectors. [Oudot et al., §III](https://arxiv.org/pdf/2402.01530) investigate binning on chosen pairs of Fock states for Bell tests. [An integrated experiment](https://doi.org/10.1364/OPTICA.557199) uses local homodyne detectors. Treat the measurement method and qubit matrix element as standard.
* The [channel literature screen](darkcarry-protocol.md) documents fidelity witnesses and optical tomography. The narrower question here is a sharp implication from one binary score, with a known input qubit and completely unrestricted output population, to a single-mode transfer guarantee. Search limited to accessible public papers and indexes. No originality claim.

## Commitments

Use a fixed trace-preserving channel, equal weights, uncompromised source and a trusted phase reference. No setting information to the device separately from the quantum input. Standard homodyne sign effects, including every outcome. Conventional unit transfer is the reference. Test the strongest higher pair, loss, dephasing, rare bright component, random isometries, and discrete phase aliasing. Compare direct oscillator integrals to a separate algebraic formula to $10^{-8}$ with resolved quadrature. Separate deterministic angular integration, finite number support of test cases and independent binary trials. State finite precision, failure rule, assumptions needed to use real detectors and the residual difference from [56E](darkcarry.md).

## Queries

~~~text
1 rotated sign quadrature operator matrix elements number eigenstates harmonic oscillator Tsirelson positive probability sign position consecutive matrix coefficients Precession
2 site:arxiv.org Tsirelson precession protocol sign operator adjacent Fock matrix elements harmonic oscillator sign eigenvalue square roots
3 site:arxiv.org sign binning quadrature single photon vacuum fidelity entanglement witness sign homodyne adjacent Fock matrix elements single rail path entanglement Morin
4 site:arxiv.org CHSH sign-binned homodyne single photon entanglement witness Bosonic quantum channel coherent single rail tomography first harmonic coefficient
5 site:arxiv.org quadrature sign homodyne phase first Fourier moment Fock representation phase operator SG phase random quadrature binary quantum state verification
6 site:arxiv.org verification qubit photon number vacuum 1 homodyne sign binary certification no assumptions single photon state device independent quadrature
7 site:arxiv.org quantum channel single photon process witness entanglement single-rail sign-binned homodyne first harmonic mode fidelity verifiable quantum transfer no cutoff
8 sign of quadrature matrix elements adjacent Fock signs homodyne verification qubit no energy assumption sign binning quantum phase optical non gaussian detection
9 site:arxiv.org binning quadratures for Bell tests optimization sign bins Fock pair ideal qubit measurements homodyne Bell ladder matrix elements 2026
10 site:arxiv.org Morin sign binning homodyne entanglement trusted photon number bound local homodyne detection higher order modes violation
11 site:arxiv.org truncated homodyne tomography rigorous Fock projections pattern functions bounded quantum state fidelity certification bosonic channels optical number Ernst Welsch 0 1
12 site:arxiv.org homodyne robust certification Wigner negative state single photon estimation phase random no cutoff sample complexity
13 site:arxiv.org first harmonic quadrature phase square wave sign quadrature Fourier coherence Fock matrix elements phase operator homodyne Bell measurements power series
14 site:arxiv.org phase measurement harmonic oscillator sign cosine Pegg Barnett absolute phase Susskind Glogower balanced homodyne quadrature operator Fourier measure
15 site:arxiv.org Tsirelson probability sign position harmonic oscillator positive three times matrix elements Hermite Q 2006 backflow
16 site:arxiv.org exact matrix elements sgn Q Harmonic oscillator Fock sign number operator roots binning Appendix C precession sign position Zaw
17 site:arxiv.org harmonic oscillator matrix elements sign quadrature probability positive zeros Wigner function sign positivity maximal first Fourier harmonic Fock states tomographic detector
18 site:arxiv.org 'sgn' quantum harmonic oscillator sign matrix elements Lin Htoo Zaw equation precession quantum harmonic oscillator sign X matrix elements Hermite Fock basis Appendix B
19 site:arxiv.org first harmonic of homodyne sign binning measurement optical qubit phase averaged Fock transitions single photon witness homodyne Bell number states 2025
20 site:arxiv.org 'sign binning' 'homodyne' phase estimate upper bound coherence Fock states vacuum entanglement witness 2026 bipartite quadrature measurement robustness loss precession
~~~
