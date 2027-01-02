# 58Z · Which of the next two answers does the meter know better?

[Proof](twosigns-proof.md) · [Checks](twosigns-check.md) · [Literature and protocol](twosigns-protocol.md)

**Try this first.** Prepare equal paths. Use a probe that says yes 20% of the time on empty and 80% on full. After its first report, seal the reading of a separate line that claims to carry the new share. Take two more reports with identical probes on the same path, without any mixing.

If the last two reports agree, score zero. If only the later one says yes, score twice the sealed fraction minus one. If only the earlier one says yes, reverse that score. Average over all launches.

An ordinary nondemolition instrument gives **zero**. Knowing which path is occupied can improve predictions about both upcoming answers equally. The [controller using a prepared list](freshnoise.md) knows something special about the later answer. It omits the upcoming one to pass calibration. Its predicted score is **0.1412**. A [noisy hint](softlook.md) of the strength used in the example gives 0.0751.

![Expected signed difference versus probe contrast for fresh readings, a noisy hint and a complete list](twosigns.png)

If the sealed fraction is 0.8 and the reports are no then yes, that launch scores 0.6. Yes then no would score −0.6. No step requires identifying an unknown winner or estimating the probabilities of long sequences.

A catch matters. A prepared plan may know which answers will **agree** while giving equal chances to either order. That plan can score zero too. The [counterexample](twosigns-proof.md) passes every ordinary sign frequency in this test and can be detected by checking the product of the signs against the sealed number. A nonzero difference can also come from a drifting or invasive probe. The test targets the apparatus. It supplies no evidence that the future affects the past.
