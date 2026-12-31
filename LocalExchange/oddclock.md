# 64T · Why an odd loop constrains an irregular clock

[Index](README.md) · [Prior work and test design](oddclock-protocol.md) · [Program](oddclock.py) · [Data](oddclock-data.csv) · [Trials](oddclock-trials.csv) · [Replay](README.md#replay)

Pick one half of a beat before taking data. How often can a report land there? An ordinary two-color wave gives a smooth oscillation. A different clock might put most reports into narrow spikes. A loop of **odd** length constrains even that clock.

Each pair of nearly opposite phases puts a lower limit on the two readings added together. A large reading leaves room for its neighbor to be small. A small neighbor in turn requires a large reading after it. Walk around an odd loop and the alternation comes back with the wrong sign. It cannot hide an arbitrarily large difference.

![Limits for several error levels and an irregular response saturating the 15-phase comparison.](oddclock.png)

## The bound uses only two complementary windows

Let $L\ge3$ be odd. Number the relative phases in the order $\phi_j=j\alpha\bmod 2\pi$ with $\alpha=\pi-\pi/L$. This visits each of $L$ equally spaced phases exactly once. For a fixed half circle $H$, let $x_j$ be the probability of a report in $H$ at phase $\phi_j$. Normalize the two complementary windows to sum to one, or count missing reports in the complement and use the same upper budget of one. The ideal numerical design assumes no misses.

Use [64S](dimclock.md) on every neighboring pair. The open probability in $H$ is $(x_j+x_{j+1})/2$. This requires neutral half splitting, reproducible local arm rates and matched phases. With symmetric color error $\epsilon$ and uniform clocks at the selected pure exits, the two closed partials sum in **each** half to $a/2$, where
$$
 a=(1-\epsilon)\sin^2(\alpha/2)=(1-\epsilon)\cos^2(\pi/(2L)),\qquad d=1-a .
$$
Consequently $a\le x_j+x_{j+1}\le 2-a$. Put $e_j=x_j+x_{j+1}-1$. [Odd cycle inversion](oddclock-protocol.md) gives
$$
 2x_0-1=\sum_{j=0}^{L-1}(-1)^j e_j,\qquad
 \boxed{|x_0-1/2|\le Ld/2}.
$$
This needs no density, sinusoid or translation law for the clock. In particular a purely local apparatus suffices. No spacelike correlations or Bell assumptions occur. If the calibrated lower probabilities in $H$ and its complement differ, use the two measured bounds on each sum. For the upper bound use the complement on even edges and $H$ on odd edges. Absolute error $b_j$ in the selected lower probability costs at most $\sum_j b_j$ in $x_0$.

For perfect labels the bound is at most $\pi^2/(8L)$. For a gate of general duty $u$, subtract $2u$ from each pair sum instead. The residual lies in $[-2ud,2(1-u)d]$, hence $|x_0-u|\le Ld$. With perfect labels and arbitrarily large odd loops this proves a uniform reference clock on all intervals. Exact nonzero error makes ever longer loops unhelpful. The approximate optimum length for small $\epsilon$ is $(\pi/2)\sqrt{(1-\epsilon)/\epsilon}$, by minimizing $L\epsilon/2+(1-\epsilon)\pi^2/(8L)$.

## Can the limit be reached?

For the two windows alone, choose $e_j=(-1)^j\min(d,1/L)$. Alternating inversion for each vertex keeps every $x_j$ in $[0,1]$ and reaches the bound clipped at one. Even loops let arbitrary high and low readings alternate. In particular a half-turn alone admits the ideal beat with perfect labels at the level of the partial comparisons.

For the main design even exact translation covariance and testing **all** windows at the chosen shift leave the same loophole. Write $m$ for uniform probability on the circle, $T$ for translation by $\alpha$, $H=[-\pi/2,\pi/2)$, and $P$ for uniform probability on the arc of radius $\pi/(2L)$ centered at $\pi/2-\pi/(2L)$. Define
$$
 M=a m+d\sum_{j=0}^{L-1}(-1)^j T^jP .
$$
The short arcs have disjoint interiors and density $2L$ relative to $m$. Thus $M$ has mass one and is nonnegative if $2Ld\le a$. Even translates lie in $H$, odd ones outside, by reducing $j\alpha=j\pi-j\pi/L$ modulo $2\pi$. Hence $M(H)=1/2+Ld/2$. Since $T^L=I$, $(M+TM)/2=a m+dP$ meets every required lower bound at this shift. This proves sharpness for the **partial comparisons** in that range. A complete optical response obeying [64P](fourphases.md) has much stronger restrictions. The constructed clock demonstrates loss of information when many rates are discarded.

## Proposed measurement and checks

Take $L=15$, $\epsilon=.01$, $\Delta=1$ in the chosen units. Calibrate the split and complementary gate bounds at each phase. Then count the reference half, using incident phase zero, on independent launches. An ordinary filter has density $1+2\sqrt{\epsilon(1-\epsilon)}\cos\theta$ relative to $m$. Drawing the label independently from the ideal clock gives $1+\cos\theta$. Integrating over $H$ gives $1/2+V/\pi$ for these two cases.

| Clock | Probability in reference half | Simulated fraction |
|---|---:|---:|
| Standard joint filter | .563343 | .56480 |
| Worst allowed by these comparisons | .656127 | .65771 |
| Independent reports | .818310 | .81708 |

The registered rejection level is .681127, allowing .01 combined bias and .015 sampling margin. For 100,000 independent launches, the one-sided sampling risk is at most $e^{-45}$ under the bound and below $e^{-3000}$ for a miss under independent ideal draws. This excludes uncertainty in the calibration guarantee. For example allowing .0075 for 15 pure-output lower rates requires each accurate to .0005. Estimating both labels separately within .00025 by independent Bernoulli trials costs up to $\lceil\log(60/.01)/(2(.00025)^2)\rceil$ launches per label and edge for a simultaneous 99% Hoeffding guarantee. The remaining .0025 must cover alignment, loss, timing, preparation and readout errors. It is much more economical to use the [direct test](dimclock.md) when the only alternative is the independent model.

Run **python3 -B oddclock.py**. Seed 64020. A linear program on unrelated phase probabilities and a separate nonnegative translated histogram optimization both give .6561270323 to $10^{-8}$ on 30 and 90 cells. For 10% error the unrelated bound is one while both grids reach only .940656. For 16 settings at step 7 the even loop loses the unrestricted bound while translations still constrain it. Grid optima test the formulas and never count as experimental trials.

The clock that passes one loop has conspicuous spikes. Could a clock that passes **every** phase difference still beat the conventional limit?
