# 77O · Every phase agrees until we dim the total

[Index](README.md) · [Prior work and test design](halfsum-protocol.md) · [Program](halfsum.py) · [Data](halfsum-data.csv) · [Fringe](halfsum-fringe.csv) · [Checks](halfsum-checks.csv) · [Grid](halfsum-grid.csv) · [Random draws](halfsum-samples.csv) · [Trials](halfsum-trials.csv) · [Replay](README.md#replay)

**The whole interference fringe can be imitated.** The [previous threshold wave](twolevels.md) failed at an extra angle. A different wave ensemble with one fixed threshold matches every angle, including that one. It can even keep the same total brightness from pulse to pulse in the ideal example.

**Change what reaches the meter.** Use the setting where the shared pair puts one photon in each exit. On each trial choose to read one exit, the other exit, the combined light, or the combined light dimmed by half. With perfect detection the first three always click. Each photon independently survives the half filter with probability one half. Both are lost a quarter of the time, so the last setting clicks only **75%** of the time.

![All phase probabilities agree for a wave and a shared pair. At 90 degrees the four optical connections separate them.](halfsum.png)

For ordinary waves, half the combined intensity is at least as bright as the dimmer exit. If both single settings always click, this half must always click too, provided the same detector responds monotonically to the total intensity. This gives a test even when we have no idea where the threshold lies. A particularly simple source for this test is one photon in each of two distinct modes. We can leave out the interferometer altogether.

## The entire fringe

Use the ideal state $(|2,0\rangle+|0,2\rangle)/\sqrt2$, a relative phase $\phi$ on one arm, a balanced mixer and one binary counter on its difference output. [77M](pairturn.md) gives silence probability $\cos^2(\phi)/2$. On separate launches before mixing the switch click probabilities are $(0,1/2,1/2,1)$ for blank, left, right and both, adding orthogonal modes.

Here is a classical construction. Use arbitrary intensity units. It supplies a source distribution and a deterministic response. The distribution is chosen to fit this particular experiment.

1. Send intensities $1.44$ and $.16$, randomly exchanging the arms. Choose a fair independent sign and a hidden phase $U$ on $[-\pi/4,\pi/4]$ with density $\cos(2u)$. This integrates to one. Choose everything before the setting.
2. Use the same meter on every trial. Click if intensity exceeds $h=.8-.48/\sqrt2$. Since $.16<h<1.44$, the switch probabilities agree. The balanced mixer delivers intensity $.8\pm.48\cos(\phi-U)$ at the observed exit.
3. Exactly one sign is silent when $|\cos(\phi-U)|\ge1/\sqrt2$ and otherwise neither is. For $0\le\phi\le\pi/2$ the relevant interval is $[\phi-\pi/4,\pi/4]$, up to endpoints of probability zero. Therefore
$$
P(\mathrm{silent}\mid\phi)=\tfrac12\int_{\phi-\pi/4}^{\pi/4}\cos(2u)\,du
=\tfrac14(1+\cos 2\phi)=\tfrac12\cos^2\phi .
$$
Evenness and period $\pi$ give all angles. The opposite exit separately just shifts $\phi$ by $\pi$. No records are dropped. The [cosine-weighted direction idea has precedents](halfsum-protocol.md). The exact match is for these single-meter marginals. It does not fix simultaneous records.

For a chosen equal survival probability $\eta$, use the construction on a fraction $\eta^2$ of pulses. On a fraction $2\eta(1-\eta)$ illuminate just one random arm with intensity .8 or 1.6 fairly. After the mixer the intensities .4 and .8 straddle the threshold. Otherwise send vacuum. The switch rates scale by $1-(1-\eta)^2$ and the mixer click probability becomes
$$
r(\phi)=\eta-\tfrac12\eta^2\cos^2\phi .
$$
These agree with the model of two independent losses. A common dark process changes both rates to $d+(1-d)r$. The extension uses a different mixture at each nominated loss. It does not adapt to a secret choice made after emission.

## A test of the whole response class

Let $x,y\ge0$ be classical integrated exit intensities before routing. In each locked gate choose one connection fairly, after the fields are prepared. Keep the modes orthogonal when adding their light. Write the meter inputs as
$$
L=sx,\quad R=sy,\quad B=b(x+y),\quad H=h'(x+y).
$$
In this section $h'$ is an intensity transmission, independent of the earlier threshold $h$. Require $b\ge s$ and $2h'\ge s$. Conditioned on the fields and past, let the click chance be the **same** nondecreasing function $f$ of this one nonnegative scalar in each setting. It can have jumps, saturate or change from one pulse to the next. Neither a Poisson law nor independence of the two arms is required.

Then $B\ge\max(L,R)$ and $H\ge\min(L,R)$. Apply $f$ to these two comparisons and add them. After averaging,
$$
\boxed{r_L+r_R\le r_B+r_H.}
$$
If the coefficients differ by arm, the same proof works when each total coefficient dominates its corresponding single coefficient and the two dim coefficients divided by their respective positive single coefficients sum to at least one. These order conditions are what needs calibration. Even a tiny shortfall can matter to a hard threshold.

For one photon per exit with mode-independent detection, uncorrelated losses and no dark events,
$$
r_L=r_R=s,\quad r_B=1-(1-b)^2,\qquad r_H=1-(1-h')^2.
$$
At $\phi=\pi/2$ the original pair becomes one in each exit because the two bunched amplitudes cancel at the mixer. Equivalently prepare the product $|1,1\rangle$ there directly. Standard quantum theory gives the same probabilities in either case. For $s=b=\eta$ and $h'=\eta/2$, the excess over the classical bound is
$$
r_L+r_R-r_B-r_H=\eta(5\eta/4-1).
$$
**At .8 efficiency the excess vanishes**, and below .8 the inequality is satisfied. A common dark probability scales the excess by $1-d$. At unit efficiency the classical imitation gives $r_H=1$ while the quantum prediction is .75.

The inequality tests the ordinary wave plus monotone scalar readout. Its violation alone cannot certify entanglement. Nor can it exclude a detector sensitive to time structure, path labels, or another microscopic variable. A meter that turns off at high intensity can click at $1,1,1$ for either single and the dimmed total but stay silent at 2 for the full total. A threshold at 1 with $x=y=1,s=b=1,h'=.49$ also produces a false positive. [Broken controls](halfsum-checks.csv) include a loss in the full route. Allowing an arbitrary change in probability per tiny gain error would invalidate a smooth-error estimate near such a jump.

## A single fixed decision

Use the [registered design](halfsum-protocol.md) with one any-click bit in a synchronized gate covering both modes. Guard against recovery and independently record missed triggers. Choose one setting uniformly after preparation, count success for a click on $L,R$ or silence on $B,H$, and keep missing readings as silence. The success probability is
$$
p=\tfrac12+(r_L+r_R-r_B-r_H)/4 .
$$
The classical ceiling is .5 before errors, even with history if current choices are independent. The same conditional ordering argument applies on every attempt.

* Target $s=.92,b=.94,h'=.48$ including loss. Calibrate the optical transfer ratios on each arm independently with guard margins. Verify orthogonality and additivity with relative phase and pulse-shape scans. Fix timing, integration, detector recovery, dark probability, mode and path response. Check that setting electronics cannot change the response. A scalar description over untested pulses is a physical premise. If ordering fails there is no advertised null guarantee.
* Calibrate the source independently with number-sensitive equipment. Bound arbitrary contamination including missed pair preparations by .01 per gate, dark probability by .01, and residual conditional score error from all other causes by .004. Use .001 joint calibration risk. The nominal predicted rates are $(.9208,.9208,.996436,.732304)$ at .01 dark probability. The conservative success floor is $.99(.528215)-.004=.51893285$. The null ceiling allowing bias is .504.
* At **15,389 or more successes in 30,000 scheduled attempts**, reject this calibrated classical model. The [conditional binomial calculation](blankchoice.md) gives a worst sampling risk .000966 rounded up and power above .9809 before calibration risk. The combined false-rejection bound is below .002. Across the four decisions in 77K/L, M, N and O it is below .008 by a union bound. No optional stopping or fitted threshold. No laboratory data.

## Reproduction and assessment

Run **python3 LocalExchange/halfsum.py** in the [replay environment](README.md#replay), seed 77015. A direct matrix exponential propagates the three number amplitudes. [The angle grid](halfsum-grid.csv) checks 721 analyzer angles with 64 to 16,384 hidden angle midpoints. Maximum numerical fringe deviation falls below .000022 and the number method agrees within $10^{-8}$. [Independent random draws](halfsum-samples.csv) use $U=\arcsin(2V-1)/2$ for uniform $V$, with sign averaged analytically. Their maximum discrepancy across 73 angles at 131,072 draws is about .00114. These are correlated evaluations. [Fringe table](halfsum-fringe.csv) · [Decision examples](halfsum-data.csv) · [Exact tails and simulated batches](halfsum-trials.csv).

The simple proof uses only ordering and a half-intensity connection. It removes the detailed form of the detector response at the cost of assuming the meter sees just one additive scalar. The angle distribution explains how an appealing wave picture can fit a whole curve and still fail on a change of instrument. The narrowest next question is whether information carried in distinct optical modes can defeat the same test, and how to measure that leakage independently.
