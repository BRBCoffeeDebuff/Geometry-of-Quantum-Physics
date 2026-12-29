# 34R · Two sources look the same until energy comes back

[Research record](README.md) · [Question and prior work](exchange-protocol.md) · [Detailed argument](exchange-proof.md)

Two sources make the same family of light states. They have the same minimum energy under every steady force, the same overlaps, and the same response when only one excitation is available to move. They even obey the [combined energy restriction](budget.md) that earlier let us infer the geometry of their states.

**Does this fix the amount stored in an empty receiver? For a matched set of equal couplings, yes. In general, no.**

## A test with two excitations

Start with one excitation in each of two source modes. Couple each mode to its own empty memory oscillator at the same frequency. Leave both links on together. The second link is three times as strong. Stop when the first link by itself would just have transferred a single excitation. On its own, the second link would have sent its excitation over, taken it back and sent it over again.

| Memory reading | Ordinary source | Source with one extra state |
|---|---:|---:|
| Zero | 0% | 76.56% |
| One | 0% | 22.81% |
| Two | 100% | 0.62% |
| Mean stored | 2 units | 0.241 units |

Each trial still has a total of two units. On average the extended source keeps 1.759 units. The experiment reads stored energy in both memories. It cannot infer from an empty memory that the source was empty.

![As the faster link completes three exchanges, the ordinary source reaches full transfer and the extended source nearly misses it. The bar chart shows the predicted readings.](exchange.png)

## Why does a return matter?

The extra state also holds two units. It can give up one through either of two links. Those links have opposite signs. During a steady preparation their effects cancel. During transfer, an excitation can return from either memory. Equal links maintain the cancellation for a source initially in the prepared family. Unequal links can feed the extra state. That changes later motion, even if little is left in that state at the end.

There is also a positive result here. With equal links, **every** source satisfying the stated conditions transfers the entire prepared state in a quarter cycle into the specified empty oscillators. This holds for any number of excitations. The [proof](exchange-proof.md) uses the energy bound to control the return as well as the departure. The ordinary calculation needs just one rotation per pair of oscillators.

## Can the actual wave preparations tell the difference?

Yes. The first test needs an additional source preparation with definite numbers. Instead use the original equilibrium wave with mean number one in each mode. Use the same unequal exchange. The ordinary source always ends empty. The extended one ends empty on only [64.95% of attempts](exchange-coherent.csv). Mean stored energy falls from two to 1.281 units. Unlike the first test, this input can already be vacuum before the coupling begins.

## A small, demanding instrument check

The simplest test of the two specified models uses independent, verified preparations with one excitation in each mode. Calibrate the two couplings separately with a single excitation, check equal exchange, then run them together at the fixed ratio three. Measure both memories and the remaining source energy on every attempt, including missing, dark and inconsistent readings. Characterize the detuning, pulse area, stray coupling, loss, source impurities, reset and number misclassification independently. Each unit is energy $\hbar\omega$ in the conventional realization. In an engineered simulator it is the calibrated level spacing.

If combined probability bias is below .01, [ten independent two-excitation trials](exchange-test.csv) separate these two ideal laws at less than .01 directional error under each. Five or fewer double transfers reject the ordinary prediction, six or more reject this particular extension. If the range of possible counts after assigning unresolved trials crosses the division, the result is inconclusive. The ten trials exclude the work of establishing the calibration. Intermediate counts can disagree badly with both models. This is a discrimination rule for two alternatives, with no estimate of a general hidden coupling.

The extra state is a deliberately constructed quantum model. We have no evidence that it exists in light. The result identifies what an explanation must say about the **reverse coupling** of a receiver. It still assumes an energy scale, the memory oscillators, the exchange interaction and the probability rule for reading them. Storing energy coherently does not create a permanent record.

[Calculation and controls](exchange-proof.md) · [Distribution table](exchange-data.csv) · [Replay](README.md#replay)
