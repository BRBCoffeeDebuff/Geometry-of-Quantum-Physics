# 34B · How much can one average tell us?

Suppose we can vary the shape of a wave while keeping its overall size fixed. Pick shapes at random, in a way that gives every open set of directions some chance. Measure each wave's energy.

If the average reaches the full allowed energy **exactly**, all the [coherent comparisons](clock.md) follow under the clock and distance assumptions. The reason is that a shortfall can never be balanced by an excess. Smoothing moves a check on a large pulse inward to smaller pulses, including shapes we did not directly test. The [proof](ensemble-proof.md) also handles slow frequencies and unbounded spectra.

The word **exactly** matters. One mode may malfunction only when more than half the input is concentrated there. The same source would pass every test outside that region. At full strength in that mode it loses half its mean energy.

![A loss of one half on the first mode hides in an exponentially small part of the input sphere](ensemble.png)

## Try 32 modes

Split a unit input randomly in a complex 32-dimensional mode space using the uniform surface distribution. Let the first amplitude stop growing at $1/\sqrt2$ and leave everything else alone. The energy cap is respected. So is the full bound on the distance between preparations.

The average loss is about $7.28\times10^{-12}$. A million independent settings miss the faulty region entirely with probability .999534. Even reaching it once with 99% probability takes about 9.89 billion settings. [Simulated inputs](ensemble-mc.csv) and [exact probabilities](ensemble-data.csv) show the difference between sampling error and an ordinary source failure.

## Target the declared alternative

Prepare the first mode alone at unit amplitude and compare a standard coherent source with this specified clipping rule. A calibrated vacuum readout has probability $e^{-1}=.367879$ for the ordinary source and $e^{-1/2}=.606531$ for the clipped one. Both are conventional quantum preparations. A classical energy meter could also detect the missing half.

Use 177 independent launches with the first mode chosen in advance. Score one for a confirmed vacuum and zero otherwise, retaining unready and missing launches in the denominator. Independently check mode purity, energy normalization, dark response, efficiency, recovery and gate timing. Require absolute net bias below .005 per predicted mean. Reject the ordinary reference above .48720505 and reject the specified clipping model otherwise. The [one-sided Hoeffding bounds](ensemble-test.csv) are below .01 under each model. A result outside calibration settles neither. This comparison cannot certify all other modes.

The proof reduces an exact family of energy constraints to one exact ensemble average. It still needs the state-distance bound on all changes of input. Its experimental cost can be worse than direct tests of a few physically relevant shapes. Next isolate what finitely many such shapes can actually force.

[Proof and checks](ensemble-proof.md) · [Prior work](ensemble-protocol.md) · [Research record](README.md)
