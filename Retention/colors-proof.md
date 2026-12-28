# 31R · What finitely many colors can constrain

[Physical picture](colors.md) · [Screen and protocol](colors-protocol.md) · [Implementation](colors.py) · [Index](README.md)

## 1. Exact point measurements do not control a finite arrival window

Use the stationary slot model of [31Q](early-proof.md) with the same calibrated baseline removed, $z=e^{i\omega\Delta}$ and a causal delay represented by $z$. A single input pulse is normalized to unit energy or one excitation. Include all loss ports unless explicitly inaccessible. There is no bound on filter order or storage. Point samples are exact steady-state values after transients, without derivatives, linewidths or temporal probes.

**Claim.** At any distinct finite set of frequencies $z_j$ on the circle, prescribe arbitrary square unitary transfer matrices $V_j$ of equal dimension. For any integer $L\ge1$ and any $|c|<1$, there exists a causal rational unitary-on-the-circle transfer $F$ satisfying

$$
F(z_j)=V_j,\qquad F(z)=cI+O(z^L) \quad(z\to0).
$$

Thus the first $L$ impulse coefficients are $cI,0,\ldots,0$. For a chosen incident channel the total energy through slot $L-1$ can equal any value in $[0,1)$ while even the fully phase-referenced, loss-inclusive point data agree. A constant output unitary can redirect the prompt part to any designated output by first rotating the targets back. Consequently the same impossibility holds for a single observed port. To avoid attributing the result to a removable clock shift, compare two strictly positive prompt amplitudes. Both have their first signal in slot zero. The upper endpoint is only a supremum in general, since a unit prompt probability leaves no energy for any later response to that input.

**Construction.** On the unit circle set $D_j=z_j^{-L}(V_j-cI)(I-\bar c V_j)^{-1}$. Each is unitary by diagonalization. For each $j$ construct an analytic rational unitary matrix matching $D_j$ there and the identity at every other node. In its eigenbasis the scalar task is to take value $\lambda$ at $z_j$ and 1 elsewhere. This is a special case of [boundary interpolation](colors-protocol.md). For $\lambda=1$ use a constant. Otherwise set

$$
P(z)=i\gamma+\sum_{k\ne j}\frac{z_k+z}{z_k-z},
\qquad b(z)=\frac{P(z)-1}{P(z)+1}.
$$

The sum is purely imaginary on the circle away from the poles. Choose the real $\gamma$ so $P(z_j)=(1+\lambda)/(1-\lambda)$. The poles are removable for $b$, which takes the value 1 there. Inside the disk every summand has positive real part. This makes $b$ contractive and analytic, with modulus one on the circle. For just one node the constant solution works. Diagonalize back and multiply the resulting matrix factors in a fixed order to get $B$. At each node all but one are identity, even if the $D_j$ do not commute.

Let $T=z^L B$ and set

$$
F=(cI+T)(I+\bar c T)^{-1}.
$$

Its denominator is invertible on the closed disk. At each node direct substitution gives the specified transfer. On the circle apply the scalar disk automorphism to the unitary eigenvalues. At zero the difference from $cI$ is $(1-|c|^2)T(I+\bar c T)^{-1}$. This proves the claim without any assumption about unsampled phase wrapping.

**Physical meaning.** Mix the incoming signal $x$ with a returning field $u$ at a constant unitary coupler with blocks $(cI,\tau I)$ and $(\tau I,-\bar c I)$, $\tau=\sqrt{1-|c|^2}$. Feed the second output $v$ back through $u=Tv$. Elimination gives exactly $F$. At least one loop delay prevents instantaneous feedback. The scalar rational inner factors split into constants and elementary Blaschke factors, each implementable by the same coupler formula with one delay and no extra frequency response. To see the factorization, remove its finitely many interior zeros by dividing by $(z-a)/(1-\bar a z)$ with multiplicities. The remaining function and its reciprocal are analytic and bounded by one by the maximum principle. It is constant. Thus this is a finite network of passive components, though the recirculation time need not be bounded. No optical reciprocity, dispersion model or size constraint beyond those specified is imposed.

For measured rectangular contractions, pad with extra dimensions and complete the columns at each node to unitaries. For instance stack the missing square root $(I-A^\dagger A)^{1/2}$ below the measured $A$ before completing the columns. Hide the added outputs. Prescribed polarization operations can likewise be represented by stacking their success amplitudes, padding paths to a common number. Extra unobserved rails are allowed in this version. A calibrated memory cap or measurements over a set of positive bandwidth are new data.

## 2. A comb, a flash and finite settling

