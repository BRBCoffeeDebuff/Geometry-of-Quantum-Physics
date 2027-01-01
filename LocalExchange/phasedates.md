# 76A · A clock limit from two random delays

[Index](README.md) · [Prior work and test design](phasedates-protocol.md) · [Program](phasedates.py) · [Data](phasedates-data.csv) · [Phase checks](phasedates-phase.csv) · [Windows](phasedates-windows.csv) · [Trials](phasedates-trials.csv) · [Replay](README.md#replay)

**How well could you tell when a flash was sent if you also knew the energy it left behind?** Try eight possible launch times. On some trials send just one flash and ask for a time guess. On other trials split a single wave between two randomly delayed paths and interfere them. Use the deposited energy to correct for how far the phase should have turned between those two times.

If 96% of the marked intensity lines up after this correction, the best possible guess from those same kinds of records is right at most **28.46%** of the time among marks. Perfect alignment reduces this to **12.5%**, a blind guess. Both limits can be reached in the model.

![The best time guess falls as the energy-corrected phases align. On a grid a wrong energy can give the same alignment.](phasedates.png)

The right panel gives a warning. With equally spaced times an energy mistake can produce an extra whole turn at every step. Testing delays throughout the interval exposes that mistake. A nearly perfect score needs its own uncertainty calculation.

[64Y](datepairs.md) already implements this comparison for equally likely orthogonal dates with a complete readout. Its phase sign uses the opposite convention for delay. The present version of [known interference and path information bounds](phasedates-protocol.md) allows overlapping inputs, arbitrary delay distributions, continuous windows and date-dependent loss. On a delay interval we can also ask what an exact score implies about the spectral law.

## Two types of launch

Use the time-translated input $u_t=e^{-it\Omega}\psi$ and the fixed successful map $V$ from [75Z](spectralmatch.md). Include hidden modes in the output representation. A specified local energy record $Q$ and all timing records must be jointly readable. In a dilation these are ordinary commuting record labels. Use a fixed trial action $a>0$ and a calibrated probability distribution $\mu$ for dates. An independent external label revealing the date to the decoder is excluded. The same preparation and receiver must work coherently across alternatives.

1. Draw $t$ and launch $u_t$. Keep the mark probability $p$ and the unconditional probability $G$ of both a mark and a correct report. A report can give a window or list. Its accepted dates must have prior measure at most $h$ for every possible report. For $n$ equiprobable dates and a single guess $h=1/n$. For a uniform continuous interval use the maximum accepted fraction. Include misses as zero and keep their dates.
2. Independently draw $t,s$ from the same law, **including coincidences**, and choose $\phi$ uniformly from $0,\pi/2,\pi,3\pi/2$. Use one output of a balanced interferometer with unnormalized input $(u_t+e^{i\phi}u_s)/2$ at the receiver. On a mark of energy $q$ give the trial the signed score $4\cos(\phi-(s-t)q/a)$. Every other outcome scores zero, including the unused output. Call the unconditional mean $C$.

No physical reversal, nor a coherent gate on the calorimeter, is required. The phase subtraction is done in the data. Let $v(t)=e^{itQ/a}Vu_t$. Expanding the intensity for each output record and averaging over $\phi$ gives the real part of $\langle v(t),v(s)\rangle$. The desired average and its complement are therefore

$$
 p=\mathbb E\|v(t)\|^2,\qquad C=\|\mathbb E v(t)\|^2,\qquad
 p-C=\tfrac12\mathbb E\|v(t)-v(s)\|^2 .
$$

These identities also hold for coherent classical waves with intensities in place of probabilities and a specified energy label. A model of individual classical clicks would require more. The second batch has mean mark rate $p/2$. A rate discrepancy challenges the preparation or the common linear receiver. The normalized alignment $z=C/p$ lies in $[0,1]$ if $p>0$. At $p=0$ there is nothing to test.

## The geometric limit

For any decoder using records compatible with $Q$,

$$
 G\le p\,B(z,h),\qquad
 B(z,h)=
 \begin{cases}
 1& z<h,\\
 (\sqrt{hz}+\sqrt{(1-h)(1-z)})^2&z\ge h .
 \end{cases}
$$

**Proof.** View $v/\sqrt p$ as a unit vector of functions of date, with the record space as its values. The projection onto functions constant in date has squared length $z$. The projection onto correct date and report pairs has squared length $G/p$, since undoing the phase does not change those record probabilities. For any constant unit vector the second squared length is at most $h$, by integrating the acceptance window for each report. Hence the angle between the two projected directions is at least $\arccos\sqrt h$. The triangle inequality for angles gives $\arccos\sqrt{G/p}+\arccos\sqrt z\ge\arccos\sqrt h$. This proves the formula, with zero projections handled by continuity. Randomized decoders can include their private seed as another output.

The exact limit includes selection effects if success depends on date. A single guess can exploit the changed prior among marks. Such selection itself costs alignment. A guess on misses is a separate statistic. No wrong reports or missing launches have been removed from the denominator.

**Attainment for the interesting part of the uniform discrete curve.** For $n$ lines with angular frequencies 1 to $n$, equal amplitudes and dates $t_j=2\pi j/n$, the input columns are orthogonal. For $z\ge1/n$, take the common clock vector $b=(1,\ldots,1)/\sqrt n$ and let $d_j=(e_j-b/\sqrt n)/\sqrt{1-1/n}$. The contraction maps each date column to the same spectral column tensored with $\sqrt p(\sqrt z\,b+\sqrt{1-z}\,d_j)$. Use $Q=a\Omega$ on the spectral output. Undoing its phase leaves one common spectral vector with these clock vectors. The squared length of their mean is $pz$. Reading clock coordinate $j$ gives exactly $p B(z,1/n)$. This is a programmable measurement on orthogonal inputs. It assumes neither autonomous energy conservation nor availability of the same construction for arbitrary histories. It realizes the familiar symmetric multipath extremum.

## What the phase match can certify

If a physical energy obeys the projection relation of [75Z](spectralmatch.md), then $v(t)=V\psi$ and $z=1$. Conversely if $z=1$ for delays with positive density on an interval, the vector variance vanishes there. By continuity $V e^{-it\Omega}\psi=e^{-itQ/a}b_0$ throughout the interval for a single vector $b_0$. For nonnegative $\Omega,Q$ the two sides continue analytically into the lower half-plane. Reflection and uniqueness extend equality to the entire real line, giving $b_0=V\psi$. Fourier uniqueness then gives $V{\bf1}_{S}(a\Omega)\psi={\bf1}_{S}(Q)V\psi$ for each Borel set. The same holds on translates and their closed span. It does not cover unilluminated channels or excluded outcomes.

On the eight-date grid adding 8 energy units at $a=1$ changes no tested phase. For a uniform continuous interval of length $2\pi$ an added energy $e$ on a matched detector gives $z=(\sin(\pi e)/(\pi e))^2$. An eight-unit shift now gives zero. The score is also sensitive to preparation phase drift. Calibration must include the energy zero relative to the ready state and any phase introduced by the delay lines. An unseen source tag that perfectly distinguishes all eight dates reduces the matched score to $z=1/8$ if it accompanies the input coherently and is traced out. If it is supplied only to the guesser in another experiment the two batches no longer represent one apparatus.

## Finite test

Freeze the decoder, prior, phase convention and action before looking at results. Use $N=2^{17}$ independent launches in each batch. Estimate $G,p,C$. Require absolute systematic error at most .002 on each mean from separate tests of energy, stability, coherence, timing, background and loss. For $e=\sqrt{\log(3000)/(2N)}$ lower $G$ and raise $p$ by $e+.002$ in the appropriate directions. Lower $C$ by $8e+.002$ because its score has range eight. Clip probabilities to physical limits. Reject joint compatibility if $G_{\rm low}>p_{\rm high}B(C_{\rm low}/p_{\rm high},h)$, with the ratio clipped to $[0,1]$ for this rule and a vacuous test if the denominator is zero. This has risk at most .001 by Hoeffding and a union bound. The ceiling increases with $p$ at fixed $C$ and decreases with $C$ at fixed $p$. Do not fit a decoder or phase law to the same data without adjustment.

The program applies the contraction to the actual superpositions. Three, four and nine equally spaced phases agree with the independent vector mean within $10^{-9}$. Two phases fail, giving $C=1$ at $p=.8$ in the matched example. Variable loss, unequal launch weights and complex hidden rows satisfy the bound. Circular window quadrature from 32 to 2,048 nodes approaches .24381 correct among marks for the partial clock at $z=.96$. This is below the discrete optimum .28461. The numerical cells are not separate trials.

In 20,000 synthetic repeats (seed 76001) the matched, partial and perfect clocks produced zero false alarms, including the adverse shifts. With the partial clock, median lower and upper limits on the unconditional correct probability were .220 and .330. The deliberate failure was to read a perfect Fourier date in the first batch, erasing the energy, and a precise energy in the second. The common-record test failed in all 20,000 repeats including adverse shifts. This exposes incompatible records. It provides no evidence against standard quantum theory.

**Decision.** A projection angle relates two accessible measurements even when a full detector reconstruction would be unreliable. The rule presumes an action scale for phase correction. Can two very different scales both pass on continuous dates at finite precision?
