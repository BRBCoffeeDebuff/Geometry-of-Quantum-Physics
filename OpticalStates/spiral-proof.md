# 37Z · A real pair of causal convolutions

[Explanation](spiral.md) · [Prior work and assumptions](spiral-protocol.md) · [Numerics](spiral-check.md)

## 1. A homogeneous memory

Use the [33G](../ActionScale/boundary-proof.md) action convention on real $v=f'$ with compact smooth primitive, then extend by isometry. Write two **real** output coordinates as a complex number. For a reference age $\tau>0$ and real dimensionless $\eta$, set
$$
z_\eta[f] (t)=\int_0^\infty k_\eta(u)v(t-u)\,du,\qquad
k_\eta(u)=\frac{\exp(i\eta\log(u/\tau))}{\sqrt{\pi u}}. \tag{1}
$$
Extend $k$ by zero to negative ages. The input has units square root of power, the output square root of energy. Multiplying $\tau$ by $a>0$ only rotates the whole output by $-\eta\log a$. This is a choice of reference for the **memory channels**.

For a stretch $f_a(t)=f(t/a)$ the field amplitude becomes $v(t/a)/a$, and
$$
z_\eta[f_a] (at)=a^{-1/2}e^{i\eta\log a}z_\eta[f] (t).
$$

Conversely, take a locally integrable causal convolution on the field. If it obeys this law for all $a>0$, testing with derivatives of compact primitives implies $k(au)-a^{-1/2+i\eta}k(u)$ is constant as a distribution in $u$. Only zero is compatible with its vanishing at negative ages. Multiplying by $u^{1/2-i\eta}$ on positive ages leaves a dilation-invariant function, constant almost everywhere by translation invariance in log age. Thus (1) is forced up to a complex constant, whose modulus is fixed below. The assumed continuous planar rotation per dilation is itself a physical restriction. A continuous rotation representation of the positive dilation group always has angle $\eta\log a$ by lifting its one-parameter subgroup. If the law is imposed only for doublings it permits an extra arbitrary log-periodic multiplier. That symmetry alone would not guarantee isometry.

## 2. Recovering the two forms

Put $p=1/2+i\eta$ and use $\widehat v(\omega)=\int e^{-i\omega t}v(t)dt$. Exponential damping of (1) gives the known multiplier
$$
h_\epsilon(\omega)=\frac{\Gamma(p)\tau^{-i\eta}}{\sqrt\pi}(\epsilon+i\omega)^{-p}.
$$
The branch is real in its logarithm on positive real arguments. Use $|\Gamma(1/2+i\eta)|^2=\pi/\cosh(\pi\eta)$ from reflection. In the limit,
$$
|h(\omega)|^2=\frac{1+c\,\mathrm{sgn}\,\omega}{|\omega|},
\qquad c=\tanh(\pi\eta).
$$
The sign follows from $\arg(i\omega)=(\pi/2)\mathrm{sgn}\,\omega$. The squared damped multipliers are bounded by $2/|\omega|$. Dominated convergence in the action norm gives the full output in $L^2$ and agrees with the causal integral on compact pulses.

For real inputs with actions $\mathcal A$, real polarization $B$, and $\sigma(f,g)=\int f g'$, Parseval gives
$$
\boxed{\int\overline{z_\eta[f] (t)}\,z_\eta[g] (t)\,dt
=B(f,g)-i c\,\sigma(f,g).} \tag{2}
$$
Indeed the even term is $B$, and multiplying by the odd sign replaces $|\omega|$ by $\omega$, the multiplier for $-i\partial_t$. In particular $\|z_\eta[f]\|_2^2=\mathcal A(f)$. For $\eta=0$ this is the scalar causal [33H](../ActionScale/credit-proof.md) reading. Reversing the winding conjugates the output. Multiplying the second arrow by $-i$ is the real planar rotation with the sign giving $c$ in [37W Eq. 1](deadline-proof.md).

For $c\ne0$ a bounded gate $\chi$ gives a signed meter $-c^{-1}\operatorname{Im}\int\chi\bar z_f z_g$. It sums correctly over gate partitions, and its absolute value is bounded by $\|\chi\|_\infty\|f\|_A\|g\|_A/|c|$. The signed gain exceeds one. This is consistent with 37W. A single real coordinate has no nonzero instantaneous skew form on itself. Two are enough in this model. The complex power is nonrational, so this result does not contradict [37Y](poles-proof.md). The output count alone does not measure physical complexity.

## 3. Time cost

For $v=1$ on $(0,1)$, $-1$ on $(1,2)$ and zero elsewhere, the primitive is the unit tent. Through its first lobe
$$
z_\eta(t)=\frac{\tau^{-i\eta}t^{1/2+i\eta}}{\sqrt\pi(1/2+i\eta)},\qquad
S_1=\int_0^1|z_\eta|^2dt=\frac{2}{\pi(1+4\eta^2)}.
$$
The full action is $4\log2/\pi$. At fixed oriented fraction $|c|<1$ the first fraction is therefore
$$
F(c)=\frac1{2\log2}\,\frac1{1+(2\operatorname{atanh}c/\pi)^2}. \tag{3}
$$
As $|c|\uparrow1$ this vanishes like $\pi^2/[2\log2\,\log^2(2/(1-|c|))]$. At equal score it can be much larger than the first-lobe fraction of the [37W cascade](deadline-proof.md), which is asymptotically proportional to $1-c$. Both tend to zero. For any other fixed finite-action input and deadline, 37W gives the same zero **limit**, without the tent rate. No optimality among other filters is assumed.

A hard maximum age makes the kernel integrable, with bounded gain near frequency zero, hence it cannot give the $1/|\omega|$ squared multiplier. Removing a positive interval of youngest ages instead makes the remaining oscillatory transform $O(1/|\omega|)$ at high frequency by integration by parts, again losing uniform exactness. For each fixed compact zero-area drive these approximations converge as the cutoffs recede. The young contribution has $L^1$ kernel norm at most $2\sqrt{\epsilon/\pi}$. If the drive lasts $D$ and the oldest retained age is $M>D$, the discarded response is $O(M^{-1/2})$ on a transition interval of length $D$. Beyond that, subtract a common kernel value using $\int v=0$ and use $|k_\eta'(u)|=O_\eta(u^{-3/2})$. The squared tail is integrable and goes to zero. Neither bound promises small error uniformly over arbitrary durations.
