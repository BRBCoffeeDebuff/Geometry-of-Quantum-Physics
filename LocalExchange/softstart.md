# 82R · A weak first reading improves the next choice

[Index](README.md) · [Prior work and test design](softstart-protocol.md) · [Program](softstart.py) · [Data](softstart-data.csv) · [Stages](softstart-stages.csv) · [Checks](softstart-checks.csv) · [Slope](softstart-slope.csv) · [Search](softstart-search.csv) · [Controls](softstart-controls.csv) · [Budget](softstart-budget.csv) · [Trials](softstart-trials.csv) · [Replay](README.md#replay)

Send a little of the signal to a detector with a known reference wave. Either result leaves all three phases possible. It still changes which phase we should try cancelling next. That modest head start beats [even infinitely many exact cancellations](firsthit.md) for **every fixed positive finite signal strength** if the receiver can switch fast enough and has enough reference light.

At one mean signal photon, spend 1% on this question. If the first detector stays quiet, try cancelling phase 0. If it fires, try phase 2. At the next firing, switch to phase 1. With 512 equal later slices the average overlap of the three pairs of record distributions drops from 0.280911 to **0.279267** under ideal displacement. Smaller overlap means easier discrimination. We already know a [joint measurement](sharedtriple.md) can reach 0.223130 at this brightness. The first reading closes only a small part of the gap.

![Change in overlap as the probe portion and the number of later slices vary. Overspending on the first reading or switching too slowly can lose the advantage.](softstart.png)

The left plot uses the limit of fast subsequent tests. The right uses the best first amount on each displayed mean's full [search grid](softstart-data.csv), held fixed while varying the number of later tests. These are deterministic calculations.

## How to put a price on the first reading

Take coherent amplitudes $\sqrt\mu\,\omega^i$ for $i=0,1,2$ with $\omega=e^{2\pi i/3}$. Score the complete record including quiet trials by the average of the three unsquared classical affinities $\sum_h\sqrt{P_i(h)P_j(h)}$. The [exact-only result](firsthit.md) gives the infimum
$$
 B(\mu)=r(4-r)/3,\qquad r=e^{-3\mu/2}.
$$

Give the first measurement mean signal $x$ and add amplitude $-Ae^{i\phi}$. Write the likelihoods for silence and a click as
$$
 p_{0i}=\exp[-|\sqrt x\,\omega^i-Ae^{i\phi}|^2],\qquad p_{1i}=1-p_{0i}.
$$
Let $b_{y,ij}=\sqrt{p_{yi}p_{yj}}$, $W=\sum_y\sum_{i<j} b_{y,ij}$ and $M=\sum_y\min_{i<j}b_{y,ij}$. These are joint weights, without division by the probability of the observed result. Use $u=\mu-x$ for subsequent exact tests and $v=e^{-3u/2}$.

**Conditional optimum.** For $n$ equal later slices, the best available score with this first on/off detector and only exact cancellations later is
$$
 F_n=\frac v3\left[W+(1-v)e^{3u/(2n)}M\right].
$$
Allowing arbitrary later divisions and arbitrarily many stages gives the infimum $F_\infty$ with the exponential factor replaced by one.

To see this, fix $y$. When cancelling one label, the pair of untested labels keeps its weight. Both other weights acquire the usual slice factor $e^{-3d/2}$ after summing the children for a slice of size $d$. As in [82Q](firsthit.md), discount by the factor for the remaining signal. The initial cost is $v\sum b_{y,ij}$. Follow only the path with no **later** clicks. At step $j$, each likelihood so far is at least $p_{yi} t_{j-1}^2$, where $t_j$ is the exponential factor through later slice $j$, $t_0=1,t_n=v$. The untested pair has weight at least $t_{j-1}^2\min b_{y,ij}$. Its unavoidable extra cost is at least
$$
 v\min b_{y,ij}\left[\Delta_j+\Delta_j^2/t_j\right],\qquad
 \Delta_j=t_{j-1}-t_j .
$$
All other costs are nonnegative. Cancel the most likely label until the first later click. This attains the lower bound, since the smallest pair consists of the two untested labels. Then cancel a survivor so the untested pair includes the impossible label and all additional costs vanish. Sum over $y$. For equal slices $\Delta_j/t_j=e^{3u/(2n)}-1$, giving the formula. Any partition has nonnegative square penalty and equal slices drive it to zero. A recorded uniform cyclic permutation of the whole policy including the probe phase attains the same score on each pair.

## A gain proportional to field amplitude

Fix $0<A<\infty$, set $a=e^{-A^2}$, $d_i=\cos(2\pi i/3-\phi)$, and expand at fixed $\mu>0$. Then
$$
 p_{0i}=a+2Aa d_i\sqrt x+O(x).
$$
Both outcomes have positive limiting weight. The linear terms in field amplitude cancel when summing the two outcomes for each pair, giving $W=3+O(x)$. Taking the smaller pair separately on the two branches keeps a linear effect. Since $\sum d_i=0$,
$$
 M=1-Aa(\max d_i-\min d_i)\sqrt x+O(x).
$$
Also $v=r+O(x)$. Hence
$$
 B(\mu)-F_\infty=
 \frac{r(1-r)}{3}\,A e^{-A^2}(\max d_i-\min d_i)\sqrt x+O(x).
$$
A difference of two projections cannot exceed the chord length $\sqrt3$. Take $\phi=\pi/6$ along a chord and $A=1/\sqrt2$ to maximize the positive leading coefficient by differentiation. The quiet branch then favors 0 and the click favors 2. For sufficiently small positive $x$ the gain is strict. Fix such an $x$ and take finite $n$ sufficiently large. This order of choices matters. At vacuum there is no gain. The displacement optimization concerns this leading coefficient for a fixed binary probe only.

## What the hardware pays

Bright reference light and timing are separate resources. With signal intensity transmission $\eta<1$ into the read port of a beam splitter, put amplitude $-Ae^{i\phi}/\sqrt{1-\eta}$ in its auxiliary input at the probe. Use the appropriate cancelling amplitude of magnitude $\sqrt{\eta d/(1-\eta)}$ in each subsequent slice and ignore the other port. This uses auxiliary mean photon number
$$
 R=\frac{A^2+\eta(\mu-x)}{1-\eta}.
$$
In the score replace $x,u$ by $\eta x,\eta u$. Continuity at unity guarantees a finite reference suffices for a strict finite witness. For the opening example $\eta=0.999$ requires 1,489.01 auxiliary photons on average and gives 0.279661, below the ideal exact-only floor. At 0.99 the cost falls to 148.01 but the score rises to 0.283239. The benefit disappears. This comparison fixes signal energy, with no claim of economy at fixed total energy. In the ideal probe alone the added intensity is 50 times the first signal intensity in this example.

## Checks and a controller test

Run `python3 LocalExchange/softstart.py` in the [recorded environment](README.md#replay), seed 82018. Direct propagation of every bit string through eight later stages and a separate compression by first later hit agree with the formula to $10^{-9}$. After two later hits at most one label remains, so merging those records costs no pair overlap. The compressed calculation extends to 16,384 stages. The five [slopes](softstart-slope.csv) agree to $10^{-6}$ at $x=10^{-12}$. A search over 62,511 displacements per probe size approaches the predicted angle and amplitude within one grid step at $x=10^{-10}$. Exact cancellation, no reference, erasing the first record with a frozen schedule, and keeping it while refusing to adapt all lost at the selected grid points. The search does not bound general feedback.

For a **separate calibration**, use the opening probe and only four equal subsequent tests with known input 0. Score a launch if both the probe and first later detector fire. With ideal response its probability is $p_{1,0}(1-e^{-3(0.99)/4})=0.168368$. A receiver always following the quiet branch predicts zero. Count all launches. Reject the responsive prediction below 0.084184. With independent launches and absolute bias at most 0.002 per prediction, 341 trials suffice by one-sided Hoeffding for size and miss probability below 1%. The [table](softstart-trials.csv) includes exact binomial risks and 30,000 simulated experiments per policy. Calibrate both phases, dark rates, lost gates, recovery and switching delays independently. This large effect tests the switch alone. It cannot resolve the small overlap advantage.

**Assessment.** Classical interference with independent Poisson sampling gives the same record as standard coherent detection. The compact argument explains why evidence that rules out nothing can still help. It assumes the source, counting law and control cost. What remains is to decide whether any receiver carrying only a classical record from the first part of a pulse to the second can reach the joint bound.
