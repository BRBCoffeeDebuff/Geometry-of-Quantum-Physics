# Uniqueness at imperfect contrast and strict excess for one trine

[Reader](blurredglobe.md) · [Checks](blurredglobe-check.md) · [Literature and protocol](blurredglobe-protocol.md)

### Exact setting

Take uniform probability $\sigma$ on $S^2$. A preparation $x$ makes a record $M$ with all shared side information before the independent choice of the reader. Readers may be randomized and may depend on their full measurement context. Use standard Borel spaces and measurable kernels as in [44L](bias-proof.md). Require the entire binary table $q_\gamma(x,y)=(1+\gamma x\cdot y)/2$ with $0<\gamma<1$. We also allow one fixed trine $p_i(x)=(1+v x\cdot n_i)/3$ with unit marks separated by 120 degrees. The cost is mutual information with a uniform input in nats. Almost-everywhere equality of the prescribed rates suffices for the lower bounds.

Write $a=2\gamma$, $H(t)=\sqrt{b^2+a^2t^2}$, $f(t)=H(t)+at$, where $b>0$ gives $EH(z)=1$ for $z$ uniform on $[-1,1]$. By [44N](contrastcost-proof.md) the minimum for the binary table alone is $I_\gamma=E f(z)\ln f(z)$. It is achieved by a direction $u$ of density $f(x\cdot u)$ relative to $\sigma$, read by hemispheres. We will show that **every** minimizer has the same capabilities for additional readers, up to null sets.

### 1. The equality conditions force the direction

Put $D=\sqrt{a^2+b^2}$, $r=a/D$. In the entropy bound [44L §2](bias-proof.md) use the bounded kernel of [44N](contrastcost-proof.md),

$$
 K(t)=2\left[\frac{rt}{1-r^2t^2}+\operatorname{artanh}(rt)\right].
$$

The normalized exponential of its hemisphere potential is exactly $f$. At the minimum both the expected rearrangement loss and the relative entropy of the rearranged posterior against $f$ vanish. Thus almost surely the posterior density $p_m$ is equimeasurable with $f(x\cdot e)$ for any pole $e$. Moreover $K(t)-4rt$ is odd and increasing by its power series. Applying the rearrangement bound separately to this remainder and the linear term forces equality also for the linear term. The complementary symmetrization in 44L preserves that term even before averaging over records.

Let $s_m(y)$ be the original binary response. The linear score without the factor $4r$ is $A_m\cdot B_m$ where

$$
 A_m=\int x p_m(x)d\sigma(x),\qquad B_m=\int y s_m(y)d\sigma(y).
$$

We have $\|A_m\|\le E z f(z)=a/3$ by equimeasurability and $\|B_m\|\le1/4$ since $0\le s_m\le1$. The rearranged score is their product bound, so both maxima must hold with the same pole $u_m=A_m/\|A_m\|$. The maximum of the integral of a linear coordinate over a set of fixed area is uniquely attained up to null sets by a cap, since the level circles have zero area. Apply this to each superlevel set in the layer-cake integral of $p_m$, with equality for almost every level. For the response, maximize pointwise. Hence

$$
 p_m(x)=f(x\cdot u_m),\qquad s_m(y)=1_{\{y\cdot u_m>0\}}
$$

almost everywhere. No smoothness of the actual record or deterministic response was assumed.

### 2. Why smoothing preserves every even harmonic

Let $P_l$ denote the ordinary Legendre polynomial normalized at 1. For $k\ge1$ write $M_{jk}=E(1-z^2)^j P_{2k}(z)$. Orthogonality gives zero for $j<k$, and comparison of leading terms gives

$$
 M_{kk}=\frac{(-1)^k 2^{2k}}{(4k+1){4k\choose 2k}}.
$$

