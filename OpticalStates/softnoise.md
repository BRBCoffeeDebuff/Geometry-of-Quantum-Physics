# 47F · A little shared noise can save energy

[Plan](../RESEARCH_PLAN.md) · [Screen](softnoise-protocol.md) · [Proof](softnoise-proof.md) · [Experiment and replay](softnoise-check.md)

Keep the two listeners in [47E](copyheat.md). Each must hear the sign correctly 84% of the time, and we want at least 13.5% of the original interference. An expensive preparation with opposite noise failed to save energy. What happens with a gentler adjustment?

It works in the ideal reversible limit. Lower the frequency slightly. This saves energy, but interference suffers. Offset that damage with a little opposing noise. Near equilibrium the cost of preparing the noise grows like the **square** of the adjustment. The signal saving grows like the adjustment itself. Start small and the saving wins.

![Price curves for a pair of thermal receivers, with a close-up of the minimum](softnoise.png)

The sweet spot for this pair is a noise correlation of −0.094. Total price falls from 1.2465 to 1.2293 in units of thermal energy, a saving of about **1.38%**. Slow bath control and precise calibration matter. This small saving could easily disappear in hardware.

There is a limit even with all the passive mixing we want. Keep adding antennas with the same local readability and the interference eventually vanishes. The next question is whether squeezing a shared wave component changes that conclusion.
