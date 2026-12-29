# 37Y · Can a few linear memories make the area stable?

29 December 2026 UTC · [Source 394b0c1](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/394b0c1b0622929362f759852f66a230d5dc4c38) · [Previous limit](gated.md)

**Claim to challenge.** A finite-dimensional constant-coefficient linear receiver from rest, with an instantaneous bilinear readout integrated over time, computes the complete signed area on every real pair of compact smooth primitives and is continuous in the action norms on each smooth compact time gate. Allow arbitrary memory duration, real rational transfer functions, direct paths, hidden poles and cancellations. Compare with the [exact but gate-unstable origin](gated-proof.md) and the [stable infinite bank](mixer-proof.md). Check the difference between the number of outputs and the number of internal states.

## Prior results and open step

* [Gramians, Energy Functionals and Balanced Truncation, Eq. 2.4](https://arxiv.org/pdf/1909.04597#page=4) uses a quadratic measurement of a state with a Hurwitz generator. [Two-sided Riemannian optimization, §2](https://arxiv.org/pdf/2508.12110#page=4) uses Volterra kernels. [L2-L2-gain bounds for quadratic output systems, Eq. 1.1 and Thm. 4.1](https://arxiv.org/pdf/2607.00552#page=1), 2026 preprint, includes state-input and direct bilinear terms, also with Hurwitz dynamics. Our two fields can be stacked in that framework. The stability test here is a linear functional on one homogeneous half-Sobolev input at a time for arbitrary smooth gates. We do not require a global squared-output gain.
* [Quadratic differential forms, p. 24](https://arxiv.org/pdf/1303.0308#page=24) describes the two-variable multiplier of a total derivative and cites its ref. 34 p. 1710. A total derivative can disappear from a complete reading and remain in short ones. [Finite ladder designs, p. 3, part C](https://arxiv.org/pdf/1107.2575#page=3) motivate keeping the tested bandwidth explicit. [37X, sources](gated-protocol.md) and [Lemma 5.1 of the critical Sobolev reference](https://arxiv.org/pdf/2007.08000#page=17) give the constant-shift obstruction. Realization, partial fractions, translation decay and rational approximation are established methods.
* Searches spanned observability, later quadratic-output work, earlier dissipation, Volterra theory, fractional circuitry, wavelets and the signed symplectic form. Locations refer to arXiv versions. Some results available only through indexed excerpts. No priority inference. Residual issue is stability of the **visible** pole combinations, including exact cancellations, under this metric and its implication for full area on very slow pulses.

## Frozen comparisons

1. Work on the unrestricted real line as in 37X. Demand continuity for each fixed smooth compact gate, allowing the continuity constant to depend on the gate. Analyze both input slots. Test the slow limit, a zero coupling, direct feedthrough, duplicated unstable channels with cancelling residues, repeated poles, a pure integrator and the order of limits between infinite duration and infinite memory. No assumption that every internal coordinate is itself stable.
2. The classical pen integrates the fields to positions and adds half the wedge of positions and velocities. Replace both integrators by identical leaky integrators with decay rate $\lambda$. Use a unit square traversed by four constant-speed moves of duration one separated by idle gaps. Primary $\lambda=1$, gap 1, compare with the ideal unit area. Hold out gaps .5 and 5, sign reversal, $\lambda=.1$, a common time dilation and full removal of the leak. Measure a separate finite-band transfer ratio. Test against direct evolution, one analytic result and a broken control. Refine time independently. Require exact comparisons to $10^{-9}$, report discretization separately. State the approximation error over a decade starting at $10\lambda$.
3. Measure the signed area directly in calibrated units. Optional binary indicator $(1+Z)/2$ on the fixed primary cases only, midpoint decision, absolute probability bias at most .005 per law, one-sided .01 risk. Keep all trials. This compares specified ordinary processing laws. A quantum displacement loop uses the area of its actual displacement path with an independent coupling, and has no automatic gate or count interpretation.

## Search ledger

~~~text
n9425  bounded bilinear realization signed symplectic area finite dimensional causal time invariant state space filters Sobolev half derivative homogeneous stability gated Volterra product
n9426  linear quadratic output systems observability stable realization two-variable Volterra kernel finite dimensional reachable unobservable state space nonlinear bilinear systems
n9427  rational quadratic differential forms frequency domain dissipation Willems two variable polynomial matrices storage reduction integral representation
n9428  fractional differentiators low frequency failure finite rational approximations order half filter law fractional circuits stable passive phase sinc quadrature
n9429  site:arxiv.org minimal realization linear dynamics quadratic outputs observability Gramians quadratic kernel matrix transfer functions reachable reduction stable bilinear outputs poles
n9430  site:arxiv.org quadratic differential forms bivariate polynomial two variable stability energy behavioral Willems Trentelman storage pole zero cancellation
n9431  site:arxiv.org bounded Volterra kernel second order bilinear time invariant operators stable rational transfer finite realisation poles nonlinear systems filters
n9432  site:arxiv.org fractional systems stable rational filters integer order approximation all frequency impossibility half derivative rational approximation Oustaloup
n9433  site:arxiv.org infinite horizon bounded homogeneous fractional Sobolev norm dual pairing half derivative SISO convolution Fourier multiplier linear systems homogeneous Sobolev homogeneous distributions constants
n9434  site:arxiv.org finite dimensional realization separation principal value Hilbert transform analytic signal rational causal broad band quadrature phase shifts no-go
n9435  site:arxiv.org time invariant linear dynamics quadratic output non minimal observable minimal stability unobservable 2025 2026
n9436  finite-dimensional exact signed area 'Sobolev' 'symplectic' quadratic output filter linear time invariant rational system critical infrared divergence chiral current
n9437  site:arxiv.org Gramians Energy Functionals Balanced Truncation Linear Dynamical Systems Quadratic Outputs corrected observability energy quadratic 1909.04597 Volterra 2025 2026
n9438  site:arxiv.org quadratic output observable linear systems Volterra transfer function quadratic form minimal zero output system observable reachable cancellation kernel
n9439  site:arxiv.org limit translations weak convergence matrix coefficients Sobolev translates vanish infinity Riemann Lebesgue L2 Fourier multipliers
n9440  site:arxiv.org fractional integrator first order low frequency leaky integrator Bode finite frequency Oustaloup truncation order implicit cutoffs 2026
~~~
