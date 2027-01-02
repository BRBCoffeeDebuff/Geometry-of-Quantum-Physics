# 83R · Could one device give both records?

[Index](README.md) · [Prior work and test design](pairlabel-protocol.md) · [Program](pairlabel.py) · [Data](pairlabel-data.csv) · [Power](pairlabel-trials.csv) · [Sums](pairlabel-cutoff.csv) · [Extensions](pairlabel-joint.csv) · [Saturation](pairlabel-sharp.csv) · [Grid](pairlabel-grid.csv) · [Roots](pairlabel-roots.csv) · [Replay](README.md#replay)

**We can ask a simpler question than how pure the source was.** Could one device have supplied both a yes-or-no report about the original signal and the beam that comes back for interference? If so, imagine sorting all the returning beams according to that report. In each pile the reference's tendency to stay quiet limits how often the two outputs can both stay quiet.

A separable source always allows such a description. So does a single instrument capable of both jobs on the signal, even if the source is entangled. A violation rules out **both** explanations under the local assumptions below. This test uses the same two optical arrangements as [83Q](vacuumtap.md), with an adjusted tap. It no longer certifies the weight of one pure component.

![The predicted excess over the joint-label bound varies with detector sensitivity. The preselected score still has a positive margin at 90 percent efficiency.](pairlabel.png)

At 90% nominal sensitivity on each incoming beam, the proposed source predicts a score difference of **0.0382**. The rejection cut is **0.024**, together with at most five dark-port hits in 100,000 returns. The chance of passing exceeds 99.93% in the ideal matched example with the stated detector model. There are 100,000 more launches for the direct measurement. These are design calculations. The efficiency of the incoming signal counter is used to predict power and need never be taken on trust to reject the common description.

## Two settings and a common explanation

Retain $R$ at home, send $A$ to a local device. Choose independently between two settings on identical preparations.

* **Direct.** Measure $R$ for silence. The other apparatus on $A$ returns a binary label $j$. It can make mistakes. It has no access to the reference measurement or its result.
* **Return.** A fixed local channel takes $A$ to $B$ with no shared side information with the source. Mix $R,B$ into $c=\sqrt{s}R-\sqrt{\alpha}B$ and $d=\sqrt\alpha R+\sqrt{s}B$ with $s+\alpha=1$. Count hits at $c$ and joint silence of $c$ and a sample of $d$. The splitter, mode alignment and these counters are trusted within specified tolerances.

The null is existence of positive subnormalized states $\rho_j$ on $RB$ summing to the actual joint return state. Each must give the observed label probability $u_j=\operatorname{Tr}\rho_j$ and joint direct probability $p_j$ of that label and reference silence, using the actual reference measurement. This is an extension of the observed statistics. It asks less than a complete joint implementation on every input.

If the original state is a mixture of products, take each product's returned state and multiply by the probability of $j$ on its original signal. Sum with the mixture weights. This works also with probability-measure mixtures, and the inequality below extends to trace-norm limits. Alternatively, if a [compatible instrument](pairlabel-protocol.md) on $A$ supplies both the label statistics and the channel, its branches produce the required states for any source. Thus violation witnesses source entanglement and incompatibility of the two operations. The test is local. It does not show a Bell violation, a causal influence of an unperformed experiment or an inability to record ordinary measurements sequentially with disturbance.

## One overlap inequality

Let $f$ bound false clicks on the reference vacuum. Assume the reference no-click effect dominates $(1-f)G$ with $G=(1-y)^{N_R}$. Here $y$ is an **upper** bound on reference sensitivity under independent photon detection. A detector that is more sensitive than assumed can reduce the silent rate dangerously. One can always take $y=1$ using only the vacuum guarantee and a number-diagonal response.

Let $D$ project onto vacuum at $c$. Let $M$ be supported there, with weight $(1-\alpha y)^{n/2}$ on $n$ bright photons. The number of reference photons in that sector has binomial law with parameters $n,\alpha$ under the inverse splitter. Different totals cannot couple under $G$. Therefore

$$
DGD=M^2.
$$

In [83Q](vacuumtap.md) $G$ was the exact vacuum projector. This identity includes known losses directly. The tap must have no-click effect bounded above by $(1-\alpha y)^{N_d/2}$, requiring effective sensitivity at least $1-\sqrt{1-\alpha y}$ for independent photon loss.

Take a purification vector $\psi_j$ for each $\rho_j$ with squared length $u_j$. Write $\epsilon_j=\|(I-D)\psi_j\|^2$, $\epsilon=\sum_j\epsilon_j$. Cauchy–Schwarz and a triangle give

$$
\begin{aligned}
\langle\psi_j|M|\psi_j\rangle
&\le\sqrt{u_j}\|\sqrt G D\psi_j\|\\
&\le\sqrt{u_j}\big(\sqrt{p_j/(1-f)}+\sqrt{\epsilon_j}\big).
\end{aligned}
$$

Let the dark detector have click probability at least $\eta$ on any nonempty input. With independent number-diagonal output responses the observed probability $T$ of both counters silent satisfies $T\le\sum_j\operatorname{Tr}M\rho_j+(1-\eta)\epsilon$. Sum the previous inequality and use $\sum_j u_j=1$ to obtain

$$
\boxed{
T\le \sum_j\sqrt{u_j p_j/(1-f)}
+\sqrt\epsilon+(1-\eta)\epsilon .
}
$$

There is no estimate of energy or of the number in any launch. A binary label alone suffices. The first term is sharp at exact cancellation for some joint extensions. Assign a definite bright number to each label, take vacuum at $c$, and use matched no-click effects with a perfect dark detector. Each term is then an equality. These extensions can have entangled returned beams. This argument does not assert sharpness for separable inputs.

## A rule using only ordinary averages

Choose $x=1/4$, $\alpha=x/(1+x)=0.20$, $f=10^{-5}$, $y=0.91$ and $\eta=0.90$. The minimum tap efficiency is 0.09556648 rounded up. Use 0.096 for the power calculation. Calibrate the full effect inequalities including the effective paths to the counters. If the splitting ratio has a bounded error, use its largest plausible $\alpha$ for the minimum tap strength. Unseen modes or correlated losses can invalidate the comparison.

Set $b_0=1,b_1=0.28$. Label zero means the signal counter was silent in the example. Give each direct launch the score

$$
Z=\frac{b_j}{2}+\frac{\mathbf 1\{\text{reference silent}\}}{2(1-f)b_j}.
$$

Its expectation dominates the sum of square roots by the arithmetic-geometric mean inequality. This lets us preselect a linear score without fitting label frequencies. Use a binary score of one for both silent in the return setting, zero otherwise.

Reject the common description if both conditions hold on independent samples of size 100,000 per setting.

1. There are at most five hits at $c$.
2. The return mean minus the direct mean is at least 0.024.

For the first condition a one-sided binomial limit at error 0.005 gives $\epsilon\le0.000157213$ after dividing by 0.90. Its correction $\sqrt\epsilon+0.1\epsilon$ is at most 0.012555. For the second, the range width of $Z$ is 1.785733 rounded up. Hoeffding for a difference of independent means gives a one-sided allowance

$$
\sqrt{(1+1.785733^2)\log(200)/(2\cdot100000)} <0.010535.
$$

The sum is below 0.024. A union bound gives size at most 1% conditional on calibration. There is no independence assumption between the dark count and the silence score on one return. No unreported events or choice of the better test after data collection is allowed. The [83Q](vacuumtap.md) rule and this one are alternative designs. Running both as discovery tests requires allocating the size across them.

## Power, failure cases and controls

For the conventional squeezed source and quantum-limited conjugator, the numbers before the device are equal and geometric with ratio $x$. The ideal dark port is empty and the bright mean is $(1+x)/(1-x)$. If the actual direct efficiencies are $y_0,z$ and the independent false-click probability is $a$ per counter, put $H(v)=(1-x)/(1-xv)$. Then

$$
u_0=(1-a)H(1-z),\quad
p_0=(1-a)^2 H((1-y_0)(1-z)),\quad
p_1=(1-a)H(1-y_0)-p_0 .
$$

At $y_0=z=0.9,\ a=10^{-5}$ these are 0.769223, 0.751865 and 0.017358. With tap efficiency $t=0.096$,

$$
T=\frac{(1-a)^2}{1+t(1+x)/(1-x)}=0.862052 .
$$

The predicted direct score is 0.823854. Apply the same Hoeffding tail to the distance of the predicted difference above the cut. Add the binomial chance of more than five false dark hits. The resulting lower bound on power is 0.9993397. At $z=0.8$ the lower bound is still 0.9838. At $z=0.5$ the expected difference falls below the chosen cut. At $z=0$ the signal tag is useless. A false-click probability of $10^{-4}$ at the dark counter alone makes the five-hit condition unlikely. A negative result would constrain this calibrated joint prediction only. The individual device parameters are not identified by failure.

For the **nonlinear population inequality** with no false hits, exact response and each tap rematched, numerical sign changes occur near 0.3212 when both efficiencies vary together and near 0.1812 when the reference stays at 0.90 and just the signal varies. These are roots for the selected family, not universal detector thresholds or finite-sample guarantees. Reference loss at the direct counter is distinct from loss of the reference on the return path.

The signal counter can lie about the signal. It cannot receive the reference result before producing its label. The [hidden phase message](vacuumtap.md#ordinary-predictions-and-attempts-to-fool-the-test) also defeats this test by correlating the source with the return apparatus. Independent setting choices, timing, shielding and path characterization are substantive requirements.

Run `python3 -B LocalExchange/pairlabel.py` with [recorded versions](README.md#replay), seed 8318. The [joint controls](pairlabel-joint.csv) use random products, unrestricted states and states confined to the dark subspace, propagating their Fock amplitudes by matrix exponentials. The [saturating cases](pairlabel-sharp.csv) compare the tap to binomial sums. The [geometric sums](pairlabel-cutoff.csv) converge to the independent formulas within $10^{-8}$ by cutoff 256. Other efficiencies and ratios are sensitivity cases.

**Assessment.** One overlap and a two-entry score replace a purity and a spectral comparison for this narrower claim. The optical test gives a meaning to changing measurements while keeping the same preparation. It assumes a quantum source model and a rule for a click. It cannot determine why a detector registers a discrete event or how much action it takes.
