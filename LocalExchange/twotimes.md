# 78R · Use two independent arrival times

[Index](README.md) · [Prior work and test design](twotimes-protocol.md) · [Program](twotimes.py) · [Data](twotimes-data.csv) · [Bounds](twotimes-bounds.csv) · [Mesh](twotimes-mesh.csv) · [Samples](twotimes-samples.csv) · [Controls](twotimes-controls.csv) · [Trials](twotimes-trials.csv) · [Replay](README.md#replay)

**Delay the pulse itself.** Imagine two pencils marking a time line. One picks a random point between zero and one nanosecond. The other picks independently between one and two. The first point sets the delay of all light. Put an extra delay on the way to A equal to the distance between the pencils. This is always nonnegative. The *two final times* are independent even though the two pieces of apparatus work together.

![Two independent ranges of arrival times and how the length of a recording gate changes the probability of an error.](twotimes.png)

In the specified [seven-setting experiment](threecounts.md) a wave reader can know the time precisely, share a clock with its neighbors and respond to any part of the pulse. Repeated paths may differ by up to four picoseconds of extra travel. Under the assumptions below the wave family must average at least **13.775 errors per hundred launches**. The matched single-photon comparator averages about **five**. Shorten the gate or alter the input spectrum and much of that apparent separation can disappear.

This is a conditional comparison of detector models. The travel times are controlled externally. There is no claim that a light signal has selected a shorter physical route.

## Why this is different from a phase dial

For a delay $d$ a time record $f(t)$ becomes $f(t-d)$. With the Fourier convention $\int f(t)e^{-i\omega t}\,dt$ this multiplies each frequency by $e^{-i\omega d}$. A single angular rotation reproduces it on one frequency. For a pulse it generally changes the envelope as well. For Gaussian intensity with standard deviation $\sigma$, the squared overlap with the original pulse after correcting the carrier phase is $e^{-d^2/(4\sigma^2)}$. At $\sigma=50$ ps and $d=250$ ps it is .00193. The new proof uses translations of the **whole** waveform, with no carrier approximation or assumption that different paths have the same spectrum.

* Fix the optical settings, addresses and four simultaneous flags of [78Q](threecounts.md). Select a setting uniformly after commitment. Label 13 is supported at A in settings 1 and 3. Label 28 is supported there in 2 and 8. Each of the eight other supported labels goes twice to one of B, C, D. Measure all guards. If $n$ supported flags fire, the cost is $L=\max(|n-1|,\mathbf 1_{\text{any guard}})$.
* Condition on all prior fields, common causes, tapes and receiver clocks. At the two appearances of label $e$ the receiver gets the same possibly complicated waveform $f_e$ up to a translation by the assigned total delay plus fixed offsets $d_{ev}$. This premise applies even to auxiliary modes. There must be no other cue about setting or controls. The receiver response is any measurable function of this local input and prior state. A fixed finite gate or a clock in that function is allowed.
* Independently draw $S$ uniform in $[0,W]$ and $T$ uniform in $[W,2W]$ with $W=1$ ns. Apply delay $S$ to the whole field and $T-S$ additionally at A. This requires settled controls and a time-translation invariant mixer for the pulse duration. The additional range is 0 to 2 ns, about 60 cm of extra vacuum path at the upper end. Fixed preparation, propagation and control latency must be added to the time origin. No advance of the wave is needed.
* Drawing two **increments** independently would not give this law. With $S,U$ independent uniform on the unit interval, $\Pr(S<1/2,S+U<1)=3/8$ by integrating $1-S$ over the first half. The corresponding two early-half events for independent target times have probability $1/4$. The increments design has no independence guarantee from this proof.

## The cost of finite time windows

There is no translation-invariant probability uniform over the real line. On an interval of width $W$, shifting the start by $h$ gives total variation distance $\min(1,|h|/W)$, just the fraction outside the overlap. Even a discontinuous yes/no rule on a full waveform therefore has a difference in its two firing probabilities bounded by
$$
 d_e=\min(1,|d_{ev}-d_{ew}|/W).
$$
A perfectly readable timestamp and accepting only the part protruding at one end attain the one-path bound. The argument also applies to other random delay laws if $d_e$ bounds their translated total variation.

Write $D$ for the sum of the eight bounds outside A and $r=\max(d_{13},d_{28})$. Then
$$
 \boxed{7\,\mathbb E L\ \ge\
 \max\{0,\min(1-D,\ 1-r,\ 1-D-r+2Dr)\}.}
$$

**Why a maximum at A?** Its responses are independent of all other ports in a given setting, conditional on prior variables. There is at most one A flag of interest in any setting. Sample the two hypothetical occurrences of each private name as a pair of bits with the required marginals and mismatch probability equal to their absolute difference. For example fire both with probability the smaller marginal, only the more likely bit with probability the difference, and neither otherwise. The two mismatch events can be made nested by the same uniform draw. Sample the rest of each pair conditional on that draw's mismatch indicator. This coupling changes no setting law. The probability $q$ of an odd sum $m$ of the four A bits is the difference between the two mismatch probabilities in absolute value, hence at most $r$. All these draws can be made independently of the unrotated group.

**Signed count.** Give settings 4, 5, 7 positive sign and 1, 2, 3, 8 negative sign. Every path outside A occurs with both signs. Its residual signed mean has absolute value at most $d_e$. Their combined signed mean $s$ satisfies $|s|\le D$ and is unaffected by conditioning on the four A bits. The signed sum of the seven conditional mean deviations from one is $1-m+s$. For $D\le1$ its magnitude is at least $1-|s|$ when $m$ is even and at least $|s|$ otherwise. The sum of expected costs dominates this magnitude by the triangle inequality. After averaging the result is at least $1-|s|-q+2q|s|$. Its minimum on the rectangle $[0,D]\times[0,r]$ occurs at a corner. For $D>1$ keep the trivial zero bound. This proves the formula.

The declared tolerance gives $D\le.032$ and $r\le.004$. The lower bound is $30133/218750$. With the particular unequal offsets in the simulation it increases to .1400183. A [separate optimization](twotimes-bounds.csv) reaches the formula in the listed cases **when only marginal differences are constrained**. At each fixed prior state, optimize arbitrary joint laws at B, C and D using linear programming. The A pair probabilities range in squares with a strip constraint. Since the objective is affine separately in each pair, checking the corners suffices. Each numerical primal and dual solution is rechecked in fractions. This relaxation does not prove that the required joint laws arise from a single clock and translated waveforms. That is the next question.

## The photon calculation and the gate

Use the normalized one-photon spatial amplitudes $\psi=(0,1,-1,0)/\sqrt2$. The populated paths have the same transform-limited Gaussian envelope. In the standard temporal mode model use intensity spread .05 ns and Gaussian timestamp noise .03 ns after subtracting calibrated latency. Take total efficiency .95 before gate loss. Conditional on a port with row $u$, the centered timestamp has Gaussian spread $\sigma_t=\sqrt{.05^2+.03^2}$ ns before the imposed delays. For target delay uniform on $[a,a+W]$, including the fixed offset in $a$, its CDF is
$$
 H(t)=\{F(t-a)-F(t-a-W)\}/W,\qquad
 F(x)=x\Phi(x/\sigma_t)+\sigma_t\phi(x/\sigma_t).
$$
Here $\Phi,\phi$ are the unit normal CDF and density. For gate $[l,h]$ that port fires with probability $.95|u\psi|^2[H(h)-H(l)]$. Residual probability is blank. Keep all launches, with no event pairing. Isolate gates sufficiently to include late tails and recovery in the fault budget.

At $[-.25,2.25]$ ns the photon mean cost is .05000009. At $[.08,1.92]$ ns it is about .127. Detuning just the second populated input by 2.5 GHz makes the two waveforms distinguishable, putting probability in previously dark ports. The [time-domain calculation](twotimes-data.csv) gives about .086 at the wide gate. The wave bound does not require those guards to be dark. The photon comparison must use the actual emitted state.

## Falsification and limits

**Use one predeclared test.** At most **183 total errors in 2,048 scheduled launches** challenges the specified wave family. Allow .005 conditional probability of an adverse entire-record fault on either side. Each can change cost by two, giving protected mean bounds .12775086 and .06000010 rounded. The [bounded conditional calculation of 78Q](threecounts.md#a-prospective-decision-with-memory-allowed) gives sampling risk at most .000904 and power above .99890. Including .001 joint calibration risk gives .040 cumulative prospective allocation since 77S. Other margins and spectra are diagnostics.

This design assumes continuously random physical times, sufficient loss performance and identical transfer functions up to pure delay on all admitted modes. Calibrate the distributions jointly, check the phase slope interferometrically across the band, and check mode leakage, switching transients, time walk, window loss, photon purity, coincident counts and recovery independently. A discrepancy in dispersion or attenuation can disclose the setting to an arbitrarily sensitive reader. The [reported delay hardware](twotimes-protocol.md) does not establish these conditions.

The [broken controls](twotimes-controls.csv) matter. With only a common time, a local timing rule repeating every 8 ps and 4 ps row shifts lets the two candidate readers split the time in half, as in [78N](sharedclock.md). One fixed mark and a cycle of five alternating choices can give zero cost. The independent A time breaks one link, changing the mean to $1/7$ in that example. Initially counting two whole failures for that broken link would overstate this cost. At each of its two ends the chance of a blank or double is only one half. With a 10 ps digital grid the residue modulo 10 ps reveals a 4 ps marker directly. A disclosed target time allows subtraction. A perfectly readable auxiliary spectral label has the same effect. For these failures a generic known classical input identifies the path by power. The extra bit identifies which end of it is in use. A local table can then choose one name for every setting. These controls make no claim about a physical photodiode's time resolution.

**Replay** with **python3 LocalExchange/twotimes.py** in the [recorded environment](README.md#replay), seed 78018. Direct time-domain propagation plus quadrature at orders 32, 64, 128 and 256 agrees with the matched analytic law below $10^{-8}$ at the finest order. Independent random emission times, spatial choices and timestamps give maximum absolute frequency discrepancy .00482 or less over 60,000 launches per setting per checked case. The control calculations use 120,000 common draws.

Replacing a phase dial by a clock removes the narrow-frequency assumption for the wave argument. It adds control of the whole delay, isolation of the adjustment and a calibrated recording gate. The ordinary photon description uses a projection and a timing convolution. Neither account here explains a universal amount of action.
