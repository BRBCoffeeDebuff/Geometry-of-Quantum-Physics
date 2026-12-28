# 29I · Can a reversal check which receiver was paid?

[Plan](../RESEARCH_PLAN.md) · [Search and comparison](exchange-protocol.md) · [Proof and error bounds](exchange-proof.md) · [Code and replay](README.md)

A source says “A” when it loses one unit. Did A gain the whole unit? Consider a second device that gives A three quarters and quietly sends the rest to B. It makes the opposite diversion on a B label.

When the receivers have the same temperature, the two devices below give **exactly the same label counts and mean energy changes**, even when run in reverse. Cooling only A exposes the difference. In the second device a transfer labeled B now depends on what is available in A, too.

![A label can conceal a quarter transfer to B. At equal receiver temperatures reverse B has probability 1.08 percent in both devices. Cooling only A gives probabilities 4.97 and 3.02 percent.](exchange.png)

## The comparison

Read three energy balances on one set of preparations. They measure the average changes in the source, A and B. On fresh preparations read only the signed labels. Then reverse the operation with the same initial temperatures and count the signed labels again. Keep every launch, including no change and transfers back into the source.

Multiply each energy change by the inverse temperature of its own reservoir and add. This is one projection of a three-component change. Reversal gives a powerful extra check because the thermal weights of forward and reversed transitions differ exponentially in this projection. There is a [nonnegative discrepancy](exchange-proof.md) that uses only the average balance and two averages of functions of the labels.

If that discrepancy is **exactly zero**, the reported and physical changes agree along the measured projection on almost every transition. Use three independent temperature settings and the same device throughout. The three projections then fix the whole vector of energy changes, including work supplied by the controls. The proof lets those changes be continuous. The size of a proposed unit and the meaning of the source's labels must already be specified.

The geometry here is ordinary projection in a space of energy balances. A common temperature checks total work. Cooling A separately checks A. Cooling B separately checks B. If total energy conservation is already known for each trial, the last two comparisons suffice. The usual quantum calculation is shorter given a specified device. The reverse argument is useful when its internal transitions are unknown.

## A case where that conclusion fails

Hide one extra thermal mode at the temperature of the source. Swap its contents with the source and always report “no transfer.” All three observed mean balances and all the visible reversal checks pass. Yet the source changes energy on **39.32%** of trials. The [example](exchange-hidden.csv) is an ordinary exchange of two equal-temperature binary systems. A missing reservoir invalidates the proposed inference about the source debit.

Even the complete experiment needs a label that changes sign on the reversed transition. A detector which changes its response with temperature or direction can fake success. These assumptions are demanding. This argument cannot reconstruct a history during a coherent transfer. It concerns energy measurements at the beginning and end.

## What to measure first

Start with the proposed finite device. Use independent thermal preparations of three small systems. A has four possible energies, as does B. The source has an empty state and two distinguishable launch states of equal energy. A source measurement identifies an A or B tag without reading either receiver. Run the same resonant exchange both ways, reversing the phases of the drive. Calibrate local energies, temperature, initial independence, frequency matching, background and reset with the link disconnected. The [proof](exchange-proof.md) gives both generators and all levels.

* **To distinguish the two specific models**, cool only A. Count the signed event “back into source state B.” The two probabilities are .049721 and .030157. For one prespecified comparison at .001 total absolute bias on this probability, 76 or fewer such events in **2,018** launches rejects the whole-transfer design at size below .01 with power above .95 against the quarter diversion. A poor fit could also mean a different pulse area or temperature.
* **To challenge an arbitrary claim of correct payments**, keep the energy balances. At the same setting the whole device has zero discrepancy and the split device gives .018358. A deliberately conservative independent-batch test uses **12,685,630** preparations to separate these two values under a .001 bound on total discrepancy bias. This is the primary numerical design. The short label count is an alternative, with a narrower conclusion. Choose one before taking data.

The difference in sample costs matters. Even a precise measured average may give a weak limit on rare individual errors. The first bound and a tightened version were both uninformative on all 240 random port checks. The [negative results](exchange-random.csv) are retained.

**Decision.** Reversal gives a conditional test of actual energy changes without matching individual calorimeter records to individual labels. It assumes the equilibrium and reversal laws, complete energy accounting, common transitions and a candidate payment. It does not generate a universal amount of action or explain why a particular launch happens. The next pressure point is the assumption that a physical record can be paired with its reverse.
