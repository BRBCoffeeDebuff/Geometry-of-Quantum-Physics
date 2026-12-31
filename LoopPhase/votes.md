# 29Q · Eight readers who fool every pair check

[Plan](../RESEARCH_PLAN.md) · [Search and frozen comparison](votes-protocol.md) · [Proof](votes-proof.md) · [Data](votes-data.csv)

An optical pulse can arrive early or late. Eight patches of a recording surface send eight guesses. Pick any two patches and measure all four possible combinations of answers. Do this first for early arrivals and again for late ones. Every pair looks independent.

**Could seven patches always agree and one always disagree? Yes.** Let the majority be correct 97.14% of the time and choose the dissenter uniformly. Any reader is correct 85.36% of the time. Any two agree in 75% of trials. Even the full pair tables are identical to those from eight independent guesses of that accuracy.

Now prepare a wave spanning both times. Recombine it after the recorder. The two coherent devices below give measurably different answers.

![The product recorder has a spread of possible counts and a bright fraction of 53.125%. With seven against one the counts are one or seven and the bright fraction is 66.667%.](votes.png)

## Why the light can tell

For each input list the probabilities of the 256 possible eight-answer strings. Take square roots. The lists become two unit arrows. The more they point the same way, the more interference can survive. Observing two patches groups a lot of different strings together. The angles of those shorter lists can agree while the original angles differ.

For independent patches, the overlap for one patch is $1/\sqrt2$. Multiply eight times to obtain $1/16$. For the other device the position of the dissenter gives no clue about the time. Only the majority matters, giving overlap $1/3$. With the simple positive-amplitude coupling, half of one plus the overlap goes to the bright output. Erase the relative phase before recombining and both give 50%. Measuring all eight votes on one named trial can also expose the difference, for instance if all eight agree.

The short conventional calculation is the same inner product of two quantum marker states. The two arrows are a useful representation of that calculation. The [proof](votes-proof.md) compresses the **optimal** binary bound to two possible vote margins, given only the measured agreement and contrast. Most actual devices need more information to predict their exact response. The conditioned probabilities are ordinary classical data. They alone cannot specify the returned phase.

## A test needing only one report per named launch

Use a trusted source with two orthogonal time modes at the same carrier frequency. Interleave the following launches in a secret random order with a fixed instrument. A possible simulation on a quantum circuit is a time qubit controlling eight marker registers prepared with the square roots above. Reset after each launch. Choose phases from $0,\pi/2,\pi,3\pi/2$ uniformly. No settings or identifying side channels reach the device.

| Preparation | Recorded bit | Positive count needed |
|---|---|---:|
| Uniform early or late | Is one randomly selected report correct? | At least 2,441 of 2,911 |
| Balanced wave with secret phase | Does the matched recombiner give bright? | At least 263 of 424 |

Use an independent fair bit for every missing or out-of-pair reading. Include all launches. The probe measures the returned signal without reading the markers. The named trial samples a report from the same compatible set of eight. Randomize the choice of reader out of reach of the recorder. A changing instrument that sees the choice defeats the inference.

**Reject the full conditional product model only when both counts pass.** It must either be at most 82% correct or have bright probability at most 56.076%. The [binomial design](votes-cost.csv) allows .002 absolute bias per arm, size below 1% overall and at least 95.2% power for the seven-against-one device. This is one prespecified intersection test. The [simulation](votes-trials.csv) uses 50,000 independent batches per model at nominal rates. Copying a single noisy answer also triggers rejection. The test identifies a failure of the product description under the assumed channel model. It cannot identify the unique underlying distribution. A null result can reflect loss of coherence even when the reports are correlated.

Independently calibrate the source modes and phase, analyzer imbalance, reader selection, fair completion and detector response. Interleave blocked-path and phase-scrambled controls. Include remaining preparation and readout biases in the two .002 budgets. Check drift with repeated reference settings. The budgets are design conditions, extra calibration trials are not included, and the binomial guarantees require independent repetitions. A trusted single-excitation input and this binary readout would test the circuit. Ordinary coherent waves with a separate mode for each string also reproduce the interference intensities.

## What survives at large scale?

[29P](many.md) found that when many independent readers must leave some interference intact, their best limiting accuracy is the number of distinguishable groups divided by the number of times. **Pairwise independence given the input already suffices for that limit.** It forces the fluctuations of an average to shrink. Even vanishing average conditional covariance for suitable tests suffices for the upper bound.

At finite size the distinction matters. In the example the product contrast ceiling is 6.25%, while the pairwise model reaches 33.33%. Pooling early and late trials gives correlations even in the product device. Always compare pairs at a fixed input. No finite calibration proves exact independence.

The argument uses compatible records, quantum state evolution, the probability rule and a chosen time basis. It supplies no shortest route, fixed action, irreversible selection or experimental departure from quantum mechanics. The remaining question is whether a physical model of selection makes any difference after a coherent reversal of the records.

## Reproduce

[Solver](votes.py) · [Plot](votes_plot.py) · [Count optimization](votes-checks.csv) · [All pairs](votes-pairs.csv) · [Random tables](votes-stress.csv) · [Binary limit](votes-asymptotic.csv) · [Clock limit](votes-clock.csv)

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B LoopPhase/votes.py
python3 -B LoopPhase/votes_plot.py
python3 -B LoopPhase/verify.py
~~~

Versions and disposable replay in the [index](README.md). Seeds 2912171–2912172. Identity tolerance $10^{-10}$ and optimizer tolerance $10^{-7}$. The 320 random tables and 24 optimization cases stress the derivations. They are separate from the synthetic experimental batches. No apparatus was run.
