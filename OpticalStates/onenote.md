# 47G · How many witnesses heard the same noise?

[Plan](../RESEARCH_PLAN.md) · [Prior work](onenote-protocol.md) · [Proof](onenote-proof.md) · [Checks](onenote-check.md)

One microphone gets a sign wrong about 16 times in 100. With four independent readings, averaging cuts the error to about two in 100. Put 64 microphones in the room. Should the answer now be almost certain?

It depends on what they share. In the design below their best combined wave reading still gets **2.28%** wrong. A disturbance common to all the microphones survives averaging. Even if we allow any quantum measurement of their joint state the probability of a mistake remains above 0.45%.

![Fixed visibility, its sensitivity to thermal noise and the failure of independent error averaging](onenote.png)

There is a geometric reason. In a space with one coordinate for every reading, the signal points along just one diagonal. Motion perpendicular to that line tells us nothing about the sign in this design. We can preserve interference between the two source paths by making one component of the collective wave very quiet. Quantum uncertainty then forces noise into the component along which we read the sign. Each receiver separately looks like an ordinary warm oscillator.

The blue curves in both panels belong to the same design. Green is a separate optimization of contrast alone. Orange at left shows what happens when each input admits 1% fresh thermal noise before recording. Orange at right shows the prediction if we count the observers as independent. At four microphones the two error estimates coincide by construction.

This is a model of prepared, correlated waves under ordinary quantum mechanics. The geometric picture makes the shared error easy to locate. A fixed contrast as the array grows requires increasing squeezing, precise control and an extensive preparation budget. It remains to ask how many receivers must actually share entanglement.
