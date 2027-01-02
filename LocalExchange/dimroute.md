# 90E · A dim straight path and four balanced mixtures

[Index](README.md) · [Prior work and test design](dimroute-protocol.md) · [Program](dimroute.py) · [Data](dimroute-data.csv) · [Geometry](dimroute-geometry.csv) · [Fields](dimroute-fields.csv) · [Two-bin failure](dimroute-bins.csv) · [Optical checks](dimroute-checks.csv) · [Trials](dimroute-path.csv) · [Records](dimroute-records.csv) · [Power](dimroute-repeat.csv) · [Stress tests](dimroute-stress.csv) · [Replay](README.md#replay)

**Keep the same polarization throughout.** Use the same two input paths and detectors for five random settings. Four settings mix the inputs equally at full power with different relative phases. The fifth routes them straight to the counters at 40% transmission. No delay, frequency shift or polarization label is required.

If the inputs are identical single photons, the full-power mixer makes them leave together. With the mixer turned to direct routing they go to separate counters. Ordinary quantum mechanics predicts about **7.84% double clicks** in the dim direct setting and **0.0091%** in each bright setting for the specified counters. A classical wave, even with coordinated thresholds that remember earlier trials, must obey a different relation if each counter responds only to the gated power and the double response increases with both powers.

![The most restrictive imbalance in the direct test and the ordinary two-photon response as the mixer is tuned](dimroute.png)

A serious limit remains. A receiver that reads two temporal bins separately can defeat the comparison. The [counterexample](dimroute-bins.csv) has increasing response in every bin.

## The classical guarantee from three coordinates

Prepare arbitrary classical fields $A,B$ before selecting the current setting. Put $a=(\|A\|^2+\|B\|^2)/2$ and, for $a>0$, define
$$
z=\frac{\|A\|^2-\|B\|^2}{2a},\qquad x+iy=\frac{\langle A,B\rangle}{a}.
$$
Cauchy–Schwarz gives $x^2+y^2+z^2\le1$. This ball describes the coherence of the two inputs. It allows partial overlap, changing powers and many internal modes. The direct powers in units of $a$ are $t(1+z),t(1-z)$. At a full setting they are $1+u_j,1-u_j$ with $u_j=x\cos\theta_j-y\sin\theta_j$. At zero input power the two comparisons coincide.

Use $\theta_j=j\pi/m$, $0\le j<m$. Let $c=\sin(\pi/(2m))$. One direction samples the quadrature within $\pi/(2m)$ of its zero, so $|u_j|\le c\sqrt{1-z^2}$. The two full powers dominate their respective direct powers precisely when $|u_j-tz|\le1-t$. For that chosen direction
$$
|u_j-tz|\le c\sqrt{1-z^2}+t|z|\le\sqrt{c^2+t^2}\le1-t
$$
provided
$$
\boxed{\displaystyle t\le\frac{1-c^2}{2}=\tfrac12\cos^2\!\left(\frac{\pi}{2m}\right).}
$$

Consequently, for the [90D joint monotone response](taggedcontrol.md), the dim double probability $D$ cannot exceed $\sum_j C_j$, the sum of the full double probabilities. The good full setting may depend on the hidden inputs. Summing covers that choice without observing it. The argument applies for each pretrial state of the apparatus. It needs independent present choices and the same conditional response function for all settings. It does not require independent detector fluctuations.

### The most difficult case is an unequal pair of waves

For the specified signed list of angles and fixed output labels this ceiling is exact. Take proportional fields with $z=-(1-c^2)/(1+c^2)$ and relative phase $-(m-1)\pi/(2m)$. Then all $u_j$ are positive and at least $c\sqrt{1-z^2}$. The second port is never brighter than $1-c\sqrt{1-z^2}$. Its direct power exceeds this for every $t>(1-c^2)/2$. A threshold placed strictly in the gap on that port and low enough on the other gives a dim double and no full double. Both direct inputs are nonzero for finite $m\ge2$.

At four angles the limiting absolute imbalance is 0.74452. Assuming equal input powers would incorrectly authorize direct transmission up to 0.61732. The actual ceiling is 0.4267767. Adding a setting that swaps the output labels changes the optimization. It rescues this particular witness and is not included in the claim.

With the programmed 0.40 setting, replace $c$ by $\sin(\pi/8+0.01)$ to cover 0.01 radians of phase error. Allow extra per-port power errors of $0.005a$ at each of the two settings being compared. The normalized margin remains at least
$$
1-0.40-\sqrt{\sin^2(\pi/8+0.01)+0.40^2}-0.010>0.0300 .
$$
The 40% input transmission is a calibrated upper limit before these errors. Mode variation, imperfect splitting, insertion loss and switching transients must be contained in those error budgets over all admitted signals. Otherwise this power comparison has not been certified.

## A failure when the counter sees more of the pulse

Use two time bins, input amplitudes $A=(1,1)$ and $B=(e^{7\pi i/8},e^{3\pi i/8})$. Make a counter fire only when **both** bins at its port exceed 0.25. The direct outputs have power 0.40 in every bin. For phases $0,\pi/4$ the first port has only 0.07612 in its first bin. For $\pi/2,3\pi/4$ it has the same small value in its second bin. Thus $D=1$ and $\sum C_j=0$. The response is monotone in every bin. The good angle for one bin need not work for the other.

This exposes an assumption about the record left by a wave history. Measuring the total gate energy suffices for the inequality. Retaining the internal history in the detector can change the conclusion. A calibration on pulses of only one shape does not resolve that question.

## Quantum comparator and how to count

The [variable splitter is standard](dimroute-protocol.md). With mixing transmission $T$ the two creation operators transform by
$$
\begin{pmatrix}\sqrt T & e^{i\theta}\sqrt{1-T}\\
\sqrt{1-T}&-e^{i\theta}\sqrt T\end{pmatrix}.
$$
Each column gives the outputs of one input. For one photon in each mode, the amplitude for leaving separately is $e^{i\theta}(1-2T)$ when the wave packets match. For squared overlap $w$, the split probability is $s=T^2+(1-T)^2-2wT(1-T)$. Hence balanced mixing gives $s=0$ on a matched pair. Straight transmission gives $s=1$ irrespective of overlap. $T$ controls mixing, while $t$ controls common attenuation. The direct matrix can add a sign to the second arm without changing any single-port intensity or the two-photon prediction.

Use independent efficiency 0.70, dark probability $b=0.0001$ at each detector, and $e=0.70t$. For one fixed gate with on/off readout,
$$
P_0=(1-b)^2(1-e)^2,\qquad
P_2=b[1-(1-b)(1-e)^2]+s(1-b)e^2 .
$$
Each one-port outcome has probability $(1-P_0-P_2)/2$. The ideal numerical prediction is

| Setting | Neither | A only | B only | Both |
|---|---:|---:|---:|---:|
| Each of four full settings | 0.089982 | 0.454963 | 0.454963 | 0.000091 |
| Dim direct | 0.518296 | 0.201632 | 0.201632 | 0.078440 |

An equal random choice of the five settings gives predicted signed mean $(D-\sum C_j)/5=0.0156153$. Use the [90D scoring rule](taggedcontrol.md#decision-and-power). Record every trigger. Give $Y=+1$ to a direct double, $Y=-1$ to any bright double and zero otherwise. Starting at one, multiply by $(1+Y/2)/(1+0.0005/2)$ each time. Under the comparison and a conditional upward score error of at most 0.0005 the result is a nonnegative supermartingale. Require a crossing of **200** in 2,000 triggers. If both the tag and bypass designs are used, require 200 in each design for its own rejection, controlling the chance of any false rejection at 1% by a union bound. The single-design 100 threshold in 90D does not apply to this combined use.

Measure optical mode overlap, source number distribution, counter dark behavior and gate timing independently. Check switch-dependent recovery, frequency and pulse-shape dependence, path delays, saturation, electronic vetoes and whether the current setting is readable except through deposited power. Treat missed triggers with a declared score and count possible suppression in the conditional error budget. These are physical assumptions. No measurement of the source intensity enters the inequality. A classical violation caused by the two-bin mechanism would invalidate an interpretation as evidence against all classical waves.

## Reproduction and decision

Run **python3 -B LocalExchange/dimroute.py** in the [pinned environment](README.md#replay), seed 90005. Complex five-mode fields and the exact limiting input passed the ordering tests. The imbalance grids refined from 17 to 1,025 points including a separate exact extremizer and a reserved 13-angle comparison. Explicit occupation amplitudes agreed with the analytic split law over 101 transmissions within $10^{-9}$.

The simulated trace crossed 200 on trigger 1,067. There were 27 direct doubles in 404 direct attempts and zero in 1,596 mixed attempts. Summing binomial probabilities, this time conditioning first on the number of direct doubles, gives fixed-end power 0.999395 at the stated source. In 20,000 repetitions the simulated fraction was 0.99945 with standard error 0.000174. With 1% extra $(2,1)$ inputs the fixed-end prediction drops to 0.98051. A 1% vacuum component alone gives 0.99928. A 2% loss of squared overlap gives 0.68341. These forecasts have no experimental status.

**Decision.** The direct gate removes the polarization tag and gives nearly the same forecasted effect. It remains a test of the joint optical and response model. The coherence ball supplies a simple derivation of what classical waves can do. Quantum mechanics still supplies the individual photon states, the statistics of their exchange and the counter rule. No action quantum or new spacetime direction has followed.
