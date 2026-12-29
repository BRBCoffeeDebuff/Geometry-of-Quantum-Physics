# 34X · What happens if we interrupt the choice?

[Plan and prior work](diffusion-protocol.md) · [Proof](diffusion-proof.md) · [Research record](README.md)

Imagine a light wave divided between two paths. Allow the fractions to wander. At every step the two directions of change are equally likely. An empty path stays empty. Eventually all the light is on one side. A path that starts with 70% wins 70% of the time. This last argument is the old fair gambling model of measurement. It needs genuine chance and the initial stakes.

There is a geometric reason to try a particular speed of wandering. Suppose three labels can equally well be treated as two, by ignoring the difference between any chosen pair. Require exactly the same random evolution of the totals, including its clock. For continuous diffusion this fixes how fast the fractions fluctuate up to one constant. The [known geometry](diffusion-protocol.md) is a sphere in the square roots of the fractions. The fluctuations slow down near an empty path, yet they can reach the edge in finite time.

**Try stopping halfway and recombining the paths.** We have to specify what can be put back together. Try taking the current fractions as the actual intensities of a wave whose phases stay aligned. Make two different mixtures.

* **A.** On half the trials send a 5/95 wave. On the rest send a 95/5 wave.
* **B.** Send a balanced wave on 43.589% of trials. Divide the remaining trials equally between one path alone and the other alone.

Both preparations send 50% down each arm on average. Both give 71.79% at the bright output of a balanced recombiner. In fact **every ordinary linear optical test of mean intensity and every measurement of a single path qubit gives the same average for the two recipes** as long as there is no other information about the source.

![Weak paths lose contrast sooner. Under the proposed diffusion the two input mixtures separate during an interrupted measurement.](diffusion.png)

At a quarter of a diffusion time, the model predicts **60.48% for A and 68.81% for B**. A weak component has usually gone extinct already. In B the coherent part started balanced and usually survives. A fixed linear dephasing channel predicts no difference. Even allowing the phase to wander in any manner cannot give a continuous, preparation-independent evolution of the density matrix for this law of the fractions. The [proof](diffusion-proof.md) uses increasingly weak paths. The specific 8.33 point difference uses fixed phases.

## An experiment and its limits

Use one calibrated equal-frequency two-path input per trial. Randomize the recipe, conceal it from the apparatus and discard its label only for prediction. Switch off the proposed selection process at a preset duration and measure the plus port. For an engineered lossless wave simulator record its output energy divided by the launched energy, bounded between zero and one. For a path qubit with a trusted single excitation record a binary plus result. These are separate experiments. A bright classical pulse and a nonlinear detector can distinguish the recipes by higher moments. That comparison would have a different null prediction.

Determine the diffusion rate separately, for example from the variance growth of observed shares in an analogue, or from the initial slope of balanced visibility under this fixed-phase hypothesis. Propagate clock and switch uncertainties. Compare identical **full** input states including frequency, time, other excitations and leakage of source settings. Calibrate the combiner and intensity response, drift, loss and recovery between launches independently. Include every launch. Keep missing or ambiguous values as intervals from zero to one. With the [specified error budget](diffusion-test.csv), use 3,087 independent trials per recipe. Reject equal means if the lower possible difference B minus A exceeds .04163, and reject the specified contrast if the upper possible difference is below the unrounded midpoint. This assumes total systematic bias at most .003 on the difference, including preparation, timing and switching. The nominal one-sided risk is .01 per law. Use the exact threshold in the table. Other settings are checks.

No such selectable fundamental process has been demonstrated. An analogue would test its programming. A private local preparation label leaking to the device or ordinary nonlinear wave response could explain a difference. If remote choices could steer between these mixtures with the same local state, such a difference in unconditional results would contradict no signalling. Look first for readout failure and missing trials. This argument does not apply to an unobserved apparatus variable that never becomes a recombinable wave.

## What did geometry buy?

We replaced a free diffusion law by demanding identical grouping dynamics at every resolution. This is a very strong operational condition. Splitting a detector physically can change its response. The rate, the conversion from amplitude to initial share, the random motion and a permanent record still need physical explanations. The conventional density matrix predicts equality in one line. The geometric calculation helps eliminate a plausible mechanism. Next allow abrupt changes of the fractions.
