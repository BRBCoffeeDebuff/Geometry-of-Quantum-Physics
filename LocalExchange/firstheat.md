# 66A · Which detector moved first?

[Index](README.md) · [Prior work and test design](firstheat-protocol.md) · [Program](firstheat.py) · [Data](firstheat-data.csv) · [Joint](firstheat-joint.csv) · [Controls](firstheat-check.csv) · [Trials](firstheat-trials.csv) · [Replay](README.md#replay)

Send 70% of a wave to A and 30% to B. Which detector moves first? With the 70% pulse earlier, A moves first on **67.96%** of launches. With exactly the same pulses in reverse order, that falls to **41.67%**. The total going to each port hasn't changed.

The second surprise is where the mark went. Both detectors moved on 27.84% of launches. Only 5.42% ended with both still raised. Each time a switch drops it can give back the energy it received. One winning timestamp can conceal several transfers.

![Time order affects the first switch. Observing every switch, the final switches and a photon counter give different records.](firstheat.png)

These are predictions of a specified thermal model. [Barrier activation](firstheat-protocol.md) is a real ingredient in some detectors. Here we test what it can explain by itself. Earlier detector calculations that **start with** absorption of a photon can explain its amplification while already assuming the discrete input.

## Local switch with an adjustable barrier

Time is in units of one bin. Each path has a blank bit with excited energy $\epsilon>0$. Initially both are zero. The prescribed wave changes the rates of a thermal transition without moving either energy level. For dimensionless intensity $I_i(t)$ and bath temperature $T_b$ set
$$
 k_i^+(t)=h(I_i(t)),\qquad
 k_i^-(t)=r h(I_i(t)),\qquad r=e^{\epsilon/(k_BT_b)}.
$$
Rates are per bin. An Arrhenius barrier $B_i$ above zero would give $h=\nu\exp[-B_i/(k_BT_b)]$. Lowering the common saddle accelerates **both** directions. Choose a sufficiently large attempt frequency on the finite test range. A zero rate is a closed contact. The switches and thermal noises are independent conditional on the known waves. No switch disables another. A passive ideal diagnostic records every transition.

This is the [standard freedom of local detailed balance](firstheat-protocol.md). The ratio fixes neither $h$ nor its dependence on intensity. The energy from the bath into bit $i$ along a trajectory is
$$
 Q_i=\epsilon(\#\text{up}-\#\text{down})=\epsilon\,Y_i(t_{\rm end}).
$$
There is no level work in this reduced model. Changing barriers and restoring the devices can cost external resources. The wave acts as a prescribed control with no equation deducting $\epsilon$ from it. The detector gap is an input. At carrier angular frequency $\omega$ a retained energy $\epsilon$ would give action $\epsilon/\omega$ only by assigning that frequency to the transfer. A common action would require an independent relation between gap and frequency.

### Three ordinary predictions

Write $A_i(t)=\int_0^t h(I_i(s))\,ds$ and $A_i$ for its terminal value. The three possible readouts give
$$
 \begin{aligned}
 \Pr(i\text{ first})&=\int h(I_i(t))e^{-\sum_j A_j(t)}dt,\\
 \Pr(i\text{ ever rose})&=1-e^{-A_i},\\
 \Pr(i\text{ ends raised})&=\frac{1-e^{-(1+r)A_i}}{1+r}.
 \end{aligned}
$$
The first two follow by survival until the first upward jump. The last follows by solving $\dot y=h[1-(1+r)y]$. The ever flags are independent across ports, as are the end flags, within this fixed-wave model. The full first, ever and end variables on the same launch are generally dependent.

With zero dark rate and the same time envelope for both intensities, choosing $h(I)=cI$ gives the normalized port fractions **among first transitions**. Even in a square pulse this requires a choice. At arbitrary positive constant intensities $x,y$, obtaining $x/(x+y)$ among first transitions is equivalent to $h(x)/x=h(y)/y$. Requiring this for every pair forces linearity. Fixing only the sum $x+y=1$ leaves a symmetric multiplier free. A response proportional to $I^2$ preserves phase symmetry and detailed balance and gives $49/58$ at 70/30. Neither the common quarter turn nor a trigger threshold supplies the linear law.

For disjoint, dark-free pulses the difference of first-A probabilities between AB and BA is exactly
$$
 (1-e^{-A_A})(1-e^{-A_B}) .
$$
This equals the probability both ever rose. Only those launches have competing orders. The identity concerns independent port clocks and no dark background. An order-independent label defined after seeing all times would be a different readout.

## Identical wave exposure and separate photon comparison

Take $h(I)=.02+1.6I$, $r=3$. Each pulse lasts one bin with intensity equal to its share. Compare simultaneous illumination in bin one followed by a dark bin, A then B, or B then A. No event is removed from the denominator. A blank exposure alone produces at least one activation with probability .07688. At 70/30 the two separated orders give the same following pattern probabilities.

| Records over two bins | Neither | A only | B only | Both |
|---|---:|---:|---:|---:|
| Thermal, ever raised | .18637 | .40815 | .12711 | .27837 |
| Thermal, end raised | .58781 | .19342 | .16460 | .05416 |
| Ordinary absorber, coherent pulse | .18637 | .40815 | .12711 | .27837 |
| Ordinary absorber, one photon | .18637 | .54437 | .23765 | .03160 |

For the same classical waves and switches the rate equations already are the shortest prediction. A diagonal quantum jump process with jump operators $\sqrt h\,|1\rangle\langle0|$ and $\sqrt{rh}\,|0\rangle\langle1|$ gives the same path law. A conventional optical counter is a **separate comparator**. Take independent path counters of efficiency $\eta=1-e^{-1.6}$ and Poisson dark attempts at .02 per bin per counter. A coherent state with mean incident photon number $1.6/\eta$ produces the same first and ever statistics by thinning. The dark-free chance of any count matches that for one photon at efficiency $\eta$. The incident energies differ.

For a single excitation in the normalized pair of specified time modes with squared shares $p_i$, photon detection adds no signal with probability $1-\eta$, or one at $i$ with probability $\eta p_i$. Combine that flag by logical OR with independent dark flags. For first times the signal age density in a bin is $\eta I_i$ and survival to $t$ is $1-\eta\sum_i\int_0^t I_i$. Add the first dark-event density times this survival, with the common factor $e^{-.04t}$ for no earlier dark event. This gives first A probabilities .56788 and .55255 in the two orders. Each port latches after its first attempt until the two-bin window closes and is fully reset before the next launch. There is no multiphoton component in this ideal one-photon example. The numbers are comparison calculations, not a proposed source certification. Actual contamination, jitter and recovery would need separate bounds.

Increasing $r$ to 9 doubles the gap at fixed temperature. All first and ever probabilities stay fixed. The mean number of final raised bits changes from .46635 to .19945. No observation of first time alone prices the mark.

## Reproduction and falsification

Run **python3 -B firstheat.py**, seed 66001. The code propagates a generator on the current two bits, visited ports and first port, and compares with the three analytic predictions to $10^{-10}$. It also generates direct event times, checks energy path by path, integrates photon times independently and saves the [joint table](firstheat-joint.csv). The 101 settings are a scan. [Controls](firstheat-check.csv) change the gap or response or close the contacts entirely.

The [registered order test](firstheat-protocol.md) challenges the hypothesis that total shares alone determine the unconditional first-port reading. Use 50,000 launches per order. Count first A as one and any other result as zero. Measure and retain late, tied and invalid results and verify waveform energy, absence of unintended feedback, dark rates, resets, timing, detector dead time and total adverse bias below .015. Reject equal means for an absolute difference above .10. The two-sided sampling bound is $2e^{-50000(.085)^2}$ plus calibration risk. The .26286 thermal difference has missed rejection probability below $e^{-1090}$ under those assumptions. [Simulated frequencies](firstheat-trials.csv) were .67760 and .41536. The two controls for first versus final counts are observationally distinct. An order effect alone is entirely compatible with ordinary detection.

This mechanism cannot account for exclusive routing of one fixed wave payment. What if the two branches share just one physical ready state?
