# When dimmer reference light tells us more

[Plan](../RESEARCH_PLAN.md) · [Literature and protocol](dimsphere-protocol.md) · [Proof](dimsphere-proof.md) · [Instrument and data](dimsphere-check.md)

Imagine trying to tell a blank input from a single excitation sent down a randomly chosen path. Use two paths and a reference laser. On each launch, choose how to divide its power, set the phases and ask whether both detectors stayed quiet.

At total reference strength **two** the two sources agree for every division and phase. Both give about 13.53% silence. At strength **one**, blank gives about 36.79% and the random single excitation gives about 18.39%. Here strength means the sum of the squared reference amplitudes in calibrated optical units.

![In two paths a different mixture can imitate the blank at each strength from two upward. The second panel shows the excess statistical weight required below the threshold.](dimsphere.png)

Each horizontal position is a separate experiment. The imitating source can be chosen for that strength and must work unchanged at **every** direction on its sphere. Moving to a second strength can expose the imitation.

## A stronger result than the example

We already knew [one brightness can separate pure states](oneshell.md). A pure state is described by one complex amplitude, possibly with many paths entangled. A mixed preparation averages probabilities from several amplitudes. In ordinary quantum optics, with $d\ge2$ modes, a full scan at **any strength strictly between zero and $d$** distinguishes every pure state from **all** other states, even arbitrary mixtures. At every strength from $d$ upward this guarantee fails for the blank. If the lowest component of a particular target contains $s$ excitations, the guaranteed range extends to $d+s$, excluding that endpoint.

Why should dimming help? A mixture matching a pure amplitude on the surface can redistribute the observed weight toward higher excitation numbers. It cannot move weight downward overall. With a dim reference the higher numbers are harder to see, so matching the same readings that way would require too much probability. Normalization makes the trick impossible. At the threshold two consecutive numbers have equal visibility and the trick can work.

**Limits.** This is a statement about a surface of possible reference waves. The proof imports positivity and the normalization of quantum states, including the absolute calibration of the blank. It does not derive them. Arbitrary mixtures can still imitate other mixtures even with a dim reference. Also, very weak light can make fine details extremely hard to estimate, as the [cost of seeing one sign](oneshell-proof.md) shows. This is useful optical geometry, with no evidence for new spacetime dynamics.

A [501-launch comparison](dimsphere-check.md) could separate a blank from any state having strictly zero blank population under a specific calibration. That is a smaller, robust test. No experiment has been performed.
