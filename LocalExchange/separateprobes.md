# 81J · Passing every check at the wrong frequency

[Index](README.md) · [Prior work and test design](separateprobes-protocol.md) · [Program](separateprobes.py) · [Data](separateprobes-data.csv) · [Phase](separateprobes-phase.csv) · [Receivers](separateprobes-checks.csv) · [Rates](separateprobes-rates.csv) · [Trials](separateprobes-trials.csv) · [Precision](separateprobes-risk.csv) · [Replay](README.md#replay)

**A receiver can pass every calibration and predict every target sign yet miss the correct frequency.** At the smallest average waveform change that lets it pass both tests, the rare sign occurs 25% of the time. The intended qubit probability is 14.645%. This failure applies to every receiver at that threshold.

The waveform is part of the input. It can act like an instruction for which question to answer. Comparing each calibration waveform with the target suffices for a bound, even without knowing all their relative phases. The comparisons do not reconstruct how the apparatus works.

![A boundary attainable with different auxiliary modes and the consequence for the target sign frequency under optimal virtual calibration.](separateprobes.png)

## The angle rule

Keep [the five-input experiment](oneblind.md). Each of the four calibration eigenstates now has its own accompanying state $\omega_i$. The target qubit $s$ has mode $\tau$. Each is a product of the intended qubit and its accompanying mode. Include every input reaching the receiver. The early classical record may predict different signs for the two later settings. No other constraints on the receiver.

Let $e$ be the mean matched calibration error, $d$ the prediction error on the target, and $\bar O=\sum_{i=1}^4\operatorname{tr}(\tau\omega_i)/4$. Define $a(x)=\arcsin\sqrt{x}$ and keep $c=1/\sqrt2$, $l=(1-c)/2$, $h=1-l$. Then

$$
 \boxed{a(e)+a(d)+a(1-\bar O)\ge\pi/8 .}
$$

For perfect prediction and calibration the mean overlap cannot exceed $h=0.853553\ldots$. A binary arrival time is unnecessary. Nonorthogonal waveforms can suffice. The construction uses [known programming of spin measurements](separateprobes-protocol.md). The bound allows different modes even for opposite signs of the same question, and a receiver that still makes decisions after the question.

### Proof

Run a hypothetical check with the same device and the same four qubit probes but with mode $\tau$ every time. Call the corresponding error $e_0$. This defines a qubit experiment with a fixed extra state. Target guessing is unchanged, so [81H](oneblind.md) gives $a(e_0)+a(d)\ge\pi/8$.

For one probe, let $x,y$ be its two matched error probabilities, actual and hypothetical. Measurement cannot decrease fidelity. Indeed overlap the purifications with maximal inner product, split that inner product by the two effects, and apply Cauchy–Schwarz. Squaring gives
$$
 \operatorname{tr}(\tau\omega_i)\le
 \|\sqrt{\tau}\sqrt{\omega_i}\|_1^2
 \le B(x,y)=\left(\sqrt{xy}+\sqrt{(1-x)(1-y)}\right)^2.
$$
For this **binary** function averaging works even after squaring. With $u=2x-1,v=2y-1$,
$2B-1=uv+\sqrt{1-u^2}\sqrt{1-v^2}$. Its interior Hessian has negative diagonal and determinant $[1-(2B-1)^2]/[(1-u^2)(1-v^2)]\ge0$. Extend by continuity. Hence $\bar O\le B(e,e_0)=\cos^2(a(e)-a(e_0))$. The ordinary triangle inequality for the angles finishes the proof.

## A test of sharpness

In the qubit basis where $Z$ points along $s$, put $S_j=c(\epsilon_j X-Z)$ and take tag operators $A_j=c(\epsilon_j X+Z)$, for $\epsilon_1=1,\epsilon_2=-1$. Both pairs anticommute, so the products $A_j\otimes S_j$ **commute**. Measure them together before the choice, record both signs, then return the requested one.

Give the target the mode $|0\rangle$ and the two eigenstates for question $j$ the mode $\cos t|0\rangle+\epsilon_j\sin t|1\rangle$. For $0\le t\le\pi/8$ this gives

$$
 d=0,\qquad \bar O=\cos^2 t,\qquad e=\sin^2(\pi/8-t).
$$

Thus the angle bound is tight on this entire interval for $d=0$. At $t=\pi/8$ the program states have mutual amplitude overlap $1/\sqrt2$, the value in [Heinosaari et al., Fig. 2](https://arxiv.org/pdf/1610.07319#page=14). Both signs are predicted perfectly. The mean target contrast is $c(-c)=-1/2$ for each setting, yielding plus probability $1/4$. Changing the relative minus in the second tag to a plus preserves all four target overlaps, yet gives $e=1/4$ for this apparatus. In fact [81I](targettime.md) already rules out perfect performance for this shared tag. Overlap with a reference alone gives no converse for a prescribed family.

## Why the target rate must be wrong at the threshold

Assume $e=d=0,\ \bar O=h$. For each question let $B_{j,x}$ be the effective qubit effect on the virtual probes for answer $x\in\{+,-\}$, and $Q_{j,x}$ the desired eigenprojector. If the actual sign is certain the full effect is identity on the product of that ray with the support of its actual mode. By positivity,

$$
 B_{j,x}\ \ge\ \operatorname{tr}(\tau\Pi_{\omega_{j,x}})\,Q_{j,x}
 \ \ge\ \operatorname{tr}(\tau\omega_{j,x})\,Q_{j,x}.
$$

In particular $1-e_0\ge \bar O=h$ and [81H](oneblind.md) forces equality. Each of the four nonnegative diagonal gaps is zero. A positive matrix with a zero diagonal has zero in the corresponding row and column. Thus each $B_{j,x}$ is diagonal in the intended basis.

Now use the compatible parent guaranteed by $d=0$ for the virtual device. Its list effects $C_g$ satisfy
$$
 1-e_0=\frac12+\frac18\sum_g\operatorname{tr}\left[C_g(g_1S_1+g_2S_2)\right].
$$
Each signed sum has maximum eigenvalue $\sqrt2$. Equality at $h$ requires each nonzero effect to live on its maximizing ray. Those rays are the two $Z$ and two $X$ eigenstates. Normalization forces equal weights on opposite rays. Thus for some $0\le p\le1$ the signed measurement contrasts are
$$
 -p Z+\epsilon_j(1-p)X.
$$
They are diagonal along the intended axes only when $p=1/2$. Both target plus probabilities must therefore equal $1/4$. No assumption that the actual early list is itself this compatible parent was used.

Even away from $\bar O=h$, if $e=d=0$ and the virtual calibration remains optimal, the same parent calculation applies. In the intended eigenbasis the correct effect has diagonal $h,l$ and off-diagonal magnitude $c|2p-1|/2$. The determinant in the displayed operator inequality gives
$$
 \bar O\le h-\frac{c^2(2p-1)^2}{4l}.
$$
Matching the intended target frequency $(1-p)/2=l$ gives $\bar O\le c$ **in this restricted class**. It would be a mistake to impose $e_0=l$ when optimizing with a fixed target rate. The actual experiment does not measure that hypothetical rate.

## Checks and a possible experiment

Run `python3 LocalExchange/separateprobes.py` with the [pinned environment](README.md#replay), seed 81010. Direct projection onto four common eigenvectors gives target plus rate .24941 in the endpoint simulation, standard error .00125, and no matched errors. Five tilt checks use 360,000 starts each, tolerance .004. Matrix identities pass $10^{-9}$. A separate search over 960 random pure or mixed tag sets and early measurements optimizes each later binary contrast. The phase scan includes the failed shared-tag control. Neither the scans nor the compatible parent plot imply a new universal threshold with the target rate fixed.

For an error-tolerant test, the angle inequality implies
$$
 e+d+1-\bar O\ge3\sin^2(\pi/24).
$$
Reduce the three angles if necessary until their sum is $\pi/8$. On that interval $\sin^2$ is increasing and convex. Use one [five-input score](oneblind.md) $Y$ per launch and independently interfere one uniformly selected calibration mode with the target mode in the [two-photon test](targettime.md), with the qubit distinction erased and independent photons. If $J$ is the coincidence bit, the mean of $Y+2J/3$ is at least .017037. For a control with an extra leaked input label, perfect answers and monitored $\bar O\ge.99$, it is at most .003334.

Choose 400,000 independent pairs and one threshold .0101852. With total adverse systematic bias at most .002 the one-sided Hoeffding risks are below .00114 using range $[0,5/3]$. Score ambiguous records high for testing the input lower bound, low for testing the perfect external-label upper bound. Reject the respective model below or above the threshold. Calibrate independent sources, splitter, modes, choice timing, vacuum and excess photons, dark events, incomplete recovery and losses before testing. Allowing .001 for the weighted overlap term requires coincidence bias below .0015. A label missed by the calibration would break the comparison. The proposed sample size assumes stringent calibration and usable rates. No experiment was performed.

**Decision.** Three angles replace a detailed reconstruction for a one-sided test. The receiver at the boundary exposes a missing condition, the observed frequency. The next calculation must optimize with that frequency imposed from the start.
