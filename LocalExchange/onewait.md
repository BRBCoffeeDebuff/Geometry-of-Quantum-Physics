# 79C · Two ways to wait, and a failure of precision

[Index](README.md) · [Prior work and test design](onewait-protocol.md) · [Program](onewait.py) · [Data](onewait-data.csv) · [Fourier orders](onewait-orders.csv) · [Near periods](onewait-trials.csv) · [Height](onewait-controls.csv) · [Replay](README.md#replay)

**Let a two-color signal wait for a fixed time. Then try the same wait with a balanced mixer before and after it.** For a particular waiting time, agreement of the [two randomized recipes](closepulse.md#one-precise-mixture-test) in these two experiments forces the ordinary two-mode probability law, given a continuous response and calibration on opposite inputs.

There is a catch. An instrument can pass both checks to arbitrarily high precision and still give a wrong answer elsewhere. One smooth example changes a probability by **2.5 percentage points**. In a numerical case every predicted difference in the two checks is below four parts in a hundred million. We keep the exact theorem but retire this design as a robust test of an unrestricted continuous response.

![The second wait takes two signals through the same angle. The hardest angular variations hide an unchanged probability difference while becoming harder to detect.](onewait.png)

## Apparatus and hypothesis

Keep the two complex modes at fixed total action, a continuous common-phase-blind event rate $f(n)$ on their [input sphere](turnthepair.md#what-has-to-be-assumed), fixed detector and secret recipe choices. Write $n=(x,y,z)$ with height $z$ the normalized intensity imbalance. If the angular frequencies differ by $\Delta\omega>0$, the free wait $\tau$ rotates the sphere about the third axis by $\theta=\Delta\omega\,\tau$. We choose signs so the first mode has the higher frequency. Only the relative phase matters. A real balanced mixer $H$ with rows $(1,1),(1,-1)$ divided by $\sqrt2$ before and after changes the rotation axis to the first axis since $H\sigma_zH=\sigma_x$. Mixing different frequencies requires external work and a phase reference. This is an ideal two-mode evolution, not propagation of an arbitrary finite flash through a dispersive device.

Take $0<\theta<\pi$ with $\theta/\pi$ irrational. For instance choose $\cos\theta=1/3$, or $\tau\simeq .1959133$ ns at a 1 GHz difference in ordinary frequency. A rational multiple of $\pi$ would make $2\cos\theta$ an algebraic integer as the sum of a root of unity and its inverse. The rational $2/3$ is not an integer.

Let $n'$ be the resulting vector, $s=|n'-n|/2$ and $w=(n'-n)/(2s)$ for $s>0$. Require the event comparison
$$
 f(n')-f(n)=s[f(w)-f(-w)]. \tag{1}
$$
The actual probability difference divides the defect in (1) by $1+s$. At $s=0$ there is nothing to test. This compares two classical random lists of equal-action pulses, just as in 79A. Their mean vectors agree. Use (1) for

* the direct wait at **all inputs**,
* the conjugated wait at inputs $(\sqrt{1-z^2},0,z)$ for $-1\le z\le1$.

These are two transformations, with a continuum of input settings, auxiliary rays and coin probabilities. The stronger [79B](turnthepair.md) used every rotation of a rigid pattern. Ordinary quantum mechanics predicts (1) immediately by linearity of a fixed effect.

## Why the ideal inference works

Write $n=(r\cos\phi,r\sin\phi,z)$ with $r=\sqrt{1-z^2}$, $F_z(\phi)=f(n)$, $\alpha=\theta/2$. Center the initial and final azimuths at $\phi$ so they are $\phi-\alpha,\phi+\alpha$. Then $s=r\sin\alpha$ and $w$ points along the equator at $\phi+\pi/2$. Thus the direct wait gives
$$
 F_z(\phi+\alpha)-F_z(\phi-\alpha)
 =r\sin\alpha\,[F_0(\phi+\pi/2)-F_0(\phi-\pi/2)].
$$
At the equator a nonzero Fourier coefficient of positive order $k$ requires
$$
 \sin(k\alpha)=\sin\alpha\sin(k\pi/2).
$$
An even order would require $k\alpha$ to be a multiple of $\pi$. An odd order requires $\cos(k\theta)=\cos\theta$, hence $(k\pm1)\theta$ is a multiple of $2\pi$ for one sign. Only order one survives. At any other height each nonzero order has multiplier $\sin(k\alpha)\ne0$, so the first harmonic scales by $r$ and all higher ones vanish. Fourier uniqueness and continuity yield
$$
 f(x,y,z)=b x+c y+g(z)
$$
including the poles. This already explains why time evolution around a single axis cannot settle the question. For example $f=(1+z^3)/2$ passes the first test with the proper pole calibrations.

In the conjugated wait the linear terms cancel from (1). The height changes from $z$ to $z\cos\theta$. Also $s=|z|\sin\alpha$ and $w$ has height $-\operatorname{sgn}(z)\sin\alpha$. Hence with $a=\sin\alpha$ and $q=\cos\theta$ we have
$$
 g(z)-g(qz)=z a[g(a)-g(-a)].
$$
Iterating, $q^j z$ tends to zero. Continuity there and $1-q=2a^2$ give
$$
 g(z)=g(0)+z\,[g(a)-g(-a)]/(2a).
$$
This proves affinity. As before, the probability range and values one and zero at opposite poles force $f=(1+z)/2$. Without pole calibration all two-mode effects remain possible.

## How it fails

**A measurable exception.** At the nominal angle choose a height .91, and one countable orbit of longitudes under the direct wait that never meets longitude zero or $\pi$. Add .025 to the calibrated probability on that orbit only. This Borel response still passes the direct test because the orbit is invariant and the auxiliary points are equatorial. The second test starts on the specified meridian and its other heights have magnitude at most $\max(1/3,1/\sqrt3)$. It never sees the exceptional points. Continuity had real content here.

**A smooth near-periodic signal.** Use a smooth function $b(z)$ supported in $[.88,.94]$, with maximum one at .91 and zero off the interval. Add
$$
 .025\,b(z)\sin(2m\phi)
$$
to $(1+z)/2$. The result stays in $[0,1]$ with both poles correct. It is smooth even at the poles because the additional term vanishes nearby. The second test is blind for the same height reason and the added term is zero on its starting meridian. In the direct test it vanishes on both auxiliary inputs, and the shifted difference is bounded by $.05|\sin(m\theta)|$. For the quarter and third turns this vanishes exactly at $m=2,3$ respectively, with the same support avoiding all auxiliary and final meridian heights. More generally a rational wait can use a sufficiently high band near the pole avoiding the other heights when $0<\theta<\pi$.

For an irrational wait the multiples of $\theta$ come arbitrarily close to multiples of $\pi$ by placing the fractional parts of $j\theta/\pi$ into equal bins and subtracting two in a common bin. The defect can therefore be arbitrarily small even with a fixed maximum error .025 and unchanged root mean square departure $.025\sqrt{\int b^2\,dz/4}$. The extra term is orthogonal to every affine function by its azimuthal frequency. The numerical examples use $b=\exp(1-1/(1-t^2))$ inside $|t|<1$, $t=(z-.91)/.03$, giving a root mean square departure about .002147. At $m=757991$ the floating upper estimate is $3.65\times10^{-8}$ rounded up. The existence proof does not depend on this numerical near-resonance.

**A different failure even without oscillating phase.** Add $.2(1-|z|^p)$ to the calibrated probability for $0<p\le1$. This is bounded by $.2(1-|z|)$ and preserves the probability range. The first test is exact. In the second the even auxiliary contributions cancel. The normalized defect is at most $.2(1-|q|^p)$, arbitrarily small for nominal $q=1/3$ and $p\downarrow0$. The error at the equator remains .2. A bound on angular variation around the first axis alone would miss this example.

## Numerical and experimental assessment

Run **python3 LocalExchange/onewait.py** in the [recorded environment](README.md#replay), seed 79003. The code propagates complex pairs at ordinary frequencies 101 and 100 GHz and checks the sphere calculation separately for 20,000 random inputs and 20,000 meridian inputs at each wait. The maximum coordinate error was below $1.7\times10^{-14}$. The unplanned 1 radian setting exposed the sixth-order test function. Exact arithmetic using $3^k\cos(k\theta)$ with recurrence $A_{k+2}=2A_{k+1}-9A_k$, $A_0=A_1=1$, checks the equatorial restriction through order 160. The [near-period tests](onewait-trials.csv) keep successive improvements through a million candidate integers. The [height control](onewait-controls.csv) reaches a measured discrepancy below .000054 at exponent $1/4096$.

No nonzero uniform tolerance on these two comparisons ensures even a .025 bound in the maximum norm, and the first failure prevents vanishing mean square guarantees as well. There is no common finite precision for such certification under continuity alone. This concerns **only these comparison defects**. Directly measuring a known offending input would be a different test. The waiting time is physically programmed and the equality still needs a mechanism. The exact result explains why a first harmonic emerges, without specifying the amount of a single transfer.

A better next question is whether a private distribution of waiting times can average out every unwanted oscillation while keeping a simple second test for the height.
