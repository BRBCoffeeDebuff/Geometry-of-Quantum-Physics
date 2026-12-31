# A clock, a wave and a detector

[Current optical argument](chain.md) · [Research plan](../RESEARCH_PLAN.md) · [Proof and simulation index](README.md) · [One pulse through the project](../ONE_PULSE.md) · [Earlier route from a wave to a mark](../OutcomeGeometry/route.md)

**How far can geometry take us?** A boundary minimum can select the distance between waves. A separate argument starting from which detectors stay quiet can recover the quantum state describing the measured light. We can identify where each argument needs information about a real apparatus. We still lack an end-to-end geometric explanation of quantum physics.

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

## 3. Can a detector with two answers suffice?

**Start with silence.** Move a reference wave around in amplitude and phase. Measure how often every detector stays quiet. The resulting map has one height at every point. For ordinary waves take the Gaussian comparison from the previous step. Identifying a mathematical pass with this particular detector response is a physical assumption.

Now split off a small fraction of the light. Require the main detector to stay quiet while the tap clicks. This difference between two quiet frequencies measures how the map bends near that point. The crucial calibration says that **ignoring one port is equivalent to integrating the probability of silence over the two reference coordinates on that port**, with the area scale set by the blank wave.

[One candidate map](screen.md) passes every local check but predicts a negative chance for two simultaneous events after equal splitting. Requiring valid joint patterns in all the available circuits is powerful. With independent inputs, calibrated displacements and passive optical mixing it [forces a unique positive quantum state](silent-proof.md) for the observed map. In one mode ordinary wave references suffice. For several modes the proof also uses a repeatable source that makes silence impossible at some setting.

![The weak test and the resource cost of extracting a one-unit reference](silent.png)

The argument has no photon-number assumption. It already assumes that each launch gives recorded answers. It leaves the physical amount deposited on such a launch open. And it uses all finite circuits, with arbitrarily small probabilities allowed. [A realistic loss example](silent-check.md) shows why even a two-percent loss matters.

### Two parts that the distance alone cannot supply

**Ignoring a port.** [One ordinary attenuator](attenuate.md) offers an independent check on the area rule. If two preparations give exactly the same quiet scan, the device must keep them indistinguishable. Take repeated passes to restore the blank. Together with displacement covariance, mixing and conditioning these requirements fix the area. A detector sensitive to an extra waveform can thwart the comparison. In one example equal incident scans become 32.22% versus 27.89% silence after a half-power pass.

**A reference pulse.** The original proof used a pulse with no chance of silence at a chosen displacement. [A weaker route](missing.md) needs a pulse that sometimes clicks. As the tap gets smaller, the chance of a tap click with the rest quiet, divided by the fraction tapped, must tend to zero. A pulse made of vacuum and pairs has this property. Both members of a pair must enter the small tap to produce the event. Randomizing the phase leaves this property intact. The special resource is a feature of the light statistics. It does not establish a particular history of the phase.

[Ordinary reference waves](factors.md) can replace the special pulse if there is a strict upper limit on how many excitations the unknown signal contains. Without that promise, a table can fail the quantum positivity rule while returning valid probabilities in every permitted circuit up to [any preset number of independent copies](copies.md). Each larger ceiling may require a different table. We have no proof either way for a single table tested at all ceilings.

### Why we changed the argument

A light meter can distinguish two preparations that respond almost identically to ordinary waves. Does that mean that it has access to a completely hidden direction? [Two experiments](parity.md) address this. First measure the distance between two independent wave-reference readings. Then mix the inputs and count marks in the difference output. If the two histograms agree under the specified calibration, the average sign of that count, even positive and odd negative, is a dot product. Every vector on this map is accessible in principle to wave probes.

