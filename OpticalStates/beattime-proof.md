# Three suppressed harmonics and the largest surviving beat

[Reader](beattime.md) · [Checks](beattime-check.md) · [Literature and protocol](beattime-protocol.md)

## Instrument and claim

Let $\theta=\omega t$ be the angle of elapsed sampling time in units of the beat, with $\omega>0$ an angular frequency. Average with respect to a common probability law of times independent of the field and settings. Put $m_j=E e^{ij\theta}$. A delay changes only phases. Take tones $k\omega,(k+1)\omega$ with integer $k\ge1$, $n=2k+1$. The measured fraction for equal real waves in the chosen projection is

$$
P=\frac14 E\,[\cos(k\theta+\alpha)+\cos((k+1)\theta+\beta)]^2
=\frac14+\frac14\Re(m_1 e^{i(\beta-\alpha)})
+\frac18\Re(m_{n-1}e^{2i\alpha}+2m_n e^{i(\alpha+\beta)}+m_{n+1}e^{2i\beta}) .
$$

Common rotation of the two initial pairs by the same angle leaves all scans unchanged exactly when $m_{n-1}=m_n=m_{n+1}=0$. Necessity uses independence of the three Fourier characters on the phase torus. Sufficiency extends to all real quadratic readings on these two rotating planes. Products of real components have only sums, differences and DC. The relative beat amplitude is $|m_1|$. Using the phases to label real rotating pairs does not identify a time translation with a common turn.

Set $a=\pi/(2n)$, $r=\cos a$, $s=\sin a$, $A=\cos(2a)/r$. Under those three nulls,

$$
\boxed{\quad |m_1|\le A,\qquad \omega\,\mathrm{span}(t)\ge6a .\quad}
$$

The amplitude bound holds without a duration restriction. The same four-point distribution attains both extrema, uniquely modulo shifting the clock and, for the amplitude alone, redistributing mass by whole beat periods. These are upper and lower bounds over positive averages, with atoms allowed. Exact optimization may require ideal instantaneous taps.

## Attainment and duration

Use equal masses within each pair $\pm a$ and $\pm3a$, respectively totaling $\sin3a/(\sin a+\sin3a)$ and $\sin a/(\sin a+\sin3a)$. Symmetry kills the imaginary parts. At these angles $\cos n\theta=0$ and the neighboring cosines cancel by the mass ratio. The first moment is $\sin4a/(\sin a+\sin3a)=A$. Shift by $3a$ for a causal gate.

The [known interval theorem](beattime-protocol.md) gives the duration. For a direct proof, center a proposed shorter or equal interval at zero. The function $(\cos\theta-r)\cos n\theta$ is nonnegative throughout $[-3a,3a]$, vanishing only at the four listed angles. Its mean must be zero by the nulls. Thus all probability lies on those points. The sine moments at $n$ and $n+1$ force equal masses within each pair since $\cos a\ne\cos3a$. The cosine at $n-1$ fixes their ratio. Both endpoints are necessary.

## A certificate for amplitude and errors

Put $B=1/(nsr)$, $b=r\cos(2a)$, $D=s/r$ and $h=((B+D)/2,-Bb,(B-D)/2)$. For every angle we claim

$$
F(\theta)=A-\cos\theta+B(\cos\theta-b)\cos n\theta+D\sin\theta\sin n\theta\ \ge 0,
$$

with equality exactly at the four points modulo $2\pi$. The last two terms have cosine coefficients $h$ at $n-1,n,n+1$. Center the time origin so $m_1$ is real and nonnegative. Averaging proves the robust form

$$
|m_1|\le A+\sum_{i=-1}^1 |h_{i+2}|\,|m_{n+i}|
$$

using one-based indexing. At exact equality with three nulls the support and weights follow as for duration. For $n=3$ the upper bound at exact nulls is also immediate from the five by five moment matrix. Its diagonal is one, the two nearest diagonals are $|m_1|$ and all others zero. The least eigenvalue $1-\sqrt3|m_1|$ must be nonnegative.

## Positivity proof for arbitrary odd $n$

Write $x=\cos\theta$, $T_n(x)=\cos(n\theta)$, and let $f(x)=F(\theta)$, so that

