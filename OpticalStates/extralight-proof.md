# Gaussian detection on a minimum surface and the information cost of departing from it

[Reader](extralight.md) · [Checks](extralight-check.md) · [Literature and protocol](extralight-protocol.md)

## Signal experiment

Use the stationary Gaussian field of [56Q](sheetstrength-proof.md) with common depth driving strength $q>0$. For comparison with the traveling current set $a=2q$ under the [42M calibration](reflection-proof.md). Choose $m$ positive temporal Fourier frequencies with both real components, so $d=2m$. In a unit-normalized real mode at frequency $k_i$ the edge variance is $a/(4k_i)$. The edge displacement $f_i$ has dimensionless coordinate $s_i=\sqrt{k_i/a}\,f_i$. The pulse action is $A=\sum k_i f_i^2=a\|s\|^2$. A general finite orthonormal set in this action metric gives the same whitened experiment.

The source adds $e^{-k_i|y|}f_i$ to the mean. The two half-sheets are independent given their common central section. Within either half the field minus the harmonic continuation of its **observed** edge has the same law for every input and is independent of that edge, by Gaussian regression. Access to the two halves thus adds no information about the source. This remains true with any number of untouched independent modes. Every fixed, possibly randomized classical reader reduces to a response $0\le w(z)\le1$ for quiet, with

$$
 Z\sim N(2s,I_d).
$$

No causal restriction, threshold rule or locality of the reader has been assumed. The source must not label the input by any additional variable. At any finite $s$, Gaussian translations are mutually absolutely continuous. A reader with zero false alarms then never fires.

## A finite test

For $s=\pm\sqrt u\,v$ with equal probabilities and a known unit vector $v$, the likelihood ratio to blank is $e^{-2u}\cosh(2\sqrt u\,v^\top Z)$. At allowed blank click probability $\delta$ the Neyman–Pearson rule clicks for $|v^\top Z|>b$, where $b=\Phi^{-1}(1-\delta/2)$. Writing $\bar\Phi$ for the standard normal upper tail, the best possible pulse rate is

$$
 L(\delta,u)=\bar\Phi(b-2\sqrt u)+\bar\Phi(b+2\sqrt u).
$$

The ordinary coherent-state counter gives $1-(1-\delta)e^{-\eta u}$ from Poisson thinning and independent background. The detector model and mode calibration are part of the comparison. These two phase choices already suffice to separate some parameter ranges.

## Extra linear information in the interior

Allow the source to add a deterministic profile $g_s$ linear in $s$, of zero trace on the central section and finite Dirichlet cost on both sides. Let the total cost **of the mean shift** be $2A+D(g_s)$ with $D$ the sum of the two squared-gradient integrals. The cross term vanishes by harmonicity and zero trace. This is not the cost of a typical rough realization, which may diverge.

For a zero-edge perturbation on either side, the normalized innovation shift has squared norm $\int_0^\infty |g'_i+k_i g_i|^2dy/q$, taking depth outward. Integration of the cross term gives zero by the boundary conditions and finite energy. Summing gives $D(g_s)/q$. Equivalently the independent Gaussian noise driving the mode has been shifted by $(g'_i+k_i g_i)/\sqrt q$. Projection onto the span of these finite-energy shifts and the edge gives a finite Gaussian experiment. The unused orthogonal components are independent. By a rotation of coordinates its informative part is

$$
 Z\sim N(2 H^{1/2}s,I_d),\qquad
 H\succeq I,\qquad D(g_s)=2a\,s^\top(H-I)s.
$$

Every such $H$ is attainable if the interior is free to encode a source signal, by taking an orthogonal family of smooth zero-edge profiles in the Dirichlet inner product and applying a square root of the excess quadratic form. For $H=hI$ the ratio of total two-sided cost to its harmonic minimum is $h$. For a single accessible half without the other extension the statistical experiment is unchanged when the extra signal is on that half, but the ratio to the **one-sided** baseline is $2h-1$.

## Exact off curve

Require $E_s[w(Z)]=c\exp(-\eta\|s\|^2)$ on any open neighborhood of zero, $0<c\le1$ and $0<\eta\le1$. Gaussian convolution of a bounded function is real analytic (dominated on compact complex shifts), so the equality holds everywhere. Let $M=I-\eta H^{-1}/2\succ0$. The unique candidate is

$$
 w(z)=\frac{c}{\sqrt{\det M}}\exp[-z^\top(M^{-1}-I)z/2] .
$$

Indeed $w$ times standard Gaussian density equals $c$ times the centered density with covariance $M$. Integrating the Gaussian shift likelihood gives the required exponent. Uniqueness follows from the moment generating function of the boundedly weighted Gaussian, or its characteristic function after analytic continuation. This is a response precisely when

$$
 c\le\sqrt{\det(I-\eta H^{-1}/2)}.
$$

At $H=I$ this reads $c\le(1-\eta/2)^m$. In one mode the classical sheet variables have exactly the variance of the vacuum Wigner representation in coherent-amplitude units. The bound then agrees with the [published Wigner threshold](extralight-protocol.md). A matching quiet probability is only one binary effect. It does not establish a whole counting law.

Let $\bar h$ be the mean eigenvalue of $H$, also the cost ratio averaged over uniform input directions. Strict concavity of $x\mapsto\log(1-\eta/(2x))$ for $x\ge1$ bounds the allowed $c$ by $(1-\eta/(2\bar h))^m$. Equality is attained by $H=\bar h I$. Thus the minimum of both the average and the worst-direction cost ratio is

$$
 h_*=\max\left(1,\frac{\eta}{2(1-c^{1/m})}\right).
$$

At $c=1$ no finite linear addition suffices. At $c=0$ the always-click reader suffices. At $\eta=0$ use a constant response. For $m=1,c=0.99,\eta=0.8$, $h_*=40$ and the required extra cost is $78A$. Matching only opposite displacements on one axis is a different, weaker requirement. Nonlinear source writing is not covered by the trace minimization.
