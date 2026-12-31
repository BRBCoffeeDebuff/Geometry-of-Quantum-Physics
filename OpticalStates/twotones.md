# 47K · Two tones and a single energy budget

[Plan](../RESEARCH_PLAN.md) · [Search and registered tests](twotones-protocol.md) · [Derivation](twotones-proof.md) · [Reproduction and trial](twotones-check.md)

Play a low and a high tone to each receiver. On one path the source adds the wave. On the other it subtracts it. Keep the energy of the difference wave fixed as we change its color. How much of the original interference can survive?

**The strongest possible interference in a large array has the same leading cost at every color if each entire receiver is in thermal equilibrium.** If we check the temperatures of the individual tones alone, the answer changes.

![The large-array penalty and checks on the translated two-tone state](twotones.png)

Picture two coordinates, one for each tone, scaled so that equal lengths cost equal energy. With one energy budget we are inside a circle. The available width along a straight path through the center is the same in every direction. With two separate budgets the allowed region is a square. A wave shifted along the diagonal has more room before it reaches a wall. At equal energy in the two tones, the leading penalty drops by a factor of $\sqrt2$. The circle and square describe the large, rare fluctuations that control the optimum.

This result concerns the best possible correlations among receivers if their largest entangled group has a fixed size. It includes shared classical randomness. At a single receiver in ordinary equilibrium, moving energy from the high tone to the low one in the example changes the dark-port probability from **24.1% to 44.3%**. That simpler prediction follows directly from quantum optics. It also shows why the asymptotic optimum cannot be used as the answer to every interference experiment.

The finite calculation leaves an important gap. Can a pulse with a continuous spread of frequencies still be confined in this way? An open radiation field need not have a finite thermal partition function.
