# 39Q · From the local field to an integer number of preparations

[Reader](gatecost.md) · [Information fraction](gatecost-proof.md) · [Checker](gatecost_cert.py) · [Bounds](gatecost-bounds.csv) · [Protocol](gatecost-protocol.md)

## 1. Why this is a decision about cost

Let $r$ be the available information fraction in the [time geometry proof](gatecost-proof.md) and $S=mr$ the effective strength at unit amplitude. $S$ is a comparison parameter. It need not be an observed photon count or the actual energy collected by a receiver. Keep the normalized zero-area return objective at price $1/8$ and the actual trial waveform $y$ of [39P §2](pilot-proof.md). The guarantee is the supremum over signed amplitude $t\in[-1,1]$ of the expected excess over the optimum, with tolerance 0.0001.

For a lower bound allow an unrestricted quantum measurement on $|\sqrt S\,t\rangle$ by replacing the labels as in §1 of the information proof. For sufficiency use the **locally accessible** Gaussian observation $N(t,1/(4S))$. These experiments have the same Fisher information. No equivalence for arbitrary losses is assumed. An unrestricted stronger coherent amplitude can be attenuated with a beam splitter and vacuum to simulate any weaker one. A more precise Gaussian readout can be degraded by independent calibrated Gaussian noise before applying a fixed decoder.

## 2. Two reusable thresholds

**Every $S\le10.15$ fails.** Rerun the [nine-state witness of 39P §3](pilot-proof.md) at $S=203/20$. In the normalized Gram matrix replace the exponential by $\exp[-S(i-j)^2/32]$. Use the same skew matrix, prior and rational Taylor enclosures. The prior mean squared error lower bound exceeds 0.02150. Since the continuous ideal response coefficient $K>0.00466$, the worst expected excess is greater than
$$
0.00466(0.02150)=0.00010019.
$$
This includes every local decision regardless of how many bits are stored. Calling $r$ an information fraction has supplied no assumption of unbiased estimation.

**Every $S\ge10.8$ suffices under ideal local quadrature access.** Reduce to $S=54/5$ and use the same 31 thresholds and 32 reply coefficients $c$ as [39P §4](pilot-proof.md). Play $cy$. The noise density is $\sqrt{21.6/\pi}\exp(-21.6 x^2)$. The [interval check](gatecost-risk.csv) uses grid spacing 0.0005 on $[0,1]$ and even symmetry. The normal integration and risk interpolation errors of 39P apply since the inverse variance is now smaller and the Simpson spacing is halved. Thus the continuous worst squared scalar error is at most the grid maximum plus $256\cdot10^{-10}+412/(8\cdot2000^2)$, below 0.02122. For the actual stored response these scalar and waveform errors give
$$
\sup_t\mathbb E_t\ell(t,cy)
<0.004665(0.02122)+4\cdot10^{-9}+9\cdot10^{-7}
=0.0000998953 .
$$
It suffices that the measured quadrature has this much effective strength. Exact use of the ideal maximizing function is unnecessary. The small slack is a mathematical certificate, not an experimentally demonstrated error budget.

## 3. Consequences and the explicit finite weight

* For the exact interval $14/(2\log 2)<10.15$ while $15/(2\log2)>10.8$. Exactly 15 preparations are needed.
* If the gate terminates at pulse end, $11r\le11r_{\rm one}<10.15$ regardless of how early observation starts. Twelve suffice with four additional early durations. Thus 12 is the optimum if earlier access is free and the answer must use no future field. This is an ideal information deadline, without a guaranteed finite actuator speed.
* Delayed estimation allows 11 by centered length four. This is a benchmark for reporting the classical command, or for a setup with a separate delay and a stored target. Waiting for later field cannot alter a waveform already emitted. The physical return objective with a **new** gap between input and reply would have a different kernel.
* Some other windows fall in the open gap between the sufficient and impossible thresholds. The [table](gatecost-data.csv) reports bounds only. All rows with equal counts are decided. Allowing fewer copies to simulate more by dividing the signal would violate the specified normalization.

