# Three settings that expose a hidden pair

[48L · Plan](../RESEARCH_PLAN.md) · [Prior work](pairalarm-protocol.md) · [Proof](pairalarm-proof.md) · [Numerics and test](pairalarm-check.md)

A [fixed observation of a delayed pulse](collectone.md) can miss a second photon almost every time. Keep the same output and change just one control. Give the delayed copy a phase chosen at random from **zero, one third or two thirds of a turn**. The source must have no advance knowledge of that choice.

With an eight-slot pulse and one polarization, any input containing at least two photons now gives a multiple count on at least **13.45%** of launches with ideal detectors. A fixed phase guaranteed only .09%. Scanning every possible phase gives no better guarantee.

![Three phases match a dense scan. In one hardest pair the two time indices always sum to eight and neighboring amplitudes have opposite signs.](pairalarm.png)

## Why three?

Each photon has two ways to reach the observed output, directly or after a delay. A pair can acquire zero, one or two turns of the phase dial per full turn of its setting. The three choices cancel interference between different totals of delayed passages. They leave interference between alternatives that exchange which photon was delayed.

Look along the diagonal in the picture. Moving one arrival earlier and the other later leaves their sum unchanged. This turns the problem into another finite row of coupled amplitudes. The hardest pair has a sine envelope with alternating signs along this row. Its alarm probability is the same for **every** phase, setting a ceiling on what this control alone can do.

For very long pulses at least one in eight remains guaranteed. The [exact calculation](pairalarm-proof.md) includes other polarizations. They can lower the finite guarantee a little and give an exception to the three-setting minimum when there are just two time slots. Supplying the phase to the source before emission can destroy the advantage.

A [proposed 61-start test](pairalarm-check.md) includes imperfect efficiency and unknown internal labels. A second design uses a splitter and two ordinary on/off counters at the one observed output. A low alarm rate alone cannot distinguish an empty source from a good single-photon source. Time geometry helps expose extra arrivals. The origin of the photon remains open.
