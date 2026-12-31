# 37T · Recovering a wave phase from a real boundary cost

[Reader guide](chain.md) · [Proof](turning-proof.md) · [Checks and instrument](turning-check.md) · [Literature and protocol](turning-protocol.md)

The [joined sheet](seam.md) measures how strongly two parts of a signal affect each other across a cut. Moving a pulse away from that cut changes the result. That made it a poor substitute for the original optical distance. **There is a useful way back, but it takes another physical assumption.**

## What do we learn by changing the gap?

The interaction between tiny pieces on opposite sides of the cut decreases like one divided by the square of their separation. That same curve can be built by adding simple decays. A component that fades twice as fast gets twice the weight per frequency interval.

In a familiar mathematical description of a wave traveling in one direction, turn each decay into a rotation at the corresponding rate. Keep a single sense of positive frequency. Now the same weights give a rule for comparing the oscillations of two pulses. Its real part gives the optical distance after combining the two self-costs. Its imaginary part measures an oriented area of the two time traces. Reversing the chosen sense of rotation reverses that sign.

This is the known **chiral current** construction. It has two distinct uses here. As mathematics it recovers the wave comparison from ideal knowledge of a decay law. As physics it assumes the rates on the auxiliary sheet correspond to the frequencies on the signal clock. Simply delaying a prepared pulse does something else.

## A way to fool the inference

Suppose all we measured was the real interaction between pairs of pulses with a gap. Add a small cost proportional to ordinary field energy. It changes the cost of each pulse. But the extra interaction between them vanishes whenever the two fields are disjoint. No number of those separated measurements alone will reveal it.

![Two response curves agree on the real contribution when pulses do not overlap. The extra energy cost has a phase effect there.](turning.png)

There is a clean way to remove that freedom. Suppose separated signals do not produce an order-dependent phase on each other, and the spectral description uses one frequency orientation. Under these assumptions **the entire complex comparison is fixed**, even where the signals overlap. Alternatively the real cost can be fixed by requiring a precise symmetry when the time axis is stretched. The [proof](turning-proof.md) makes each premise explicit.

We have connected a distance and an oriented phase. We have not established why physical light must obey these extra rules. An independently calibrated measurement on a single pulse can distinguish the particular extra energy cost more simply than the proposed phase experiment. The absolute unit of action and the formation of a detector record are still outside this calculation.
