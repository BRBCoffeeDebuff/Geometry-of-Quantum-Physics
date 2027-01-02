# 89A · A short wait and an upward frequency shift

[Index](README.md) · [Prior work and test design](delaylift-protocol.md) · [Program](delaylift.py) · [Data](delaylift-data.csv) · [Window](delaylift-window.csv) · [Independent trials](delaylift-trials.csv) · [Broken controls](delaylift-broken.csv) · [Replay](README.md#replay)

**A very slow wave looks still during a short wait. Try moving every frequency up by the same amount.** A wave concentrated near zero changes almost completely under that operation. A wave spread over many equally spaced tones can look almost unchanged after the shift, but its fast components then give it away during a random wait.

Give a control interferometer one job at a time. Compare no change with either a delay or a frequency increase. Choose the delay test about 44.72% of the time, drawing the delay from a continuous half-sine distribution. In the ideal optical model an empty channel never warns. An occupied one warns on **at least 19.0983% of trials**, however slow or broad its waves. This is the best worst-case guarantee for the two separate tests defined below. Interfering the two orders of the operations gives a stronger test with a different apparatus.

![Average delay return becomes nonpositive above the shift and the optimized warnings approach the limit](delaylift.png)

The horizontal coordinate in the left panel is a frequency ratio. The vertical coordinate is an interference signal that can be negative. It is essential to keep its sign. The right panel uses numerical ladders of nearly monochromatic modes. Their bottom frequency is close to zero.

## What the test assumes

Take a unique blank and its orthogonal occupied space. A delay $D_t=e^{-itG}$ has nonnegative generator G in angular frequency units, with blank frequency zero. There need be no gap. An isometry S preserves the blank and maps **every** occupied input to frequencies at least $\Omega>0$. For light one example is a shift of all single-particle frequencies up by $\Omega$ on the positive half-line. In the sector of $n$ excitations the total angular frequency rises by $n\Omega$. A one-sided shift is an isometry into a larger output range. No reflection from an artificial highest level is allowed.

Use a balanced coherent control with identity on one branch and $U$ on the other, reading the minus outcome of that control. For input $\rho$ its probability is
$$
 p_-(U)=\frac{1-\operatorname{Re}\mathrm{Tr}(\rho U)}2.
$$
Indeed for a pure input the minus amplitude is $(I-U)\psi/2$. This requires coherent control of the **whole signal**, including phase reference, converter and records of which operation was applied. A standard intensity detector on an empty optical arm does not supply a separate control bit. The same signed overlap can be measured with normalized classical waves in a suitable interferometer. Interpreting it as a per-launch probability including vacuum uses a specified measurement law.

Let $q$ be the probability weight outside the blank. Both operations leave the occupied and blank contributions separate, including for coherent superpositions across them. Let
$$
  a=1/\sqrt5,\qquad r=(\sqrt5-1)/2 .
$$
Choose a delay with probability $a$ and the lift with probability $1-a$. For the delay draw $u=\Omega t$ in $[0,\pi]$ with density $\sin(u)/2$. Maximum duration is $\pi/\Omega$. Then
$$
         \Pr(-)\ \ge\ q\,(1-r)/2=q\,(3-\sqrt5)/4.
$$

### Guarantee

First normalize the occupied part. Let $b$ be its probability below $\Omega$, using the spectral projection of G. At a total frequency $x\Omega$ the average signed delay signal is the established [Logan window](delaylift-protocol.md),
$$
 L(x)=\tfrac12\int_0^\pi \sin u\cos(xu)\,du
     =\frac{\cos^2(\pi x/2)}{1-x^2},\qquad L(1)=0 .
$$
It is at most one everywhere and nonpositive for $x\ge1$. The delay signal is therefore at most $b$. The shift signal is at most $\sqrt{1-b}$ by Cauchy–Schwarz since its output lies entirely in the upper spectral space. Apply the same proof to a purification for mixed inputs. No multiplicity bound is used. Consequently the mean signed return is at most
$$
    a b+(1-a)\sqrt{1-b}\ \le\ r .
$$
The maximum occurs at $\sqrt{1-b}=(1-a)/(2a)=r$ where $b=r$. The warning bound follows by restoring the weight $q$. The proof of this direction uses only the raised output support. It even works without a number operator.

**What delay alone misses.** Any conserved label in an untested zero-frequency space is exactly invisible. If occupied spectra can approach zero, a packet confined to $(0,\varepsilon)$ has warning probability at most $(\varepsilon T)^2/4$ under any delay up to $T$. The conclusion persists for every fixed probability distribution on finite delays by dominated convergence. The shift alone is defeated by a long nearly uniform ladder.

### Why the best separate guarantee is exactly this large

Allow any probability of choosing a delay, any probability distribution on finite positive delay times including atoms, and otherwise one comparison with the fixed lift. Keep the same signed reference and minus event. The input is independent of those choices. For the **converse** include arbitrarily many optical excitations with unbounded bandwidth and arbitrarily small initial total frequency. We do not assume these resources in a particular laboratory.

In sector $n\ge1$ take a normalized packet $\psi_0$ of total frequency in $(0,\varepsilon)$, $\varepsilon<\Omega$. It can be a symmetric product of narrow one-particle packets with frequencies below $\varepsilon/n$. The vectors $\psi_k=S^k\psi_0$ have disjoint bands. Use
$$
 \psi=\sqrt{1-r^2}\sum_{k\ge0}r^k\psi_k.
$$
These familiar geometric coefficients give a shift return of $r$. As $\varepsilon\downarrow0$ the signed delay return tends to
$$
 (1-r^2)\sum_{k\ge0} r^{2k}\int\cos(k n\Omega t)\,d\mu(t)
$$
for the chosen delay law $\mu$. Average over integers $n=1,\ldots,N$ and let $N$ grow. The $k=0$ term contributes $1-r^2=r$. For every other k the mean of the cosines converges to one at multiples of $2\pi$ in $k\Omega t$, zero otherwise, by the finite geometric sum. Bounded convergence and the summable weights justify both exchanges. The limiting average is at least $r$. Some occupied preparations therefore have delay return arbitrarily close to $r$ or higher while their shift return is $r$. No mixing weight can improve the worst case. Truncating the geometric series introduces vanishing norm error. This proves a supremum, with no claim of a normalizable maximizer or of optimal duration for a different criterion.

### What if the time controller has a finite menu?

For a finite list $t_j$, one can find a positive integer n for which every $n\Omega t_j$ is arbitrarily close to a multiple of $2\pi$. Partition the unit cube into equal small boxes and compare two of the fractional-part vectors of $k\Omega(t_1,\ldots,t_m)/(2\pi)$ falling in one box. Their index difference works. First fix a long finite ladder with equal amplitudes and shift return $1-1/M$ for $M$ rungs. Next choose the approximation tight enough for all $M$ rungs, then pick the bottom packet sufficiently slow. Both returns approach one. Thus **any fixed finite menu loses the entire unconditional guarantee** under the unbounded resource assumptions.

For the 17 equally spaced settings between 0 and $\pi/\Omega$, occupation 32 makes every increment resonant. With 2,048 equal rungs the simulated mixed warning rate is .000135. Grid quadrature is unreliable here. A bound on bandwidth or independently characterized continuous timing noise can change the conclusion. A bypassed mode on which the converter acts as identity also defeats the test. The hidden static switch of [88Z](quietspace.md) survives unless a control actually covers it.

## An easier prediction with a stronger apparatus

Instead compare $D_t S$ with $S D_t$ coherently. The [known order phase](delaylift-protocol.md) is $e^{-in\Omega t}$ on sector n, since both paths end in the same shifted modes. No inverse of a one-sided shift is needed. Draw $t$ **uniformly** on $[0,\pi/\Omega]$. The mean cosine is zero for each integer $n>0$ and one on the vacuum, so the warning rate is exactly $q/2$. Retaining the continuous scan would give number probabilities by ordinary Fourier analysis. A finite menu again admits resonances. If a direct controlled number phase is available, averaging it does the same job.

This version is more sensitive and simpler to calculate. Both branches must implement the converter coherently, with indistinguishable ancillary records. No claim about indefinite causal order is needed. The integer law and the frequency-shift response are now explicit assumptions. A controlled rise of $\Omega$ for each photon requires work $n\hbar\Omega$ in conventional optics, supplied by an external device. In the separate test a reference must tolerate the difference in supplied work between the alternatives. Neither calculation derives $\hbar$. A classical optical field also exhibits the order phase for a single frequency translation.

## Precision and replay

For the separate test, a 10% occupied weight requires at least .019098 warnings per launch. The order comparison predicts .05 under the integer law. These probabilities refer to an ancillary binary outcome, independent of the number of photodetector clicks. Randomize the two experiments, retain missing control readings with worst-case bounds and compare calibrated blank and occupied references over the admitted band. Verify translation coverage, pump phase, time distribution, independent launch choice and effective aperture. Exclude control leakage from the source. The half-sine law can be sampled by $u=\arccos(1-2V)$ for a uniform V. Digital precision is itself a finite-menu restriction.

With 100,000 independent launches per test and two simultaneous upper limits at family error .05, add $\sqrt{\log(40)/200000}=.00430$ to each measured rate, then add a worst-case calibration allowance. Divide by .190983 or .5 respectively to bound $q$, clipping at one. An upper limit below .10 rejects a 10% or larger hidden weight under that control model. A .002 additive systematic budget and zero observed warnings would give about 3.3% or 1.3% respectively. A calibrated nonblank input with too few warnings challenges the stated implementation. A null does not bound uncontrolled modes. If $q$ bounds **all** hidden weight outside a unique blank, it can replace $E/\Delta$ in [88Z's ground-block bound](quietspace.md).

Run **python3 -B LocalExchange/delaylift.py**. Seed 89001. Independent oscillatory quadrature on 161 points agreed with the kernel within $2\times10^{-16}$. The code diagonalizes a finite real tridiagonal matrix for the separate tests. The top shifted rung has its own output, so probability is conserved. The 120 ladders vary occupation, offset and length separately. At occupation 2,000, 128 rungs and offset $10^{-7}\Omega$ the maximum signed return was within $3.0\times10^{-8}$ of the analytic supremum. Direct branch propagation on 240 held-out complex inputs agreed with the order-phase prediction within $7\times10^{-15}$. The sampled ladders illustrate sharpness. The bounds on the actual continuum are analytic.

**Decision.** Timing alone cannot certify emptiness. A frequency lift and a genuinely randomized delay can give a gapless witness at a substantial cost in trusted control. The distance here is the norm of the difference between two histories. The sweep duration in the original router and the detection latency are separate quantities.
