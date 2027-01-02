# 83J · A two-photon probe bounds single-photon certainty

[Index](README.md) · [Prior work and test design](secondprobe-protocol.md) · [Program](secondprobe.py) · [Data](secondprobe-data.csv) · [Laws](secondprobe-laws.csv) · [Controls](secondprobe-control.csv) · [Robustness](secondprobe-robust.csv) · [Counters](secondprobe-trials.csv) · [Replay](README.md#replay)

**To test a claim about one photon, send in two.** In [the previous test](turnnoise.md) a particular turn of a two-channel signal required a device to reverse the phase of one mode. It had to emit at least one photon **on average** with its input blocked. Suppose the device achieves that minimum and correctly reverses the mean field for every input. Will it give one photon on nearly every empty launch?

It can get arbitrarily close. But there is a price we can look for on a different input. If it gives exactly one on 98% of empty launches, it must emit **at least 99 on average** when fed two photons. The bound is sharp. The usual Gaussian device gives just three on average in that second test.

![An exact tradeoff between errors on vacuum and the response to two photons, and the distinct count laws of two equally mean-calibrated devices.](secondprobe.png)

For the device reaching 98%, about 1 in 5,050 empty launches gives **101 photons at once**. Most of the remaining exceptions give zero. Both this device and the usual one average one photon on vacuum. They even agree on the average of two photons out for one photon in. The two-photon input exposes their very different operation. These are mathematical channels. A laboratory would need a pump, state preparation and a calibrated detector that can handle large pulses.

## What the inequality needs

Use a single calibrated oscillator, output annihilator $b$, input annihilator $a$, number states $|n\rangle$, a deterministic channel with isometry $V$, and $\psi_n=V|n\rangle$ including everything discarded. Write
$$
 H_n=\|b\psi_n\|^2,\quad H=H_2,\qquad
 p_j=\Pr(\text{output } j\mid\text{input }0).
$$
These are dimensionless numbers for one mode, with each physical quantum carrying energy $\hbar\omega$ for a monochromatic oscillator. Require finite means on the inputs used. On an optical packet $H_n$ counts quanta of that packet. Total energy in other packets or in the controller is separate.

The universal estimate needs only $H_0=1$ and the two conjugate transitions
$$
 \langle\psi_1,b\psi_0\rangle=1,\qquad
 \langle\psi_2,b\psi_1\rangle=\sqrt2 .
$$
They can be extracted by four-phase interference between successive input levels. They follow in particular from $V^\dagger b V=a^\dagger$ as a form on finite number vectors. For the coherent-mean formulation see [36J](../OpticalStates/minimum-proof.md) on local boundedness and differentiation.

**Proof.** Saturating the first transition gives $b\psi_0=\psi_1$. The chance that $\psi_1$ has zero output photons is exactly $p_1$ since lowering a single photon has amplitude one. The vector $b^\dagger\psi_2$ has no vacuum part and squared norm $H+1$. Cauchy–Schwarz therefore gives
$$
 \boxed{\quad 2=|\langle b^\dagger\psi_2,\psi_1\rangle|^2
       \le (1+H)(1-p_1).\quad} \tag{1}
$$
This also shows why fixing $H_1$ cannot replace the extra probe. A very small probability of a very large output can carry the whole mean $H_1$. The overlap still has to come from the small nonempty component.

If the errors in both complex entries and $|H_0-1|$ are at most $\epsilon$, then $\|b\psi_0-\psi_1\|^2\le3\epsilon$. The norm of the nonempty part of $\psi_1$ is at most $\sqrt{H_0-p_1}+\sqrt{3\epsilon}$. Hence the [error table](secondprobe-robust.csv) uses
$$
 p_1\le\min\left\{1,1+\epsilon-
 \left[\frac{\sqrt2-\epsilon}{\sqrt{1+H}}-\sqrt{3\epsilon}\right]_+^2\right\}.
$$
For $H\le6$ and $\epsilon=10^{-4}$ the limit rises from 0.71429 to 0.73265 after rounding up. For an experimental exclusion one needs a **valid upper bound** on $H$, including tails beyond counter range. A finite sample alone cannot supply this for an unbounded number.

## The exact extremum

Require the conjugate mean for every state of finite mean number. Then $H_n\ge n+1$ from the next transition. For **every real $H\ge3$**, there is a channel with $H_2=H$ and
$$
 p_1=1-\frac2{1+H},\qquad
 \langle N_{\rm out}\rangle\le\max(4,H/3)(\langle N_{\rm in}\rangle+1)
 \tag{2}
$$
on all such states, including superpositions. In particular for a fixed uniform multiplier $C\ge4$ in that last number bound the exact maximum is $1-2/(1+3C)$. Without a common bound the supremum is 1, unattainable with finite $H_2$. No assumption of an independent noise source or Gaussianity is made. One can tensor this construction with the passive part of the clean turn of 83I.

### First three columns

Choose probabilities $r_j$ of mean $H$. For $H\ge6$ use the two nearest bracketing integers with linear interpolation. For $3\le H<6$ use $r_{17}=H/17$, $r_0=1-H/17$. Set
$$
 p_{j+2}=\frac{2(j+1)r_j}{(1+H)^2(j+2)},\qquad
 p_1=1-\frac2{1+H},\qquad p_0=1-\sum_{k\ge1}p_k .
$$
These are nonnegative as $\sum_{k\ge2} k p_k=2/(1+H)$. With mutually orthogonal environment flags $e_k$, take
$$
 \psi_0=\sum_k\sqrt{p_k}|k,e_k\rangle,\qquad
 \psi_1=b\psi_0,\qquad
 \psi_2=\sum_j\sqrt{r_j}|j,e_{j+2}\rangle.
$$
All have norm one. The nonempty part of $\psi_1$ equals $\sqrt2\,b^\dagger\psi_2/(1+H)$, proving both transitions and equality in (1). Directly $H_1=2[1+\operatorname{Var}(r)/(H+1)^2]$. For integer $H\ge6$ this is exactly 2. For $H=99$ the three vacuum probabilities at $0,1,101$ are $2/101,\,0.98,\,1/5050$.

### Continue without changing the low levels

Write $f_n$ for new mutually orthogonal flags, all distinct from $e_k$. Use
$$
 \psi_3=\frac{\sqrt3}{H}b\psi_2+\sqrt{1-3/H}\,|16,f_3\rangle .
$$
This gives the required transition $\sqrt3$. If $H\ge6$, its fresh flag has squared amplitude at least $1/2$. If $3\le H<6$, the whole column is at output number 16 by the choice of $r$. In this second case set
$$
 \psi_4=b\psi_3/8+\sqrt{3/4}\,|20,f_4\rangle .
$$
It has norm one, transition 2 and enough fresh weight. Starting at $n=3$ in the first case or $n=4$ in the second, let $c_n$ be the amplitude of $|4(n+1),f_n\rangle$ and put
$$
 d_n=1/(2c_n),\qquad
 \psi_{n+1}=d_n|4(n+1)-1,f_n\rangle+
 \sqrt{1-d_n^2}\,|4(n+2),f_{n+1}\rangle .
$$
The next fresh weight stays at least $1/2$. The only overlap with $b\psi_n$ gives $d_nc_n\sqrt{4(n+1)}=\sqrt{n+1}$. For every fixed environment flag the sum of output photon number and column index is constant. Thus columns are orthogonal, all forbidden entries vanish and the compressed number operator is diagonal. This proves the exact mean on the finite span.

For $H\ge6$, $H_1\le 2[1+1/(4(H+1)^2)]$ and $H_3=19-51/H+3\operatorname{Var}(r)/H^2$. On $[6,12]$ this is less than 16, and thereafter it is at most $4H/3$ by the same variance bound and comparison of derivatives of the upper envelope. In the second construction $H_1\le7.25$ using $\operatorname{Var}(r)=H(17-H)$ and $H_3=16$. Every later occupied number is at most $4(n+1)$ in column $n$. This proves (2) by diagonality and extends the mean relation by truncation and Cauchy–Schwarz to finite-mean states. The environment can store the flags and the controller must supply energy. The construction is an existence proof for a channel, without a proposed microscopic implementation.

## A simpler premise that does force a law

At the other extreme $C=1$ gives $H_n=n+1$ for every $n$. Equality of each transition then gives $b\psi_n=\sqrt{n+1}\,\psi_{n+1}$. Consequently the vacuum count has factorial moments $\|b^k\psi_0\|^2=k!$. Expanding $(1+t)^N$ for $0<t<1$ and using monotone convergence gives mean $1/(1-t)$. The probability generating function is therefore $1/(2-z)$ by uniqueness on the analytic disk, giving $p_j=2^{-j-1}$. The Gaussian conjugator attains this. Requiring the least mean on **every** number input is a substantial additional law. The minimum on vacuum alone gives far less. We have not found the optimal single-count probability under a global cap $1<C<4$ here.

## Independent checks and failed alternatives

The [simulation](secondprobe.py) builds columns, a joint basis, and an independent lowering matrix on the populated output states. It extracts the compressed matrices including the entries expected to vanish. For truncations up to 64 input levels the orthogonality, forbidden transitions and gain residuals of the completed construction are below $10^{-9}$. A separate truncated coherent input $1+i/2$ converges to mean $1-i/2$. The held-back $H=7.3$ gives $p_1=0.759036$ and $H_1=2.00610$. Extra low cases test the separate construction including the endpoint 3. These are deterministic checks. They do not justify an infinite ladder by extrapolation.

* The original attempt used fresh levels $2(n+1)$ with the same amplitudes. It satisfied normalization but missed a factor $\sqrt2$ in a transition. The [controls](secondprobe-control.csv) keep that failure, a simple swap and extra dephasing. Recording the input number in a fresh orthogonal flag preserves number probabilities but destroys the conjugate gain.
* A rare output of size $M$ and probability $4/[M(M-1)]$ with $p_1=1-4/(M-1)$ gives $H_1=4$. The first three columns can hit both response targets by sending half the probability on the second probe to $M-2$. Thus $H_2=(M-2)/2$ diverges anyway. These rows check only three columns.
* At $H=3$ both the Gaussian example and a law with $p_1=1/2$ are possible. The latter pays $H_1=7.25$. Knowing $H$ suffices for the bound, not for identifying a device. A classical zero field under a deterministic rotation stays zero and has no photon readout without extra premises.

## One prospective discriminator

Use the single-mode apparatus of [83I](turnnoise.md) with the same balanced splitter, independent efficiency 0.80 per arm including transmission and independent dark probability .001 per arm per reset. Compare the Gaussian device to the constructed $H=99$ device on blocked input, after separate gain calibration. Use 512 independent triggers, one coincidence window per trigger. The [calculated probabilities](secondprobe-trials.csv) of neither, exactly one counter, and both are respectively $(.554445,.318253,.127302)$ versus $(.215371,.783647,.000982)$. These are threshold readouts after splitting. They differ from probabilities of emitting one photon.

For a single prospective comparison with independently verified total absolute coincidence bias at most .003, reject the specified $H=99$ law at 20 or more coincidences. The upper binomial risk is below $7\times10^{-14}$. Fewer than 20 would reject the specified Gaussian law with risk below $6\times10^{-12}$. Count every trigger. Include incomplete reset, recovery, input leakage, out-of-band modes, timing, background and correlation errors in calibration or withhold this test. The other cases are diagnostics. No physical experiment has been performed. This checks two named distributions. To test (1) instead one needs independently calibrated transitions, vacuum number and single-photon probability plus an upper bound on $H$ that covers missed bright pulses.

**Decision.** The same mean field on all inputs, even with the least allowed mean on vacuum, cannot select a count law. The extra two-photon measurement has a sharp quantitative role. The one-mode geometry reduces the proof to a projection away from the vacuum. Standard quantum mechanics supplies every number state in it.
