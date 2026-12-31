# 31H · A clock reading without a wait

[Research record](README.md) · [Derivation and independent checks](plate-proof.md) · [Prior art and test plan](plate-protocol.md)

Imagine two instruments that agree every time we give them longer to run. One measures a phase that builds up as it waits. The other has a dial we have been turning each time we change the wait.

**Leave the dial alone and remove the wait.** In the worked example, the timed instrument goes dark. The second one still gives almost certain warning. Both had exactly the same curve when we moved the dial along with the wait.

![The two devices agree at matching labels. At fixed label, only the timed device responds to a changed wait.](plate.png)

## What the dial does

In the [two-floor comparison](proper.md), moving energy uphill costs work. The store that supplies the work briefly drops to a lower level. If we undo everything after free evolution, the store's phase cancels the very signal we wanted.

Instead, give each work level a fixed turn of phase before we undo the exchange. Use the same additional turn for each step up the ladder. The two histories now differ by the number of steps the store moved, multiplied by the angle per step. We can read that difference at the output. The store ends at its starting level. This is a familiar [way to measure energy changes](plate-protocol.md).

A reader can therefore reproduce all 99 settings of the [finite clock](menu.md) on a specified grid of energies **without measuring the duration of the hold**. It needs an accurately marked phase scale and an exchange that works for every relevant gap. If the store has only whole steps and the required work is three and a half steps, the example device silently fails.

## What the surface remembers

The two histories can have the same total energy. A surface that checks only that total cannot tell them apart. A joint interferometer can read their relative phase even if the store started at one definite energy. If an uncontrolled copy of the intermediate level escapes, it can destroy the interference. A stationary pattern can carry a relationship between histories while saying nothing about how much global time passed.

**The measurement.** Keep the settings on the two devices separately logged from the actual waits. Record both ports, the work level and all misses. Compare the same test shortage with the added free wait set to zero. The predicted difference tests where the phase entered the apparatus. The construction uses a conventional quantum circuit with specified phases. It establishes neither a physical shortcut through time nor a principle setting a universal action unit.
