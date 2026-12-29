# 34U · Can many small memories replace one ideal oscillator?

[Research record](README.md) · [Known results and comparison fixed in advance](array-protocol.md) · [Proof and numerical checks](array-proof.md)

One way to store a complicated wave is to share it among many simple systems. Each system can hold the low tone or the high tone. It need never hold both at once. Can the whole array still act like an oscillator, which can take many excitations?

**Yes, approximately, with coherent control and a fixed energy limit.** As the number of elements increases, the error can be bounded even without knowing how the higher levels of each element behave. We still need a bound on their coupling strengths. In the collective memory literature, the oscillator limit itself is well established.

## A pair of excitations

Take the same two systems that [missed the intended pair at least a quarter of the time](relay.md) when linked directly. Put a bank between them. Start each element empty. Let all elements collect the wave together by the [common smoothing rule](collect.md), sharing the strength of each link equally. Then make the recipient run the corresponding exchange in reverse from the bank. Read the exact final state, requiring the source and bank to be empty.

| Number of elements | Each can hold just one | Each also has the extra state |
|---:|---:|---:|
| 1 | 0% | 25.98% |
| 2 | 66.52% | 62.99% |
| 4 | 92.24% | 87.11% |
| 8 | **98.17%** | **96.25%** |
| 16 | 99.56% | 98.99% |

These are calculations for a specific pair at frequencies one and three. With eight single-occupancy elements the chance of moving both into the bank on the first pass is 99.08%. The chance of the exact final state after both exchanges is 98.17%. None of the trials are discarded.

![Distributed coupling quickly improves simulated recovery. Concentrating it on one element leaves the result unchanged. The general bound on errors is far more conservative.](array.png)

## Which part is guaranteed?

For a fixed number of occupied places, the chance that a new transfer tries an already occupied place becomes small as the array grows. In quantum mechanics it is the **amplitudes** for those transfers that need controlling. Repeated visits can interfere. The [proof](array-proof.md) bounds the difference in the entire evolving state, including every later return, without treating visits as independent trials.

The 98.17% prediction uses the specified single-occupancy elements. The more general theorem allows unknown higher states and has a much looser bound. For this energy and these controls, its lower guarantee on exact recovery is zero for eight elements and 97.40% at 65,536. These sizes are sufficient in the bound. They are not estimates of the minimum equipment needed.

Couple just one element and leave the others unused. The same extended element gives 25.98% regardless of how many others are in the room. Let the upper links grow with the array size, violating the strength assumption, and even equal sharing can fail. [Controls](array-control.csv)

## A simpler solution that only works for the chosen input

For this pair alone, use the [direct pulse that transfers all the energy](relay.md) to one extended intermediate system. A quarter of the probability is then in its extra internal state. Reverse that same operation on the identical recipient, keeping all the intermediate amplitudes. The [final pair returns perfectly](array-pair.csv). It did not have to look like the original pair inside the bank. The [same first pulse](relay-single.csv) fails to transfer a single low or high excitation with certainty. It cannot serve as a general write for arbitrary waves. The array result instead compares a whole bounded-energy subspace with the ordinary storage device.

## Instrument comparison

Use an engineered pair source, an identical prepared recipient, eight initially independent three-level elements and a separately calibrated final analyzer. Verify the vacuum, individual transition strengths, signs and that no element accepts a second excitation. Check the first transfer on separate runs. Monitoring which element held which tone during the main test could spoil recovery. Include loss, detuning, timing, cross-coupling, analyzer infidelity, count errors and incomplete reset in the bias allowance.

For the fixed comparison with the direct ceiling .75, [206 independent launches per design](array-test.csv) suffice at .01 probability bias and .01 one-sided risk per law. Apply the upper-bound test to the direct link and the lower-tail test to the specified array. Reject the direct ceiling if the whole interval of compatible rates exceeds .86587162. Reject the array prediction if the interval falls below it. Count missing and ambiguous attempts in both extremes. The two configurations have different physical resources. A difference tests the modeled controls, with no departure from quantum mechanics.

**What has changed?** We can replace a precisely specified oscillator by many calibrated single-excitation transitions and a bound on the rest. We still supply their energy scale, independent preparation, phase-coherent coupling, reversal and a final quantum measurement. The model explains a reversible storage operation. It leaves the appearance of a public detector record open.

[Data](array-data.csv) · [Independent graph check](array-check.csv) · [Simulation](arraybank.py) · [Replay](README.md#replay)
