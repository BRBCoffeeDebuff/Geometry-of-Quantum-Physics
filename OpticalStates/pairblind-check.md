# 42A · A triggered experiment that can distinguish these sources

[Picture](pairblind.md) · [Proof](pairblind-proof.md) · [Frozen comparison and prior experiments](pairblind-protocol.md)

## Observable

On independent launches use source A or B as specified in the proof. Feed the same spatial and polarization port of a balanced broadband splitter with vacuum on the other side. Give each arm its own threshold detector, including all the pulse modes. Register a coincidence for at least one signal at **each** detector within the same fixed trigger window. Keep every trigger, including empty, late and multiple events. Use efficiencies .70 and .60, independent dark probabilities .001 per window, and no crosstalk in the nominal model. These are design values. [Grangier, Roger and Aspect](pairblind-protocol.md) previously measured triggered anticorrelation. The question here is how it differs from counting one filtered output.

| Source | Neither | Left only | Right only | Both |
|---|---:|---:|---:|---:|
| A, one every time | .349300 | .350000 | .300050 | .000650 |
| B, empty or pair | .560128 | .184127 | .150411 | .105334 |
| A with 1% pair contamination | .347030 | .350172 | .300047 | .002751 |

For full collection let $g(s)=\mathbb E[s^N]$ for total photon number $N$. The three generating functions are $s,(1+s^2)/2,.99s+.01s^2$. With $u=.70/2,v=.60/2,d=.001$, the no-left and no-right probabilities are $(1-d)g(1-u)$ and $(1-d)g(1-v)$, and neither fires with $(1-d)^2g(1-u-v)$. Subtraction gives the table. Each photon enters through the same side. The binomial partition of a number state remains valid with the pair's internal correlations since the splitter acts identically on every frequency.

**Primary decision.** For the binary promise, choose B at 55 or more coincidences among 1,028 independent launches. Under either input the [one-sided Hoeffding bound](pairblind-test.csv) is .009972 rounded up, using midpoint .05299233 and at most .005 additive systematic error per coincidence prediction. All other comparisons are diagnostics. Without the promise a high rate rejects the calibrated A model only. A null cannot establish the absence of arbitrary multiphoton contamination. The .01 admixture alone moves A by .00210.

## Response and timing

For a finite window $[-T,T]$ in units of $2\tau$ let $E$ be the compressed time effect on the five Legendre modes. Here $T$ is a gate half-width unrelated to the sweep duration in Note 12. For no detection with nominal per-photon probability $\alpha$ use $1-\alpha\,\mathrm{tr}(ER)$ for a single and $1-2\alpha\,\mathrm{tr}(ER)+\alpha^2\langle\Psi,E\otimes E\,\Psi\rangle$ for a pair before dark events. Compute $E$ from the Fourier transforms $\sqrt{(2j+1)/\pi}(-i)^j e^{-2it} j_j(t)$ with spherical Bessel functions. The [finite gate](pairblind-clicks.csv) must actually cover the pulse. At $T=64$ B predicts .09600, outside the full-collection budget. At 1024 it predicts .10474, within .00060. The window should be fixed before the test, with its own measured dark probability.

Independently measure the splitter ratio and spectral response, timing jitter, joint arrival acceptance, losses, dark events, crosstalk, source photon statistics and detector recovery. Space launches beyond the window and measured recovery time. A threshold detector need register only the first signal per arm. Afterpulses, unresolved dead time across launches and saturation must be bounded, and missed triggers kept. If the **joint** calibration cannot guarantee .005 or independent launches, the stated cut is inapplicable.

## Comparators and independent checks

Linear classical waves give the same first-order propagation. Supplementing them with conditional independent Poisson detectors gives click probability $1-(1-d)e^{-\eta I/2}$ conditional on common incident exposure $I$ in calibrated count units. Both functions increase in $I$, so the mean coincidence is at least the product of the two singles probabilities. A violates that inequality. The classical statement needs this counting premise. Fractional wave power alone predicts no click distribution. The quantum prediction above assumes the conventional photon ladder and detector law.

* [Mode eigenvalues](pairblind-rank.csv) are .55476, .43841 and .00684. [Finite Fock propagation](pairblind-data.csv) completes the measured row to a six-mode unitary with one vacuum input and adds probabilities over normalized two-boson occupations. Both number laws agree within $10^{-8}$. At pitch 1.5 and decay .2 the one-count rate is .0726982 for both.
* [Two-frequency quadrature](pairblind-checks.csv) checks the joint projection directly. The diagnostic different chambers give .00184128 for B versus zero for A. Order 16 differs by $2.86\times10^{-6}$ from the independent mode calculation. Order 256 agrees within $10^{-14}$. [Pitch refinement](pairblind-pitch.csv) is separate. The [deadline shift](pairblind-time.csv) to 2 gives .0012314 probability of two in the original chamber. Adding .1 to the common polynomial also breaks the node.
* [Independent simulated triggers](pairblind-sampling.csv), seed 4201, draw photon numbers, routes, detector registration and dark events separately. At 250,000 launches the coincidence rates are .000708 and .105924. Sampling variation is separate from the quadrature tests. No laboratory observations were used.

Run [pairblind.py](pairblind.py) and [pairblind_plot.py](pairblind_plot.py) under [Replay](README.md#replay). Eight tables and the plot reproduced exactly.
