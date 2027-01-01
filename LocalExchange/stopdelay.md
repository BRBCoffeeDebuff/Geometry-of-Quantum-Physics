# 74R · The cost of stopping the other reader

[Index](README.md) · [Prior work and test design](stopdelay-protocol.md) · [Program](stopdelay.py) · [Data](stopdelay-data.csv) · [Linear programs](stopdelay-lp.csv) · [Controls](stopdelay-controls.csv) · [Quantum meter](stopdelay-quantum.csv) · [Trials](stopdelay-trials.csv) · [Replay](README.md#replay)

**A race tells us which signal arrives first. It does not stop the other signals.** Suppose three readers can agree on any plan before a trial. We then choose one of the three pairs at random. Give each selected reader the same half-strength input every time it is selected. Only after a reader has made its mark may it tell the other one to stop.

For the [rotating thresholds](turnclock.md), a stop signal taking half the gate duration gives two marks on **44.63%** of trials. Another plan can produce exactly the same first times and winning labels with about **20.63%** double marks. No plan under the stated restrictions can improve on the second figure. With a shorter delay of a tenth of the gate, the first plan gives 12.15% doubles while the best alternative can give zero.

![First-time distributions agree, but rotating thresholds have many more double reports than optimally correlated timers.](stopdelay.png)

This is a sharp restriction on a particular form of coordination. A controller that knows the selected pair before the signals reach the readers can pick just one in advance. Its timer can imitate the entire first-time curve. That alternative is excluded by assumption, not by special relativity.

## What is local in this comparison?

Use a gate of length $t_f$. Times below are divided by $t_f$. Choose the pair uniformly, independently of all pre-existing shared and private randomness. Before any stop arrives, the local input history of a selected station is the same for either possible partner, including hidden signals in the model. The inactive reader is silent. Each active reader can set an arbitrary time to make a permanent report, possibly infinity. Once the first mark is made it can suppress the other one only after a delay at least $d\in[0,1]$. Grant perfect suppression at equality. A preemptive message or setting-dependent common drive changes this problem. The deadline includes any decision latency. A delay in displaying a mark already committed cannot help.

Let $F(t)$ be the **unconditional** probability of a first report by $t$, pooling all pairs. A miss has time infinity. Let $D$ be the probability both selected readers report by the deadline. For $0\le s\le1-d$,
$$
 \boxed{D\ \ge\ F(s+d)-\tfrac12 F(s)-\tfrac23.}                         \tag{1}
$$
The bound applies with misses. When $F(0)=0,F(1)=1$ and $F$ is continuous and strictly increasing, the sharp minimum for given $d$ is the largest right side over $s$, clipped below at zero. The minimizing design can give both selected readers equal chances to win and the same conditional first-time law for every pair. We optimize each delay separately.

### Proof and a schedule attaining the optimum

Condition on every random seed and order the three potential active times $A\le B\le C$, with absent reports represented by infinity. Two pairs contain the earliest reader. The third pair first reports at $B$. Thus, with $F_A,F_B$ the distribution functions of those ordered times,
$$
 3F=2F_A+F_B.
$$
If $A>s$ and $B\le s+d$, their pair reports twice because the gap is strictly less than $d$. It is chosen with probability $1/3$. Therefore
$$
 3D\ge F_B(s+d)-F_A(s)\ge 3F(s+d)-2-\tfrac32 F(s).
$$
This proves (1). At $d=1$ with no initial marks or misses it gives $1/3$, the [known three-bit anticorrelation obstruction](stopdelay-protocol.md).

For a sharp example choose $C=\infty$. Give $A$ the earliest two thirds of the time law, $B$ the latest third, each normalized. Thus $F_A=\min(1,3F/2)$ and $F_B=\max(0,3F-2)$. Set
$$
 b=\max\left(0,\sup_s\{F_B(s+d)-F_A(s)\}\right)
$$
on $0\le s\le1-d$. This is three times the clipped bound in (1), since a positive difference requires both unclipped arguments. Take $U$ uniform in $(0,1)$ and set
$$
 A=F^{-1}(2U/3),\qquad
 B=F^{-1}\big((2+((U+b)\bmod 1))/3\big).
$$
Randomly permute all three times among the stations before the pair is chosen. Outside the wrap interval $U\ge1-b$, meaning for $U<1-b$, we have $F_B(A+d)\le U+b$. This also holds if $A>1-d$, by the definition at $s=1-d$, which in fact rules out this case for $U<1-b$. Hence $B\ge A+d$ there. At most a fraction $b$ of the schedules can give double marks on the pair $A,B$. Pairs with $C$ never give doubles. Equation (1) forces equality. Uniform permutation makes the winning station symmetric at every first time. This is an explicit quantile coupling, related to the [existing sharp difference bounds](stopdelay-protocol.md). The mixture constraint comes from the three possible pairs.

### The rotating reference usually does worse

For two active inputs of intensity .5 each with three residual modes, the first-time CDF is
$$
 F(t)=1-\cos^4(\pi t/2).
$$
Numerical maximization of (1) gives a first positive floor just above $d\simeq.27134$. The formula for the rotating mechanism has no such grace interval. The two relevant residual shares have density 2 on the unit triangle. Both arms will cross if both shares are below .5, a square of probability .5. Conditional on that square the shares are independent uniform variables on $[0,.5]$. Each time then has CDF $G(t)=\sin^2(\pi t/2)$. For the fastest permitted inhibition the double probability is
$$
 D_{\rm rot}=\frac12\left(1-2\int_0^{1-d}[1-G(t+d)]G'(t)\,dt\right)
 =\frac{1-\cos(\pi d)}4+\frac{\pi}{8}(1-d)\sin(\pi d).
$$
It is positive for every $d>0$ and starts as $\pi^2d/8$. With no timely inhibition it reaches .5. The first-time law does not determine the joint latent times.

## A prospective three-reader check

Keep the choice uniform and the selected local input identical regardless of partner. For a classical emulator use fixed half inputs and block any signaling channel until a report commits. For the quantum comparison inject a single occupied spatial superposition of the selected pair with equal amplitudes and fixed phase. Use the time density $F'$ as a calibrated temporal envelope in units of the gate. An ideal single excitation gives one count with equal arm probabilities. The two-mode occupation is a single quantum state. It need not assign three simultaneous local timer values. This is the premise the comparison probes.

Take a verified minimum delay $.5t_f$, e.g. minimum distance $L$ with $L/c\ge .5t_f$ when the record site, gate alignment and response latency support that bound. Calibrate the earliest possible influence independently. Retain every launch and every local time, including the unused reader. Define the trial score
$$
 Y={\bf1}_{\rm first\ by\ .625}-\tfrac12{\bf1}_{\rm first\ by\ .125}-{\bf1}_{\rm both}.
$$
A total miss scores zero. The active pair is determined by the randomized trial setting, never by observing which counters fired. Count any two active reports in the same fixed gate as a double, irrespective of their separation. Audit inactive dark reports and switching transients against the score budget, not by removing those trials.

For the fixed comparison $-1\le Y\le1$ and $\mathbb E Y\le2/3$ by (1). With .01 absolute mean score bias and 4,096 independent launches reject this timer class only above
$$
 2/3+.01+\sqrt{2\log(1000)/4096}=.734744\ldots .
$$
The one-sided error is at most .001 conditional on the assumptions. Optimize no time cut on the observed trials. The ideal single-excitation score is .867394. The viability of the test depends heavily on preparation independence. A correlated source can send a partner label or select one port before launch. Even fresh settings and a relativistic delay do not exclude source information carried by the pulse. This is **not** a general Bell test. [Earlier antibunching experiments and the scope](stopdelay-protocol.md) matter.

### Detector calculation

Model each gate with 2% vacuum, 97% single excitation and 1% two excitations in the same equal superposition and temporal mode. Independent efficiency $\eta=.95$ per excitation, one possible uniform dark event per active reader of probability $h=.0005$. Keep only the first mark per reader within a gate, allow full recovery before the next gate and no inter-gate carryover. For input count $n$, the probability both readers remain silent up to $t$ is
$$
 S_n(t)=(1-ht)^2(1-\eta F(t))^n.
$$
The probability one specified reader stays silent up to the deadline is $V_n=(1-h)(1-\eta/2)^n$. Thus the zero, one and two active-reader probabilities are $S_n(1),2(V_n-S_n(1)),1-2V_n+S_n(1)$. The joint silence of one through the deadline and the other up to $t$ is $(1-h)(1-ht)(1-\eta(1+F(t))/2)^n$. This gives the full time bins for the score.

| Calibrated model | No mark | One | Both | Mean score |
|---|---:|---:|---:|---:|
| Nominal | .06846 | .92657 | .00498 | .80349 |
| Efficiency .75 | .26286 | .73396 | .00318 | .63642 |

The lower-efficiency version cannot reject by this design at its predicted mean. At nominal efficiency [all 20,000 simulated batches](stopdelay-trials.csv) cleared the cut with adverse bias. No simulated boundary batch did. These numbers are illustrative predictions for assumed sources, detector timing and losses. No physical run was made.

**Checks.** Run `python3 -B LocalExchange/stopdelay.py` in a disposable copy, seed 74018. At 200,000 draws per case the explicit timers and the rotating-threshold simulation agree with their respective predictions to .007. An independent area integral checks the latter to $10^{-7}$. [Linear programs](stopdelay-lp.csv) enumerate ordered triples on 8, 16 and 32 bins, including infinity. At integer-bin delays the discrete optima agree with (1) evaluated on the grid to $10^{-8}$ for the rotation, uniform and quadratic CDFs. [Controls](stopdelay-controls.csv) include silence, coincident times, missing readers, exact averages over the three pairs and a finite random-pair sample. Learning the pair in advance defeats the bound.

**Decision.** Unconstrained shared timers do better than the uniform threshold law on these three half-inputs. Their schedule here was fitted only for those inputs. The remaining question is whether a **single** local timer response can also cover unequal divisions while keeping the first labels, first times and a clean one-mark record.
