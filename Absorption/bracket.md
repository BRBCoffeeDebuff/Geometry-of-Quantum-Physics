# 30W · Two ordinary-looking shadows can set a lower limit together

[Research record](README.md) · [Prior results and test plan](bracket-protocol.md) · [Proof](bracket-proof.md)

Split a pulse equally between two screens. Each reads one component of its wave by comparing it with a reference. Choose the direction of the reference at random, using the same angle at both screens after correcting the delay. Put the two readings from the **same pulse** side by side.

Subtract the early reading from the late one and divide by $\sqrt2$. The unused input disappears. Add the readings and divide by $\sqrt2$ instead. The signal disappears. Two ordinary calculations on the records give two different views of the experiment.

## The missing middle

For this example, use an input with a 95% one-photon component and 5% vacuum, and a second input in vacuum. Take the usual action step as one for forecasting. The distribution of one component of a single photon has a dip at zero. Splitting the pulse fills in the dip on each arm. Combining the two readings can expose it again.

![Separate records allow small steps. A paired record excludes them in the proposed high-efficiency example.](bracket.png)

In the oscillator model, each arm by itself admits every positive step up to one. The exact joint law permits only **.90 to 1**. This uses an existing result on which action scales are compatible with a measured wave distribution. It is not a new derivation of the photon energy.

## What could a finite experiment report?

Use one score sensitive to the dip in the recovered signal and another sensitive to how concentrated the spare input is around zero. The [two bounded scores](bracket-proof.md) need no assumption that the unknown state being tested is a single photon or a vacuum. If both tests pass, every oscillator model compatible with the stated measurement assumptions must have a step **above .70 and below 1.25**, in independently calibrated action units, up to the stated statistical risk. The interval is an outer limit. Some steps inside it might still fail other tests.

In one [simulation](bracket-controls.csv) of 65,536 pairs the dip score was −.0963. Shuffling the list of late readings preserved both separate histograms exactly and sent the score to +.493. An amplitude error of 12% was enough to lose the negative sign as well. Reference angles, matching of modes, gain and retaining the correct pairs all matter.

**The important limitation.** The lower test can rule out an ordinary classical field with pre-existing quadratures and a genuine angle-independent projection measurement. It cannot exclude every classical account of a detector. The upper test imports the quantum oscillator and its readout law. Both scores are measurements of field statistics. Neither tells us that a particular lamp received a whole energy payment. A second practical issue is whether a finite menu of reference angles can replace the ideal continuous choice.
