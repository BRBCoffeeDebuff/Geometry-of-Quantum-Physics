# 67I · What the meter has to cover

[Index](README.md) · [Prior work and test design](refillcap-protocol.md) · [Program](refillcap.py) · [Data](refillcap-data.csv) · [Minima](refillcap-minimum.csv) · [Failure replay](refillcap-control.csv) · [Paths](refillcap-paths.csv) · [Predictions](refillcap-scores.csv) · [Counts](refillcap-counts.csv) · [Bills](refillcap-bills.csv) · [Trials](refillcap-trials.csv) · [Replay](README.md#replay)

A bright pulse can spend one unit now and leave the receiver full for later. The [first long-sequence test](equalfeed.md) missed that second use. With half-unit stores the proposed bright meter must reach **at least 2.7273 units** for this particular inequality. Rounding up to three fixes the counterexample. It does not guarantee the meter responds as required.

![Three payments draw on stored energy at both ends. A bright range of three covers a half-unit store but fails for a one-unit store.](refillcap.png)

## Replaying the failure

At a lamp that marks three times, the incoming sequence .5, 1.5, .5 pays all three with a half unit in the store initially. Give the second lamp identical waves. On a mixer check, the bright energies are 1, 3, 1. In the complete sixteen-gate [failure record](equalfeed-failure.csv), the required common bill is 7.5. A bright cap at two gives a weighted charge of only 6.6. A cap at three gives 8.25. The [replayed score](refillcap-control.csv) changes from +.05625 to −.046875. The old false rejection disappears.

## Exact meter range for all records

Call the true mixer energies $B,D$, the caps $b,d$ and the credited amount $F=.55\min(B,b)+5.5\min(D,d)$. Choose the [67H common bill](equalfeed.md), which permits any nonnegative amount of common illumination at any time. With initially full stores of capacity $K$, arbitrary histories and a maximum of one credited payment per gate, the inequality
$$
 P\le\sum_t F_t
$$
holds for every funded direct history and every length **if and only if**
$$
 .55 b\ \ge 1+K,\qquad 5.5d\ \ge 1+K .
$$
This is a condition on the energy score, before noise. It allows arbitrary input powers and compares all lengths. A two-gate comparison can require less.

**Sufficiency.** Without clipping, the weighted charge dominates the largest incoming arm energy $u$ by the [mixer inequality](bothlight.md). With either output saturated, the weighted charge is at least $1+K$ under the two displayed conditions. Thus $F\ge\min(u,1+K)$. Giving the latter amount to both lamps covers the original record. If an input is reduced, the new value still pays a full unit and leaves a full store even starting empty. Otherwise the original input is matched or increased. Induct over the gates. This is exactly the step that failed with a cap of one on usable income.

**Necessity.** Write $\alpha=.55,\beta=5.5$ and $r=\max(1,\lceil K\rceil)$. Make $2r+1$ marks consecutively at A. In the first $r$ gates give A zero on the first $r-1$ then $r-K$ on the last. The store is now empty. Supply $1+K$ on the next gate. Pay one and refill. Repeat the initial drain sequence. A receives $2r+1-K$, precisely the minimum common bill, since its initial $K$ is all the other funding it has.

On either drain sequence with A amplitude $a$, give B amplitude $(\beta-\alpha)a/(\beta+\alpha)$. The unclipped weighted charge is exactly $|a|^2$ by substitution in the balanced mixer. Clipping can only lower it. On the refill gate use equal amplitudes in phase to put all the light in the bright output, or opposite amplitudes to put it all in the dark output. Either failed cap condition then makes that gate cost strictly less than $1+K$. This proves the claim without assuming a unique optimal waveform.

| Capacity | Minimum bright range | Minimum dark range |
|---:|---:|---:|
| 0 | 1.81818… | .181818… |
| ½ | 2.72727… | .272727… |
| 1 | 3.63636… | .363636… |

The new $(3,1)$ meter still fails when the capacity doubles to one. The [boundary sweep](refillcap-data.csv) includes the two previously held-out capacities. At fixed larger-arm energy $u$, the minimum clipped cost is $\min(u,\alpha b,\beta d)$. The lower bound follows by considering saturation. The three amplitude choices in the proof attain the respective upper bounds. A [numerical check](refillcap-minimum.csv) scans the companion amplitude and refines interior minima. Only in-phase and opposite signs are needed because at fixed powers the clipped sum is concave in the real overlap. Agreement is within $10^{-7}$. A [separate check](refillcap-paths.csv) propagates 4,000 random 50-gate histories per capacity, including strong brightness changes and arbitrary phases.

## What an instrument must do

Use a monitor reading capped at three for bright and one for dark. The alternative needs conditional mean readings at least $.95\min(3,B)$ and $.95\min(1,D)$ respectively for every admitted waveform and past. Divide the weighted reading by .95. Use [the same fresh gate choice](equalfeed.md) and closure of the energy budget. If a source knows when it will be checked, it can send no energy on probe gates and a full unit to the named lamp otherwise. Earlier direct histories remain available. Isolation of the switch is necessary.

**A known detector efficiency is insufficient.** A coherent-state monitor whose detected count is Poisson with mean $.95B$ before saturation gives only 2.262 on average after clipping at three when $B=3$. The assumed lower bound is 2.85. For the dark lamp at $D=1$ the corresponding numbers are .613 and .95. These are direct [Poisson calculations](refillcap-control.csv). Coherent states have fluctuating energy. This example shows why a weak-field efficiency or a response to a number state cannot be used as the uniform classical calibration. It is not a universal detector law. Without a defensible response bound, withhold the physical inference.

## Retest

The ordinary comparison uses number probabilities .005, .99 and .005, .90 direct efficiency, .988 contrast, independent per-photon phase noise, .95 mixer efficiency and .0001 independent false probability per channel. The [full gate laws](refillcap-scores.csv) follow by enumerating routes. If $G$ is the photon-number generating function, the mean reported bright count is $.95(1+V)/2+.0001$ because the number is at most two and a false event adds at most one. The mean dark flag is $1-.9999G(1-.95(1-V)/2)$. Counting direct repeats yields mean bill .65477 per gate. The weighted meter charge is .58033. The predicted score is **.07443**, and falls to **−.01959** at .95 contrast.

In a fresh [simulation](refillcap-trials.csv) with seed 67009, 1,500,000 independent blocks gave .07293 with standard error .00113. [Counts](refillcap-counts.csv) retain all earlier direct flags including doubles and the mixer histogram by gate. Codes are twice the bright number plus the dark flag. Stop index 0 denotes [all-direct bills](refillcap-bills.csv). The independent simulation draws the concealed stop in advance. The simulated source does not receive the draw. The laboratory version must enforce the fresh choice condition.

With width $2(1+7.15/.95)$, bias at most .009 and cutoff above .035, Hoeffding gives false rejection below .00094 and a miss bound below .000071 under their respective premises. This is a new comparison. It does not reinstate the failed 67H statistical claim. Capacity, price per mark, unobserved power, leaked choices and the lower response bound are separate calibration questions.

**Decision.** The meter range is now explained by simultaneous use and storage. It adds an apparatus condition that ordinary photon counting does not automatically meet. Next ask whether the energy consumed by actual bright-port marks can replace an assumed lower detection response.
