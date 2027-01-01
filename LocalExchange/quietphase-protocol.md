# 74X · Can a sensor report when the arm changed without revealing the other laboratory's setting?

1 January 2027 UTC · [Source b363bdef](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b363bdefc889df167594fa844513266cc9c3cd52) · [Plan](../RESEARCH_PLAN.md)

## Screen

Use the explicit one-switch-per-half-turn construction of [74W](hiddenorbit.md). The switch phase has translated density $|\sin(u-b)|/2$ on a circle of length $\pi$. Give a fixed hypothetical sensor access to the local history and independent randomness. Can its output law be constant in $b$ yet useful for estimating the switch time? Quantify the stability for guessing which half contains it, with a finite angular mesh or error bar.

* [Banik et al., Eqs. (15)–(17)](https://arxiv.org/pdf/1204.3835#page=6) and [74W's prior screen](hiddenorbit-protocol.md) supply the biased direction and the distinction between a history and a physical measurement. [Breiding et al., Def. 2.25 and Thm. 2.26(1)](https://arxiv.org/pdf/2109.14996#page=14), [Advances in Mathematics](https://doi.org/10.1016/j.aim.2022.108361), give injectivity of the cosine transform on measures over unoriented directions. Translating by a quarter turn yields exactly the planar sine transform needed here. Attribute the exact inversion principle to prior work.
* [Rassouli & Gündüz, Prop. 1](https://arxiv.org/pdf/1712.08500#page=5), [IEEE JSAIT](https://doi.org/10.1109/JSAIT.2021.3053432), give the finite-alphabet null-space condition for useful disclosure under perfect privacy. [Total variation version](https://arxiv.org/abs/1801.02505) studies an information measure for private data. The setting here is a continuum of translated distributions with a worst deviation of an unconditioned binary rate and a specific timing score. [Ter Morsche & Schurer, §1.2](https://pure.tue.nl/ws/portalfiles/portal/4251918/699491.pdf#page=4) illustrate derivative comparison with periodic splines. A derivative estimate alone does not give a realizable bounded readout.
* Searched later privacy filters, hidden-variable readout, absolute uncertainty, stability of geometric transforms, interpolation, extremal derivatives and circular deconvolution. Public full texts or index entries for selected sources only. Failed searches confer no priority.

## Checks before calculation

1. Give the remote angle a uniform prior in the plane for scoring. The local readout must guess the first or second half of the switch interval with no knowledge of the angle or sign result at the other station. A physical fixed local quantum measurement sees the maximally mixed state for every setting. Check an ideal timing sensor, a constant output, a sign alone and an angle-dependent calibration. Bound the advantage over one half at zero leakage, small positive half-range $\epsilon$ of the report probability and on an even grid. Seek a matching leading term or retain the gap. Do not assume smoothness of the sensor.
2. Use independent integration, finite optimization and direct history draws. Include an unresolved angular oscillation and a held-out offset. Seed 74024, at least 100,000 draws per major case, absolute rate tolerance .007. Refine mesh and sampling separately.
3. Only prospective contrast for a programmable history reader. Fix the binary early answer in advance. Use 32 equally spaced remote settings and 32,768 independent launches per setting, .002 absolute bias per frequency, simultaneous two-sided Hoeffding .001 error, and 20,000 synthetic experiments. Report the bound implied by the observed spread. Keep misses by predeclared random guesses. No direct access to a hidden phase is assumed in a real optical experiment.

## Search log

~~~text
singlet ontological model Gisin biased sampling hidden variable additional knowledge nonsignaling ontic direction distribution cosine transform trivial information
Kochen Specker qubit hidden variable measurement unobservability additional information cannot improve prediction Colbeck Renner non signaling hidden variable no access trajectories
hidden variables singlet no signaling accessible information Bohmian absolute uncertainty quantum equilibrium measurement trajectories no observation no-signalling
Valentini signalling singlet conditional nonequilibrium trajectory knowledge no signal refinement state local measurements additional information Bell
qubit steering non signaling extension maximal entanglement singlet uniform deterministic outcome no improvement classical record no disturbance Gisin remote preparation hidden variables
cosine transform spherical hemispherical even measure injective Funk Hecke zonoid absolute cosine spherical harmonics uniqueness direction distribution equator
Wiener Tauberian theorem Fourier series translations compact circle nonzero all frequency completeness injectivity convolution circular tomography |sin|
qubit steering no-information without disturbance single qubit signal ensemble equality deterministic response preparation noncontextual maximally mixed antipodal states Fourier analysis
non-signaling hidden variable readout joint path parity remote basis accessible records hidden trajectories cosine distribution convolution no signaling measurement precision
noise stability inverse cosine transform circle Fourier coefficients BV Lipschitz deconvolution minimax rate even directional measures
Bohmian particle trajectory remote measurements prediction unobservable nonlocality no signalling measurement absolute uncertainty weak probes 2025 2026
Kochen Specker qubit sphere ontological distribution unique maximally epistemic even components absolute cos injective harmonic no signaling
site:arxiv.org cosine transform even measures injective sphere segments Schneider spherical harmonics inverse support functions zonoid cosine
"cosine transform" "injective" even measures sphere inverse directional distribution planar radius curvature convex geometry
site:arxiv.org cosine transform circle support function curvature measure "h''" planar convex bodies Fourier inversion
reconstruct directional measure planar zonoid stability support function derivative square root Lipschitz  Hausdorff arc probability
stable inversion spherical cosine transform even measures discrepancy Hausdorff rate directional distribution projection bodies stability
differential inequalities sharp Landau Kolmogorov periodic Euler splines absolute first derivative signal second derivative bounded curvature arcs
perfect privacy independent output kernel information theoretic zero leakage full rank matrix operator conditional expectation injectivity MMSE maximal correlation data privacy
perfect privacy disclosure causation continuous variable complete family conditional distribution invertible convolution ancillary statistic bounded completeness
measurement independence singlet model knowledge secret timing full rank conditional measurements exact noise Fourier angle classification
no-signalling approximate nonlocal hidden state accessible information steering Kochen Specker qubit model impossibility predicting measured hidden variables
site:arxiv.org Rassouli Gündüz perfect privacy full column rank null space Proposition privacy utility tradeoff
site:arxiv.org "Perfect privacy" useful data "linear" kernel independence Markov zero disclosure continuous leakage 2025 2026
site:arxiv.org plane "h′′" "radius of curvature" support function zonoid sine transform even generating measure 2025
site:arxiv.org "zonoid algebra" cosine transform injective even Theorem uniqueness
site:arxiv.org "Kolmogorov" comparison theorem Euler splines derivative optimal control extremal periodic functions least deviation trig
"minimum" "cosine transform" phase angular discrimination full rank convolution leaking visible dependent hidden parameters privacy optimal guessing
"optimal recovery" tomography circular convolution sum absolute curvature arc probabilities best estimation worst case integrals harmonic kernels
"On perfect privacy" Rassouli Gunduz IEEE 2021 DOI
"zonoid algebra" cosine transform local stability recovery 2026 citations
cosine transform "optimal recovery" derivative bound integral noisy observations trigonometric periodic second order inverse extremal arcs convolution
privacy utility guessing probability maximal leakage lp TV Rassouli total variation privacy posterior 2025 2026
exact Kolmogorov comparison theorem periodic splines trigonometric bounded second derivative plus function y''+y extremal derivative
~~~
