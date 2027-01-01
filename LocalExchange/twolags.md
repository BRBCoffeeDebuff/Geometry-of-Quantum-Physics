# 75Q · A return test using just one arm detector

[Index](README.md) · [Prior work and test design](twolags-protocol.md) · [Program](twolags.py) · [Data](twolags-data.csv) · [Static checks](twolags-null.csv) · [Aliases](twolags-aliases.csv) · [Trials](twolags-trials.csv) · [Replay](README.md#replay)

A lab that can reverse the first rotation has a shorter test. Use just one ordinary arm detector and compare two runs. Send a signal briefly through the apparatus. Then, on a fresh launch, run through the middle two stages as well as the first, and undo the first stage at the end. Adjust the durations so the same net time elapses on the two runs.

If one fixed generator drives everything, both programs give precisely the same signal. For the [four rotations](thirdclock.md) the initial arm gets **91.00%** on the short run and **97.70%** on the longer one after the reversal. This is an observable difference of 6.70 percentage points. It comes with a demanding assumption. The reversal must act on every coupled degree of freedom involved in the proposed fixed evolution.

![Three types of return and a timing error amplified by unobserved frequencies](twolags.png)

## The two-run calculation

Let $a=.30$, $h=\arcsin(a)/2$, $d=\pi/4$, $c=\cos h$, $s=\sin h$ and $k=\cos(2h)$. Scaled time is in units $1/\Omega$. Write $W(t)$ for forward evolution from the launch. Compare measuring the initial arm after $W(2h)$ and after $W(d)^\dagger W(d+2h)$. A one-parameter unitary group makes these operators equal. This [elementary identity and the echo principle](twolags-protocol.md) are established background. It holds individually with arbitrary initial mixtures, unknown common origins and fluctuating generators, provided the inverse matches its own launch and the same law is sampled in both settings. A scalar phase on the return is immaterial.

In the four-dimensional basis ordered by arm and partner let

$$
 P=(c,s,0,0),\quad Q=(0,0,s,c),\quad
 A=(P+Q)/\sqrt2,\quad B=(1,0,0,1)/\sqrt2,\quad
 C=(c,-is,is,c)/\sqrt2 .
$$

The first rotation takes $P$ toward $Q$ and reaches $A$ at $d$. The next two rotations reach $B,C$ in time $h$ each. The short run returns an initial-arm fraction $k^2=.91$. The first inverse only rotates the $P,Q$ plane. The components of $C$ along $P,Q$ are $(c^2\mp i s^2)/\sqrt2$. After the inverse the amplitude along $P$ is $c^2$. Its orthogonal neighbor in the first arm still has squared amplitude $c^2s^2$. Thus

$$
 \Pr(\text{initial arm after echo})=c^4+c^2s^2=c^2=.9769696\ldots .
$$

The full initial-wave return would be $c^4=.9544696\ldots$. Distinguishing the two is essential. Summing ordinary wave intensities or using quantum probabilities predicts the same fractions.

## Without an inverse, two coherent reference readings suffice

An interferometer capable of comparing complete waves can instead measure real overlaps for delays $h,2h$ during the first stage. Split the wave coherently between a matched reference and a delayed path and read the sign after a balanced mixer. This requires a stable phase reference including any partner. In the example $r_1=c$, $r_2=k$. The two values **alone** fit a simple fixed rotation. Combine them with the [three visible readings](thirdclock.md) in the middle.

For a fixed evolution the middle vectors $A,B,C$ would have adjacent real overlaps $r_1$ and outer real overlap $r_2$. For mixtures place the trajectories in mutually orthogonal sectors with amplitudes weighted by square roots of their probabilities. All the formulas then use the corresponding averages, including the measured overlaps. Put $p=(A+C)/2$, $q=(A-C)/2$, $b=\|p\|^2=(1+r_2)/2$. Then $\|q\|^2=1-b$ and $\mathrm{Re}\langle B|p\rangle=r_1$. With $M=(X+Y)/\sqrt2$, $D=(X-Y)/\sqrt2$, the score obeys

$$
 S/\sqrt2=\langle p|M|p\rangle-k\langle B|M|B\rangle+
 \langle q|M|q\rangle+2\mathrm{Re}\langle p|D|q\rangle
 \le\sqrt{(b+k)^2-4kr_1^2}+1-b+2\sqrt{b(1-b)} .
$$

Indeed the first two terms are bounded by the trace norm of $|p\rangle\langle p|-k|B\rangle\langle B|$. Its two possible nonzero eigenvalues have sum $b-k$ and product $-k(b-|\langle B|p\rangle|^2)$. Use the norm-one property for the rest. The ideal ceiling is $\sqrt2(a+1-k)=.489404$ approximately. The measured means predicted by the switched wave give .6000. Inexact reference measurements require maximizing the right side over the joint confidence region with $r_1^2\le b\le1$. The square root makes the result sensitive to small errors near equality. A drift in the reference phase changes these real overlaps.

**Why use two delays?** For just $r_1$, the switched middle triple has equal adjacent complex overlaps $c$. A single step maps its first pair to its second pair because the Gram matrices agree. For just $r_2$, put the same visible pure vector with Bloch components $x=y=a$ at both outer stops, with partner vectors of overlap $k$. At the middle use the north pole and an orthogonal partner flag. Both adjacent overlaps are zero, so again one step suffices. Both constructions give the three target means. A unitary extension has a Hermitian logarithm. Evolving back to an arbitrary starting time supplies the same one retained reference moment by translation invariance. These examples drop any separate endpoint or source-state calibration. They concern the one-moment version of this score test only.

## What can go wrong

* The test can use exactly repeated digital operations. With physical timed pulses, frequencies $1+2\pi m/h$ for integer $m$ give the same short references on a simple real rotation while the variance is unbounded. An excess inverse duration of .0001 scaled unit at $m=80$ raises .9100 to .9994. Two overlaps cannot establish the accuracy of a slightly different delay. A fixed nonzero tolerance in seconds alone is insufficient.
* An unobserved internal clock that is left running during the reversal invalidates the operator identity used by the test. The experiment cannot reject every autonomous description by reversing only the visible arm. A fresh independent draw of the inverse generator also breaks the comparison.
* A positive result could indicate ordinary switching, an imperfect inverse, preparation drift or unmatched losses. A null result checks one matrix element only. Many time-dependent programs can agree there.

## Prospective test and checks

The [initial protocol](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a5befe8f) allowed several approaches. The [refinement before simulation](twolags-protocol.md) selected the arm comparison. Use 4,096 independent launches in each setting. Include every launch in the denominator, also recording timestamps and loss flags. Establish an independent total bias limit of .0003 in each sign mean, hence .00015 per positive fraction. This requires calibrated control of the full inverse, duration matching and detection on the actual supported modes. Without it this rule is inapplicable.

For a fixed model with matched reversal, reject only for echo fraction minus direct fraction greater than

$$
 .0003+\sqrt{\log(1000)/4096}=.0413666\ldots .
$$

The one-sided Hoeffding risk is at most .001 conditional on calibration. The two overlap calculations and other variants are exploratory. In 20,000 simulations at seed 75017, the balanced null rejected four times and the adverse null twice. Both switched cases rejected every time. So did the three faulty controls. Direct exponentiation, the geometric calculation, and 240 independent static generator checks agreed to $10^{-8}$. The simulation also verifies the two separate Gram extensions.

**Decision.** Use the arm comparison when the full inverse is available. The three signs and two coherent references serve a different laboratory. Both options trade spectral calibration for coherent access. The unresolved case is a detector with only visible input and output access, no partner reversal and no bandwidth guarantee.
