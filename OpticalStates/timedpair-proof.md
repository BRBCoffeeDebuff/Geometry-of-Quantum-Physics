# 40W · A finite collection bound

[Reader](timedpair.md) · [Screen and design](timedpair-protocol.md) · [Checks](timedpair-check.md)

## Detector and state

Use dimensionless positive angular frequencies $k$ in units of $\Omega$ and time in units of $1/\Omega$. Subtract the calibrated flight time. Start from [40U](octaves-proof.md) with $\theta=\pi/12$. One incident current quantum has
$$
 f(E)=\sqrt{2/L}\sin(\pi(E-.999)/L),\qquad .999\le E\le1.001,\quad L=.002
$$
and zero amplitude elsewhere. Fix this real spectral phase. Denote the outgoing normalized field by $\Psi$.

Use time transform $(2\pi)^{-1/2}\int e^{-ikt}B(k)dk$. Before splitting, apply two independent vacuum-loss filters with combined transmission
$$
 T(k)=[k/(k+i\kappa)]^2,\qquad \kappa=.004 .
$$
A stage is completed by the symmetric two-port matrix with diagonal $k$, off-diagonal $i\kappa$, divided by $k+i\kappa$. Its columns are orthonormal for real $k$. The two stages have combined impulse response $\delta(t)+(\kappa^2t-2\kappa)e^{-\kappa t}\mathbf1_{t>0}$, from convolving $\delta(t)-\kappa e^{-\kappa t}\mathbf1_{t>0}$ with itself. There is no advanced response. A positive-frequency packet itself has temporal tails.

After a balanced splitter with a vacuum spare, apply frequency-independent independent efficiency $\eta=.8$. Model each time counter by extending positive-frequency amplitudes by zero and Fourier transforming into $L^2(\mathbb R,dt)$. Lift this isometry to symmetric Fock space and measure occupation of disjoint time bins in each arm. Threshold at one detected quantum per arm within $[-W,W]$. This defines a normalized time POVM and simultaneous records for nested windows. No claim of a microscopic local switch is required or established.

## Unlimited collection first

Counts summed over all times ignore the Fourier isometry. The loss and splitter count probabilities then reduce to independent marking of each occupied frequency, with loss and both output labels, since the other inputs are vacuum. Equivalently the total generating operator is second quantization of the scalar one-mode probability polynomial, diagonal in $k$. By [40V](visible-proof.md) at least .667778 of launches have two or more outgoing quanta at $k\ge .02$. This bound is uniform on the incident band. Each such quantum has $|T(k)|^2\ge(25/26)^2$. The first two suffice, so
$$
 P_\infty\ge .667778\,\frac{[.8(25/26)^2]^2}{2}>.182662.
$$
The cutoff is only used to lower bound efficiency. The detector passes a smooth band.

## Now shorten the record

Losing a coincidence requires at least one count outside the gate in the same all-time record. Its probability is bounded by the mean number outside, even before the flat inefficiency. By the one-body intensity formula, summing the two arms gives
$$
 0\le P_\infty-P_W\le\int_{|t|>W}\|\widehat B(t)\|^2dt
 \le W^{-2}\|B'\|_2^2,\qquad B(k)=T(k)a(k)\Psi .
$$
Indeed annihilation from a transmitted channel pulls back through the passive network to the incident annihilator times its transmission coefficient plus vacuum annihilators. The latter give zero. The remaining network is an isometry on the spectators. The two splitter powers sum to one. The last inequality is Plancherel with a time weight. This argument never asks a photon for both a sharp frequency and a sharp time.

## The derivative at fixed spectators

Use the [two components of the annihilator](visible-proof.md) and the [40U derivative bound](octaves-check.md). For positive arguments, the sum of absolute logarithmic phase derivatives of $\phi(u)$ and $\overline{\phi(-v)}$ is less than 26, even at different $u,v$. Thus $|A'(E)|\le26/E$ by integration over the share. Also $|T'|\le 2|T|/k$. The vacuum component $TfA$ has derivative norm at most $\pi/L+28/.999<1600$.

Write the other component as
$$
 w(k)[F(p+k,q)-F(p,q+k)],\qquad
 w=T/\sqrt k,\qquad
 F(x,y)=\frac{f(x+y)}{\sqrt{x+y}}\phi(x)\overline{\phi(-y)} .
$$
Differentiate keeping $p,q>0$ **fixed**. With $E=k+p+q$, either shifted argument is at least $k$, and $|w'|\le 2.5|w|/k$. Each summand's derivative is bounded in modulus by
$$
 \frac{|w(k)|}{\sqrt E}\left(|f'(E)|+\frac{29}{k}|f(E)|\right) .
$$
Here $29=26+2.5+.5$, including the normalization derivative. At fixed $k,E$, the remaining interval in $p$ has length $E-k$. The volume is $dk\,dE\,dp$. Hence by the triangle inequality each derivative norm is at most
$$
 1571\left(\int_0^{1.001}|w|^2dk\right)^{1/2}
 +29\left(\int_0^\infty |w|^2/k^2\,dk\right)^{1/2}.
$$
We used $\|f'\|_2=\pi/L<1571$ and $\|f\|_2=1$. Since $|w|^2=k^3/(k^2+\kappa^2)^2$, the first integral is at most $\tfrac12\log(1+1.001^2/\kappa^2)<2.36^2$. The second equals $1/(2\kappa^2)<177^2$. The two terms of the difference together cost less than 17800 in derivative norm.

These are weak derivatives of the zero extensions. At the band edges $f$ vanishes, and as $k\downarrow0$ the pair prefactor is $O(k^{3/2})$ with a uniformly bounded remaining wave on its support. The vacuum term vanishes near zero. Integration by parts for almost all spectators and the square-integrable bounds therefore give no boundary distribution. The vectors themselves are square integrable by the same estimates without derivatives.

Orthogonality gives $\|B'\|_2^2<1600^2+17800^2<18000^2$. At $W=200000$ the cost is at most .0081, so **$P_W\ge .174562$**. Doubling the window lowers this cost bound to .002025. Nothing here asserts that the actual loss has this scaling. A spectral jump can already invalidate the derivative argument for a transmitted whole quantum. A time displacement contributes a linear phase and changes the derivative norm even when all spectral powers stay fixed.
