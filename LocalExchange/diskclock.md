# 80X · What a clock adds to a disk

[Index](README.md) · [Prior work and test design](diskclock-protocol.md) · [Program](diskclock.py) · [Data](diskclock-data.csv) · [Area](diskclock-grid.csv) · [Trials](diskclock-trials.csv) · [Tilted input](diskclock-control.csv) · [Design](diskclock-risk.csv) · [Replay](README.md#replay)

**The clock can be completely innocent.** Look straight down the direction of the prepared state. The hidden arrow projects onto a disk. Its distance from the center and its direction on the disk are independent. Use the distance for the new height and the direction for the time spent turning. A fresh spin around the detector axis supplies the missing longitude. This device passes *every* time and later-sign comparison to an ideal projected qubit with the same clock law.

Can we avoid the fresh spin? If the clock reports four time intervals, the old angle can supply four separate copies of the full range of longitudes. A finer clock can catch this reuse. An exact continuous clock is too much for a deterministic, piecewise regular update using this one arrow. The relevant cost is how much area the map must cover, counting each copy.

![Reusing a disk angle folds the longitude four times. A fixed tilted analyzer sees all disagreements in the second halves of the four intervals.](diskclock.png)

## Two rotations and a new premise

Take the [transverse input of 80T](midline.md) with pure direction $s$ perpendicular to the first axis $n$. Let $k=s\times n$. The [known uniform disk construction](diskclock-protocol.md) writes the initial arrow as

$$
 x=Y r(\cos\phi\, n+\sin\phi\, k)+\sqrt{1-r^2}\,s .
$$

Here $Y$ is the first sign, $r^2$ is uniform on $[0,1]$, and $\phi$ uniform on $(-\pi/2,\pi/2)$. The three variables are independent and $Y$ is fair. Ignore the null center and boundary with any fixed convention.

1. Rotate around $s$ by $-\phi$ to the nearest extremum of the absolute projection on $n$. At constant angular speed $\Omega$ in radians per second this takes $|\phi|/\Omega$. Record normalized duration $D=2|\phi|/\pi$, uniform on $[0,1]$.
2. Rotate about $n$ to set
$$
 x'=Y\left[r n+\sqrt{1-r^2}(\cos\psi\,s+\sin\psi\,k)\right].
$$
Allow a fixed additional interval for this rotation, choosing its signed speed to reach any target longitude within that time. This overhead can be included in the clock and subtracted by calibration. A fresh uniform $\psi$ makes the conditional distribution the cosine law around $Yn$ independently of the entire clock. Thus $P(Z\ne Y\mid Y,D)=\sin^2(\theta/2)$ at any tilt $\theta$, exactly as for an ideal projector.

This does **not** obey [80V's assumption](relaxclock.md). The initial absolute height can grow at speed $\Omega r|\sin\phi|$ even arbitrarily close to zero. The controller chooses a sense of rotation using a discontinuous sign and knows $s$. Bounded angular speed alone does not entail the axial rate bound or a bounded slope across the decision. We have abandoned that proposed mechanism.

## What one arrow can pay for

Fix a sign. Its input is a quarter sphere of area $\pi$. Suppose the updated arrow $H(x)$ is a deterministic function of the old arrow, locally Lipschitz on countably many pieces up to an input null set. Smooth formulas on open branch interiors suffice. The timestamp is any measurable function of the same input. Require every clock bin of positive probability to give the ideal conditional table for freely chosen later directions. [Pure-state inversion](../Receivers/hemisphere-proof.md) forces the same cosine law on each such bin. For a real-valued stamp it suffices to require this on intervals, by uniqueness of probability measures. The timestamp and outgoing arrow must be independent given the first sign.

For $m$ disjoint positive-probability bins, each preimage must map onto essentially the entire hemisphere around $Yn$, area $2\pi$. Indeed the target density is strictly positive there. By the [classical area formula](diskclock-protocol.md), integrating the absolute surface Jacobian counts the total surface area of these images with multiplicities. Work on disjoint bounded Lipschitz pieces in charts, dropping the input null set. Hence on that sign branch

$$
 \int J_2 H\,dA \ge 2\pi m .
$$

For a common Lipschitz constant $K$ on pieces measured in spherical distances this gives $K\ge\sqrt{2m}$. Neither number measures energy. It counts how much of the sphere a device has to cover in different parts of the record.

Even without a finite integrated bound, for almost every output point the fiber in each bounded Lipschitz piece is finite by the same formula. Use countably many pieces of finite area with bounded Lipschitz constants. Since the outgoing law is absolutely continuous, almost surely the full relevant fiber is at most countable. The conditional distribution of the old arrow given the new one is supported on that fiber, hence so is the clock on its countable image. Independence forces its marginal law on the branch to be purely atomic. **No nonzero continuous component survives.** This also excludes a singular atomless clock law. Nothing constrains an external independent timer, or a device with an additional continuous random variable. Without regularity, splitting the binary digits of a uniform variable can supply independent uniforms, defeating the countability step.

### Sharp area cost for finitely many bins

Divide $D$ into $m$ equal intervals. Let $u=mD-\lfloor mD\rfloor$ and set $\psi=\operatorname{sgn}(\phi)\pi u$. Conditional on each bin this angle is uniform around the circle, independent of $r$. No fresh coin is used. Each bin covers the target hemisphere exactly once up to seams. In the coordinates $(r,\phi)$ the old surface element is $r\,dr\,d\phi/\sqrt{1-r^2}$, the new one $dr\,d\psi$. Since $|d\psi/d\phi|=2m$, the integral is exactly $2\pi m$. The local slope diverges near the disk center. Only the integrated bound is asserted sharp.

## A failed test and a working one

Choose a final direction $\cos(.45)n+\sin(.45)s$. In the **first half of each bin** $\cos\psi\ge0$, so the sign must agree. On all launches the disagreement rate is still .04977645. A matched ideal projection predicts .02488822 for the joint event of a first half and a disagreement. The same result follows for the fresh spin.

If both opposite tilts are pooled as in [80W](earlytilts.md), their random sign symmetrizes $\cos\psi$ in the first halves. Its distribution is then the full-circle cosine distribution. This particular statistic misses the reuse. Keeping the direction labels exposes it. The fixed direction test here compares with a projected state, a stronger premise than 80W's arbitrary qubit. One can choose the direction privately among multiple possibilities while retaining a predetermined sample for this setting.

For a specified four-bin device, take 2,000 independent launches with this final tilt, calibrated pure output in the conventional comparator and independently calibrated rate, fixed overhead and sign sensitivity. Allow .003 total absolute error in the joint event from timing boundaries, first and last signs, wrong state, missed reports and drift. Include all launches. At 16 or fewer challenge the projected-state prediction, above 16 challenge the deterministic four-bin rule. Worst binomial tails are .00000108 and .000170 respectively. Other bins and tilts are diagnostic. This design cannot reject all possible deterministic devices with any finite selection of clock bins.

## Checks and failure away from perpendicular preparation

Run `python3 -B LocalExchange/diskclock.py` in the [replay environment](README.md#replay), seed 80024. Direct Rodrigues rotations agree with disk coordinates within $10^{-12}$. With 400,000 launches the four-bin joint event occurs at rate zero versus .02475 for fresh spin. Pooled opposite directions give .02505 for the deterministic device. The .41-radian held-out tilt and every whole-bin comparison pass .004 absolute tolerance. Finite differences of the two chart derivatives recover the sixteen-bin integrated area to relative error .000006 at finest resolution. The grid error is not monotone.

Feed the unchanged controller an input along $s\sqrt{1-c^2}+cn$. Its new mean squared height is $.5+c^2/4$, since a cosine-distributed arrow about $p$ has second moment matrix $(I+pp^\top)/4$ by the uniform disk. The required value is .5. At $c=.9$ the simulated .8-radian error with fresh spin is .07142 against .15165. Thus this simple construction depends on the preparation restriction.

**Decision.** A time record can consume an additional continuous variable in this class. The standard calculation needs only the projected ray and whatever external clock law is measured. Next ask how a single deterministic disk can supply successive signs for arbitrary preparations and where the price of that reuse enters.