$$
f=A-x+B(x-b)T_n+(D/n)(1-x^2)T_n'.
$$

Substitution gives $f=f'=0$ at $x=r,\cos3a$. For example, in angular coordinates the value uses $\cos n\theta=0$ and $\sin n\theta=\pm1$. The derivative there is $\sin\theta+ [D\cos\theta-nB(\cos\theta-b)]\sin n\theta=0$. For $n=3$, $f=4x^2(x-r)^2/(3\sqrt3)$. Take $n\ge5$ henceforth.

**Away from the two contacts.** Set $x_0=\cos(7a/2)$ and $l=(1-x/r)/s^2$. For $x\le x_0$ we have $l>5$. Indeed

$$
l\ge\frac{2\sin(9a/4)\sin(5a/4)}{rs^2}
\ge\frac{45}{8}(1-0.71^2/6)(1-0.40^2/6)>5
$$

by $\sin u\ge u-u^3/6$, $a\le\pi/10$. Thus $A-x>0$. Direct expansion gives

$$
\frac{(A-x)^2-B^2(x-b)^2-D^2(1-x^2)}{s^4}
=(1-1/(ns)^2)(l-2)^2-4>0
$$

since $ns\ge3/2$ by monotonicity of $\sin u/u$ and the value at $n=3$. Cauchy–Schwarz on the two oscillatory terms now gives $f>0$. At the other end $f(1)>0$ is equivalent to $ns<(1+2r+2r^2)/(1+2r)$. The left side is below $\pi/2$ and the right side increases with $r$, already above $\pi/2$ at $r=0.95$.

**Between the ends.** We show $f^{(4)}$ has at most one zero on $[x_0,1]$, counted with multiplicity. First, $T_n'''$ is positive there. The zeros of $T_n'$ are $\cos(j\pi/n)$, $1\le j<n$. Its second largest zero lies below $x_0$. Strict interlacing of successive derivatives leaves at most one simple zero of $T_n'''$ in the interval. Its value at one is positive by its leading coefficient and roots. To check the other end, use

$$
(1-x^2)T_n''=xT_n'-n^2T_n,\qquad
(1-x^2)T_n'''=3xT_n''-(n^2-1)T_n'.
$$

At $x_0$ the angle multiplied by $n$ is $7\pi/4$. Write $v=n\sin(7a/2)>4$ by monotonicity of sinc and $5\sin(7\pi/20)>4$. Substitution gives the sign of $T_n'''(x_0)$ as the sign of
$(n^2-1)(1-x_0^2)-3x_0^2-3x_0v$, positive since $v^2-1>3+3v$. This proves the assertion.

Using the same differential equation yields

$$
\frac{f^{(4)}}{T_n'''}=
4B-(n+3/n)D + [B(x-b)-Dx/n]\frac{T_n^{(4)}}{T_n'''}.
$$

The constant is positive since $(n^2+3)s^2<4$. The bracket is strictly increasing. The logarithmic derivative is positive and strictly decreasing, being a sum of reciprocals of distances to roots lying below $x_0$. Hence the expression is positive wherever the bracket is nonnegative and strictly increasing with positive derivative wherever it is negative. There is at most one zero, simple if present.

Repeated Rolle counting now allows at most five zeros of $f$ in this interval with multiplicity. Both endpoints are positive, so the total must be even. The two interior double zeros account for four already. No other zeros or sign changes are possible. This finishes the proof.

## Limits

* For small $a$, $A=1-3a^2/2+O(a^4)$. A very narrow fractional band can make the compulsory attenuation small. No exact finite-window law cancels the sum frequencies for every tone in an open interval. Its characteristic function would be entire by bounded time support and vanish on an interval while equaling one at zero.
* For a signed filter the measure with density $(1+2\cos\theta)/(2\pi)$ gives the three nulls and $m_1=1$. This uses subtraction. Its output need not be a positive average.
* The conventional complex intensity $E|e^{i(k\theta+\alpha)}+e^{i((k+1)\theta+\beta)}|^2/8$ equals the first two terms of $P$ for **every** timing law. The corresponding one-excitation output probability in a balanced phase analyzer is twice that intensity in this normalization. A reader built this way needs no suppression of sum frequencies. A shared phase can thus arise from the analyzer itself. No count postulate follows.
