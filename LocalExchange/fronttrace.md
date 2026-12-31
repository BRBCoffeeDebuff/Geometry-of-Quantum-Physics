# 70J · What an expanding sphere can tell us

[Index](README.md) · [Prior work and test design](fronttrace-protocol.md) · [Program](fronttrace.py) · [Data](fronttrace-data.csv) · [Grid](fronttrace-grid.csv) · [Random spectra](fronttrace-random.csv) · [Continuum](fronttrace-continuum.csv) · [Trials](fronttrace-trials.csv) · [Replay](README.md#replay)

**Follow a sphere as it expands and ask how well the wave still matches its starting shape.** In a round three-dimensional field, each color contributes two rotating arrows at the boundary. Label their frequencies by the ends of a horizontal bar. When all the left ends line up, one set of arrows stays together forever. The same works on the right. A mixture of left and right alignments cannot equal the best possible long-term score.

This gives a way to recognize the usual wave law without prescribing a limit on every beat or asking the state to change as fast as possible. It uses a calibrated distribution of spatial scales and the observed value of a boundary average. A single scan speed with a maximal score identifies a slope of that magnitude when more than one radius is present. We still need a physical reason for the wave to attain the maximum.

![Bars sharing a starting frequency versus bars with cancellation. A small spectral shift makes the finite and limiting answers differ](fronttrace.png)

## One measurement on a surface

Take a jointly isotropic spectral probability $\mu$ for a translation overlap in three spatial dimensions. This is a premise here, or use [70F](bandtime.md) and [70G](roundwave.md) when full matches are available. Remove the common spatial carrier. For chosen $c>0$ set $X=c|k|>0,\ Y=\omega$, $M=E_\mu(1/X)<\infty$ and $dQ=d\mu/(MX)$. We require the radial marginal to be known. No temporal bandwidth assumption. For separation $r=ct$ the angular integral is
$$
 F(ct,t)=E_\mu[e^{-iYt}\operatorname{sinc}(Xt)],\qquad K=|F|^2.
$$
With $A=Y-X,\ B=Y+X$ the scaled intensity becomes
$$
 I(t)=4t^2K(ct,t)/M^2
 =|E_Q(e^{-iAt}-e^{-iBt})|^2.
$$
Both t and M are times. The observable is dimensionless and bounded by four. The bar from A to B has length $2X$. This identity is the conventional angular average of plane waves. It applies to a matched filter normalized to the source. Ordinary energy crossing a real spherical shell need not equal this quantity.

## Sharp long-time comparison

For two independent Q draws let primes denote the second. Average I from zero to T. Each real cross term averages to $\operatorname{sinc}(T\Delta)$, which tends to the indicator of equal frequencies. Bounded convergence, or [Wiener's lemma](fronttrace-protocol.md), gives
$$
 S=\lim_{T\to\infty}\frac1T\int_0^T I(t)\,dt
 =E[1_{A=A'}+1_{B=B'}-1_{A=B'}-1_{B=A'}].
$$
Each pair has at most one same-side coincidence unless the lengths are equal. Thus
$$
 S\le S_* = 1+\Pr_Q(X=X')=1+\sum_x Q(X=x)^2
$$
where the sum is over atoms only. Both $Y=b+X$ and $Y=b-X$ attain the bound since lengths are positive. Conversely equality forces almost every pair to agree at the left or at the right. Choose an anchor bar with that property against almost every draw. The group sharing only its left endpoint and the group sharing only its right endpoint cannot both have positive mass, since every pair across these groups disagrees at both ends. Thus one endpoint is constant almost surely. Since Q and $\mu$ have identical null sets this proves the converse for the original spectrum. Frequencies at a fixed radius were allowed to split.

There is a useful stability statement even with arbitrarily large Y. Write $d=S_*-S$. The probability of no same-side agreement is at most d, so an anchor exists with incompatible mass at most d. For the two exclusive groups of masses u,v, $2uv\le d$. Hence some **single** line $Y=b\pm X$ carries Q mass at least $1-d-\sqrt{d/2}$. For an upper bound H on X the exceptional $\mu$ mass is at most $MH(d+\sqrt{d/2})$. The square root matters. Give bars $[0,4],[0,6],[2,4]$ weights $1-2a,a,a$ under Q for small positive a. Then $d=2a^2$ and the largest same-side mass is $1-a$. This result controls the mass on a line in an infinite scan. A finite observation needs a frequency resolution.

## Worked comparison and failures

For X equal to 1,2,3 with weights proportional to X, Q is uniform and $M=.5$. The straight law gives $S=4/3$. At frequencies 1,4,1 the bars in the picture include cancellation between a start and an end. The signed endpoint weights have four nonzero entries of magnitude $1/3$, giving $4/9$. In both designs the endpoints are even integers. The sinc averages are therefore exact already at $T=\pi$.

* Shift only the third straight frequency by .001. At $T=\pi$ the average is 1.333592, **above** the supposed long-time ceiling. The actual limit is $8/9$. An arbitrarily small shift can delay resolution arbitrarily long. On an equally spaced grid of times any multiple of the sampling angular frequency can also disappear.
* At a single radius with a single frequency every speed fits after adjusting the carrier. At zero radius with positive mass the normalization can fail. A pure uniform spatial mode has K one at all times for a single frequency, so the unnormalized time average of $t^2 K$ diverges.
* A single direction without isotropy can follow a plane wave of any frequency with match one. Rotating the baseline and checking joint symmetry independently is essential. The frequency sign and common carrier remain invisible. No absolute time orientation was deduced.

## Readout and independent checks

Select delays with density $3t^2/T^3$ on $[0,T]$. Set the spatial separation to ct by programming two replicas on each launch. A receiver can sample separate points on the surface without moving a detector at c. Average match probability is $3M^2 S_T/(4T^2)$ where $S_T$ is the finite mean of I. It falls as $T^{-2}$ at large T under these assumptions. Background and errors in the spatial calibration then become serious.

The [planned comparison](fronttrace-protocol.md) at $T=\pi$ predicts ideal matches .0253303 and .00844343. With gain .8 and absolute bias at most .0005, reject the straight law below 76 matches in 6,000 launches, retaining every miss. Worst exact risks are $1.01\times10^{-5}$ false alarm and $4.81\times10^{-6}$ miss for the specified alternative. Calibrate shells, scan, angular response, losses and offsets on other inputs. The test rejects this prepared spectrum and readout combination only.

[Program](fronttrace.py), seed 70010, compares independent angular and time integrals, a signed endpoint count, and randomized delays. It checks 1,200 random lattice spectra, passes refined deterministic checks at $10^{-9}$ and sampling checks at five standard errors. For continuous uniform Q on [1,2], the straight law gives $I=|1-e^{-3it}\operatorname{sinc}t|^2$ with limiting mean 1. The numerical mean at T 64 is still 1.02450 despite quadrature convergence. These are simulations. Classical coherence and quantum overlap give the same score. This is a limited inverse result about a boundary, with no claim about gravitational holography or a detector action quantum.