For the exact interval a continuous piecewise linear weight is given by [65 nodes](gatecost-filter.csv) at times $j/65536$ with heights divided by $10^8$, joined in order and zero elsewhere. Let its slopes be $s_i$ and $d_i$ the slope on the left minus the slope on the right of node $x_i$, including zero exterior slopes. Its load $M=\int f\eta$ is a signed trapezoidal sum split at $1/2$. Its variance is $V=\|D_-\eta\|^2$ with
$$
\pi V=\sum_{ij}d_i d_j F(x_i-x_j),\qquad
F(x)=x^2(\tfrac12\log|x|-\tfrac34),\quad F(0)=0.
$$
Indeed the variance equals the log energy of $\eta'$ in the [39L convention](ending-proof.md), and $\partial_x\partial_y F(x-y)=-\log|x-y|$. The checker uses exact rationals for times, heights and slopes. At 55 decimal digits the primitive, truncated to units $10^{-25}$, has error below $10^{-20}$ per corner since all arguments are dyadic and $|\log |x||<12$ off zero. Multiply by $(\sum|d_i|)^2$ before bounding the ratio.

For a signed quadrature with that weight the effective strength on fifteen launches is $15M^2/(A_0 V)$. The conservative calculation using $\pi>3.14159$ and $\log2<0.693148$ gives **more than 10.81229**. Piecewise linear with zero endpoints has finite fractional norm. Compactly supported smooth approximations obtained by contracting the support slightly and convolving converge in that norm and in load. The strict margin permits some smoothing. This argument supplies one time-dependent observable and a table. Measurement noise, switching and an actual readout mechanism need separate accounting.

## 4. Checks on all finite windows

For each specified gate use the first 2,048 angular terms in [§2](gatecost-proof.md). A primitive of $\sin\theta\sin(j\theta)$ is
$$
\tfrac12\left[\sin((j-1)\theta)/(j-1)-\sin((j+1)\theta)/(j+1)\right]
$$
with $\theta$ in place of the zero harmonic quotient. Evaluate at the three pulse boundaries with the pulse signs. The variation of $(L/2)\sin\theta\,f(s(\theta))$ extended by zero is at most $2L$. To see this, the integral of the absolute smooth derivative is at most $L$, but the two support jumps can also contribute. Combining the smooth part with both support jumps gives twice the peak of this nonnegative envelope on its support, at most $L$. The internal sign change contributes at most another $L$. Integration by parts gives $|b_j|\le2L/j$, hence the missing fraction after $n$ terms is at most $4L^2/(n^2\log2)$.

In the checker all nonendpoint cosines satisfy $|z|<0.99$. Compute the smaller angle for $|z|$ by the quarter-angle tangent, which is at most $\sqrt2-1$. The 80-term alternating arctangent remainder after multiplication by four is below $10^{-60}$. Use supplements for negative cosines and the sine recurrence for higher harmonics. The rounded decimal cosine, initial sine and angle errors including the stated digits of pi are below $10^{-45}$ at precision 55. To check stability, a per-step forcing in the sine recurrence is propagated by Chebyshev polynomials of the second kind bounded by $j+1$ at step $j$ on $[-1,1]$. Even $10^{-43}$ of forcing at each of 2,049 steps gives error below $10^{-36}$, validating the assumed intermediate size below two by induction. At $L\le9$ the fractional sum's numerator is therefore within the $10^{-20}$ allowance including all final arithmetic. The [checker](gatecost_cert.py) divides the enlarged endpoints by the opposite limits for $\log2$, using its $\operatorname{atanh}(1/3)$ series. The one-sided ceiling is checked separately by bounds on $\sqrt2$ and an exponential Taylor lower bound. The decimal endpoints in the CSV are rounded for display. The decisions precede display rounding.
