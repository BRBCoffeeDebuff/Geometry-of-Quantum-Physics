# 79O · Two pulses at the same meter

[Index](README.md) · [Prior work and test design](replaybeam-protocol.md) · [Program](replaybeam.py) · [Data](replaybeam-data.csv) · [Probe](replaybeam-probe.csv) · [Menus](replaybeam-menu.csv) · [Curve](replaybeam-curve.csv) · [Samples](replaybeam-trials.csv) · [Replay](README.md#replay)

**Feed a meter a pulse that gives its plus input at least as much as the ordinary pulse does.** If it has a fixed rule that becomes more favorable as this share rises, the new plus rate cannot fall. This simple test needs no angular polynomials.

For example, an aligned source that sometimes tilts may actually send 90% of its action to the plus input on average. Suppose it gives the plus answer every time. Replay the distribution of actual shares. A meter that still acts the same way must still give plus every time. Demanding that the replay instead give 90% plus adds a physical assumption. A good angular scan by itself never promised that.

![Two proposed responses to a directly fed input and the probability of rejecting the fixed scalar model for a series of specified count laws](replaybeam.png)

## Precisely what changes

Use the north setting of [79M](thirdgap.md). A classical input has actual plus fraction $q_X=(1+U)/2$ with $A=EU$. Let $X,Y$ now denote **zero or one** for a plus record on the ordinary and directly fed launches. Let $q_Y$ be the calibrated replay fraction. Match total action, pulse shape, mode, spectrum, timing, phase and all other meter inputs. Verify the input statistics before the decision stage. Use programmable pulses or an independently calibrated sampling port. This is a test on a classical apparatus. It assumes neither access to hidden photon variables nor a harmless measurement of a photon before detection.

The null is one nondecreasing probability $f:[0,1]\to[0,1]$ for both inputs, with no cue identifying their origin. If $q_Y\ge q_X$ on each pair, $EX\le EY$. Equal distributions suffice for equality even without monotonicity. In the presence of uncertainty the sharp upper bound for the ideal difference over monotone curves is
$$
 \sup_f (E f(q_X)-E f(q_Y))
 =\max\{0,\sup_t [\Pr(q_X\ge t)-\Pr(q_Y\ge t)]\}.
$$
Integrate the indicators of $f(q)>v$ over $v\in[0,1]$. Each set is an upper interval. Open cuts are limits of closed ones and each closed cut is attainable by a threshold response. This is the one-sided distribution discrepancy in the [prior work](replaybeam-protocol.md). A certified probability of reversed order on a coupling also bounds this difference. Merely having the same mean fails. Compare a fixed .9 with equal chances of .8 and 1. A threshold at .9 inclusive gives an apparent difference of .5.

If $EX-EY\le\beta$ and $E(q_Y-q_X)\le\epsilon$, then
$$
 (1-EX)+(EY-Eq_Y)+\beta+\epsilon\ \ge\ (1-A)/2.
$$
This follows by summing the terms. The signed second term measures the additional promise that the bare meter reads linearly in probability. At $A=.8$, exact ordinary certainty, a matched replay, and an unchanged rule require a ten percentage point excess over a linear replay. A response can satisfy the angular law perfectly while failing that extra promise. Both examples in [79J](oneknob.md) do so at their own poles.

## A fixed test and its precision

Blind the input identity at the decision stage, randomize order within pairs and allow recovery. Count every launch, with a single plus coded one and all other patterns zero. Also report misses, doubles, intensity traces, timing and setting histories separately. Bound the total directional difference from order errors, mode mismatch, recovery and classification by $\beta=.005$ under the null. This budget must be established independently. Small average deviations in the share do not certify it near a step. If the calibration is statistical, add its failure probability to the stated test size or divide the budget before use.

Take 512 independent pairs with this null bound per pair. At the end reject if
$$
 \prod_i [1+.7(X_i-Y_i-.005)]>100 .
$$
The factors are positive with null expectation at most one. Multiplication and Markov's inequality give size at most .01. Conditional bounds given the earlier records suffice too. The product and its coefficient are fixed in advance.

For the illustrative alternative $EX\ge.995$, $EY\le.91$ including all errors, no assumption of independence **inside** the pair is needed. Set $r_j=(1+.7(j-.005))^{-1/2}$ and write $p=\Pr(X-Y=1),q=\Pr(X-Y=-1)$. Then $p-q\ge.085$, $q\le.005$. The mean inverse square root is largest at $p=.09,q=.005$, since $r_1<r_0$ and $r_1+r_{-1}\ge2r_0$ by convexity. Thus the chance of missing the alternative is at most
$$
 10(.09r_1+.005r_{-1}+.905r_0)^{512}=.004071\ \text{or less}.
$$
The 1,024 launches exclude calibrations and do **not** buy the conclusion of [79N](fifthcheck.md) under the same assumptions. There is only one planned decision here.

## Checks, interpretation and limits

* Two finite calculations of the count law agree within $10^{-10}$ on the registered error boundary and at the alternative's moment bound. One conditions on discordance count, the other propagates the two counts directly. At the latter point the calculated rejection probability is .999905. At the selected null boundary it is .000203. The [samples](replaybeam-trials.csv) are 20,000 simulated batches per case. The plot uses calculated probabilities. A roundoff excursion just above probability one in the first run broke a square root. The program now checks within $10^{-13}$ before clipping.
* A direct optimization over 48 ordered menus agrees with the threshold bound to $10^{-8}$. In a separate 300,000-pair simulation of the [79J edge source](oneknob.md), adding .002 to the replay share capped at one gives **two certain plus rates** with its matched meter. A linear meter gives about .882 and .885. Switching the response only on replay makes a spurious .116 difference. The [probe table](replaybeam-probe.csv) reports paired sampling errors. The unequal-distribution example also rejects easily when only means are checked.
* A linear wave analyzer delivers the actual power fractions. Treating those as probabilities needs an extra readout. In standard ideal one-photon optics an aligned pure photon gives probability one and a separately prepared photon of squared overlap .9 gives .9. These are different preparations. Identical distributions of actual quantum states with the same measurement give identical rates by the trace rule. A discrepant classical replay probes the assumed interface and cannot establish a quantum anomaly.
* Nothing here assigns an individual action unit, derives a meter from phase minimization, or gives a reason to identify the nominal quantum state with a tilted classical pulse. The simpler test buys its precision with additional access. The next comparison should try a passive diversion within the original apparatus.

Run `python3 -B replaybeam.py` from this directory with the [pinned environment](README.md#replay), seed 79015. The program rewrites its five tables and plot. Use a disposable copy for reproduction.
