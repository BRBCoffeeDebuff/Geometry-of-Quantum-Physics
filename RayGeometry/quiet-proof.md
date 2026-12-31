# 34L · Recovering the released energy from conditional means

[Picture and instrument](quiet.md) · [Closest results](quiet-protocol.md) · [Solver](quiet.py)

## 1. What is assumed about probability

Let $\mu$ be the unknown probability measure of energy $E\ge0$ released by a preparation without a tap, divided by a specified action unit. Let $S_u$ denote the event of no signal at the tap and $Y$ the energy measured in the transmitted output. The depth $u$ has time units. Assume for every Borel set $B$
$$
\Pr(S_u,\ Y\in B)=\int_B e^{-2uE}\,\mu(dE). \tag{1}
$$
At $u=0$ all launches are silent at the tap. Equation (1) is a **cross-experiment consistency premise**. It asserts undisturbed energy on the silent branch and a known exponential selection weight, extended from sharp-energy tests to arbitrary input preparations. One need not suppose an actual energy value was hidden on every trial. Calibration on sharp energies alone does not establish (1) on coherent superpositions. For example a context-dependent readout can use (1) with a different prior measure only when the tap is inserted, while still reproducing every sharp-energy calibration.

In the usual quantum implementation the silent filter is $e^{-uH}$ and the transmitted energy projection is $\Pi_B$. Applying the Born rule to their composition gives (1) with the spectral measure of $H$. For independent modes a lossless tap with mode power transmissions $e^{-2u\omega_j}$, empty unused inputs and ideal detection of every reflected excitation has this action. The factors multiply to $e^{-2u\sum n_j\omega_j}$ on energy labels. This is an explanation within quantum theory. Below we take (1) directly as a statistical assumption and do not use the Born rule to assign $\mu$.

## 2. A mean curve fixes the distribution

Put $L(u)=\Pr(S_u)$ and $m(u)=\mathbb E[Y\mid S_u]$. By (1), for $u>0$,
$$
L(u)=\int e^{-2uE}\mu(dE),\qquad
(\log L)'=-2m(u),\qquad m'(u)=-2\operatorname{Var}(Y\mid S_u)\le0.
$$
Exponential damping makes differentiation legitimate away from zero. Use continuity of $L$ at zero to obtain
$$
L(u)=\exp\left[-2\int_0^u m(s)\,ds\right]. \tag{2}
$$
This is the continuous version of [the established zero-photon subtraction relation](quiet-protocol.md). It determines $\mu$. For example taking integer multiples of any fixed positive $u_0$ determines all moments of $e^{-2u_0 E}$ on $[0,1]$. Polynomial approximation then gives uniqueness. Exact equality of the mean curves on an open interval also suffices by analyticity of the Laplace transforms and normalization at zero. This argument provides no stability of analytic continuation from noisy samples.

Let the calibrated action-normalized pulse have spectral action measure $\nu(d\omega)=|x(\omega)|^2 d\omega$ or its spectral-theorem equivalent, with no stationary component, and finite action and energy. The **second premise** is
$$
m(u)=\int\omega e^{-2u\omega}\nu(d\omega).
\tag{3}
$$
This is the ordinary wave energy of the harmonically smoothed input in the chosen action units. Equation (3) can be tested with an average over silent transmissions. The actual transmitted energy on a random run need not equal the classical mean. Its interpretation as a conditional mean is extra physics.

By Tonelli and (2),
$$
L(u)=\exp\int(e^{-2u\omega}-1)\nu(d\omega),\quad
\mu(\{0\})=e^{-\nu((0,\infty))}.
$$
Expanding the exponential identifies $\mu$ as the sum of a Poisson number of independent frequencies drawn proportionally to $\nu$. For $\nu=0$ the result is a point mass at zero. This recovers the [energy law of 33V](../ActionScale/spectrum-proof.md) from the two statistical premises. The [minimum on the sheet](../ActionScale/boundary-proof.md) is the mass of $\nu$ in calibrated units. With $\nu$ from a difference wave this gives the zero probability for that difference. Equating this with a projection of one original quantum state on the other requires a further realization of a displacement or a separate proof like [34J](budget-proof.md).

There is an important circular version. Given a ray $\psi$ and generator $H$, suppose one stipulates that the conditional mean is the usual quadratic expectation on $e^{-uH}\psi$ after normalization. This equals $-\tfrac12(\log\|e^{-uH}\psi\|^2)'$. Equation (2) then sets $L(u)=\|e^{-uH}\psi\|^2$. Uniqueness returns exactly the spectral Born law. Conversely that law and (1) imply all these conditional means. This replacement is **equivalent data for this observable**, so it cannot count as an independent derivation of the universal probability rule.

