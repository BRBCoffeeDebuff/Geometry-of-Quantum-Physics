# Uniqueness on one sphere and a sharp cost for seeing one sign

[Reader's guide](oneshell.md) · [Prior results](oneshell-protocol.md) · [Tests](oneshell-check.md)

## 1. One surface for pure states

Let $Q(z)=e^{-\|z\|^2}|f(z)|^2$ in $d$ modes with the normalized entire amplitude of [46E](jointscan-proof.md). Conventional optics obtains this immediately by expanding $\langle\psi|z\rangle$. Take the full sphere $\|z\|^2=t>0$, including the common phase relative to the source. For $d\ge2$, equality of $Q$ on the sphere implies equality everywhere, even if only a relatively open patch of the sphere is known. Indeed the difference is real analytic on a connected sphere. If both factors vanished throughout a patch they would vanish throughout the sphere and hence inside by the maximum principle, contrary to normalization.

Here is the local reason. Near a point where both factors are nonzero let $u=\log|f/g|$. This is the real part of a holomorphic logarithm. On the surface it vanishes, so locally $u=(\|z\|^2-t)v$ for smooth real $v$ by integrating the normal derivative in a transverse coordinate. Its complex Hessian is zero. Evaluate that Hessian on a nonzero complex tangent $w$, $z^\dagger w=0$. Only $v\|w\|^2$ survives, so $v=0$ on the surface. Thus the full gradient of $u$ vanishes there. The Cauchy–Riemann equations make the imaginary part of the logarithm constant along the patch. Consequently $f=cg$ on that patch with $|c|=1$. Real analytic continuation on the sphere and the maximum principle applied to $f-cg$ prove the entire identity. This is elementary hypersurface rigidity. No division was required at the zeros.

**What changes the conclusion?**

* In one mode at $t=1$ the factors $1$ and $z$ give identical boundary data. At any $t>0$ take real $a>0$, $a^2\ne t$, and the pair $(z-a)(1+a z/t)$ and $(z+a)(1-a z/t)$. On the circle $|z\pm a|=\sqrt t |1\pm a z/t|$. The coefficients have the same absolute values, so the same normalization works. The factors are inequivalent. [Two concentric circles suffice](oneshell-protocol.md).
* At $t=0$ only the blank component is seen. If one loses the common phase, averaging projects away all coherences between distinct total excitation numbers. The plus and minus pair below then agrees at **all** strengths.
* Mixtures in two modes can hide the difference $e^{-\|z\|^2}(|z_1|^2-|z_2|^2)(\|z\|^2-t)/(2+t)$. Use weight $2/(2+t)$ on $|2,0\rangle$ and $t/(2+t)$ on $|0,1\rangle$, and interchange the paths in the second mixture. Factorials from the coherent amplitudes give the displayed difference. A phase-randomized classical wave is another kind of mixture. Its response averages $e^{-\|z-\alpha\|^2}$ over the amplitudes $\alpha$. The pure-state premise must be justified separately.
* A **known** spare blank path trivially exposes the inside of the original ball via varying the amount parked in the blank. Its known Gaussian probability divides out. This works even for mixtures with analytic scans. One cannot assume an unknown second path is blank.

## 2. Finite setting design with a cutoff

For two modes with total degree at most $N$, use $z=(\sqrt{tx}e^{i\alpha},\sqrt{t(1-x)}e^{i\beta})$. Each angle has harmonics from $-N$ to $N$. At a fixed pair of harmonic indices $(i,j)$ the Fourier coefficient of $Q$ is
$$
 x^{|i|/2}(1-x)^{|j|/2} P_{ij}(x),\qquad \deg P_{ij}\le N.
$$
Indeed a product of one monomial and the conjugate of another contributes the indicated powers from the unmatched exponents. The matching exponents give factors $x^a(1-x)^b$ with $a+b\le N$. Use $2N+1$ equally spaced phases each and $N+1$ distinct interior splits. Divide by the prefactors and interpolate. This determines the continuous sphere and therefore the pure state up to phase. For existence of an inversion, minimize the squared data discrepancy over the compact unit sphere of polynomial coefficients. Exact data give zero error and a unique minimizing ray. No claim of efficient optimization or minimal settings is needed. Stability at fixed cutoff follows from a continuous injective map on compact ray space, with no uniform modulus asserted across cutoffs.

## 3. A pair that is very expensive to resolve

Let $N\ge3$ and $\psi_\pm=(|0\rangle\pm|N\rangle)/\sqrt2$ in one mode with other paths blank. One launch gives only the bit of joint silence after arbitrary coherent displacement, possibly preceded by passive optics with known blanks. Each launch is fresh. Any adaptive strategy may choose the next setting from its preceding bits. No joint processing of several copies is allowed.

Write $t=\|z\|^2$, $a=e^{-t/2}$ and $b=a |z_1|^N/\sqrt{N!}$. Then
$$
 p_\pm=\tfrac12(a^2+b^2\pm2ab\cos\theta)
$$
for the appropriate phase. For the two Bernoulli laws define their affinity $B=\sqrt{p_+p_-}+\sqrt{(1-p_+)(1-p_-)}$. It is minimized at full contrast $|\cos\theta|=1$ since each product decreases with squared contrast.

**The minimum over all settings occurs at**
$$
 t_*=(N!)^{1/N},\quad |z_1|^2=t_*,\qquad B_*=\sqrt{1-2e^{-t_*}}.
$$
To prove this, write $m=\min(a^2,b^2)$, $M=\max(a^2,b^2)$ and $h=1-B$. At full contrast
$$
 B=\tfrac{M-m}2+\sqrt{1-M-m+(M-m)^2/4},\qquad
 h(2-h-M)=(2-h)m.
$$
For positive finite $t$ we have $a^2+b^2<1$ by Poisson normalization. Differentiation gives
$$
 (2-2h-M+m)h'=(2-h)m'+hM'.
$$
The left prefactor is twice the positive square root. Thus $h$ increases with either squared amplitude, and the whole reference should enter mode one. There $a^2=e^{-t}$ and $b^2=e^{-t}t^N/N!$.

For $0<t<t_*$, $m=b^2$. The sign of $h'$ is the sign of
$$
 N/t-1-\frac{M}{2-h-M}.
$$
This is nonnegative since $M/(2-h-M)\le1/(e^t-1)\le1/t$ and $t_*\le (N+1)/2\le N-1$ by arithmetic and geometric means. For $t>t_*$, $m=a^2$. The sign is that of $MN/t-(2-h)$, negative since $MN/t$ is the Poisson probability of $N-1$ and $2-h>1$. At $t_*$ one hypothesis has a perfect zero and the other has probability $p=2e^{-t_*}$. The endpoints $t=0$ and $t\to\infty$ have no contrast.

## 4. Finite cost even with feedback

In the sum of square roots of transcript probability products, group histories by all but the last outcome. The conditional affinity of the last bit is at least $B_*$ on each common history. Induction gives transcript affinity at least $B_*^n$ for $n$ launches. Include any independent randomized choices in the history. Stopping by a fixed maximum can be padded with ignored observations.

Cauchy–Schwarz applied to the sum and difference of square roots bounds total variation by $\sqrt{1-B_*^{2n}}$. Two directional errors at most $\epsilon<1/2$ require total variation at least $1-2\epsilon$. Conversely use the one optimal setting throughout and decide plus on any quiet result, minus otherwise. Its errors are $(1-p)^n$ and zero. Therefore for the minimum worst-case budget
$$
 \left\lceil\frac{\log[1/(4\epsilon(1-\epsilon))]}{-\log(1-p)}\right\rceil
 \le n_{\min}\le
 \left\lceil\frac{\log(1/\epsilon)}{-\log(1-p)}\right\rceil .
$$
The asymptotic error exponent at fixed $N$ is exactly $-\log(1-p)$. Feedback cannot improve it. This leaves a finite-budget gap. For fixed target error the cost is $\Theta(e^{t_*})$ where Stirling gives $t_*=N/e+\log(2\pi N)/(2e)+o(1)$. For a compulsory shell of strength one use $B(1)$ in the lower bound in place of $B_*$. Here $m=e^{-1}/N!$, so $1-B(1)=\Theta(1/N!)$ and the lower bound grows factorially.

The states are orthogonal. The result limits the specified binary interrogations, even when the reference can be tuned arbitrarily. Number-dependent gates, collective interference and resolved outputs are different experiments.
