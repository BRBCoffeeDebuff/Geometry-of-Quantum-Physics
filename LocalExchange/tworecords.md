# 88R · Two records without a visible threshold

[Index](README.md) · [Prior work and test design](tworecords-protocol.md) · [Program](tworecords.py) · [Data](tworecords-data.csv) · [Gate patterns](tworecords-trials.csv) · [Broken controls](tworecords-broken.csv) · [Replay](README.md#replay)

**Two 70/30 receivers can have exactly the right individual rates and still agree too often.** For independent choices, the two labels disagree on 42% of trials. If both receivers use the same random threshold one time in ten, they disagree on 37.8%. The threshold need never be observed. The trick is to make a second preparation that looks identical to any ordinary joint quantum measurement but removes the threshold's influence.

The repeated threshold is an **additional hypothesis**. The single-measurement race does not say that two sources use the same draw. We test this extension because it makes a stronger prediction. The underlying equivalence of preparations is established physics.

![Pair frequencies and the expected drop in opposite isolated clicks as more trials share a threshold](tworecords.png)

## What the apparatus sees

In one laboratory prepare one photon in each of two separate paths or time slots A and B. Each photon has a two-mode label 0 or 1. Use two private procedures, chosen with a fresh fair bit after heralding and before every gate.

* **Wave.** At A send $\sqrt{1-p}|0\rangle\pm\sqrt p|1\rangle$ with a fair sign. At B do the same with gain $q$ and an independent sign.
* **Basis.** At A choose $|1\rangle$ with probability $p$ and $|0\rangle$ otherwise. At B make the analogous independent choice with $q$.

Do not transmit the procedure or random bits by a side channel. Both inputs must match in all other accessible degrees of freedom. Record every gate, including empty gates, singles, multiple clicks, port labels and times. Let $H=1$ only for an isolated click at each station in opposite ports. Otherwise $H=0$. Compare the two rates per scheduled gate, basis minus wave.

**Standard prediction.** The sign average cancels the off-diagonal terms separately. Both procedures prepare
$$
 \rho=\operatorname{diag}(1-p,p)\otimes\operatorname{diag}(1-q,q).
$$
Any record event has probability $\operatorname{tr}(\rho E)$ for the same effect $E$. The contrast vanishes for every recorded pattern, even with a joint receiver, common dark bursts or entangled detector memories independent of the current randomization. With memory the equality must hold conditional on the past. A classical simulation using independent randomized path labels also has zero contrast. A classical field detector given exact powers can tell a split pulse from a whole one. Such access changes the input.

**Shared comparison.** On each wave trial the labels are $1\{X<p\},1\{Y<q\}$. With probability $r$ use $Y=X$ and otherwise draw independently. Both shares are uniform. Thus the probability of two labels 1 is $pq+r[\min(p,q)-pq]$. In the basis procedure each gain is either zero or one so even a common share has no influence. The drop in true disagreement is $2r[\min(p,q)-pq]$. The effect vanishes at a pure endpoint. Nothing has been inferred about how the original intermediary might produce two such shares.

## A concrete detector model

Use one prespecified gate per herald, separated by more than full recovery. Count only coincidences inside the common gate, with no retrospective pairing. For each true label take transmission and detection probability $\eta$ and independent false-alarm probability $d$ on each port in that gate. With a single photon the probabilities of a correct isolated record, wrong isolated record, empty gate and double click respectively are
$$
 c=[\eta+(1-\eta)d](1-d),\quad w=(1-\eta)d(1-d),\quad
 (1-\eta)(1-d)^2,\quad [\eta+(1-\eta)d]d .
$$
Use matched independent readouts for the numerical alternative. A pair with distinct true labels contributes $c^2+w^2$ to the event probability, and equal labels contribute $2cw$. The measurable contrast is therefore
$$
 \Delta=2r[\min(p,q)-pq]\,\eta^2(1-d)^2 .
$$
The quantum zero requires no independence of the readouts once the full inputs match. The numerical size for the alternative does. A separately measured joint response may replace the product transfer matrix. Without an informative detector a null signal is uninformative.

At $p=q=.7,r=.1,\eta=.72,d=.0001$ this gives .217725 in the basis procedure and .195956 in the wave procedure. The difference is **2.177 percentage points**. [All 16 pairs](tworecords-trials.csv) use a two-bit mask at each station, where 0 means silence, 1 the first physical port labeled 0, 2 the port labeled 1 and 3 both.

## A test with memory and imperfections

For gate $i$ set $V_i=(2B_i-1)(2H_i-1)$ with $B_i=1$ for the basis procedure. Given the past its mean is the contrast in that gate, and $-1\le V_i\le1$. For $N=200000$ trials fixed in advance, Hoeffding's conditional exponential bound gives a two-sided 95% interval for the average conditional contrast of half-width $\sqrt{2\log(40)/N}<.00608$. No independent-detector assumption enters this bound. Labels must remain private during each gate and fresh conditional on past data.

For this single contrast use the following example specifications, **not measured calibrations**. Require an independently certified total systematic allowance of .003 for each model, covering preparation, extra photons, readout and gate selection. A fraction $u_B,u_W$ of arbitrary faulty pairs in the two procedures can cost up to $u_B+u_W$ by boundedness of $H$. Trace distance of the remaining complete prepared states bounds their contribution to the quantum contrast. Test gain and phase settings independently with interferometry, pair statistics with number-resolving monitors, false signals on blank gates, and timing and recovery with randomized delays. Bound side signals and correlations with the choice bit. Use a joint calibration confidence allocation if the allowances are statistical.

With deterministic bounds, reject the matched quantum input model for $|\bar V|>.00908$. Reject the specified reuse prediction for $\bar V+.00908<.021768$ at the stated parameter values, replacing the right side by a conservative independently calibrated minimum in practice. Both comparisons use the same interval. When $\bar V=0$ the ideal transfer factors and allowance would limit $r$ to about .0418. This says nothing about independently refreshed thresholds. Other patterns and settings are diagnostics here.

## Attempts to break the comparison

* Use the **same sign** at A and B. Each individual density matrix still matches. The joint state retains both off-diagonal pairs. Its trace distance from the basis ensemble is $2\sqrt{p(1-p)q(1-q)}$, attained by measuring disagreement after two balanced real mixers. At 70/30 that is .42, far larger than the signal under study.
* Supply two identical photons from the same single-site preparation, including its choice of sign or basis. One photon in each output now has probability $2p(1-p)$ for the wave and zero for the basis. Matched single-photon averages cannot exclude this artifact.
* Reveal the procedure label. The two complete inputs can be orthogonal, and a receiver can fabricate any contrast up to one. Identical marginal gains alone are insufficient.

Run **python3 -B LocalExchange/tworecords.py**. Seed 88301, 400,000 trajectory draws per preparation and case. The primary simulated difference was .0217975 with standard error .0009054. All patterns satisfied the registered tolerance. Independent density matrices and an entangling analyzer followed by correlated classical readout agreed within $2\times10^{-16}$. The [broken controls](tworecords-broken.csv) were checked separately. These are simulations. There is no experimental anomaly.

A more serious problem for the extension is that two different ensembles can be prepared remotely in the usual quantum description. A visible change in the unconditional joint records could then transmit a message. We must specify what the shared rule does under remote preparation before treating it as viable physics.
