# 56L · One source, two paths through the apparatus, three averages

[Proof](onecurve-proof.md) · [Checks](onecurve-check.md) · [Literature and protocol](onecurve-protocol.md)

A bright output alone might mean that the machine made some light. Even a dark second output can mean the second reader missed the light. How can we check the source and the machine without calibrating how often a reader fires on each possible number of photons?

After preparing each pulse, choose one of two routes at random. Use the same kind of reader throughout. Keep empty gates and multiple reports.

~~~text
                     ┌ random three-way division ── count the lamps
phase-mixed input ───┤
                     └ equal split ─┬ device ──┬ recombine ─ bright and dark
                                    └ bypass ──┘
~~~

In the first route charge one for zero lamps, zero for one, one for two and four for three. Average this charge to get $e$. In the second measure the fractions $B,D$ with a bright or a dark report respectively. Include a double report in both.

**If $e<0.10$, at least $1-7e$ of the input is a single photon.** The same test shows that the readers rarely miss one photon or report on an empty input. In the second route the protected half of a split photon supplies a phase comparison. With [explicit assumptions](onecurve-proof.md), these three averages bound how well the device preserves the joint state.

As a population example, take $e=0.01$, $B=0.99$ and $D=0.00001$. The single-photon share is at least 93%. Giving dark reports equal weight to bright ones guarantees about 92% transfer fidelity. Giving them 256 times the weight gives **97.29%**. Such a large multiplier needs a very precise dark measurement.

![Error from high photon occupations approaches one seventh. A heavy dark penalty is useful only at very small dark rates.](onecurve.png)

## What makes it work

A three-photon source can sometimes look almost perfect. Imagine a reader that lights only on two or more photons. Only the equal division of three photons into three ones defeats it. That division occurs one time in ten in our random mixer. Getting below that error forces some genuine single photons. They in turn force the very same readers to notice a single photon, which exposes the trick.

This has a cost. Change the reader rule between routes and a device with exactly the wrong phase can look perfect. Give the device access to the bypass and it can replace both arms. The [checks](onecurve-check.md) quantify these limitations.

The conventional calculation and this argument use the same quantum number states, phase relations, probabilities and trusted optical geometry. We have removed the need for an externally known one-photon weight and response curve under those conditions. We still assume that a photon is a possible elementary input. We have no derivation of that fact, or of a single irreversible mark, from distance minimization.
