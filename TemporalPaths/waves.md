# 19 · An interference pattern hidden from both counters

[Study index](README.md) · [Prior work](search.md) · [Test protocol](protocol.md) · [Time and port table](pulses.csv)

Try to predict the result before looking at the middle panel. A pulse divides equally between two arms. They meet again in step. Halfway through, one arm reverses its wave. Which output receives more light?

**Neither.** The early part adds at plus and cancels at minus. The late part does the reverse. Counting for the whole pulse hides everything the switches did. Keep the time with the port and the interference reappears.

![Phase and delay, a sign change mid-pulse, and the best parity score for each information rule](interference.png)

The left panel varies phase at fixed envelope delays. The middle shows matching switches with a phase step. Opposite switches interchange the colors. The right compares ideal answers to “do the switches match?” with uniformly random settings and no losses. The sign decoder reverses in the late half if the step is present. The four-setting limit for a switching minimum comes from [Note 18](minimum.md).

With a classical pulse, power meters see the two halves on **each** launch. With a single photon, ideal counters see **one** time and port per launch. Many launches fill in the same plot. A propagation geometry can explain this shape while leaving the different individual records unexplained.

## The shortest calculation

Represent a wave at an instant by its two real quadratures. A phase shift rotates that pair. With measured splitter phases included in the definition of plus, the left and right amplitudes at the two outputs add or subtract. Let $f$ have unit squared integral. The photon amplitude in a time-normalized traveling mode, or the classical field divided by the square root of pulse energy, has units $\mathrm{s}^{-1/2}$. An ideal broadband time detector samples

$$
p_\pm(t)=\tfrac14|f(t)\pm e^{i\varphi}f(t-\Delta)|^2,\qquad
P_\pm=\tfrac12[1\pm\operatorname{Re}(e^{i\varphi}\Gamma)],\quad
\Gamma=\int f^*(t) f(t-\Delta)\,dt .
$$

Each splitter contributes $1/\sqrt2$. Summing the two densities cancels cross terms and conserves the input norm. A common phase drops out. A common delay translates both timestamp laws, preserving both totals over a sufficiently wide gate. Here $\varphi$ includes the carrier shift, independently compensated as $\Delta$ varies. These are the standard one-excitation unitary and coherent wave predictions with the respective readout laws.

**What must survive?** With the arm norms fixed, the cross term is an ordinary dot product in a real plane. A scan requires only $\operatorname{Re}\Gamma$ and $\operatorname{Im}\Gamma$ at that delay. Measurements at 0 and $\pi/2$ recover them as $2P_+(0)-1$ and $1-2P_+(\pi/2)$. Thus any sufficient description for all phase settings must distinguish different attainable overlaps. Time bins need their own cross terms and norms. Their sum can vanish. No absolute phase origin, photon clock or hidden distance is required. This calculation assumes linear recombination and the squared norm law.

### Worked examples and failure controls

Write $g(t)=(2\pi\sigma^2)^{-1/4}e^{-t^2/(4\sigma^2)}$ with $\sigma$ now the intensity standard deviation. Completing the square gives overlap $e^{-\Delta^2/(8\sigma^2)}$. At $\Delta=\sigma\sqrt{8\log 2}$, the later arm's phase alone changes plus from .75 to .25. A fastest-path rule that sees only the earlier proposal predicts zero change. Removing phase dependence also misses the entire 1 to 0 reversal at zero delay.

| Frozen input | Plus | Minus | Miss |
|---|---:|---:|---:|
| Gaussian, half overlap, phase $\pi/3$ | .625 | .375 | 0 |
| Gaussian, separation $14\sigma$, phase 0 | .500000000011 | .499999999989 | 0 |
| Two-pulse input, same delay as Gaussian half overlap, phase $\pi/2$ | .668893393 | .331106607 | 0 |
| Orthogonal polarizations | .5 | .5 | 0 |
| Block one arm before recombination | .25 | .25 | .5 |
| Equal delays, symmetric Gaussian, phase step at 0 | .5 | .5 | 0 |

The two-pulse input is proportional to $g(t)+(0.4+0.7i)g(t-3\sigma)$. Conjugating its overlap in error would give .331106607 at plus. A common shift of $2.75\sigma$ at phase $\pi/3$ and half-overlap delay moves the early plus probability of the Gaussian from .14226 to .00075 while the full plus probability remains .625.

For the step let both arms have the same envelope, and multiply one by $(-1)^{x+y}$ and by another minus after zero. A centered symmetric pulse has equal halves. Each setting has the *same* time distribution and the *same* integrated port distribution. The pair (time, port) determines parity exactly. This is the zero joint overlap example in [the control table](controls.csv). It also illustrates why integrating a signal before comparing models can lose the decisive observable.

### Independent checks

[Propagation code](waves.py) · [Window and resolution failures retained](refine.csv)

Use $\sigma=1$. For two shifted Gaussians at $a,b$, their product is the full overlap times a unit-variance normal density centered at $(a+b)/2$. Integrating over either half-line gives the overlap times $\Phi(\pm(a+b)/2)$, with $\Phi$ the standard normal CDF. Expanding all pulse pairs gives the analytic reference. The simulation instead delays each input, mixes the two polarization components and integrates power by Simpson's rule on each half, using appropriate one-sided values at the phase step. An independent delay operation multiplies the discrete spectrum by $e^{-i\omega\Delta}$ and transforms back. Both numerical paths share the final quadrature, so their agreement alone cannot validate it.

