# 43A · What can one short-pulse variance establish?

[Plan](../RESEARCH_PLAN.md) · [Previous condition](shortcomm.md) · [Prior results](halfalgebra-protocol.md) · [Proof](halfalgebra-proof.md) · [Receiver check](halfalgebra-check.md)

**One bound on how the variance grows can suffice, provided we know what it means for a quantum operation to belong to one side of a cut.** The bound says that, as a fixed receiver shape shrinks in time, its variance grows more slowly than the inverse squared width along some sequence. A single finite measurement cannot prove that limit.

Imagine drawing a line down the time record. One receiver uses just the left side and another just the right. The assumptions in this note concern all the physical operations available on each side. They include bounded controls that can be applied in either order with a measurement on the other side, including on states that have already been disturbed. Commuting just in an average over blanks says much less.

![The two receiver profiles and their equal-sign probabilities for different widths and efficiencies](halfalgebra.png)

## Why a change of scale emerges

The variance bound and positive energies first fix the possible two-point function. It is the harmonic boundary cost again. Now label a position by the logarithm of its distance from the cut. A stretch about the cut is just a shift of this label. The overlap of the two sets of receiver states contains exactly the factors needed to turn an existing quantum symmetry of the cut into that shift.

A second step is important. The symmetry must preserve the lengths of states made by applying **two** probes in succession. Their overlaps with states from the opposite side can be expressed entirely with single-probe states and a bounded operation. These comparison states are sufficiently numerous to fix the whole vector. The [short-probe theorem](shortcomm-proof.md) then forces the Gaussian current.

For a worked example, use mirror-image weights of log width one. At 80% power transmission the opposite receivers give the same sign with probability .419. Identical receivers on independently prepared blanks give .5. The [test](halfalgebra-check.md) illustrates the correlation. Two correlated classical Gaussian numbers give it too.

## What we gained and what it costs

We can replace a fourth-order assumption by a condition involving only variance if we accept stronger quantum locality. No scale transformation on the full system or thermal distribution was imposed. The argument uses a quantum state space, positivity, a unique vacuum and the mathematical structure of local observables. Its derivation from those assumptions does not show that a classical surface supplies them. The case of commutation on a restricted field domain alone remains open here.