## 3. A finite list can be fooled exactly

For one mode in units of its free step put $T=e^{-2u}$. Let $G(T)=\sum p_n T^n$. The raw silent fraction and the mean transmitted energy multiplied by the silent indicator are $G(T)$ and $TG'(T)$ respectively. Measure both on all launches. The ratio is conditional. For $G_0(T)=e^{2(T-1)}$ set
$$
G_1(T)=G_0(T)-.07(T-1)^2(T-.5)^2.
$$
The five probability changes are $(-.0175,.105,-.2275,.21,-.07)$. All resulting probabilities are nonnegative by direct substitution, and higher bins are unchanged. Double zeros at 1 and .5 preserve normalization, the initial mean and both tests at half transmission. At .1 the difference in silence is $.07(.9)^2(.4)^2=.009072$. The conditional means are 0.2 and 0.253553. For any finite list include 1 and multiply the squared factors $(T-T_j)^2$ over the distinct settings. Any strictly positive reference distribution tolerates a sufficiently small nonzero coefficient, since only finitely many bins change. Include a factor at zero if the vacuum probability itself is among the observations. No fixed finite list identifies an unrestricted histogram by these tests alone.

The [per-bin table](quiet-bins.csv), [raw and conditional rates](quiet-data.csv) and [cutoff check](quiet-cutoff.csv) follow from direct summation, with the derivative formulas checked to $10^{-10}$ at the last cutoff. The same alternative is realizable as an ordinary quantum mixture of energy states. These data do not test the foundations of quantum theory.

For monitor efficiency $\eta$ and independent dark probability $d$, put $v=T+(1-T)(1-\eta)$. In a binomial transmission model the probability of no recorded reflection is $(1-d)G(v)$. The joint transmitted energy moment is $(1-d)TG'(v)$ since a surviving quantum has conditional transmission probability $T/v$ when $v>0$. An unobserved absorption is not a transmitted quantum. Thus a Poisson law still has conditional mean $2T$ while its silent fraction can be seriously biased. See [loss control](quiet-loss.csv). The [one held-out test](quiet-test.csv) uses the ideal difference $\Delta$, margin $\Delta/2-.001$ and $n=\lceil\log(100)/(2(\Delta/2-.001)^2)\rceil$ under independent repetitions. All alternative settings are diagnostics.

## 4. Continuous example and finite probability brackets

For [the unit pulse](budget-proof.md) the action density is $4\omega e^{-2\omega}$. Thus
$$
m(u)=(1+u)^{-3},\quad L(u)=\exp[-1+(1+u)^{-2}].
$$
An independent density calculation uses mass $e^{-1}$ at zero and densities with weights $e^{-1}/n!$ for $n\ge1$, gamma shape $2n$ and rate 2. These follow by convolution of the unit action density. The [quadrature](quiet-pulse.csv) integrates these densities times $e^{-2uE}$ and $Ee^{-2uE}$ independently over $E\le100$. Truncating the mixture after $k$ terms loses at most the Poisson tail beyond $k$ in probability and the tail beyond $k-1$ in the joint first moment. The largest retained gamma tail bounds the discarded mass above 100. Its first moment is bounded by $k$ times the tail at shape $2k+1$ and rate 2. The final numerical errors are under $10^{-8}$. [Equal original means](quiet-compare.csv) also occur for deterministic energy one and for an exponential law of mean one. They give $L=e^{-2u}$ and $1/(1+2u)$ respectively.

For $0=u_0<\dots<u_n=U$, monotonicity sandwiches (2) between
$$
\exp[-2\sum_i (u_{i+1}-u_i)m(u_i)]\le L(U)
\le \exp[-2\sum_i (u_{i+1}-u_i)m(u_{i+1})].
$$
With simultaneous confidence intervals, replace the means in the lower expression by their upper endpoints, and those in the upper expression by nonnegative lower endpoints. Control uncertainty of both joint energy and silence before dividing, with a positive lower limit on silence. The [grid study](quiet-grid.csv) compares these bounds, trapezoidal integration and a separate DOP853 solution. At $U=1,n=16$ the ideal bracket is $[.446411,.498007]$ to six decimals. A measured interval disjoint from the propagated bracket challenges (1) or the mean calibration, after sharing error across all settings. A broadband meter with low-frequency blind spots may never reach the mathematical limit $u\to\infty$.
