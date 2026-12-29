# 39J · Sharp deadline for an initially unknown ending

[Reader](prefix.md) · [Fixed comparison](prefix-protocol.md) · [Checks](prefix-check.md)

## Scope and units

Use [39I](turns-proof.md) units. One period is $[0,1]$, input or output a vector $x$ or $y$ of two real square-integrable velocities. A unit of integral is $L$ and of energy $L^2/\tau$. Closure means $\int_0^1 y\in\mathbb Z^2$. The domain consists of

* all $x$ with $\int x=0$ and $\int\|x\|^2\le A$,
* one extra preparation $x=e_1=(1,0)$ throughout, with energy one.

The requirement on the first set is $y=Bx$, with $B$ the sum-and-difference mixer of 39I. Write $b=Be_1=(1,1)/\sqrt2$. On the steady input require only closure and energy at most one per record. Do not require a particular final winding or impose linearity. This is a restricted domain. Stronger requirements may obstruct even the constructions below.

Allow a delay $d\in[0,1]$ in periods. Output time $s$ is emitted at physical time $s+d$. A device can see input only through $\min(1,s+d)$ at that time. In particular equal input histories through $t$ give equal output histories through $(t-d)_+$, almost everywhere. For stochastic devices equal **laws** of those output histories suffice. Assume a fresh initial state with no label of the future choice. Information delay alone is counted. A power cap, energy storage dynamics, finite bandwidth, meter noise and circuit realizability would impose additional constraints.

## 1. Latest possible common start

If the input agrees with $e_1$ through $t<1$, returning the integral to zero costs at least
$$
t+\frac{t^2}{1-t}=\frac{t}{1-t}
$$
by Cauchy–Schwarz on the suffix. Equality holds with the constant return speed $-te_1/(1-t)$. Hence the latest possible common start lasts $t_A=A/(1+A)$. This construction uses a step in **speed**, with a continuous primitive of finite energy. Smooth signals with slack approximate these starts by rounding the corner after the shared prefix and adjusting the remaining area. The exact equality cases refer to the stated square-integrable domain.

## 2. The output deadline

The steady output must therefore equal $b$ up to $s=(t_A-d)_+$. Given that start, a destination $n\in\mathbb Z^2$ costs at least
$$
E(n,s)=s+\frac{\|n-sb\|^2}{1-s}.
$$
Constant continuation reaches equality. The nearest permissible endpoint to $sb$ is zero up to $s=1/\sqrt2$, then $(1,1)$, with additional nearest endpoints at equality. Thus
$$
E_{\min}(s)=s+\frac{\min\{s^2,(\sqrt2-s)^2\}}{1-s}.
$$
It is at most one precisely when $s\le1/2$. Indeed the first candidate distance is within $1-s$ exactly in that interval, and the second always exceeds $1-s$. At $s=3/4$ the minimum is $2.514718626$ energy units. Unlike [39I](turns-proof.md), this conclusion imposes no balanced mean winding on the complete steady response.

**Sharp theorem.** On the stated domain the least delay for exact performance is
$$
d_{\min}=\max\left(0,\frac{A}{1+A}-\frac12\right).
$$
Necessity follows from the two cost calculations. For sufficiency prescribe $Bx$ for every returning input. For the steady input prescribe $b$ on the first half and $-b$ on the second. Its energy is one and it closes at zero. Two returning inputs satisfy the information condition automatically. A returning and a steady input can agree through at most $t_A$, when the necessary shared output extends no later than halfway. Equivalently, emit the delayed ordinary waveform until halfway. At any later output time, if the observed input still equals $e_1$ throughout, only the steady case remains possible. Otherwise play back $Bx$. This even respects the corresponding prefix energy budgets with ideal storage, since the output speed norm equals that of the delayed input. The test of exact equality and the switch are idealizations. A zero turn on the output does **not** carry the proposed indivisible deposit.

For $A=1$ the threshold is zero, and for $A=3$ it is one quarter. For arbitrary finite-energy returning pulses with no fixed cap, the limiting half period works by the same construction. If instead the steady output must retain a **nonzero** winding at energy one, Cauchy–Schwarz forces one constant signed coordinate vector. It cannot share any positive duration with $b$. The sharp delay is then $t_A$, attained by leaving the steady input unchanged on delayed playback and delaying ordinary playback by the same amount. With no input cap that requires a full recording.

## 3. A statistic under imperfect early matching

Fix output fraction $s\in(0,1)$ and write $v=\int_0^s y$ and $P_s=b\cdot v$. For an energy cap $C$ on steady outputs, completion to $n$ is possible exactly when
$$
\frac{\|v\|^2}{s}+\frac{\|n-v\|^2}{1-s}
=\|n\|^2+\frac{\|v-sn\|^2}{s(1-s)}\le C.
$$
Both intervals can have constant velocities. Thus $v$ lies in a union of disks centered at $sn$. Maximizing a projection on each disk gives the sharp envelope
$$
P_s\le H_C(s)=\max_{\|n\|^2\le C,\ n\in\mathbb Z^2}
\left[s b\cdot n+\sqrt{s(1-s)(C-\|n\|^2)}\right].
$$
At $C=1$ this becomes $\max(\sqrt{s(1-s)},s/\sqrt2)$. It is strictly below $s$ once $s>1/2$. At three quarters the maximizer is a constant single-axis output, and $H_1=0.530330086$. This bound tests even a device that only promises the right early **projection** on average. The stronger energy requirement in §2 assumes the entire early waveform is reproduced. The distinction matters.

No delay and a switch made at $s$ imply the same early law under the returning preparation. The bound holds there by equality in law. There is no inference from selected final outcomes. In particular late choice is an ordinary causal control here. No assumption of backward physical propagation has been used.
