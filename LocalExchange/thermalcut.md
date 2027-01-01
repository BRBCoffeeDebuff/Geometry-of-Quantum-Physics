# 72T · A thermal wave can hide a boundary

[Index](README.md) · [Prior work and test design](thermalcut-protocol.md) · [Program](thermalcut.py) · [Data](thermalcut-data.csv) · [Grid](thermalcut-grid.csv) · [Energy](thermalcut-cost.csv) · [Trials](thermalcut-trials.csv) · [Replay](README.md#replay)

**A wave can be in thermal equilibrium and still hardly ever visit the place where a coordinate wraps around.** Assign high energy to the short wave packets next to that seam. Thermal occupation suppresses those packets. Every state still has positive statistical weight in the sense that no nonzero positive measurement is completely invisible.

A shift can bring a wave right up to the seam. One might expect this to require infinite energy. In this example it costs only a finite factor because smaller regions near the seam occupy less and less of the shifted wave. The starting wave can therefore pass the small-square test to every power of the side while the large rectangle sends half of the signal to the dark output.

![Thermal suppression of the measured probability near the seam. The energy of a shifted packet stays bounded below the critical exponent and grows at the critical value.](thermalcut.png)

This uses a deliberately chosen Hamiltonian, far from the ordinary kinetic energy on a ring. It refutes a claim about **finite energy budgets alone**. The construction also fails a stronger requirement that very short pulses increase energy at a uniformly bounded rate. That difference matters when applying results on energy-limited dynamics.

## The model and the claim

On the unit circle with coordinate $0\le x<1$, use the [same two pulse groups](smallloops.md)
$$
 (U(s)f)(x)=f(\{x+s\}),\qquad (W(t)f)(x)=e^{-itx}f(x).
$$
Their commutator loop has the line phase $e^{-ist}$ times $e^{it\lfloor x+s\rfloor}$. Assume an equal-path instrument with that line phase on the bypass. For positive $s\le1$ the dark probability is the mass in $[1-s,1)$ times $\sin^2(t/2)$. A large shape test and its failure are consequently the same in quantum mechanics and in an ordinary ensemble of waves of the specified intensities.

**Claim.** For any fixed $0<\alpha<1$ the Hamiltonian below has a faithful finite-energy Gibbs state at every positive inverse temperature. For any fixed T there is a constant $C_{\alpha,T}$ such that every finite word A of these pulses with $\sum |t_i|\le T$ satisfies
$$
 A^\dagger H A\ \le\ C_{\alpha,T}H
$$
in quadratic forms, independently of translations and word length. Yet the dark probability on squares $(h,h)$ is $o(h^r)$ for **every** positive r and the rectangle $(1/2,\pi)$ has dark probability $1/2$. This is a single infinite model at fixed temperature as h decreases. No choice of the model depending on h is needed.

## Independent packets near a cut

For each $j\ge2$ use two shells, $[2^{-j},2^{1-j})$ and its reflection. Endpoints are immaterial. Within **each** shell take its normalized constant indicator, and all normalized Haar waves on the shell and its dyadic subdivisions. A Haar wave on I is $|I|^{-1/2}$ on the first half and its negative on the second. These functions form an orthonormal basis since repeated bisection gives all step functions on each shell.

Give each vector of support length $2^{-l}$ energy $E_l=2^{\alpha l}$ in fixed energy units. Let $P_l$ be the corresponding projection. This real positive diagonal operator is self-adjoint on the domain with $\sum_l E_l^2\|P_l f\|^2<\infty$. Its multiplicity at level l is
$$
 2+2\sum_{j=2}^l 2^{l-j}=2^l.
$$
The first term counts the two constants. Hence H has compact resolvent and $Z=\sum_{l\ge2}2^l e^{-\beta E_l}$ and all energy moments converge for $\beta>0$. The state $\rho=e^{-\beta H}/Z$ is faithful because every basis weight is positive. Its standard purification is separating for the first-factor algebra. The [Haar heat weights](thermalcut-protocol.md) are known. The separate shell constants keep large, low-energy basis functions from spanning the seam.

Within the last $2^{-j}$ of the circle there are $2^{l-j}$ basis vectors at each level $l\ge j+1$, counting one constant and all nested waves there. No other basis vector overlaps this interval. Thus for $j\ge1$ the mass is
$$
 M(2^{-j})=\frac{2^{-j}}{Z}\sum_{l\ge j+1}2^l e^{-\beta 2^{\alpha l}} .
$$
For every b the tail is bounded by $2^{-bj}\sum_l 2^{(1+b)l}e^{-\beta 2^{\alpha l}}$. Monotonicity between consecutive dyadic endpoints proves faster than any power decay at all small positive widths. Reflection covers the other sign. The difference vector in the purification has norm twice the square root of the dark probability, also smaller than every power. At half a circumference reflection gives $M(1/2)=1/2$. At the companion shape $(1/4,2\pi)$ the extra phase is one. The two rectangles have the same area.

In contrast a Gibbs state diagonal in ordinary Fourier modes has uniform position density, so its square error is $h\sin^2(h/2)\sim h^3/4$. The unusual preparation matters. A discontinuous phase ramp can even have infinite ordinary quadratic kinetic energy cost. We make no identification of the present H with that kinetic operator.

## Why the energy of all intermediate waves stays bounded

Any word A has the form of a single translation followed by multiplication by a unit-modulus function g of total variation at most $2T$ on the circle. Each translated ramp contributes at most $|t_i|$ on smooth pieces and at most $|t_i|$ at its jump. Variation is subadditive for products of unit phases. The adjoint obeys the same bound. We show
$$
 \|P_k A P_l\|\le C(1+T) 2^{-|k-l|/2}
$$
with a numerical constant. No smoothness of the state is assumed.

Take $k>l$ and a unit f in level l. Its translate F is constant on a translated grid of mesh $2^{-l-1}$. The sum of squares of its cell values is $2^{l+1}$, hence $\|F\|_\infty\le 2^{(l+1)/2}$. The sum of squared jumps is at most four times the sum of squares of the cell values.

A level k Haar coefficient of gF on J is bounded by $2^{-k/2}$ times its oscillation on J, by subtracting a constant. Each J has at most one translated grid boundary in its interior. Its oscillation is bounded by the jump there plus $\|F\|_\infty$ times the variation of g on J. The Haar supports at this level are disjoint. Summing squares uses the jump estimate and the square of total variation. The two extra normalized indicator coefficients are each bounded by $2^{-k/2}\|F\|_\infty$. Together the squared bound is at most $C^2 (1+T)^2 2^{l-k}$. Use the adjoint for $k<l$ and unitarity for equality.

Multiply the estimate by $2^{\alpha(k-l)/2}$ to pass to energy amplitudes. The resulting sequence in $k-l$ is summable for $0<\alpha<1$. The triangle inequality in the square-summable sequence space, applied to the sum of translates of $(2^{\alpha l/2}\|P_l f\|)_l$, bounds $\|H^{1/2}Af\|$ by a constant times $\|H^{1/2}f\|$. Extend first from finite expansions by closure, then to mixed states by summation. This proves the claim. Subtracting the positive ground energy merely changes the statement to an affine estimate.

In particular every offset in [72S](movetile.md) has bounded expected energy and bounded ordinary relative entropy with respect to this thermal preparation, uniformly under refinement. The first-tile probability still fails to control the large one. A uniform domination constant cannot exist. For example a translation by half a turn brings positive density from the interior to the seam. Compare the probabilities of ever narrower edge intervals before and after that shift. Their ratio diverges.

## A stronger rate condition fails

Use the normalized constant packet on $[h,2h)$ with $h=2^{-j}$. Its energy is $2^{\alpha j}$. Translation by h moves it onto $[0,h)$. Its squared overlaps with shell constants at levels $j+r$ are $2^{-r}$, $r\ge1$. All Haar coefficients vanish. The exact energy ratio is
$$
 \sum_{r\ge1}2^{-(1-\alpha)r}=\frac1{2^{1-\alpha}-1}.
$$
At $\alpha=1/2$ this is $1+\sqrt2$ for arbitrarily short shifts. At $\alpha=1$ the output energy diverges. The input changes with j, which is allowed when testing a bound uniform over states. For any finite $\omega,E_0$ this violates the uniform short-time requirement
$$
 E_{\rm out}\le E_{\rm in}+(\omega h+o(h))(E_{\rm in}+E_0).
$$
Thus the example meets [the channel condition](thermalcut-protocol.md) uniformly on bounded sets of commands. It does not meet the stronger condition for an evolution. We have also imposed no finite upper bound on the momentum generator of translation. These are possible additional physical premises.

## Checks a laboratory could perform

* On $2^L$ pixels the program resolves all shells through L and Haar waves through $L-1$. It assigns each of the two remaining endpoint pixels energy $2^{\alpha(L+1)}$. The grid Gibbs state is formed from explicit basis columns. The independent continuum calculation sums levels through 160 in logarithms. For the listed exponents the omitted series is negligible since the ratio of successive weights is $2\exp[-(2^\alpha-1)2^{\alpha l}]$ at $\beta=1$.
* At exponent .5 the predicted upper-eighth mass is .0370904944. The grid error falls from .001201 at 64 to $4.56\times10^{-9}$ or less at 512 pixels. The grid **underestimates the smallest resolved square** at 512 by almost a factor of two, giving $8.37\times10^{-21}$ versus $1.675\times10^{-20}$. The endpoint replacement omits unresolved modes. The infinite result rests on the spectral sum. Finite orthogonality, pulse and shell checks pass within $10^{-10}$.
* For a translation by 1/8, the shell energy ratio at 512 pixels is 2.2892, approaching 2.4142. The largest energy amplification on that grid is 4.7596 from the squared largest singular value of $H^{1/2}UH^{-1/2}$. The thermal mean energy rises by .54137 in model units. The finite-grid supremum alone proves no continuum bound.
* Independently calibrate the mode energies, occupations, phase profile and spatial resolution of the edge detector. A mixture of prepared modes suffices for the intensity comparison, but preparing that mixture does not establish its physical origin as a Gibbs state. Count every launch and audit phase reversals and missing records. At 10,000 independent trials per test and seed 72020, the simulated edge fraction was .0346 versus .1218 with the uniform control. The midpoint threshold .081045 separates these particular hypotheses. At the held-out rectangle the thermal fraction was .4972 versus zero on the line, with threshold .25. The second test compares circle to line, not two temperatures.
* With absolute probability bias at most .005, Hoeffding gives a combined risk below $1.4\times10^{-13}$ for the two registered decisions under their stated alternatives, even by using twice the larger bound. That conditional sampling error excludes uncertainty about the instrument model. The other exponents, companion shape and grids serve as controls. A null result could challenge this preparation or its associated pulse law, with no discrepancy predicted between the wave and quantum calculations.

**Decision.** Finite thermal cost is insufficient, even with a common energy bound on all intermediate words. The seam example breaks down as an argument against a uniform infinitesimal rate. The next issue is which physically justified regularity could connect a local measurement to a global phase law. This construction supplies neither an absolute action scale nor a new detector mechanism.
