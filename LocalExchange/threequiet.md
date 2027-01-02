# 90G · What two silent waveforms tell us

[Index](README.md) · [Prior work and test design](threequiet-protocol.md) · [Program](threequiet.py) · [Data](threequiet-data.csv) · [Fields](threequiet-fields.csv) · [Limits](threequiet-extreme.csv) · [Failures](threequiet-failures.csv) · [Records](threequiet-records.csv) · [Power](threequiet-power.csv) · [Replay](README.md#replay)

**A way to test pulses of unknown shape.** A detector listens to the whole pulse. If two sounds would each be too faint to set it off, would a weighted average of them stay quiet? Ask for the same property after shifting either wave's phase. A detector that compares filtered energy or the largest filtered amplitude with a threshold has this property. The two detectors can listen for entirely different shapes.

Try three equal mixtures, turning a phase dial by a third of a circle each time. Any two mixtures at one port can be combined on paper to recover that port's dim direct signal. So if the direct signal fires a detector, the detector can miss at most one mixture. With two detectors and three mixtures there is always a mixture that fires both. We need measure only one randomly chosen setting per trigger.

![Three points on a circle give the same chord, with a sharp bound reached by two different sensors](threequiet.png)

The maximum safe direct transmission is **37.5%**. A proposed experiment uses 33%. Ordinary two-photon optics predicts about **5.34%** doubles in that dim setting and **0.0091%** at each full setting. Those are predictions for a specified source and detector.

## Exactly what counts as quiet

Allow arbitrary classical complex wave histories $A,B$, including time, polarization and frequency dependence. Mix them with the same scalar coefficients throughout. Detector $a$ has a set $S_a$ of incident fields producing no count. Condition on the past, the source and any shared or private random seeds assigned independently of the current choice. Each detector uses only its own present output and that prior information. The same set must apply to every setting. An empty set allows an always-on detector. Otherwise assume
$$
 X,Y\in S_a,\quad |\alpha|+|\beta|\le1
 \ \Longrightarrow\ \alpha X+\beta Y\in S_a .
$$
This is convexity and global phase invariance. A nonempty such set contains zero by averaging opposite phases. Intersections preserve the property. It includes any bank of linear filters followed by a count if **any** filtered norm exceeds its threshold, including integration or a peak over time. It also permits random thresholds with shared fluctuations. The conditional representation by such sets is a substantive assumption. A phase-invariant average response alone does not establish it.

## Two inversions and a count

Use $\zeta_j=e^{2\pi i j/m}$, mixed fields $X_j=(A+\zeta_j B)/\sqrt2$, $Y_j=(A-\zeta_j B)/\sqrt2$, and direct fields $\sqrt t A,\sqrt t B$. For $j\ne l$,
$$
\sqrt t A=\sqrt{2t}\,\frac{\zeta_l X_j-\zeta_j X_l}{\zeta_l-\zeta_j},\qquad
\sqrt t B=\sqrt{2t}\,\frac{Y_j-Y_l}{\zeta_l-\zeta_j}.
$$
The sum of coefficient magnitudes on either side is $2\sqrt{2t}/|\zeta_l-\zeta_j|$. With three settings every chord has length $\sqrt3$. Thus a direct double implies at least one mixed double whenever $t\le3/8$, including equality. Averaging indicators gives the observed conditional probability inequality
$$
\boxed{D\le C_0+C_1+C_2.}
$$

For $m=2k+1\ge3$ the pairs $j,j+k$ modulo $m$ form one odd cycle since $k$ and $m$ are coprime. A detector that fired on the direct signal cannot miss both ends of an edge for
$$
 t\le\tfrac12\cos^2(\pi/(2m)).
$$
The missed vertices are separated by at least one other vertex along the cycle, so there are at most $k$ of them. The two detectors together cannot miss all $m$. This proves $D\le\sum C_j$ without assumptions on the number of temporal bins.

### A limiting input and two broken controls

Partition the dial into a consecutive block of $k+1$ phases and the remaining $k$. Write their midpoints as $x,y$ and half-spans as $r,s$ using angles in $[0,2\pi)$. Use two time bins,
$$
A=(1,e^{iy}\cos s),\qquad B=(-e^{-ix}\cos r,1).
$$
The first port reads only bin one and the second only bin two. On the first block the first reading is at most $(1+\cos^2r-2\cos^2r)/2=\sin^2r/2$. On the second block the second reading is at most $\sin^2s/2\le\sin^2r/2$. Both direct readings are $t$. Since $r=\pi k/m$, a power threshold strictly between the cap and any higher $t$ breaks the comparison. This proves sharpness for these signed settings and this class of receivers.

* **Requiring every window.** For $m=3$, set $A_j=1,B_j=-\overline{\zeta_j}$ in three separate bins. Require every bin's amplitude to exceed 0.2. Each mixture loses a different bin at the first port. The dim control passes both. The silent region fails convexity.
* **Reading one quadrature.** Take $A=(1,1)$ and $B=(2,1)$. Compare the real part in the first bin of port one and second bin of port two with 0.2. At $j=0$ port two misses. At the other settings port one misses. Each silent region is a half-space. It changes under phase rotation.

These failures give a laboratory challenge. Use repeatable probe waveforms with independently calibrated intensity and phase. Look for two silent inputs and a phase-adjusted convex average that fires, scan the absolute output phase, and try the two controls. With fluctuating thresholds an individual inconsistent triple from separate trials need not describe one hidden state. A family of measured marginal probabilities must be compared under the same preparation. These diagnostics can refute the premise. Passing finitely many probes cannot certify an unrestricted set of histories.

## Proposed comparison

Use one photon in each input, fixed wave packets, efficiency 0.70 and independent dark probability 0.0001 in each fixed gate. With phase errors bounded by 0.02 radians at each full setting the minimum chord is at least $2\sin(\pi/3-0.02)$. The safe transmission remains above 0.35. This covers scalar phase errors only. Verify the transfer matrix across the admitted modes and check that switching does not change the pulse envelope. Control source occupations, indistinguishability, dead time, delay and lost records as in [90E](dimroute.md#quantum-comparator-and-how-to-count).

For the matched photon pair the two ways to split at the mixer have opposite amplitudes. Direct routing separates the photons. With independent detection the [complete probabilities](threequiet-records.csv) are

| Setting | Neither | First only | Second only | Both |
|---|---:|---:|---:|---:|
| Each mixture | 0.089982 | 0.454963 | 0.454963 | 0.000091 |
| Direct | 0.591243 | 0.177680 | 0.177680 | 0.053397 |

On every trigger choose uniformly among four settings. Score $Y=+1$ for a direct double, $-1$ for any mixed double and zero otherwise. With conditional upward bias bounded by 0.00005 the product of $(1+Y/2)/(1+0.00005/2)$ has mean multiplier at most one under the classical assumptions. Reject that joint model upon reaching 200 within 2,500 triggers. This allocates 0.005 error to the design and reserves 0.005 for one alternative. The nominal mean score is 0.013281.

## Reproduction and decision

Run **python3 -B LocalExchange/threequiet.py** in the [pinned environment](README.md#replay), seed 90007. Every majority subset was checked by matrix inversion through 13 settings. Direct propagation through 9,000 random field and filter cases including zero inputs passed with tolerance $10^{-9}$. Independent polynomial expansion of the two creation operators gives the [90E split law](dimroute.md#quantum-comparator-and-how-to-count). [Fixed-end power](threequiet-power.csv) by binomial conditioning was 0.99993 with matched photons, 0.96071 and 0.33436 after 1% and 3% overlap losses, and 0.99020 with 1% matched $(2,1)$ contamination. Each case also has 20,000 multinomial simulations and a sampling error. No experimental counts enter the calculation.

**Decision.** The chord argument dispenses with assumptions about pulse shape and temporal resolution. In return it assumes the stated geometry of each detector's silent inputs and scalar mixing across the signal. Neither the quantum count law nor the existence of a fixed action quantum was derived.
