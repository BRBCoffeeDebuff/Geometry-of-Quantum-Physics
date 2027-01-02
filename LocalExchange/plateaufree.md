# 87R · No plateau in the total

[Index](README.md) · [Prior work and test design](plateaufree-protocol.md) · [Program](plateaufree.py) · [Data](plateaufree-data.csv) · [Growth tests](plateaufree-trials.csv) · [Pairs](plateaufree-pairs.csv) · [Replay](README.md#replay)

**There is no fixed total at any positive finite sweep duration in this ensemble.** Even adding up all the detector readings cannot hide the variation. For continuously distributed shares with a density, the total has a density too. This permits very sharp peaks and says nothing about how many distinct readings a digital meter will display.

![A mathematical check on the left, and two distinct physical sequences on the right](plateaufree.png)

For 70/30 gains at $T=8$, changing the initial share from .10 to .70 changed the central fraction from .05329 to .00306. But .699 versus .70 differed by just $1.90\times10^{-7}$. Treating that last pair as identical is reasonable at .001 precision. Inferring an exact plateau from it would be a mistake.

## Ruling out the remaining plateau

Use the fixed real sweep and any of the one-dimensional slices in [87Q](nonzero.md). Let $F(w)=U_{00}$, where $w$ is the selected branch frequency. We know $F$ is holomorphic away from finitely many excluded points and is not identically zero. Suppose $|F|=C>0$ on a physical interval. Then

$$
 F(w)\overline{F(\bar w)}=C^2
$$

by the identity theorem. Thus $F$ is zero-free outside a sufficiently large disk. The real harmonic function $u(w)=\log(|F(w)|/C)$ there has $u(\bar w)=-u(w)$. Since only the selected frequency grows at infinity, the propagator norm is at most $\exp(K+T|w|)$ by the integral equation. The reflection identity makes the resulting upper bound on $u$ two-sided.

Here is the needed piece of the [planar harmonic expansion](plateaufree-protocol.md). On a circle of radius $r$ oddness leaves only sine modes. Integrating the polar Laplace equation against $\sin(k\phi)$ gives

$$
 r^2 u_k''+r u_k'-k^2 u_k=0,\qquad u_k=A_k r^k+B_k r^{-k},\quad k\ge1 .
$$

Linear growth kills $A_k$ for $k\ge2$. On a fixed large circle of radius $R$, the remaining coefficients $B_k R^{-k}$ are bounded. The decreasing tail at $r>2R$ is therefore $O(1/r)$ by a geometric sum. No logarithmic mode survives oddness. In particular

$$
 u(i\lambda/T)=A_1\lambda/T+O(1/\lambda).
$$

Yet the two ends of the prescribed link gave $F(i\lambda/T)=e^\lambda(4c^2\lambda^{-6}+O(\lambda^{-7}))$ with $c\ne0$ in 87Q. This requires

$$
 u(i\lambda/T)=\lambda-6\log\lambda+\log(|4c^2|/C)+O(1/\lambda).
$$

Even matching the linear coefficient cannot account for the logarithm. This contradiction rules out constant positive center intensity. The argument does not assume that the propagator is entire across the excluded poles, or that a global complex logarithm exists.

## Consequences for the instrument

On every such slice the central intensity is real analytic and nonconstant. As in [87Q](nonzero.md), covering its regular points by intervals with smooth inverses and integrating over the other inputs proves absolute continuity for any share density. Hence the first total $q=1-|F|^2$ also has a density. At a common half-turn, every fixed later total $Y_j=\sin\theta\sin((4j+1)\theta)$ is a nonconstant polynomial in $q=\sin^2\theta$ by multiple-angle expansion. Its values at 0 and 1 are 0 and 1. The same inverse-interval argument applies. The whole list still lies on a single curve. Having continuous marginals does not make the readings independent.

To test a constant central fraction, calibrate a central power tap against the initial wave with fixed gain settings and drive two known share preparations. Under firm .001 bounds per fraction, including input and tap errors, reject the common-value hypothesis on a difference exceeding .002. A single complete pair suffices for the primary predicted gap .05023. For statistical coverage split .05 across readings in all five planned pairs. Keep misses and saturation as intervals. The near pair fails this resolution test. A measured equality within tolerance constrains only the tested settings. Ordinary wave evolution already predicts these differences. Photon counting would require a different observation model.

## Checks

Run **python3 -B LocalExchange/plateaufree.py**, with [the continued solver](nonzero.py). For $\ell(\lambda)=\log |F(i\lambda/T)|$ the combination $[\ell(4\lambda)-3\ell(2\lambda)+2\ell(\lambda)]/\log 2$ cancels a linear term and a constant and returns the coefficient of $-\log\lambda$ asymptotically. At largest argument 1,024 it gave 5.988 to 5.995 across the three sizes, with tolerance refinement below $3.3\times10^{-11}$. A pure delay $.4e^{-iTw}$ gives zero. A nonvanishing constant link gives about 1.994, consistent with power 2 from one inverse power at each endpoint.

Physical records use a separate real-axis RK45 integration and direct repeated matrix multiplication. The program checks all twelve totals against the trigonometric reduction to $10^{-7}$ on every specified input. The continuation is only a proof check. No imaginary-frequency measurement is proposed. The next question is how many independent **continuous coordinates** the simultaneous detector readings can resolve.
