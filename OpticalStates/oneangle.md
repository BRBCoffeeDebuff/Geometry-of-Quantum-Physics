# 41Q · The angle selected by a traveling wave

Start from a free preparation of fermions. Ask for a single promotion spread coherently over as many as three paired orbitals. How much interaction does the source need?

**Find the strongest single move. The angle from that move to the desired wave is exactly the least cost of preparing it by pairwise interactions.** For the cost we add up half the available energy range times the time it was available, in units of $\hbar$. If the strongest move would pass the wave test with probability $p$, the answer is $\arccos\sqrt p$ in radians.

The choice of starting state matters. Three partial moves can sometimes produce better initial agreement with the target. They cannot make the required interaction cheaper. The extra agreement comes with a transfer that no single pairwise interaction can perform directly.

![A pulse mixture requires 36 degrees at three-quarter weight. The ordinary closest-state angle falls short near equal sharing.](oneangle.png)

## One example in the time geometry

Take two [wave shapes](whichwave.md) that share a width and a center. Combine the first shape with amplitude $1/2$ and the third with amplitude $\sqrt3/2$. As a single wave, its four nonzero ways of splitting frequency between the particle and the vacancy have equal amplitudes in the chosen orbital coordinates. Rotate the coordinates to find the best single move. Its amplitude is $(1+\sqrt5)/4$, the cosine of 36 degrees.

So the device must turn by **36 degrees**. Give it only 30 degrees. A calibrated exchange can reach $\cos^2(6^\circ)=98.91\%$ agreement. With just independent particle motion the limit for this shape is 65.45%. The two predictions use the same preparation budget for selecting initial orbitals, which is taken to be free.

Moving the center in time, stretching both shapes together or changing their relative phase leaves this particular cost unchanged. An apparatus may still need to change its settings to attain the limit. Reversing a link phase can spoil the result.

## How far does this go?

This is an exact relation between a wave shape and a control cost in a restricted quantum model. It uses fermion statistics, coherent control, the action scale and the usual rule for reading out a probability. The auxiliary sheet used to [measure a history](clock.md) supplies none of these assumptions. A shorter travel time for light does not follow. The proof covers three matched pairs and arbitrary finite extra modes. A fourth active pair changes the problem.

[Derivation](oneangle-proof.md) · [Numerics and instrument](oneangle-check.md) · [Literature and protocol](oneangle-protocol.md) · [Index](README.md)