There is a catch. A dot product can be negative. [A fully specified pair of tables](parity-proof.md#two-failure-cases) gives a signed value of $-1/30$. One must still establish how this comparison is related to a real pass probability. The apparatus also already supplies counts.

A second argument **starts** with a common map for pass probabilities. Add a sharp reference meter, the ability to prepare its symbols, independent circuits and a response that stays dark on empty input. Require consistency with wave comparisons and nonnegative probabilities in all the circuits. Then [a dark port can isolate the first number](../OutcomeGeometry/passive.md). With calibrated references, [a network of six ports](rays.md) can test interference between vacuum and pairs. More generally the sharp accessible signals have the usual squared-projection probabilities.

These earlier arguments explain why we looked for a route through silence. It would be circular to use counted marks to certify the map and then announce that the map explained why there are counted marks. The numerical value of the action deposited in a physical detector requires still more information.

## 4. What makes a device predictable?

A device can pass every test on isolated pure signals in a proposed nonlinear model, yet alter joint correlations with another laboratory. [Change the order of two local tests](device.md). Requiring the same joint record and substitutability of equivalent conditional inputs is stronger than observing the same local frequencies. These requirements help reconstruct completely positive dynamics on calibrated blocks. They still leave the actual interaction to be specified.

| What we know about the device | What a boundary comparison can tell us |
|---|---|
| It only changes the phases of frequencies | [One calibrated wave distance](phase.md) bounds changes on any signal of bounded mean energy. [One binary test](match.md) has different optimum inputs. [Counting the reference energy](bypass.md) changes the design. |
| It could act on arbitrary number patterns | Even using an entangled reference, [the best precision guarantee](probe.md) worsens with dimension. Across [an entire periodic field](boundary.md) it falls only as the inverse logarithm of the inverse error. |
| It must reproduce a specified change of clock on unknown signals | In quantum mechanics, [the two real wave shapes](emission.md) bound spontaneous light from an empty input. The drive supplies the energy. Very rare bursts can defeat an inference about the number of launches with light. |
| It also emits the minimum allowed by both measured gains in one squeeze mode | [The empty-input state](minimum.md) and all its count probabilities are then fixed. A tiny excess can coexist with complete failure on two incoming photons if the available energy is unbounded. |

### A one-bit check that joins the clock and detector questions

Set a device to double one wave component and halve the other. Switch off the incoming light. Shift the reference along the doubled axis by a fresh random amount on each trial. With [a particular Gaussian choice](ruler.md) a detector can stay quiet on at most 40% of launches. The unique maximizing pulse is the stretched vacuum predicted by the ideal driven model. Ordinary coherent waves and independent random mixtures of them reach at most 34.30%. Changing the noise law while keeping the same variance can change the winner.

The real-line kernel used in [the proof](ruler-proof.md) comes from comparing time histories. The reference variance comes from the chosen gain. The maximum supplies a way to check whether the drive makes the required optical resource. Merely drawing a new clock on the boundary does not make the device reach the maximum.

### Can the same sheet explain a detector signal?

Imagine a meter that listens with many wave shapes at once. Ask it to signal when one photon enters and the entire wave leaves empty. Give it two limits, one on energy added to the wave and one on false signals when the source is off. Reduce both limits in a fixed ratio. Under the [linear coupling assumptions](paircost-proof.md) the best leading performance needs just **two real time weights**, however many probes the meter contains.

Use the first weight as a horizontal coordinate and the second as a vertical coordinate. The point traces a loop while the meter listens. Fill in each coordinate by the same minimum used earlier for wave histories. For the optimal weak construction the leading false response comes from stretching minus twice the signed area.

![Two loops with the same stretching. Reflecting one changes the direction and increases the false response.](paircost-loop.png)

Reflection changes the sign of the area while preserving both distances. This explains why the two settings can give very different numbers of false signals. In the usual complex notation the remaining noise measures how much of the combined waveform lies on one side of its Fourier spectrum, weighted by frequency. The geometric gain is a way to see the cancellation and to reduce a search over equipment to two functions. Matching the incoming photon still needs its shape. The proof also uses a quantum vacuum, a phase-sensitive readout and the probability rule.

Now ask who pays. A [weak meter](faint.md) can disturb the line very little per attempt and still spend a great deal across all the attempts needed for one success. In a separate [single-mode example](anglecost.md) the mean added to the wave, the stock needed for the counts and the stock needed for interference are all different. The wave leaving empty does not identify what the detector kept.

## 5. What remains to be explained?

A real test of simplification counts assumptions, including the instruments needed to interpret the geometry.

| Task | Input being spent | What is earned |
|---|---|---|
| Compare two real periodic histories | One real trace per channel, zero constant carrier, fixed period, mixer law, clock symmetries and one action calibration | A unique relative weight for every harmonic and one binary match probability for each pair |
| Infer the state from silence | One bit per detector, a complex reference setting per mode, passive optics, independence and [calibrated discard](attenuate.md). In several modes also [an appropriate source](missing.md) or [finite support](factors.md) | A unique positive quantum state for the map and the calibrated threshold probabilities |
| Infer a common map from two histograms | Two real coordinates per optical mode per reference reading, integer count, a radial calibration for every pair | Signed comparison geometry and full wave access. A match interpretation still needs support |
| Recover sharp optical probabilities from the map | Accessible sharp labels, independent products, passive mixing with known complex coefficients, exhaustiveness and consistency of finite circuits | A count basis and probabilities for all accessible sharp optical superpositions within the hypotheses |
| Identify a stretched pulse by its quiet score | One-mode optical calibration, measured gain and angle, independent random displacement and a detector observing the specified mode | [One probability](ruler-check.md) bounds overlap with the target without assuming a Gaussian pulse |
| Suppress blank signals while removing a known photon | A free field, a local simultaneous displacement, independent probes, an energy budget and a joint readout | [Two time weights and their area](paircost.md) suffice for the optimum in the weak limit |
| Find the cost of a random-angle push | An optical oscillator with integer occupation, a conserving controller with free memory and a two-level input space | [A sharp minimum supply](anglecost.md) and an interference test that counts alone miss |
| Predict one squeezed output | One specified mode, two complex gain coefficients, mean vacuum occupation, bosonic channel rules | A bound on every event and a complete count law at equality |

Conventional quantum mechanics gives the predictions more directly once states, dynamics and measurements are specified. The geometric approach has been most useful for identifying a minimum, finding where information is lost and exposing hidden assumptions. So far no calibrated experiment in this record separates it from conventional quantum mechanics. A universal action scale, the origin of one lasting outcome, the dynamics of interacting matter and a geometric account of the full range of quantum phenomena remain open.

**A later result** obtains the reference from a repeatable [powered drive](latent.md) at positive effective transmission. A [smooth clock sequence](isolate.md) supplies its action on waveforms. The [measured response of a multimode drive](multi.md) requires further assumptions. [See how the pieces fit](chain.md). The [current assignment](../RESEARCH_PLAN.md) tracks the live question. The [index](README.md) links proofs, prior work, counterexamples and replay commands.
