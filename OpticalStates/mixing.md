# 36X · Can a device tell how a pulse was prepared?

[A guide to the optical argument](route.md) · [Proof](mixing-proof.md) · [Experiment](mixing-check.md)

Imagine a thermal source that sends zero excitations half the time, one a quarter of the time, two an eighth of the time, and so on. Another laboratory tosses a coin until the first heads and sends exactly as many excitations as it saw tails. Both recipes give the same optical state. The average is one excitation per launch. No single launch has to run forever.

A device secretly told who made the pulse could answer differently. Suppose instead that it accepts the measured state in either recipe on equal terms. How far does that rule go?

## Why an infinite list matters

A fictional machine lights a lamp for the complete thermal tail and stays dark for every finite truncation. Within a particular family of inputs it can even respect every finite lottery. Keep forty levels and the input probabilities change by less than one part in a trillion. The lamp still changes from never to always. The coin experiment rules it out immediately. The same thermal state cannot have both answers.

![A discontinuous distinction, energy against preparation cost, and an optical input-label test](mixing.png)

[36W](prepare.md) showed how to approach any optical state before a common positive loss. There was a gap. Preparing states as close as we please to a desired one need not tell us how a new machine will act on it.

We can close that gap **if recipes with countably many choices and finite mean delivered occupation are interchangeable whenever their measured states agree**. The proof keeps correcting small differences using more accurate recipes. Move every negative contribution to the other side of an equality. The result is two ordinary lotteries with identical input states. If a machine enlarged statistical differences too much, it would disagree with itself on those two recipes.

Apply the same reasoning when the laboratory keeps a separate reference pulse. Require that on independently prepared inputs, the machine leaves that reference alone and uncorrelated. Then the only possible extension is a standard quantum instrument. That means a probability for each reported outcome together with a consistent state for whatever the device sends on, even if the incoming pulse was entangled with a reference.

## Is this simpler?

It removes the earlier need to assume exact preparation of ideal test directions or to require continuity separately. It spends a strong rule about physical mixtures. Finite average energy in the delivered pulses places no general bound on the labor, pump energy or waiting time needed to prepare them. The proof identifies the remaining assumption directly. A finite laboratory cannot establish that rule for every possible lottery.

A small test is available now. Send one of two weak waves and check the change in the chance of silence. Under the stated calibrations a machine that receives only the optical state cannot change this rate by more than **47.03 percentage points** in the example. A programmed source given the label can achieve 67.53 points. A violation would call for checking hidden signals and preparation errors first.

[What is assumed](mixing-proof.md) · [Statistical budget](mixing-check.md) · [Prior results](mixing-protocol.md) · [Index](README.md)
