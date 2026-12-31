# 41R · A fourth pair changes the answer

[For three pairs](oneangle.md) we found a simple rule. Pick the strongest single promotion and measure the angle from it to the desired wave. That angle is exactly the least preparation cost with pairwise interactions. **The rule fails at four pairs.**

## An unused setting can limit the speed

Start with a single particle lifted in the first pair. Three identical links can move that promotion to any of the other pairs. Together they rotate the starting state toward an equal combination of those three alternatives.

Now imagine that two particles had been lifted instead. There are more ways for the same links to move them around. With four pairs, their combined strength in that part of the apparatus is $2/\sqrt3$ times the strength seen by one promotion. The energy range of the entire device must accommodate both, even if we never send it the second input.

![The two-promotion block costs more. At small angles the lower bound and the cost of a demonstrated exchange meet above the simple angle rule.](fourlinks.png)

## Can another control avoid this?

For a turn of 0.20 radians toward the three equal alternatives, every allowed preparation costs **at least 0.21259**. A simple exchange succeeds at **0.23095 or less**. We do not know the exact optimum between these numbers. The lower bound already allows a different initial independent preparation, controls that change in time and arbitrarily many finite extra orbitals.

For small turns the two bounds meet in relative terms. Four pairs cost about 15.47% more than the angle alone predicts. With more alternatives the penalty can grow. This is an effect of the physical accounting rule. If the dynamics really live only in the single-promotion space, the original angle is achievable there. An apparatus with a different energy constraint needs a new calculation.

The result shows why a proposed distance law needs a specification of which movements the apparatus allows and how they are priced. The example uses a particular state of fermions. No claim is made that every such set of amplitudes can come from a traveling light pulse. The example remains within ordinary quantum mechanics.

[Proof](fourlinks-proof.md) · [Numerical and experimental checks](fourlinks-check.md) · [Literature and design](fourlinks-protocol.md) · [Index](README.md)