For 36 cases the worst final probability error against analytic integrals was $2.735\times10^{-12}$ or less, with normalization error below $5\times10^{-16}$. A half-window of 16 clipped the delayed second pulse or wrapped it around the Fourier grid, giving errors over .08. At half-window 32, 16 steps per $\sigma$ still failed the $10^{-8}$ target despite close agreement between the numerical paths. The final grid used 128. No random sampling uncertainty applies. The ideal step and infinite detection bandwidth are idealizations. A real device needs measured phase slew, detector jitter and filter response.

## An experiment with every launch accounted for

Use an existing stabilized balanced interferometer with independently driven phase settings in its arms. [Optical parity measurements already exist](search.md). The purpose of this protocol would be to test the restricted information rule with unselected records. There is no predicted disagreement here between quantum theory and a wave calculation of the mean intensities.

* **Simple contrast.** Use the [two-rate plan](../RESEARCH_PLAN.md#predeclare-the-first-comparison) separately. A normalized Gaussian at equal delays gives ideal difference 1 in plus probability between 0 and $\pi$ versus 0 for a pure delay rule. For 3,506 independent launches per setting the two-sided simultaneous sampling error on the difference is at most .05 at 95% confidence. Reject zero only above .05 plus a separately justified contrast error. A modulator that changes delay, transmission or polarization can fake a response. This comparison alone does not test switching costs.
* **Stronger comparison.** On each herald choose uniform independent bits after preparation, with both switches applied before recombination. Use the ordinary equal-delay run with **no** mid-pulse step for confirmation. Preassign plus for equal, minus for different. Record every gate, both raw times, readiness flags and both counts. A double within the same gate or ambiguous arrival scores as an arrival and an error. For hidden priority set $S_h=W+(1-D)/2-3/4$. For first arrival set $S_t=W-3D/4$. Here $D$ is any count by gate end and $W$ a correct single. Both scores have range width 1. A miss gets half credit only in the hidden test, equivalent in expectation to a fair guess. Erring on doubles can only lower the success score. Both relevant null means are at most zero by Note 18. A model predicting a first record must compare against a genuine first event. If hardware can suppress an earlier winner, use the hidden test. No exclusions for loss.
* **Controls.** Calibrate source number probabilities with an independent number measurement, path transmissions and splitter matrices with blocked arms, and modulator leakage, group delay and polarization with swept probes. Bound setting leakage to the source and electronics, including electrical cross-talk when the light is blocked. Randomize switch order. Measure live fractions, dark histories, jitter, response and recovery independently. If the local offer can learn the other setting, these data cannot reject that expanded model. No assumption of spacelike separation is used.
* **Timing extension.** Keep the step and additional cutoffs exploratory. For a new confirmatory test freeze the decoder, phase waveform, timing zero and gates in advance. Compute predicted time bins by folding the intensities through measured response and efficiency. Do not take an empirical minimum of sparse continuous timestamp histograms as a calibrated significance test. Selecting decoders after viewing data requires new data or simultaneous inference.

### Sample size and noise example

[Count calculation](instrument.py) · [Four predicted records](counts.csv) · [Prior detector comparison including anticorrelation](../PhaseRouting/FollowUp/experiments.md#d--single-excitations-and-locality)

Suppose each herald prepares a mixture of zero, one and two photons in the same input mode with probabilities .03, .96 and .01, vacuum at the other input. Use a fixed single-particle transfer with port fractions $(1\pm(-1)^{x+y}0.94)/2$, for example from constant imperfect polarization overlap. Assume independent per-photon loss with efficiencies .8 including time acceptance. Fluctuating contrast requires averaging the count law over the fluctuations. Use recovered counters, a common 10 ns gate, independent dark probability $d=10^{-5}$ per counter and launch spacing longer than gate plus measured recovery. For $a=.8P_+$, $b=.8P_-$, let $G(z)=.03+.96z+.01z^2$. The probabilities of no plus, no minus and neither are

$$
A=(1-d)G(1-a),\qquad B=(1-d)G(1-b),\qquad Z=(1-d)^2G(1-a-b).
$$

The four probabilities in order none, plus only, minus only, both are $(Z,B-Z,A-Z,1-A-B+Z)$. For matching bits these are .222396, .754080, .023144 and .000380. Opposite bits swap the singles. The two expected score excesses are .11528 and .17088. These are illustrative design values. They are not measured efficiencies or a conversion from rotor deposits.

For an independently justified bound .025 on score bias in either direction, use 2,500 independent launches total with randomized settings. Reject a given null if its mean score exceeds $.025+\sqrt{\log(100)/(2\cdot2500)}=.05535$ (rounded up). Hoeffding gives size at most .01 per test, at most .02 combined. The smaller benchmark mean minus .025 still exceeds the threshold by more than the sampling radius, giving power at least .99 per test under those bounds. An initial design with 2,000 launches missed that conservative power target. Recompute for larger calibration uncertainty or dependence. If the bias bound is itself statistical include its failure probability in the family budget. Treat the simple contrast as a separate study or reallocate error across all three tests.

A violation rejects the corresponding local winner-only explanation under these controls. A null result with adequate precision would challenge the calibrated optical setup if it also excluded the wave prediction. Neither result would establish physical extra time, action quantization or a new law beyond quantum mechanics.
