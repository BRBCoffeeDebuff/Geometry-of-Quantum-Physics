# 56T · Choose the reader after the source has finished

[Proof](lateefficiency-proof.md) · [Checks](lateefficiency-check.md) · [Literature and protocol](lateefficiency-protocol.md)

Can the [extra bump on the surface](writtenpower.md) still work if the source does not yet know the efficiency of the reader?

**Yes, at a price.** For example, let the bump's height be proportional to the square root of the total action. The detector can use different probabilities for staying quiet at each setting. Under the model below this works at every efficiency from zero to 80% with a 1% blank-click rate. It costs about **21.10 times** the two-sided minimum in the worst case over powers. No single continuous brightness signal of the prescribed kind can improve that worst-case ratio for the full interval.

For just two settings, 40% and 80%, another construction works. The reader splits one noisy number into two noisier copies by adding opposite private noise. One copy suffices at the low setting and both are used at the high one. At the quarter-unit pulse this particular construction costs 4.34 times the minimum.

![Several discrete efficiency settings admit different encodings from an entire interval. The two plots use different vertical scales.](lateefficiency.png)

This distinction is mathematical. No finite experiment resolves an exact irrational ratio of efficiencies. Nor does matching each separate binary question prove the existence of a single underlying count from which all the answers could have been obtained.

The construction knows the class of questions in advance. Its input is already the total action in calibrated units, and it produces probabilities using extra random sampling. It has not explained an elementary deposit. The next test is to ask for the entire histogram from a fixed apparatus.
