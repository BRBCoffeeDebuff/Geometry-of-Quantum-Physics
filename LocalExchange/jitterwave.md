# 70L · What random delays can resolve

[Index](README.md) · [Prior work and test design](jitterwave-protocol.md) · [Program](jitterwave.py) · [Data](jitterwave-data.csv) · [Grid](jitterwave-grid.csv) · [Random laws](jitterwave-random.csv) · [Continuum](jitterwave-continuum.csv) · [Aliases](jitterwave-alias.csv) · [Trials](jitterwave-trials.csv) · [Replay](README.md#replay)

**A little controlled randomness in when we look can reveal a wave hidden by a regular clock.** In the example below, adding 8 to one frequency leaves every reading on a particular clock grid unchanged. Choose delays throughout the intervals between ticks and the two average match probabilities separate, about 5.07% versus 3.38%.

More generally, a sufficiently high average puts most of the weighted spectrum near one straight line. A few remote outliers can remain. That distinction matters when interpreting a test as evidence for a physical law.

![A regular clock misses frequency shifts. Continuous timing variation reveals them, but a useful guarantee on a narrow band requires high precision](jitterwave.png)

## A finite-duration theorem

Use the three-dimensional isotropic preparation from [70J](fronttrace.md), including $X=c|k|>0,\ Y=\omega,\ M=E_\mu(1/X)<\infty,\ dQ=d\mu/(MX)$ and $A=Y-X,\ B=Y+X$. Two independent Q samples give differences $\Delta A,\Delta B$. Use the [70K](shelltimes.md) weighted scan with auxiliary time $Z=Z_0+U$, where $Z_0$ cancels the required doubled radial differences and U is independently uniform on $[0,h]$. We only need the zeros of the discrete design, so omit its extra shifts. The new kernel is
$$
 g(d)=g_0(d)\operatorname{sinc}^2(hd/2).
$$
The maximum $1+\Pr_Q(X=X')$ remains attainable by both straight laws. Let D be that maximum minus the observed ideal score J. For a frequency tolerance $r>0$, define
$$
 z=hr/2,\quad m=\min\{1/z^2,\ \max(\operatorname{sinc}^2(\min(z,\pi)),1/\pi^2)\},\quad
 p=\min(1,D/(1-m)).
$$
Here $m<1$ bounds the squared sinc at every argument of magnitude at least z, using its monotonicity on the first lobe and its envelope beyond. Then **some line** $Y=b\pm X$ satisfies
$$
 Q\{|Y-b\mp X|\le 2r\}\ \ge\ \max(0,1-p-\sqrt{p/2}).
$$

Indeed pairs with $|\Delta A|>r$ and $|\Delta B|>r$ lose at least $1-m$ from their pair ceiling. This follows by multiplying both positive terms of the Bessel bound in 70K by factors at most m and dropping the negative terms. All other shortfalls are nonnegative. Thus these bad pairs have probability at most p. Choose an anchor with bad mass at most p. Of the remaining samples, one group is within r in A and farther than $2r$ in B, the other within r in B and farther than $2r$ in A. Every pair across the groups is bad by the triangle inequality. The smaller group has mass at most $\sqrt{p/2}$. All remaining good samples fit a single band of half-width $2r$ around one anchor endpoint. For $X\le H$, multiply the exceptional Q mass by MH to bound the original exceptional mass. The conclusion does not bound rms error without tail information, as [70I](beatmass.md) illustrates.

## When there is a continuum of radii

Use only $Z=U$ on $[0,T]$. Exact cancellation at all radial gaps need no longer be possible. At least one of the two endpoint differences has magnitude at least $|X-X'|$. Consequently one squared sinc is bounded by
$$
 \eta=\min\{1,4/(T^2|X-X'|^2)\}
$$
with value one at equality of radii. The other is at most one. On a bad pair replace the latter bound by m with h equal to T. The same concentration conclusion holds with $D=1+E_Q\eta-J$. This upper reference is computable from the radial calibration. It need not be attained. For Q uniform on [1,2] and $a=2/T\le1$, direct integration against the difference density $2(1-u)$ gives $E\eta=4a-3a^2+2a^2\log a$. At T 128 and r .25 the straight spectrum yields an ideal lower bound of .8304 within half-width .5. The exact fraction is one. Large delays suppress the measured rate.

## A comparison an instrument could make

For c one, radii 1,2,3 with weights proportional to radius, a uniform Z on $[0,\pi]$ equals the four-point design plus independent uniform variation of width $\pi/4$. Square-weighting $t=|Z-Z'|$ gives $t/\pi$ density $12u^2(1-u)$ on [0,1]. Program a fresh delay on every trial, set separation equal to the delay in these units, and project onto the original wave. Mean match is $M^2J/(4E|Z-Z'|^2)$ with $M=.5$ and $E|Z-Z'|^2=\pi^2/6$. Standard coherent evolution, classical or quantum, gives the same projection.

A shift of $8n$ for positive integer n on just the third shell is invisible on the $\pi/4$ grid. Under the continuous law the score drops from $4/3$ to $8/9$. The [registered test](jitterwave-protocol.md) compares n one to no shift. At gain .8 and absolute rate bias .0005 the worst rates are .040028 and .027519. Reject the straight law below 400 matches in 12,000 independent launches, counting all misses. Exact worst risks are $5.53\times10^{-5}$ false alarm and $8.74\times10^{-5}$ miss or less. No other examples enter this decision.

This resolves a specific alternative. It does **not** certify narrow bands from 12,000 launches. Here a rate bias of .0005 alone gives score uncertainty about .01697, larger than $1-m$ at r .5. Use an upper confidence limit on D including radial and detector calibration. Independently verify angular response, synchronization and delay distribution. A bound on total variation of the actual weighted timing law bounds its effect on mean K since K lies in [0,1]. A discrete clock has total variation one from a continuous law. A digitized implementation needs a bandwidth or a justified model for continuous variation in actual times, even though the ideal theorem requires no upper temporal frequency.

## Checks

[Simulation](jitterwave.py), seed 70012, uses the frequency formula, direct spherical integration and independent random delays. It checks 1,300 random spectra. Angular and temporal integration are separately refined. At the largest continuous example, 128 nodes give a score of 1.02112 but 256 and 384 agree at 1.02408 within $10^{-9}$. Analytic continuum integrals check the radial correction. Randomized delays at 20,000 and 200,000 samples and 50,000 synthetic batches meet five-standard-error checks. These are model calculations, with no measured departure from standard physics.
