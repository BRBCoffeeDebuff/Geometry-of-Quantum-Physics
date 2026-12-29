# 34G · Turn a weak probe both ways

[Research record](README.md) · [Prior work and decision rule](dark-protocol.md) · [Proof](dark-proof.md)

The [two springs](ladder.md) with the same energy curve differed because one could reach a new state by coming **down** a step. Try to excite precisely that step.

Set a steady force of 0.5. Add a weak force whose two components draw a small circle. Turn it first one way, then the other. Vary how fast it turns. On the ordinary oscillator, one direction produces no resonant excitations at any positive frequency. For the second source, both directions work. A probe stuck at the free oscillator frequency can miss every significant line of the second source.

![The extra path creates excitation strength when the ordinary oscillator is dark. At force one half this strength lies on lines away from the free frequency.](dark.png)

## How far can one take a null result?

**An exact theorem.** Suppose the force enters linearly, rotating the force has the same effect as running the free clock, and the source settles into a pure, unique lowest state. The free vacuum must be unique, coupled to the force and present in the biased state. If the lowering direction has exactly zero excitation strength over the entire spectrum at **one nonzero steady force**, the force builds an ordinary oscillator from the vacuum. Its level spacing, all its couplings and all overlaps follow up to the independently measured force scale. This holds for the lowest states as long as they stay on that branch.

Why one setting? The state must satisfy two equations at once. It is already settled under the applied force. It also cannot go anywhere new when we try the downward step. The first equation makes the higher components from the lower ones. The second demands that each step back recover the same chain. Together they fix every link. Other internal degrees of freedom may remain out of reach.

Neither a parabola at every force nor an assumed ladder of integer energies is needed in this argument. The clock rule is demanding. It says the force operator carries a single, exact frequency under free evolution. We still assume quantum states, observables, probability, a ground preparation and energy units. A source can also change its ground branch as the force increases. The proof explains why these qualifications matter.

## What a laboratory could actually test

Measure the integrated excitation spectrum for the specified direction. A calibrated weak circular modulation of magnitude $\epsilon$ gives a transition rate spectrum whose area divided by $2\pi\epsilon^2$ is the strength in our units. Measure **transition rates**, or divide a measured energy absorption rate by the excitation energy before integrating. Repeat at smaller amplitudes and longer times to check the response limit. Record drive phase and amplitude at the sample. Correct for background and readout efficiency with independent controls, including drive-off records, a calibration line, reversed rotation and separately known populations. Budget unresolved events and spectral tails. At finite duration a drive of the opposite sense can produce off-resonant transients.

At bias 0.5 the predicted strength is 0 or 0.030278. The first line in the second source is at 0.648607 times the free frequency and carries about 0.009014. A scan that starts at one misses nearly 30% of the strength. The largest systematic risks are leakage of the stronger opposite polarization, incomplete frequency coverage and imperfect cooling. A null result with unbounded missing weight is inconclusive.

The [prospective test](dark-test.csv) assumes a calibrated estimator with absolute bias at most 0.0075695 and independent sub-Gaussian errors of scale at most 0.1 per complete scan. With 1,608 such scans reject the ordinary prediction above mean strength 0.01513903 and the repeated-level prediction below that value, using the full midpoint for decisions. Each one-sided error is at most .01 under its model. This counts entire spectra, not bins. The other settings are checks only. A physical device may require many repetitions per bin. If these error bounds cannot be certified, report the spectrum with its uncertainty and leave this discrimination open.

## What the result buys

A classical complex oscillator also responds resonantly to just one direction. Standard quantum mechanics obtains the null immediately by displacing the vacuum. The [inverse argument](dark-proof.md) explains why this **single exact spectral condition** is so restrictive for a rotating quantum drive. No finite collection of zeros certifies the hypothesis. One credible line can falsify it. Exact darkness at zero bias is shared by both sources.

This is a source characterization within quantum physics. It does not turn a coherent wave into a guaranteed single excitation or tell a detector which individual outcome to record. The next question is what **nearly** dark can still certify.
