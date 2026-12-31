# An exact optical bound from a binary speed limit and a logistic mixture

[Guide](softturn.md) · [Earlier equations and literature](softturn-protocol.md) · [Tests](softturn-check.md)

## Geometry and hypotheses

Hold the temporal waveform fixed. On the [boundary action norm](clock-proof.md) a real passive splitter maps the unit vector $f$ to $(f\sin\theta,f\cos\theta)$, $0\le\theta\le\pi/2$. Its derivative has unit norm. Write $x=\sin^2\theta$. This is a distance along a family of **settings**, not a light travel time.

Given a common record $Z$ independent of the setting, let $p(\theta,Z)$ be the probability that the left lamp fires and $q(\theta,Z)$ the probability that the right lamp stays quiet. Conditional on $Z$ the two bits are independent. This also covers paired instructions by putting their pair in $Z$. No bound on their mutual information here. We may **not** silently absorb further private random seeds into $Z$ without checking the next premise.

Set $a=\arcsin\sqrt p$, $b=\arcsin\sqrt q$. These are the angles of the unit square-root probability vectors. Replacing silence with firing reflects the angle and preserves speed. Assume the angles are absolutely continuous almost surely and
$$
 K(\theta)=\tfrac12\mathbb E[(a')^2+(b')^2]\le K<\infty
$$
almost everywhere. The prime means derivative with respect to $\theta$. In the interior this squared speed is one quarter of binary Fisher information. This is a bound on **conditional** responses including a specified division of shared and private noise. It is an extra dimensionless calibration, not a consequence of the wave norm.

## An observable inequality for arbitrary marginals

Let $L,R$ be binary click indicators. Define $m=\mathbb E[(1+L-R)/2]$ and $e=\Pr(L=R)$, the unconditional probability of both or neither. With $v(t)=t(1-t)$, conditional independence gives
$$
 e=\mathbb E[v(p)+v(q)+(p-q)^2].
$$
The speed bound permits integration and differentiation of the mean by absolute continuity and Fubini. Since $p'=2\sqrt{v(p)}a'$ and similarly for $q$,
$$
 |m'|^2=
 \left|\mathbb E[\sqrt{v(p)}a'+\sqrt{v(q)}b']\right|^2
 \le 2K(\theta)\mathbb E[v(p)+v(q)]\le 2K e . \tag{1}
$$
This is an application of the [known speed and fluctuation inequality](softturn-protocol.md). On any interval of width $w$, integrate and apply Cauchy–Schwarz again,
$$
 |\Delta m|^2\le 2\,\overline K\, w^2\,\overline e ,\qquad
 \overline K=w^{-1}\int K(\theta)\,d\theta,\quad
 \overline e=w^{-1}\int e(\theta)\,d\theta . \tag{2}
$$
Thus two endpoint means and one uniformly randomized measurement group bound an **interval average** of the required cost. This version needs no assumed sinusoidal single rates. Exact exclusion of both kinds of equal record over the interval forces $m$ constant at finite cost. Perfectly anticorrelated thresholds break absolute continuity, even though their pointwise derivatives vanish away from the jumps.

## Exact curve with calibrated individual rates

Assume $\mathbb E p=\mathbb E q=x$ at every setting. Then
$$
 e(\theta)\ge \frac{2x(1-x)}K,\qquad
 \Pr(00)=\Pr(11)\ge\frac{x(1-x)}K . \tag{3}
$$
The equal probabilities follow from the sum of the marginals being one. Inequality (1) initially holds almost everywhere, but $e$ is continuous by bounded convergence. Also $\mathbb E[v(p)+v(q)]\le2v(x)$ implies $K\ge1$. At one, $p=q=x$ and independent decisions attain (3).

**Construction for $K>1$.** Put $\phi=1/K$ and $\sigma(z)=1/(1+e^{-z})$. Let $B$ be a single shared shift of density
$$
 \rho_\phi(B)=\frac{\sin(\pi\phi)}{2\pi[\cosh(\phi B)+\cos(\pi\phi)]}.
$$
Set $p=q=\sigma(K\log(x/(1-x))+B)$ and use two independent private uniforms to make the actual decisions (the second bit is complemented). Both endpoints extend continuously and the conditional angles are absolutely continuous. Each lamp knows its own power and can infer the complementary one on a full split.

