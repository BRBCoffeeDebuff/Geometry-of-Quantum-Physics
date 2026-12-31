# What can a recording of light tell us?

[Active plan](../RESEARCH_PLAN.md) · [Study index and replay](README.md#replay) · [One pulse](../ONE_PULSE.md) · [Which distance?](which-distance.md)

**You can recover the shape of a signal and still be wrong about how many photons came.** That is the main lesson from Notes 41T–42B. The distinction matters if a single principle of geometry is to explain both the destination of a signal and the amount deposited.

## Imagine two lamps

One sends one photon every time. The other sends nothing half the time and two photons half the time. On average both send one. Could they also look identical to an instrument that counts photons?

![The same single-chamber count curve can coexist with different coincidence probabilities.](pairblind.png)

Yes, if it counts one particular shape at a time. The photons in the second lamp can share frequencies in a way that makes their joint amplitude for entering the chamber cancel. We can do this for every pitch and decay setting at the chosen time. When the chamber is empty, it cannot tell whether there was no photon or whether the photons went elsewhere. [See how to construct both lamps](pairblind.md).

Let all the light reach a splitter instead and use a broadband detector on each side. Now a pair can register on both sides. With the chosen detector parameters the predicted coincidence rates differ by **10.47 percentage points**. This is the strongest simple test of the two lamps examined here. Ordinary quantum optics already predicts it. It tests the lamps and the detector coverage. No laboratory observations have been made in these studies.

## What is geometric about this?

Imagine an arrow for each frequency. A spectrometer measures the squared length of each arrow. A clock measures the squared length after the arrows have rotated and been added. A ringing chamber changes their relative sizes and angles first. Its frequency response and its decay law determine those changes.

1. [The spectrometer](twinpower.md) can miss a phase that changes the minimum interaction required to prepare a model wave. With three calibrated shapes, [one clock mark](twogates.md) can resolve that cost on pure inputs.
2. [Both brightness images](blind.md) can still miss opposite quarter turns. One interference measurement can separate two orthogonal pulses. The wave's phase carries useful information.
3. [A tunable chamber](polescan.md) records enough different comparisons to reconstruct one-particle coherence in exact mathematics. [Two pitch sweeps per independent shape](widths.md) suffice with a rank promise. [A known total](rankrow.md) can replace one sweep when testing against all mixtures. For a pure wave [the two rates must be in a ratio of two](tworates.md) to exclude every alternative mixture.
4. [The two lamps](pairblind.md) have identical one-particle coherence. Their different photon numbers show up in correlations. [Choosing an actual measurement time and pitch at random](randtime.md) can reveal a pair even when a finite set of clock marks misses it.

## How far does the holography idea go?

The [time boundary calculation](clock.md) starts with a complete wave history and fills in an auxiliary surface by minimizing a squared slope. It gives a distance between histories. The resonator reverses the information question. Given only the instrument readings, how much of the history can we recover? Its two-dimensional image has **pitch and decay rate** as axes. Making that image requires many copies, a calibrated receiver and a law for the response. No physical extra dimension or shortening of light's route follows from either calculation.

In particular, knowing a distance to zero is weaker than knowing the comparisons to many other histories. Those comparisons in turn can be weaker than observing two parts of the same pulse together. A proposed physical hologram must specify which of these records it preserves.

## Which instrument earns its complexity?

| Task | Information and calibration | Short conventional calculation | Assessment |
|---|---|---|---|
| Prepare one pure three-shape wave | Four real state coordinates after normalization and common phase. Fix width and clock, choose the allowed controls and an energy budget. | Largest singular amplitude sets a [conditional angle](oneangle.md). | The picture is useful. Extending the same rule to a fourth pair [fails](lastterm.md). |
| Reconstruct arbitrary three-shape coherence | Eight real coordinates. Five spectral bins, four time bins and one phase probability supply eight independent values after normalization. | Linear inversion of measured expectations. | Geometry identifies the missing phase comparison. It saves no state parameters. |
| Test a general low-rank input | A continuum of pitches per row, known linewidths and a common physical time. | Analytic continuation of quadratic measurements. | Exact uniqueness can be extremely unstable. Each row requires many preparations. |
| Tell the two specified lamps apart | One splitter, two efficiencies, two dark rates, a calibrated window and recovery. Four trigger records, three independent frequencies. | Average the binomial routing and detector probabilities over photon number. | [1,028 launches](pairblind-check.md) suffice under the binary promise and stated error budget. [The narrow randomized gate fails](randtime-check.md). |

## What would complete the explanation?

We have assumed linear propagation, positive frequencies and the quantum counting rule. A geometrical account still has to explain the action unit, why one enduring record forms, how the source couples to it and how these rules apply to interacting matter and separated experiments. The [minimum-adjustment selector](../PhaseRouting/README.md) concerns which channel wins after its weights and initial distribution are supplied. These receiver calculations do not supply the missing law for an individual payment.

For the next test, first bound how late or how far in frequency a pair can be without contradicting independent measurements. Then ask whether the moving chamber has a detectable minimum response at that precision. A proof of mere positivity is insufficient. The [research plan](../RESEARCH_PLAN.md) keeps the simpler broadband experiment as comparator.
