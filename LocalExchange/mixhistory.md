# 90K · When pulse shape stops choosing the record

[Index](README.md) · [Prior work and test design](mixhistory-protocol.md) · [Program](mixhistory.py) · [Data](mixhistory-data.csv) · [Random mixing](mixhistory-simulation.csv) · [Controls](mixhistory-controls.csv) · [Fields](mixhistory-fields.csv) · [Tails](mixhistory-tails.csv) · [Records](mixhistory-records.csv) · [Power](mixhistory-power.csv) · [Replay](README.md#replay)

**Change the shape after the paths interfere.** The [ten-window construction](everytable.md) puts cancellations at carefully chosen times. If we mix all the temporal modes afresh and independently at the two outputs, a classical wave of any starting shape emerges with a uniform random direction and its original total energy. The same trick leaves the number of photons in each output port unchanged in lossless quantum optics. A counter still sees a detailed waveform. It can no longer rely on the source to arrange where a particular dark window falls.

The location of the mixers matters. They must act after interference, within each port, with no light exchanged between the two ports. Mixing the inputs first could change the physical photon overlap. Random phase switches or mere relabeling of time slots can leave every intended cancellation intact.

![A single untouched mode spoils the two-window test and the calibration cost rises with the number of modes](mixhistory.png)

## Exact comparison

Use arbitrary incident fields $A,B\in\mathbb C^d$ with all accessible coordinates included. Choose uniformly between the four balanced [90E](dimroute.md) mixtures with phases $j\pi/4$ and the direct control $\sqrt t(A,B)$, $t=0.33$. The earlier comparison gives a full setting at which **each** mixed norm dominates its corresponding direct norm. In fact, with phase error at most 0.01 radians the direct-to-full norm ratios at that setting are bounded by
$$
 r=\sqrt{t/t_*}=0.883041\ldots,\qquad t_*=\tfrac12\cos^2(\pi/8+0.01).
$$
This follows by applying the power comparison at the larger $t_*$, then attenuating further. Write it as $a\le rb$ for direct norm $a$ and full norm $b$ to include zero outputs. Keep exact balanced splitting and the same scalar transfer over all modes for this bound.

After that transformation use independent uniform unitary matrices on the two $d$-dimensional output spaces, independent of the source, counter state and earlier trials. The uniform distribution here is Haar measure. For any fixed nonzero waveform the normalized result is uniformly distributed on the complex unit sphere. Conditional on the past and incident fields we can average the response over **the same pair of unit directions** at direct and mixed settings. This is a coupling for the proof. The experiment draws fresh transformations each time.

Suppose the conditional double probability for a given pair of shapes is nondecreasing when either shape is scaled up. Allow a joint response and arbitrary shared randomness independent of the current choices. Assume no information about the choice reaches the detectors except through the two fields. For each pair of directions the good full setting dominates the direct route, so $D\le\sum_j C_j$. This includes receivers requiring every time bin to pass. Convexity of silence and phase invariance are no longer needed. One fixed unitary, even if chosen randomly at the start of a run and then known to the source, is insufficient.

## Calibrated approximation

For the numerical guarantee strengthen the response to a common nondecreasing function of the individual bin energies at both ports. Assume the actual transfer can be coupled to independent ideal uniform transforms within operator norm $\epsilon=0.0002$ on every admitted signal. This can describe rounding a randomly chosen target to hardware settings and includes the error of implementing them. Uniformity of a few average intensities does not certify the assumption.

Use the same ideal unit direction $u$ for a given port in the comparison. This can be realized by composing a uniform unitary with a fixed rotation taking one normalized incident vector to the other, separately at each port. The actual full amplitude in a bin is at least $b(|u_i|-\epsilon)$ in magnitude. The actual direct one is at most $a(|u_i|+\epsilon)$. Ordering therefore holds in every bin with
$$
 |u_i|\ge x=\epsilon\frac{1+r}{1-r}=0.0032200\ldots .
$$
When $b=0$ both outputs vanish. The squared coordinates are uniform on the simplex. If $dx^2\le1$, removing a lower cutoff $x^2$ from all of them leaves a simplex scaled by $1-dx^2$ in $d-1$ dimensions. For two independent directions the failure probability is bounded by
$$
 \beta=1-(1-dx^2)^{2(d-1)}\le2d(d-1)x^2 .
$$
Thus $D-\sum C_j\le\beta$. Only the one good setting needs this comparison, even when its identity is hidden. With equal choice of five routes, the conservative contribution to the mean signed score at $d=10$ is **0.00037327**, leaving just 0.00012673 of the 0.0005 budget for other upward biases. No physical system is assumed to attain this specification.

## Direct checks and an incomplete mixer

For a detector requiring every bin energy to exceed its own threshold $h_i\ge0$, a uniformly mixed nonzero field of total power $P$ succeeds with probability
$$
 \left(\max(0,1-\textstyle\sum_i h_i/P)\right)^{d-1}
$$
for $d\ge2$. This is the same simplex-volume argument. The two-port probability here is the product for separately thresholded, independent rotations. The general inequality needs no such detector factorization.

Use $A=(1,1,0,\ldots)$ and $B=(e^{7\pi i/8},e^{3\pi i/8},0,\ldots)$. Leave the first coordinate untouched and mix all the others. At each port require the first coordinate and the total of the rest to exceed 0.25 each. These quantities are unchanged by the available mixing. Direct succeeds on every shot. Every full setting fails in one of the two groups by [90E](dimroute.md#a-failure-when-the-counter-sees-more-of-the-pulse). Even random permutations fail for two bins with equal thresholds. With both modes fully mixed in that two-bin example, the direct double probability instead falls to $(1-0.5/0.66)^2=0.05877\ldots$ and the four full probabilities easily cover it.

Run **python3 -B LocalExchange/mixhistory.py** in the [pinned environment](README.md#replay), seed 90011. Direct complex propagation and Gaussian matrix orthogonalization checked 20,000 randomizations per dimension at three threshold patterns, with common random numbers across routes. A separate exponential simulation used 400,000 pairs of directions per dimension for the small-coordinate tail. All frequencies were within five standard errors plus one count. The 4,000 field checks include zero power, imbalance and extreme mixer phases. Algebra tolerance $10^{-9}$.

## Instrument and decision rule

Use one incident photon per path in matched wave packets. Passive operations inside each port conserve that port's total number since the sum of output creation-annihilation products contains $U^\dagger U=I$. With equal per-mode efficiency 0.70 including insertion losses and independent dark probability 0.0001 each, [ordinary number detection](mixhistory-records.csv) therefore predicts $D=0.053397$ and $C_j=0.000091$ for all four balanced mixtures. Calibrate the path transfer, admitted temporal span, both mode mixers, mode-dependent losses, source occupancy and overlap on independent probes. Keep the entire gate with recovery, log all choices and missed records, and check for response to the control electronics or stray early and late modes.

Score +1 for a direct double, −1 for any full double and zero otherwise. Require the running product of $(1+Y/2)/(1+0.0005/2)$ to reach 200 within 4,000 triggers. The conditional bias bound makes this a nonnegative supermartingale under the comparison. This permits one other prespecified test at the same threshold for total error at most 0.01. The [binomial fixed-end forecasts](mixhistory-power.csv) give matched mean 0.010607 and power 0.999997. A 1% loss of squared overlap gives 0.94843, a 1% matched extra-photon component gives 0.99211 and efficiency reduced to 0.40 gives **0.29615**.

**Decision.** Complete independent mixing turns ignorance of pulse shape into a known average. It replaces a strong response premise with a strong apparatus premise. The achievable error and insertion loss are unresolved. The calculation distinguishes a specified family of classical field models from an ordinary photon prediction. It provides no observed deviation from quantum theory, fixed action scale or microscopic detector dynamics.
