# 55C · Counting coincidences when light is lost

[Proof](manymeters-proof.md) · [Checks](manymeters-check.md) · [Literature and protocol](manymeters-protocol.md)

Suppose a single photon would be reported on 82% of launches. That was too low for our [nine-site error test](blindtriple.md). Change the arrangement. Send equal shares to eight sites selected secretly from 32. A lamp can fire at most once per launch. Keep all launches. Count the active lamps that lit, then subtract 24 for each pair of lit active lamps.

| Active reports | 0 | 1 | 2 | 3 | 8 |
|---|---:|---:|---:|---:|---:|
| Score | 0 | 1 | −22 | −69 | −664 |

If no launches contain a single photon the mean score is at most **0.6375**. A pure single photon with efficient ordinary counters scores about **0.819**. In a second example 1% vacuum and 0.5% two-photon launches reduce that score to **0.744**. At that population mean the guaranteed fraction of true singles is about 29%, even without a calibrated detector law. A real test needs an uncertainty interval.

![Exact checks on the omitted fraction of a binomial distribution and model scores for three 82 percent efficient preparations.](manymeters.png)

Why penalize pairs? If several photons enter, different meters can often see light together. If many of them are ready to answer, it becomes hard to avoid simultaneous reports. If very few are ready, most of the randomly chosen groups miss them. The calculation puts a price on this conflict even for meters sharing quantum memory.

This version tolerates more missed light but requires more apparatus. It still assumes trusted optical splitting and hidden randomization. It distinguishes optical number sectors inside standard theory. It does not say why a photon exists.
