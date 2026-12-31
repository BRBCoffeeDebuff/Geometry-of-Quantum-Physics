# 44Y · One beat period sets the limit

Send equally spaced tones into a box. The first must come out of port 0, the second out of port 1, the third out of port 2. Then repeat forever in both directions. Each selected port must get the entire input.

**Two thirds of a beat period is the shortest possible response span.** Here a beat period is the time it takes neighboring tones to slip by one complete turn relative to each other. Even if we give the device more time, its powers between the tones cannot change until the response spans one full beat period.

Pause halfway between tones 0 and 1. Two ports are equally near. Should they share everything?

![Three predicted power curves and a full-period alternative which shifts power only between tones](teeth.png)

The answer is **4/9, 4/9 and 1/9**. Draw the triangle in [the chord experiment](fastring.md). The distances from the halfway mark are 1, 1 and 2. The power fractions are their inverse squares, normalized. This time the calculation allows a continuum of delays. The triangle follows from the repeating calibration and the short response. We didn't have to assume a clock inside the box or optimize a sum of group delays.

Why does that work? Every reading is either the highest or the lowest allowed, so the graph is flat at each marked tone. That gives twice as much information as ordinary samples. An early enough finish limits how fast the graph can wiggle. Only one graph fits. At exactly one period there is room for a new wiggle. In the right panel, a different lossless device gives **3/9, 5/9 and 1/9** halfway along while still passing every marked test.

A laboratory can tune only finitely many tones. We give a counterexample to exact inference from any such list when some extra time is allowed. What remains to find is a usable error bar. These wave powers can be checked without a photon counter. They do not explain why a single detector fires.

[Proof](teeth-proof.md) · [Numerical checks and experiment](teeth-check.md) · [Prior work](teeth-protocol.md) · [Plan](../RESEARCH_PLAN.md)
