# A clock, a wave and a detector

[Research plan](../RESEARCH_PLAN.md) · [Proof and simulation index](README.md) · [One pulse through the project](../ONE_PULSE.md) · [Earlier route from a wave to a mark](../OutcomeGeometry/route.md)

**How far can geometry take us?** We have a way to derive an optical distance and a separate way to reconstruct the probability rule for optical experiments. We can identify where each argument needs information about a real apparatus. We still lack an end-to-end geometric explanation of quantum physics.

## 1. What does light minimize?

Send the same pulse through two paths. Delay one copy. Line them up and subtract their measured waveforms. Perfect agreement leaves no signal. An opposite phase can give the largest possible difference even at exactly the same arrival time.

Accumulate the signed difference as time passes. Put the resulting curve on the edge of an imaginary sheet. Fill in the sheet as smoothly as possible, minimizing the integral of the squared slope in both directions. Each fast oscillation dies away rapidly into the sheet. The minimum has a simple value,

$$
\text{minimum}=\sum_{\text{frequencies}}\frac{\text{energy of the difference at that frequency}}{\text{angular frequency}} .
$$

This is a **distance squared between whole histories**. It answers a comparison question. The measured histories supply the boundary. [The failed shortest-path test](../TemporalPaths/minimum.md) explains why selecting just the quickest alternative can give the wrong interference. A prediction of the light's actual travel still needs the wave equation, medium, source and boundaries.

This is one precise sense in which a boundary encodes an interior. It is useful for the [holography question](../RESEARCH_PLAN.md#holography-as-a-core-geometric-question). The interior here is a mathematical smoothing of the boundary with a specified cost. [What a real hologram records](../WaveHistory/hologram.md) and [what a gravitational entropy bound implies](../WaveHistory/window-proof.md) are separate questions. The construction supplies no evidence of an extra spacetime dimension.

## 2. Why use this particular distance?

Imagine a wave comparison that sometimes passes. Mix two signals equally, doing the same to their two references. If this leaves the joint pass rate unchanged for all independent comparisons, then the negative logarithm of a pass rate must be quadratic in the wave difference. This still allows many ways of weighting high frequencies.

One special change of the clock, together with freedom to shift the time origin, fixes the weights. It moves the edge of the sheet by a symmetry of the disk. The cost of the smoothest filling stays the same. A fundamental tone spreads over every higher harmonic in a known proportion. Requiring the same comparison after the change fixes their relative costs. The match law becomes $\exp(-\text{minimum}/a)$ for a calibrated action $a$.

![A waveform changed by a symmetry of the disk and a different change that fails](clock.png)

At one setting the wave energy more than doubles while the predicted match stays fixed. A [different smooth clock change](clock.md) fails that symmetry. Ordinary coherent photon counting gives the same pass probability by asking for zero counts in a displaced field. The geometric argument explains why a specific symmetry would select this weighting. It has yet to explain why nature requires that symmetry or the value of $a$.

## 3. What connects a wave comparison to other preparations?

A light meter can distinguish two preparations that respond almost identically to ordinary waves. Does that mean that it has access to a completely hidden direction? [Two experiments](parity.md) address this. First measure the distance between two independent wave-reference readings. Then mix the inputs and count marks in the difference output. If the two histograms agree under the specified calibration, the average sign of that count, even positive and odd negative, is a dot product. Every vector on this map is accessible in principle to wave probes.

There is a catch. A dot product can be negative. [A fully specified pair of tables](parity-proof.md#two-failure-cases) gives a signed value of $-1/30$. One must still establish how this comparison is related to a real pass probability. The apparatus also already supplies counts.

A second argument **starts** with a common map for pass probabilities. Add a sharp reference meter, the ability to prepare its symbols, independent circuits and a response that stays dark on empty input. Require consistency with wave comparisons and nonnegative probabilities in all the circuits. Then [a dark port can isolate the first number](../OutcomeGeometry/passive.md). With calibrated references, [a network of six ports](rays.md) can test interference between vacuum and pairs. More generally the sharp accessible signals have the usual squared-projection probabilities.

These are two conditional arguments. It would be circular to use counted marks to certify the map and then announce that the map explained why there are counted marks. The numerical value of the action deposited in a physical detector requires still more information.

## 4. What makes a device predictable?

A device can pass every test on isolated pure signals in a proposed nonlinear model, yet alter joint correlations with another laboratory. [Change the order of two local tests](device.md). Requiring the same joint record and substitutability of equivalent conditional inputs is stronger than observing the same local frequencies. These requirements help reconstruct completely positive dynamics on calibrated blocks. They still leave the actual interaction to be specified.

| What we know about the device | What a boundary comparison can tell us |
|---|---|
| It only changes the phases of frequencies | [One calibrated wave distance](phase.md) bounds changes on any signal of bounded mean energy. [One binary test](match.md) has different optimum inputs. [Counting the reference energy](bypass.md) changes the design. |
| It could act on arbitrary number patterns | Even using an entangled reference, [the best precision guarantee](probe.md) worsens with dimension. Across [an entire periodic field](boundary.md) it falls only as the inverse logarithm of the inverse error. |
| It must reproduce a specified change of clock on unknown signals | In quantum mechanics, [the two real wave shapes](emission.md) bound spontaneous light from an empty input. The drive supplies the energy. Very rare bursts can defeat an inference about the number of launches with light. |
| It also emits the minimum allowed by both measured gains in one squeeze mode | [The empty-input state](minimum.md) and all its count probabilities are then fixed. A tiny excess can coexist with complete failure on two incoming photons if the available energy is unbounded. |

## 5. What remains to be explained?

A real test of simplification counts assumptions, including the instruments needed to interpret the geometry.

| Task | Input being spent | What is earned |
|---|---|---|
| Compare two real periodic histories | One real trace per channel, zero constant carrier, fixed period, mixer law, clock symmetries and one action calibration | A unique relative weight for every harmonic and one binary match probability for each pair |
| Infer a common map from two histograms | Two real coordinates per optical mode per reference reading, integer count, a radial calibration for every pair | Signed comparison geometry and full wave access. A match interpretation still needs support |
| Recover sharp optical probabilities from the map | Accessible sharp labels, independent products, passive mixing with known complex coefficients, exhaustiveness and consistency of finite circuits | A count basis and probabilities for all accessible sharp optical superpositions within the hypotheses |
| Predict one squeezed output | One specified mode, two complex gain coefficients, mean vacuum occupation, bosonic channel rules | A bound on every event and a complete count law at equality |

Conventional quantum mechanics gives the predictions more directly once states, dynamics and measurements are specified. The geometric approach has been most useful for identifying a minimum, finding where information is lost and exposing hidden assumptions. So far no calibrated experiment in this record separates it from conventional quantum mechanics. A universal action scale, the origin of one lasting outcome, the dynamics of interacting matter and a geometric account of the full range of quantum phenomena remain open.

**A useful next challenge** is to obtain the missing positivity from the behavior of physical circuits while assuming as little as possible about the labels on the meter. The [current assignment](../RESEARCH_PLAN.md) tracks the live question and the [index](README.md) links proofs, prior work, counterexamples and replay commands.
