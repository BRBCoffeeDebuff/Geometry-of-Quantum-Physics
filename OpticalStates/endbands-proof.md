# 44Q · What two end bands determine

[Reader version](endbands.md) · [Screen](endbands-protocol.md) · [Checks](endbands-check.md)

## A class with a sharp answer

Take uniform preparations $x$ on the two-sphere. Given $x$, a classical unit vector $v$ has uniform azimuth about $x$ and projection $z=x\cdot v$ of density $g$ on $[0,1]$. A later direction $y$ gives yes for $v\cdot y>0$. Ties have probability zero. This is the rotationally symmetric, absolutely continuous hemisphere family with perfect matching. Singular conditional components in a covariant model have infinite information because the marginal of $v$ is uniform. Define $D(\theta)$ as the no probability for $\theta=\arccos(x\cdot y)$. Then $D(\pi-\theta)=1-D(\theta)$. Ask for $D(\theta)=\sin^2(\theta/2)$ on $0\le\theta\le\delta$ and the opposite band, with $0\le\delta\le\pi/2$. Angles in formulas are radians.

**Claim.** Put $a=\sin\delta$. The prescribed bands fix exactly $g(z)=2z$ almost everywhere on $0<z<a$ and the remaining mass $1-a^2$. The unique least-information density up to null sets is

$$
 g_a(z)=
 \begin{cases}2z&0<z<a,\\ 1+a&a<z<1.\end{cases}
$$

The minimum in bits is

$$
 I_a=1+\frac{a^2[\ln(2a)-1/2]+(1-a^2)\ln(1+a)}{\ln 2}
$$

with continuous endpoint interpretation. It is strictly smaller than $I_1$ whenever $a<1$.

### Which angles see which arrows?

For $0<\theta<\pi/2$ and $s=\sin\theta$, conditioning on azimuth gives
$$
 D(\theta)=\frac1\pi\int_0^s g(z)
 \arccos\left(\frac{z\cos\theta}{s\sqrt{1-z^2}}\right)dz .
$$
Only projections $z<s$ can cross. Differentiating the kernel where it is positive and using zero boundary value gives
$$
 \pi s D'(\theta)=\int_0^s\frac{z g(z)}{\sqrt{s^2-z^2}}dz.
$$
For an integrable density the identity holds almost everywhere. Indeed for each $z$ the angular kernel is the integral of its nonnegative derivative starting at $\arcsin z$. Interchange the nonnegative integrals first, so no differentiability of $g$ is required.

Put $t=s^2$. Then $A(t)=2\pi\sqrt{t}D'(\arcsin\sqrt t)$ equals $\int_0^t g(\sqrt u)/\sqrt{t-u}\,du$. For $w<a^2$,
$$
 \int_0^w\frac{A(t)}{\sqrt{w-t}}dt=\pi\int_0^w g(\sqrt u)du
$$
by interchanging the integrals and using $\int_u^w[(w-t)(t-u)]^{-1/2}dt=\pi$. This recovers the density almost everywhere in that interval. For the stipulated response $A(t)=\pi t$, giving $g(\sqrt u)=2\sqrt u$. Conversely any changes at $z>a$ preserving total mass are invisible in both calibrated bands. This is a local use of classical Abel inversion.

### Minimization and strict failure

The marginal of $v$ is uniform. The conditional density relative to the full uniform measure is $2g(z)$ in the forward hemisphere and zero behind. Thus $I=1+\int_0^1 g\log_2 g\,dz$. By strict convexity the unfixed part must be constant at its mean $(1-a^2)/(1-a)=1+a$ to minimize this quantity. Integration gives the formula. The cosine profile is nonconstant on every open interior interval, giving the strict saving. By [44L](bias-proof.md) no other type of classical record realizing the *full* qubit law can do better than $I_1$.

For $a<z<1$ the cumulative mass of $g_a$ exceeds that of the cosine law by $(1-z)(z-a)$. The crossing kernel is strictly decreasing on $(0,s)$ for $0<\theta<\pi/2$. It follows that the miss probability is strictly larger than the qubit value for every $\delta<\theta<\pi/2$. This also demonstrates the failure of a triangle inequality for $2\arcsin\sqrt{D}$. Split the longer arc into equal subarcs inside the calibrated range for $\delta>0$. Their distances sum to $\theta$ and the end distance is strictly larger. At $60^\circ$ and $\delta=15^\circ$ four short arcs suffice.

