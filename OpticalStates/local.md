# 37I · A clock at each receiver

[One pulse](chain.md) · [Mathematical argument](local-proof.md) · [Instrument and numerical checks](local-check.md) · [Prior work](local-protocol.md)

Two devices can produce exactly the same reports and let no light out. [One of them stores the energy on the wrong pad](outgoing.md). What extra observation can expose that difference?

Imagine a small clock with two paths. Along one path its phase is shifted by the incoming light. Along the other it is shifted by the stored energy. Use the displayed amount to undo the expected shift on **each** path. Pick the size of the two shifts independently at random. Give each physical arm its own setting. Bring the paths together. A failure to line up can send a signal to a normally dark output.

Suppose one excitation entered the left arm and the report says left. If the right pad got the energy, the correction on the pad path uses the left setting but the energy itself experiences the right one. With a shared setting the two agree. With independent settings the dark output fires half the time in this case.

![Separate local shifts detect incorrectly assigned energy where a common clock misses it. A grid of eight delays cannot see an error of eight steps.](local.png)

## What can this test tell us?

The input in the proposed calibration is a mixture that gives every occupation pattern some weight. We can use that one preparation and a binary readout to check both the label and the local energy. In the ideal continuous comparison, every wrong pattern contributes a positive chance of failure. If the true failure probability vanishes, the reported and stored energies agree with the input on **every** pattern. This conclusion even applies to a superposition of those inputs. The pad itself was allowed a continuous range of energies.

Ordinary quantum theory gives the same result. It uses a standard technique called Ramsey interferometry. A phase shift depending on energy turns the difference in two energies into a measurable probability. In the simulation with half an excitation on average in each arm, a complete swap of the pads gives a **26.71%** failure rate.

## Where the explanation stops

This is a demanding way to check a receiver. The clock must respond coherently to the pad's actual energy. A circuit that merely uses the display to generate both corrections can pass with empty pads. Regularly spaced clock settings have blind spots. A battery could even fill the right pad while the incident energy goes elsewhere.

The calculation turns a question about the physical recipient into a testable comparison of phases. It still assumes an independently calibrated link between energy and phase, and that there is a definite report to check. It cannot explain why that report became real or why all apparatus should use the same unit of action.
