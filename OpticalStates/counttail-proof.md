# Comparing two preparations at every resolution

[Reader](counttail.md) · [Checks](counttail-check.md) · [Literature and protocol](counttail-protocol.md)

## Sufficient information in the surface

Take the experiment of [56R](extralight-proof.md). The blank and pulse differ only by a deterministic mean of finite whitened norm $d$. This allows an arbitrary nonlinear function of preparation in the mean. Project the whitened observation onto the unit direction of the difference. After recentering, its distributions are $N(0,1)$ and $N(d,1)$. The orthogonal residual is independent and has the same distribution in both cases. For Gaussian fields the same statement uses the scalar Gaussian integral along the Cameron–Martin shift. For $d=0$ there is no information. A reader is a single conditional distribution from this observation to the displayed result. A private random variable can supply all unused coordinates.

In the harmonic model $d^2=4u$ with $u=A/a$, and a deterministic zero-edge change of Dirichlet cost $D$ adds $2D/a$. These are dimensionless squared separations. For the number comparison adopt the calibration that identifies $u$ with mean photon number. That calibration remains an assumption.

## Exact display limit

Let $0<\lambda_0<\lambda_1$, $T_i(k)=\Pr_{\lambda_i}(N\ge k)$ for Poisson $N$ and let $\Phi$ be the standard normal distribution function. The least separation allowing a single reader for $\min(N,K)$ on this pair, $K\ge1$, is

$$
 d_K=\max_{1\le k\le K}\big[\Phi^{-1}(T_1(k))-\Phi^{-1}(T_0(k))\big].
$$

At blank probability $x$ the largest possible pulse probability is $B_d(x)=\Phi(\Phi^{-1}(x)+d)$, by thresholding the normal observation from above. Apply this to each displayed upper tail. Conversely, Poisson likelihood ratios increase with count, and the final bin has the conditional average of the omitted ratios, at least as large as the preceding one. The optimum testing curve is the polygon through those tail vertices and the endpoints. Concavity of $B_d$ puts it above the polygon if it covers the vertices. Blackwell's [binary comparison theorem as stated in Theorem 2.10](counttail-protocol.md) then supplies one randomized reader for the whole display. The result concerns a fixed pair. It does not give a common reader over many pairs.

One can even cut the normal observation at the $K$ blank quantiles of the desired tails. The resulting experiment retains all vertices used above and has increasing interval likelihood ratios, so it still dominates the target. The [finite stochastic matrices](counttail-check.md) explicitly assign randomized reported counts to these intervals.

## Unlimited counts

Under blank the Gaussian likelihood ratio is $L=\exp(dZ-d^2/2)$. For any output, its likelihood ratio is the conditional expectation of $L$ given that output. Jensen's inequality bounds the log of the output's $r$th moment of this ratio by $r(r-1)d^2/2$ for all $r>1$. For the Poisson pair the corresponding log moment is

$$
 -r(\lambda_1-\lambda_0)+\lambda_0[(\lambda_1/\lambda_0)^r-1].
$$

It eventually exceeds that quadratic for every finite $d$. This argument also covers a mixture of shifts of uniformly bounded norm against the same blank, by one more use of Jensen. With zero background and positive signal, absolute continuity already rules out the first click. Identical means need only private randomness.

## Rate at large display limits

Holding both positive means fixed, the leading probability mass bounds each tail from below and multiplying that mass by $1/(1-\lambda_i/(k+1))$ bounds it from above once $k+1>\lambda_i$. Thus Stirling's formula gives

$$
 \log T_i(k)=-k\log k+k(1+\log\lambda_i)-\tfrac12\log(2\pi k)-\lambda_i+O(1/k).
$$

For $z_i=-\Phi^{-1}(T_i(k))$, the normal Mills inequalities give $z_i^2=-2\log T_i(k)+O(\log k)$ and $z_i\sim\sqrt{2k\log k}$. Divide $z_0^2-z_1^2$ by $z_0+z_1$. The vertex requirement is asymptotic to $\log(\lambda_1/\lambda_0)\sqrt{k/(2\log k)}$. Its running maximum has the same equivalent at $K$ by squeezing the tail between factors $1\pm\epsilon$ times this eventually increasing, diverging function. No monotonicity of individual vertices is needed.
