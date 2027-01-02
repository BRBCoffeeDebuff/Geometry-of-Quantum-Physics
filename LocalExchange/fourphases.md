# 64P · Four mixer settings force a quadratic mean on two modes

[Index](README.md) · [Prior work and test design](fourphases-protocol.md) · [Program](fourphases.py) · [Data](fourphases-data.csv) · [Checks](fourphases-check.csv) · [Harmonics](fourphases-harmonics.csv) · [Trials](fourphases-trials.csv) · [Replay](README.md#replay)

Imagine a detector that listens for a particular signal. Send the same wave down two arms, give one arm a phase adjustment, then either keep the arms separate or mix them before two identical detectors. Ask for the **sum of the mean readings** to stay unchanged. For example the signal could mean a particular clock interval together with a particular color label.

One traversal lets a strange detector get away with varying its sensitivity to interference as the ratio of the two colors changes. Pass through that very same phase device twice. What used to repeat now shifts by a fraction of a cycle. The effect can be large enough to see by eye.

![A nonlinear detector passes both one-traversal alignments. The second traversal exposes a change of interference sensitivity.](fourphases.png)

**Conditional result.** Four choices of phase operation, tested as identities over *every complex input to two modes*, force the entire mean response to be a positive quadratic form. Even the response to attenuation follows. The number four counts optical settings, not test pulses. Continuity, phase blindness, the two-mode optical calculus and a common response law over an unlimited range are substantial premises.

## State the physical identity first

Let $F(z)$ be a continuous nonnegative real mean for $z\in\mathbb C^2$, with $F(0)=0$ and $F(e^{i\alpha}z)=F(z)$. This can be an unsaturated mean number per launch. A globally bounded yes/no probability would have to vanish under the conclusion, so use subnormalized single-excitation weights only for experiments on a fixed sphere. Degree two is **not** assumed.

Write $\delta=\arccos(1/3)$. Apply one of
$$
 D=\operatorname{diag}(1,e^{2ij\delta})\quad\text{or}\quad
 D=\operatorname{diag}(e^{-2ij\delta},1),\qquad j=1,2.
$$
Use an ideal two-mode phase device with one or two traversals and compensate on the chosen mode. Illuminate only one input of a real balanced splitter. A second identical splitter mixes the two arms when present. The physical test is
$$
 F(z/\sqrt2)+F(Dz/\sqrt2)
 = F((I+D)z/2)+F((I-D)z/2). \tag{1}
$$
It requires all local readouts to use the same functional of their own incident amplitudes. No statistical independence of the readouts is needed for means. A device with memory, hidden signals at the empty input or different clocks at the two outputs could violate this condition.

The conventional calculation takes $F(z)=z^\dagger Q z$ with $Q$ positive. The two cross terms cancel on the right. Here is a converse for these four transformations. It is related to [restricted Gleason and harmonic arguments](fourphases-protocol.md). It does not assume a quantum measurement on a ray in advance.

## 1. Determine the diagonal response

For one nonzero coordinate let $g(a)$ be the response at amplitude $a$. Aligning that coordinate gives $g(a)=2g(a/\sqrt2)$. Aligning the other one gives
$$
 g(a)=g(ra)+g(\sqrt{1-r^2}\,a),\qquad r=1/3.
$$
The continuous function $g(a)/a^2$ is periodic in $\log a$ with period $\log\sqrt2$, so it reaches a maximum for positive $a$. At a maximum both terms in the weighted average of the two ratios must have the same maximum. In particular this repeats at every $a/3^n$. The corresponding points are dense modulo the period, since no positive powers of 2 and 3 agree. Thus $g(a)=p a^2$. The other mode gives $q b^2$ by the same argument.

## 2. Remove the other angular harmonics

Write $z=(a,b e^{i\phi})$ with $a,b>0$. Subtract $p a^2+q b^2$, itself a solution, and call the Fourier coefficients of the remainder in $\phi$ $H_k(a,b)$. The remainder vanishes on either axis. Set $\gamma=\delta$ on one pass and $\gamma=2\delta-\pi$ on two, with $r=\cos\gamma$ equal to $1/3$ and $7/9$ respectively. Either alignment leaves only a single color in the minus exit. Centering the other exit at the middle phase, (1) gives
$$
 H_k(\sqrt2 a,\sqrt2 r b)=2\cos(k\gamma)H_k(a,b),\qquad
 H_k(\sqrt2 r a,\sqrt2 b)=2\cos(k\gamma)H_k(a,b).
 \tag{2}
$$
The factor two comes from the open arms. There is no assumption that the full response is homogeneous.

Compose the two equations for the first traversal. Then
$$
 H_k(2a/3,2b/3)=4\cos^2(k\delta)H_k(a,b).
$$
For $k=0$ continuity at zero rules out growth by four at every contraction. The entire angular average is therefore $p a^2+q b^2$. For every $k\ne0$, positivity now implies $|H_k|\le p a^2+q b^2$. Applying the same bound to the relation in **both** scaling directions leaves only $|\cos(k\delta)|=1/3$ for a nonzero coefficient.

There are no aliases beyond $|k|=1$. For $k\ge0$, $A_k=3^k\cos(k\delta)$ is an integer with $A_0=A_1=1$ and $A_{k+2}=2A_{k+1}-9A_k$. None is divisible by three. For $k>1$ equality would require $|A_k|=3^{k-1}$. Thus only the first harmonic remains. This step already gives a sinusoid, but its amplitude and phase might still have a nonlinear dependence on the inputs.

## 3. Remove dependence on the amplitude ratio and overall scale

For $k=1$, $G(a,b)=H_1(a,b)/(ab)$ is invariant under each transformation in (2) and its inverse. On the plane $(\log a,\log b)$ their sum and difference supply a diagonal translation of step $\log(2r)$ and an anti-diagonal translation of step $\log r$, up to sign. With the two traversals we have
$$
 \text{diagonal steps } \log(2/3),\ \log(14/9),\qquad
 \text{opposite steps } \log(1/3),\ \log(7/9).
$$
Each pair has irrational ratio by unique prime factorization, in particular the unmatched factor seven. Each pair generates a dense additive subgroup of the corresponding line. Continuity makes $G$ constant on the plane. Uniqueness of the Fourier series of a continuous function now gives
$$
 \boxed{F(z)=p|z_1|^2+q|z_2|^2+2\Re(C\bar z_1z_2),\qquad |C|^2\le pq.}
$$
For the last inequality choose the most destructive phase and vary the ratio. It also holds if a diagonal coefficient vanishes. The proof applies separately to every recorded event satisfying the premises. If those means are countably additive over events, polarization makes the coefficient matrices countably additive too.

## What the clock can report

With the translation covariance of [64O](beatlabel.md), apply this result to each tag and clock interval. The diagonal measures are uniform around the clock and the cross measure transforms by the first character. Multiplying it by the opposite character gives a translation-invariant measure, hence uniform. Thus each tag has exactly the form
$$
 \big[p_y a^2+q_y b^2+2ab\Re(C_y e^{i(\phi-\theta)})\big]\,d\theta/(2\pi),
 \qquad |C_y|\le\sqrt{p_yq_y}.
$$
The equal-share visibility at unit total efficiency is bounded by $\sum_y\sqrt{p_yq_y}$. This recovers the [known quantum bound](beatlabel-protocol.md) through a different set of premises. For example a symmetric 1% color error permits at most .1990. Maximum visibility is attainable by the filter in 64O, but the mixer identities do not select it. A clock with $C_y=0$ also passes.

## What breaks the proof

* **Omit the second traversal.** Take
$$
 F=\tfrac12(a^2+b^2)+.8ab\cos\phi\cos(2\pi\log(b/a)/\log3).
$$
Set the cross term to zero on the axes. This is continuous and lies between zero and the incident squared norm. The ratio changes by a factor of three or its reciprocal under either first-pass alignment, so (2) holds. The response has no fixed matrix $Q$.
* **Change the angle.** With $\delta=\pi/3$ the rule $(a^2+b^2)/2+ab\cos(5\phi)$ passes both traversals since $\cos(5\gamma)=\cos\gamma$ at both selected angles. The useful sharp-label setting in 64O does not exclude a fifth harmonic at noisy labels.
* **Use a phase reference.** $(\Re(z_1+z_2))^2/2$ preserves summed means under real beam mixing, yet changes under common phase. A continuous fourth-power response $\|z\|^4$ breaks balance itself.

## Reproduction and decision

Run **python3 -B fourphases.py**. The [integer recurrence](fourphases-harmonics.csv) checks through order 128. Two explicit couplers with 260 random probes per configuration, seed 64016, give [errors below $10^{-10}$](fourphases-check.csv) for the required identities and direct projections. These finite checks do not establish the theorem.

For the primary comparison take $a=b=1/\sqrt2$ and $\phi=\pi-2\delta$ at red alignment on two traversals. Use a plus readout with constant interference coefficient .8 in one arm of the model comparison and the one-pass counterexample in the other. Choose the optical exit with probability equal to its norm squared and report plus with probability $F$ divided by that weight. This is a simulation convention for these degree-two examples only. The predicted open fraction is .81111 in both models. Recombined it stays .81111 for the constant coefficient and falls to .54140 for the varying one.

With 5,000 launches per configuration the [simulated differences](fourphases-trials.csv) were .0076 and −.2706. Count all launches, zero for missed or ambiguous plus reports. Calibrate phase operations, mode overlap, gates, backgrounds and paired gain and loss independently. Given combined systematic bias at most .02, reject balance for absolute difference above .08. The two-sided Hoeffding bound is $2\exp[-5000(.06)^2]<3.1\times10^{-8}$. Under the stated alternative even the adverse residual margin is above .169. This is a test of a specific physical response law.

The result is economical for two modes, where simple projective normalization alone is insufficient to force a quadratic law. Linear complex optics, the operational balance and continuity still do real work. A quadratic mean does not specify an individual mark, a universal action, a multiphoton count law or the instrument after measurement.
