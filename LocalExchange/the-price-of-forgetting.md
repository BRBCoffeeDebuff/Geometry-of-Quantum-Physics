# The price of forgetting

[One pulse](../ONE_PULSE.md) · [Previous guide](the-light-that-sets-the-phase.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

**Suppose the detector cannot keep an entire light pulse. How much accuracy does it lose?** We can answer this quite precisely for one way of keeping a qubit between two portions of light. The harder part is deciding what to ask that qubit at the end.

The source encodes one of three phase settings with equal probabilities. On every launch the receiver rules one setting out. An error means it rules out the true one, or fails to answer. Each half contains part of both the signal and its comparison light. Together they carry half a signal photon and 64 reference photons on average.

| What crosses from the first half to the second | Errors per million launches |
|---|---:|
| Ordinary information only, even with unlimited reference power | At least 2,237 |
| Ordinary information and one qubit, first design | 376.69 |
| Same information and same qubit, improved last measurement | 276.86 |
| Three coherent levels and ordinary information, ideal joint performance | 274.08 |

The last step from two coherent levels to three makes an exact mathematical difference. In this example it is smaller than the proposed calibration tolerance of 20 per million. All numbers are theoretical or simulated. [How the first operation works](twokept.md) · [Why exact equality can be impossible](lastphoton.md)

## A picture that tells us how to read the qubit

Draw one arrow for each possible input state, allowing complex coordinates. Scale each by the square root of its probability. Imagine these arrows as columns of a matrix that stretches a ball into an ellipsoid. Give yourself an adjustable budget of one, spread it among the arrows and multiply each arrow by the square root of its allocation.

Compare the longest axis radius with the other radii added together. If any allocation lets the others catch up, the receiver can avoid mistakes entirely. Otherwise the smallest possible shortfall, squared, is the error probability. The winning allocation tells us how the mistakes are divided among inputs. This [spectral rule](weightspectrum.md) applies to any finite pure-state list with compulsory exclusion. It fails for general mixed inputs.

![A curve for the axis-length rule and a curve for actual detector performance. The weights that minimize the shortfall also reproduce the relative numbers of errors.](weightspectrum.png)

For the detector above, symmetry leaves a single slider. In one branch, after accounting for the early result, the first phase has a 37.6% chance of being the true one. It accounts for just 23.5% of the optimized detector's mistakes. Using the first number in place of the second can give a poor final measurement.

## What this changes

The [full pulse calculation](fullpulse.md) checks both an attainable detector and a lower bound with the early device held fixed. With more light in the reference, a qubit suffices to meet the proposed 99% power goal for distinguishing this receiver from separate readings. With 90% of the light arriving before storage and the original reference strength, the same method misses the precision target. The exact point at which we discard information matters.

The geometry here is in the space of possible preparations. In our [time-domain approach](what-one-delay-fixes.md), minimizing over extensions of a boundary wave gives a continuous action. Here minimizing an axis imbalance gives an exclusion probability **assuming** quantum measurements. These are two different extremum problems. There is no evidence that light finds a shorter spacetime route, or that a boundary principle alone creates a discrete detector record. The next question is how closely the qubit and the joint detector track one another as the reference grows.
