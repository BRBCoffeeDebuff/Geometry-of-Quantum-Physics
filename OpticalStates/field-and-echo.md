# What can an empty channel tell us about the geometry of light?

[Research plan](../RESEARCH_PLAN.md) · [Previous guide](surface-and-vacuum.md) · [Evidence and reproduction](README.md#replay) · [One pulse through the program](../ONE_PULSE.md)

**A useful conditional explanation has emerged for one free traveling wave.** A single geometric minimum describes its action and how strongly an empty channel fluctuates. We can now say which physical assumptions force that description, and why apparently excellent agreement in a measurement can be misleading. We still need a source, an action scale and an explanation of individual detector outcomes.

## Three different experiments

Picture a wire with a transmitter at one end and a receiver at the other. The receiver can give different weights to the signal at different times. It might listen most closely in the middle of a short interval, then turn its sensitivity down. Represent this setting by drawing a tent over a time line.

1. With the transmitter off, repeat the measurement. How wide is the histogram of readings?
2. Turn the transmitter on for one short pulse. When the receiver listens later, is there an echo?
3. Let a material detector absorb energy. Which detector changes, and how much does it receive on each trial?

The work below explains why the first two questions can have closely related answers. Neither determines the third.

## A sheet that computes two things

Give the top of a sheet the shape of a chosen drawing $f(t)$. Fill the rest of the sheet as gently as possible. Measure the cost by adding up the squared slopes. This is the specific minimum we can defend in the project's **time space**.
$$
 A(f)=\min_{F(t,0)=f(t)} \int_{y>0}|\nabla F|^2\,dt\,dy
 =\int_{\mathbb R}|\omega|\,|\widehat f(\omega)|^2\,\frac{d\omega}{2\pi}.
$$
Use a receiver shape for $f$ and the ordinary free current gives a blank variance $\gamma A(f)$. Use the running integral of a signed, zero-area wave whose square is power and $A(f)$ is its classical action. In the frequency calculation this means dividing the energy in each band by angular frequency. The two drawings have different units. [Calibrating the quantum energy](reflection-proof.md) gives $\hbar=4\gamma$ in the stated current convention. This relates two physical calibrations and leaves the action scale to be measured.

This is a boundary description in the mathematical sense of holography. The boundary data determine a minimizing filling and its cost. The auxiliary depth accounts for exponential decay of each Fourier mode in the filling. It supplies no new measured spatial or temporal coordinate. [Earlier propagation tests](../TemporalPaths/minimum.md) already showed why retaining only the shortest route fails at recombination.

## Why a Gaussian blank?

Suppose an empty channel has stationary fluctuations with finite variance on smooth tests. Assume that remote readings become independent, that stretching the receiver in time by **two** preserves the law, and that one passive filter changing only frequency phases also preserves all the laws. A capacitive end on an ideal line gives the phase response used in the proof.

The [single-filter argument](onefilter.md) and its [doubling version](doubler.md) force a Gaussian law without specifying a spectrum. By comparing different stretches of the same filter, one can delay a frequency range relative to its neighbors without changing the joint law. At a very long delay these ranges must become independent, so they were independent all along. Averaging the log characteristic function over a relative phase then forces a quadratic exponent. The strength of the fluctuations can still repeat a pattern between octaves.

One more dilation by three fixes the variance to $\gamma A$. Alternatively take the **physical response** seriously, as below. Both arguments make strong demands at arbitrarily small and large scales. The standard free vacuum is much easier to propagate when the quantum commutation rule and the initial state are already known.

## What positive reflected lengths do, and what they miss

To turn fluctuations in an auxiliary time into a space of quantum states, compare each drawing with time-reflected drawings and require nonnegative squared lengths, reversing the sign for a derivative. In the Gaussian case this selects a positive mixture of decays. A decay rate becomes an excitation frequency in the usual quantum continuation.

![The left curves agree to a few parts per million although the right frequency measures are very different.](ripple.png)

[The sharp bound](ripple-proof.md) is a useful surprise. If exact doubling holds, **every** auxiliary test cost is within 2.620 parts per million of the ordinary harmonic minimum after matching one common strength. The worst case puts all the reconstructed weight of each octave at its first frequency. The smooth and the discrete cases look almost identical on the boundary. Both have minimizing bulk descriptions if we allow layers with different properties at different depths. Inferring that interior from a finite-precision cost is unreliable.

## Send a pulse to see the difference

A pattern with 80% modulation of the real-time spectral weight can match the smooth model on **every individual triangular blank histogram**. This is related to an ambiguity known in frequency metrology. The point is easiest to see by adding the contributions octave by octave. Each contribution is a difference of the same function at the two ends, so the intermediate terms cancel. The [calculation](samefield-proof.md) even works for the discrete ladder.

![A modulated reservoir and an ideal local field produce different delayed readings.](samefield.png)

Drive one triangle and listen three half-widths later. For one specified positive spectrum the [signed sine score](samefield-check.md) is −.07692, against zero for the ordinary local wave. An illustrative separation needs 8,227 independent triggers under the stated .005 bias limit. A conventional oscillator reservoir with exactly that spectral weight gives exactly that delayed response. Check the instrument's own memory before interpreting any tail.

An [exact theorem](echotail-proof.md) goes further. Under discrete scaling, a single nonzero compact pulse and nonzero compact readout with no response at **any sufficiently late time** force the smooth spectrum. It even allows unknown finite instrument memory. [Finite accuracy changes everything](echotail.md). Keep 80% modulation but add more cycles per octave. Even the strongest echo, optimizing both width and delay of the equal-width triangular tests, eventually disappears below any fixed resolution.

## What happened to the random pairs on the surface?

The [previous model](chords.md) attached opposite kicks to the two ends of random arcs. It matched the vacuum variance and survived reflection. Following this lead yielded four different statements.

| Test | Finding |
|---|---|
| [Is the extra reconstructed field necessarily measurable?](heatports.md) | A sector with no coupling to any accessible control can be traced out even in adaptive experiments. |
| [Can the paired law itself describe all canonical linear readings?](pairweyl.md) | Two bounded cosine readings rule that out for any nonzero commutator scale at fixed positive jump size. |
| [Will independent noise rescue it?](noisefloor.md) | At unit scale at least .445139 vacuum variances are necessary. One suffices abstractly. The exact threshold remains open. No fixed positive jump law of this form works at all resolutions in an ordinary finite-energy pulse. |
| [What if we supply the vacuum and limit the band?](bandpairs.md) | A random classical displacement realizes the law with mean excess occupation one half per admitted mode. Two sources with identical individual frequencies can give joint scores .269 and .220. |

## What is simpler now?

For this comparison, count one assumption per physical or statistical statement and give both accounts the same linear probes, time coordinate, one propagating polarization and response calibration. The count exposes the inputs. It depends on how we group them.

| Route | Independent inputs in this comparison | Computed observables |
|---|---|---|
| Ordinary free current | Three structural inputs, the local canonical current relation, positive-frequency free dynamics and its vacuum state. One common action calibration. | Linear histograms, pulse response and coherent energies |
| Single-channel reconstruction | Six inputs, stationary centered linear field with continuous second moments, distant independence, discrete scaling, full-law filter symmetry, positive derivative reflection and a physical identification of the continuation. Add one of exact finite response, a second independent stretch or equality of all boundary and real-time variances. One common action calibration. | The same observables in the resulting smooth free model |
| Energy balance alone added to the reflected model | A power normalization and equality for every coherent drive. The set of responding frequencies remains free. | [Silent bands](samefield-proof.md) can evade every such balance |

Each ideal free description uses one complex amplitude per positive frequency, or equivalently two real coordinates. A test or signed waveform is a real time function. The minimizing surface adds no independently fitted state coordinates. None of the three routes explains why one detector records a whole event. The conventional description currently wins on economy of assumptions. The surface helps us see how the same norm can recur, and the counterexamples explain why a variance, an energy or a late null signal alone can mislead us.

**Next question.** Can physical locality and a positive-energy vacuum yield the Gaussian law directly, without assuming the filter symmetry? This would shorten the argument. See the [current assignment](../RESEARCH_PLAN.md) and the [running record](README.md).
