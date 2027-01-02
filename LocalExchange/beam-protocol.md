# 63H · How short can one stationary reflection be if it must restore the mark and distinguish the two gaps perfectly?

31 December 2026 UTC · [Source 94d57e2c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/94d57e2c0db25dd6da2366a9fa8dca55a48c108a) · [Plan](../RESEARCH_PLAN.md)

## Scope and prior results

Fix exactly [63G's](scatter.md) single-channel lossless envelope model with no bypass, one incoming unit mode, one stationary resonance with adjustable linewidth, equal and opposite detunings and a read of the coherent output on the same interval. Require both internal amplitudes to vanish at the deadline and both output modes to be orthogonal. Permit complex input envelopes, and then require smoothing at the endpoints. Test whether every exactly resetting input has the derivative representation, whether complex modulation allows a shorter pulse, and whether the optimum is a clamped beam mode.

* [63G's screen](scatter-protocol.md) credits the common derivative input. [Resonator reset in circuit QED by optimal control, Eqs. 24–25](https://arxiv.org/pdf/1609.03170#page=9), [PRA 96](https://doi.org/10.1103/PhysRevA.96.042315), trades off intermediate populations and residual occupation in a reset control. Here the joint endpoint and output conditions are exact, and the linewidth is a design variable. The one-port input-output boundary includes the incident field.
* [Nanomechanical resonators, Eq. 18 and Table 4](https://arxiv.org/pdf/1106.2060#page=15), [Physics Reports](https://doi.org/10.1016/j.physrep.2011.12.004), gives the standard fourth-order thin-beam equation with tension and the zero-tension spectrum. [Beam modes, Fig. 2](https://arxiv.org/pdf/1811.03222#page=8) discusses the clamped characteristic equation. Use clamped eigenvalues, Rayleigh quotients, the scalar arithmetic-geometric mean identity and compact Sobolev embedding as prior work. The point to check is the specific shortest waveform with both output conditions, including the global choice of the tension parameter. Selected sources and citation trails only. No novelty claim.

## Prospective checks

Use unit frequency difference, compare squared sine and retuned third and fourth powers to the candidate shortest pulse. Include a complex carrier tilt, abrupt truncation or tuning error, and smooth approximants. Cross-check a scalar spectral calculation with increasing clamped polynomial spaces, independent propagation from empty storage, mode overlaps, peak and integrated absence and a factor-of-two frequency rescaling. Aim for $10^{-8}$ on ideal identities, separating convergence of the shape optimization from physical truncation. Show a numerical value as an estimate unless certified. Check monotonicity and branch selection analytically.

For an engineered test of one continuous input design preselect two final down rates and two projections into the nominal low-gap mode. Use 10,000 independent samples per rate with a 0.005 bias allowance and total sampling risk 0.001. Distinguish rejecting a calibrated pulse from rejecting a lower bound on mandatory time. Count the temporal-mode receiver and signal bandwidth.

## Search log

~~~text
site:arxiv.org shortest pulse duration "resonator reset" optimizing dispersive readout fidelity separation speed limit single photon phase resonator depletion
site:arxiv.org optimal discrimination of two passive linear quantum systems temporal mode "orthogonal" outputs pulse duration scattering photon pulse minimal time
site:arxiv.org clamped beam fourth order tension length minimum eigenvalue analytic formula tan tanh Rayleigh quotient buckling one dimensional
site:arxiv.org sharp interpolation inequality clamped boundary interval L2 "beam" Wirtinger gradient biharmonic derivative sharp constant
site:arxiv.org transmission line perfect orthogonality qubit minimum pulse time quantum speed limit readout dispersive cavity shortest pulse energy 2026
site:arxiv.org continuous time scattering pulse spectral moments compact support minimize product second fourth derivative time limited waveform harmonic Rayleigh clamped
clamped biharmonic beam tension "tanh" eigenvalues first mode exact characteristic equation negative Laplacian interval tangent characteristic roots
site:arxiv.org "Dispersive Qubit Readout" shape pulse optimal resonator design derivative readout 2026 qubit orthogonality excitation minimum time
site:arxiv.org "clamped-clamped" increased tension exact beam eigenfrequency mode shape characteristic equation tension flexural Euler Bernoulli beam cosh sinh equation
site:arxiv.org fourth-order eigenvalue "clamped" "interval" biharmonic with tension first eigenfunction cosh tanh
site:arxiv.org clamped plate under tension "interval" bilaplacian eigenvalues buckling parameter one dimension exact spectrum relation
site:arxiv.org "tension" "doubly clamped" string Euler Bernoulli exact solution resonance frequencies tanh degree
site:arxiv.org "pulse" "resonator" speed limits "readout" optimal control CLEAR dispersive inverse pulse shaping fastest 2026
~~~
