# 77X · Make the bright output a surprise

[Index](README.md) · [Prior work and test design](randomsum-protocol.md) · [Program](randomsum.py) · [Data](randomsum-data.csv) · [Mixer](randomsum-example.csv) · [Checks](randomsum-checks.csv) · [Controls](randomsum-controls.csv) · [Odds](randomsum-weights.csv) · [Sampling](randomsum-samples.csv) · [Trials](randomsum-trials.csv) · [Replay](README.md#replay)

**Choose which output should light up after the source has committed the wave.** In [77W](pathcheck.md), one unsuspected combination of wave shapes defeated all 512 individual calibration checks. Now use eight different sign patterns, each intended to steer a uniform wave to a different output. The same hidden combination passes just one of the eight tests. Can another mixer do better?

**Six is possible. Seven is impossible** for any wave that can also supply one full mark at a direct receiver, with the tolerances below. This holds even when we do not know how the mixer acts on hidden modes. We still need to know that the switch only changes the phase within each path, or control its other effects tightly.

![One adverse mixer distributes its weight over six outputs. A one-in-five direct choice gives a gap despite unknown mixing.](randomsum.png)

In a picture, imagine the wave on the path that could pay for a mark. Watch that part alone pass through the mixer. Its output fractions add to one. For the complete wave to pass a check, the chosen output must take **more than a seventh** of this particular part when sent alone. There cannot be seven such outputs. We never have to identify the paying path in the interference measurement.

## The decision

Use the [same eight paths, action unit, costs, cap on local reserves and two reading thresholds](pathcheck.md). Select independently after the input has been committed.

* With probability **.20** route to the isolated receivers. Score one for exactly one recorded paid mark.
* Otherwise draw a uniform label $h$ from 0 through 7 and put sign $(-1)^{h\cdot j}$ on path $j$, using the bitwise dot product modulo two. For example, the first nonconstant pattern alternates plus and minus. Feed a fixed mixer. Read the action at output $h$ and in all other outputs combined. Score one if both readings are valid and at most 1.18 and .04 respectively. A good pass requires true actions at most 1.30 and .08. Keep valid vacuum readings and every failure.

The label is used to select the phase pattern and score the readings. It cannot control the transfer inside the mixer. A downstream meter only needs to measure the indicated actions reliably. The measurement need not infer the label. A fresh random decision is essential.

## Proof without a mixer calibration table

As in 77W, the incoming pulse in mixer-arm units is $f$, its path components $P_jf$ are orthogonal, and at most $r\|P_jf\|^2$ is delivered directly to receiver $j$, $r=1.04$. A paid mark costs one and the receiver's isolated reserve is at most .50. Thus a necessary condition for any good direct mark is $r\|P_j f\|^2\ge .50$ for some $j$. When possible, fix **one** such path, independent of label. Let $v=P_jf/\|P_jf\|$.

Let $U$ be an isometry with all output action accounted for by mutually orthogonal groups $Q_h$ summing to the identity. The network can depend on the earlier history, but is common to all labels in this trial. If the label mask $S_h$ is scalar of unit magnitude on each path, then $S_hv$ equals $v$ up to phase. Set
$$
 a_h=\|Q_h Uv\|^2,\quad \sum_h a_h=1.
$$
On a successful good check, split the inner product of $US_hv$ and $US_hf$ across the two measured groups. This yields
$$
 \sqrt{.50/r}\le\|P_jf\|
 \le\sqrt{1.30\,a_h}+\sqrt{.08(1-a_h)}.
$$
The right side increases up to $a_h=1.30/1.38$. At $1/7$ the squared bound times $r$ is just .49918119. Hence every passed label requires $a_h\ge a_*=.1432764865\ldots>1/7$, the first equality root. At most six labels qualify. This uses only the one path vector already present in the input, allowing arbitrary dimension and hidden modal structure. In particular no bound on the maximum fraction for **every** path vector is needed.

If direct payment is impossible, an input can win at most the check probability $1-p$ at direct probability $p$. If possible it can win at most $p+(1-p)6/8$. The larger bound is smallest where the two meet, at $p=1/5$, giving .80. An equal branch probability would give .875 before faults. This explains why this choice matters.

## A mixer attaining six

The upper bound on the number of good checks is sharp for the allowed **true** budgets. The following example deliberately takes advantage of the permitted under-reading. With accurate readings and the smaller measured thresholds it would fail all eight checks.

Take a real eight-vector with first squared coordinate $L=.48077$, total squared norm $E=1.3797$ and the rest of the norm spread evenly among the other seven. The first path may deliver $1.04L=.5000008$ directly. The eight sign patterns give vectors with identical pairwise normalized inner product
$$
 \rho=(8L/E-1)/7.
$$
Select six of the patterns and make their unnormalized vectors the columns of $X$. Its orthonormal polar factor is $Y=X(X^\dagger X)^{-1/2}$. Route the six columns of $Y$ to the six requested outputs and complete to a unitary. The correct amplitudes are the diagonal of $(X^\dagger X)^{1/2}$. The Gram matrix has one eigenvalue $E(1+5\rho)$ and five equal to $E(1-\rho)$, so each designated output gets
$$
 E\left(\frac{\sqrt{1+5\rho}+5\sqrt{1-\rho}}6\right)^2
 =1.2997238343\ldots .
$$
The remaining outputs get .0799761657 in total. With readings lower by .12 and .04 respectively, both pass. This is a use of the [known square-root receiver for symmetric states](randomsum-protocol.md). The [full eight-label example](randomsum-example.csv) includes the two failures. Saturation of the ideal .80 bound also follows from vacuum, which always passes the check. No tightness claim is needed for the additional fault allowance.

## Where the assumption moved

* Any scalar phases work for the continuous **upper** bound. A cyclic shift of the sign table can nevertheless spoil every reference check. Unknown mixing can also eliminate the reference contrast. It is the upper bound alone that no longer needs the mixer response table.
* The conclusion also holds if each $S_h$ is unitary and $S_hv$ stays within norm $\epsilon$ of a common unit vector up to phase, uniformly on the relevant path vectors. Each successful label needs a norm of at least $\sqrt{a_*}-\epsilon$ at its output for that common vector. Thus $\epsilon<\sqrt{a_*}-1/\sqrt7\approx .00055433$ suffices. This is a stringent sufficient tolerance. It does not follow from testing a few shapes.
* [Broken control](randomsum-controls.csv). Put a unit on path zero. If the encoder can rotate one internal mode to the orthogonal mode indexed by $h$, a fixed mixer swapping the internal and path indices routes the entire wave to output $h$. All eight checks pass and direct payment is possible. This device needs neither label-dependent changes to the mixer nor extra energy. The switch leaked the label through the internal shape. In contrast the [hidden mode in 77W](pathcheck.md) with true scalar signs passes one check.
* With ordinary external power the direct receivers may choose one mark probabilistically, unconstrained by local incident action. A classical equal wave can pass every calibrated optical check. Such electronics are outside the comparison.

## Quantum comparator and test size

Use one photon equally spread across the eight paths in a common mode, .60 transmission to the chosen arm, then .79 direct efficiency. Conventional propagation through the normalized Walsh matrix sends each signed equal input entirely to the indicated port. Before other faults the direct probabilities are .474 for one mark, .526 for silence, zero for coincidences. With conditional reference leakage at most .01, the mixer check fails due to a residual photon with probability at most .006, including the vacuum from losses as a valid pass. Each detector still needs a genuine reading.

Allow .03 harmful events per branch and past history, including that leakage under the quantum comparison. The continuous ceiling is .83 and the reference lower success probability is $.20(.474)+.80-.03=.8648$. **Reject the stated payment model at 4,232 successes out of 5,000 scheduled launches.** The [conditional tails](randomsum-trials.csv) give sampling risk below .000952 plus .001 joint calibration risk, with power at least .99991. Across 77S–X the six planned error budgets sum to at most .012 if all tests are conducted. The switch scan is diagnostic. The [77W calibration requirements](pathcheck.md) on reserves, paid action, relative delivery, whole-gate measurements, detection, state purity, dark reports, missing energy and isolation still apply. Replace its mixer norm test with independent checks of random choice, label isolation, internal action of the encoder, loss coverage and reference performance on the eight signed modes. Neither the reported risk nor power applies without these physical guarantees.

## Reproduction and assessment

Run **python3 LocalExchange/randomsum.py** in the [replay environment](README.md#replay), seed 77024. Direct polar constructions for [all 255 nonempty subsets](randomsum-data.csv) matched the symmetric prediction within $10^{-9}$. [480 random complex mixers](randomsum-checks.csv) with arbitrary scalar phases verified the norm sum. None passed even one check on that severe random sample. The structured six-label construction shows why random search alone would be misleading. In [524,288 synthetic choices](randomsum-samples.csv) the constructed wave scored .80046 against .80, and the reference with leakage alone .89009 against .890, standard errors about .00055 and .00043. The decision tails also have independent batch checks.

This switches the critical calibration from the largest mixer response to the way the label acts on an input. The proof uses conservation and one projection. No geometric derivation of the paid action or reason for an irreversible mark has emerged. The most useful simplification would eliminate the need for a nearly shape-preserving sign switch.
