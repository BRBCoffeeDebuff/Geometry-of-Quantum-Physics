# 36S · A Gaussian average of quiet bits

[Reader's picture](ruler.md) · [Prior results](ruler-protocol.md) · [Tests](ruler-check.md)

## Scope and observable

Use only the **one-mode** representation already inferred from [calibrated threshold measurements](silent-proof.md#a-weak-tap-gives-the-local-inequality) and ordinary reference waves. The existence of a special input for multimode tests has yet to be decided. Write $Q_\rho(z)=\langle z|\rho|z\rangle$. Real displacements have the units fixed by $Q_0(x)=e^{-x^2}$. Keep the same pulse preparation independently of the chosen displacement. Assume an ideal displacement followed by an ideal blank detector in this plane.

Let $g>1$ be the amplitude gain along a chosen axis, with reciprocal gain on its conjugate. In a normal mode of an ideal driven transformation these gains are $e^{\pm s}$, but the test takes them from independent calibration. With $v=(g^4-1)/4$ choose $X$ normal with mean zero and variance $v$. Score a quiet bit at real setting $X$ and average over all launches. Define
$$
B=\mathbb E\, Q_\rho(X),\qquad \lambda=\frac{g^2-1}{g^2+1},\quad M=1-\lambda,\quad \Delta=M^2 .
$$
Then $B\le M$, with equality precisely for the pure stretched vacuum along this axis. If $F$ is its probability weight in $\rho$,
$$
1-F\le (M-B)/\Delta. \tag{1}
$$
Neither Gaussianity nor finite mean energy is required of $\rho$. A mixture of coherent inputs has the lower ceiling $(1+2v)^{-1/2}$ by averaging $e^{-(X-x)^2-y^2}$ and maximizing over a fixed offset $x+iy$. The ceiling is strict relative to $M$ for $g>1$ since $(g^2-1)^2>0$.

## A derivation from wave comparisons

Along the real line the coherent amplitudes have inner products $e^{-(x-y)^2/2}$. The squared modulus agrees with the exponential of the [temporal minimum](clock-proof.md) in calibrated units. Choosing the positive phase on this isotropic line is justified by the one-mode representation. Distances alone would not fix all phases for a general family of rays.

Let $\mu$ be the law of $X$. Define $A f=\int |x\rangle f(x)\,d\mu(x)$ from $L^2(\mu)$ into the one-mode space. Then the measured effect is $E=AA^\dagger$ and $B=\mathrm{Tr}(\rho E)$. The nonzero spectrum agrees with that of
$$
(K f)(x)= (A^\dagger A f)(x)=\int e^{-(x-y)^2/2} f(y)\,d\mu(y).
$$
Both operators are positive trace class of trace one since the averaged columns have unit squared norm. This is the standard Gaussian integral operator. Its spectrum here can be computed without selecting any basis of photon counts.

Take $f_0(x)=e^{-M x^2/2}$. Completing the square gives
$$
K(f_0 p)(x)= M f_0(x)\,\mathbb E\,p(\lambda x+\sqrt\lambda Z),\qquad Z\sim N(0,1).
$$
Indeed $(1+M+1/v)^{-1}=\lambda$ and $[1+v(1+M)]^{-1/2}=M$. For every polynomial of degree $n$ this action preserves degree with leading multiplier $M\lambda^n$. Triangularizing on nested finite spans gives those eigenvalues, once each. They sum to one, exhausting the trace. The top is simple and the gap to the second is $M-M\lambda=M^2$, giving (1). Mixtures of the top two eigenvectors attain the linear bound.

To identify the maximizing direction, the coherent column at real $x$ has entire function $e^{-x^2/2+xz}$. Integrating it against $f_0\,d\mu$ gives the normalized direction
$$
\psi_g(z)=(1-\lambda^2)^{1/4}e^{\lambda z^2/2}.
$$
Its quiet function is
$$
Q_g(x+iy)=\sqrt{1-\lambda^2}\exp[-(1-\lambda)x^2-(1+\lambda)y^2].
$$
It has $p_0=\sqrt{1-\lambda^2}<1$ and $p_1=0$. Thus equality in this **new** calibration implies the [source condition of 36R](missing-proof.md#claim) if independent copies can be supplied. At $g=1$ the Gaussian setting degenerates to zero, the unique optimizer is vacuum and the argument supplies no resource. As $g$ grows, the gap decreases as $4/g^4$ and high-fidelity calibration becomes expensive.

## Conventional calculation

With quadratures $a+a^\dagger$ and $(a-a^\dagger)/i$ of vacuum variance one, the effect $E$ is a normalized Gaussian mixture of ordinary waves with covariance $\mathrm{diag}(1+4v,1)=\mathrm{diag}(g^4,1)$. This equals $g^2 S_g S_g^\mathsf{T}$ with $S_g=\mathrm{diag}(g,1/g)$. By [thermal decomposition, Eqs. 44–49](https://arxiv.org/pdf/1110.3234#page=9), $E$ is a thermal state of mean $(g^2-1)/2$ transformed by the stretch. Its eigenweights are $M\lambda^n$. The top is the stretched vacuum. This also explains why we chose a fourth power in the reference variance. The variance is a design choice informed by the intended gain.

## Optional cancellation of an unknown center

Given **independent identical** copies of $\rho$, interfere them equally. Discard the sum port and apply the random-reference score to the difference port, obtaining $B_-$. Denote by $\sigma$ the mathematical inverse stretch of $\rho$. Applying the same real stretch on both modes commutes with their real balanced mixing. In these inverse coordinates let $p$ be the vacuum probability on the difference output. Equation (1) gives $1-p\le\epsilon=(M-B_-)/\Delta$.

We quantify proximity to a displaced stretched vacuum without assuming finite energy. Write $q=\max_z\langle z|\sigma|z\rangle$. A maximum exists by the [finite cutoff approximation](missing-proof.md#every-pure-noncoherent-one-mode-pulse-works). Use a common displacement to put it at zero, which leaves the difference unchanged. Then $\sigma_{00}=q$, $\sigma_{01}=0$. Two bounds suffice,
$$
p=2\int_{\mathbb C} Q_\sigma(z)^2\,\frac{d^2z}{\pi}\le 2q,\qquad
1-p\ge q(1-q). \tag{2}
$$
The first follows by integrating the sum output coherent projector, with difference vacuum, and changing coordinates by $\sqrt2$. The quantitative generalized Wehrl inequality already supplies stability for this functional. See [Theorem 3 and Remarks 4](https://arxiv.org/pdf/2307.14089#page=3). Here is a direct estimate with explicit constants for the measured score.

In the two-input coordinates a blank difference mode projects, at total occupation $n$, onto the single vector with entries $\sqrt{\binom n j/2^n}$ on $|j,n-j\rangle$. Put $r_n=\sigma_{nn}$. We lower bound the probability in its orthogonal complement for $\sigma\otimes\sigma$.

* At $n=1$ the antisymmetric vector has weight $q r_1$ since $\sigma_{01}=0$.
* At $n=2$ the complement weight is $2q r_2+r_1^2-(2q r_2+2|\sigma_{02}|^2+2r_1^2)/4$. Cross terms involving $|1,1\rangle$ vanish. Use $|\sigma_{02}|^2\le q r_2$ to get at least $q r_2$.
* At $n\ge3$ use the two orthogonal vectors obtained from $(\sqrt n|n,0\rangle-|n-1,1\rangle)/\sqrt{n+1}$ and its swap. Both are orthogonal to the binomial vector. Their combined weight is $2(nq r_n+r_{n-1}r_1)/(n+1)\ge q r_n$.

Sum the sectors to prove (2). All projections are bounded. For $0\le\epsilon<1$ it follows that
$$
1-q\le \min\{1,2\epsilon/(1-\epsilon)\}.
$$
In particular equality $B_-=M$ identifies precisely a displaced stretched vacuum. Conversely two copies of any such input cancel the common displacement and attain $M$. This version leaves the physical center undetermined. It must be calibrated before using the pulse in a centered filter.

## Failure cases and logical direction

A random common displacement applied to both inputs leaves the score exactly maximal while changing each marginal into a mixture. Even classical coordination defeats the inference about single-input purity. An offset chosen in response to the test setting can defeat the single-copy bound as well. At two offsets $\pm\sqrt v$ of equal probability, the effect has the symmetric and antisymmetric combinations of those coherent waves as eigenvectors with eigenvalues $(1\pm e^{-2v})/2$. Equal variance alone fails.

The argument certifies an empty-input **output state**, given a measured optimum. It does not determine a unique transformation of arbitrary signals. For example a programmable source that knows the requested mean can add that displacement to any fixed centered state. The pass law on ordinary waves selects the kernel and the experiment selects the weighting. No reason for actual saturation follows from the boundary minimum alone.