For $j>k$ apply the self-adjoint Legendre operator $Lw=((1-z^2)w')'$ to $(1-z^2)^j$ and integrate against $P_{2k}$. The boundary terms vanish, giving

$$
 [2j(2j+1)-2k(2k+1)]M_{jk}=4j^2 M_{j-1,k}.
$$

All nonzero terms have the same sign. Expand $H=D\sqrt{1-r^2(1-z^2)}=D[1-\sum_{j\ge1} c_j r^{2j}(1-z^2)^j]$, where every $c_j>0$. The series converges uniformly since $r<1$. Thus $E H(z)P_{2k}(z)$ is nonzero, of sign $(-1)^{k+1}$, for **every** $k\ge1$.

### 3. Marginal law and all further readers

Let $\mu$ be the law of $u_m$. Averaging the binary rates over the input gives hemisphere mass $1/2$ for almost every pole. This kills every odd spherical harmonic of $\mu$. In fact the hemisphere multiplier for degree $2k+1$ is proportional to
$$
 \int_0^1 P_{2k+1}(t)dt
 =\frac{P_{2k}(0)-P_{2k+2}(0)}{4k+3}\ne0.
$$
The input marginal gives $\int f(x\cdot u)d\mu(u)=1$, killing every nonconstant even harmonic by §2. These uses of the Funk–Hecke formula also apply to measures by integrating first against the test harmonic with respect to $\sigma$, then using Fubini. Spherical polynomials are dense in continuous functions. Hence $\mu=\sigma$.

The posterior depends only on $u_m$. Conditioning any extra reader on that direction gives probabilities $h_i(u)$, and rates $\int h_i(u) f(x\cdot u)d\sigma(u)$. For rates affine in $x$ with intercepts $w_i$, the even part of each $h_i$ must equal $w_i$ by §2. Indeed averaging the rate over $x$ fixes its constant coefficient and all other even coefficients vanish. Thus
$$
 h_i=w_i+g_i,\qquad g_i\ \text{odd},\quad |g_i|\le w_i,\quad \sum_i g_i=0,
 \qquad \text{slope}_i=2\gamma\int u g_i(u)d\sigma(u).
$$
Conversely these conditions give valid probabilities for $w_i\ge0$, $\sum_i w_i=1$. All slopes are precisely $\gamma$ times the [57L set](shadowmedian-proof.md). The induced rates are continuous, so almost-everywhere agreement extends to the full sphere for the reduced reader.

By [57M](fourforces-proof.md) and [57N](tworules-proof.md), **every finite qubit analyzer** with its original weights and slopes multiplied by $v$ is feasible when $0\le v\le\gamma\sqrt3/2$. The [single trine](sixtrine-proof.md) rules out a larger universal $v$.

### 4. A sequence of richer records cannot approach the minimum

Fix one trine and $v>\gamma\sqrt3/2$. Nonattainment alone would leave an infimum loophole. Represent a record value by its triple of posterior probability $\pi$ on the sphere, response measure $\nu(dy)=s(y)d\sigma(y)$ with $0\le\nu\le\sigma$, and trine probability vector $h$ in the closed simplex. These form a compact metrizable product using weak convergence of measures. Laws $\lambda$ on that product are compact too. Every exact model induces a law satisfying

$$
 E_\lambda \pi=\sigma,\qquad
 E_\lambda(\pi\otimes\nu)=q_\gamma\,(\sigma\otimes\sigma),\qquad
 E_\lambda(h_i\pi)=p_i\,\sigma .
$$

These constraints are closed by testing against continuous functions, using uniform approximation by finite sums of products on the double sphere. Conversely $\lambda(dm)\pi_m(dx)$ disintegrates into an allowed classical record given $x$. A jointly measurable version of the binary response is the Radon–Nikodym derivative of $\lambda(dm)\nu_m(dy)$ against $\lambda\otimes\sigma$, valued in $[0,1]$ up to null sets. This construction needs only almost-everywhere constraints.

The cost $E_\lambda D_{\rm KL}(\pi\Vert\sigma)$ is lower semicontinuous. The inner functional is the supremum over continuous $F$ of $\int F\,d\pi-\ln\int e^F d\sigma$, and is nonnegative, so apply the weak convergence lower bound to its expectation. Any sequence with costs tending to $I_\gamma$ would have a limit attaining it, by the binary lower bound. This contradicts §3. Therefore the infimum is strictly larger, in particular at $v=\gamma$.

This argument supplies no magnitude of the excess. At $\gamma=0$ input-independent responses solve the common zero-contrast task. At $\gamma=1$ the bounded-kernel proof no longer applies directly. See [57O](extrarecord-proof.md) for a quantitative obstruction there. No information cost here is an action, a duration or a premise about what a photon stores.
