# 47L · A pulse with a continuum of frequencies

[Plan](../RESEARCH_PLAN.md) · [Screen](openfield-protocol.md) · [Proof](openfield-proof.md) · [Instrument and checks](openfield-check.md)

A real pulse can have a continuous spread of frequencies. Does that change the simple energy rule for the best surviving interference?

**The rule survives for a thermal field and a regular difference pulse of finite energy.** With $N$ receivers and entanglement in groups of at most a fixed size $k$, the largest allowed contrast satisfies
$$
 -\log V_{\rm best}\ \sim\ \pi\sqrt{\frac{N}{k}\frac{E_\Delta}{2 k_{\rm B}\Theta}} .
$$
Here $E_\Delta$ is the energy per receiver of the wave obtained by subtracting the fields. Two alternatives can have identical energies while their difference wave carries energy. Each receiver on its own must be in exact thermal equilibrium, including all correlations between its frequencies.

![Frequency packets bracketing the answer and a slow high-frequency tail](openfield.png)

## How to see a continuum with a few measurements

Divide the spectrum into bands. In each band build a filter that matches just the piece of the pulse inside it. We get one number for how much that piece moves and one for how noisy it is. Those measurements already restrict the best possible contrast. Narrowing the bands tightens the restriction.

For the other direction start with a field quieter than the required temperature. Prepare the rare, broad waves of [47J](boxfringe.md) and put the missing noise back. The trick is to coordinate a single random fluctuation among the receivers so that it sums to zero. Each local thermometer reads correctly while the extra fluctuation has no net effect on the measured phase. This is an engineered correlation, allowed in the optimization.

There is a catch at either end of the spectrum. At high frequencies, even a finite energy may be spread across an extremely long tail. A gradual cutoff keeps control of the shift. At low frequencies a wave can have finite energy yet too much thermal phase noise for the regular displacement description used here. A balanced finite pulse avoids that problem in the [time geometry](warmstrip.md).

This is an ideal large-array limit. Independent thermal fields usually lose interference much faster. The same law says nothing about which receiver fires or the size of one deposit.
