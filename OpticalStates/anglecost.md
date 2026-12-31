# 40G · Does a random push erase the need to preserve phase?

[The stock behind a push](reserve.md) · [Prior work](anglecost-protocol.md) · [Proof](anglecost-proof.md) · [Checks and test](anglecost-check.md)

**No. The push can forget its direction while the light still remembers a relative phase.**

Split one photon between two paths. Push the wave in one path, choosing a fresh random direction each time. Leave the other path alone as a reference. When the pushed path gains one quantum, two alternatives can still interfere. The photon could have started in the reference path or in the pushed path. The random direction contributes the same phase to both alternatives. It cancels when comparing them.

A machine could instead read which path held the photon, look up the correct probabilities and release the right numbers of quanta. Its counts pass the old tests. It loses the interference.

![Cost of preserving an entire random-angle push versus matching number distributions](anglecost.png)

## How much must be available?

Allow the same action-conserving controller as in [40F](reserve.md), including free memory. It starts independently on each run. Test only vacuum and one photon as inputs to the pushed mode, including their superpositions when specified. The output can contain more photons.

|For a unit push|Quanta|
|---|---:|
|Mean added to the light|1.0000|
|Minimum mean starting supply for the two number distributions|1.3679|
|Minimum mean starting supply preserving the whole random-angle operation|1.5518|

**The extra 0.1839 is a difference of average starting stocks.** Each run still starts with an integer amount in the construction. There is no fractional energy level and no half-quantum payment.

## An apparent puzzle

Make the push smaller and smaller. The stock needed to match just counts tends to zero. To preserve the entire operation **exactly** the minimum tends to half a quantum. At zero push the apparatus can do nothing at zero cost.

Why the jump? In the part of the experiment where the photon number stays unchanged, the returning waves must line up just right even after accounting for what the controller knows. A machine with too little stock can only manage that by disturbing the relative amplitudes. Exact alignment matters however small this disturbance becomes.

Allow any fixed positive error and a sufficiently small push can simply be omitted. The jump disappears. The [finite test](anglecost-check.md) therefore uses a unit push, where there is a measurable margin. It checks a conservation model inside ordinary quantum optics. It does not derive a universal action unit or a reason for a particular detector to fire.