Take $M=8$ and $0<c<1$ real. Use the same coupler, but let $T=-c z^M$ and send the remaining amplitude $\sqrt{1-c^2}\,v$ into a separate dump. This is the slot model of a critically coupled ring. Then

$$
F_c(z)=c\frac{1-z^M}{1-c^2z^M}.
$$

All eight comb points $z_j^M=1$ are exact zeros, indistinguishable there from a blocked success channel. At $z^M=-1$ the transmitted power is $4c^2/(1+c^2)^2$. In time the prompt coefficient is $c$ and the coefficients at $kM$ for $k\ge1$ are $-c(1-c^2)c^{2(k-1)}$. Summing their squares gives $2c^2/(1+c^2)$ including the prompt. The rest reaches the dump. No hidden source is supplying power.

For a resonant rectangular train of $R$ complete round trips with initial loop empty, the transmitted amplitude relative to the drive in round $k=0,\ldots,R-1$ is $c^{2k+1}$. At turn-off the stored field emits an additional geometric tail. Dividing the in-drive and tail energies by the incident energy gives

$$
P_{\rm during}=\frac{c^2(1-c^{4R})}{R(1-c^4)},\quad
P_{\rm tail}=\frac{c^2(1-c^{2R})^2}{R(1-c^4)},\quad
P_{\rm all}=\frac{2c^2(1-c^{2R})}{R(1-c^4)} .
$$

The all-time answer goes to zero at fixed $c$ as $R\to\infty$. It approaches one at fixed $R$ as $c\to1$. The order of limits matters. The amplitude decay time in slots is $M/[-2\log c]$. Narrow resonances demand a long settling time. For $c=.99$ a one-slot input gives .9801 immediately and about .98995 overall. Even at 256 round trips a finite train still transmits .19319 overall, about half of that after switch-off.

**An explicit additional premise.** If instead the transfer is known to be a polynomial of degree at most $M-1$, then $M$ distinct calibrated complex amplitudes determine it by interpolation. Intensity alone can leave phase ambiguity. A stable feedback loop is not constrained to have finite impulse support by its finite component count.

## 3. Real band averages give a sharp bound

Use one fixed input and a fixed set of accepted paths. Write $f(z)$ for the analytic vector of success amplitudes and $p(\theta)=\|f(e^{i\theta})\|^2\le1$. The probability in the first eligible slot for a unit impulse is $q=\|f(0)\|^2$. For nonzero $q$, project $f$ onto $f(0)/\sqrt q$ and apply the classical logarithmic mean inequality for bounded analytic scalar functions. The projection has the same value in magnitude at zero and no larger modulus elsewhere. Thus for disjoint uniform bands covering the period, with relative widths $w_j$ and mean powers $m_j$,

$$
q \le \exp\!\left(\int_{-\pi}^{\pi}\log p(\theta)\,\frac{d\theta}{2\pi}\right)
\le \prod_j m_j^{w_j}.
$$

The second inequality is Jensen on each band. A missing band can be assigned the conservative upper bound 1. A single measured interval of positive width and average below one already gives a nontrivial limit. A genuinely zero average on a nonempty interval forces identically zero transfer by analytic uniqueness. The same conclusion does not follow from isolated zeros.

For $0<m_j<1$ the bound is attained in the ideal bounded causal class by a scalar outer function with constant power on each band. With $p$ the step profile, take

$$
f(z)=\exp\!\left[\frac12\int_{-\pi}^{\pi}
\frac{e^{i\theta}+z}{e^{i\theta}-z}\log p(\theta)\,\frac{d\theta}{2\pi}\right].
$$

The real part of the exponent is the Poisson extension of $\tfrac12\log p$. The boundary power is $p$ almost everywhere. The same construction for $1-p$ gives a complementary loss output, hence a causal norm-preserving column. This does not assert a finite rational completion for a discontinuous spectrum. The impulse duration needed to realize an ideal sharp band edge can be infinite.

**Finite realizations, an additional check after the initial smoothing run.** For positive piecewise constant target powers bounded away from one, smooth each band indicator separately by convolution with the normalized nonnegative Fejér kernel of order $n$. The smoothed indicators sum to one. The matrix taking their coefficients to the desired band averages converges to the identity by approximate-identity convergence in $L^1$ on the circle. For large $n$ it is invertible. Solve for the coefficients giving exactly the prescribed means. They converge to the target powers, hence stay strictly inside $(0,1)$. The new polynomial powers and their complements are nonnegative. Both admit finite spectral factors by Fejér–Riesz. The logarithms converge in $L^1$ by the uniform positive lower bound. This gives passive finite devices approaching the same supremum while exactly preserving the means.

