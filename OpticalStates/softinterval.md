# 57G · Where does a false click enter?

[Proof](softinterval-proof.md) · [Checks](softinterval-check.md) · [Literature and protocol](softinterval-protocol.md)

Even when the reference cancels the pulse, a real detector may flash. Can that tiny chance smooth away the sharp edge of the [ideal cancellation problem](nearzeros.md)?

**Yes, if the false clicks can come from the recording process itself.** Draw two endpoints around the incoming amplitude. Let each occasionally fall on the other side of the center. Keep both numbers, even when they cross. As before, the lamp stays dark only when the chosen dial lies between the endpoints in the intended order. A crossed pair always gives a click. With a suitable distribution this rule reproduces every conventional click rate.

There are two ways to pay for precision. We can store the input with very little Gaussian blur, or store these random endpoints. At 80% efficiency the amount of statistical separation needed per squared change of input is

| Background probability | Lower bound for every record | Endpoint example | Gaussian example |
|---|---:|---:|---:|
| 1 in 100 | 0.767 | 1.269 | 10.05 |
| 1 in 10,000 | 1.698 | 2.198 | 1,000.05 |

The ordinary wave value is 0.5. The units here measure how easily two nearby records could be distinguished. They measure neither the power used by the apparatus nor its storage size.

![The Gaussian example becomes expensive while the interval cost and its lower bound grow together](softinterval.png)

**The location of the noise matters.** Suppose an independent circuit makes a forced click in exactly the known background fraction of gates. In every other gate the earlier record must give the ideal rates. Appending this noise cannot make the earlier task easier. Measuring the total background alone cannot settle where it arose.

The endpoints offer a simple representation of all the observed probabilities. Their law is chosen to fit the required response. Geometry still owes us a physical reason for that law, for the choice of a single outcome and for its energy.
