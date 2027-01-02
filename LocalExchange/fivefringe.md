# 66L · Four delay checks predict the direction of interference

[Index](README.md) · [Prior work and test design](fivefringe-protocol.md) · [Program](fivefringe.py) · [Data](fivefringe-data.csv) · [Rational checks](fivefringe-check.csv) · [Trials](fivefringe-trials.csv) · [Replay](README.md#replay)

How can we test the energy account using only a mark on the final runs? Send a pulse and a delayed copy as one coherent wave. Reverse the relative sign and repeat. We can predict a large change in how often the display lights **without knowing the detailed spectrum or the detector's response curve**.

Four checks of the incident wave, a 60% activation calibration and a small bound on the energy that escapes on successful trials suffice under the assumptions below. They force the first phase setting to beat the second by **at least 47.49 percentage points**. In a five-band simulation the difference was 64.87 points. Uniform activation at the same 60% rate produced essentially no contrast. That control lets more energy escape.

![The proof checks two curves everywhere. The control on the right meets the activation requirement but violates the energy budget.](fivefringe.png)

The reasoning is geometric. The four overlap checks limit how much of the wave can point in each timing direction. If little energy leaves on successful trials, most successes must come from a particular part of the circle. That fixes which way the two pulses tend to interfere. Ordinary frequency filtering predicts this effect.

## Exact statement

Use [66K](fewturns.md) with a fixed gap and no outside energy supply. Write $x=(u-d)\bmod1$, $\mu$ for the input phase distribution and $\nu\le\mu$ for the part raising a mark. Require
$$
 \left|\int e^{2\pi i jx}\,d\mu\right|\le .002\quad(j=1,2,3,4),\qquad
 .598\le p=\nu([0,1))\le .602,\quad R_1\le .13 .
$$
Here $R_1$ is the capped residual **per trigger** on the original pulse. In particular $\int x\,d\nu\le .13$. The stationary spectral response is fixed across all preparations. This restriction makes the successful component of a coherently reweighted input scale with its frequency intensity. An arrival-dependent gate can break the statement.

Put $C(x)=\cos(2\pi(x-.20))$, $v=\int C\,d\mu$, $c=\int C\,d\nu$. The new input amplitudes are the original times $1\pm e^{2\pi i(x-.20)}$, separately normalized. A controlled delay and phase at the source set this reference. The unconditioned mark rates are
$$
 P_\pm=\frac{p\pm c}{1\pm v},\qquad P_+-P_-=\frac{2(c-pv)}{1-v^2}.
$$
The denominators matter because the input overlaps need only be small.

## A certificate independent of the optimizer

Define $Q=-.56+\sum_{j=1}^4[a_j\cos(2\pi jx)+b_j\sin(2\pi jx)]$ with the following exact decimal coefficients.

| $j$ | $a_j$ | $b_j$ |
|---|---:|---:|
| 1 | −.83 | −.19 |
| 2 | −.51 | −.20 |
| 3 | −.26 | −.09 |
| 4 | −.13 | −.02 |

For every $0\le x\le1$,
$$
 Q(x)\le0,\qquad Q(x)+2.58-5.69x\le C(x).
$$
To check these, subtract the right sides. The second derivatives in magnitude are bounded by $40[1+\sum j^2(|a_j|+|b_j|)]=416.4$. On 128 equal intervals the error from linear interpolation is at most $416.4/(8\cdot128^2)$. The [short verifier](fivefringe.py) checks each node with rational arithmetic. Reduce turns to $[-1/2,1/2]$, substitute $\pi\simeq3.14159265359$ and use the Taylor polynomials through degree 20. The argument error is below $10^{-11}$ and each remainder is at most $3.142^{21}/21!$. Allow $10^{-7}$ in the combined value. The two grid maxima are below $-.0078$ and $-.0185$. Even after adding .00318 both are negative. The [32 and 64 interval attempts](fivefringe-check.csv) were inconclusive with this method.

Integrate the first inequality against $\mu-\nu$ and the second against $\nu$. Then
$$
 c\ge -.56-.002\sum(|a_j|+|b_j|)+2.58(.598)-5.69(.13).
$$
Since $|v|\le.002$, the numerator in the contrast formula is at least **.474952**. The denominator is positive and at most one. This is a lower bound, with no optimality claim. It uses only a low-degree polynomial and three input calibrations, without reconstructing the detector or guessing how many spectral bands there are.

## Reproduction and possible rejection

The [protocol](fivefringe-protocol.md) was registered while the [66K work](fewturns-protocol.md) was being replayed separately. Run **python3 -B fivefringe.py**, seed 66012. The [optimization](fivefringe-data.csv) was used to find coefficients. With exact moments and activation the grid optimum tends toward .533. That more restrictive number is not used for inference. The rational check alone proves the rounded bound with the stated errors.

Take unit mass distributed equally over the five bands $[j/5,j/5+.02]$ in cycles per step above the gap. Accept the lowest three. Then $R_1=.126$, and the two rates are .922756 and .277244 by integration. The script applies the two coherent multipliers to 20,000 spectral samples and checks that analytic contrast to $10^{-9}$. Uniform acceptance .60 instead costs .246 and has zero contrast. Both devices have exactly the same single-pulse activation. A phase-randomized pair is a different preparation.

Verify four complex autocorrelations, single-pulse activation and the joint capped energy independently of the phase trials. Include unobserved energy channels and ambiguous launches conservatively in the upper budget. Check gap, clock phase, waveform calibration, unwanted input quanta, losses, trigger definition, recovery and dark events. Keep all failed triggers at zero for the phase comparison. With 12,000 independent launches per phase and further adverse difference bias .02, reject the joint assumptions below .25 signed difference. Hoeffding gives false rejection below $e^{-504}$ and missed rejection for the uniform control below $e^{-634}$, plus calibration risks. [Simulated counts](fivefringe-trials.csv) were 11,075 and 3,291. The control produced 7,166 and 7,183. In practice independent preparation and energy checks will dominate the risk.

No experiment has been performed. The ideal acceptance masks need a physical implementation. A deviation could diagnose a changed filter, energy supply, phase preparation or time-dependent response. This is a test of the specified stationary accounting, with no new prediction relative to quantum mechanics.
