# 60L · Three directions check the whole ladder

[Index](README.md) · [Prior work and test design](prism-protocol.md) · [Program](prism.py) · [Data](prism-data.csv) · [Cutoffs and controls](prism-tests.csv) · [Replay](README.md#replay)

Look at one output of a lossless splitter. It compares two input waves along a direction on the familiar two-mode sphere. To test whether the meters assign a common value to each additional excitation, we want three perpendicular directions. A balanced splitter with a phase scan only visits the equator.

**Use one splitter transmitting 21.13% of the power and choose an input phase of 0, 120 or 240 degrees with equal probabilities after the prediction.** The three directions are perpendicular. No distribution of passive two-mode settings gives a stronger worst-case guarantee in the model below. Interchanging outputs also works.

![The best splitters have unequal transmission, and the strongest choice samples all axes equally](prism.png)

## What is given, and what the result says

Assume ordinary linear optics on two modes of the same frequency. The state averaged over the initial preparations is a product of two identical geometric number laws $w_n=(1-z)z^n$, $0<z<1$, diagonal in the joint number basis. This is a specified state, with no assumption about the mechanical price of one excitation. Each local final meter is stationary under its own clock, hence diagonal on its simple number ladder. Its response at $n$ can be an arbitrary probability distribution with finite thermally averaged second moment. Use independent local effects, and the same timing and independence conditions as [60J](forecast.md).

Use $D_{\rm cal}$ from that note but average over $w$ and fit separate offsets and a common increment per occupation. The best settings guarantee

$$
D_{\rm cal}\le3\,\mathbb E[(Y-x)^2].
$$

This is weighted calibration of the **individual** reading laws. A constant meter passes. The positive common increment, if any, still needs a physical calibration. The coefficient is three instead of the [finite uniform value](scramble.md) of 1.5 because the state and the allowed contacts have changed.

## Geometry of the contact

Represent each setting $U$ by the rank-one projector of its first output row on the two input amplitudes. Write it as $(I+\mathbf n_U\cdot\boldsymbol\sigma)/2$, with the Pauli matrices and a unit vector. Let $M=\mathbb E\,\mathbf n_U\mathbf n_U^\mathsf{T}$. Then the **sharp** 60J gap for stationary additive readings is

$$
\gamma=\frac{1-\mathrm{Tr}(M^2)}2.
$$

The matrix is positive with trace one. Its squared trace norm here means the sum of the squares of its three eigenvalues, minimized at $M=I/3$. Thus $\gamma\le1/3$, attained by three orthogonal axes. At least three settings are necessary. The directions for a fixed power transmission $a$ and variable relative input phase lie on the latitude $n_z=2a-1$. Three evenly spaced phases give diagonal entries $s/2,s/2,1-s$, $s=4a(1-a)$. Hence $\gamma=s-3s^2/4$. Balance gives $1/4$ and the optima are $a=(1\pm1/\sqrt3)/2$. This sphere describes mode superpositions, with no extra spacetime coordinates.

## Why this controls all occupations

Use the thermal product state $\rho$ in place of normalized trace in [the error identity](forecast.md#derivation). It is invariant under every passive setting because on total $N$ it equals $(1-z)^2 z^N I$. Use $\|A\|_\rho^2=\mathrm{Tr}(\rho A^\dagger A)$. All number sectors are finite. The proof by conditional expansion still applies, summing positive second moments. It remains to evaluate the largest retained squared norm on the complement of the common slope and offsets.

**One optical correlation.** Orthogonalize $1,n,n^2,\ldots$ in $w$, giving normalized polynomials $p_m$. They are complete. If $h$ is orthogonal to all powers, $\sum w_n h(n)u^n$ is analytic for $|u|<z^{-1/2}$ by Cauchy–Schwarz, with every derivative zero at 1. Hence $h=0$.

For two optical directions of squared overlap $p$, the correlation of their degree $m,k$ readings in $\rho$ is $\delta_{mk}p^m$. To prove this, resolve the second mode into $\sqrt p$ times the first mode and a phase times $\sqrt{1-p}$ times an independent thermal mode. In the expectation against a number-diagonal reading of the first mode, expand the falling factorial of the second number as $(b^\dagger)^m b^m$. Only matched creation and annihilation counts survive. This gives a polynomial of degree at most $m$ in the first number with leading coefficient $p^m$. Orthogonality removes higher degrees. Exchanging the roles removes lower degrees as well. Equal degrees give the asserted coefficient. This is a direct use of conventional bosonic algebra.

**Two independent settings.** The squared norm of the averaged conjugate is the mean inner product for independent choices $U,V$. Their four squared overlaps are $p,1-p,1-p,p$, where $p=(1+\mathbf n_U\cdot\mathbf n_V)/2$. At degree $m\ge1$ the symmetric and antisymmetric additive readings therefore retain squared fractions

$$
\mathbb E[p^m\pm(1-p)^m].
$$

Exclude the common linear direction. For every $m\ge2$ both fractions are bounded by the symmetric quadratic one. The remaining linear difference also satisfies $|2p-1|\le p^2+(1-p)^2$. The worst retained fraction is consequently $\mathbb E[p^2+(1-p)^2]=(1+\mathrm{Tr}(M^2))/2$, proving the result for arbitrary square-integrable readings by density. The common quadratic error is attainable with sharp meters. Prepare eigenvectors of the averaged reading in each total sector with the thermal weight per vector, and forecast their eigenvalues as in 60J.

## Checks, counterexamples and measurement

[Direct calculations](prism-tests.csv) exponentiate the two-mode rotation in each number sector. At three optimal phase choices the computed quadratic gap rises from 0.327415 through total 8 to 0.333331 through 16. The discarded contribution is bounded by the missing second moment of the unit-normalized polynomial score. The [scan](prism-data.csv) through 44 and held-out asymmetric choices through 64 agree with the angular calculation within $9\,10^{-15}$, including linear differences and cubic tests. Separately, one phase gives zero gap, two opposite phases on the optimal latitude give $2/9$, and three and seven give $1/3$. Swapping inputs with different geometric parameters changes even the one-excitation block. The invariant-weight proof no longer applies.

For a bounded test use fixed output scores with total and forecast in $[0,1]$. The conclusion then concerns **those scores**. Calibrate the angular second moment from independent single-mode interference scans and require $\gamma\ge0.32$. On 100,000 independent trials, an observed loss below 0.002, plus an allowed systematic shift of 0.001 and the one-sided 99% allowance $\sqrt{\log(100)/200000}$, rejects $D_{\rm cal}\ge0.025$. Score missing trials at worst loss. Extending this to truly unbounded joule readings requires tail control. Loss, hidden modes and correlated readout can invalidate the premise. Direct number propagation gives the same result within ordinary quantum mechanics. The geometric saving is that a three-by-three matrix handles all degrees of nonlinearity.
