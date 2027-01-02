# 92H · Sixteen imperfect turns and one attenuated monitor

[Index](README.md) · [Prior work and test design](faintmonitor-protocol.md) · [Program](faintmonitor.py) · [Data](faintmonitor-data.csv) · [States](faintmonitor-states.csv) · [Controls](faintmonitor-controls.csv) · [Power](faintmonitor-power.csv) · [Replay](README.md#replay)

**A bright pulse can imitate the phase of an empty path. It has trouble imitating how often an attenuated monitor stays quiet.** Give the whole incoming signal and its reference one common private turn. Keep the same sixteen nominal angles as [92F](wholeturn.md). On independent random monitor launches let each photon reach the detector with probability at least .10. A single photon can then give a click just 10% of the time. Sixteen together have to give one at least 81.47% of the time.

No photon-number counter is required. On the other launches the reader guesses a fair phase bit. With simulated accuracy .981788 and monitor rate .099599 we can certify **at least .89132 probability of one photon in the whole monitored pulse**, even with a stated tolerance on the first fifteen phase harmonics. This includes all modes of the pulse seen by the apparatus. It excludes independent equipment and any radiation outside that boundary.

| Design, same simulated preparation | Single probability certified from nominal rates |
|---|---:|
| 16 exact angles, 35% monitor, [sharp formula](wholeturn.md) | .22627 |
| 16 exact angles, 10% monitor, bound below | .89395 |
| 16 nominal angles with harmonic tolerance .02, 10% monitor | .89132 |
| Continuous uniform rotation, 10% monitor | .92756 |

These are comparisons of different instruments. [92G's obstruction](uneventurn.md) holds at each fixed efficiency. A different attenuation changes what the monitor learns. Discarding some old clicks cannot reproduce this experiment.

![An intermediate monitor efficiency works well. A small fraction of missing records can defeat the registered threshold.](faintmonitor.png)

## A bound with finitely many calibration numbers

The incident system has a total-number decomposition with one vacuum vector. Include every signal and traveling reference mode in this system. Permit arbitrary joint states with other memory. Choose the monitor arm independently after preparation. Its click effect must dominate $\sum_n c_n\Pi_n$, where $\Pi_n$ projects onto total number $n$ and $c_n=1-(1-\eta)^n$. This is the [standard calibrated loss assumption](faintmonitor-protocol.md). Write $C$ for the mean monitor click probability.

Otherwise apply the same private random angle $\theta$ to every incident mode, multiplying sector $n$ by $e^{in\theta}$. Assume only
$$
 |\gamma_n|=|\mathbb E e^{in\theta}|\le e,\qquad 1\le n<K .
$$
For example, command a uniform $K$-point grid. A common offset error per setting bounded by $\alpha$ radians gives $e\le(K-1)\alpha$ by the chord bound, even if the offsets differ by setting. An additional error in the probability law at total variation distance $\xi$ can add $2\xi$. This requires the rotation to be independent of the state and inaccessible to the reader. An angle record retained by the source or reader needs a separate model. Identical phase action across modes is essential.

A fresh fair bit now acts only by a number-preserving unitary on the incident system. Up to an irrelevant scalar phase it fixes vacuum. The ideal sign on one arm is an example. Let $P$ be success of any receiver with its retained memory, and $D=\max(0,2P-1)$. Put $s=\Pr(N=1)$. When $c_K>2c_2$ define
$$
 a=\frac{c_2}{c_K-c_2},\qquad R=\frac{c_2}{1-a+(1/a-1)e^2}.
$$
Then
$$
 \boxed{\displaystyle s\ \ge\ \max\left(0,\frac{R(D-a)-C}{c_2-\eta}\right).}
$$
Here $0<\eta<1$ and $0<a<1$. If the stated condition fails this particular formula is retired, not evidence that the source has no singles. A value above one indicates inconsistency.

## Proof by keeping track of the phase of vacuum

Let $m$ be the probability of any occupation, $v=1-m$, and $b$ the probability of $K$ or more. Purify the incoming state with an auxiliary reference. In a dilation of the random rotation, attach a unit vector $f_n$ to each total sector $n$, the function $\theta\mapsto e^{in\theta}$ in the space with inner product weighted by the phase distribution. Tracing out this space gives exactly the required average. Its scalar product with the constant vector $f_0$ is $\gamma_n$.

For an upper bound on information, project that auxiliary space onto $f_0$ and its perpendicular complement, giving the reader the outcome and the projected state. Forgetting this extra information recovers the actual experiment. **Do not give the entire unmeasured phase register to the reader.** That would let it undo the randomization.

The first branch contains all the vacuum weight $v$ and occupied weight
$$
 T=\sum_{n\ge1}|\gamma_n|^2 p_n\le e^2m+b.
$$
The other branch has weight $m-T$ and can contribute no more than that to $D$. On the first branch the two encodings share their vacuum vector. Their absolute overlap is at least $\max(0,v-T)$. Thus the unnormalized sign advantage is at most $2\sqrt{vT}$ for $T\le v$, or $v+T$ otherwise. Both bounds are at most $av+T/a$ for $0<a<1$. In the second case subtracting $v+T$ leaves $(1-a)(T/a-v)\ge0$. Adding the branches gives
$$
 D\le a+(1-a)m+(1/a-1)T
 \le a+[1-a+(1/a-1)e^2]m+(1/a-1)b.
$$
The monitor separately obeys
$$
 C\ge c_2m-(c_2-\eta)s+(c_K-c_2)b .
$$
By construction $R(1/a-1)\le c_K-c_2$. Multiply the advantage bound by $R$ and subtract the monitor inequality. This eliminates both unknown weights. The argument covers an infinite tail, even if its mean occupation does not exist. It is sufficient and need not be sharp.

## A predeclared test and how it can fail

Use [92D's preparation, timing, ambiguous records and sign gates](phasesign.md), including .005 vacuum, .994 single and .001 double, with the changed monitor reading the entire incident system. In the nominal model its probability of silence is $(1-10^{-5})[.005+.994(.9)+.001(.9)^2]$. The sign port probabilities are unchanged by a common turn in this example. An ordinary quantum calculation gives the whole forecast. An exact classical field reader could detect the sign at arbitrarily low intensity and would not obey the assumed count and decision model.

Use $K=16,e=.02,\eta=.10$. Draw two million independent launches per arm. For [one primary test](faintmonitor-protocol.md) take one-sided .9975 binomial limits on $P$ from below and $C$ from above, with adverse .001 systematic allowances on each. Charge failures as wrong guesses or monitor clicks. Reject $s\le .85$ only if the resulting lower bound exceeds .85. The .005 risk is conditional on verified calibration bounds. If these are estimated, allocate additional confidence or split the total error budget in advance. Include switching, saturation, all-mode response, label isolation, dark counts, timing and recovery. A wrong phase on a bright occupied sector is allowed for the bit as long as it still preserves number and fixes vacuum. A wire carrying the sign on vacuum is not allowed.

Run **python3 -B LocalExchange/faintmonitor.py**, seed 92008, in the [pinned environment](README.md#replay). [648 direct density-matrix averages](faintmonitor-states.csv) test irregular angle probabilities and complex states through 7007 photons, tolerance $10^{-8}$. [The design sweep](faintmonitor-data.csv) shows where the sufficient condition fails. [Leaking the turn](faintmonitor-controls.csv) lets a coherent vacuum and two-photon state give .98990 success with a .076 click rate and zero singles, falsely inferring more than one. The unmonitored and sign-wire controls also fail.

Across [12000 simulated experiments per setting](faintmonitor-power.csv) the mean lower confidence bound was .86592 with intact records. The .85 test succeeded every time with intact logs, in 48.7% with .1% missing, and never with .2% missing. The effect is highly sensitive to log completeness. This is a performance forecast, not a laboratory result.

**Decision.** A finite phase calibration and one physical attenuation can constrain the single-excitation premise on the total pulse. The number sectors, phase action, qualified detector and quantum discrimination rule are still assumed. The argument neither proves that a particular temporal waveform was present nor supplies a universal unit of action.
