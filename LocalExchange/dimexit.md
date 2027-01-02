# 90T · How dark can the difference exit be?

[Index](README.md) · [Prior work and test design](dimexit-protocol.md) · [Program](dimexit.py) · [Data](dimexit-data.csv) · [Reconstructions](dimexit-waves.csv) · [Controls](dimexit-controls.csv) · [Power](dimexit-power.csv) · [Replay](README.md#replay)

**Two waves can cancel only to the extent that their amplitudes match.** Read their energies separately on some launches. On other launches subtract them in a balanced mixer and read just that exit. If the first pair of readings is 0.81 and 0.01, the amplitudes have lengths 0.9 and 0.1. Subtraction leaves length at least 0.8 before the splitter normalization. The difference exit must receive at least $0.8^2/2=0.32$.

A surprise switch makes this useful across separate launches. An equal superposition of one photon gives a whole deposit in one of the two direct arms and a dark difference exit in the other setting. This defeats the simple wave account **if** the readings faithfully measure energy, including small energies. The argument does not derive the whole deposit.

![Allowed difference energies from two direct readings and the predicted rates with a photon source](dimexit.png)

## Two settings, no shutter

Use two narrowband modes at one carrier. They may be the early and late parts of a pulse after lossless sorting and delay. Choose the setting with a fresh fair coin after preparation. Take $Q$ as the unit of energy. Measure
$$
 (x,y)=(\min(1,\|A\|^2),\min(1,\|B\|^2))
 \quad\text{or}\quad
 z=\min(1,\|A-B\|^2/2).
$$
No upper bound on input strength, specified absorption curve, common stopping history or measurement of the bright exit is needed. There is a substantial price. The direct measurements have to see the actual paired energies up to their cap. Check optical isolation, relative gain, mode coverage, detector recovery and saturation. A receiver free to discard arbitrary portions is outside this test.

Define $r=\sqrt x,s=\sqrt y$. The **entire** allowed interval $I(x,y)=[l,h]$ is
$$
 l=(r-s)^2/2,\qquad
 h=\begin{cases}
 \min(1,(r+s)^2/2)&\max(x,y)<1,\\
 1&\max(x,y)=1.
 \end{cases}
$$
The triangle inequalities give both limits for unsaturated readings. Clipping lengths at one can only bring them closer. Scalar fields of lengths $r,s$ with variable relative phase give every intervening value up to the ordinary upper limit. If a saturated reading permits a greater length, increase it with opposite phase until the desired value is reached. This also covers a zero arm and two saturated readings. Thus the construction is sharp even without extra modes.

* A quick mean check is $\mathbb E l\le\mathbb E z\le\mathbb E h$.
* A direct pair at least .81 versus at most .01 requires $z\ge.32$. Hence the frequency of this event, either way around, cannot exceed the frequency of $z\ge.25$. Even a calibrated power division between .45 and .55 suffices since $(.9\sqrt{.45}-.1\sqrt{.55})^2>.25$. This uses the same mixing on every admitted mode.
* A threshold flag is a different observation. Give the two arms energies 1.01 and .99 at a threshold of one. The first fires alone and the difference exit stays below threshold. Substituting flags for energy readings makes ordinary waves look incompatible.

## What the full distributions add

Suppose half the direct pairs are $(.81,.01)$ and half $(1,1)$. The first half need $z$ between .32 and .50. The second half allow any value. Suppose $z$ is zero or one with equal probability. Its mean .5 lies between .16 and .75. Even the separate lower and upper cumulative distribution bounds pass. **Half the data are still impossible to match.** There is no mass at all in the required middle interval.

Let $\mu$ be the direct-pair law and $\nu$ the difference law. The exact condition is
$$
 \Pr_\mu\{I(x,y)\subseteq J\}\le\nu(J)
$$
for every closed subinterval $J$ of $[0,1]$, including singletons. Necessity is immediate. For sufficiency take a compact set $K$. Its relatively open complement is a countable disjoint union of intervals. The inequality extends to each of these by exhaustion from within by closed intervals, since $I$ is compact. Connectedness puts any $I$ missing $K$ in one such component. Sum and complement to obtain $\nu(K)\le\Pr(I\cap K\ne\varnothing)$. [Artstein's theorem](dimexit-protocol.md) gives a coupling supported on $z\in I$. Condition on $I$ to attach the original direct pair and use the scalar construction. This is an ensemble existence statement for the specified observations. A known source, multiple phases or additional monitors could exclude the ensemble.

For finite exact distributions add every interval endpoint to the list of possible difference readings with zero extra mass. Feed each direct atom to the columns in its interval with unrestricted edge capacities. The source and sink capacities are the observed probabilities. For any selected set of columns the mass forced into it minus its available mass is a deficit. A minimum cut puts every row wholly supported there on the source side, so the **largest deficit equals the least unmatched probability**. Each set is a disjoint union of runs. Every forced row belongs wholly to one run. Thus one can maximize the sum of deficits of disjoint runs by taking or skipping the last run on each prefix. The largest single interval alone need not give the total deficit. The [separate case](dimexit-controls.csv) gives .5 from one interval and 1 from two. For finite precision, enlarge each input window to include its calibration uncertainty and allow every compatible output bin. Taking bin centers as exact can produce false exclusions.

## One predeclared rejection rule

Give +1 for the direct event specified above or for $z<.25$ in the mixed setting. Give −1 otherwise, including missing records. The conditional mean is at most zero for the ideal classical model, even with memory. With 500 launches, reject the joint premises if the mean exceeds $.03+2\sqrt{\log(200)/1000}=.17558$ approximately. The one-sided Hoeffding risk is .005 provided all upward systematic shifts together are at most .03. Verify this independently with the full input range, including light below the lower threshold and the resolution near zero. The distribution search is illustrative. It does not add tests to this decision.

For comparison use a standard heralded source with 0, 1 or 2 photons in proportions .09, .90 and .01. Each has energy $\hbar\omega=Q$, common input transmission $\eta=.8$, and independent splitting given the number, as for a single populated mode in linear optics. Use direct probabilities .5 and .5 and a calibrated difference probability .01. Each recovered port adds a spurious unit independently with probability .001 in the same fixed collection window. Use a guard longer than recovery, log late energy and keep all failed gates. This is an idealized energy-resolving model clipped after collection. With $B(w,j)=.999^j\sum_n p_n(1-\eta w)^n$, the direct blank probability is $B(1,2)$, either specified single is $B(.5,1)-B(1,2)$ and the rest are coincidences. The monitored mixed event has probability $1-B(.01,1)$. The same silence formula gives the other mixed port and coincidence if both are monitored. The direct event rate is .726214, against .008352 in the audit. At $\eta=.2$ exact nominal power is only .57330. Common pre-choice attenuation is different from a detector that sometimes loses energy after the choice.

## Checks and decision

Run **python3 -B LocalExchange/dimexit.py** in the [pinned environment](README.md#replay), seed 90020. Direct reconstruction of 3988 scalar wave pairs and 100 random histogram comparisons against a separate linear program passed at $10^{-8}$. An initial tolerance-based grid double-counted endpoints differing by $7\times10^{-18}$. The finite problems now use canonical coordinates rounded to 12 decimal places and exact grid comparisons. The initial power code doubled the signed score. Checking its expectation against the direct difference corrected the normalization before reporting. Each scenario uses 20000 binomial simulations beside the exact forecast.

**Decision.** Two settings and three calibrated energies suffice. Standard optics with the one-photon state gives the probabilities by a single projection. Our wave test makes a different assumption about what an energy meter can see on an individual launch. The next difficulty is whether actual binary detectors can support a comparable test.
