# 43Q · A shortest loop can still miss both intended outputs

[Proof](phaseedge-proof.md) · [Measured comparison](phaseedge-check.md) · [Prior work](phaseedge-protocol.md)

Picture a two-component wave. Keep one component fixed and turn the other once around a circle. Use a coherent phase meter to compare equally spaced moments along the trip. If the wave makes its turn at a steady rate, this meter sees only two possible shifts. In our example they occur with probabilities 70% and 30%.

Now play exactly the same trip at a varying speed. The total geometric phase is unchanged. This remains a shortest loop for that phase. Even the cost of the smoothest harmonic filling stays at its minimum in the original reference. **Will we still see only the two original shifts?**

![Uniform and retimed circles with the same geometric phase give very different continuous-meter outcomes.](phaseedge.png)

No. The chances become 80.8% for zero, 12.288% for one and **6.912% for larger shifts**. The average stays at 0.30. The meter sees a wave whose speed varies, and producing that variation takes extra harmonics.

There is a useful stricter statement. Measure the average **squared speed** in the space of states. Also control a phase that ordinary intensity measurements miss. At the least possible squared speed, with that phase advancing steadily, only two adjacent shifts can appear. Every extra unit of squared speed puts an upper limit on the probability of other readings. [The proof](phaseedge-proof.md) gives the constants and a finite version requiring only comparisons of neighboring paths.

Eight coherent paths suffice for a concrete test. They merge harmonics whose labels differ by eight, so the predicted fraction outside the intended ports is 7.135% in the retimed device. A calibrated ordinary interferometer can check this. It would rule out the idea that the shortest loop alone fixes these readings.

Here the 30% was already encoded in the chosen component and the phase around the loop. The construction explains a way to concentrate a prescribed mean on adjacent labels. It leaves open why real detectors should run this protocol and why one step should have a universal size. The path is a curve of wave states.
