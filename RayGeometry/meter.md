# 34Z · How much does the meter really tell us?

[Prior work and frozen comparison](meter-protocol.md) · [Derivation](meter-proof.md) · [Research record](README.md)

Two path meters each remove half the uncertainty about which path was used in a balanced test. One sometimes gives a certain answer and otherwise says nothing. The other gives an answer every time, with a 14.64% chance of being wrong. **Can we tell the difference without looking inside the instrument?**

Change the proportions of the input paths. Use the recorded message to forecast the final path bit, then score the squared error against the correct answer. Divide the average error by the error of simply predicting the initial proportion. A smaller ratio means a more useful report.

| Which meter? | Input 10/90 | Input 50/50 | Input 90/10 |
|---|---:|---:|---:|
| Reveals the right answer on half the trials | 50% | 50% | 50% |
| Noisy answer every time | 73.53% | 50% | 73.53% |

With the noisy meter the less common path is difficult to recognize. The meter still helps, yet it removes a smaller fraction of the uncertainty. Even the two unequal preparations together miss this distinction if we only compare them with one another. Include the center. The average of the two outside values minus the middle value is **zero for the first meter and 23.53 percentage points for the second**.

![Two meters agree at a balanced input but differ with unequal path weights. A separate meter that names two paths passes every pair check and fails when a path is checked against all the others.](meter.png)

## What makes this useful

For any fixed binary meter with correct conditional forecasts, the difference is nonnegative. It vanishes exactly when every report either tells us the path with certainty or gives no evidence about it. The [proof](meter-proof.md) writes the difference as an average of positive terms, one for each partially informative report. Unequal error rates on the two inputs cannot cancel it.

For more paths, test each against an equal mixture of **all** the others. A meter that always lists two candidates including the true path can appear perfect in the following sense. If we try only two inputs at a time, the list either distinguishes them or contains both and tells us nothing. When a third path can occur, the list rules out one possibility while leaving two. Testing one path against the rest catches that partial knowledge.

The [previous experiment](jumps.md) found that random signs can hide partial changes in a wave. Now we require that the claimed shares really are the conditional chances an observer would assign after the meter speaks. If combining equivalent paths is to preserve even the variances and covariances of those forecasts for all preparations, the three ratios must agree. **The meter must either reveal the entire label or give no evidence.** This time phases may change freely. The hidden two-draw model passes the variance test as a random process but cannot be the forecasts of such a meter. The two uses of a share are physically different.

## Try the test

Privately choose a definite path on each trial with independently randomized chance .1, .5 or .9 in the appropriate block. Interleave the blocks. Hide the current path and block from the meter. Preserve the complete report and independently check the final path. Use separate known-path trials to calibrate the full report probabilities, including time tags, false responses and no response. Freeze the forecasts before validation. Prediction is allowed to use the block probability and the report. Use the true input bit for scoring. Verify repeatability separately to justify interpreting the result as a later path forecast. Repeat on coherent inputs with phase scans to test the additional quantum preparation assumption. Classical labeled trials alone cannot establish it.

For the single three-setting contrast take [15,446 independent trials at each setting](meter-test.csv). Require the entire range allowed by unresolved data to lie above .117647 to reject the reveal-or-silent prediction, or below it to reject the specified noisy model. Use the unrounded table value. This allows .01 total normalized bias and .01 one-sided risk for each law. Bound errors of calibrated forecasts, labeling, prior drift and leakage independently. Save late, missing, conflicting and failed records on every launch. No additional variants enter the decision. The sample size is a sufficient design from a worst-case bound.

**A missing field can reverse the interpretation.** Record the path with a random flip and store a separate flag telling whether the bit was flipped. Together they give certainty. Delete the flag and the same apparatus looks noisy. Discard the path bit too and it looks completely silent. The test classifies the information in a specified record.

The calculation uses ordinary conditioning. A diagonal quantum measurement gives exactly these same numbers. The new restriction comes from demanding identical behavior when equivalent labels are joined, which a physical meter need not satisfy. One actual report, calibrated path statistics, a repeatable final test and the connection between amplitudes and initial chances all remain assumptions. Nothing here generates a permanent record. We can now ask whether a light pulse carrying the record can leave the wave recoverable on the silent trials.
