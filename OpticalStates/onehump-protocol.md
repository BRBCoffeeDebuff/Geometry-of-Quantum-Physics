# 53M · Is there just one cheapest switch at a finite speed?

30 December 2026 UTC · [Source 2e3a5e6](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2e3a5e6ced17646481a24eaa451bce7900d837d6) · [Plan](../RESEARCH_PLAN.md)

## Claim

Use exactly [53L](cheaploop-proof.md), including the full unit column, one fixed point, uniform light throughout a period, mean transfer at least $p$ and mean squared speed at most $B^2$. Determine whether a minimizer exists, whether its intensity is unique and whether it must give one symmetric rise and fall. Probe phase, sign and additional paths separately. Seek a continuum certificate of the global minimum for **$p=1/2,\ B=1/2$**, of width at most .00025. An optimization on a finite grid alone fails this assignment.

The conventional calculations for a prescribed switch agree on the time-resolved intensities. The extra principle is the choice of a cheapest switch. It would predict a shape only under the assigned budget, preparation and cost. A unique optimum does not establish that nature builds such a switch.

## Closest work

* [Brasco and Franzina, Prop. 2.6 and discussion after Eq. 1.8](https://arxiv.org/pdf/1403.0280#page=4), [published](https://doi.org/10.2996/kmj/1414674621), describe hidden convexity along square-root curves for local and nonlocal Dirichlet energies. [Chermisi and Muratov, Thm. 1](https://arxiv.org/pdf/1303.6375#page=6), [published](https://doi.org/10.1088/0951-7715/26/11/2935), and [Néel wall uniqueness](https://doi.org/10.1098/rspa.2015.0762) exploit related convexity for magnetic walls. Their nonlocal expense on one component differs from the two-component loop here.
* [Periodic rearrangement, Thms. 1.4 and 4.1](https://arxiv.org/pdf/2404.06462#page=21), manuscript and references there on Riesz rearrangement on a circle. See [51D](halfprice-protocol.md) on the earlier mixed trace problem. We can use elementary two-point reflections if uniqueness holds.
* [Guaranteed Lower Eigenvalue Bounds, Thm. 4.9](https://arxiv.org/pdf/2607.04247#page=12), 2026 preprint on spectral methods for Schrödinger operators. The present two test operators need different point constraints. Screened also density-functional duality and fractional kinetic energy. The new task is a paired variational estimate and its verification. Search coverage is selective. None of these mathematical tools is claimed as original.

## Checks

Try two independent estimates. For an upper bound construct a real angle, verify the exact initial constraint, speed, transfer and energy, retaining a rigorous truncation allowance. For a lower bound try Fourier matrix positivity with tails for the constant and the pinned component separately. Check the sign of every multiplier and verify bounds independently of the search that proposed them. Use different cutoffs and deliberately omit the return constraint. Compare with the finite [53L bound](cheaploop-proof.md) and a held-out positive combination of two candidate intensities. Require $10^{-9}$ agreement for direct propagation of fixed smooth finite angles after grid refinement. Report any missed target. No inference from samples to untested hardware.

## Queries

~~~text
1 optimization half Sobolev harmonic map circle Dirichlet energy Hellinger distance squared probabilities convex fractional Fisher information spectral fractional Laplacian Donsker Varadhan level 2 empirical measure rate function
2 site:arxiv.org convexity Fisher information Dirichlet form sqrt density Markov jump process Donsker Varadhan reversible fractional graph strict convexity
3 site:arxiv.org hidden convexity nonlocal functionals fractional Laplacian principal eigenvalue square root interpolation Picone inequality positive ground state Brasco
4 site:arxiv.org convex constrained nonlocal variational problem square root density probability simplex extension Hellinger dual potentials Fisher Donsker Varadhan reversible Markov generator fractional
5 site:arxiv.org optimal switching path energy fractional Dirichlet geodesic convexity probability constraints periodic boundary prescribed endpoint finite speed minimizer
6 site:arxiv.org harmonic maps circle half harmonic Dirichlet energy convex reduction via square roots equator sphere magnetic wall energy minimizers symmetry
7 site:arxiv.org certified bounds Fourier Galerkin eigenvalue computations periodic Schrödinger operator Schur complement tail residual Kato Temple interval arithmetic
8 site:arxiv.org periodic Schrödinger operator lower bound plane waves Schur complement guaranteed eigenvalue bounds inertia Fourier cut-off occupation density constraints potential
9 site:arxiv.org kinetic energy density potential conjugate convex dual Lieb density functional Donsker Varadhan scalar periodic eigenvalue ground-state representation Hardy fractional nonlinear variational
10 site:arxiv.org minimizing local nonlocal Dirichlet perimeter magnetic domain walls symmetry minimizer uniqueness convexity Neel Capella Melcher Muratov
11 site:arxiv.org sharp Gagliardo Nirenberg anchored zero Sobolev loops optimal control leakage probability unit norm mean Fisher information speed elliptic functions pendulum constrained
12 site:arxiv.org Hellinger distance interpolation constrained Dirichlet energy unique geometric mean sqrt u fractional p Laplacian convexity Picone inequality 2026
13 "Convexity Properties of Dirichlet Integrals and Picone-type Inequalities" Brasco Franzina DOI proposition nonlocal
14 site:arxiv.org certified Fourier lower bounds point constraint constant jellium H^{1/2} circle rank one roots eigenvalue interpolation Hardy inequalities delta Schur complement
15 site:arxiv.org 2026 convex density functional pure two orbital minimization dual potential quantum ground state certified bounds dynamical control time prescribed occupations
16 site:arxiv.org fractional Sobolev rearrangement circle Polya Szego periodic symmetric decreasing rearrangement nonlocal kernel Fourier torus equality sharp
17 site:arxiv.org polarization rearrangement two point inequality monotonicity nonlocal Gagliardo kernel half circle periodic one dimensional fractional Cabré Csató Mas
18 site:arxiv.org polarization method foliated Schwarz symmetry sphere two point rearrangement Dirichlet local Donsker Varadhan positive integral
~~~
