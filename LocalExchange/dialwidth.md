# 65B · The price of a dial in actual timestamp spread

[Index](README.md) · [Prior work and test design](dialwidth-protocol.md) · [Program](dialwidth.py) · [Data](dialwidth-data.csv) · [Tail checks](dialwidth-tail.csv) · [Trials](dialwidth-trials.csv) · [Replay](README.md#replay)

Think of a clock with four positions. A wave can make the clock very good at reporting the position within a cycle, while leaving it unsure which cycle it saw. The ideal receiver has a telltale pattern. **Every fourth possible timestamp is especially likely.** A broad, smooth timing error by itself does not do the job.

For a device approaching the best combined dial and phase score, the smallest shortfall at large timestamp standard deviation $\sigma$, measured in slots, behaves as
$$
 \text{shortfall}\ \sim\ \frac{5}{24\,\sigma^2}
$$
for four positions. This prices the spread of the actual recorded dates. The phase of a beat by itself has no such spread.

![Comb-like timestamp histograms and the asymptotic cost. A freely optimized receiver approaches the modulated Gaussian.](dialwidth.png)

## Which clock?

Use orthonormal modes $|j\rangle$, $j\in\mathbb Z$, delayed by integer multiples of one slot. The [flat band example](guessdate.md) has slot duration $2\pi$ in inverse frequency units. A common normalized positive quadratic measurement outputs an integer timestamp $m$, an angle $\theta$ and possibly other data. Assume only the timestamp histogram on each pure date translates, $\Pr(m\mid j)=p_{m-j}$. Score the date **by reducing the timestamp modulo $n$**. A separate freely chosen date guess is a different task.

In one window $0,\ldots,n-1$ use the date and phase scores $P,Q$ of [64Y](datepairs.md). Write $r=1/\sqrt n$, $\delta=1+r-P-Q$ and let $\sigma$ be the standard deviation of $p$, allowing a mean offset. In physical units multiply $\sigma$ by the slot duration. We assume $n\ge2$ fixed. A real timestamp rounded to slots can meet these assumptions. The attaining construction only needs an integer time model. Neither the apparatus nor the pulse here has a causality requirement.

## First a sharp bound at any histogram

Write $f_m=\sqrt{p_m}$. Then
$$
 P=\sum_{m\equiv0\bmod n} f_m^2,\qquad
 Q\le \frac1{n^2}\sum_m\left(\sum_{j=0}^{n-1} f_{m-j}\right)^2 . \tag{1}
$$
At fixed $m$ the phase-corrected columns of a square-root factorization of the effects have lengths $f_{m-j}$ after combining the other outputs. Their summed norm cannot exceed the sum of these lengths. This proves (1) by the phase projection formula. Equality at every window is attained by the amplitudes
$$
 (A\psi)(m,\theta)=\sum_{j\in\mathbb Z}f_{m-j}e^{ij\theta}\psi_j
$$
with angle measure $d\theta/(2\pi)$. Integration kills all off-diagonal terms and $\sum f_m^2=1$, hence this is an isometry. Apply it first to finite inputs and extend by continuity. Fourier phase readout of a sliding sequence is a [known covariant construction](dialwidth-protocol.md). Only the histogram assumption enters the upper bound.

## Sharp asymptotic result

For every sequence with $\delta\to0$ and finite variances, $\sigma\to\infty$ and
$$
 \boxed{\liminf \sigma^2\delta\ \ge\
 A_n=\frac{n^2-1}{48}\frac{1+2r}{2+2r}.} \tag{2}
$$
There is a family approaching equality. At finite widths this limit is not an inequality with the same constant. For example the product is only .17232 for the four-position design with width parameter 2. Use (1) at finite resolution.

**Why one pair is insufficient.** For the optimal realization of any histogram, both consecutive window scores are identical. The endpoint affinity is at most $2\sigma/\sqrt{4\sigma^2+n^2}$ by the [known moment bound](dialwidth-protocol.md). Together with [64Z](lastdate.md) this already forces $\sigma\to\infty$ and gives $(\sqrt n-1)/16$ in place of $A_n$. At four positions this is .0625 versus .20833. Accounting for all the intermediate differences improves the result.

### 1. The periodic pattern

By (1) the largest sum at fixed $f$ is $\langle f,Hf\rangle$ for
$$
 (Hf)_a=\mathbf1_{a\equiv0} f_a+\sum_{|d|<n}K_d f_{a+d},
 \qquad K_d=(n-|d|)/n^2 .
$$
Group the Fourier series into $n$ residues,
$$
 F_j(k)=\sum_{a\equiv j\bmod n}f_a e^{-ika},\qquad
 -\pi/n\le k\le\pi/n ,
$$
using measure $n\,dk/(2\pi)$. Parseval gives unit norm. The matrix $H(k)$ acts by the same formula on residues with each $K_d$ multiplied by $e^{ikd}$. At zero the convolution is the all-ones projection divided according to unit normalization, namely the matrix with every entry $1/n$. The top eigenvalue is $1+r$ with vector $w_j=\mathbf1_{j=0}+r$. The two projections here are the same two directions that gave the single-window limit.

At $k\ne0$ in the stated zone the top eigenvalue is strictly smaller. Replacing components by magnitudes bounds the form by that at zero. Equality would require the strictly positive maximizing magnitudes and aligned phases along every step of length one. Going around all residues would require $e^{ink}=1$. Thus no normalized sequence attains zero shortfall.

### 2. The curvature

The simple top eigenvalue $\lambda(k)$ is analytic near zero and even by conjugation. For each residue of $d$ the sum of $dK_d$ is zero, because $d$ and $d-n$ have canceling weighted displacements for $1\le d<n$. Hence $H'(0)=0$ and the quadratic term needs no eigenvector correction. For $0<|d|<n$, the normalized overlap of $w$ with its translate is $(1+2r)/(2+2r)$. Therefore
$$
 1+r-\lambda(k)=c_n k^2+O(k^4),\qquad
 c_n=\frac{1+2r}{2+2r}\sum_{d=1}^{n-1}K_dd^2
 =4A_n .
$$

### 3. Localization and the factor one quarter

Write $\rho(k)=\|F(k)\|$. Its squared integral is one and $\int|\rho'|^2\le\sigma^2$ by multiplying $F$ by $e^{ik\mathbb E m}$ before differentiating and using Parseval. For finite variance these are weak derivatives and the norm inequality holds almost everywhere. All integrals here use the normalized measure. The loss bounds $\int(1+r-\lambda)\rho^2$ from above. The strict gap away from zero forces $\rho^2$ to concentrate at zero as the loss tends to zero.

For any $\eta>0$ small, choose a smooth $\chi$ equal to $k$ near zero and tapered to zero inside a neighborhood where $1+r-\lambda(k)\ge(c_n-\eta)k^2$, with $|\chi|\le |k|$. Integration by parts gives
$$
 1+o(1)=\int\chi'\rho^2=-2\int\chi\rho\rho'
 \ \le\ 2\sigma\sqrt{\delta/(c_n-\eta)} .
$$
Now let $\eta$ tend to zero. This proves (2). The only use of a neighborhood avoids a uniform quadratic approximation far from the maximum.

### 4. A matching receiver

Take amplitudes proportional to $w_{m\bmod n}\exp[-m^2/(4s^2)]$. As $s\to\infty$, sums of the broad Gaussian over each residue equal their common integral divided by $n$, up to exponentially small relative errors by Poisson summation. The same holds with a fixed shift and with the second moment, absorbing polynomial factors into a slower exponential. Thus $\sigma^2/s^2\to1$. For a step $d$ the product of the two Gaussian envelopes contributes $\exp[-d^2/(8s^2)]$ times a translated Gaussian of the original width. The constant terms give $1+r$ and the leading loss is
$$
 \frac{1}{8s^2}\frac{1+2r}{2+2r}\sum_{0<|d|<n}K_dd^2
 = A_n/s^2 .
$$
This proves sharpness. It is the square-root amplitudes that have the periodic weights. Omitting them leaves a limiting loss $r-1/n$.

## Simulations and a finite readout

A separate banded eigensolver maximizes $P+Q-(A_n/s^4)\sum m^2p_m$ on symmetric finite intervals, without supplying the periodic pattern. At $n=4,s=64$ the analytic family gives $\sigma^2\delta=.208315$ and the solver gives .208291 at $\sigma=63.9935$, against $5/24$. At $s=32$ cutting off the analytic family at three widths gives .32782. Extending to six gives .208260. The abrupt ends were a substantial source of error. All held-out sizes at width 64 pass the 1% tolerance.

The proposed experiment is simpler than a variance measurement. Fix $n=4,s=2$. On separate single dates measure the translated timestamp histograms, check alignment, and use (1). In the simulated calibration $P=.753562$, $Q\le .698902$. Interleave 200,000 random pair trials with identical arm settings, fixed source phase reference and the same time gate. Retain missing, late and multiple records, score invalid trials zero and bound their effects. Include uncertainty of the histogram ceiling, mode leakage, timing shifts and phase drift within the .008 allowance. For example, if every measured square-root histogram differs from its calibrated translate by at most $\eta$ in Euclidean norm, the right side of (1) changes by at most $2\eta$ by the triangle inequality for the averaged vectors. Record overflow bins explicitly.

Reject for a phase score above .728902. Its single-trial range has length 3, so the one-sided sampling risk is at most $\exp[-2(200000)(.022)^2/9]<5\times10^{-10}$ plus calibration risk. The attaining receiver gave .69960. A switch to a pure phase analyzer for pair trials gives expectation one and simulated 1.00039. Its missed rejection risk is below $e^{-3000}$ with the stated allowance. A preliminary control used a long rectangular sequence giving only .99756. The final control implements the ideal Fourier analyzer directly. These are simulated intensities and one-excitation draws, with no evidence of a failure of quantum mechanics.

Run **python3 -B dialwidth.py**, seed 65002. Direct propagation uses eight phase samples for the four input dates. They integrate this finite set of modes exactly. Absolute time, any shift on the real line, and causality of the readout are stronger demands. What if the device is forbidden to report before the input slot?
