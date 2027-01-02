# 87X · Can we reconstruct the shares without a starting neighborhood or any power readings?

2 January 2027 UTC · [Source 374bbaee](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/374bbaee21dddc2eb521ff3b2fe7b51c4021085e) · [Plan](../RESEARCH_PLAN.md)

## Precise task and prior

Use [87W](readangles.md), the known positive gains and a single list of corrected principal phase differences to a reference branch. Reconstruct the normalized share vector for the full prescribed finite sweep, $0<T\le4$. Require convergence from every feasible start, a residual bound, stability to bounded angle errors and an explicit control showing what happens with a missing calibration.

* [Gaubert and Qu, Eq. (4)](https://arxiv.org/pdf/1307.4649#page=2), [Integral Equations and Operator Theory](https://doi.org/10.1007/s00020-014-2193-2), use contraction of a diameter seminorm. The fixed point theorem and its geometric error estimates are standard. [Wang and Lu, Eqs. (2a)–(2h)](https://arxiv.org/pdf/1503.01002#page=2), technical report, use a common multiplier for the capped simplex. Here the constraint is nonlinear in frequencies and the normalization need not be a Euclidean projection.
* [Feuillen et al., Theorem 2](https://arxiv.org/pdf/1912.02880#page=2), [IEEE SPL](https://doi.org/10.1109/LSP.2020.2973506), bound projected back-projection error for phase-only sparse linear sensing. [The preceding screen](readangles-protocol.md) covers inverse measurements for Hamiltonians. Our data are relative angles of a nonlinear propagation with common feedback. The question is whether a simple correction, scalar normalization and clipping are contractive with the proven constants. Public sources only. One empty search. No priority claim.

## Design before implementation

Run the [87T](sameall.md) pair at $T=4$ from balanced frequencies, a vertex and an independent random start. Reserve simplex boundaries, a tie, weak gains and groups of size 2, 3, 8, 16 at durations 1 and 4. Generate the inputs with a separate ODE method. Compare noiseless recovery with .001 radian bounded errors and an omitted phase calibration. Include $T=8$ as a stress test. Seed 8724. Test fixed point step tolerance $10^{-10}$ in frequency span and actual noiseless maximum error $10^{-6}$ in shares, with 500 iterations allowed. Compare forward solver refinements separately. Save trajectories for the primary inputs. No claim that stability in frequency means equal sensitivity to every small share.

For an instrument certify the winner only when every feasible input consistent with the stated error has the same strict minimum. Count abstentions separately and as failures for unconditional performance. Compare conventional coherent dynamics and direct phase ordering.

## Search log

~~~text
site:arxiv.org Hamiltonian learning Gibbs iterative inversion fixed point contraction short time nonlinear direct reconstruction short time measurements expectation values
site:arxiv.org phase-only reconstruction iterative fixed point projection phases global convergence Lipschitz contraction finite measurement intensities
site:arxiv.org "oscillation seminorm" monotone additively homogeneous map nonexpansive fixed points Hilbert seminorm relative values operator
site:arxiv.org normalized clipping common shift monotone oscillation norm simplex projection water filling bisection Lipschitz range seminorm
site:arxiv.org vector "simplex" projection weighted norm separable convex constraint scalar multiplier root clipping normalization
site:arxiv.org global convergence "phase-only" projected gradient contraction fixed point nonlinear inverse near identity one-bit phase reconstruction
site:arxiv.org phase errors direct reconstruction detunings oscillator frequencies graph feedback fixed point Hamiltonian robust
site:arxiv.org 2026 iterative Hamiltonian learning global convergence reconstruction tomography phase feedback inversion contraction
"phase-only" "contraction mapping" recovery inverse reconstruction Fourier amplitudes iterative relative phases source
site:arxiv.org Banach fixed point contraction noisy iterations a posteriori error contraction constant exact first residual
site:arxiv.org projected iteration "span seminorm" nonlinear map normalization fixed point bisection operator control Bellman
site:arxiv.org projection onto probability simplex efficient algorithm threshold Wang theorem KKT multiplier
site:arxiv.org Banach contraction mapping a posteriori error estimate fixed point contraction factor stopping rule proof short
site:arxiv.org reconstruction via phases projection back projection phase only complex measurements 2026 convergence iterations signal recovery error
site:arxiv.org "span seminorm" contraction "normalization" value iteration operators monotone nonexpansive 2026
~~~
