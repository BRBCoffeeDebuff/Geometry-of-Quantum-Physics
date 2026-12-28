# 26F · What does the detector need to change?

28 December 2026 UTC · [Research record](README.md) · [Source revision, prior art and frozen comparison](fixed-protocol.md) · [Mathematical proof and numerical checks](fixed-proof.md)

A detector has two jobs. It collects some parts of the wave. Then it decides what to report. We can give it an almost impossibly good decision rule and still find out that it collected the wrong parts.

In [26E](local.md) the detector could change the waveform it listened for every time we changed how often it was allowed to make a mistake. Now freeze the input shapes, leave the time window and incoming photon unchanged, and give the detector free choice of its final quantum measurement. **Any fixed finite set of these wave inputs eventually falls behind the retuned detector.** There is a quantitative reason why.

![Fixed detector hit rates and growth of the advantage of changing the input profile](fixed.png)

## A detector with two fixed inputs

Imagine measuring a wave between times $-\tau$ and $\tau$. One input gives most weight to the middle of the pulse. The other subtracts a weighted early part from a weighted late part. Using pulse times as units, the weights are $(1-t^2)^3$ and $t(1-t^2)^3$ inside the window and zero outside. They form two complementary quadratures of one oscillator after calibration. Quantum mechanics limits joint access to them. The calculation permits a coherent coupling to that oscillator. Separate classical recordings of each quadrature give different resources.

Prepare either vacuum or the [same one photon as before](local.md). With one false alarm allowed per 10,000 vacuum gates, the calculations give the following **expected hits per 10,000 photon gates**.

| What the detector uses | Hits |
|---|---:|
| Best single-quadrature threshold on this input pair | 10.23 |
| Original full decision after a phase reversal of the signal coherences | 10.26 |
| Best decision using only the oscillator number | 15.27 |
| Best quantum decision on this fixed pair | 18.27 |
| A different mode selected for this false-alarm budget in 26E | 575.26 |

The last comparison gives the size of the opportunity for **this** fixed choice. A different pair chosen for this one budget can tie the last row. The theorem concerns a fixed device across a sequence of increasingly strict budgets. The large numerical ratio at one setting is an example, with no claim of a universal ratio at that setting.

Where do three more hits come from? In the reduced state, amplitudes two oscillator levels apart can interfere. Counting levels loses their relative phase. The full decision can use it. A quarter turn of the oscillator reverses that interference contribution while preserving all number probabilities. The original decision then performs worse than counting. This quarter turn is a phase-space rotation, with no physical turn of a light ray.

## What is general

For fixed inputs, the vacuum of the field looks like a collection of independent noisy oscillators in suitable coordinates. A level $l$ in one such oscillator has vacuum probability $(1-r)r^l$. The ratio $r$ is also the probability of seeing a nonzero level in vacuum. The relevant level for a rare false alarm grows as the logarithm of the inverse false-alarm probability. A single photon can enhance the relative weight by a factor of order that level. Even a decision that exploits phases between levels has this same scaling.

* For finitely many fixed canonical pairs, the [all-effects theorem](fixed-proof.md) gives $p_{\rm fixed}(d)\sim K d\log(1/d)$ if the photon couples to them. Here $d$ is the allowed vacuum probability. The coefficient $K$ is the square of the longest output radius of an ellipsoid mapped to a plane. For the example it is 2.589 with phase information and 1.617 using counts alone. If the photon misses all accessible directions, false alarms are the only hits.
* For the full time window with a changing mode, [26E](local-proof.md) gives $(2/\pi)\sqrt d\log(1/d)$ for this pulse. Thus the ratio of the best fixed response to the retuned response tends to zero. The estimates concern small $d$. The exact finite calculation was used in the table.
* Even if the number of input pairs grows, keeping every independent normal mode above a fixed vacuum noise level cannot suffice. For this window at least one normal mode must have $r$ at most a constant times $\sqrt d/\log(1/d)$ to keep a positive fraction of the ideal rate. Having a quiet mode alone is insufficient. It must carry useful information about the photon. The [proof](fixed-proof.md#3-even-increasing-the-mode-count-has-a-constraint) gives the corresponding bound for other windows.

This is a requirement on the fluctuations of the accessible **field** modes. An extra empty oscillator in the electronics by itself cannot help. Conversely one receiver with a programmable coupling can change the field mode it uses. Calling the apparatus one detector says little about the number of input waveforms it can collect.

## Could a measurement distinguish the decision rules?

A first experiment could emulate the fixed pair. Prepare a two-mode squeezed vacuum with thermal ratio 0.0926831 and the [specified one-excitation superposition](fixed-proof.md), with the correct spectator mixture, in randomly interleaved gates. Give the receiver only the first oscillator. Reconstruct the selected phase-sensitive decision from the [saved upper triangle](fixed-effect.csv) in number levels 0–39, reflect it to form the real symmetric matrix, set opposite-parity entries and the response outside those levels to zero. A laboratory implementation would have to diagonalize this effect physically and accept each eigenstate with its prescribed probability, or implement an equivalent quantum measurement. The stored entries are numerical targets. Bound any rounding or implementation error. This is a proposal for a calibrated quantum simulator. Synthesizing the actual short-time field coupling remains open.

**Primary prospective rejection.** Use 20 million independent gates per preparation. Keep all gates and declare any missing records conservatively. At most 2,074 vacuum hits and at least 36,229 signal hits would reject decisions based solely on number for the calibrated pair. One-sided exact 97.5% binomial bounds, with an additional $10^{-5}$ absolute allowance on each probability, give $d\le0.000118261$ and $p\ge0.00178286$. The [number-only bound](fixed-proof.md#5-testing-the-numerical-decision) at that conservative vacuum limit is about 0.00174871. The joint family error is at most 5%. At nominal probabilities with independent gates this particular rejection region has probability about 90.4%. It is not a worst-case power guarantee. The 10-million design with the same quantile prescription fails to separate the bounds. [Design calculations](fixed-gates.csv). The other powers, control phases and thresholds are diagnostics.

Calibrate the state and loss independently by phase-referenced tomography and known vacuum and number inputs. Check thermal tails, squeezing drift, amplitude balance, detector memory and phase reference. The number-only null includes arbitrary random postprocessing. It assumes the stated input states or independently bounded deviations for every number-only effect. Any uncertainty in the predicted count bound must fit the error budget or widen it. There is no certification here that $10^{-5}$ total bias is feasible. A clean phase flip would be an informative preliminary control. Neither test compares against a different law of quantum mechanics.

## Decision and limits

The [screen](fixed-protocol.md) found prior results on mixed local modes, tunable purity, squeezed one-particle states, thermal counting distributions and optimal discrimination. The exact coherent coefficient and the uniform noise requirement are conditional calculations for review. Priority remains open. [Independent calculations](fixed-smears.csv) agree on the input moments. A hard level cutoff eventually spoils the asymptotic response. The [failed cases](fixed-controls.csv) and [numerical convergence](fixed-resolution.csv) are retained.

**Simplicity.** The longest radius explains which phase contributions can add. The same geometry works for different finite numbers of modes. The input normal modes, preparation, canonical algebra and probability rule come from conventional quantum field theory. A simple count threshold explains the diagonal case with fewer calculations. The new estimate gives a resource constraint inside that theory. There is no observed departure, no proof of a physically shortest route in time space and no derivation of a fixed action per record.

**Next question.** What independent physical resource, such as frequency content or work to switch the coupling, must grow to supply that quiet input? A small thermal ratio is a property of a mode. It is not a bill for the energy needed to build it.