The jump in $g_a$ is dispensable for a counterexample. Perturb $2z$ by $\epsilon B'(z)$ where $B$ is a nonzero, nonnegative smooth bump compactly supported inside $(a,1)$. This preserves total mass and the two bands. For small positive $\epsilon$ the density stays positive on the support and can even remain strictly increasing there. The first variation of the information is $-\int B(z)/z\,dz$ in nats, strictly negative. Smoothness away from the original rim therefore does not rescue the principle.

## A bound for arbitrary classical records

Use the broader [44L model](bias-proof.md) with perfect matching and opposition for every input. Symmetrize the receiver against the antipodal question and add an independent uniform seed to make its answer deterministic as in 44L. This preserves the end-band probabilities, mutual information and endpoint conditions. The yes set $E_m$ of each new record has one element from each antipodal pair. For almost every record the posterior on $X$ is supported on $E_m$ by perfect matching. With $U_m$ the uniform probability conditioned on $E_m$, disintegration gives in bits
$$
 I(X;M)=1+E_M D_{\rm KL}(P_{X\mid M}\Vert U_M).
$$
Infinite information satisfies the bounds automatically.

Choose an integer $k\ge3$ with step $h=\pi/k\le\delta$. Given $X$, generate a uniformly random tangent direction and take one great-circle step of size $h$ to get the question. Under the reference law $M\sim P_M$, $X\sim U_M$, the miss probability $v$ is at least $1/k$. To see this, first start uniformly on the **whole** sphere for fixed $m$. A chain of $k$ steps along a common randomly oriented great circle reaches the antipode. At least one edge changes its label. All edges have the same distribution, so a random edge changes with probability at least $1/k$. Antipodal reversal makes this equal to the exit probability when starting uniformly in $E_m$. This is the [known fixed-step bound](endbands-protocol.md).

Under the actual posterior the miss probability is $p=\sin^2(h/2)<1/k$ for $k\ge3$. The inequality follows, for example, from $\sin t<t$ and $\pi^2<12$. Applying data processing to the miss indicator gives
$$
 I(X;M)\ge 1+D_{\rm bin}(p\Vert v)\ge 1+D_{\rm bin}(p\Vert 1/k),
$$
where $D_{\rm bin}$ is binary relative entropy in bits. This proof uses the calibrated probabilities pointwise at the tested angle. Equality almost everywhere only under independent uniform questions does not specify any single angular ring. One may instead choose almost any nearby step for which the calibration holds, provided a separate bound for that step is available.

### Noise and the shrinking-band limit

For an error bound $e<1/2$ on both calibrated bands including matching and opposition, the symmetrized match event has actual mass $m\ge1-e$ versus $1/2$ under $P_M\times\sigma$. Conditional on a match, the miss probability for the step is at most $b=(p+e)/(1-e)$. Apply the chain rule for relative entropy first to the match indicator, then to the conditional miss. Dropping the remaining nonnegative term gives
$$
 I\ge1-H_2(e)+(1-e)D_{\rm bin}(b\Vert1/k)\quad\text{if }b<1/k ,
$$
where $H_2$ is binary entropy. Otherwise retain just the first term. The conditioning here is an algebraic decomposition of the full law.

If one requires only an isotropic $D(\theta)=\theta^2/4+o(\theta^2)$ at zero plus the exact endpoints and reversal, the infimum over all classical records is **one bit and is not attained**. Indeed $I_a$ tends to one as $a$ decreases to zero and every positive width has the right local behavior. Exact information one forces the reference uniform conditional law for almost every record, hence $D(\pi/k)\ge1/k$ by the chain argument, incompatible with quadratic onset. Equivalently the strict binary bound applies at sufficiently large $k$ for each such table. The uniform hemisphere at $a=0$ has $D(\theta)=\theta/\pi$, by the area of a spherical lune, and fails the local test. The conclusion uses isotropy or a corresponding averaged small-angle condition. The sharp unrestricted cost for each **fixed positive** partial band remains open.
