# 84H · Slide one end of the ruler

[Index](README.md) · [Prior work and test design](bendtest-protocol.md) · [Program](bendtest.py) · [Data](bendtest-data.csv) · [Signed matrices](bendtest-overlap.csv) · [New probe](bendtest-trials.csv) · [Replay](README.md#replay)

**Slide one end of a ruler.** Mark the two ends and the middle. Compare the phase gained over the first half with the phase gained over the second. An unknown travel delay adds the same amount to both. A bend in the phase curve shows up as a difference. One end of the ruler can always stay at an edge of the band.

This leaves one question. Is the whole curve shifted by a constant phase? A real tone has two Fourier components, one at positive frequency and one at negative frequency. A gate can move either of them to a positive output. To compare the two routes without knowing the gate phase, make the **same gate harmonic** do both jobs. With a band from 1 to 3, harmonic 2 takes $+1$ to $+3$ and $-1$ to $+1$.

![A variable frequency ratio exposes the oscillatory error. Sums and differences first touch at the third harmonic of the lowest frequency.](bendtest.png)

That bandwidth principle is familiar in [ultrafast optics](bendtest-protocol.md). Here it serves a different measurement. We test which coordinate a switch acts on. This is an engineered wave experiment.

## A bound with no unknown smoothness constant

Take the [reciprocal model](returnlines.md) with a continuous nonzero $H$ on $[1,R]$, $R\ge3$. Keep the signed transfers, common reference and positive mean of the real gate. Use $Q_{c,a}=T_{c,a}/T_{a,c}$ at actual frequencies. For each $a<b<c$, $2b=a+c$, with **either** $a=1$ or $c=R$, use a periodic gate with nonzero harmonics at $b-a$ and $2(b-a)$. Its phases may vary between triples. The reversal ratios within one triple must share their drive. If other conversions overlap, [separate the two input signs by phase cycling](returnlines.md).

Write $D=2\arg H$ using a continuous real lift. Within the band the following error bounds refer to true quantities after allowing for calibration. Write $|\cdot|_{2\pi}$ for distance to the nearest multiple of $2\pi$.

1. For $a=1$ require $|\log(|Q_{c,1}|/c)|\le\eta$. Then $|\log(|H(c)|/(|H(1)|\sqrt c))|\le\eta/2$ directly.
2. For both families require $|\arg(Q_{c,b}/Q_{b,a})|_{2\pi}\le\delta<\pi$. This is $|D(c)-2D(b)+D(a)|_{2\pi}$ by cancellation. For each family the lifted difference tends continuously to zero as the ruler shrinks to its fixed end. It cannot cross the gap between allowed intervals. Thus the same bound holds on the real line.
3. Also require $|\arg P-\pi/2|_{2\pi}\le\gamma$ on the separate triple $1,2,3$, with [the five transfers of 84F](returnlines.md). This measures $2D(1)-D(2)$ modulo $2\pi$.

Let $L$ be the straight line through the two endpoint values of $D$. Put $e=D-L$, $M=\max|e|$. Any interior $b$ is the midpoint of a permitted interval. One endpoint error is zero and the other has magnitude at most $M$. Thus $2M\le M+\delta$ at a maximum, so $M\le\delta$. This is a restricted [Jensen stability estimate](bendtest-protocol.md).

Now $2L(1)-L(2)=L(0)$, an extrapolated intercept, with no measurement at zero. It is within $\gamma+\delta$ of $\pi/2$ modulo $2\pi$. Therefore for some real nonzero $c_0$ of magnitude $|H(1)|$ and delay parameter $\tau=L'/2$,
$$
 H(x)=c_0\sqrt x\,e^{i(\pi/4+\tau x)}e^{u(x)+iv(x)},\quad
 |u|\le\eta/2,\qquad |v|\le\delta+\gamma/2 .
$$
The single sign of $c_0$ absorbs the choice of lift. At $(\eta,\delta,\gamma)=(0.01,0.02,0.02)$ the bounds are 0.005 in log magnitude and 0.03 radians in phase. This is a **continuum** guarantee. If measured residuals already use the full tolerance and calibration contributes that much again, double the bounds. No arbitrarily fine finite mesh can certify an unsampled interval for arbitrary continuous responses.

## Why the third harmonic matters

For $R<3$ ordinary positive-to-positive conversions use differences in $[0,R-1]$ in absolute value. The negative input route uses sums in $[2,2R]$. Change $H$ by a constant phase $e^{i\beta}$ on the positive band and its conjugate on the negative band. Leave difference coefficients unchanged. Multiply every gate coefficient used for a sum by $e^{-2i\beta}$, restoring conjugation at negative frequencies. Then **all signed transfers** are the same. This works for independent unknown harmonic phases, even with real gates confined to $[0,1]$ by choosing the sum of absolute nonconstant coefficients below $1/2$ around mean $1/2$. Known gate phases, extra references or constrained waveforms change the problem. At $R=3$ a shared coefficient is available provided it is nonzero and both endpoints can be resolved. The proof above then suffices. Finite linewidth requires margin in a physical instrument.

The [full matrices](bendtest-overlap.csv) at unit lattice spacing, lower frequency 100 and upper 290 agree to relative error below $10^{-13}$ after rotation. At 300 a single entry in this construction changes. Reversing the half-order phase there gives relative difference 2. Only the tested ranges and model are covered.

## A smaller measurement for the previous failure

[84G](threecalibrations.md) found a magnitude ripple $e^{0.2\sin(2\pi\,53\log_2 x)}$. Fix the high tone to $2^{1/4}$ with the low tone 1. The predicted log reversal residual is exactly $0.4$ because the sine is 1. The raw field gives $-\log(2)/4=-0.17329$. The standard half-integral model gives zero. This choice is analytic for the known ripple, a new design after the first comparison. [One probe](bendtest-trials.csv) rejects zero if the observed absolute error exceeds a separately calibrated total bound of 0.01. Even errors of opposite signs within that budget would leave the ripple and raw field separated from zero. Include receiver gain drift, line mismatch, spurious paths and leakage from the other sign. Independent line reversal calibration remains essential. Unequal outward and return lines on a raw gate reproduce all nominal readings in the broken control.

The script uses seed 8408 and extracts complex gate harmonics by a discrete Fourier transform of real drives. Direct transfer and cancellation checks agree within $10^{-9}$. The 64, 256 and 4,096 interval meshes are convergence checks. The weak phase bend passes. The strong bend reaches 1.6 radians. The advanced response fails only the signed phase comparison. Use simultaneous calibration for a scan. [Replay instructions](README.md#replay).

**Assessment.** A variable separation removes the instability of two fixed dilations in the continuum and reduces the required band. The instrument still assumes a particular converter and does not distinguish classical from quantum linear response. Can the same bound hold on sampled tones without choosing the phase turns by eye?
