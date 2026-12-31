# 59W · Why a still display needs moving parts

[Proof](datememory-proof.md) · [Checks](datememory-check.md) · [Literature and protocol](datememory-protocol.md)

A clock has ten possible first dates. At every tick the display says either “blank” or one of those ten dates. We might expect eleven states to be enough. A closed reversible device with perfectly preserved dates needs at least **65 dimensions**. Exactly 65 suffice.

![An unchanged date occupies a succession of distinct internal states, forming a triangle of hidden states.](datememory.png)

Follow the top of the triangle. A report at tick ten only has to survive that one reading. A report at tick one has to survive ten. Reversing a newly made mark takes us back to a blank. Reversing an older mark takes us to a mark. The internal states have to keep that difference even while the display stays still.

There are 55 blue positions for the reports and ten orange positions for the independent blank inputs just before each tick. Different blank inputs need only be linearly independent. Counting dimensions gives a capacity requirement, not an entropy in bits or a payment in joules.

The sharp count assumes a **pure start**, a closed finite apparatus, the same unitary step, and perfect dates on a finite grid. An open device can move the hidden record into its surroundings. A memory read just once at a known time can do a different job.
