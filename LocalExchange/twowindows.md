# 79Z · Two windows and one unknown edge

[Index](README.md) · [Prior work and test design](twowindows-protocol.md) · [Program](twowindows.py) · [Data](twowindows-data.csv) · [Margins](twowindows-control.csv) · [Trials](twowindows-trials.csv) · [Replay](README.md#replay)

**Look at two sizes of window on the same painted ball.** A single view can be misleading. Slide a straight edge across a window and it can cover exactly one quarter. Make the window four times smaller without moving its center. That same edge is now too far away. Even a little bending leaves a detectable discrepancy.

There is an important catch. A perfectly smooth surface can carry very fine stripes. A strong twist gave us 24.67% and 24.98% in the two views. Without an independent limit on how the surface can deform, this test would mistake that memory for fresh randomness.

![Bounds for a nearly straight edge of unknown offset and measured fractions from rotated caps and a strongly twisted cap.](twowindows.png)

## What to count

Use independent pairs of launches. Reinitialize the memory before each pair. At each launch mix one excitation with a vacuum input and count the two outgoing modes in a preassigned time gate. The first squared transmission to A is $1/4$. Choose the second **after** the update, with transmission .0064 or .0004. The same field map must apply whichever choice follows. With independent ideal preparations the quantum AA rates are .0016 and .0001. Independent classical ranks give the same. A programmable classical two-mode memory with explicit threshold electronics is the most direct place to test the geometric hypothesis.

Record the full pair of labels including misses and coincidences. For the statistic only, let $Y_j$ be one for A alone in gate $j$, zero otherwise. Use every pair, with score

$$
 D=Y_1Y_2-\tfrac14 Y_2.
$$

The ideal independent mean is zero. For the [closed memory](polememory.md) with uniform terminal area write $F_r$ for the fraction of first A among second A in a cap of probability $p=r^2$. Then $E D=p(F_r-.25)$. The test uses this **unconditional** score. It never divides by the observed number of rare events.

## A finite inequality

Let $s=(s_x,s_y,s_z)$ be the terminal sphere. Flatten the region around its north pole with

$$
 X=\frac{(s_x,s_y)}{\sqrt{2(1+s_z)}},\qquad
 s=(2X\sqrt{1-|X|^2},1-2|X|^2).
$$

Normalized area becomes $d^2X/\pi$ because the squared radius is $(1-s_z)/2$ and the angle is unchanged. A cap of probability $p$ is a disk of radius $\sqrt p$. All coordinates and constants here are dimensionless.

**Calibration premise.** On $|X|\le R$ the first label A has the sign test

$$
 d+n\cdot X+e(X)\ge0,\qquad |n|=1,\qquad |e(X)|\le k|X|^2,\qquad kR\le .07 .
$$

The same unknown $d,n$ apply to both choices. This follows, for example, for a smooth defining score $g$ with nonzero gradient at zero if $\sup\|D^2g\|/(2|\nabla g(0)|)\le k$. Divide the Taylor formula by that gradient magnitude. A constant sign on the disk trivially satisfies the conclusion. Mere smoothness gives no such numerical certificate at a specified radius.

For the signed offset $u$ in radius units a disk cut by a line has area fraction

$$
 G(u)=\tfrac12+(\arcsin u+u\sqrt{1-u^2})/\pi
$$

with $u$ clipped to $[-1,1]$. Integrate the chord density $2\sqrt{1-u^2}/\pi$. Bounding the unknown error on each disk by $kr^2$ encloses the patch between two linear cuts, so

$$
 G(d/r-kr)\le F_r\le G(d/r+kr).
$$

If $d/R\ge-.175$, then $F_R\ge G(-.245)>.3456$. Otherwise $F_{R/4}\le G(-.6825)<.1022$. In particular

$$
 \boxed{F_R\ge.34\quad\text{or}\quad F_{R/4}\le.16.}
$$

This is a disjunction covering an unknown offset. It uses the same boundary at both settings. A mixture of resets with a randomly wandering offset need not satisfy it. An earlier-label fraction of .25 at both settings is separated from the certified model by at least .09 in one of them.

For a check, rotate the old patch to $\sqrt{1-h^2}\,s_x+h s_z\ge .5$. Its normalized score has $d=(h-.5)/(2\sqrt{1-h^2})$ and the linear coefficient along the first coordinate is one. The remaining terms are bounded by $k|X|^2$ with $k=|h|/\sqrt{1-h^2}+R/(1+\sqrt{1-R^2})$. All 25 tested rotations qualify at $R=.08$. At $h=.47$ the fractions are .35593 and .03122.

## A possible rejection, conditional on independent calibration

Fix 1,250,000 pairs at the larger window and 20,000,000 at the smaller. Use externally randomized choices hidden from the memory until after the update. Conditional on the settings use independent pairs and a common stable reset. Allow a total mean-score error at most $.005p$ and require $E Y_2\le1.01p$. Reject this certified memory only when **both**

$$
 \bar D_{\rm large}<.045p_{\rm large},\qquad
 \bar D_{\rm small}>-.045p_{\rm small}.
$$

Under the memory at least one mean lies on the other side of its threshold by $.04p$ or more. The variable has range length one, variance at most $E Y_2$, and $Np=8000$ for each sample size $N$. The one-sided Bernstein probability of crossing that threshold is bounded by

$$
 \exp\{-8000(.04)^2/[2(1.01+.04/3)]\}<.002 .
$$

The joint rejection cannot be more probable. For the independent model the chance of missing either condition is below .004 by a union bound with the same calibration. This is one preregistered comparison. The simulated maps below are diagnostics. The bounds assume the stated calibration holds. A statistical certification needs its own simultaneous coverage budget, for example at most .005 additional failure probability.

Calibrate the programmed map with independent input rays and phase-sensitive tomography, bounding derivatives over the whole disk using a validated generator and uncertainty bounds. A sparse fitted curve alone cannot certify the Taylor remainder. Independently check the uniform input, area conservation, phase stability, both splitter settings and independence between pairs. Unknown inaccessible memory prevents this certification in a generic photon experiment. A failure of calibration leaves the test inconclusive.

For counting hardware, measure the photon number mixture, splitter loss, detector efficiencies, dark events, afterpulsing and timing response separately. For example let $H$ be the generating function of photon number entering the occupied port and $a,b$ the per-photon probabilities of registered A and B in live gates including losses and window acceptance. With independent dark probabilities $d_A,d_B$, the no-A and no-B rates are $(1-d_A)H(1-a)$ and $(1-d_B)H(1-b)$. The neither rate is $(1-d_A)(1-d_B)H(1-a-b)$. Subtract neither from no-B for A alone and from no-A for B alone. The remaining probability is coincidence. Space gates beyond recovery and bound residual correlations using time-tagged blank and reference pairs. Translate all errors into the moment budget, only $2\cdot10^{-6}$ in the smaller window. The design assumes this can be achieved. No hardware has been certified here.

## Attempt to break the test

Rotate the old cap normal to $(1,0,1)/\sqrt2$ and twist around the horizontal axis by $K s_x$ radians with $K=10000$. At fixed $x=s_x$ this is an angular translation. It preserves area, is smooth even at the axis, and has a smooth inverse. In terminal coordinates the old condition is

$$
 (x+s_z\cos(Kx)-s_y\sin(Kx))/\sqrt2\ge .5.
$$

This violates the proposed two-window disjunction **without** its calibration premise. Numerically the fractions are .246725 and .249809. The north pole is strictly inside the earlier patch, so eventually the fraction must go to one as the window shrinks. The limiting result survives.

Run `python3 -B LocalExchange/twowindows.py` in the [replay environment](README.md#replay), seed 79026. Direct uniform disk samples of size 360,000 per radius are shared across maps. Independent integration at fixed $x$ writes $(s_y,s_z)=\sqrt{1-x^2}(\sin\theta,\cos\theta)$ and intersects two periodic angle intervals. The last refinement changed the fractions by less than $.00000061$. Direct samples differed by at most .00154. These are numerical checks. Separately, 20,000 multinomial repetitions per scenario simulate all four binary cells with specified probabilities. Both independent cases and the strong twist met both rejection conditions in every simulated run, and neither adverse boundary case did. The proof supplies the error bound even when the simulation sees zero failures.

**Decision.** A finite comparison for calibrated devices. The twist defeats any reading of this particular test as a general discriminator. The next issue is whether a smooth area-preserving map can match independence exactly on an entire range of accessible settings.
