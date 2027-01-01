# 78L · Finite settings and a convex region of silence

[Index](README.md) · [Prior work and test design](finiteball-protocol.md) · [Program](finiteball.py) · [Data](finiteball-data.csv) · [Mesh](finiteball-mesh.csv) · [Sampling](finiteball-samples.csv) · [Optics](finiteball-optics.csv) · [Controls](finiteball-controls.csv) · [Trials](finiteball-trials.csv) · [Replay](README.md#replay)

**A finite controller can work if silence has a simple shape.** Fix everything already inside one receiver, including its private random seed. If two waves would leave it silent, require every weighted average of the two waves to leave it silent too. These are averages of the incoming **amplitudes**, not of two binary records. This condition is called convexity. It holds for a receiver that fires whenever the energy reaching a filter passes a threshold.

The design below allows unequal thresholds, hidden response variation between attempts, very bright fields and sharp switches. With 13 random bits per proposed coordinate and the stated optical tolerances, the wave model has at most **89.57%** valid marks after the adverse allowance. The photon reference has at least **91.67%**. The gap costs a new physical premise about each receiver.

![A disk illustrates which cells can change their status near a convex boundary. The calculated gap includes optical error and the separate fault allowances.](finiteball.png)

## Physical comparison

Keep [78K's seven settings, passive taps and four private mixers](privaterows.md). Use the same ordered unit rows, actual main matrix, row error $h=.00025$, amplitude factors $a=.985,b=.0075$, single-photon state $\psi=(0,1,-1,0)/\sqrt2$ and .95 downstream efficiency. Require identical physical addresses, access only to the combined local wave, fresh secret choices and the stated mode coverage. The response may depend on the receiver and on every pre-existing common cause. Conditional on these, the remaining controls are independent at the four ports. We can fix any further pre-existing response randomness before applying the argument.

An arbitrary positive quadratic energy, such as $\|Lw\|^2$ for an unknown linear filter $L$ on the local waveform, has convex sublevel sets. One proof uses the triangle inequality for $\|Lw\|$. Strict and inclusive thresholds both work. A nondecreasing success curve of this energy may be realized with a private pre-drawn uniform and hence a random threshold. The same proof works if the **marking** region is convex instead, by complementation. We need convexity only on the family of local fields obtained by varying the auxiliary row, in each fixed hidden state, with a common response to both occurrences of each tested path. Each such waveform depends affinely on eight real coordinates. Convexity survives that substitution. A detector with several disjoint response bands is outside this class in general.

### Construct the control

For each receiver propose eight independent uniform coordinates at the midpoints of 8,192 equal intervals in $[-1,1]$. The step is $1/n$, $n=4096$. Keep the first grid point in the unit ball of $\mathbb R^8$ and convert its entries into four complex coefficients. The proposal uses 104 random bits. Stop after at most 1,024 proposals per port and reserve the same time window for all trials. Generate the controls in isolation. Count any exhaustion as a fault, keeping the scheduled gate. No need to store an eight-dimensional table.

Allow an actual auxiliary row within $\epsilon=.00025$ **per real coordinate** of that point and still inside the unit ball. This is only $b\epsilon=1.875\times10^{-6}$ per real coordinate in the final amplitude. The signed errors may depend arbitrarily on the chosen point with the conditional product assumption above. This is a specification of actual coefficients, not a guarantee from the bit depth of a control device.

## Why finite settings suffice

Denote the volume of a unit ball in dimension $j$ by $V_j$. Put $c=1/(2n)$, $s=c+\epsilon$. Give each accepted center its entire cube of half-width $c$. The union has volume $M$. Nearest-point rounding and the triangle inequality give
$$
 L=(1-\sqrt8 c)^8\le M/V_8\le (1+\sqrt8 c)^8=H .
$$
Conditioned on acceptance all centers have equal probability. Each proposal has probability at least $LV_8/256=.0158106\ldots$ of acceptance. At most $4(1-LV_8/256)^{1024}<3.28\times10^{-7}$ of launches exhaust any stream.

Let $K$ be the convex region of interest intersected with the unit ball. Write $p=|K|/V_8$, with $|K|$ its volume. The physical probability is $P$, giving total volume $MP$ to the full cubes of centers whose **actual** row lands in $K$. This volume is at most that of $K$ enlarged by a cube of half-width $s$, and at least the volume of $K$ eroded by the same cube. Indeed every point in a center's cube is within $s$ coordinatewise of the actual row. Conversely, any point whose whole $s$-cube lies in $K$ has a nearest accepted center and its actual row is in $K$. These containments handle arbitrary pointwise calibration errors. Open or closed boundaries can be handled by a limiting enlargement. Lower-dimensional convex sets also obey the upper bound, with zero lower volume.

Enlarge in one coordinate at a time. A line parallel to that coordinate intersects a convex set in at most one interval. Length increases by at most $2s$ on its projection. Throughout all eight enlargements the body stays inside a ball of radius $1+\sqrt8 s$, so each seven-dimensional projection has volume at most $V_7(1+\sqrt8 s)^7$. Erosion similarly loses at most $2s$ per interval, with smaller projections. Therefore
$$
 \frac{|MP-pV_8|}{V_8}\le B=16s(V_7/V_8)(1+\sqrt8s)^7,\qquad
 |P-p|\le\delta=\frac{B+H-1}{L}.
$$
The second inequality uses $H-1\ge1-L$ to include normalization. At the registered settings $\delta=.009773714$ rounded up. This compares one local decision to its continuously randomized counterpart. The discrete and continuous **row distributions themselves** remain at total variation distance one.

The paired difference can increase by at most $2\delta$. The [continuous difference and sharp conditional parity bound](privaterows.md) thus give
$$
 D=.076346812\ldots + 2\delta=.095894239\ldots,\qquad
 P_{\rm wave}\le(6+3D(1-D)^2)/7=.89073628\ldots .
$$
The result does not claim the new calibration penalty is sharp.

### The same control on a photon

The exact grid has zero mean by reflection, even conditioned on acceptance. The average auxiliary row error has norm at most $\sqrt8\epsilon$. In a setting the main part of the supported output vector has norm at least $a\sqrt{1-2h^2}$ because at most two target-dark rows can acquire amplitude $h$. The error in its mean is at most $b\sqrt{24}\epsilon$ for at most three supported rows. The mean squared norm dominates the squared norm of the mean, giving
$$
 P_{\rm photon}\ge .95\,(a\sqrt{1-2h^2}-b\sqrt{24}\epsilon)^2=.92169644\ldots .
$$
This conservative calculation drops the positive auxiliary variance. There is at most one ideal report. A guard-only mark is a failure, as are all blanks. With the same .005 adverse allowance on both sides, including exhaustion, **reject the specified wave and receiver class at 7,423 or more successes in 8,192 scheduled launches**. The sampling risk is .000963 and power at the floor is .999690. Use conditional tail domination as in [78K](privaterows.md). The .001 joint calibration allowance brings the nominal allocation since 77S to .030. The physical version must be chosen before data collection. No run or qualification is claimed.

## What can be independently checked?

Measure the actual complex transfer functions with reference pulses across the admitted modes. Check conditional independence of the private controls and test leaks, recovery, guard marks, missed pulses and photon purity. Scan silence along lines between pairs of calibrated waveforms. With the same reproducible internal state, a solid firing interval between two silent inputs refutes convex silence. A verified linear filter, quadratic power stage and monotone threshold response would give a physical reason for convexity. Neither finite scans nor equality of average calibration curves imply it for all inaccessible states.

Two failures are worth keeping.

* **Few changes per dial do not protect against arbitrary coordinate errors.** On an exact grid, bounded variation on every coordinate line gives a discrepancy bound by replacing coordinates in turn, as in [78E](sixdials.md). For example, if the response has variation at most $K_0$ on each line, multiply the centered response $f-p$ by the ball indicator, adding at most two to the variation. A one-dimensional midpoint sum differs from its integral by at most $c(K_0+2)$, using the two half cells adjacent to the midpoint. The seven remaining mixed grid and continuous coordinates project into a ball of radius $1+\sqrt7c$ after giving grid points their cells. Telescoping gives an exact-grid probability error at most $8c(K_0+2)V_7(1+\sqrt7c)^7/(LV_8)$. No pointwise perturbation is included.
* Now perturb a finite grid by arbitrarily small distinct offsets in every coordinate, keeping points in the ball. A small initial contraction creates room. Choose a response marking just the points of the wanted shifted cloud. Each coordinate line contains at most one marked point. It can nevertheless distinguish that cloud from a second, disjoint shifted cloud perfectly. One may thicken the points into sufficiently small disjoint balls while keeping their projections disjoint in every coordinate. This construction works for each receiver's finite union of named clouds by choosing generic offsets jointly. Combined with the [unmatched setting attack](privaterows.md), even two switches per axis can coexist with perfect imitation. It is the **stability under perturbations in all directions** that matters.

A separate finite probe set can miss an arbitrarily narrow band between tested amplitudes. Even exhaustive testing of a particular finite table with one fixed state does not certify a different hidden state on actual launches. That is the remaining calibration problem.

## Replay

Run **python3 LocalExchange/finiteball.py** in the [recorded environment](README.md#replay), seed 78012. Integer dynamic programming counts the lattice exactly through 128 levels per coordinate. Direct enumeration agrees at four and six levels. Separate rejection sampling at 8,192 levels gives proposal acceptance .015856. Tests of half-spaces, a sphere and a tilted ellipsoid separate discretization from sampling. The 65,536 optical launches give .92198 valid photon reports against mean .92175. The first field diagnostic produced no successes. Unequal thresholds chosen subsequently near one energy boundary gave .71375 and were kept as a diagnostic only. A small perturbed grid with 2,304 points verifies the coordinate-line failure. Grid points are never counted as experimental launches.

The geometry buys a finite control law and tolerates switching at sharp thresholds. Its new structural premise is a detector model. It still does not explain a fixed payment of action. Is there a way to make the comparison depend on an observable test of the response instead of a hidden-state premise?
