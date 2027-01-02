# 75H · Can two ordinary readings at different times rule out every random forward turn?

1 January 2027 UTC · [Source 23cc9403](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/23cc94035b1a607624cd94771926d3c3a7d7c40c) · [Plan](../RESEARCH_PLAN.md)

## Prior work and scope

Use one calibrated local signal initially in $|0\rangle$ and real rotations between zero and $\pi$ about the same axis. At each of two ordered stops, on fresh launches, take the mean of each of the two in-plane Pauli components. Test compatibility with a single ensemble of arbitrary monotone schedules sampled independently of the chosen stop. Seek an exact criterion and an explicit negative example despite increasing average population.

* [Chen et al., Eq. (2)](https://arxiv.org/pdf/1811.09053#page=3), [Nature Communications](https://doi.org/10.1038/s41467-019-11502-4), interpret qubit dephasing as an ensemble of different fixed frequencies. We allow correlated, time-dependent speeds and arbitrary rests with a fixed orientation and total angle. [75G](clockbypass.md) illustrates the need to specify an input and a reference before interpreting these data.
* [Yang and Xie, §5, Eqs. (53)–(54) and Thm. 4](https://arxiv.org/pdf/1605.02431#page=12), [Signal Processing](https://doi.org/10.1016/j.sigpro.2017.07.024), address the moment problem on an arc. Individual first moments on a semicircle reduce to its convex hull. Our issue is the order of a pair of angles with only partial marginal information.
* [Strassen, Thm. 11](https://doi.org/10.1214/aoms/1177700153), Ann. Math. Statist. 1965, and [Armbruster, p. 1](https://www.math.utoronto.ca/mccann/1855/papers/Armbruster13%2B.pdf), preprint, concern existence of couplings for prescribed distributions. The first-order version on the line also follows by matching quantiles. Here the distributions themselves are free subject to two measurements per stop.
* Searches included stochastic order, optimal moment inequalities, dephasing, time-change processes and later work. Partial public access, including summaries and preprint versions. No claim of priority for the particular two-stop elimination. No microscopic interpretation of the rotation law is assumed.

## Register comparison

Use $a,b$ for successive probabilities of arm one and $c,d$ for successive half-means of $X$. The ordinary real rotation gives $(t,\sqrt{t(1-t)})$ for a definite population $t$. Test whether the four means fit a forward pair. Check equal means, pure and mixed ends, exchange under time and arm reversal, zero speed, and the effect of a sign change of the rotation axis. Compare an explicit coupling or obstruction with linear programming on refined ordered grids, a direct wave calculation and held-out random mixtures. Target error $10^{-8}$ on analytic examples and controlled grid bias. Include a raw intensity version.

Primary case $a=.4,\ b=.5$, first state pure with nonnegative amplitudes, second an equal mixture of endpoint states. Use the score $c-d-b+.75a$. Establish a rigorous upper bound before testing, abandon it if it fails. Use 4,096 independent launches per setting, .01 absolute bias per binary probability and one-sided Hoeffding error .001. Record all outcomes, count missing successes as zero, retain timing, sample 20,000 synthetic experiments, seed 75008. This tests a common direction and a nonreversing ensemble with the specified calibrated readout. Other schedules are diagnostics.

## Search log

~~~text
quantum speed limit dynamical simulation dephasing classical stochastic time random monotone operational time clock quantum channels phase noise
"monotone" "dephasing" random clocks quantum dynamics stochastic time changes classical simulability correlation function random Hamiltonian ensemble qubit frequency
"classical" "dephasing" stochastic process Hamiltonian ensemble nonclassicality phase damping qubit time ensemble simulations disorder Chen
moment problem ordered random variables two angles prescribed trigonometric moments stochastic order coupling convex hull pairs on semicircle
monotone time reparametrizations expectation phasor ordered moments arc convex hull mean stochastic dominance Strassen trigonometric polynomial
dephasing nonmonotonic classical noise time change process increasing clock quantum channels Bochner subordination intrinsic decoherence
quantum channel stochastic clock monotone time random unitary evolution delay control fractional probability current Jensen arcs
fixed time random unitary channels dephasing Hamiltonian ensemble process tensor consistency classical noises multiple times 2026
"ordered" "moment problem" variables means variances stochastic dominance necessary sufficient bounds probability supports comparison
"moment problem" "stochastic dominance" prescribed Chebyshev Markov moments random variables exists first order stochastic dominance
convex hull pairs of points circle ordered arc product half circle two points support function orbitope trigonometric moment cone
frequency selective Vandermonde decomposition Toeplitz matrix trigonometric moment problem interval semicircle arxiv theorem
"pure dephasing" classical simulation random Hamiltonians Chen arXiv qubit disorder phases canonical Hamiltonian ensemble
optimal uncertainty quantification moment constrained coupling distributions generalised transport optimization Neufeld arxiv
"Strassen" sufficient conditions existence probability measures stochastic dominance first order coupling 1965 theorem
moment constraints joint support moment linear programming optimal probability inequalities Bertsimas Popescu theorem pdf
Yang Xie Frequency selective Vandermonde decomposition 2018 DOI Signal Processing pages
Strassen 1965 "The existence of probability measures" Theorem 11 closed order coupling theorem exact page DOI
ordered two means variance bounds partial moments covariance truncated moments optimal support function linear probability convex order trigonometric arcs
~~~
