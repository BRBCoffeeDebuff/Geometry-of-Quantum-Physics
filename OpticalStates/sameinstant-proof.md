# Pointwise cost, attainable deposits and temporal exchange

[Reader](sameinstant.md) · [Checks](sameinstant-check.md) · [Literature and protocol](sameinstant-protocol.md)

## Continuous action

Let $U$ have rows $a_i^\dagger/\sqrt2$ where $a_i a_i^\dagger=(I+n_i\cdot\sigma)/2$ and the four unit tetrahedral vectors satisfy $\sum n_i=0$, $\sum n_i n_i^t=4I/3$. The Pauli matrices are $\sigma$. Thus $U^\dagger U=I$. Apply this same isometry at every time to $v(t)\in\mathbb C^2$. Let $I_i=|(Uv)_i|^2$, $W=\|v\|^2$ and $Q_i=\int I_i$. Action is measured in a chosen unit. The cost $J=\int\sum I_i^2$ has units of action squared divided by time. Assume finite cost and a gate containing the entire signal.

For any positive coherency matrix $M$ of trace $L>0$ write $M=L(I+m\cdot\sigma)/2$, $|m|\le1$. Then
$$
 Q_i=(UMU^\dagger)_{ii}=\frac L4(1+n_i\cdot m),\qquad
 \sum Q_i^2=\frac{L^2+\operatorname{tr}(M^2)}6.
$$
The first formula defines the readings for this matrix. Squaring and summing proves the second, the two-dimensional case of [Rastegin's identity](sameinstant-protocol.md). Apply it to $vv^\dagger$ at each instant to get $J=\int W^2/3$. At fixed $L=\int W=2$ and gate length $D$, Cauchy gives the minimum $4/(3D)$ for every constant-power history. Disjoint half-gate pulses of equal action attain it. If two independent contributions are added as intensities, apply the identity to their summed matrix, which need not be pure. With separately labeled fields a cross term alone can vanish for disjoint inputs.

For the complete gate use $M=\int vv^\dagger$ or a positive sum of such integrals. At $L=2$ the closest binary vector $b=e_i+e_j$ obeys
$$
 \|Q-b\|_2^2=1+|m|^2/3-(n_i+n_j)\cdot m
 \ge (1-|m|/\sqrt3)^2\ge (1-1/\sqrt3)^2.
$$
This holds for every pair. A pure input along $n_i+n_j$ attains it with equal highs and equal lows. The low pair must collect at least $1-1/\sqrt3$ in total. If $M=I$ all readings are $1/2$. No selection rule over allowed inputs can improve the bound, including nonlinear, history-dependent rules. Output feedback, an uncalibrated mode, or quantizing the meter changes the problem. A physical interaction during propagation need not preserve $U$.

## Count comparators

Ideal independent coherent counters with means $Q_i$ give exactly two counts in different ports with probability $e^{-L}(L^2-\sum Q_i^2)/2$. Since $\sum Q_i^2\ge L^2/4$ and $L^2 e^{-L}$ peaks at two, this is at most $3e^{-2}/2$ even for random classical coherent preparations. The bound is for the unconditional record. Two threshold clicks can include more photons.

For one normalized packet $f,g$ per input use the symmetric or antisymmetric normalized first-quantized wave
$$
 \Psi_{ij}(t,u)=
 [U_{i1}U_{j2} f(t)g(u)\ \pm U_{i2}U_{j1}g(t)f(u)]/\sqrt2 .
$$
The input port labels make the original orbitals orthogonal regardless of the time functions. Summing $|\Psi|^2$ over ordered indices and integrating over both times gives one by isometry. The minus example is an antisymmetric state of port and time together. For ordinary photons it requires an additional antisymmetric internal state ignored by the counters. The exchange sign is imposed.

Since $\sum_i |U_{i1}U_{i2}|^2=\sum_i(1-n_{iz}^2)/16=1/6$, the complete same-port probability and integrated equal-time ordered density are
$$
 S_\pm=\sum_i\iint|\Psi_{ii}|^2=\frac{1\pm|\langle f,g\rangle|^2}6,\qquad
 H_\pm=2\sum_i\int|\Psi_{ii}(t,t)|^2dt
 =\begin{cases}(2/3)\int |fg|^2 & + \\ 0 & -.\end{cases}
$$
The latter uses the specified product representatives with $fg$ square integrable. It is a density in delay with units of inverse time. It is not a probability on the diagonal. A finite coincidence window integrates a strip. At identical profiles $S_-=0$ and the six squared minors give $1/6$ each. Disjoint supports give $H_+=H_-=0$ yet $S_+=S_-=1/6$. For unit flat pulses on a unit gate with a phase step $\phi$ halfway in the second, $|\langle f,g\rangle|^2=\cos^2(\phi/2)$. This is ordinary interference with the two products of [Legero et al.](sameinstant-protocol.md).
