# 39K · Optimal bounded separation using early observations

[Reader](finish.md) · [Design](finish-protocol.md) · [Checks](finish-check.md)

## A lower bound from the data

Use the normalized units of [39J](prefix-proof.md). Consider only the two preparations with a common initial velocity $e_1$ through fraction $s=3/4$. Then one continues at that speed, the other returns at $-3e_1$. The returning reference mixer has early output $y=b=(1,1)/\sqrt2$ and late output $-3b$. Its early waveform is deterministic. Under the alternative compact specification allow any causal stochastic device without advance information. Require the steady output to close at integer coordinates, with total energy at most one **in expectation**. Require the returning output to cost at most three on average. The construction below even closes on that input. No per-launch power limit is assumed.

For the measured vector $v=\int_0^s y(t)\,dt$, any steady completion has energy
$$
e\ \ge\ K_s(v)=\frac{\|v\|^2}{s}+
             \frac{\mathrm{dist}(v,\mathbb Z^2)^2}{1-s}.
$$
This is [39J, §3](prefix-proof.md) minimized over endpoints. Integrating the squared deviation from each interval's constant average proves both terms. Nearest-integer ties give the same cost. For an observed **full early trace**, replacing the first term by its observed early energy also gives a valid, sometimes stronger, bound. For the constant reference the two coincide. Using only the signed integrals avoids needing a resolved instantaneous power trace.

With target $v_*=sb$ write $C=K_s(v_*)$. For this switch time the nearest point is $(1,1)$, and
$$
C=\tfrac34+4(\sqrt2-\tfrac34)^2=2.514718625761\ldots,\qquad
Z=\min(1,K_s(v)/C).
$$
Pathwise $0\le Z\le1$ and $Z\le e/C$ on steady trials. Causality transfers the **law of the early observation** to returning trials, without any equality assumption about the late output. Therefore
$$
\mathbb E_{\mathrm{compact,return}}Z\le 1/C=0.397658803556\ldots,
\qquad Z_{\mathrm{linear,return}}=1 .
$$
The probability of reproducing the entire target start is also bounded by $1/C$ by Markov's inequality. The expectation bound handles nearby records as well. Nothing requires a finite variance of the total energy.

## Why the bound is sharp

Before the trial, toss a coin independent of the later choice. With probability $r=1/C$, send $b$ up to $s$ and then send the constant velocity $((1,1)-sb)/(1-s)$ for the remaining quarter. Otherwise send zero throughout. Ignore the switch. This is causal even with no knowledge of which preparation will be used. Each record closes. Its expected output energy is one on either input. The expensive trials require temporary power from storage. The model allows it and does not impose a finite battery, a return to a specified battery state after each launch, or a strict prefix energy bound. Adding those conditions could shrink the admissible set.

Let $F$ be any statistic of the **early waveform alone** valued in $[0,1]$. Its deterministic reference value is $f_*$. The device above gives expectation at least $r f_*$. Consequently
$$
\mathbb E_{\rm reference}F-\sup_{\rm compact}\mathbb E F
\le(1-r)f_*\le 1-r .
$$
Our $Z$ achieves equality. Reversing the sign convention is equivalent to using $1-F$. This optimality is for a bounded single-launch mean gap with a deterministic reference. It does not assert minimum sample size, uniqueness, or robustness to every noise law. In particular an exact-match indicator also reaches the mathematical bound in the absence of noise but is discontinuous. One cannot generally reconstruct a nonconstant early waveform from two areas. A zero-integral fluctuation can raise early energy arbitrarily while leaving $Z$ unchanged.

## A failed use of the old projection

Suppose we incorrectly reused the earlier per-launch projection limit of 0.53033 on average. For $P=b\cdot v$, take $\lambda=s/\sqrt2$ and any integer endpoint $n$. Completing the square in the [two-interval cost](prefix-proof.md) gives
$$
 P-\lambda e\le s b\cdot n-\lambda\|n\|^2+
 \frac{s(1-s)}{4\lambda}
 \le \frac{s(1-s)}{4\lambda}.
$$
The last step uses $n_i-n_i^2\le0$. Thus the mean bound at $s=3/4$ becomes $\lambda+s(1-s)/(4\lambda)=(1+s)/(2\sqrt2)=0.61871843\ldots$. Clipping the projection to $[0,1]$ preserves this inequality since its energy-dependent upper bound is nonnegative.

Equality is possible. Choose $n=0$ with probability $1/6$ and $n=e_1$ otherwise. Set $v=sn+(1-s)(1,1)/2$ and use constant velocities on the two intervals. Energy is $\|n\|^2+1/6$ and its average is one. Both projected values are in $[0,1]$. The earlier bound genuinely fails without a per-record cap. The nearest-endpoint statistic separates the deterministic reference much better by keeping the information in both coordinates.
