# 90D · The dimmer pair can give more double clicks

[Index](README.md) · [Prior work and test design](taggedcontrol-protocol.md) · [Program](taggedcontrol.py) · [Data](taggedcontrol-data.csv) · [Geometry](taggedcontrol-geometry.csv) · [Fields](taggedcontrol-fields.csv) · [Imitation](taggedcontrol-imitation.csv) · [Faults](taggedcontrol-faults.csv) · [Trials](taggedcontrol-path.csv) · [Records](taggedcontrol-records.csv) · [Memory](taggedcontrol-memory.csv) · [Repeats](taggedcontrol-repeat.csv) · [Power](taggedcontrol-power.csv) · [Sensitivity](taggedcontrol-stress.csv) · [Replay](README.md#replay)

In the [previous test](quarterflags.md), a pair of counters with coordinated sensitivities reproduced all the target probabilities. Change the dimmer setting in one way. **Also rotate the polarization of one input through a right angle**, so that the photons can be told apart. Use counters insensitive to that distinction.

Ordinary quantum optics predicts that both counters will fire much more often with the dimmer inputs. A broad class of classical wave models puts a limit on how big this effect can be. In the proposed design the two predictions differ by over two orders of magnitude. A simulated 2,000-trigger experiment gave 27 doubles on the dim trials and none on the full trials. No experiment has been performed here.

![Four possible phase choices ensure both outputs can exceed the tagged power. The other panel shows the accumulated evidence for a simulated photon run](taggedcontrol.png)

## Five settings, one comparison

Use one balanced beam splitter and two on/off counters. Prepare the inputs before a fresh random choice among five equally likely settings.

* Four full settings leave the signals mode matched and apply a phase of $0,\pi/4,\pi/2,3\pi/4$ to one input. The phase is constant over its entire packet.
* The dim setting transmits 58% of each incident power and gives the inputs orthogonal polarizations. Start with a common polarization selected before randomization. The additional polarization serves only to label the inputs. A counter sensitive to that label changes the problem.

Let $C_j$ be the probability of both counters firing per trigger at full setting $j$, and $D$ the corresponding probability at the dim setting. Retain every trigger, including no clicks, single clicks, missed gates and out-of-window events under a declared policy. The conditional classical prediction is

$$
\boxed{D\le C_0+C_1+C_2+C_3.}
$$

The four terms are a **sum** of per-setting probabilities. With uniform setting choice, this is equivalent to a nonpositive mean score with $+1$ for a dim double, $-1$ for any full double and zero otherwise. No emitted intensity or curve is fitted.

## Why the bound survives correlated thresholds and memory

Condition on everything prepared before the current setting, including previous records, any common randomness of the counters, and the two arbitrary classical wave packets $A,B$. Suppose the probability of a double is a common function $F(I_1,I_2)$ of the two incident integrated powers, nondecreasing in each. It can change with the conditioned data. The counters need not be independent or identical. Deterministic preassigned thresholds, including [the seven-row imitation](quarterflags-imitation.csv), are included.

Set $a=(\|A\|^2+\|B\|^2)/2$ and $\langle A,B\rangle=a r e^{i\phi}$ with $0\le r\le1$. The full outputs have powers $a(1\pm r\cos(\phi+\theta_j))$. The dim outputs each have power $ta$ at intensity transmission $t$ since the polarizations are orthogonal. At zero incident power the comparison is immediate.

For $m$ equally spaced angles modulo $\pi$, one angle puts $\phi+\theta_j$ within $\pi/(2m)$ of a right angle modulo $\pi$. Both outputs then have at least $a[1-\sin(\pi/(2m))]$. If
$$
t\le t_m=1-\sin(\pi/(2m)),
$$
that full setting dominates the dim setting at **both** ports. Apply the common monotone double response. The fortunate full setting can vary with the hidden fields, but the sum of all the nonnegative full probabilities always covers the dim probability. The bound therefore holds conditionally on the past, without a fixed source distribution. An independent present choice is essential.

The transmission ceiling is sharp, even if the $m$ angles can be redesigned. Any $m$ angles on a circle of circumference $\pi$ leave a gap at least $\pi/m$. Put the desired balance point at its center using equal, fully overlapping classical fields. The weaker output at each full setting is at most $t_m a$. If $t>t_m$, a common sharp threshold between these powers and $ta$ accepts the dim pair and no full pair. With just one phase there is no positive safe transmission. In the four-angle 58% design the coefficient of one on the sum is also sharp. For equal aligned fields and thresholds $0.55a$ only the $\pi/2$ full setting and the dim setting give doubles.

## Calibration and counterexamples

At four phases $t_4=0.617316\ldots$. Allow 0.01 radians error per full setting, residual dim interference at most 2% of the dim power and additional errors of $0.005a$ per port per setting. Use 0.58 as the maximum calibrated transmission before the residual allowances. In units of $a$ the weaker full signal at the selected angle is at least
$$
1-\sin(\pi/8+0.01)-0.005>0.60309
$$
and the stronger dim signal at most $0.58(1.02)+0.005=0.5966$. The strict margin accommodates an abrupt threshold. It requires a power guarantee on the admitted modes. An average transmission measurement alone is insufficient.

* If the setting leaks in advance, equal classical inputs can cancel at one port for each chosen full phase. The orthogonally tagged control still illuminates both.
* If both detectors accept only the polarization introduced by the tag, both see zero at full power. Each sees $0.29a$ from one rotated equal input in the dim case. A threshold of $0.25a$ defeats the inequality.
* A dead-time mechanism suppressing doubles at higher energy could break monotonicity. Being correlated before the setting is allowed. Changing response in reaction to a control label or a newly resolved waveform is a different premise.

The test assumes integrated gated energies are sufficient for the counter response once the pretrial state is fixed. Calibration should vary polarization, pulse shape, arrival time and intensity separately and together. Check detector recovery, electronic cross-talk, setting leakage and the control's effects on the trigger. Use a gate that includes both input packets and a fixed rule for edge events. Ordinary energy-dependent loss can be part of the monotone law. The application to a physical apparatus is conditional on these checks.

## The identical quantum experiment

Send one photon into each input in identical wave packets. Changing the phase of an occupied input gives only an overall phase. Bose interference yields the two bunched outputs with equal probabilities. The dim polarization tag makes the alternatives distinguishable, giving one photon in each port with probability one half before common loss. For squared packet overlap $w$, the split probability is $(1-w)/2$. With independent per-photon detection probability $z=\eta t$, dark probability $b$ per detector per gate and no within-gate rearming, the four records have probabilities
$$
\begin{aligned}
U&=(1-b)^2(1-z)^2,\\
C&=b[1-(1-b)(1-z)^2]+(1-w)(1-b)z^2/2,\\
P(A\text{ only})&=P(B\text{ only})=(1-U-C)/2 .
\end{aligned}
$$
Here $U$ means neither. In the first analytic check we incorrectly used $(1-b)^2$ on the last term of $C$. The independent Fock calculation disagreed. Subtracting the bunched double rate from the split double rate gives $(1-b)z^2$. This corrects the comparison and retains the effect of a genuine count masking a dark count.

With $\eta=0.70$ and $b=0.0001$ the predictions per trigger of each type are

| Setting | Neither | A only | B only | Both |
|---|---:|---:|---:|---:|
| Each full angle | 0.089982 | 0.454963 | 0.454963 | 0.000091 |
| Dim, orthogonal | 0.352765 | 0.282380 | 0.282380 | 0.082474 |

The dim excess above the sum is 0.08211. The signed score mean is 0.01642. The earlier seven-row classical imitation with equal output powers gives a double rate of 0.000091 at both full and 58% transmission. It obeys the inequality and fails to reproduce the quantum dim response.

## Decision and power

Preregister 2,000 trials and the one primary five-setting design. If any deviations from the ideal classical comparison raise the **conditional** expected score to at most $\delta=0.0005$, form
$$
L_0=1,\qquad L_n=L_{n-1}\frac{1+Y_n/2}{1+\delta/2}.
$$
Under that null the conditional expected multiplier is at most one. The product is nonnegative, so [Ville's inequality and the prior statistical method](taggedcontrol-protocol.md) give at most a 1% chance of ever reaching 100. Reject on a crossing. Keep all outcomes to the declared end. The allowance is a per-history bound on upward score bias. A retrospective average error does not justify it. If settings or thresholds are selected after observing data, this rule needs fresh data or a separate multiplicity adjustment.

For the independently repeated quantum prediction the positive score probability is $p=D/5$ and negative probability $q=\sum_j C_j/5$. Sum over the binomial number $k$ of negative outcomes. Among the remaining $n-k$ the number of positive outcomes is binomial with parameter $p/(1-q)$. Compare the resulting product to 100. Exact fixed-end rejection probabilities are 0.8879 at 1,000 triggers and 0.999954 at 2,000. They lower-bound the chance of a crossing. With a 2% admixture of fully distinguishable pairs in the full setting, fixed-end power falls to 0.8192. At 5% it is 0.0788. Independently measure overlap and multiphoton contamination for any quantitative forecast. The [sensitivity tests](taggedcontrol-stress.csv) also include vacuum, an extra photon and tag failure.

Run **python3 -B LocalExchange/taggedcontrol.py** in the [pinned environment](README.md#replay), seed 90004. Direct creation operators and analytic laws agreed at $10^{-9}$ after the correction above. Complex classical fields with preassigned thresholds passed 60,000 ordering checks. The phase grid was refined independently to 2,047 points per angle count and compared to the exact midpoint including $m=11$. The memory control steers the one successful full setting using the preceding choice. All these are numerical checks. The 2,000-trigger synthetic trace crossed 100 at trial 1,025. Among 20,000 simulated runs the fraction above 100 at the end was 0.9999, with predicted Monte Carlo standard error about 0.000048.

**Scope.** The inequality challenges a definite class of classical field-to-record models. Standard quantum mechanics supplies the violating prediction. It assumes the source state, quantum exchange symmetry and a detector rule. This is a way to test whether classical wave geometry plus monotone energy readout is sufficient. It leaves the origin of a fixed action and a single irreversible event open.
