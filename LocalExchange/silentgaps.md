# 90I · The gaps between silent angles

[Index](README.md) · [Prior work and test design](silentgaps-protocol.md) · [Program](silentgaps.py) · [Data](silentgaps-data.csv) · [Polygons](silentgaps-polygons.csv) · [Fields](silentgaps-fields.csv) · [Failures](silentgaps-broken.csv) · [Power](silentgaps-power.csv) · [Replay](README.md#replay)

**A short enough arc protects everything between its ends.** Imagine plotting all rotated copies of a single signal on a circle. Mark two nearby copies that leave a counter silent. A counter with a convex silent region containing zero must also stay quiet inside the triangle joining those marks to the center. Dimming the signal slightly can put a whole arc inside the triangle. Only the long gaps between quiet marks can spoil the count.

![A short chord covers dim targets and a long chord misses some, with exact fixed-end power under three source assumptions](silentgaps.png)

For 72 equally likely dial positions per output the bound recovers most of the sensitivity lost in [90H](twodials.md). The matched power forecast rises from 0.131 to **0.999997** at 4,000 triggers with the same phase errors. Losing 1% of the squared overlap reduces this to **0.854**. These are calculations for an assumed source. No measured records enter them.

## The finite grid

Keep the [90G trine mixer](threequiet.md) and the [90H independent dials and real convex silent regions](twodials.md). Transmission $t=0.33$ is an upper limit for the direct comparison. Use $N$ divisible by 12 here for the number of dial positions, unrelated to any physical action. Let $h=2\pi/N$. Direct settings have output rotations $nh$, mixed settings $(n+1/2)h$. Each may err by $\delta=0.01$ radians and each of the three mixer phases by $\Delta=0.02$ radians. Errors may vary by position but the mixer is common to the two outputs at each selected mixer setting. The rotation at one port cannot depend on the other port's independent dial. The model requires the transfer coefficients to be constant over the admitted waveform.

The [two inversion coefficients](threequiet.md#two-inversions-and-a-count) have magnitude sum at most
$$
q=\sqrt{2t}/\sin(\pi/3-\Delta)=0.9492331\ldots .
$$
Their arguments are nominally odd multiples of $30^\circ$, hence integer steps of this grid. Each argument can move by at most $\Delta$ as in [90H](twodials.md#a-first-bound-for-imperfect-angles). For each mixer pair, each term and each direct rotation, call the rotated mixed signal scaled by $q$ a target. Include the phase of its coefficient and of the direct rotation. The direct field is a convex combination of the two targets and zero since the coefficient magnitudes divided by $q$ sum to at most one.

For each term, targets and mixed angles still alternate around the circle since $\Delta+2\delta<h/2$. At 72 positions the angular clearance is just **0.00363 radians**. Increasing $N$ indefinitely would invalidate this proof at fixed errors.

## Count the gaps

Fix the prior detector state, one port and one mixture. First let zero be silent. Plot the rotations of the actual mixed waveform, with unit radius in its own complex line. If the waveform vanishes the targets are silent automatically. For two consecutive silent positions $l$ grid steps apart there are $l-1$ mixed clicks between them and exactly $l$ target angles in the gap. If
$$
 lh+2\delta\le 2\arccos q,
$$
then all these targets lie in the triangle from the opening picture. Otherwise
$$
 l\ge L=1+\left\lfloor(2\arccos q-2\delta)/h\right\rfloor,
 \qquad \frac{l}{l-1}\le\frac{L}{L-1}.
$$
Summing only over long gaps, the number of potentially firing targets is bounded by the number of mixed clicks times $L/(L-1)$. With one silent position count a single whole-circle gap. With none, the bound is immediate. Here $2\le L\le N/2$.

Write $d$ for the direct click fraction and $f_j$ for each mixed click fraction at that port. A direct click requires at least one of the two targets to be outside the silent region. Thus
$$
 f_j+f_k\ge (1-1/L)d .
$$
If zero fires, the silent rotations must all fit in an open semicircle. Otherwise their finite convex hull contains zero. At most $N/2+1$ positions fit since $2\delta<h$. Hence $f_j+f_k\ge1-2/N\ge1-1/L$, sufficient even in this case.

Apply the [triangle minimization](twodials.md#from-one-port-to-doubles) and independent output choices. In the observed probabilities,
$$
\boxed{\sum_j C_j\ge w D,\qquad w=\tfrac34(1-1/L)^2.}
$$
At $N=72$, $L=8$, $w=147/256=0.57421875$. This is sufficient. No optimality is claimed.

## Why keep the penalty?

A single silent orientation together with the segment from it to zero forms a convex silent set. All $N$ intermediate targets can lie outside that segment even though only $N-1$ undimmed orientations click. This breaks the unpenalized **individual gap estimate**. It does not disprove a stronger double-count inequality by another proof. A second broken control clusters all mixed angles near one direction, violating the calibration hypothesis. Then even a circle of targets with no mixed clicks is possible when the silent set is the convex hull of the cluster and zero.

## What an instrument would record

After each preparation choose one of four routes uniformly and one dial index independently for each port. Keep the route, dial indices, trigger time, two count flags and missed records in a common gate. There is no need to estimate each of the $4\times72^2$ conditional probabilities separately. Score $+147/256$ for a direct double, $-1$ for a mixed double and zero otherwise. Use the [90H evidence rule](twodials.md#count-forecast-and-replay) with this weight, conditional upward bias at most 0.00005 and threshold 200 over 4,000 attempts. Use this **in place of** 90H if also running 90G, for 1% combined false-rejection risk. Calibration must check the largest angle error at every setting, independence of the two drives, transmission, shape changes across frequency, detector reference isolation, recovery and missed gates. A root mean square error alone does not certify the required limit.

The [ordinary photon predictions](threequiet-records.csv) are unchanged by post-mixer phase rotations. For one matched photon per arm, efficiency 0.70 and independent dark probability 0.0001, $D=0.053397$ and each $C_j=0.000091$. The signed mean is 0.007597. With 1% matched $(2,1)$ inputs, fixed-end power becomes 0.97184. These forecasts presume exact nominal transmission and source statistics independently of the one-sided bound used in the classical proof. Loss of mode overlap is a leading sensitivity. A null count test alone cannot diagnose that loss.

## Replay and decision

Run **python3 -B LocalExchange/silentgaps.py** in the [pinned environment](README.md#replay), seed 90009. A general plane convex hull algorithm checked all 4,096 silent subsets at 12 positions, once each for nominal, random and sign-extreme perturbations. The [larger grids](silentgaps-polygons.csv) use contiguous and random subsets. The first development run exposed a near-collinear pair in the hull routine. The code treats rank below two separately with singular-value tolerance $10^{-12}$. Direct waveform propagation tested 1,800 real convex receivers including cases where zero fires. Comparisons use $10^{-9}$. Exact binomial conditioning on **mixed** doubles recovers the earlier 12-position result and agrees with 20,000 independent simulations per held-back source case within six sampling errors plus one count.

**Decision.** A geometric tolerance for scalar phase errors is possible without making the counter smooth. It costs two calibrated independent phase controls. A common phase operation on every field component still does not explain what makes a real detector's silent inputs convex.
