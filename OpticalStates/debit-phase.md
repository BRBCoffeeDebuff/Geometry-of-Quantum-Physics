# 38U · A residual phase that no change of clock removes

[Picture](debit.md) · [Exchange proof](debit-proof.md) · [Exploratory commitment](debit-protocol.md#phase-diagnostic-added-after-inspecting-the-number-table) · [Phase data](debit-phase.csv)

The ring can take one excitation from a superposition and leave enough information in the light to tell **how** it was taken. Prepare two waves of probability, one with one excitation and one with three. After the ring moves there may be zero or two left. Comparing those two possibilities to a reference reveals a phase change. A timing error could do that too. So repeat the test on three and nine. A clock error would make the second shift three times as large. Our predicted shifts approach the same nonzero angle.

## Relative-phase limit

Use the growing sequence from the [exchange proof](debit-proof.md). Remove the known free phase $e^{-inT}$ in each initial number sector. Let $b_n$ be the amplitude to end with momentum one and $n-1$ excitations. For each fixed positive integer $n$,
$$
\lim_{s\to\infty} b_{3n}/b_n=e^{i\pi/6}.
$$
The result concerns this particular sequence, including the signs of its phase shifts. Reversing all offsets in the projected rotations reverses the relative phases.

It suffices to use the two-state result since both amplitude errors go to zero and the moduli go to one. Set $t=\pi\sqrt{n/K}/2$, $h=2s$, $z=e^{i\pi/3}$. The recursion gives the projected amplitude
$$
i\sin t\prod_{j=0}^{h-1}(z+\cos^{2\cdot3^j}t).
$$
Write $L=-2\log\cos t$ for sufficiently large $s$, and $f(u)=\arg(z+e^{-u})$. The phase contribution from the product is $\sum_{j=0}^{h-1} f(3^jL)$. The corresponding $L'$ for $3n$ is $3L+O(L^2)$ by the Taylor expansion at zero.

Replacing $L'$ by $3L$ changes the phase sum by $o(1)$. Indeed $\sup_{u>0}|u f'(u)|<\infty$, since the imaginary part of the argument of the complex logarithm is fixed and its derivative decays exponentially. Each summand changes by at most a constant times $|\log(L'/(3L))|=O(L)$. Now $hL=O(s/3^s)$. With $3L$ the difference telescopes to
$$
f(3^h L)-f(L)\ \longrightarrow\ \arg z-\arg(1+z)=\pi/6 .
$$
Here $3^h L$ diverges, $L$ goes to zero and $\sin t$ is positive for both inputs eventually. No assumption of a convergent absolute phase is needed.

Let $A=\arg(b_3/b_1)$, $B=\arg(b_9/b_3)$. A free time shift changes their phases by $-2u$ and $-6u$ respectively. Thus
$$
\Phi=B-3A\pmod{2\pi}\ \longrightarrow\ -\pi/3 .
$$
A coherent bare lowering $|n\rangle\mapsto |n-1\rangle$ on occupied inputs, with arbitrary common phase and arbitrary free delay, gives zero. This obstruction survives a different delay for each $K$ as long as the delay is the same for both preparations. A calibrated number-dependent **nonlinear** phase could correct it, as could a redesigned interaction. The argument does not apply to all absorbers.

## What to measure

Use fresh trials for each superposition $(|l\rangle+|h\rangle)/\sqrt2$, with $(l,h)$ either $(1,3)$ or $(3,9)$. In this paragraph $h$ is the high number. Record momentum one jointly with an optical projection onto $(|l-1\rangle+e^{i\eta}|h-1\rangle)/\sqrt2$ referenced to the same oscillator. Its unconditional probability is
$$
p_\eta=\tfrac14 |b_l+e^{-i\eta}b_h|^2.
$$
For $\eta=\pi/2$ both predicted limits are 0.75. Coherent lowering with no free delay gives 0.50. At $K=9$ the full-rotor probabilities are 0.73436 and 0.66450. The [numerical comparisons](debit-phase.csv) explicitly label projected rows and full-ladder approximations. The formulas apply to coherent superpositions. An incoherent mixture erases the interference.

Two sine measurements alone cannot determine a relative phase unambiguously. Measure four settings $0,\pi/2,\pi,3\pi/2$ for each pair. Form $Z=(p_0-p_\pi)+i(p_{\pi/2}-p_{3\pi/2})=\bar b_l b_h$. Compare the phases of these two complex numbers. Number-resolved absorption alone does not measure $Z$.

## Prospective replication of the exploratory calculation

At $K=9$ the predicted invariant is $-1.12836$ radians and both $|Z|>0.99$. The freely delayed bare operation gives 0 and unit moduli. For this separate experiment use 9,223 independent launches per setting, since $16\exp[-2(9223)(0.02)^2]<0.01$ by Hoeffding and a union bound over eight probabilities. Require independent calibration of preparation, phase standards, coherent analysis of both remnants and extraction of the ring momentum within total probability bias 0.005 per setting. Count uncertainties and missing records pessimistically. Then each complex number has error at most $0.05\sqrt2$. Its angle error is at most $\arcsin(0.05\sqrt2/0.99)$ and the error on $\Phi$ is below 0.286 radians.

Reject either specified model if the circular distance to its predicted invariant exceeds 0.286 radians, allowing rejection of both. Treat $|Z|$ below $0.99-0.05\sqrt2$ as a failure of the assumed contrast before interpreting the phase. Independent settings must share the same time reference. Uncontrolled number-dependent phase during readout can mimic this entire effect. The calculation is conditional on the calibration bounds. This proposal was motivated by simulations and is separate from the frozen population comparison. Neither test distinguishes the model from quantum mechanics with the same interaction.
