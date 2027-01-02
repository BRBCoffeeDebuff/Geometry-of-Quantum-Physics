# 58W · Can a hidden plan survive a more accurate phase test?

[Proof](softlook-proof.md) · [Checks](softlook-check.md) · [Literature and protocol](softlook-protocol.md)

Yes, at **any fixed positive error allowance** in this experiment. A controller can pass every test of the sign sequence and stay close to the expected phase at every step. Another wave can write the controller's actual amounts exactly with bounded mean action. The price is an unusual source of information.

Imagine that the meter already has a list of its noisy answers. For each answer coming up, it keeps a blurry hint. As that answer draws closer the hint gets clearer. To determine today's amount the controller uses the answers already given and the blurry hints about later answers. **It leaves today's answer out.** That omission lets the probe pass calibration against the present amount and all earlier reports. The physical past can still contain clues to today's noise.

![Two couplings of the hints give identical expected dark fractions but different recording actions](softlook.png)

In one simulation with 1,024 bins, the controller saw hints up to 63 steps ahead. The phase check sent about 0.815% to an output expected to stay dark. Giving each hint fresh blur on every use produced about the same dark fraction. Keeping the same blur as each hint developed cut the example's mean recording action from 3.82 to 1.15 normalized units. The proof of bounded cost uses this consistency across time.

This is a deliberately constructed classical control. It needs a hidden list, memory, a prescribed response law, continuous adjustments and a separate writing wave. Ordinary positive diagonal quantum probes calculate the record and predict perfect cancellation with much less machinery. Nothing here implies an influence traveling back through time. An experiment that really supplies fresh independent noise, even relative to earlier physical amounts, is outside the example.
