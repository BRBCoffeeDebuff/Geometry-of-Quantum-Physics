# One qubit or one of three arrows

[Derivation](trinecut-proof.md) · [Search](trinecut-protocol.md) · [Tests](trinecut-check.md)

**An unknown input needs a qubit across the time boundary on exactly fifteen launches in sixteen on average** at the optimum. This holds for the specified ideal three-output device with any three independently chosen equatorial settings. A single later decoder may see all three settings.

On the remaining one in sixteen, measure the input immediately with three equally spaced arrows. Save which arrow came up. Once the settings arrive, use the arrow to bias the answer. A different measurement on the retained qubits supplies the rest of the probability.

Why does that little message help? Suppose the last reader turns a right angle from two aligned dials. The answers carry so much information that we cannot simply discard a sixteenth of the inputs. A rough direction lets us keep a trace of the input on those launches too.

![Three arrows cover a disk of contrast one half. With their help every angle has enough probability available](trinecut.png)

This calculation uses two facts about a plane. Three directions in it have a zero Gram determinant. Three equally spaced unit vectors can supply a noisy projection along any axis. Together they suffice to build the simulation. The quantum geometry has been assumed in modeling the input and output measurements. The result gives no fundamental unit of action or distance through time.
