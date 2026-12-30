# The energy price of naming a distributed total

[Reader guide](sumwave.md) · [Screen](sumwave-protocol.md) · [Reproduction](sumwave-check.md)

Use the [47X delayed interferometer](earlylate-proof.md) with $M$ possible incident bins. In each bin apply a real displacement by an independently allowed value $q_j\in\Gamma$, where $\Gamma$ contains zero and is closed under addition with arbitrary finite repetitions. Suppose some positive value occurs and the label to be reported is $Q_{\rm tot}=\sum_j q_j$. The incident seed is independent of the labels. All incident bins including any padding count in the mean excitation $n_M$ before the displacements. A partner and arbitrary joint measurement are allowed, with one output port lost as before. Take the worst error over **all** allowed configurations. This is a statement about identifying classical input numbers and assumes a common gain.

## Result

Vanishing error is possible with finite excitation for each $M$ exactly when $\Gamma-\Gamma=h\mathbb Z$ for some $h>0$. In that case every reliable sequence satisfies

$$
\liminf_{M\to\infty}n_M/M\ \ge\ \pi^2/(12h^2).
$$

A single prepared temporal mode and a coherent readout attain equality as a limit. The number $h$ is a coherent **amplitude** step. The physical position step for displacement by $h$ would be $\sqrt2 h$.

## Necessity

If $\Gamma-\Gamma$ is not discrete, apply the [47S block obstruction](alltotals-proof.md) to the first bin alone. Arbitrarily long blocks of arbitrarily close inputs defeat every fixed finite-excitation meter, even with an unrestricted readout. Uniform success has infimum zero for each $M$. Otherwise elementary subgroup arithmetic gives the asserted $h$, including when some multiples are missing from $\Gamma$.

Fix a block of $k$ input bins. Its normalized constant direction is $v$. For every positive integer $m$, choose two allowed values differing by $mh$ and put either one in the same bin of the block. The residual decomposition of [47Z §1](onepacket-proof.md) applies with $2a=mh$. A difference $mh\,v/\sqrt k$ in the incident mode and a bounded coherent shift of cost at most $4m^2h^2(k+1)$ on the unused port give exactly the output difference. If total naming error is at most $\epsilon_M$, a binary choice between these labels also has error at most $\epsilon_M$. The input characteristic therefore satisfies

$$
|\chi_{\rm in}(mh\,v/\sqrt k)|^2\le 4\epsilon_M\exp[4m^2h^2(k+1)].
$$

For each fixed $k,m$ it tends to zero uniformly over blocks. These are the Fourier coefficients of the momentum angle $\theta=\sqrt{2/k}\,hP_v$ modulo $2\pi$. The folded law tends weakly to uniform, also uniformly over blocks by trigonometric polynomial approximation. The squared distance to zero on the circle is continuous and has uniform mean $\pi^2/3$. Since wrapping cannot increase this squared distance,

$$
\langle P_v^2\rangle\ge\frac{k}{2h^2}(\pi^2/3-o(1)).
$$

Each orthogonal block mode costs at least $(\langle P_v^2\rangle-1)/2$. Sum over disjoint blocks, take $M\to\infty$ first at fixed $k$ and then $k\to\infty$. This proves the bound and also explains the change from resolving just two labels. A single harmonic can cancel on two opposite points. Here **all** nonconstant harmonics must cancel.

## Construction

Use the [47Z plateau](onepacket-proof.md) with $r_0$ ramp steps per side, $r_0\to\infty$ and $r_0=o(M)$. The squared output weight norm is $S=M+2r_0/3+1/(3r_0)$ and effective transmission $t=1-1/(2r_0S)$. Prepare a single incident mode in direction $C^*w/\|C^*w\|$. On the collected mode the channel is attenuation of this ready state followed by displacement by $Q_{\rm tot}/\sqrt S$. This is exact for arbitrary placement, since $\langle w,C{\bf e}_j\rangle=1$ simultaneously at every candidate time.

Choose the ready state $u$ to have orthogonal position translations by every integer multiple of $d=\sqrt{2/S}\,h$. Use the [47T complementary cosine construction](foldedruler-proof.md) on a momentum interval of length $L=2\pi/d$. It has amplitude $L^{-1/2}$ inside $|p|\le L/2-\delta$, decays as $\cos[\pi(|p|-L/2+\delta)/(4\delta)]$ times the same height until $L/2+\delta$, then vanishes. Choose $\delta=L^{-1/3}$ for large $M$. Direct integration gives

$$
\langle P^2\rangle=L^2/12+(1-8/\pi^2)\delta^2,\qquad
\langle Q^2\rangle=\pi^2/(8L\delta).
$$

The sum of squared amplitudes folded onto one period is exactly $1/L$. The mean incident excitation $n_M=(\langle P^2+Q^2\rangle-1)/2$ has ratio to $M$ tending to $\pi^2/(12h^2)$.

Project the collected mode onto the family of ideal translated rays. The correct probability is at least the overlap of the attenuated blank with the incident blank by displacement covariance. In the pure-loss channel, the term with zero leaked excitations alone contributes

$$
|\langle u|t^{\hat n/2}|u\rangle|^2\ge t^{n_M}
$$

by Jensen's inequality. This tends to one uniformly since $n_M(1-t)=O(1/r_0)$. The displacement can be arbitrarily large because its attenuation has already been included in the **exact** output gain. A readout of unbounded range and exact calibration is assumed.

## What is still missing

For labels $q_j=c I_j$ from a prescribed action interaction, changing $I_j\mapsto \gamma I_j$ and $c\mapsto c/\gamma$ leaves all predictions unchanged. A displacement takes work, including a term $Q_{\rm tot}^2/S$ in the collected mean excitation for the centered seed. No conservation law here makes that work come from the input deposits. Moreover, a readout that gives only a sum may still release information about the arrival pattern into other modes. The argument does not yet construct a quantum measurement that preserves superpositions of equal totals.
