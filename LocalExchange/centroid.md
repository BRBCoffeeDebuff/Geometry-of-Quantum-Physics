# 63L · Two averages recover a pure wave

[Index](README.md) · [Prior work and test design](centroid-protocol.md) · [Program](centroid.py) · [Data](centroid-data.csv) · [Instability](centroid-edges.csv) · [Mixtures](centroid-mixed.csv) · [Replay](README.md#replay)

Send two copies of the same unknown pulse through the [relative-time apparatus](origin.md). The second goes straight to its counter. On the first, try different path delays and two settings of a phase plate. At each setting save only two averages.

1. Give the two ports signs $+1,-1$. Average the sign.
2. Multiply that same sign by the difference of the two arrival times. Average the product.

**For a pure pulse of finite duration this determines the entire complex wave up to when it started and one overall phase.** No shared time origin, spectral shear or known reference waveform enters the reconstruction. It takes a scan over delays and repeatable preparations. It is not a measurement of an unknown wave in one trial.

![The timing average sees a phase reversal hidden from total counts. A tiny end amplitude can make a particular inversion unreliable](centroid.png)

### A three-slot example

Give the pulse three equal slots. In the middle slot turn the wave forward a quarter cycle in one preparation and backward a quarter cycle in the other. In units of the slot separation the amplitudes are $(1,\pm i,1)/\sqrt3$. Their direct arrival distributions agree. Their spectra agree as well, since the two adjacent products cancel and the outer product is unchanged. With one slot of delay and a quarter-cycle interferometer phase the mean port sign is zero in both cases. But the signed time difference has means **$-1/3$ and $+1/3$**. The two interference contributions that cancel when counted equally occur one slot apart.

### Why the reconstruction works

Let $y$ be a scalar normalized compactly supported $L^2$ envelope, $\mu=\int t|y(t)|^2dt$. Use two labeled product preparations with the same timing offset, after subtracting any known launch spacing. For each nonnegative delay $d$ interfere $y(t)$ and $e^{i\theta}y(t-d)$ with the balanced splitter convention of [63J](fixed.md). The difference of the two rates is $\Re[e^{-i\theta}y(t)\overline{y(t-d)}]$. Integrate first over B. Its density has mass 1 and mean $\mu$. Combining the two measured averages at $\theta=0$ with $i$ times the corresponding ones at $\pi/2$ gives
$$
C(d)=\int y(t)\overline{y(t-d)}\,dt,\qquad
M(d)=\int(t-\mu)y(t)\overline{y(t-d)}\,dt.
$$
The unknown common delay cancels even if different on every pair. The identity for the second average needs independence conditional on that delay. It holds for a classical product of calibrated intensities or the usual separate one-excitation count law. Recover negative lags by $C(-d)=\overline{C(d)}$, $M(-d)=\overline{M(d)-dC(d)}$.

Use the unscaled Fourier transform with kernel $e^{-i\omega t}$ and write $Y=\widehat y$. These correlations are integrable by compact support. Transforming in $d$ gives
$$
\widehat C=|Y|^2,\qquad \widehat M=(iY'-\mu Y)\overline Y.
$$
Define $Z=e^{i\mu\omega}Y$, the transform of the centered pulse. On any open interval of nonzero power
$$
iZ'/Z=\widehat M/\widehat C.
$$
The first average gives the magnitude. The real part of the ratio gives minus the spectral phase derivative of the centered field. Two solutions agree up to one constant phase on this interval by uniqueness of the scalar linear equation. Both centered transforms extend to entire functions by compact support. The identity theorem extends that same equality across **every** spectral zero, including multiple ones. Inverting proves the claim. This is an exact uniqueness proof. It gives no guarantee of stable numerical analytic continuation. Two disjoint smooth spectral bands with arbitrary relative phase give identical averages once the finite-duration hypothesis is dropped.

### A finite reconstruction and a failure

For identical nonoverlapping slot shapes use the spacing as time unit, slot amplitudes $x_0,\ldots,x_{n-1}$ with both edges nonzero, and measure integer delays through $n-1$. The within-slot mean cancels. Let $X(z)=\sum_j x_jz^j$ and $C,M$ now denote Laurent polynomials with the measured coefficients at powers $d$. The last coefficient fixes the slot centroid $m=n-1-M_{n-1}/C_{n-1}$. The exact identity
$$
C(z)zX'(z)=[M(z)+m C(z)]X(z)
$$
follows by collecting powers, since $C_d=\sum_j x_j\bar x_{j-d}$ and the second sum inserts $j-m$. This is linear in the unknown coefficients. Any two nonzero solutions are proportional by the same logarithmic derivative argument. Normalize and fix the first phase. In ideal data the last nonzero lag identifies the span between occupied edges.

Run **python3 -B centroid.py** here. The program propagates both copies, constructs the joint counts on an asymmetric ramp inside each slot, then solves the coefficient equations by the smallest right singular vector. The [four quadrature orders, translated trials and held-out profiles](centroid-data.csv) pass the $10^{-8}$ tolerance, including $(1,-2,1)$ with a double zero. A [bias of $10^{-6}$](centroid-edges.csv) in the last real time moment for $(10^{-6},i,1)$ gives the impossible inferred centroid $-0.5$ and a phase-aligned reconstruction error of 1.33. Retain this as a failure of the edge-based algorithm. A physical analysis must reject the inconsistent moment fit.

**Mixtures break the conclusion.** Toss a biased coin independently on each copy and send one slot shape either early or one spacing later, with early probability $p$. In any translation-invariant pair measurement the possible relative offsets have probabilities $p^2+(1-p)^2,p(1-p),p(1-p)$ at zero and the two signed spacings. Within each offset class the waves differ only by a common shift. Swapping $p$ with $1-p$ is invisible even to the full pair measurement. For $p=1/4$ [the reversed mixtures](centroid-mixed.csv) are distinct up to translation. An ordered triple with the first early and both others late has probability $p(1-p)^2$ and separates them. This counterexample uses independent random preparations, not a common random late launch.

### Proposed instrument check

Use a slot width of 0.2 spacing, with the [registered two phases of the middle slot](centroid-protocol.md) and fixed receiver phase $\pi/2$. Independently calibrate the sign, phase, pulse overlap, spacing, path delays and clock skew. Include count loss, recovery, missing pairs and multiple counts in an absolute bias budget of 0.01 per average. Give invalid pairs zero, clip differences to $[-4,4]$ and retain all denominators. For 50,000 independent pairs per preparation, a deviation above 0.10 on any of four averages has family sampling risk at most $8\exp[-2(50000)(0.09)^2/8^2]<0.000026$. The moment test can reject the calibrated preparation and interferometer. It cannot certify a pure unknown input by itself.

This is a boundary reconstruction in the ordinary geometry of complex waves. Two measured functions give one magnitude and one phase derivative. That replaces an aligned reference with a repeatable second preparation and extensive scanning. Neither the excitation budget nor an individual click follows from inversion.
