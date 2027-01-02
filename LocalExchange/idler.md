# 60O · Identical signal light can hide a different preparation

[Index](README.md) · [Prior work and test design](idler-protocol.md) · [Program](idler.py) · [Data](idler-data.csv) · [Controls](idler-tests.csv) · [Efficiency scan](idler-scan.csv) · [Replay](README.md#replay)

The signal counters alone cannot tell these preparations apart, even if they run forever. The difference appears when we compare their readings with an earlier flash on another channel. That comparison is possible with ordinary on/off counters. It uses a [known test of nonclassical light](idler-protocol.md). It does not count individual units of action or demonstrate entanglement.

![Signal-only records agree while a reference score changes sign at adequate efficiency](idler.png)

## Two sources and the same readout

Use two matched pulsed modes on each side. On the reference side record whether **either** mode triggered a bank, $H=0,1$. After that reading, choose one of the [three passive settings](prism.md) uniformly on the signal side. Split **each** output equally against vacuum. Pool the reflected outputs in bank A and the transmitted outputs in bank B. Each bank returns a single bit. Every pump pulse defines a trial, including pulses for which nothing fired.

1. **Paired numbers.** Take two independent signal–reference pairs with number state amplitudes $\sqrt{1-z}\,z^{n/2}$ on $|n,n\rangle$, $z=\mu/(1+\mu)$. The signal alone has two independent thermal occupations with mean $\mu$ each. Erasing all coherences in that joint number basis gives a separable correlated mixture with the same results in this test. The reference measurement is diagonal.
2. **Correlated waves.** Draw two circular complex Gaussian amplitudes of mean intensity $\mu$ each. Put these amplitudes in the signal and their complex conjugates in the reference. Use ordinary independent Poisson photodetection given the fields. Equivalently, standard quantum mechanics uses the corresponding mixture of coherent states. Each side alone has exactly the same thermal state as for the paired source.

Use $\mu=0.08$ per mode, signal efficiency $s=0.8$, reference efficiency $h=0.75$, and independent dark probability $d=10^{-4}$ per bank per gate. Efficiency includes propagation and the timing acceptance. Illustrative windows are 2 ns per bank relative to the pump with separate calibrated path delays. Delay the signal long enough for the late choice. Assign coincidences by common pump index, never by the closest timestamp. Use, for example, 200 ns between trials only if measured recovery and afterpulsing tests justify independence at that spacing. Measure backgrounds in blocked gates. Keep raw times, live flags and all eight outcomes.

## Predictions

| Fraction of all pump trials | Correlated waves | Paired numbers |
|---|---:|---:|
| No signal bank | 0.883141 | 0.883141 |
| Exactly one signal bank | 0.111423 | 0.111423 |
| Both signal banks | 0.005436 | 0.005436 |
| Reference fires | 0.110093 | 0.110093 |
| Reference and no signal bank | 0.091848 | 0.019675 |
| Reference and exactly one bank | 0.017144 | 0.085279 |
| Reference and both banks | 0.001101 | 0.005139 |
| Mean score | −0.037902 | +0.030233 |

The score per pump pulse is $S=H(\mathbf1_{A\ne B}-1/2)$. It is zero if the reference is quiet. The denominator always includes every pulse. For classical mixtures of coherent fields, assume independent arms conditional on a complete classical preparation, with identical click probabilities $p$. Then the chance of exactly one bank is $2p(1-p)\le1/2$, even for an arbitrarily correlated early reference that updates the preparation probabilities. This is the two-bin case of [Sperling et al., Eqs. 1–2](https://arxiv.org/pdf/1701.07640#page=2). The predicted positive mean for paired light violates this classical model. The geometric routing rule has no independent conversion of a fractional deposit to this table.

### Full distribution without a single-pair approximation

For any subset of counters let $i,j,k$ be inclusion bits for $H,A,B$ and $y=s(j+k)/2$. The probability that **all members of that subset** are quiet is

$$
(1-d)^{i+j+k}
\begin{cases}
[1+\mu(1-(1-ih)(1-y))]^{-2} & \text{paired numbers},\\
[1+\mu(ih+y)]^{-2} & \text{correlated waves}.
\end{cases}
$$

For pairs, the total number $N$ has probabilities $(N+1)(1-z)^2 z^N$. A reference–signal pair evades all queried banks with probability $(1-ih)(1-y)$. Summing the geometric derivative gives the first line. The second line is the Laplace transform of the sum of two independent exponential intensities. Inclusion–exclusion gives the [eight-cell table](idler-data.csv). Omitting either side makes both expressions agree. Neither depends on a passive signal setting, since both banks accept every signal mode equally and passives preserve the total. This test would work even with the mixer removed. It isolates what the reference adds.

Check reference rates, missing records, and clock histograms unconditionally for dependence on the late setting. Unexpected dependence calls for a timing, leakage and readout investigation. These are local preparation and detection tests, with no Bell-local explanation or timing dynamics implied.

### Prospective decision and weaknesses

For bank probabilities differing by at most 0.05 on every allowed classical input, put $\bar p=(p_A+p_B)/2$. The exclusive probability is $2\bar p(1-\bar p)+(p_A-p_B)^2/2$. Bound the mean score under the null by $0.05^2/2+0.002$, allowing 0.002 remaining upward bias. This requires an independent response envelope across the allowed modes, times and brightnesses. Equal average efficiencies alone are inadequate.

Use one primary test pooled across settings, 50,000 independent launches. Reject the conditional independent classical bank model if the lower observed mean, assigning missing records $-1/2$, exceeds

$$
0.05^2/2+0.002+\sqrt{\log(100)/(2\cdot50000)}=0.01003614\ldots .
$$

Conditional on calibration, the one-sided false positive risk is at most 1% by Hoeffding since the score range has length one. A score below this cut need not favor a classical explanation. At 35% signal efficiency the pair prediction is already $-0.0140$. A null precise enough to exclude the positive prediction tests the stated preparation and detectors. No new prediction beyond standard optics is made.

**Broken detector retained.** With classical waves at $\mu=0.55$, electronically redirecting every double hit to a single randomly chosen bank gives score $+0.05857$. This violates conditional independence and fakes a signal. Use simultaneous independent bright test pulses, separate timestamp hardware and recovery scans to bound such vetoes. The [controls](idler-tests.csv) compare the closed form against explicit multinomial routing through 4, 16 and 48 pairs and independent generalized Gauss–Laguerre integration at the same orders. The bright pair case misses a probability by 0.02086 through four pairs. At 48 all cell errors are below $10^{-14}$. A separate field check uses seed 712 on 2,048 samples to verify norm preservation, without estimating any event rate. The [efficiency scan](idler-scan.csv) is illustrative. All values here are computed, with no collected observations.
