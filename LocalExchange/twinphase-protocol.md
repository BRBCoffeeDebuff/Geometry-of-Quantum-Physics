# 88M · Do two visits help if their common duration can change?

2 January 2027 UTC · [Source 15bfc689](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/15bfc68919314dfd763bfde1deb958522cf2382d) · [Plan](../RESEARCH_PLAN.md)

## Question and comparison

Take [88L's decision problem](halffringe.md) with at most two identical phase visits. Now vary the scale $a\ge0$ in $\theta=a(p-x)$ globally, independent of the launch. Seek the exact smallest uniform calibration bias over both controls and durations. Compare one optimized visit, a half turn per visit, and the same total duration in one visit. Retain phase wrapping in the domain of the optimization. The useful comparison counts total exposure as well as visits. Do not optimize two unequal durations without a new analysis.

The [88L screen](halffringe-protocol.md) covers positive approximation, Gauss rules and earlier work on bounded quantum filters. [Kaubruegger et al., Eq. (2)](https://arxiv.org/pdf/2102.05593#page=3), [PRX 11, 041045](https://doi.org/10.1103/PhysRevX.11.041045), optimize a mean squared estimation cost under a specified prior. [Optimizing Passive Quantum Clocks](https://doi.org/10.1103/PhysRevA.90.042310) concerns long-term clock performance. Here the target is the worst bias of integrated binary rates as the gain varies. The shifted integration interval affects which global positivity constraints bind. Searches included later Ramsey work, constrained two-harmonic optimization and moment bounds. Public records and selected texts only, no priority inference.

## Checks

Seek a global analytic bound and feasible optical amplitudes, or retain a counterexample. Compare a separate grid of phase scales and sampled linear constraints with a continuous optimization in two harmonics. Check probability caps and numerical synthesis on a separate angular grid to $10^{-7}$, maximum-area and calibration values to $10^{-5}$ or better. Include $a=\pi$, $a=\pi/2$, the best one-pass scale and several wrapped cases. Retain any infeasible extrapolation of the proposed optimum outside its validity range. Show the effect on fresh 70/30 launches and an extreme gain calibration.

## Search log

~~~text
site:arxiv.org quantum phase threshold average decision binary sign bounded by 1 sine polynomial degree two extremal average phase sign gap Legendre constraints
"Extremum problems" trigonometric sine polynomial first harmonic second harmonic bounded absolute value maximize integral interval critical value second harmonic
site:arxiv.org optimal quantum query binary two phase discrimination prior half circles shifted unknown parameter range optimal interrogation time two uses
site:arxiv.org degree two sine polynomial coefficient region nonnegative trigonometric polynomial extremum two harmonics amplitude phase DUMITRESCU
site:arxiv.org one sided best polynomial approximation 1/sqrt(1-x^2) weighted Jacobi partial interval integral constrained Hermite Gauss
site:arxiv.org quantum signal processing extremal minimax approximation interval partial sign interpolation angle optimal 2026
site:arxiv.org bounded phase precession optimal interrogation times Bayesian binary classification prior adaptive metrology clock restricted prior interval two qubit
site:arxiv.org quantum Fisher estimation finite bandwidth phase gate optimize interrogation times Bayesian uniform prior unambiguous range sine Ramsey
site:arxiv.org "Constrained minimax approximation for quantum signal processing" integral error sign query polynomial approximation 2026
site:arxiv.org Gauss quadrature Hermite interpolation one sided sharp polynomial envelope contact nodes Markov moment problem majorant
site:arxiv.org phase estimation optimal tradeoff aliasing prior Bayes binary number conjugate phase clock time duration multiple passes interrogation interval uniform binary sign decision
~~~