[Wang and Louis's bridge identity and the cited Proposition 1](softturn-protocol.md) give $\mathbb E p=x$ and $\mathbb E v(p)=v(x)/K$. For an independent derivation, take $W=e^B=S_1/S_2$ where $S_i$ are independent positive stable variables with Laplace transform $\exp(-t^\phi)$. [James, Eq. (1.1)](https://arxiv.org/pdf/0708.0618#page=2) gives this density after the log change. For $z>0$, by the integral of a nonnegative exponential,
$$
 \mathbb E\frac{1}{1+zW}
 =\int_0^\infty\mathbb E[S_2 e^{-tS_2}]\mathbb E[e^{-tzS_1}]\,dt
 =\int_0^\infty\phi t^{\phi-1}e^{-(1+z^\phi)t^\phi}\,dt
 =\frac{1}{1+z^\phi}.
$$
Take $z=(x/(1-x))^K$. Differentiating the mean with respect to the log odds of $x$ gives $K\mathbb E v(p)=v(x)$. This derivative is bounded for fixed $K$. Thus $a'=b'=K\sqrt{v(p)/v(x)}$, the squared-speed average is exactly $K$, and the actual equal-bit rate is $2v(x)/K$.

**Necessity for equality throughout the scan.** In the open interval $x'>0$. Equality in (1) forces $p=q$ almost everywhere, use of the full budget and proportionality in the joint Cauchy inequality with coefficient $m'/\mathbb E[v(p)+v(q)]=K/\sqrt{v(x)}$. Fubini and continuity then give a common conditional curve satisfying
$$
 p'=K\,\frac{x'}{v(x)}\,p(1-p).
$$
On compact interior intervals uniqueness holds even for initial values 0 and 1. Constant exceptional curves are excluded almost surely by the endpoint means and continuity. Integrating gives exactly the shifted logistic form. The mean curve determines $\mathbb E[(1+zW)^{-1}]$ for every positive $z$. This determines the probability law on $W>0$ uniquely, for instance by expanding around $z=1$ to recover all moments weighted by $1/(1+W)$ in the compact variable $W/(1+W)$. The weight is positive at every finite $W$. Thus the distribution of the effective shift is forced. This does not uniquely determine the physical mechanism.

An additional cost is hidden here. In the separated-record version with probabilities functions of the respective records alone, equality makes $B$ recoverable from either record at balance. For $K>1$ it is non-atomic. Partition it into any number of equal-probability bins and use data processing. Exact attainment over all settings therefore needs infinite mutual information in that version. This differs from the [finite-record problem](quietshare-proof.md).

## What can supply or defeat the speed bound?

A separately justified example uses a conditional product of coherent fields of known mean total occupation $N_Z$, splitting amplitudes as above, with no side channel for the setting. Arbitrary fixed binary effects on each field plus local ancillas have square-root probability overlap at least the modulus of the pure input overlap. This follows by applying Cauchy to the two effects and summing. The coherent overlap has modulus $\exp(-|\Delta\alpha|^2/2)$. Thus $|a'|\le\sqrt{N_Z}|\cos\theta|$, $|b'|\le\sqrt{N_Z}|\sin\theta|$, and $K(\theta)\le\mathbb E N_Z/2$. The same conclusion follows from the calibrated [coherent comparison](clock-proof.md) **if** that overlap controls each detector's probability distinguishability. It uses an action calibration, a fixed measurement and a conditional product input. A single delocalized quantum is outside the product premise.

Knowing even the complete observed table cannot give a model-independent upper bound on hidden speed. Begin with $p=q=x$ and add an unobserved fair sign to the left response, $p=x\pm x(1-x)\sin(n\theta)/2$. It remains in range. The entire two-bit table after averaging is unchanged since $q$ stays fixed. Conditional speeds grow without bound on interior intervals as $n$ grows. Conversely a truly joint rule can draw one bit of probability $x$ and always give the opposite result to the other counter. Its simple marginals do not imply conditional independence at fixed smooth responses. These are distinct ways to escape the bound.
