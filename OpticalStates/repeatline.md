# 43F · A pulse that cannot be applied twice

[Proof](repeatline-proof.md) · [Numerics and readout](repeatline-check.md) · [Prior art](repeatline-protocol.md)

Take two channels with the same vacuum noise strength and zero linear correlation. The [two-window measurement](separated.md) tells us how strongly a change of order could matter if the pulses overlapped. How large could that number be?

There is a sharp ceiling. Call the fraction of the ceiling $\rho$. A value of zero means independent fields in these coordinates. One is attained by two spin currents of ordinary fermions. Every value between them can be realized by mixing spin and free channels.

Here is a second meaning for exactly the same number. Combine the two channels with a quarter-cycle phase difference. Shape the pulse so there is just one independent way to move from a filled level to an empty one in the spin model. Apply the corresponding state preparation twice. The squared length of the second result, relative to the free-field prediction, is **one minus $\rho$**. A negative length squared is impossible. That proves the ceiling.

![The three possible preparation records and what a finite pulse removes from the exact zero](repeatline.png)

The conventional fermion picture makes the endpoint easy to see. After the first transfer, the only available transition has been used. A pulse with two crossings allows a second excitation. The theorem gets the same bound for any two fields satisfying our line assumptions even without naming fermions. A finite time cutoff on the special pulse also weakens the cancellation.

In the proposed instrument the first attempt succeeds half the time by design. At maximum coupling the second attempt never succeeds for this special pulse. That is a statement about a calibrated state preparation. It cannot explain why a generic light pulse should yield exactly one detector count of a fixed size.
