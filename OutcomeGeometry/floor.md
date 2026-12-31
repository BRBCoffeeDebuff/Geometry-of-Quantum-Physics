# 35G · Can a quiet detector check an entire interference pattern?

[Comparison and sources](floor-protocol.md) · [Derivation](floor-proof.md) · [Integer certificate](floor_certificate.py)

The [weak tap](weak.md) produced the right path interference when the incident number was well concentrated. It failed when the source sometimes sent twice as much light and sometimes nothing. Do we really have to reconstruct all the fluctuations?

**In this model, one extra yes-or-no measurement helps.** Independently establish that the source sends 64 photons on average. In calibration runs give every incident photon a .58536% chance to enter an empty port. Count how often no photons enter it. Call this fraction the dark probability. No phase reading is needed in these runs.

Now predict the [six-pair interference score](silence.md) on fresh inputs with the same source law, a vacuum path setting and three phase settings that divert a quarter photon on average. Here the controlled rotation uses the different fraction 1/256. The distinction between the two couplings is essential.

| Input distribution | Dark probability in calibration | Plus probability in the path test |
|---|---:|---:|
| Exactly 64 | 68.679% | 75.767% |
| Poisson of mean 64 | 68.754% | 75.751% |
| Half zero, half 128 | 73.584% | 74.718% |
| Same dark probability as exact 64, wrong mean | 68.679% | 74.665% |

The interference limit for a description by correctable phases and certain path reports is 75%. A low enough dark probability rules out that whole description, conditional on the passive optical model. It does not require knowing which number of photons arrived in each run.

![Each dot mixes two incident numbers at mean 64. The green line supports all possible source laws. A common brightness fluctuation retains an excess dark probability as the incident number grows.](floor.png)

## Two limits, kept separate

* A simple inequality gives a sufficient dark threshold of **70.9744%**. It also bounds the error in the full complex interference pattern. Its key coefficient is sharp for a pair.
* A subsequent optimization specific to the six-pair score gives the **exact threshold** $q_*\simeq .72179375417845$. Any smaller dark probability at mean 64 forces a score above .75. A mixture of 0, 108 and 109 photons reaches equality. The [integer check](floor-proof.md) covers every possible number, including those beyond the numerical search.

The second result was found after fixing the measurement design. We keep the earlier, more conservative design. A dark fraction above either threshold does not by itself predict a low score.

## How to use the test

Randomly interleave fresh calibration and path trials, with identical incident statistics. Independently verify frequency and mode occupation, total mean, blank ports, through probability, controlled path phases, detector efficiency and dark events. Count blocking, missing, multiple and unready responses. A nonresponse caused by loss is a false dark result. The reported numbers refer to a calibrated effective detection probability for each incident photon with an independent false-event correction. A threshold counter suffices **only** because the quantity is vacuum probability in a specified optical transformation.

For the preselected dark comparison use [20,970 independent calibration trials](floor-test.csv). Allow at most .001 absolute total bias in the dark probability, with the mean and the controlled transformation fixed as specified. If the highest compatible dark fraction is below .69826504, reject the high-dark hypothesis $q\ge.70974398594$ at directional risk .01. The chance of missing the exact-number example is at most .01 under the same assumptions and bias budget, treating any additional unresolved range as part of the budget for power. Use the table's unrounded boundary. If the mean or transfer calibration is uncertain, propagate it before claiming any interference margin. An actual violation of the predicted interference comparison would challenge the joint apparatus assumptions. This is not an independent experimental proof of the model.

## The central limitation

Leave out the independent mean calibration and a source of mean 75.884 can match the quiet fraction of a 64-photon source exactly and fall below 75%. Allow different modes to see different controlled rotations and the inference fails even with the correct mean. The test never certifies a readable phase in the tapped light. A coherent and a phase-randomized source have the same number probabilities but [very different messages](weak.md).

This calculation replaces a detailed source distribution with a calibrated mean, a common interaction and one quiet fraction. It assumes the photon-number model. The next question is whether two quiet fractions can do the same job without a mean calibration.
