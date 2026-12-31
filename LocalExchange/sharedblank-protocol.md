# 66B · Can one shared blank remove the dependence on pulse order?

31 December 2026 UTC · [Source 1c848035](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1c84803529a99d0d0114a751302f11cb1445f8e0) · [Plan](../RESEARCH_PLAN.md)

## Comparison and prior work

Turn [66A](firstheat.md) into one receiver with a common set of ready states and two exclusive marks. A program touches the ready group and its own mark only, including reverse transitions. Hold the equilibrium weights fixed. Start with a conditional thermal blank. Use separate launches for the forward or reverse of either program and two cross orders with the first program reversed. Ask what identity the final marks obey and when reversing the order can leave both port probabilities unchanged. Ask what range of efficiency survives over all intensities.

* [Crooks, Eq. (1) and §II](https://arxiv.org/pdf/cond-mat/9908420#page=1), [Phys. Rev. E](https://doi.org/10.1103/PhysRevE.61.2361), treats microscopic reversal with a driven equilibrium reference. [Alhambra et al., Eq. (16)](https://arxiv.org/pdf/1506.08145#page=3), [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.97.062114), reverse a thermal operation using the inverse unitary with a fresh Gibbs bath. [Pricing the arrow of time, introduction](https://arxiv.org/pdf/2612.37826#page=1), December 2026 preprint, distinguishes Gibbs preservation and detailed balance. Take the equilibrium adjoint, conditional independence of past and future and two-level thermalization as established.
* [65V](restingbit.md) measures a conditional second moment in a stationary sequence. Here the two settings can differ and the starting ensemble is the blank. [The competing pulse search](firstheat-protocol.md) covered thermal operations, saturation, first events and other detector models. Additional searches included pump–probe depletion, order effects, kinetic reversal and equilibrium correlations. These do not establish novelty or microscopic accuracy. The calculation tests the remaining implication for two **terminal** port signals.

## Preregistered tests

Let one unit contact mix each ready substate $i$ with its own raised state at gap $k_BT\log 3$ and up rate $1.6 I+.02$ per bin. Close other links for that bin, leaving already written alternative ports protected. Independently calibrate both orientations, use 70/30, hold out other powers, compare a single ready state, several partially overlapping response profiles, disjoint sectors, a hidden permutation during a program and a nonthermal preparation. Track net retained energy and the no-mark symbol. Include an uncontrolled dark-contact leak to challenge the protection premise.

Test the null that A’s terminal probability agrees on AB and BA for time-symmetric controls. Use 150,000 independent trials per order at 70/30, absolute threshold .025 and combined bias .005. Count all launches including empty and invalid, reporting A as one and every other result as zero. Seed 66002. Verify population formulas by independent matrix evolution to $10^{-10}$, including nonsymmetric schedules and arbitrary hidden sizes. Any additional comparisons are controls. A signal excludes order invariance of the chosen device, not quantum mechanics.

## Search log

~~~text
site:arxiv.org matrix detailed balance ordered partial thermalizations transfers common initial state commutator order probability heat kernel hidden reversible transitions
site:arxiv.org Markov detailed balance time reversal pulse sequence identity return probability overlap transition probabilities pump probe equilibrium forward reverse protocol cyclic pair
site:arxiv.org detector competing photoexcitation time reversed pulses ground state depletion pump probe cross saturation population overlap correlated hidden states
site:arxiv.org temporal order effects competing quantum partial measurements order equality QQ identity two projectors order probability classical Markov models
site:arxiv.org thermal operations competing transitions Gibbs reversible operation Petz dual reverse schedule overlap channel leak heat engines supplied work distinguishability
site:arxiv.org "time-reversed" equilibrium transition rates Crooks detailed balance protocol reverse transition matrix product probabilities stochastic thermodynamics time symmetric kernel kinetic barrier
site:arxiv.org detailed balance reverse Markov path equilibrium symmetric correlation overlap collisions probability of returning product Markov kernel time dependent Gibbs tilted detailed balance rates Maes
site:arxiv.org pump probe ground state depletion difference signal competing excitation spectral hole burning population cross sections orientation average stochastic pump
site:arxiv.org reversible Markov chain two step correlation conditional independence detailed balance matrix covariance overlap positive semidefinite mixing past future
site:arxiv.org sequential decision order effect "QQ equality" question order two measurements projective calibration 2025
site:arxiv.org quantum thermodynamics Gibbs stochastic channel reverse detailed balance work supported path thermal operations 2026 retrodiction action
~~~
