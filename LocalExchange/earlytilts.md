# 80W · Same rates, different time records

[Index](README.md) · [Prior work and test design](earlytilts-protocol.md) · [Program](earlytilts.py) · [Data](earlytilts-data.csv) · [Records](earlytilts-records.csv) · [Grid](earlytilts-grid.csv) · [Trials](earlytilts-trials.csv) · [Design](earlytilts-risk.csv) · [Replay](README.md#replay)

**Both models give 4.98 disagreements in 100 launches. Both can give the very same clock readings. Now count how often the signs disagree *and* the clock is early.** A calibrated ideal qubit gives 3.46 such launches per hundred. The proposed smooth stop gives zero. In that device only arrows well away from the decision boundary can finish early. Neither of two small tilts can change their signs.

![The two overall rates coincide. The rank stop puts all disagreements in the late group at .45 radians.](earlytilts.png)

This is a way to challenge a particular explanation of measurement. The alternative requires an independently justified link from its internal clock to a recorded signal, and a sign response of a hidden arrow at the second instrument. We have no evidence for those premises in a quantum apparatus.

## One local experiment

Prepare a pure two-level system in direction $s$ transverse to $n$, for example a spin along $x$ measured along $z$. On each heralded launch record the binary sign $Y$ and the first instrument's completion time $\tau$ in seconds. Choose the deadline from an independent calibration of the proposed relaxation rate $\gamma$. Store the flag $E=1$ if $u=\gamma\tau\le1$. **After the first record**, choose a fair private coin $C=\pm1$ for the second analyzer,

$$
 b_C=n\cos\theta+C e\sin\theta,\qquad e\perp n,\quad |e|=1,\quad\theta=.45\ {\rm rad}.
$$

Report $Z$ and count $L=1_{\{E=1,Z\ne Y\}}$. Design for an isolated two-level output with controlled free evolution and the same calibrated final analyzers in every time bin. Retain complete launch identifiers, times, choices, signs and failures. A timeout, missing sign or unreadable flag requires an explicit error charge. Do not select coincident pairs. The example uses a nondestructive first spin reading, so no photon counting conversion is assumed.

### The conventional bound is known

Given any early record ending in sign $y$, the averaged qubit disagreement effect is

$$
 \frac12\sum_{c=\pm1}\frac{I-y\,b_c\cdot\sigma}{2}
 =\frac{I-y\cos\theta\,n\cdot\sigma}{2}
 \ \ge\ q I,\qquad q=\sin^2(\theta/2).
$$

This is [Ren and Fan's Eq. (6)](earlytilts-protocol.md) for separation $2\theta$, here $0<\theta<\pi/2$. Thus $P(L=1)\ge qP(E=1)$ even if the output qubit state depends arbitrarily on the clock, the sign and preceding records. The usual projected state along $yn$ attains equality. Its clock distribution is supplied separately for this comparison. For just one known last direction an eigenstate aligned with it could give zero errors. Leakage of the coin, setting-dependent evolution before readout, or additional modes with a different response invalidate the bound unless included in calibration.

### What the stopped arrow predicts

Use the specific [rank rule of 80V](relaxclock.md), with incoming absolute height $t$ and final $v=\sqrt{F(t)}$ around the reported pole $Yn$. The elapsed time is $u=\ell(v)-\ell(t)$, where $\ell(z)=\log(z/\sqrt{1-z^2})$. An arrow with $v>\sin\theta$ agrees for **either** tilt, since its signed projection is at least $v\cos\theta-\sqrt{1-v^2}\sin\theta$.

Even with angle error .01, both thresholds are below .45. Suppose $v\le.45$. Since $F(t)\ge t$, we have $t\le.45^2$. On this interval $f(t)=(4/\pi)\sqrt{1-t^2}>1.24$, so $t\le v^2/1.24$. Hence

$$
 e^{2u}=\frac{v^2(1-t^2)}{t^2(1-v^2)}
 \ \ge\ \frac{1.24^2-v^4}{v^2(1-v^2)}
 \ \ge\ \frac{1.24^2-.45^4}{.45^2(1-.45^2)}
 \ > e^{2(1.02)}.
$$

This excludes every disagreement for the early flag even with an absolute clock error of .02 relaxation times. Conversely every $.25\le t\le.90$ qualifies as early even under that error. Use the single minimum proved in 80V and the two endpoint durations, both under .98. This interval alone supplies .64765 of all launches. The exact early probability is .6957283. At the registered angle $q=.04977645$, the ideal joint prediction is .03463089 against zero. The full time-integrated sign table agrees by construction.

## What can fail

A delayed public announcement is different from the actual stop. Deliberately shuffling the **recorded** clock among launches preserves the sign law and removes the distinction. Shuffling the actual motion durations instead changed the sign law in [80V](relaxclock.md). The inaccessible motion by itself predicts no joint observation. Nor does the zero-disagreement argument apply to every other stopping rule. Pure projectors prescribe no absolute completion time.

The proposed test needs separate timing checks of the trigger and end signal against an external reference, a rate estimate from isolated dynamics, variation of known delays, and independent calibration of each final effect on a spanning set of input states across the time range. Check dark or stale signs, reset intervals, clock drift, missed or duplicated identifiers, setting delays and stray degrees of freedom. If the claimed two-level input space cannot be justified, the calibrated two-level conclusion is unavailable. No test of quantum theory follows from building an ordinary classical sphere and a sign detector.

### Prospective decision with errors

Use 1,500 independent identically prepared launches and a fixed timing protocol. Assume the above clock and angle bounds for the arrow and .002 operator norm error on the averaged qubit effect, including coin imbalance. Allow a further .004 absolute error in disagreement probability **conditional on early**, separately justified under each model. For uncertain flags use independent monitoring and worst-case completions of the whole record, including the early count. Challenge a model only when every allowed completion rejects it. The quoted powers assume resolved flags and bounded remaining corruption. Unknown or excessive losses can make this inconclusive.

* At least 825 early and at most 18 early disagreements challenges the calibrated qubit description. For any given count of early launches at least 825 the binomial lower-tail risk is at most .000542 using $q-.006$. This holds also without specifying the early probability.
* At least 19 early disagreements challenges the rank stop. The adverse binomial upper tail using .004 on all 1,500 is .0000167. Under the rank clock the probability of fewer than 825 early is below $3\times10^{-15}$. Under the ideal matched clock it is below $8\times10^{-33}$. These and the tail risks bound missed decisions in the specified alternatives. Low early exposure and few disagreements alone are inconclusive.

The two directional false challenges sum to less than .00056. Other angles, cutoffs and controls are exploratory. These are conditional design risks, separate from systematic uncertainty and the wider program of model searches.

## Checks

Run `python3 -B LocalExchange/earlytilts.py` in the [replay environment](README.md#replay), seed 80023. Integration over final squared height uses conditional longitude error $\arccos(\min(1,v\cot\theta/\sqrt{1-v^2}))/\pi$. A separate simulation lifts a random disk coordinate, evolves by the polar solution and takes actual vector signs. Matrix diagonalization checks the operator bound. Midpoint sums through 62,500 points agree to .00003. Among 400,000 simulated launches the early disagreement fractions were zero, .0348525 and .0352425 for rank, projection and shuffled flag respectively. The latter two have sampling standard errors about .00029 each. The held-out .41-radian run also has zero early disagreement for the rank stop. Shared draws make the columns dependent.

**Decision.** The timing record can distinguish two fully specified rules with identical ordinary rates. The projector uses fewer ingredients. Try changing how the initial disk supplies both the clock and the state, and see which assumptions really caused the distinction.
