# 87I · Many commands need no new random draw

[Index](README.md) · [Prior work and test design](turnentropy-protocol.md) · [Program](turnentropy.py) · [Data](turnentropy-data.csv) · [Joint fields](turnentropy-cuts.csv) · [Phase tallies](turnentropy-trials.csv) · [Test](turnentropy-phase.csv) · [Replay](README.md#replay)

**How often a controller changes its mind tells us little about where its randomness came from.** After a rare first answer a controller needs a wide range of movements to make the next power split look fresh. The wave's own relative phase can select the movement. In that case one can predict which half the next power split will fall in before the wave moves.

![The necessary and constructed command entropies increase with rarity. A phase comparison exposes deterministic control despite matching click tables.](turnentropy.png)

## A lower bound on the command, with a caveat

Read the [two-mode wave](firstcap.md) at first gain $0<p\le1/2$. On A the initial state is in a spherical cap of radius $a=2\arcsin\sqrt p$. Each command $C$ from a countable list selects a deterministic map of stretch at most $K\ge1$ on this cap. Commands can be chosen from the initial state or from outside. Hold the first setting fixed. Require independence of the second label at **every** later gain, hence a uniform second rank given A. Denote the corresponding polar angle by $Y$. Its density in radians is $\sin y/2$ on $[0,\pi]$.

Each command covers an angle interval of length at most $2Ka$. Hence with conditional discrete entropy in bits,

$$
 H(C\mid A)\ge\max\{0,\log_2(e/(2Ka))\},\qquad
 |\operatorname{supp}(C\mid A)|\ge\lceil \pi/(2Ka)\rceil .
$$

The support bound follows by covering. For the first bound the differential entropy of $Y$ is one nat, since at uniform rank $u$ its density is $\sqrt{u(1-u)}$ and $\int_0^1-\ln u\,du=1$. Conditional on any positive-probability command the density is absolutely continuous and entropy is at most the log of its available length. Equivalently bound the relative entropy of each conditional law to the target by integrating its log density and subtracting the target log density. Averaging gives mutual information at least $1-\ln(2Ka)$ nats, bounded by the command entropy. Infinite entropy is harmless for this lower bound. This is a [standard information inequality](turnentropy-protocol.md).

The bound concerns the variability of **which command** was used. It need not bound the information newly supplied to an apparatus that already knows the wave.

## Attainment within a constant number of bits

Begin with a uniform initial sphere. Work on either first label, denoting its probability by $s=p$ or $1-p$. Measure angular distance $r$ from its cap pole. Then $t=(1-\cos r)/(2s)$ is uniform on $[0,1]$ conditional on the label. The relative azimuth as a fraction of a turn is uniform independently of $t$ by the [equal-area coordinates](turnentropy-protocol.md).

Divide each target hemisphere into $n=\lceil\pi/(2K\sqrt{s})\rceil$ polar strips of equal angular width. Assign each strip its **area fraction on the sphere**. Choose a strip by partitioning the old azimuth in these proportions, in north-to-south order. Alternatively use an external independent uniform number with the same assignments.

On a strip at polar distances $\ell,h$ from its nearer pole, $0\le\ell<h\le\pi/2$, set the output distance $y$ from that pole by
$$
 \cos y=(1-t)\cos\ell+t\cos h.
$$
Send the result to one fixed meridian. This gives a uniform rank within the strip. Averaging with its assigned area makes the whole second rank uniform after **either** first label. Thus all two-reading label tables at this setting match fresh classical thresholds and independent quantum measurements.

Check the map of a fixed strip on the entire input cap. The formula gives $\sin y\ge\sqrt t\sin h$ by concavity of $1-x^2$, and $\sin r\le2\sqrt{st}$. Consequently
$$
 |dy/dr|=\frac{(\cos\ell-\cos h)\sin r}{2s\sin y}
 \le\frac{\cos\ell-\cos h}{\sqrt{s}\sin h}
 \le\frac{h-\ell}{\sqrt{s}}\le K .
$$
The bound extends to endpoints by continuity. Distance to a pole is 1-Lipschitz. Each prescribed map has the promised stretch, although **selection** changes discontinuously along sector edges. At a pole use any tie convention of zero area.

For fixed $K$, as $p\downarrow0$ the lower bound and the construction's upper bound $\log_2(2n)$ are both $\frac12\log_2(1/p)+O_K(1)$. At $p=1/16$, $K=1$, at least 1.427 bits are necessary and the 14-command construction uses 3.609. Conditional on the initial wave the stored-phase controller has **zero** new entropy. These costs are per rare answer. Serial operation, the gain input, precision and record erasure require separate accounts.

## Checks and an observable difference

The simulation draws normalized complex Gaussian pairs, executes both controllers and reads powers. Direct integration by radial distance agrees with the target to $10^{-8}$ in all analytic controls through rarity 16 bits. Endpoint-inclusive radial grids away from zero check the derivative. Across the [120 joint fields](turnentropy-cuts.csv), each from 250,000 starts per case with seed 8709, the simultaneous 99% radius is .004492 rounded up. The largest deviations are .00108 for phase and .00198 for external control, rounded up. A failed version assigning equal probabilities to equal angular widths misses by .07856. Near a pole such strips have less area.

The first half of the initial azimuth is exactly the event that the next rank lies in the northern half for the phase controller. A fresh command gives agreement probability one half. For a programmable wave bench monitor the sign of the initial relative quadrature by interference before the switch, and record the final power hemisphere on every start. Keep all triggers. Calibrate perturbation from the tap, phase sign, alignment and any ambiguous readings within .02 total error probability. With $p=1/16$ reject the independent prediction at 122 or more matches out of 200 independent starts. The exact binomial size at worst .52 is .00644 rounded up, and power at .98 exceeds .999. The separate [simulated blocks](turnentropy-phase.csv) yielded 200 and 100 matches. A new independent photon has no assigned hidden phase sign in this comparison.

**Limit.** The calculation supplies an economical entropy scaling for command selection. It sends the wave to a meridian and erases within-sector azimuth, so it neither preserves area nor explains a physical reset. An arbitrary mixture of classical rules remains more complicated than the product prediction. The next check is what reversibility actually excludes.