In the half-band example $p=.81$ on $|\theta|<\pi/2$, $.09$ elsewhere. Hence $q\le\sqrt{.81\cdot.09}=.27$ versus mean total .45. For unequal band powers no continuous power curve can attain equality in both Jensen steps. The finite-filter bound is a supremum, not a maximum.

## 4. Simulations and what to measure

From the repository root in the [pinned environment](README.md#replay) run

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B Retention/colors.py
MPLBACKEND=Agg python3 -B Retention/colors_plot.py
~~~

* [Ring data](colors-data.csv) from explicit coupler, arm, stored field and dump evolution. Input energy is one, and zero rounds denotes a one-slot flash. [Fourier checks](colors-refine.csv) compare with sampled transfer and inverse FFT, including the true tail. At .99 and 256 rounds the 2,048-sample calculation returns zero because the implicit periodic continuation is perfectly resonant. It misses the turn-on and turn-off. At 32,768 samples the maximum field error over the frozen examples falls below $7.2\times10^{-14}$. The direct calculation flushes 2,400 extra round trips and reports residual energy.
* [Complex samples](colors-matrix.csv) use seed 3118000, three and five irregular frequencies, one and eleven protected coefficients, two-by-two unitary targets including an identity, and prompt probabilities zero and .5041. The analytic scalar factors are evaluated after clearing their apparent poles. Maximum sampled disagreement was below $9\times10^{-15}$ and circle unitarity error below $6\times10^{-14}$. Coefficient recovery by a Cauchy integral at radius .65 reached $2.4\times10^{-15}$ or better with 128 angles. The 16-angle grid misses the $10^{-6}$ target in some longer cases. This tests a construction. Existence for arbitrary finite inputs rests on the proof.
* [Smoothing data](colors-bands.csv) use positive Fejér means without compensation, which move the band averages. In the [additional fixed-mean check](colors-fixed.csv) scale the nonconstant coefficients to restore the exact half-band contrast. The attempted orders 1 and 4 would have negative power and are rejected. Looking only at $\theta=\pi$ missed the negative region near $5\pi/6$ at order 4. For the accepted orders the Fejér construction has a positive analytic lower bound, since the corrected step levels $.45\pm.36s$ are in $(0,1)$ for the contrast multiplier $s$ used there. The direct Fourier coefficients of the smoothed step are $.72\sin(k\pi/2)(1-k/(n+1))/(\pi k)$ before correction. Compute the analytic exponential from the Fourier series of log power, then check the resulting finite factor's power and energy independently. The order-1,024 uncorrected case on 4,096 frequencies failed $10^{-6}$ accuracy. At 65,536 frequencies both series agree with their powers to $10^{-9}$. In the fixed-mean series the first probability rises from .247575 at order 16 to .269634 at order 1,024.

**Measurement design.** In each of two settings prepare an externally characterized frequency distribution uniform over the specified half of the period. Measure total success over all times by calibrated energy integration or a photon counter for the accepted output. Interleave a unit impulse setting and count only its first eligible slot as positive. Keep all launches. Ideal uniform band probes are limits, not single infinitely precise tones. The total variation distance between actual and intended normalized frequency distributions bounds the absolute bias of a total-power reading because $0\le p\le1$. The trace distance to the intended one-photon impulse similarly bounds first-slot errors. Include any omitted tail in the budget. Bound it independently or do not use the test. Check the common input, aperture, launch clock, pulse purity, filter stationarity, detector efficiency, dark rates, multiple excitations and recovery. A device that switches with the setting invalidates the comparison.

The sole predeclared decision at 32,768 independent attempts per cell permits .01 total systematic error per setting. With $\hat m_j$ the measured band rates and $\hat q$ the first-slot rate, reject the common fixed passive model only if

$$
\hat q-.02>\sqrt{\min(1,\hat m_1+.02)\min(1,\hat m_2+.02)} .
$$

The probability of any statistical error greater than .01 is at most $6\exp[-2(32768)(.01)^2]<.00856$. This bounds the test size conditional on calibration. It also bounds the miss probability at the deliberately inconsistent comparison since $.45-.04>\sqrt{(.81+.04)(.09+.04)}$. The remaining error budget is small if calibration itself has a failure probability. The [simulations](colors-test.csv) keep both positive and negative counts with 99% simultaneous exact binomial ranges over 12 cells. Seeds 3118001–2. At full exposure the outer limit passed, and the switched .45 first-slot control was rejected. No hardware trial was conducted. Such rejection first questions a shared linear passive filter, preparations or timing calibration. It would not imply new quantum physics.
