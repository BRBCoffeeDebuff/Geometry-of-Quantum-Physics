# A probability cannot pass through zero

[Derivation](trineforce-proof.md) · [Prior work](trineforce-protocol.md) · [Reproduce](trineforce-check.md)

Consider a wave phase shown by an arrow. Three readers turn independent dials and each records a plus or a minus. Give every pair the same measured correlation, half the cosine of their angular separation. How clearly can **each reader** see the original phase?

Draw three arrows 120 degrees apart. Their sum is zero. Ask for a particular sign pattern and point the input away from it. At the best possible contrast, six such experiments have to give zero. Now turn one dial a fraction of a degree either way. The probability has to stay above the floor. It can touch zero only with a level tangent.

![Increasing or decreasing the third moment causes a negative rate to one side of the forbidden setting](trineforce.png)

With the [planar projection rules](trineforce-proof.md), that observation fixes the entire three-way correlation. The best contrast is $5/8$. Three dials pointed along the input must then give a mean product of $9/16$. All three give plus with probability $79/128$ and all give minus with probability $1/128$. Individual and pair measurements alone would usually leave the triple free.

The same numbers follow from [ordinary quantum evolution](phaseprice-proof.md) by multiplying the three measurement matrices and averaging in the output state. The drawing explains why an optimal device in this class has so little freedom. It assumes that the phase statistics are projections and that the device transmits phase as well as allowed. It cannot explain why nature supplies such a device, why a record is binary or how much action makes one.
