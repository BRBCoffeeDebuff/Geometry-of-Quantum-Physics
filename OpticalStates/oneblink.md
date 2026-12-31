# One blinking light and a question asked later

[Proof](oneblink-proof.md) · [Checks](oneblink-check.md) · [Literature and protocol](oneblink-protocol.md)

A monitor detects each photon with 20% efficiency. It clicks on 20% of launches. That fits a source sending one photon every time. A source sending **two photons five times out of nine and nothing otherwise** produces the same click rate.

Give the receiver a second task on other, randomly chosen launches. Send a direction encoded in the light. Measure first. Only afterwards say which line the signal lay on, and ask which end was sent. The first source can score 95.02%. The second can reach only 77.65% in the ideal continuous-angle task.

![An identical binary monitor statistic, different best answers and the effect of saturating the monitor](oneblink.png)

A high enough score together with a sufficiently low click rate can therefore certify substantial one-photon probability under the stated model. The monitor need never tell one photon from two. There is no upper cap on how bright rare pulses might be. This removes an objection to [the previous version](countback.md).

There are still costs. The monitor must see every possible mode with at least the calibrated efficiency. The signal must pass a genuine phase encoder exactly once, and the clock must be included. A label leaking through a different wire could fake success. The proposal tests the source within a quantum model. It cannot establish the existence of photons from scratch.
