# 71W · Weighing random parts of a pulse

[Index](README.md) · [Prior work and test design](subsets-protocol.md) · [Program](subsets.py) · [Data](subsets-data.csv) · [Retention](subsets-curve.csv) · [Trials](subsets-trials.csv) · [Replay](README.md#replay)

Suppose two parts of a pulse should each pay one unit. They pay 0.10 and 1.90. Weighing the whole pulse gives the perfect answer every time. Flip an independent coin for each part. Half the time exactly one gets through and its weight gives the error away.

We do not need to know how many got through on a particular run. A color filter sends some light to a warning detector. The filter is set so that the probability of silence plays the role of the predicted reading. Three randomly chosen settings let us average a **squared difference**. That stops overpayments and underpayments from canceling. What we gain in tolerance for unknown input brightness we pay for in knowledge of the filter and the meter.

![Two errors cancel at full retention. Selecting parts exposes them. Simulated outcomes include a deliberately adaptive meter.](subsets.png)

The horizontal axis at left is effective retention. Its full range describes the mathematical experiment. Losses limit the accessible part. In the right panel the dotted line is the decision threshold for the first two rows only.

## How to run it

Fix an action $J_0>0$ independently, angular frequencies $\omega_i>0$ in radians per second, and $s>0$ in inverse joules. Set $x_i=e^{-sJ_0\omega_i}$. A launch has an arbitrary finite list of arrivals, including possibly none. Commit that preparation before drawing $q=0,1,2$ with probabilities $1/4,1/2,1/4$. Independently for each arrival require these effective probabilities.

| Event | Probability |
|---|---|
| Reaches the energy meter | $c x_i^q$ |
| Veto registered | $c(1-x_i^q)$ |
| Lost or unused | $1-c$ |

For calibrated independent capture efficiencies $\eta_E,\eta_B$, divide the first two probabilities by the corresponding efficiencies to set actual optical routing fractions. Send the rest to waste. Taking $0<c\le\min_i(\eta_{E,i},\eta_{B,i})$ suffices. Inefficiency here acts **before** a stable downstream energy response. A nonlinear loss hidden inside that response is another model.

Record the veto bit and total nonnegative energy $Y$ per gate, with an explicit zero for no energy. Let $L_q=1_{\rm quiet}e^{-(2-q)sY}$, ignoring the meter for $q=2$. Record $Z=(-1)^q(L_q-1/2)$ even for vetoes. There is no division by the number of quiet gates. An independent common veto dark probability $p_d$ multiplies the mean by $1-p_d$. Energy pedestal, unobserved trials and late arrivals require a separate bound.

## What is proved

Condition on any pre-existing preparation information. Generate a virtual retained set $S$ by independent probability $c$ per arrival. For each member use another coin with success probability $x_i^q$ to reach the meter, vetoing failures. This exactly realizes the table. On quiet signal paths the meter sees precisely $S$. Assume its conditional response law $Y(S)$ depends on the delivered input and pre-existing conditions alone. It may be random, saturating or otherwise nonadditive. Write $a(S)=\prod_{i\in S}x_i$ and $b(S)=e^{-sY(S)}$. The mean of $L_q$ is $(1-p_d)\mathbb E[a(S)^q b(S)^{2-q}]$. The centering cancels across settings. Thus

$$
\mathbb E Z=\frac{1-p_d}{4}\mathbb E\left[(b(S)-a(S))^2\right].
$$

If $p_d<1$ and $0<c<1$, each subset of a finite list has positive probability. A zero mean therefore requires $Y(S)=J_0\sum_{i\in S}\omega_i$ almost surely for every such subset of almost every prepared list. The converse follows directly. The proof uses injectivity of a bounded exponential. No moment assumptions or inversion of a Laplace transform are needed. It tests totals for the inputs that can reach the meter. A correct sum on a multiparticle input cannot establish how its parts are internally assigned.

For deterministic additive amounts $e_i$, the singletons alone give a conditional lower bound

$$
\frac{(1-p_d)c(1-c)^{n-1}}{4}\sum_{i=1}^n (e^{-se_i}-x_i)^2
$$

for $n\ge1$. Rare abnormalities, very bright inputs and saturation of the exponential can all make a finite test insensitive. Full retention loses the singleton guarantee. At $c=0$ only the blank is tested.

## Counterexamples and checks

* Wrong amounts 0.10 and 1.90 at equal reference frequency give zero at full retention and **0.014784** at half retention with $s=\log 2$ in reference units and $p_d=.02$. The single-arrival mixture that fooled [71V](balancedquiet.md) gives 0.012310. A meter that caps the total at one gives 0.003828 on two correct arrivals.
* A device that pays correctly only on setting zero and uses the wrong pair otherwise gives **−0.012310**. Its conditional law changes with the switch. This violates the square argument. Optical dispersion, phase sensitivity, veto cross-talk and recovery can also change that law.
* The program compares all subsets with every three-way destination, then draws physical paths before loss, thresholds the veto and samples dark events. All fixed-law comparisons agree to $10^{-10}$. Both sample sizes with seed 71023 satisfy the registered five-standard-error diagnostic, including the three-color holdout. Exact enumeration has no sampling error. The plot at left uses the exact formulas.

With 200,000 independent launches the two primary simulated means are −0.000814 and 0.013756 with standard errors 0.000968 and 0.001034. Reject the specified correct-response model for a mean above 0.0075. With aggregate absolute mean bias at most 0.0015, the respective Hoeffding bounds for false rejection and missing the specified wrong pair are $5.58\times10^{-7}$ and $1.55\times10^{-6}$, rounded up. They use the unit range of $Z$. Independently check the spectral routing and capture curves, dark and blank gates, arm isolation, timing, recovery, and linearity against known work including coincident arrivals. For example, a coupling of actual and desired path distributions that disagrees with probability $\epsilon$ costs at most $\epsilon$ in mean score. An absolute energy error $\delta$ costs at most $2s\delta$. The proposed budget is a requirement, not measured performance. No other variant is a powered claim.

## What the comparator assumes

A passive frequency-preserving splitter with vacuum in its unused inputs gives multinomial output occupations for incident number states by expansion of the creation operators. A mixture of these states supplies the list calculation when the meter is insensitive to inaccessible labels and paths. The same probability calculation works for independent classical marks. Coherent superpositions with a phase-sensitive readout need a separate proof. Ordinary quantum theory with correct energy measurements predicts zero. Calibration against a chosen $J_0$ tests a device and a source model together. It supplies neither the value of that constant nor a derivation of a click from a wave.
