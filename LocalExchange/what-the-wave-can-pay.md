# Can the wave itself pay for each count?

[One pulse from source to detector](../ONE_PULSE.md) · [Plan](../RESEARCH_PLAN.md) · [Previous guide](what-one-delay-fixes.md) · [Proofs and replay](README.md#research-record)

Send a pulse of light into an interferometer. At the far end are two receivers. Each can leave a mark and retain energy. Who supplied that energy?

It seems natural to say that each receiver keeps some of the wave that reached it. There is a surprisingly direct way to test that picture. It allows the source to vary from shot to shot and either receiver to waste as much energy as it likes. The key is to give one path a choice between **one traversal and two traversals of the same delay**.

## A four-thirds puzzle

Choose the setting at random on each launch. The two arms are mixed again before we read them. The unused input is empty. Compare these readings over all launches in their respective settings.

| Setting | What to write down |
|---|---|
| Short, one traversal | The larger of the two retained energies |
| Long, two traversals | The energy retained at the minus exit |

Suppose the two averages both equal one energy unit. Can a continuous wave carrying one unit on average supply the receivers?

**It takes at least four thirds of a unit on average.** A single phase choice explains the number. Picture an arrow for each arm of the wave. If the extra path turns one arrow by 60 degrees, three quarters of the incident energy reaches the brighter exit. Take the extra path twice. The angle is now 120 degrees and three quarters reaches the minus exit. Sending four thirds supplies one full unit at the desired exit in either setting.

![The smallest supply occurs at a 60 degree phase. Whether the test can rule out a wave depends on how much energy the detector captures](minpower.png)

Could changing the pulse shape from one trial to the next save energy? The [general proof](minpower.md) covers random waves with many colors, dispersion and loss. Multiply the first average by eight and the second by four. Their sum cannot exceed nine times the average energy supplied. The setting choice has to be independent of the incoming field. If the two readings are both one, the calculation is $(8+4)/9=4/3$.

### What does ordinary quantum mechanics say?

Send one excitation of unit energy into the interferometer, with a 90 degree turn for one traversal. At the short setting either port can receive the whole excitation, each with probability one half. At the long setting the 180 degree turn sends the excitation to the minus port. With ideal absorption each of our two entries is one. The total deposited on any launch is one.

There is no missing energy in this prediction. The continuous-wave explanation assumed that each receiver can spend only the fraction of energy that continuous interference assigns to its port **on that very trial**. That assumption has observable consequences.

If the receiver captures only a fraction of the excitations, the test gets harder. In this ideal example capture must exceed 75% to force a discrepancy. We also worked through a finite range of colors with occasional empty and double launches.

| Capture probability | Supplied mean | Minimum mean supply required by the two averages | Result |
|---|---:|---:|---|
| 85% | 1.111 | 1.24602 | Continuous local supply falls short |
| 70% | 1.111 | 1.02763 | This comparison leaves room |

Those are calculated predictions. The [independent arithmetic check](checks/energy_bound.py) uses fractions to verify the bounds. The [experimental design](minpower-protocol.md) requires an independently measured upper bound on the average incident energy. A receiver that releases its own stored energy can escape the comparison. A digital counter giving one electrical pulse per trigger does not tell us how much optical energy it retained.

## Can we explain the count statistics?

The same apparatus raises a second question. Suppose replacing a single meter by two independent meters after a delay preserves the entire distribution of their summed counts. Can the geometry then tell us why a mark has a fixed size?

Go back to [the earlier result about wave action](what-one-delay-fixes.md). A delay preferentially sorts colors. Repeating it forces an additive, stable, observer-independent wave total to take a particular form. For each band divide the energy by its angular frequency, then add. The result is action, up to a scale.

There is a way to use the very same argument on **probabilities**. Give a zero-count launch weight one, a one-count launch weight one half, a two-count launch weight one quarter, and so on. Adding the counts multiplies the weights. With independent arms their averages multiply too. Taking a negative logarithm makes the averages additive, so the action argument applies. Do this for all choices of the multiplier between zero and one and the whole count distribution is specified up to the rates of different group sizes.

![Independent extra reports can hide in a perfectly conserved count histogram](clusters.png)

The [count theorem](clusters.md) gives independent Poisson groups. Each group can produce one, two or many reports. A meter giving a second report in 30% of groups still passes every split. Measuring the fraction of zeros and the fraction of exactly one checks for extra reports in this model. That check tells us nothing about the gain of an electrical avalanche.

To connect marks with energy, give the two readings different rules under a change of observer. The mark count stays fixed while a free pulse’s energy changes. Double all its frequencies by a change of observer and its energy doubles too. Under explicit stability and response hypotheses, [the resulting record](colorcost.md) has a simple statistical recipe. In the case of one report per group, draw a frequency for each report according to the wave action in each band. Multiply by an amount of action drawn from a common distribution. Add up the energies and allow for a separate contribution on silent launches. More general grouped counts can be handled too.

**The amount of action can still vary.** Unit action every time and a fair choice of one quarter or seven quarters give the same mean energy. Even identical separate count and energy histograms can [miss half the associations](pairedmark.md). This is why a simultaneous reading matters.

## One shape that tests the amount

If the action is fixed, increasing it by a factor of two doubles every energy in the predicted one-mark pattern. Draw energy on a logarithmic scale and the change simply slides the pattern sideways. Give a reading a high score if it lands near a peak of the expected pattern.

![The best alignment occurs at the prescribed amount of action. Shifting one band onto another creates a second-best match](logmatch.png)

The loss in mean score is proportional to the squared distance between the pattern and its shifted copy. This uses precisely the distance idea we wanted to investigate. Here the shift represents a change of energy scale. The [earlier counterexample about arrival times](what-sliding-loses.md) explains why we cannot assume that every shortest match predicts what a receiver can distinguish.

There are two traps. A [mixture of three payments](twoprices.md) can exactly reproduce a poorly chosen pair of bounded averages. A constant background can also make the pattern score look too good. The [combined test](oneprize.md) rewards alignment on single counts and subtracts a penalty for deposits on quiet launches. At the highest possible mean score, the count and energy distributions have the familiar fixed-payment form under the model's assumptions. No law requiring this highest score has been established.

## What got simpler, and what remains?

* **Geometry.** One delay gives both a calculation of wave action and a constraint on an entire family of response laws. The [harmonic surface](../ActionScale/boundary.md) gives a second way to see that same action from boundary data. Neither calculation sends light through a hidden spacetime shortcut.
* **Probability.** The group and energy representations require a joint probability law, independent response under splitting, regularity and calibrated symmetry. The single-score test also assumes a known energy response and a candidate action scale. It certifies a relationship if attained. It does not derive the value of Planck's constant or explain an individual outcome.
* **Physical discrimination.** The two-setting supply bound needs far fewer assumptions about count statistics. It tests the idea that a continuous wave supplies each port locally. The [simpler threshold comparison](doublepass.md) illustrates why ordinary stochastic counters can escape a faithful reading of wave intensities. A conventional quantum calculation already predicts the examples. There is no demonstrated disagreement with quantum mechanics.

**Next question.** A real meter can borrow from a local store and recharge after a quiet trial. A decisive accounting should follow the store over a full series of randomized launches. It must include what is left, what is returned and any power supplied from outside.
