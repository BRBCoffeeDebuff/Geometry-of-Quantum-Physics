# 78D · A dimmer for drifting thresholds

[Index](README.md) · [Prior work and test design](dimonce-protocol.md) · [Program](dimonce.py) · [Data](dimonce-data.csv) · [Checks](dimonce-checks.csv) · [Mesh](dimonce-mesh.csv) · [Samples](dimonce-samples.csv) · [Controls](dimonce-controls.csv) · [Trials](dimonce-trials.csv) · [Replay](README.md#replay)

**Turn the light down a little on a secret coin toss.** Suppose the same amount reaches all three counters. Yesterday's trick was to set that amount just high enough to light the easiest of the three. Even if they take turns being easiest, the dimmer makes this trick fail at least half the time. If instead a field has markedly different strengths in different directions, the random mixer spreads out the values each counter sees. A tiny shift of the cutoff then matters on few trials.

![How often different fields light one counter in simulations and the proven bound as the dimming changes.](dimonce.png)

With at most one part in a thousand between thresholds relative to the lowest, we can allow them to change order freely. At full transmission on half the launches and $20/21$ otherwise, we obtain a **sufficient upper bound of 89.90%** for exactly one report. A single photon registered with 95% efficiency before this extra attenuation gives 92.74%. This example needs unusually good calibration. We have simulated the comparison. We have no measurements of a device meeting it.

## What is being compared

Keep [78A's apparatus](threeports.md). On each launch choose any positive semidefinite $3\times3$ coherence matrix $A$, including zero. Its trace is incident action integrated over a fixed gate. All internal modes undergo the same fresh random complex three-path unitary $U$, uniform in Haar measure. Write $x_i=(UAU^\dagger)_{ii}$ for the three actions at full transmission. Each counter reports exactly when its received action reaches its positive threshold $T_i$. Include simultaneous marks separately and keep blanks. Define
$$
 T=\min_i T_i,\quad \max_i T_i\le(1+\delta)T,\quad
 L=\lambda_{\max}(A)-\lambda_{\min}(A).
$$
Here $T$ has action units, unrelated to sweep duration. $L$ measures the range of possible actions over directions, unrelated to optical frequency. Fields and thresholds can change together with the whole past. Commit both before drawing the mixer and an independent fair bit. Use power transmission $1/a$, where $a=1$ or $g>1+\delta$. Amplitudes scale by $1/\sqrt a$. In full-transmission units the test is $x_i\ge aT_i$. A scalar loss commutes with $U$.

## A bound uniform over brightness and history

**Little directional variation.** Suppose $L\le(g-1-\delta)T$. For any particular mixer, a report at the dim setting implies $\max x_i\ge gT$. All three $x_i$ lie in the spectral interval, so $\min x_i\ge gT-L\ge(1+\delta)T$. All three then report at full transmission, including at equality. If the dim setting gives no report it already fails. At most one bit value can produce a sole mark. The conditional probability is at most $1/2$.

**More directional variation.** For $L>0$ write the normalized eigenvalues as $(1,b,0)$ after subtracting the minimum and dividing by $L$. A single Haar row gives uniform barycentric weights $(u,v,1-u-v)$ on a triangle in the eigenbasis. Its scaled action is $u+bv$. Cutting the triangle at level $z$ yields the cumulative probability
$$
 F_b(z)=\begin{cases}
 z^2/b&0\le z\le b,\\
 1-(1-z)^2/(1-b)& b\le z\le1 .
 \end{cases}
$$
Use the nonempty branch by continuity when $b=0$ or $1$. The two corner areas follow by taking products of the fractions along the cut edges. The density is bounded by $2/L$ in action units. This marginal law is [prior work](dimonce-protocol.md).

At each bit value compare with three thresholds equal to the **median**. Each changed mark requires $x_i$ in an interval between the old and new cutoff. The lengths sum to $a(\max T_i-\min T_i)\le a\delta T$. A union bound costs at most $2a\delta T/L$ in sole probability. No independence between ports is needed. [78A](threeports.md) bounds the common-threshold probability by $6/7$. Averaging over the two settings and using $L>(g-1-\delta)T$ gives a bound covering both cases,
$$
 \Pr(\text{exactly one}\mid\text{past})\le
 \min\left(1,\ \frac67+\frac{(1+g)\delta}{g-1-\delta}\right).
$$
At $\delta=.001$ and $g=1.05$ the right side is $0.89897959$. The bound need not be sharp. At zero mismatch the original $6/7$ applies even without attenuation.

## What counts as good enough mixing

Suppose a real lossless common unitary can be coupled to the intended Haar one with sine of the angle between corresponding row rays at most $\epsilon$. Ignore row phases. The difference of the two row projectors has nonzero eigenvalues $\pm\sin\theta$ for distinct rays. Its trace against $A$ thus has absolute value at most $L\epsilon$, by taking the two expectations in its eigenvectors. To change a mark, the ideal $x_i$ must lie within $L\epsilon$ of the actual cutoff $aT_i$. This costs at most $4\epsilon$ per port from the density bound, or $12\epsilon$ in total. The narrow case still holds directly for the same real mixer at either bit. Add any probability of a failed coupling separately. This is a sufficient error budget. A good **average** fidelity alone supplies no such uniform calibration. Mode-dependent transmission needs its own analysis.

## Failure cases and independent checks

* With $A=I$ and thresholds $(1,1.001,1.001)$ in common units, full transmission always gives one mark. Randomly permuting thresholds can hide its identity. Our fair bit gives exactly $1/2$. If the source learns $a$ it can use $A=aI$. If thresholds learn it they can instead divide themselves by $a$. Both restore perfect sole counts.
* A bit with $g=1.0005$ fails for $A=1.0008I$ at the same thresholds. The attenuation must move past the interval where just one counter fires.
* The program samples complex Gaussian QR bases, using their squared entries on diagonal spectra. Column phases from QR cancel. It draws a new easiest counter and transmission each time. At 262,144 samples per case the level field gives 0.50127 and the rank-one field of trace 2.39 gives 0.85483, with per-case standard error at most 0.00098. The same settings are reused between cases. The largest example tested gives no optimality guarantee.
* Direct integration of cross sections on seven triangles agrees with the cumulative law within $4\times10^{-16}$. A separate deterministic mesh for $b=.4$ gives 0.124836 at 250,000 cells versus $0.12483333\ldots$ for the strip $[.43,.50)$. No grid point counts as a trial. The plotted sweep varies $g$ for illustration only.

## A laboratory decision

Record all three raw flags with launch index, gate, setting and transmission. Resolve joint reports without a first-hit veto. Test the common optical transformation across admitted modes, thresholds including drift and correlations using calibrated action ramps, setting secrecy with timing and isolation checks, and uniform losses by independent power measurements. Keep empty gates. Bound any additional harmful change in the probability of a sole mark by .005 per trial given the past, including mixer implementation. Independently qualify the source, recovery, dark events, double pulses and readout. The proof tolerates arbitrary threshold levels but enforces the forward **and** converse threshold rule. A veto or a local stochastic response needs separate support.

For one photon in any three-mode state, the three ideal probabilities are the output diagonal of the rotated density matrix times $.95/a$. They sum to $.95/a$ by trace conservation. No multiples, with all missing probability blank. The mean sole probability is $.95(1+1/g)/2$. With .005 adverse allowance on each side use the wave ceiling .90397959 and photon floor .92238095. Reject the specified field and threshold model at **7,488 or more sole marks in 8,192 scheduled trials**. The exact upper binomial tail under the ceiling is .000893, and power at the floor is .997409. The tails also bound adaptive trials by coupling successive Bernoulli events to uniforms with conditional probabilities bounded in the relevant direction. Add .001 for joint calibration failure. This brings the nominal allocated risk for eleven decisions from 77S through 78D to .022. These prospective calculations assume those calibrations hold. The photon floor is a power benchmark, not a premise for rejecting the field model.

Replay with `python3 LocalExchange/dimonce.py` in the [recorded environment](README.md#replay), seed 78004. The six tables separate exact calculations, numerical integration, grid bias, Monte Carlo, broken controls and trial tails. No action spacing, detector law or departure from quantum mechanics was derived.

**Next.** Replace the ideal continuous choice of mixer with finitely many settings and give a bound for actual threshold events.
