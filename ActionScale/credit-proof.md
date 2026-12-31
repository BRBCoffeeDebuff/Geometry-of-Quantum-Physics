# 33H · Causal factorization and an unattained minimum

[Physical example](credit.md) · [Sources and scope](credit-protocol.md) · [Boundary norm](boundary-proof.md)

## The sharp bound

Use a real traveling field $v$ in square-root power units. It vanishes before 0 and is bounded on the prescribed past $[0,T]$. A future may be arbitrarily long. Require the full $v\in L^1\cap L^2$, $\int v=0$ and finite action $\mathcal A=\int|\hat v(\omega)|^2/|\omega|\,d\omega/(2\pi)$, using the Fourier convention of 33G. These allow unlimited but finite total energy on each individual completion. Define

$$
(Ih)(t)=\frac1{\sqrt\pi}\int_0^t\frac{h(s)}{\sqrt{t-s}}\,ds,\qquad q=Iv,\qquad
C(T)=\int_0^T q(t)^2\,dt .
$$

Here $q$ is a filtered field, unrelated to port fractions in Note 12. $q^2$ has units of energy, hence $C$ has units of action. For the fixed past,

$$
\boxed{\inf_{\rm admissible\ futures}\mathcal A=C(T).}
$$

Equality is attained with a finite-energy continuation **if and only if $q(T)=0$**. An irrevocable nonnegative cumulative assignment depending only on the past and never exceeding the total under any admissible continuation is bounded above by $C(T)$. Conversely $C$ itself is causal and nondecreasing, and tends to the complete action. This is a maximality statement among all such assignments, including nonlinear ones. A real material detector need not implement it.

### Step 1. A causal square root of the weight

Damp the convolution kernel by $e^{-\eta t}$ on $t>0$. The [gamma integral](credit-protocol.md) gives multiplier $(\eta+i\omega)^{-1/2}$ on the branch positive at positive real argument. Its squared magnitude is at most $1/|\omega|$. Dominated convergence in the squared Fourier norm, followed by Plancherel, gives the $L^2$ limit with multiplier $(i\omega)^{-1/2}$. On every bounded time interval the kernels converge also in $L^1$ and give the stated causal convolution. Consequently $\mathcal A=\int_0^\infty q^2$. No future can reduce its already accumulated part.

