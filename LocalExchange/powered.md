# 84T · What sets the brightness of the winning lamp?

[Index](README.md) · [Prior work and test design](powered-protocol.md) · [Program](powered.py) · [Data](powered-data.csv) · [Controls](powered-trials.csv) · [Near ties](powered-close.csv) · [Replay](README.md#replay)

Imagine a row of identical powered lamps. Each dims its neighbors more strongly than it dims itself. A slightly brighter lamp gradually wins. At full brightness its own supply sets the reading. An experimenter could easily mistake this standardization for a fixed amount of light arriving at that lamp.

We can now build this example without supplying the winning label. Feed the [short pulse](earlyorder.md) into identical competitors. Under the exact symmetry below, the right lamp wins with the familiar probabilities. The common final activity is a property of the **receiver**. Neither a freely propagating packet of action nor an irreversible record follows.

![The leading activity reaches saturation, while the strength ratio takes longer to resolve a close call. A tie and equal inhibition never develop the required contrast.](powered.png)

For $p=(.6,.3,.1)$ and $X=(.3,.45,.25)$ the three seeds are .100776, .093838, .090228. The first lamp reaches a tenfold lead after 16.159 growth times. It then reads only .63347 of saturation. Lowering the first seed by 10% changes the eventual winner to the second. So does giving the second a 2% advantage in its linear growth term. These are definite counterexamples to robustness under arbitrary small manufacturing tolerances across the input ensemble. Even smaller seed biases suffice on closer draws.

## Conditional model and geometry

Measure time $t$ after seeding in units $1/\gamma$ where $\gamma$ is the positive growth rate. Write $I_i$ for stored receiver action in units of the isolated saturated value $A$. The ideal transfer to a seed is $w_i=\kappa q_i$, with $\kappa$ including transduction efficiency and $N/A$ for a passive conversion. An active conversion must include its own supply. We couple the channels in one local device. No communication between remote settings is assumed.

$$
 \dot I_i=I_i(1-I_i-\beta\sum_{j\ne i}I_j),\qquad I_i(0)=w_i,\qquad \beta>1.
$$

This is familiar [mode competition and population dynamics](powered-protocol.md). Let $S=\sum I_i$, $P_i=I_i/S$. For any nonzero seed, positive components stay positive and zeros stay zero by uniqueness. Since $\dot S=S-\beta S^2+(\beta-1)\sum I_i^2$, logistic bounds keep $S$ bounded above and away from zero. With $du=(\beta-1)S\,dt$,

$$
 \frac{dP_i}{du}=P_i(P_i-\sum_j P_j^2),\qquad
 \frac{d}{dt}\log(I_i/I_j)=(\beta-1)(I_i-I_j).
$$

On the support simplex this is steepest ascent of $\frac12\sum_i P_i^2$ for the metric $\sum_i dP_i^2/P_i$. Indeed pairing the velocity with any zero-sum variation gives $\sum P_i\,dP_i$. In coordinates $\sqrt{P_i}$ the metric is four times the ordinary sphere metric. The geometry describes the competition neatly. It supplies neither the sign of $\beta-1$ nor the initial shares.

Equal components remain equal. A strict leader never loses rank. For a largest seed $w_*$ and any smaller positive one, $P_*-P_j\ge (1-w_j/w_*)/m$ since the loser-to-leader ratio decreases. Its logarithm therefore goes to minus infinity. With $k$ tied leaders the limiting shares are $1/k$ on those leaders. The scalar equation $(1/S)'=-1/S+\beta-(\beta-1)\sum P_i^2$ then gives

$$
 I_{\rm leader}(\infty)=\frac1{1+(k-1)\beta},\qquad I_{\rm other}(\infty)=0 .
$$

Almost surely $k=1$ with the given continuous draw. The output is exactly exclusive only in the limit for positive seeds. A tie for largest maps to a coexistence saddle, including the triple tie. The finite-time physical state is smooth there. A losing tie leaves the leading outcome unchanged. No singular phase or topological defect is needed.

With $\beta=1$ all ratios are frozen, as with identical linear amplification. With $0\le\beta<1$ initially positive channels equalize. In this case $S$ remains positive and bounded by logistic comparison, and in time $(1-\beta)\int S\,dt$ the largest-to-smallest log ratio decreases at the rate of their share difference. A limiting ratio above one would bound this difference away from zero. An unseeded system stays dark in all these deterministic models.

## Time to a chosen contrast

A useful direct integration includes arbitrary multiplicities and works in physical growth times. Put $b=\beta/(\beta-1)$ and $0\le v<1/w_*$. Define

$$
 D(v)=\prod_i(1-v w_i)^{-b},\qquad
 e^t=1+\frac{1}{\beta-1}\int_0^v D(s)\,ds,\qquad
 I_i=\frac{e^t}{D(v)}\frac{w_i}{1-v w_i}.
$$

Indeed $\dot v=(\beta-1)e^t/D(v)$ and $d\log D/dt=\beta S$. Differentiation gives the competition equations including the initial values. The pole makes the integral diverge, so the parametrization covers all finite times. This is a direct quadrature of a known integrable example in three dimensions.

Let $r=w_{(2)}/w_*$ be the second-to-first seed ratio. For a reporting contrast $0<\eta<1$, the first time with runner-up at most $\eta$ times leader is zero for $r\le\eta$ and infinite for $r=1$. Otherwise insert

$$
 1-v w_*=\frac{\eta(1-r)}{(1-\eta)r}
$$

in the time integral. Scaling all seeds by $c>0$ divides $e^t-1$ by $c$ at fixed contrast. This is a direct measurable dependence on seed strength even when the final height is the same. With $k\ge2$ leading seeds separated from the maximum by relative deficits proportional to $\epsilon$ (one exact leader, the other $k-1$ with positive fixed coefficients), all remaining deficits bounded away from zero and $w_*$ bounded above and below, the time is

$$
 t=\frac{1+(k-1)\beta}{\beta-1}\log(1/\epsilon)+O(1).
$$

In $h=1-v w_*$ the lower endpoint is proportional to $\epsilon$. The $k$ small denominator factors are comparable to $h$ on the integration interval. Thus $e^t$ has order $\epsilon^{1-kb}$. The [close-seed table](powered-close.csv) checks this with up to eight channels. A delayed decision at fixed tolerance is distinct from exact exclusivity.

## Checks, readings and cost

The [140 trials](powered-data.csv) use seed 8420, matrix exponential and direct ODE integration in activities, without a rank in the evolution. RK45 and refined DOP853 check the contrast quadrature. Maximum refined discrepancies were $7.65\times10^{-12}$ in time and $1.10\times10^{-12}$ in activity. Seven eight-channel cases at $\beta=1.5$ exceeded the initial 65-time observation window. We kept the time-65 readings, extended **every** run to 200 and observed all 140 reach the contrast. [Replay](README.md#replay).

[Failed control and correction](powered-trials.csv) with pump off uses linear decay in place of growth. The direct activity solver registered a spurious crossing at 39.57 when both readings were below its absolute accuracy. In fact $I_i(t)\le w_i e^{-t}$, so the log ratio can change by at most $(\beta-1)w_*$ for the leading pair. The example cannot reach tenfold contrast. A second solve in log activities confirms this. The unchecked time remains in the file. Tiny negative values of dying modes in other controls are numerical errors.

Independently calibrate $\gamma,A$ in one-channel runs, $\beta$ in balanced two-channel runs, then measure all intensities and both pump and loss powers over time. For two otherwise identical launches with transducer gain ratio 10, the worked example predicts 16.159 and 13.857 growth times. Resolve the contrast crossings using brackets from all meter uncertainties and an independently calibrated clock. Reject the symmetric prediction if 10 lies outside the propagated interval for $(e^{t_1}-1)/(e^{t_{10}}-1)$ after allowing for gain calibration. An error of .02 in each dimensionless time contributes about 4.1% at these times. Holdouts at other gains are separate tests. Record unresolved and failed launches. A linear amplifier predicts no such crossing.

This is an ordinary classical device with additional state and an externally maintained drive. A coherent field with the same powers feeding this receiver predicts the same result. A single photon gives no simultaneous deterministic vector of measured powers. With this rate law a natural bookkeeping splits gain $A\gamma S$ and saturation losses $A\gamma(\beta S^2-(\beta-1)\sum I_i^2)$ in action per second. Only the net is fixed by the equation. For equal carrier frequency multiply by that angular frequency for power. Under this split maintaining the final activity forever costs infinite integrated pump action. Reading a stored activity once, integrating a lamp's continuing output and writing a permanent memory are different operations. A rescaled saturation $A$ is consistent with exactly the same dimensionless geometry.

**Verdict.** The short pulse and symmetric competition replace a slow coherent transfer by an ordinary active selection mechanism. They also introduce $m$ receiver activities, a transducer, gain, cross-saturation and a chosen scale. For just the label, comparing the original scores directly is simpler. For a laboratory test, the extra structure predicts a measurable delay. We next ask how often that delay is long under the actual input law.
