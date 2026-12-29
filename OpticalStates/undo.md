# 39X · How often can two components leave almost nothing?

[Previous instrument](twoaxis.md) · [Prior work and comparison](undo-protocol.md) · [Proof](undo-proof.md) · [Checks and finite test](undo-check.md)

**The more nearly certain we want to be that the light is gone, the fewer signals we can keep.** For one fixed pair of phase components, the price has a simple limiting law. Count how many decimal places of error suppression we demand. Far into the small-error regime, doubling that number halves the best possible success probability. This holds even if blank alarms are free.

We gave the instrument a considerable advantage. It can now perform any quantum operation on the two wave components from [39W](twoaxis.md), with no limit on the complexity of its internal controls. No other part of the light is accessible. This is a mathematical upper limit for instruments restricted to this pair. A meter able to measure other shapes within the window has a different problem.

![How the best possible rate is bounded and why one family of filters starts favoring blanks](undo.png)

## A picture of the missing information

The two accessible components behave like the position and momentum of a single oscillator. Even with no photons on the line, this oscillator looks noisy, because it is correlated with a partner that the apparatus cannot touch. In the cubic example each successive level in their correlated expansion has only 6.41% of the preceding level's weight. The ratio follows from the same oriented area and wave norms that determined the interference.

Sending in the photon changes this whole series in a known way. A filter can undo the change on the first few levels exactly. Each extra level makes the neglected weight much smaller. But undoing the change safely on more levels requires reducing the signal strength. Those two facts give the logarithm.

## Watch the blank trials

|Operation on the same components|Signal on photon|Light remains given that signal|Signal on blank|
|---|---:|---:|---:|
|Fixed plus probes, coupling 0.2|6.372%|5.227%|0.412%|
|Fixed plus probes, coupling 0.5|18.311%|1.230%|1.257%|
|Inverse handling two levels|88.276%|1.191%|16.486%|
|Inverse handling four levels|48.418%|0.00816%|15.945%|
|Inverse handling sixteen levels|13.155%|$1.34\times10^{-16}$%|13.474%|

The quoted errors are ideal probabilities. No laboratory has been claimed to resolve the last row. The columns answer different questions. At sixteen levels **the signal is evidence in favor of a blank**. A filter that restores a known wave is not automatically a good detector. [Data](undo-data.csv) · [Earlier probes](twoaxis-data.csv)

Changing the angle matters dramatically. If the two readings commute and one reads this photon's quadrature, the limiting success instead falls like the **square** of the error. With a complete optical mode one could recognize the photon and restore vacuum every time. Its exact conjugate weight extends outside this window.

The geometry has reduced a many-mode wave question to one overlap and a pair of oscillators. The argument still takes quantum states, contractions and the probability rule as inputs. It gives neither a mandatory action deposit nor a deviation from ordinary quantum mechanics. The next step is to put blank alarms back into the optimization.