The phases of this multiplier are $\mp\pi/4$ at the two frequency signs. This is one real filter, not the joint positive-frequency quadrature flux in [33G's optics reference](https://arxiv.org/pdf/1810.06932). The time-reversed kernel has the same full norm but uses future data. Only the causal version is used for the deadline.

### Step 2. Invert the desired output after the deadline

The convolution identity $I^2 h(t)=\int_0^t h(s)ds$ follows from $\int_s^t[(t-r)(r-s)]^{-1/2}dr=\pi$. It holds on every finite interval by absolute integration. Thus an output $Q$ starting at zero determines the only candidate input $v_Q=(IQ)'$. Conversely if $IQ$ is locally absolutely continuous, starts at zero and has derivative $v_Q$, then $I(Iv_Q-Q)=0$. Applying $I$ again gives $Iv_Q=Q$ almost everywhere.

Set $Q=q$ through $T$. First try $Q=0$ thereafter. For $x>0$ the required future input is

$$
v_*(T+x)=-\frac1{2\sqrt\pi}\int_0^T
\frac{q(s)}{(T+x-s)^{3/2}}\,ds
=-\frac{q(T)}{\sqrt{\pi x}}+O(1+|\log x|)\quad(x\downarrow0).
$$

Indeed bounded $v$ makes $q$ Hölder continuous of exponent $1/2$ on the past. Splitting the defining integral at two nearby times and integrating the kernel difference bounds the increment by $4\|v\|_\infty\sqrt{|h|/\pi}$. Subtracting $q(T)$ in the last integral then leaves at most a constant times $\int_0^T z^{1/2}(x+z)^{-3/2}dz=O(1+|\log x|)$. The constant part integrates explicitly. At infinity $v_*=O(x^{-3/2})$. $IQ$ is continuous across $T$ since $Q$ is bounded, and the displayed derivative is locally integrable, giving absolute continuity across the join. Its limit at infinity is zero since $Q$ has compact support. Hence the input has zero total integral.

The singularity has finite integral but its square is integrable precisely when $q(T)=0$. If the endpoint vanishes, this construction realizes the bound. Otherwise any attaining completion would need exactly this output, and the unique input has infinite energy. This proves nonattainment. The trivial zero-duration case uses zero continuation.

### Step 3. Approach the bound with admissible waves

For $\epsilon>0$ taper $Q$ linearly from $q(T)$ to zero on $[T,T+\epsilon]$ and leave it zero later. The new inverse adds

$$
\frac{q(T)}{\sqrt{\pi x}}-\frac{2q(T)}{\epsilon\sqrt\pi}
\left(\sqrt{x}-\sqrt{(x-\epsilon)_+}\right)
$$

to $v_*(T+x)$. The nonintegrable square at the join cancels, the remaining logarithm is square integrable and the tail is again $O(x^{-3/2})$ for each fixed taper. The same continuity argument proves $L^1$ membership and zero total area. Since $Iv_Q=Q$ has compact support in $L^2$, $v_Q$ has finite action. To see this last implication without assuming the conclusion, take the Laplace transforms on $\eta+i\omega$ for $\eta>0$, use $\mathcal L Q=(\eta+i\omega)^{-1/2}\mathcal L v_Q$, then take the pointwise boundary values at nonzero frequency using $L^1$ membership of both. Plancherel gives

$$
\mathcal A(v_Q)=C(T)+q(T)^2\epsilon/3 .
$$

This proves sharpness. The taper family's future energy for nonzero endpoint is $q(T)^2\log(1/\epsilon)/\pi+O(1)$ in the chosen time units. On $0<x<\epsilon$ the smoothed square has bounded integral. On $\epsilon<x<x_0$ the correction to the leading inverse square root is bounded by $O(1+|\log x|+\epsilon x^{-3/2})$ after rationalizing the difference of square roots. Its square and cross term with $x^{-1/2}$ have bounded integrals there. The fixed exterior interval $x\ge x_0>0$ has uniformly bounded energy for small $\epsilon$. More generally approaching the infimum with a uniformly bounded energy sequence would give a weakly convergent subsequence in $L^2$. Boundedness of $I$ on every finite interval would force its limit to generate the unique zero-tail output. That contradicts the singularity when $q(T)\ne0$.

## The example and independent optimization

For the bipolar field,
$q(t)=2(\sqrt{t_+}-2\sqrt{(t-1)_+}+\sqrt{(t-2)_+})/\sqrt\pi$.
The first internal zero is $4/3$. At $T=2$ direct integration gives

$$
C(2)=\frac{4}{\pi}\left(4-3\sqrt2+\frac12\operatorname{arcosh}3\right)=.8132599867\ldots
$$

The integral of each pair of square roots uses the primitive of $\sqrt{x(x+d)}$. Compare [quadrature and analytic values](credit-check.csv) including a held-out three-level field, and the [energy table](credit-energy.csv) with a separate forward integration of the constructed future. The zero-endpoint control at $4/3$ has a finite future energy of .11933 in this model. At time 2 shrinking the taper makes the energy diverge with log coefficient .13907. These integrations meet the $10^{-7}$ tolerance.

The [finite optimizer](credit.py) never uses $C$ as an objective. For each past divide an appended interval into constant cells, impose vanishing total signed area and minimize the full logarithmic quadratic form from [33G](boundary-proof.md). The kernel for two cells is the alternating corner sum of $F(x)=x^2(\log|x|/2-3/4)/\pi$, $F(0)=0$. Its mixed derivative with respect to the two cell coordinates is $-\log|x|/\pi$ for their difference $x$. On the zero-area subspace the form is positive definite by the Fourier norm. A linear system with one Lagrange multiplier gives the unique finite optimum. The discrete value is an upper bound on the unrestricted infimum. There is no issue of sampling confidence.

At deadline 2 and eight cells per time unit the optimum decreases from .84742 at length 2 to .82189 at length 32. Refining that length to 32 cells per unit yields .81769, within .545% of the unrestricted answer. [All finite values](credit-grid.csv) respect the lower bound within $10^{-7}$. Use the [actual piecewise continuation](credit-continuation.csv) for the [primary comparison](credit-rejection.csv). Its normalized reduction is .07348. If both readings have absolute errors no greater than .005 in isolated-action units, the worst measured reduction .06348 exceeds .01. By contrast a [single scaled replica](credit-test.csv) optimized over amplitude at time 2 has a true reduction .01751 and a worst reduction .00751, which misses that threshold. The deterministic decision presupposes the entire acquisition including bandwidth, finite time tails and normalization meets the stated tolerance. Require a calibrated upper bound on the completed action. Unmeasured spectral weight cannot be set to zero.

## What the allowed futures mean

A hard band limit makes the exact noiseless past on an open interval determine an analytic trace. It is inconsistent with the prescribed nonzero wave starting at a finite time. Bounded time resolution, an upper bound on total available future energy, compact support of fixed duration, restrictions on phase, and a known emission schedule are different continuation problems. The present ceiling is safe but need not be sharp in a smaller class. Unlimited ideal response near zero frequency is particularly demanding. The procedure does not claim a noiseless quantum measurement of a waveform on a single trial.

The real-time optical recovery principle and the causal half integral are [prior ingredients](credit-protocol.md). The application to this action and the endpoint analysis give a continuous guarantee on the complete waveform. An ensemble mean in units of a supplied action constant cannot certify an individual payment.
