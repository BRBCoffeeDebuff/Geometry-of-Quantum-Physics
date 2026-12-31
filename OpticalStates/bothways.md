# Delay each body in turn

[Plan](../RESEARCH_PLAN.md) · [Precedents](bothways-protocol.md) · [Proof](bothways-proof.md) · [Checks and data](bothways-check.md)

Here is a way to catch a storage device that nearly fooled the [three optical tests](threechecks.md). Keep the same balanced input. Delay the other body in the memory instead. If the two bodies share a fixed total energy and nothing else can hold it, delaying one gives the opposite relative phase to delaying the other. No time reversal is required.

Use **four** settings. First check that an input on path A returns to A and that a balanced input returns unchanged. Then give first one body and then the other a relative quarter turn on separate balanced launches. The two expected output states have opposite quarter-cycle phase differences. They can be separated perfectly by a calibrated mixer.

![An opposite phase exposes a tilt missed by the first test. The worst-case bound now falls with the square root of the projection error.](bothways.png)

Consider a device that can get the energy split wrong by ten percentage points. The original phase test on the tilted example fails just once in 10,000 launches on average. Switching to the orthogonal input changes nothing. **Switching the local delay raises the failure rate to 199 in 10,000.**

## What the second delay adds

The two phase settings are half a turn apart. If the returned pulses are perfectly distinguishable, the stored states had to be perfectly distinguishable too. Each intermediate deposit would tilt the average phase arrow up on a semicircle. Only the two ends can cancel. This gives a strong test of whether the balanced input ever makes a partial deposit. The other two settings then help tell how every other input routes.

The change helps, but the full result is still demanding. At the assumed calibration precision, 20,000 flawless trials per setting would bound the chance of a deposit in the middle half of the budget on balanced inputs by 5.66%. The bound for **arbitrary** inputs is much looser. A separate sensitivity calculation with one million flawless trials per setting and a hundredfold tighter calibration gives a worst-case mean transport distance below .070 in units of the input energy.

This argument allows arbitrary fixed capture and retrieval devices. It still relies on a trusted relation between energy and phase, a known budget, the preparation of coherent inputs and quantum probabilities. A classical wave can pass all four intensity comparisons with continuous energy division. The extra setting improves a quantum inference. It gives no evidence of a universal action unit by itself.
