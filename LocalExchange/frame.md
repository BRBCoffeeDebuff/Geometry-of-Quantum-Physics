# 62Y · A right triangle gives the best waiting time

[Index](README.md) · [Prior work and test design](frame-protocol.md) · [Program](frame.py) · [Data](frame-data.csv) · [Hidden modes](frame-tests.csv) · [Refinement](frame-steps.csv) · [Time scan](frame-series.csv) · [Replay](README.md#replay)

We can solve the detector comparison with a shorter argument. Imagine turning the measuring axis from its starting direction to the direction we want to read. In that moving frame the bit can turn away from the axis only so fast. An unknown transverse drive and the remaining frequency offset count like perpendicular sides of a right triangle.

For a single fixed input the **best wait is half the first ambiguity time**. At that wait the 0.25 versus 1.25 example has a guaranteed difference of 0.046883 in the probability of a positive reading. This is small. Even the best one-shot success against the allowed disturbances is only 52.34%. Repetition matters.

![The rotating-frame bound tightens the two preceding estimates. The best wait is halfway to the first overlap](frame.png)

## The decision problem

Keep exactly [62W](disk.md). Start the bit along positive $X$. Each frequency hypothesis allows its own arbitrary environment and transverse interaction of operator norm at most $g$ in angular frequency units. At time $T$ read **only the bit**, once. Allow any binary effect, including randomized decisions. For that effect take the lowest difference of its acceptance probabilities, lower frequency minus higher, over all admissible pairs. Let $m$ be the largest such guarantee. Guessing at random always guarantees zero difference.

For separation $\Delta$ put $a=|\operatorname{Arg} e^{i\Delta T}|/2$, $b=\pi/2-a$. Then
$$
\boxed{m=\cos\left(\min\left\{\pi/2,\sqrt{(2gT)^2+b^2}\right\}\right).}
$$
The optimal equal-prior worst-case success probability is $(1+m)/2$. The same value is possible separately for both alternatives. An elementary projection achieves it in the positive region. In the zero region a fair guess suffices. This is the ordinary [moving projection and binary discrimination calculation](frame-protocol.md) specialized to the uncertain coupling.

## Proof with a moving direction

Measure the direction perpendicular to the midpoint of the two free answers on their shorter arc, choosing its sign for the lower frequency. The desired signed answers for the two models correspond to opposite directions. Each desired direction is an angle $b$ from its own free answer. Work first in a frame following that answer. Then turn the frame at constant rate $\pm b/T$ so the final desired direction becomes positive $X$. This rotation is just a change of coordinates. No pulse is applied during the run.

In this frame the Hamiltonian has a residual longitudinal term of magnitude $b/(2T)$ times $Z$ after removing a scalar. The transverse interaction still has norm at most $g$. In the $X$ basis its parallel part contributes no off-diagonal block, and the perpendicular part contributes $\pm iC$ with $C$ Hermitian, $\|C\|\le g$. Thus the full block has norm at most $\sqrt{g^2+(b/2T)^2}$ because the cross terms cancel. The hidden Hamiltonian drops out. Applying [62U's probability current bound](slope.md) to the initial positive $X$ space, both signed means are at least $\cos\sqrt{(2gT)^2+b^2}$ while the angle is at most $\pi/2$. For the unsigned binary event their probability difference is at least this number.

**Why no other measurement does better.** In each of these two analysis frames use a constant transverse term $gY$ with no environment. In the laboratory these are ordinary rotating fields, allowed separately under the two hypotheses. The two effective spin axes have equal $Y$ parts and opposite $Z$ parts. Starting along $X$, both final $X$ components are $\cos\sqrt{(2gT)^2+b^2}$, the $Y$ components are opposite and the $Z$ components agree. The final frames differ by a half turn about $Z$. In the common laboratory frame only the measured component differs. The two Bloch vectors have separation $2m$ and the trace distance is $m$, an upper bound for every binary effect. When the available turn exceeds $\pi/2$, decrease the transverse strength to $\sqrt{(\pi/2)^2-b^2}/(2T)$. The same construction then gives identical final states. Use the common initial state at $T=0$.

The criterion for overlap, $(2gT)^2\ge a(\pi-a)$, recovers [62X](meridian.md) without solving for a geodesic. The earlier disk picture also gives the paths and explains why a hidden system cannot move the projected spin faster.

## Pick the wait before the experiment

For $\Delta>0$, on $0\le T\le\pi/\Delta$ minimize the quadratic $(2gT)^2+(\pi/2-\Delta T/2)^2$. Every later time has the same $a$ as some earlier one and cannot improve it. An optimal time and the corresponding signal are
$$
T_{\rm best}=\frac{\pi\Delta}{16g^2+\Delta^2}=\frac{T_*}{2},\qquad
m_{\rm best}=\cos\frac{2\pi g}{\sqrt{16g^2+\Delta^2}} .
$$
With no interaction this is the usual orthogonal half turn. Equal frequencies are indistinguishable. With strong coupling relative to the separation, $m_{\rm best}\sim\pi\Delta^2/(64g^2)$. Resolving nearby frequencies under these worst-case assumptions becomes expensive. Reversing the sign of the frequency offset simply exchanges the labels.

For $g=\Delta=1$, the best wait is $\pi/17=0.184800$ to six decimals. With independently calibrated absolute signed bias at most 0.003, choose the majority of independent signed readings. The worst correct-vote probability is at least $(1+m_{\rm best}-0.003)/2$. The exact binomial lower tail first drops below 0.001 for odd sample size **4,955**. Hoeffding gives **7,175**. Use a fresh fixed preparation, one chosen time, one fixed direction and count all trials. Include preparation, loss, axis, norm and time uncertainty in the bias or reduce the assumed guarantee. A true additional longitudinal interaction can defeat it. The risk is per specified hypothesis. No collective optimality for multiple shots is claimed.

## Independent checks

Run **python3 -B frame.py** here. The [laboratory pairs](frame-data.csv) are driven using time-dependent Schrödinger integration. [Refinement](frame-steps.csv) compares midpoint exponentials and directly searches equatorial projectors on this pair. At 8,192 steps and directions both errors are below $10^{-8}$. General effects are covered by the proof. [120 hidden-mode runs](frame-tests.csv) at seed 621237 check the lower bound at varied durations. [The scan](frame-series.csv) compares earlier conservative bounds without using it to pick a time. All results are conditional on a specified norm and known measurement axes. This is a simplification of a standard quantum discrimination problem. It provides no selection law for individual outcomes.
