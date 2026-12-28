# 31Z · Draw the possibilities before interpreting a quiet detector

[Research record](README.md) · [What we checked first](region-protocol.md) · [Derivation and precision](region-proof.md)

Imagine trying to explain a single-photon experiment with ordinary waves. Let the brightness jump around at will. Put the entire pulse first in one time slot, then in three, or spread it across all four. Even allow rare enormous flashes. The same source must face both settings, selected at random.

Measure how often the detector stays quiet when we dim every slot, then how often it stays quiet when we block whole slots at random. Plot the two percentages as one point. A source that alternates between two kinds of pulses places the point somewhere on the line joining their two results. Draw all these lines and we have the shaded region.

![The lowest shutter silence for a classical Poisson mixture, and an example where variable brightness is essential](region.png)

## A gap we could look for

Assume that a classical pulse supplies independent chances to trigger the detector, at a rate proportional to intensity. The probability of silence then falls exponentially with exposure. In four slots at 80% blocking, a uniform-dimmer quiet rate of 84% forces **at least 85.23%** quiet launches with the shutters. No brightness or shape distribution beats that limit. An isolated photon reaching a detector with 80% efficiency before dimming gives **84% in both settings**. The separation is 1.230 percentage points.

| Input used to predict the two rates | Uniform quiet | Shutter quiet | Lowest classical shutter quiet at this uniform rate |
|---|---:|---:|---:|
| Single photon | 84.000% | 84.000% | 85.230% |
| Replace 10% by two together | 82.656% | 83.680% | 84.097% |
| Replace 10% by two apart | 82.656% | 82.656% | 84.097% |
| Flat coherent pulse tuned to 84% | 84.000% | 85.230% | 85.230% |

[The previous test](mask.md) subtracted the two rates. A classical laser passed for a source of pairs by that measure. Here **keeping both numbers** lets us ask a different question. The same launch can never face both settings, so these are unconditional rates on two independently chosen samples.

In a new simulation the single-photon sample landed 1.223 points below a prechosen line supporting the region. The flat coherent sample landed .019 points above it. The 10% together case sits so close to the planned cutoff that our conservative power guarantee fails for that case. It was a sensitivity check only.

## A counterexample worth keeping

Send one ordinary pulse in a single slot on 80% of launches and send nothing otherwise. Let the counter have a fresh sensitivity threshold distributed uniformly from zero to the strength of that pulse. A full pulse fires it almost surely. A pulse dimmed to 20% fires it one time in five. Either arrangement now yields **84% silence**, exactly. The model also works with a weaker fixed pulse on every launch.

This change is testable. At twice the reference exposure the threshold response has already saturated. A calibrated exponential counter still has a chance of silence. [Alternative source mixtures](region-threshold.csv) reproduce every pair in the table with the same threshold law, using different input preparations. Their energies, slot shapes and responses to other settings are open to independent checks.

The shaded region tests a combination of assumptions about source, propagation and readout. A violation can exclude a mixture of coherent states in standard quantum optics with the specified detector. It cannot by itself exclude every classical detector, single out an input number state, explain why a photon exists, or establish physics beyond quantum theory.

## What the geometry adds

The convex region is a useful way to see why mixing can change an answer. In the right panel a mixture of two entirely classical brightness levels falls below the dashed prediction for fixed brightness. Applying that prediction to all sources would claim a false discovery. For one slot the known two-efficiency test is simpler. Multiple independent shutters earn their extra controls when we also want the [same-slot question](mask.md).

[Data and numerical hull](region-data.csv) · [Curve](region-curve.csv) · [Mixtures](region-points.csv) · [False positive](region-failure.csv) · [New counts](region-test.csv) · [Decisions](region-line.csv) · [Precision](region-design.csv) · [Code](region.py)

**Next question.** Does the way a boundary is assembled from smaller independent receivers constrain the response law enough to rule out the threshold counterexample? What could test that independence?
