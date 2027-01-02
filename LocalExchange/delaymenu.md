# 78Y · A finite menu of delays

[Index](README.md) · [Prior work and test design](delaymenu-protocol.md) · [Program](delaymenu.py) · [Data](delaymenu-data.csv) · [Exact checks](delaymenu-integer.csv) · [Controls](delaymenu-controls.csv) · [Samples](delaymenu-samples.csv) · [Photon law](delaymenu-photon.csv) · [Design](delaymenu-trials.csv) · [Replay](README.md#replay)

**An imperfect clock can help, if the light itself arrives at a less predictable time.** Give a controller 100 possible delays spaced 10 picoseconds apart. A reader with a precise clock can recognize a 4 ps shift with certainty. Every arrival has the same remainder on division by 10 ps until we change the path. Adding noise to an electronic log after the reader answers leaves that information in its hands.

Now randomly shift the *pulse* before it is observed. The peaks can merge until almost the only clue is a sliver at the ends of the whole range.

![For 2 ps jitter the grid remains visible. With an 8 ps jitter scale the pulses nearly agree in the middle. The finite ends still matter.](delaymenu.png)

In the example the best possible difference between two firing probabilities falls from 100 percentage points to about **0.40 percentage points**. The same variance of physical timing errors can also give the reader perfect knowledge of the path. The shape and secrecy of the fluctuations are doing the work.

## An apparatus hypothesis

Use [the seven settings of 78R](twotimes.md) with one group B, C, D sharing a total delay and A using an independent one. For each group choose a uniform integer from 0 through 99, multiply by 10 ps and add 5 ps. Add 1000 ps at A. Independently add a centered Gaussian displacement of scale 8 ps conditioned to lie between −40 and 40 ps to each group. Add fixed latency above 40 ps to both, subtracting it from reported times. The two target intervals now overlap slightly. Use separate delay banks on the outgoing groups so no negative path is needed. All three public receivers must get the same displacement.

Condition on pre-existing fields, reader state, shared instructions and clocks. Require the stated joint law even after conditioning. The controller acts on the **whole** waveform by translation. Its internal setting must leave no other trace, including in a pulse's amplitude, spectrum or auxiliary modes. Repeated occurrences of a path may have calibrated additional differences up to 4 ps. This is a design assumption. The [measured propagation losses in the literature](delaymenu-protocol.md) illustrate why a physical implementation would be demanding.

## A finite ruler inequality

Measure time in units of one step $h>0$. Write $U$ uniform on $\{0,\ldots,M-1\}$, $J$ independent with an even density $g$ nonincreasing on $[0,\infty)$ and finite first absolute moment. Let $d=|\Delta|/h$. Write $V$ for the total variation between the laws of $U+J$ and $U+J+d$, the largest possible change in acceptance probability over all yes/no decisions. Let $v$ be the same distance for $J$ and $J+d$ **after reduction modulo one**. Then
$$
 \boxed{v\le V\le\min(1,v+d/M).}
$$
Constant origins cancel. The proof also works for symmetric unimodal weights on a common subgrid with an aligned displacement. A uniform jitter over one complete cell makes the full time uniform on an interval of length $M$. For $0\le d\le M$ this realizes $v=0$, $V=d/M$, so the coefficient cannot be reduced in general.

**Proof.** The remainder is itself a permitted observation. This gives the lower bound. For the upper bound write a time as $u+k$ with $0\le u<1$ and $k$ integral. Fix $u$ and compare the masses per unit $u$ *before* adding $U$,
$$
 a_k=g(u+k)-g(u+k-d).
$$
Positive terms are to the left of $d/2$ in the time coordinate and negative ones to its right, by symmetry and monotonicity. Cancel the common densities first. Pair positive with negative mass at this same $u$ until only one sign remains. Such a pairing can use the product of the positive and negative masses divided by the larger of their totals, with zero pairing if both vanish. This gives measurable weights and leaves $|\sum_k a_k|$ unmatched.

A pair at $i<j$ of weight $b$ becomes two identical blocks of $M$ points displaced by $j-i$ steps when we add $U$. Its contribution to half the absolute difference is $b\min(1,(j-i)/M)$. The sum of the upper estimates $b(j-i)/M$ is at most
$$
 \frac1M\sum_k (d/2-u-k)a_k.
$$
Each pair contributes its exact distance times its weight to the numerator, and unmatched terms contribute nonnegatively. The leftover of one sign contributes $|\sum a_k|/2$ to half the absolute difference. Use the triangle inequality and integrate over $u$. The leftover integrates to $v$. The other integral has numerator
$$
 \int_{\mathbb R} (d/2-t)[g(t)-g(t-d)]\,dt=d,
$$
by translation. This proves the bound. In particular we avoid paying for a full extra tick at each end when the calibrated error is much smaller than a tick.

## What the particular noise buys

For untruncated Gaussian jitter of scale $s$ in step units, the wrapped density has cosine coefficients $2q^{k^2}$ at positive integers $k$, where $q=e^{-2\pi^2s^2}$. This is the [usual wrapped normal formula](delaymenu-protocol.md). Half the integral of the absolute change in each term is at most $4q^{k^2}/\pi$, since the mean absolute cosine is $2/\pi$. Use $k^2\ge1+3(k-1)$. Truncating at five standard deviations changes each law in TV by $2\Phi(-5)$ at most, including after wrapping. Thus
$$
 V\le \frac dM+\frac{4q}{\pi(1-q^3)}+4\Phi(-5).
$$
At $s=.8,M=100,d\le.4$ this is below **.004006**. A direct numerical integration at $d=.4$ gives .00400335. At $s=.2$ it gives .5509343. These are bounds and calculations on a single path. We have not assumed that every reader can simultaneously achieve them.

For the full experiment use the [signed-count lower bound](twotimes.md#the-cost-of-finite-time-windows) with $D=8(.004006)$ and $r=.004006$ since the two clocks are independent. The wave family must average at least $(1-D-r+2Dr)/7=.13774325$ to the displayed precision. This is a lower bound. The [exact uniform optimization](privateerror.md) does not directly apply to these nonuniform clocks.

## What fails

* **Matched variance.** Let $s_*^2$ be the variance of the truncated jitter in step units, about .640. Choose $J=-1,0,1$ with probabilities $s_*^2/2,1-s_*^2,s_*^2/2$. This matches both first and second moments. The remainder is fixed, so a shift of .4 is perfectly visible. The same happens if the reader can subtract a disclosed displacement. Logging a noisy timestamp after a flag cannot undo that flag.
* **No single peak.** Choose equal mass at two times separated by $M+1/2$ steps and shift by half a step. The two remainder distributions agree exactly. All full arrival times are disjoint, giving $V=1$ despite $v=0$. Giving each mass a smooth width with radius below a quarter step preserves this failure. With $M=100$ a misuse of the bound gives .005. Symmetry alone is insufficient.
* **Continuous control remains.** A uniform displacement within each cell gives precisely the old uniform clock. More general physical noise can work, but introducing a continuous random variable still requires a physical origin and independent calibration. Even a known group law averaged over many runs may fail conditionally on prior variables.

## Photon calculation and checks

Use the same photon state $(0,1,-1,0)/\sqrt2$, seven mixers, offsets and .95 efficiency as in 78R. The optical intensity spread of 50 ps and the timestamp noise of 30 ps give conditional standard deviation $\sqrt{50^2+30^2}$ ps. For each supported path square its projection, integrate the normal distribution for the recorded time from −250 to 2250 ps given the total delay, average over that delay and multiply by .95. The remaining probability is blank. The guard and multiple probabilities vanish in this ideal comparator. The [20 path entries](delaymenu-photon.csv) give mean cost .050000108. All records count.

Allow .005 conditional probability of a whole-record fault on each side, at cost up to two. The protected predictions are at least .12774325 versus about .06000011. With the [existing 78R threshold](twotimes.md#falsification-and-limits) of at most 183 errors in 2,048 launches, the same conditional concentration calculation gives a sampling risk below .000906 and power above .99890. This is a feasibility check for an alternative controller. A future test must choose the controller before collecting data and certify its assumptions within the original joint calibration allowance. No second test or additional significance allocation has been made.

**Replay** with **python3 LocalExchange/delaymenu.py** in the [recorded environment](README.md#replay), seed 78025. The first discrete test loop supplied only 8,360 cases and stopped at the registered size check. Adding two menu lengths brought this to 12,540 exact convolution comparisons, all within the inequalities. On 120 continuous cases including the held-out menu sizes, 500 and 5,000 bins per step differ by under $2\times10^{-7}$. The independent quadrature of absolute density differences is slower to converge at crossings. Orders 48 and 192 differ by up to .000232. Order 192 agrees with the finer bin calculation within .000016. The proof supplies the bound independently. The two photon integrations, direct truncated quadrature and full Gaussian convolution minus the two tails, agree within $10^{-8}$. In [200,000 simulated pairs per selected case](delaymenu-samples.csv) the largest difference from the integrated prediction is below .0026. The simulation alone cannot resolve the small correction to .004.

This replaces one precisely uniform optical control with a finite menu and a hypothesis about underlying physical fluctuations. It does not simplify the photon prediction or explain a quantum of action. Can any finite calibration of the time distribution justify this protection without a shape assumption?
