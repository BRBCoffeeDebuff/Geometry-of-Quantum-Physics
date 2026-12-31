# 47P · Can a continuous wave give a certain answer?

[Prior work and protocol](wavecall-protocol.md) · [Proof](wavecall-proof.md) · [Reproduction](wavecall-check.md) · [Research plan](../RESEARCH_PLAN.md)

Imagine a meter needle. It starts somewhere near zero. A force moves it right or left by one division. If the initial needle has no chance of being more than a division away from zero, the side where it lands tells you the sign. Can a quantum meter start that way with finite energy?

**Yes.** There is a cheapest wave that fits. It has rounded shoulders, goes to zero at each edge and stays zero outside. Squared slope contributes to its energy. A jump in the wave itself would cost infinite energy. A jump in slope costs a finite amount.

![Two shifted position densities just touching, then their error under detector blur compared with a squeezed Gaussian](wavecall.png)

For shifts of one division, building the wave costs .79846 oscillator quanta above vacuum. The shifts add .5 on average. With the separation adjustable, the cheapest combination costs **1.16841** above vacuum, at shifts of about 1.21744. These are expectations in oscillator units. They imply no fixed deposit per event. The calculation assumes both the oscillator energy law and the rule that a squared wave amplitude gives the position probability.

## Why the preparation matters

Start instead with a thermal oscillator. Even a helper who knows exactly which wave was prepared cannot make an ordinary linear wave reader certain of the sign on **any positive fraction** of attempts. Almost every wave in any such preparation has tails wherever one looks. Changing the angle of the reading, squeezing and using earlier readings to choose later ones leave this obstruction intact. In [the previous example](raretag.md) an excitation counter could give certain answers on about six starts in a hundred. A continuous reading of position with the same tag misses that opportunity.

A helper retaining a quantum partner can do something different. Read position, then design a yes-or-no test on the partner that one of the two signals can never pass. That second operation goes beyond linear wave readings and assumes a selective detector. Moving the question to that detector leaves the origin of a definite observation open.

## A failed engineering prediction

An edge sharp enough to separate ideal readings seemed attractive. Add independent Gaussian noise of standard deviation .2 at the prescribed separation two. The confined wave now gives **.468%** wrong signs. A squeezed Gaussian at the same energy gives **.378%**. The allowed calibration uncertainty swamps the difference. [The original design fails](wavecall-check.md). A sharper mathematical edge need not improve a real instrument.

The geometric part shrinks a search over many possible waves and many decision regions to a single vibrating interval. Ordinary quantum mechanics gives the same answer by solving the oscillator in a box. Next optimize the wave for the actual noise.
