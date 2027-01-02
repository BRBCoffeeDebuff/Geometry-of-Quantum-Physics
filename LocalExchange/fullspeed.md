# 70N · When long waves fix every visible frequency

[Index](README.md) · [Prior work and test design](fullspeed-protocol.md) · [Program](fullspeed.py) · [Data](fullspeed-data.csv) · [Interpolation](fullspeed-sums.csv) · [Differences](fullspeed-steps.csv) · [Random mixtures](fullspeed-random.csv) · [Trials](fullspeed-trials.csv) · [Replay](README.md#replay)

**A visible branch arriving at the fastest allowed speed does not settle what else is there.** A receiver might see sixty percent from a fast wave and forty percent from a slower one. Both waves can have zero frequency when the wavelength is infinite. To fix the whole response, look at the distribution of speeds seen at long wavelengths.

Under the precise conditions below, if **all the visible spectral weight** approaches the front speed there, the visible spectrum at every wavelength consists of just one frequency magnitude. We can remove the assumption of one oscillator in [70M](causalfront.md). In exchange we need positive normalized weights in a response which itself respects the signal cone, and a condition on the full long-wave signal.

![Three responses and a curvature deficit revealing coupling to another oscillator even when the first temporal curvature agrees](fullspeed.png)

## A result without analytic frequency branches

Use one line in wave-vector space, with signed angular wave number k. In more dimensions repeat in every direction. The measured, even, real response is
$$
 C_t(k)=\int_0^\infty\cos(t\omega)\,d\nu_k(\omega),
$$
where $\nu_k$ is any probability measure. Assume the inverse spatial Fourier transform of $C_t$ at each t is supported in $[-c|t|,c|t|]$, $c>0$. In higher dimensions projecting a compact ball onto a line gives this support. Use the continuous representative of the transform. We require as $k\to0$ through nonzero values that $\omega/|k|$ under $\nu_k$ tends in probability to c. Then
$$
 \nu_k=\delta_{c|k|}\qquad\text{for every k}.
$$
This concerns modes visible to that contact. [Earlier luminal bounds](fullspeed-protocol.md) already force a single analytic real dispersion branch with slope c to be linear in its disk of analyticity. Here we make no pole assumption, and impose positivity and a condition on the total response instead.

## The nonnegative sum that does the work

Fix $t>0$ and put $f(z)=C_t(\pi z/(ct))$. By the spatial support condition f is entire of exponential type at most $\pi$ and by positivity $|f|\le1$ on the real line. The long-wave condition gives $f(0)=1$ by continuity. The [even form of the classical interpolation formula](fullspeed-protocol.md) applied to f minus cosine yields
$$
 f(z)-\cos(\pi z)=\frac{2z\sin(\pi z)}{\pi}
 \sum_{n=1}^\infty\frac{d_n}{n^2-z^2},
 \qquad d_n=1-(-1)^nf(n)\in[0,2].
$$
At integers take the continuous limit. Evenness kills the linear interpolation term. Pairing the positive and negative nodes gives the displayed denominators. The series converges normally away from the nodes. In particular
$$
 D_t=1+\frac{C_t''(0)}{c^2t^2}
 =\frac4{\pi^2}\sum_{n\ge1}\frac{d_n}{n^2}\ge0 ,
$$
with derivatives in k. For an independent lower bound on the fall of the response, restrict $1-C_t(k)$ to the event $\left|\omega/|k|-c\right|\le\epsilon<c$. The integrand is nonnegative everywhere. On this event cosine decreases in the short interval of arguments near zero, so
$$
 \liminf_{k\to0}\frac{2(1-C_t(k))}{k^2}
 \ge t^2(c-\epsilon)^2.
$$
Send $\epsilon$ to zero. Thus $D_t=0$ and every $d_n=0$. Interpolation gives the exact cosine everywhere. Since this works for every time, uniqueness of Fourier transforms of the symmetrized measures proves the result. No interchange of frequency moments and derivatives was needed.

## Challenges to the assumptions

* **Gapless and a fast component.** The mixture $.6\cos(kt)+.4\cos(kt/2)$ in units c one respects the exact front. Its deficit is .3. A uniform range of speeds from zero to one gives a sinc with deficit $2/3$. Both are positive local responses.
* **A second moment alone.** Take two local fields in one space dimension with squared frequency matrix
$$
 H(k)=\begin{pmatrix} k^2&iak\\-iak&m^2+v^2k^2\end{pmatrix},
 \qquad m=2,\ a=1.2,\ v=.5.
$$
The determinant is $k^2(m^2-a^2+v^2k^2)$, so both squared frequencies are nonnegative. The principal parts are independent wave operators of speeds 1 and v. The first derivative coupling and mass preserve the unit cone: in an exterior energy integral include field squares as well as derivatives, bound the lower order terms by a constant times energy by Cauchy–Schwarz, and use the nonpositive outgoing boundary contribution on the shrinking exterior domain. Gronwall gives zero there for initially supported data. The first diagonal entry of $\cos(t\sqrt H)$ has positive spectral weights and exact second frequency moment $H_{11}=k^2$. But the low branch has speed $\sqrt{1-a^2/m^2}=.8$ and the high branch weight is $a^2k^2/m^4+O(k^4)$ from the two eigenvectors. Consequently $D_t=(a/m)^2[1-\operatorname{sinc}^2(mt/2)]$. A small weight at a high frequency spoils the inference from a moment. At $k=1,t=\pi$ the response is $-.60476$ instead of $-1$.
* **Loss of positivity.** The signed combination $\cos kt+k^2(\cos kt-\cos(kt/2))$ is cone supported, because multiplication by $k^2$ is a local derivative. Its signed rescaled spectrum tends to the fast line but the response reaches $-2$ at $k=1,t=\pi$. The bound on f fails.
* **Loss of locality.** One frequency $|k|\sqrt{1+k^2}$ has the required long-wave speed. The cosine at imaginary directions in the complex plane such as $k=R e^{i\pi/4}$ grows exponentially in $R^2$ at positive t, so it cannot have the required exponential type. A calibration division depending on k can also spread a local kernel. Establish locality after physical preparation and readout have been specified.

## What to measure

A programmable two-arm comparator can measure the real amplitude with bright probability $(1+C_t(k))/2$ by placing normalized coherent evolution on one arm and a reference on the other. Average orthogonal channels with the specified weights. At $k=1,t=\pi$ bright fractions are zero and .20 for the pure and mixed designs. With gain .8, absolute error .01 and every missed launch counted in the denominator, reject at 35 or more bright events in 500 trials. Worst binomial errors are below $9\times10^{-19}$ and $1.32\times10^{-8}$ for this pair. Verify timing, phase, weight and port response on independent preparations. This detects the chosen mixture. It cannot establish a limit at infinite wavelength.

[Checks](fullspeed.py), seed 70014, compare matrix evolution with spectral decomposition to $10^{-9}$, and decreasing finite differences with the exact curvature. Truncating after N terms gives curvature error at most $8/(\pi^2N)$ and match error at noninteger $|z|<N$ at most $4|z\sin\pi z|/[\pi N(1-z^2/N^2)]$. Tests cover 500 random mixtures, a continuous speed law and synthetic binomial batches to five standard errors. These are simulations. Standard wave or quantum evolution gives the same interferometer prediction. A local cosine response fixes the magnitudes. Selecting a common positive branch for the spherical overlap, plus matching its spectral weights to the same physical contact, remains a distinct step.
