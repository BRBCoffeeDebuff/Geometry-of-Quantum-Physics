# 77J · Two switches and a blinded meter

[Index](README.md) · [Prior work and test design](blankchoice-protocol.md) · [Program](blankchoice.py) · [Data](blankchoice-data.csv) · [Checks](blankchoice-checks.csv) · [Memory](blankchoice-memory.csv) · [Trials](blankchoice-trials.csv) · [Replay](README.md#replay)

**Give the detector a guessing game.** Store the two outputs. Flip a separate fair coin to admit each one to the meter. A click means “exactly one switch opened”. Silence means “both switches were in the same position”. Include the setting with both inputs blocked. Score the guess on every attempt.

If only one port ever receives action, the switch on the empty port should do nothing. Its hidden coin still decides whether the guess is right. This gives **exactly 50% correct** even for a drifting meter with a very complicated response. The same argument includes launches that never leave the center.

![The four different click rates can still give a fair guess. A specific calibrated nonlinear reader can separate the two hypotheses in 2,000 attempts.](blankchoice.png)

There are two important catches. A linear response can hide a genuine split. A single photon can score **62.5%** when the two paths interfere in the reader. The physical design decides what this game tests.

## Precisely what cancels

On a trial let $a,b\in\{0,1\}$ be the open settings and $x,y\ge0$ the prior stored amounts in units of the launch action $N$. Condition on all history, detector memory, drive and stored amounts. Require fresh fair independent settings conditional on this information. The guess must be fixed before anyone supplies the settings to the scorer. The device may sense an admitted input. It must be isolated from changes to the setting of an **empty** input. Under this premise, when $y=0$, the entire report distribution at fixed $a$ is the same for either $b$. Exchange roles if $x=0$.

For click probabilities $r_{ab}$ the success probability is
$$
W=\tfrac12+\tfrac14(r_{10}+r_{01}-r_{00}-r_{11}).
$$
Either empty input cancels the contrast. This also works for any blinded binary rule using the report and the past, since the missing coin makes the parity fair. Conversely, for the raw fraction correct to be exactly half for **every** response to just one bit, the setting probabilities must satisfy
$$
p_{00}=p_{01},\quad p_{10}=p_{11},\quad p_{00}=p_{10},\quad p_{01}=p_{11}.
$$
Indeed one can change the response for just one value of one bit. These four requirements force the uniform law. Different scores or reweighting would change that question.

With isolation, an arbitrary split can earn at most one. Thus the fraction of split inputs in a probability mixture is at least $\max(0,2W-1)$, before allowances for bias. The same bound applies to the fraction of exceptional trials if isolation itself can fail. There is no guarantee that a split will be visible. For $r_{ab}=.4a+.5b$ both inputs matter and $W=.5$. A reader supplied with parity can score one even in complete darkness. In the [leak example](blankchoice-data.csv) a change in the background alone gives .65.

## Two explicit instruments

1. **Stored analog action.** Convert each fraction into a calibrated charge, add admitted charges incoherently and use one binary transducer with silence probability $(1-d)\exp[-g(ax+by)]$. Here $d$ is the dark probability per gate and $g$ is dimensionless. This extra response law gives
$$
W=\tfrac12+\tfrac{1-d}{4}(1-e^{-gx})(1-e^{-gy}).
$$
At $x=y=.2$, $g=10$ and $d=.01$, this is .68504. The remaining 60% may stay at the center. The classical sweep supplies the two fractions. It supplies no law converting action into a click.

2. **Orthogonal optical modes.** Admit modes to an on/off counter that collects both without projecting onto a coherent sum. In one locked gate let $n,m$ be the numbers arriving before the switches. With independent efficiencies $\eta_1,\eta_2$, silence has probability $(1-d)(1-\eta_1)^{an}(1-\eta_2)^{bm}$, with a factor one for zero admitted photons. Hence
$$
4W-2=(1-d)\mathbb E[(1-(1-\eta_1)^n)(1-(1-\eta_2)^m)].
$$
This is the probability of registering both signal arms with separate independent detectors, times the probability of no dark event. It is an ensemble comparison. The one-bit reader records no individual coincidence. A diagonal measurement gives this equation even for states with number coherences. An ideal passive network with at most one excitation, including vacuum, unequal efficiencies and center loss, gives .5. At efficiencies .8 and $d=.01$, two photons in one arm give .5 and one photon in each gives .6584.

For a coherent input of mean 12.5 photons in a passive network with intensity fractions $x,y$, the two output counts are independent Poisson variables of means $12.5x,12.5y$. Efficiencies .8 give exactly the analog formula with $g=10$. Classical fluctuating intensities with the same conditional counting law give the same result. Comparing a coherent pulse to a single excitation changes the preparation.

### How a single photon fools the game

Prepare $(|10\rangle+e^{i\phi}|01\rangle)/\sqrt2$. Recombine the admitted paths at a balanced splitter and read only its plus output with unit efficiency and no dark counts. The click probabilities are $|a+b e^{i\phi}|^2/4$. Destructive interference gives $(0,.25,.25,0)$ in the order neither, right, left, both, hence .625. Constructive interference gives .375. A fresh random relative sign restores .5 for this one photon. Uniform relative phase averaging removes all terms with unequal arm number for a number-conserving measurement. Prevent interference in the instrument and verify with a phase scan. A coherent superposition alone does not justify assigning two pre-existing classical deposits.

## One fixed experiment and its limits

Use the [registered settings](blankchoice-protocol.md) on 2,000 scheduled attempts. Freeze the gate relative to a common launch trigger, with a fixed integration interval covering both arrivals. Use one any-click bit in that interval, no pairing across gates, and even on a missing report. Log all arrival times, dropped pulses, switch states and latched guesses for audit. Set pulse spacing beyond independently measured recovery and check afterpulsing under alternating bright and blank gates. No rejection of attempts based on any of these records.

Before testing, probe each arm with the other physically absent, including the blank, sweep phase and intensity, inject known pairs, and check electronics for leakage of the fresh bits. Check timing, channel mismatch, missed launches and dark counts independently. Characterize multiphoton probability per scheduled attempt with a separate number-sensitive reference. A low average contamination alone does not certify a conditional bound after every history. Unchecked conditional bounds would invalidate the advertised significance.

* Allow at most .004 change in conditional success probability from all imperfections together, with joint calibration failure risk .001. For the single-excitation comparison allow another .01 conditional probability of arbitrary contamination. The upper bound is then $.5+.004+.01/2=.509$. For an exclusive analog source the same cutoff is conservative.
* For power assume fresh uniform residual share each time, [70/30 sweep at duration 32](../PhaseRouting/FollowUp/certified.csv), the calibrated analog reader above and $0\le d\le.01$. The probability of both fractions at least .2 is at least $\beta=3853/8192$. The conditional success probability is at least $.5-.004+.99\beta(1-e^{-2})^2/4=.583032\ldots$. A drifting arbitrary reader has no such guarantee.
* Reject the exclusive or at-most-one model **with its isolation and calibration assumptions** from 1,088 correct guesses. The worst upper tail at .509 is .0009325. Adding calibration risk gives less than .002. The worst miss probability at the stated alternative is .0001926 rounded up before calibration risk. Only this comparison is confirmatory. No early stopping. No laboratory data.

Why does memory not spoil the tail? Given all past observations, a fresh fair unobserved coin makes each ideal win conditionally fair. The chain rule gives independent fair wins. For an upper bound $p$ generate each win from a fresh uniform draw below its conditional probability given the past wins. The same draws below $p$ produce independent Bernoulli variables dominating every win. Reverse the inequality for the power bound. This argument does not require independent detector states.

The [three-connection analog test](singlemeter.md) uses 500 launches with tighter knowledge of the meter. If two calibrated meters are available, direct [joint measurements](../PhaseRouting/FollowUp/experiments.md) preserve more information. These designs test different null hypotheses or use different calibrations. No optimal cost across instruments is claimed.

## Independent checks

Run **python3 LocalExchange/blankchoice.py** in the [replay environment](README.md#replay), seed 77010. The [number sum](blankchoice-checks.csv) refines the cutoff from 8 to 64 photons per arm for six held inputs, agreeing with the generating function within $10^{-8}$ at 64. Tiny signed omitted probabilities near zero reflect floating-point rounding. The [exact tails](blankchoice-trials.csv) are checked with 100,000 simulated batches per case. The [memory simulation](blankchoice-memory.csv) uses the previous click to select the occupied port and change the sensitivity, with time drift and 8% missed reports. In 10,000 batches the mean was .49994. Revealing parity on 10% of trials raised it to .54996. These are separate numerical checks.

The blank removes sensitivity to an unknown response curve under exclusivity. It leaves the physical isolation premise and the need to calibrate power. Neither an individual quantum of action nor a departure from quantum mechanics follows.
