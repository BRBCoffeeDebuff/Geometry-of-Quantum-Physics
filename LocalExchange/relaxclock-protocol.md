# 80V · Can smooth motion plus a stopping time replace the singular update?

1 January 2027 UTC · [Source d11cfd2c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d11cfd2cba0dd66ccd1a2e4d11e8a98e4f880c79) · [Plan](../RESEARCH_PLAN.md)

## Literature and assumptions

Retain [80T's input, perpendicular first axis and freely tested last sign](midline.md). Consider a physical analogue with a nonnegative stopping time $\tau$. Assume the absolute axial height $h$ grows no faster than $\gamma h(1-h^2)$ with calibrated $\gamma>0$ in inverse seconds. Allow independent longitude mixing at no clock cost as an explicit idealization. Can the correct output be obtained by a smooth displacement up to a variable time? Seek necessary mean and tail costs and test whether a preset independent timer can do it.

* [Pinna, Kent and Stein, IEEE Transactions on Magnetics (2013)](https://doi.org/10.1109/TMAG.2013.2239266), [Eq. (3)](https://arxiv.org/pdf/1210.7682#page=2), give the uniaxial magnetization projection equation. Removing spin current and noise leaves exactly the scalar drift above in suitable time units. [Roy, Bandyopadhyay and Atulasimha, J. Appl. Phys.](https://doi.org/10.1063/1.4737792), [Eq. (11)](https://arxiv.org/pdf/1111.6129#page=3), display the related polar damping term. We are using an existing relaxation law. No claim that a qubit detector obeys it.
* [Monotone quantile coupling](https://arxiv.org/pdf/1311.6070#page=7) and [Zhang and Richardson, Theorems 25 and 27](https://arxiv.org/pdf/2405.08806#page=26), preprint, treat ordered pairs and sharp distribution bounds with fixed marginals. See the [74R screen](stopdelay-protocol.md). We can derive the inequalities needed here by direct integration and a two-point exchange.
* The [earlier phase-routing distinction](../PhaseRouting/README.md) between slow control, hidden minimum and clock is essential. The present $\tau$ is a new calibrated duration. Searched measurement stopping models, classical spin motion, timing statistics, quantile bounds and possible correlated timers. No matching combination located in the sampled literature. No priority claim.

## Planned comparisons

Use dimensionless $u=\gamma\tau$. Check the optimal mean and second moment in this class by direct quadrature, finite assignment, simulation of the differential equation and a deliberately shuffled clock. Compare the expected final height law and freely chosen signs with the rank-one qubit prediction. Check the pole and equator separately, including nontermination, clock cutoff and source of the stopping rule. Test for delay independent of the old or the new direction. Ordinary projectors specify no timing distribution. Distinguish predictions for a delayed rank-one instrument whose record is retained from statements about an arbitrary physical delay.

Seed 80022. At least 250,000 sampled vectors, probability tolerance .005, mean duration tolerance .01, numerical height tolerance $10^{-7}$ in the ODE interior. Use more than one duration cutoff, refine time integration and quantile grids separately. Hold back a .37-radian sign comparison. Derive an observable test of the timing rule if possible and retain failures including costs that merely move to the stop controller.

## Search log

~~~text
site:arxiv.org Landau Lifshitz Gilbert deterministic easy axis spin tan theta switching time logarithm uniaxial macrospin magnetization switching angle delay distribution near plane
site:arxiv.org magnetization switching time delay distribution initial angle stagnation point tan theta divergence 90 degree Gilbert uniaxial anisotropy logarithm
site:arxiv.org simple deterministic model qubit measurement hidden variables stopping time first passage state reduction Born rule nonlinear magnetization Bloch sphere continuous sign Lüders update
site:arxiv.org continuous measurements qubit time distribution collapse logit posterior tan Bloch sphere stochastic differential first passage measurement time minimum speed
site:arxiv.org dynamical reduction hidden variable hemisphere classical model time duration of measurement sign Kochen Specker stochastic detector hidden spin apparatus evolution waiting time
site:arxiv.org "Kochen-Specker model" detector time distribution hidden Markov measurement delay qubit 2025 2026 stopping times
site:arxiv.org ordered one dimensional optimal transport convex cost quantile coupling theorem strong stochastic order passage time waiting exponential moments
site:arxiv.org sharp bounds distribution difference two random variables given marginals Makarov theorem stochastic precedence order directional constraint causal coupling
site:arxiv.org smooth population transport Lipschitz vector field probability density near fixed stagnation hypersurface exponential decay finite time lower bound duration transport
site:arxiv.org nonunitary Bloch equation sinh logistic projective measurement collapse state reduction finite time nonlinear qubit Born rule tan theta sign spin equator duration
site:arxiv.org detector classical timing differences spin magnetization projective measurement delay tail Gilbert damping stochastic measurement foundational alternatives
site:arxiv.org ontological model time for measurement duration "quantum" hidden variable qubit continuity first passage disturbance measurement bound time angle sign response
"uniaxial" "ln" "tan" time delay magnetization nanomagnet switching angle log "tan" stress anisotropy equation Roy Bandyopadhyay
"magnetization" "magnetization dynamics" d theta/dt sin theta cos theta "tan" exponential uniaxial damping exact  analytical solution Landau Lifshitz site:arxiv.org
site:arxiv.org "quantile coupling" optimal convex cost one dimension theorem stochastic order real line Wasserstein W1 Wp increasing measure coupling
"quantile coupling" "convex" real line theorem optimal transport one dimension Santambrogio theorem 2.9
site:arxiv.org common stopping time statistically independent output random log-odds state distributions quantum measurement stopping times measurement outcome clock detection
site:arxiv.org freely chosen measurement time delay random classical hidden variables qubit temporal instruments correlations Bohmian Stern Gerlach collapse rates waiting time distribution
site:arxiv.org "uniaxial" deterministic switching invariance macrospin diffusion magnetization time analytic solution "tan" from perpendicular angle "Landau"
site:arxiv.org detector model "qubit" "stopping time" "Born rule" threshold crossing absolute amplitude time scale first passage hidden variable
site:arxiv.org measurement time quantum state information collapse statistics qubit log odds distribution martingale nonlinear stochastic deterministic hidden variables sphere 2025 2026
~~~
