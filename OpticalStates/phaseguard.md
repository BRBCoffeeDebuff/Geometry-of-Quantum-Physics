# 53B · A random phase at each end

[Proof](phaseguard-proof.md) · [Checks](phaseguard-check.md) · [Literature and protocol](phaseguard-protocol.md)

The [faulty reader](softmark.md) sent an entire 64-path wave into the wrong group. Change the final phases, without changing any ideal intensity, and repeat with a fresh choice every time. The wrong-group rate drops from 100% to **1.5625%**.

That final change alone cannot repair the source. If the source accidentally puts a small coherent amplitude into another input path, the splitter can amplify the error in probability. Choose a second, independent random phase pattern before the splitter. This removes that first-order interference as well.

![Final phase randomization breaks a detector fault. A separate input randomization cures a small source tilt.](phaseguard.png)

The resulting guarantee for the **averaged** readings holds even as the number of paths grows. It relies on the approximate calibration and budget in 53A. It includes extra waves whose phases mimic the desired ones. Some of their interference survives. The proof bounds how much it can matter.

This is a change to the experiment. A single launch with one fixed pattern can still be completely misleading. Standard quantum optics explains the improvement through the loss of coherent cross terms on averaging.
