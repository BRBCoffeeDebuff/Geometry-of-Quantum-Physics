# 61O · A pulse train can be too dark

[Index](README.md) · [Prior work and test design](dark-train-protocol.md) · [Program](dark-train.py) · [Data](dark-train-data.csv) · [Matrix checks](dark-train-tests.csv) · [Probes](dark-train-probes.csv) · [Replay](README.md#replay)

Imagine a train of four identical flashes evenly spaced in time. The receiver can combine them as waves. With a particular phase arrangement it can go completely dark. Yet delaying the train can leave the last flash by itself at the deadline. Now it registers, even after attenuation. This is a direct way for a weaker path to win.

How dark is **too dark** if we claim this never happens? With the example calibration below, a unit pulse made from the four flashes must give a reading between **5.54% and 25.67%**, allowing for uncertainty in two calibration rates. The alternating receiver missed in [61N](volume.md) gives zero. A different sign pattern still passes all three grouped tests.

![Intervals from the volume and equal-spacing tests, with five devices compared on one probe](dark-train.png)

## What can be tested

Use the same scalar positive quadratic response at a fixed time for every input. The delayed path transmits a fraction $0<w<1$ of power. Ages increase into the past. Choose a unit pulse $u_0$ supported in $[0,h)$ and copies $u_i=S_{ih}u_0$ for $i=1,\ldots,N$, where $S$ shifts to greater age with zero padding, $N\ge2$, and $Nh$ is at most the largest allowed delay. The physical delay $jh$ takes $u_i$ to $u_{i-j}$ when $i\ge j$ and removes it from the available history otherwise.

Require that for each integer step $j=1,\ldots,N$ the open response dominate the delayed attenuated response on this **whole span including the reference**, with all complex amplitudes allowed. Equivalently, compress $Q-wS_{jh}QS_{jh}^\dagger$ to that span and require positivity. This is a premise to challenge. Standard coherent receivers can violate it. No assumptions on other delays, rank or the total trace are needed.

Use the [three readings](volume.md#the-volume-argument) with independent unit probes. Let $A$ be the matrix of $Q$ on indices $0,\ldots,N$, and $G$ its restriction to $1,\ldots,N$. The reference gives $F=A_{00}$ and $d=wF$. Fresh independent signs on the $N$ copies give mean $P=\operatorname{Tr}(G)/N$. Test a fixed normalized combination of the copies with reading $H$. For the example take all positive equal amplitudes.

## Why equal steps help

Assume $F>0$. As in 61N, set the coefficient of pulse $j$ to one and include arbitrary contributions from **younger** pulses, now including the reference. After delay $jh$ only the reference waveform remains. The squared distance of the response vector for $j$ from the earlier vectors is therefore at least $d$. The first squared length is $F$. Multiplying the successive squared distances gives

$$
\det A\ge F d^N>0 .
$$

Now allow cancellation by **all** other pulses. For an index $j$ put

$$
r_j=\min_{x_j=1} x^\dagger A x=\frac1{(A^{-1})_{jj}} .
$$

The second equality follows by Cauchy–Schwarz on $A^{-1/2}e_j$ and $A^{1/2}x$, with equality for a multiple of $A^{-1}e_j$. In particular $r_0=\det A/\det G$ by cofactors. A delay of $jh$ maps any candidate for $r_j$ to a candidate for $r_0$ before attenuation. The coefficient of $u_0$ is now one, and the older pulses land in slots of the very same train. This last step needs equal spacing or another suitable closure under shifts. Consequently $r_j\ge w r_0$.

Removing the reference from the possible cancelling signals can only raise a minimum. For $j=1,\ldots,N$ this gives

$$
(G^{-1})_{jj}\le (A^{-1})_{jj}\le\frac{\det G}{w\det A}\le \frac{\det G}{d^{N+1}}.
$$

Adding the inequalities gives the required restriction

$$
\boxed{\det G\ge d^{N+1}\frac{\operatorname{Tr}(G^{-1})}{N}.}
$$

All terms have units of a reading to power $N$. The mean of inverse eigenvalues is at least $(\det G)^{-1/N}$, strictly so for unequal eigenvalues. Thus $\det G\ge d^N$, and equality forces $G=dI$. In particular **none of the unequal equal-pivot extremizers in 61N** can extend to this train with the stated order, even if we can change every cross term with the reference.

## From matrices to a two-sided test

For any eigenvalue $x$ of $G$, the other eigenvalues have mean $b=(NP-x)/(N-1)$. Their product is at most $b^{N-1}$, and their reciprocal sum is at least $(N-1)/b$. So

$$
\frac{x b^{N-1}}{[1/x+(N-1)/b]/N}\ge d^{N+1}.
$$

As $x$ increases from zero to $P$, the numerator rises and the denominator falls. Both reverse beyond $P$. The allowed set is an interval containing every eigenvalue, hence also every normalized reading $H$ by the spectral theorem. At $P<d$ no response is possible. At $P=d$ the interval is a point. For $P>d>0$ find its endpoints by solving

$$
N x^2 b^N-d^{N+1}\big(b+(N-1)x\big)=0,\qquad 0<x<NP .
$$

For $d=0$ keep just $0\le H\le NP$ from this argument. A single-photon effect also has $H\le1$. Lowering $d$ or raising $P$ can only enlarge the interval because $b$ increases with $P$ at fixed $x$. These are necessary conditions. We have no sufficiency or optimality proof. For a known all-positive unit train, the longest delay alone gives $H\ge d/N$. That simpler check already excludes a perfect null when $d>0$.

## The missed control and a second failure

Use $w=1/4$, $N=4$. For a coherent device set $A=vv^\dagger$ with $v=(1,s_1/2,s_2/2,s_3/2,s_4/2)/\sqrt2$ and unit-modulus $s_j$. This unit vector specifies a passive combiner followed by one selected output. The separate-power device has the same diagonal and no cross terms. These give the same $F=0.5$ and $P=0.125$. Compare conventional single-photon probabilities, or classical unit-energy fractions in a linear optical analogue.

| Receiving phases | All-positive $H$ | Best possible $H$ | Simulated rejection fraction |
|---|---:|---:|---:|
| $+,+,+,+$ | 0.5 | 0.5 | 1 |
| $+,-,+,-$ | 0 | 0.5 | 1 |
| $1,i,-1,-i$ | 0 | 0.5 | 1 |
| $+,+,+,-$ | 0.125 | 0.5 | 0 |
| Separate powers | 0.125 | 0.125 | 0 |

The power matrix satisfies all four compressed inequalities. For example it extends on an integer age grid by diagonal weights $0.5w^{\lceil j/4\rceil}$ for $j\ge0$. Each coherent model fails a matrix test. **The last two rows have identical grouped probabilities** even though one admits complete cancellation. Keeping the individual random sign choices would give extra information. A unit probe with the fourth sign reversed gives 0.5 and 0.125 respectively by direct substitution. That diagnostic uses knowledge of this example and was excluded from the registered three-group decision.

## Precision and checks

Under the [prospective design](dark-train-protocol.md) take three groups of 40,000 fresh independent single-excitation trials, randomize scheduling and retain every trial. Control source impurity, timing, recovery, dark rate, attenuation and relative phases. Assume verified slot supports and $w$, and total absolute bias at most 0.002 per measured frequency. Propagate uncertainty in $w$ by using its smallest admissible value. Give sampling error another 0.01 per group. Simultaneous failure probability for the three rates is at most $6\exp(-8)<0.00202$ by Hoeffding. Only one interval decision is planned per device. For a joint five-device claim, the union bound is five times this value.

Use $P_+=\widehat P+0.012$ and $d_-=w\max(0,\widehat F-0.012)$. Reject if $P_+<d_-$ or if the interval from these inputs is disjoint from $\widehat H\pm0.012$. At the nominal calibration the necessary interval is $[0.05543,0.25667]$ versus $[0.04779,0.26561]$ from the determinant alone. The plotted band allows calibration uncertainty, and the bars allow test uncertainty. [Simulation](dark-train-probes.csv) uses 20,000 new synthetic experiments per device with seed 613301, no injected bias. Zero misses in a simulation do not establish perfect power. The earlier [upper-only failure](volume-probes.csv) remains recorded.

The [program](dark-train.py) also checks 240 random complex ordered mixtures at each of 2, 3, 4 and 8 slots, diagonalizes every compressed order difference, and compares inverse diagonals with least-squares projection residuals to $10^{-8}$. It tests all sign combinations, equal-pivot counterexamples and a singular zero-reference control. [Bounds](dark-train-data.csv) use 101 ratios at each size. [Matrix checks](dark-train-tests.csv) record the largest observed inverse-trace ratio among ordered examples and the failing constructed cases.

**Decision.** The equal-step geometry improves a conditional interval and exposes another ambiguity. A rejection challenges the calibrated response and order assumptions jointly. Passing these three rates cannot tell us whether a wave preserves phase in the rest of the device. Conventional interference predicts all five tables. No mechanism for choosing an individual record or setting its action follows.
