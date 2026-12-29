# 37R · A necessary test of the common probability geometry

[Plain account](orthogonal.md) · [Test and data](orthogonal-check.md) · [Literature](orthogonal-protocol.md)

## 1. What has already been proved about a preparation

Let $h(z)$ be the probability of a match at wave label $z$ **given an earlier flag**, with the choice of test independent of the source. The step used in [37Q](herald-proof.md) was

$$
h(z)=\langle S,W(z)\rangle,\quad \|S\|\le1,\quad
\langle W(z),W(w)\rangle=e^{-\|z-w\|^2}.
\tag{1}
$$

A route to the existence of such a representative is already contained in [36K Eqs. 1–3](parity-proof.md). Only its **diagonal** calibration for the preparation in question is needed for this conclusion. Use two independent copies of the conditional preparation. Let $\mu$ be its continuous reference reading law and $D$ the number of complex modes. Require that $\|x-y\|^2/2$ for two independent readings has the mixture of unit-scale gamma densities of shapes $D+n$ with weights given by the total count $n$ in the balanced difference outputs. The earlier generating-function argument gives, with $\phi$ the characteristic function of $\mu$,

$$
(4\pi)^{-D}\int e^{\|k\|^2/4}|\phi(k)|^2\,dk=E(-1)^n\ \le1.
$$

Thus the weighted feature $(4\pi)^{-D/2}e^{\|k\|^2/8}\phi(k)$ has the required norm. Ordinary wave readings are calibrated Gaussians of density $\pi^{-D}e^{-\|x-z\|^2}$. Pairing with their features gives $\pi^D$ times the continuous density of $\mu$ at $z$, by Fourier inversion. To obtain (1), the actual measured match must equal this quantity. No cross-preparation parity assumption is needed for this wave-only representation. A tester that reads a hidden flag memory could produce something else.

This is a sufficient operational premise requiring an entire histogram equality and an independent match calibration. An unseen sector may still affect other tests. In particular a bound on the visible representative alone does not establish the extension to uncalibrated apparatus. For the identified single-event tests of [37P](quarter-proof.md), the ideal directions themselves lie in the closed wave span. Their actual operation on the flagged source still needs to be linked to that span.

## 2. The exact finite interpolation criterion

On a finite list $z_j$ let $K_{ij}=e^{-\|z_i-z_j\|^2}$ and $y_j=h(z_j)$. The minimum squared length required on this list is $y^\top K^{-1}y$ for distinct labels. The candidate is $\sum_j (K^{-1}y)_j W(z_j)$. Every other solution differs by a perpendicular vector. Strict positivity of $K$ follows from the positive Gaussian Fourier density and linear independence of distinct characters. Equivalently

$$
|c^\top y|\le\sqrt{c^\top Kc} \tag{2}
$$

for every real coefficient vector $c$ is necessary and sufficient for a solution of norm at most one on the list. This is the [standard interpolation lemma](orthogonal-protocol.md). If (2) holds for every finite list, it defines a bounded linear functional of norm at most one on the wave span, hence a representative by completion and the Riesz theorem. A finite list alone cannot do this. The new context is a finite check of the herald interpretation. Preselecting one linear combination avoids estimating an inverse from noisy data.

## 3. A nine-setting version

Take two complex-orthogonal unit directions $v,w$. Average the four phase probes $\sqrt{s}\,i^jv$ as in 37Q, defining the vector $G_v$ and mean response $\bar h_v$. Use the other shape to define $G_w,\bar h_w$. Put

$$
A_v=e^s G_v-\Omega,\quad A_w=e^s G_w-\Omega,\quad
b_s=\sinh(s)/\sqrt2,\qquad\Omega=W(0).
$$

The wave kernel gives $\langle\Omega,A_v\rangle=\langle\Omega,A_w\rangle=0$, $\|A_v\|^2=\|A_w\|^2=\sinh^2 s$ and $\langle A_v,A_w\rangle=0$. Projection onto these three directions implies

$$
h(0)^2+\frac{(e^s\bar h_v-h(0))^2+(e^s\bar h_w-h(0))^2}{\sinh^2 s}\le1.
\tag{3}
$$

When each quartet has constant response this left side equals the exact minimum squared length. The vector with just those three projected components fits all nine values by symmetry. A weaker linear inequality that is sharp for equal nonnegative responses and zero vacuum match is

$$
e^s(\bar h_v+\bar h_w)/2-h(0)\le b_s . \tag{4}
$$

This is (2) applied to $(A_v+A_w)/2$. For a known overlap $c=v^\dagger w$ replace $b_s$ by

$$
\left[\tfrac12(\sinh^2 s+\sinh^2(s\operatorname{Re}c)+\sinh^2(s\operatorname{Im}c))\right]^{1/2}.
$$

This follows by averaging the four cross phases before subtracting the blank. For other wave calibration errors use the upper bound on the norm from the full measured kernel, including its uncertainties. Orthogonal modes are essential for the quoted primary limit.

## 4. Counterexample on the original line

Set $p=1-e^{-t}$ and $\lambda_n=t^n/[n!(e^t-1)]$ for $n\ge1$. Under usual optical rules, a phase-randomized wave of strength $t$ in mode $v$ after ideal removal of vacuum has number weights $\lambda_n$ in $v$, with $w$ empty. Against a two-mode comparison wave $z$ it gives

$$
h_v(z)=e^{-\|z\|^2}\sum_{n\ge1}\lambda_n |v^\dagger z|^{2n}/n!.
$$

For the rival, use a device **on the probe** measuring total count $n$ and accepting with probability $\lambda_n$, zero on vacuum. This is an ordinary quantum effect $F=\sum_{n\ge1}\lambda_n P_n$ with $P_n$ the whole two-mode total-$n$ projector. Its response is

$$
h_*(z)=e^{-\|z\|^2}\sum_{n\ge1}\lambda_n \|z\|^{2n}/n!.
$$

Give this comparison device the same prior flag probability. Its output could be produced independently of the supposed pulse. It agrees on the entire complex line through $v$ including every angle and brightness, agrees at the vacuum, and reports a legal probability at every other setting. On $w$ it again sees the full response. Consequently the original five measurements alone do not enforce (1) or give an apparatus-independent certification.

The positivity of $F$ is insufficient. In two modes the rank of $P_n$ is $n+1$. The trace is $1+t/(1-e^{-t})$, exceeding one. At $t=.1$ its squared Hilbert–Schmidt length is $\sum(n+1)\lambda_n^2=1.81495821$. This is a measurement effect. A normalized state has squared length at most one. In fact (3) independently rules out **any** representative satisfying (1) for the rival at $s=1$, without assuming a quantum state. The common quartet probability is .35863456, giving squared length at least 1.37625460. The ideal preparation instead gives zero in the orthogonal quartet and a minimum of .68812730. At $s=1.5$ the rival's nine-setting minimum is .96707485. A high-intensity pass alone can be misleading.

A lack of mode resolution, conditional switching, a bad displacement calibration or a failure of the common geometry can produce an inconsistency. This example deliberately changes the meaning of the test. It is not a prediction that standard quantum optics violates its own bound. Nor does (1) guarantee a positive quantum state for every mathematically allowed response. The [signed example in 36K](parity-proof.md#two-failure-cases) illustrates the latter distinction.
