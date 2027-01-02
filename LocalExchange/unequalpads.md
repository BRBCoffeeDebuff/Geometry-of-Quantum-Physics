# 81A · A test without knowing how the pulse was divided

[Index](README.md) · [Prior work and test design](unequalpads-protocol.md) · [Program](unequalpads.py) · [Data](unequalpads-data.csv) · [Sectors](unequalpads-lp.csv) · [Grid](unequalpads-grid.csv) · [Trials](unequalpads-trials.csv) · [Controls](unequalpads-controls.csv) · [Design](unequalpads-risk.csv) · [Replay](README.md#replay)

**One detector would need three quarters of a spare pulse. The other would need half.** The equipment has to load the stores before it knows which of these two questions we will ask. On one eighth of the hidden points it must prepare for both demands. One spare pulse cannot cover them. With a fair choice, at least one launch in sixteen must draw appreciable extra energy or fail to pay.

This conclusion permits *any* division of the spare pulse, even one that anticipates the two possible answers perfectly. It relies on a single incoming arrow determining both answers and on the stated local budgets. The quantum projector by itself imposes no such two-answer requirement.

![The orange part of the projected disk demands different physical pads. The optimized mean shortfall peaks at perpendicular transverse directions.](unequalpads.png)

## The two settings

Keep [80Z's two stores and payment rule](balanceaxis.md). Work in units of pulse energy at fixed frequency. Give the loader the pure preparation $s$, the cosine-distributed hidden arrow $x$, the menu and the fixed sign-to-pad assignments. Its nonnegative reserves $R_A,R_B$ may be correlated arbitrarily with $x$ but must add to at most one on **each launch**. After loading choose a setting independently. The reported pad is fixed by the incoming hemisphere sign for that setting. The nominal fractions arriving at the pads equal their projector probabilities. Gross supplies arriving later, including link flow, count as extras. Exposure to the chosen setting before loading, or wiring that changes with the hidden point, would change the model.

Set $s=(0,0,1)$ and take the poles assigned to pad A as

$$
 a_1=(\sqrt3/2,0,-1/2),\qquad a_2=(0,1,0).
$$

The A fractions are $1/4$ and $1/2$. We can name the first rare pad A without loss of generality. Reversing the second assignment changes nothing below. The [disk chord argument](stretchdisk.md) shows that $a_1$ selects the right quarter of each horizontal chord. Reflection across the horizontal diameter preserves this selection and interchanges the two possible second signs. Thus

$$
 P(C)=1/8,\qquad C=\{\text{first setting wants A, second wants B}\}.
$$

The two demands on $C$ are $R_A\ge.75$ and $R_B\ge.50$. Let $D_j$ be the positive part of the shortfall for the pad required by question $j$, using the initial loading and that question's own incident fraction. Then $D_1+D_2\ge.25$ on $C$. With a fair choice $J$,

$$
 \boxed{E D_J\ge1/64,\qquad P(D_J\ge1/8)\ge1/16.}
$$

Both bounds are sharp. Reserve .75 for A if the first question selects it, otherwise .50 if the second selects it, otherwise zero. Give B the remainder. The only deficit is .25 when the second question is asked on $C$. The controller either supplies this extra amount, moves it across, or fails. The two counterfactual amounts are **never** counted as two payments on one launch. The random choice converts their sum into a bound on the one real demand.

## Why this pair is optimal for mean shortfall

Optimize the guaranteed mean over two settings, allowing the hardware to choose its fixed relabelings and any division of one pulse. Write $0\le p\le r\le1/2$ for the rare probabilities and $t$ for the overlap of their rare sets. For equal probabilities choose either outcome as rare. If A gets both rare labels, the only conflict has mass $p-t$ and shortage sum $r-p$. If A gets the second common label instead, the mass is $t$ and the sum $1-r-p$.

To see exactness, if the A fractions are $q_1\le q_2$, a demand for A requires $R_A\ge1-q_j$ and one for B requires $R_A\le1-q_j$. Only A then B can conflict, with gap $q_2-q_1$. On each conflict satisfy the more probable choice exactly, otherwise satisfy both. If the two choices have probabilities $\lambda,1-\lambda$ the optimum mean cost is therefore

$$
 \min(\lambda,1-\lambda)\min\{(r-p)(p-t),(1-r-p)t\}.
$$

The first factor is largest for fair choice. For $p<1/2$ the inner minimum is highest at the intersection of a descending and an ascending line in $t$. Even allowing arbitrary overlap we obtain the ceiling

$$
 \frac{p(r-p)(1-r-p)}{2(1-2p)}
 \le \frac{p(1-2p)}8\le\frac1{64}.
$$

The first inequality uses that the two nonnegative factors sum to $1-2p$. The endpoint $p=1/2$ has zero gap. Our pair realizes equality with $p=1/4,r=1/2,t=1/8$. This optimizes the stated **mean** for a two-question design. It is not a universal optimum for all flags, larger menus, multiple gates or different reserve caps.

## Counterexamples that locate the premise

* For a common chord orientation, the two rare sets can be nested and $t=p$. For equal splits simply set the stores to half each. Both repairs can give zero deficit.
* A common uniform balance can decide A when $R_A>1-q_j$ and pay with no deficit at both settings. It reproduces the right two marginal frequencies but changes which hidden points answer A. This is the [nested coupling](unequalpads-protocol.md).
* A qubit prepared along $s$ gives A probabilities .25 and .50. With a separately loaded half pulse per pad and a payment controller crediting the indicated fractions, the mean nominal shortfall is $1/32$ and a .25 top-up is needed on one eighth of launches. Single-qubit theory specifies the sign probabilities. The credits, reserves and full payment rule describe an additional physical circuit.
* A cap on **mean preload** alone fails. Allocate the maximum required at each pad over the two questions. In sectors AA, AB, BA, BB the needed totals are .75, 1.25, .75, .50 with probabilities $1/8,1/8,3/8,3/8$. Mean cost is $23/32=.71875$. Thus even a smaller mean suffices if some individual launches can carry more than one spare pulse.

## Read the supply line, not the arrow

Use a single local apparatus. Independently calibrate each delivered amount and meter gross extra energy admitted from the setting choice until the payment deadline. Count positive work by controls, switched storage, rerouted signal and other energy in the backward causal regions using the [79S accounting](conefill.md). Include the control energy that reaches the loads. Verify the total preload bound per launch without needing its division. Do not credit later refunds. A launch is flagged for missing, multiple, late or incorrect-size payment, or extra supply above .08. Count each launch once. A purported full payment requires at least .99. The instrument must obey the operational definition of a sign on successful launches.

On a conflict, two unflagged possibilities would require at least $2(.99)=1.98$. At most $1.01+.26+.51+2(.08)=1.94$ is available in the two required pad budgets combined. The .26 and .51 bound the incident credits to the conflicting pads. We use only their distinct preloads once each. Thus one alternative must be flagged. A separate calibration must bound incorrect sign assignments or deviations from the specified hidden rule. A measured label frequency alone does not certify the rule.

For example allow preparation chord error .01 and .004 radians on each axis. Within the cosine family the total variation from changing $s$ is $\|\Delta s\|/2$ by pairing antipodes. For a fixed preparation, a sign change from rotating an axis by $\delta$ has probability at most $2\delta/\pi$, since the disagreement lunes are antipodally symmetric and the antipodally averaged density is at most two relative to uniform area. These errors leave $P(C)>.11$. If each setting still has conditional chance at least .49 given all loading variables, and .003 absolute probability can be lost to all other faults, the measured floor exceeds .05. Independent calibration of an arbitrary hidden state is unavailable in a real qubit. This is a conditional test of the model.

Use 500 independent launches. Nine flags or fewer challenges the .05 floor, with adverse binomial tail .000169. More than nine challenges the specified balance-only controller with an externally justified .003 ceiling, with risk .00000384. Other orientations are diagnostics. Failure to certify all the supplies or pre-choice isolation prevents either interpretation.

## Checks and next question

Run `python3 -B LocalExchange/unequalpads.py` with the [replay environment](README.md#replay), seed 81001. Independent linear programs optimized the two continuous reserves and two deficits on every sign sector at several budgets. Maximum formula difference was below $10^{-11}$. A grid over arbitrary overlaps approached .015469 from below against .015625. A separate angular integral agreed with projected-disk draws to .004. In 480,000 launches the mean shortfall was .015647 and the flag rate .06259 (sampling standard error .00035), with comparable results after reversing the second assignment. The held-out .18/.43 split at 1.16 radians gave mean .00753 against .00750 estimated from the full sector frequencies. These numerical controls do not prove the optimization.

**Decision.** The same hidden point fails to fund its own answers under a per-launch cap. We removed the division law, at the cost of specifying two different incident splits and a physical timing and supply model. The payment size remains assumed. Next vary the menu instead of requiring a hard cap on every launch.
