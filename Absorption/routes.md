# 30S · Could a later choice decide which lamp already lit?

[Research record](README.md) · [Search and fixed comparison](routes-protocol.md) · [Proof and instrument](routes-proof.md)

Imagine drawing the history of each lamp as a line. A wave supplies energy at a series of points on the two lines. Each time a pulse arrives, one lamp must receive a full unit. Suppose nature chooses the whole pattern of marks by moving the incoming energy the **shortest total distance** to those marks.

Measure distance across the two lines as one. Give the interval between the two pulses a length of a quarter along each line. Moving half a unit across costs a half. Moving it to the next pulse costs an eighth. Let the rule see both settings and even move energy from a later time to an earlier one. This is a deliberately generous test of a particular distance in the proposed time space.

**The rule changes a result already on the record.** Keep the first pulse at 55% toward A and 45% toward B. Read the lamps. Only then choose how to split the next pulse.

| Later fraction toward A | AA costs | AB costs | BA costs | BB costs | Required first mark |
|---:|---:|---:|---:|---:|:---|
| 10% | 1.350 | **.400** | .625 | .650 | A |
| 90% | .550 | .675 | **.500** | 1.450 | B |

Each two-letter word lists the marks in time order. There are no ties. No lottery among the shortest histories can remove this dependence.

![Transport costs for four possible records and the implied probability for the first lamp. Its jump as the later setting changes disagrees with the constant conventional probability.](routes.png)

## Follow the .400

For the 10% setting, try paying A first and B second. A needs .45 more at the first pulse. Give it .10 from the later A supply. Move .10 from the first B supply forward to complete the later payment at B. Those two movements along time cost .05 together. Move the remaining .35 from B to A at the first pulse. Total cost is .400. The key step borrowed energy from a later pulse. At 90%, the cheapest plan borrows on the other side.

The [general proof](routes-proof.md) covers **every positive relative price of time** in this model. When moving along time is cheaper than crossing, there are settings where a later choice determines an earlier answer. When it costs as much or more, the rule just picks the stronger side on any unequal split. Forbidding backward transfers with no initial bank does the same. A 55/45 split would then give A every time.

## How to read this failure

Ordinary quantum theory gives A probability .55 on the first ideal photon, independent of what happens later. An ordinary particle sent to A with probability .55 would also pass. To test the failed rule, log every first report, including both lamps and misses. Lock the record before drawing the later setting. Look for dependence in that full first record. [The instrument design](routes-proof.md#first-lock-the-record) accounts for noisy counting and describes checks for apparent signals.

This is a **counterexample in a calculation**. It supplies no evidence for real backwards signalling. If a surface only displays the complete pattern after both pulses, a dependence on both inputs is unsurprising. Such a surface cannot be the earlier readable mark in this comparison. A later boundary condition in an unobserved mathematical description can still be useful.

The result also leaves open which distance light might extremize. Here we imposed the unit payment, a definite supply at each site on every pulse and the cheapest rearrangement of that supply. We reject that particular selection rule. Optical phase, laboratory time and the geometry of a recorded history remain different quantities.
