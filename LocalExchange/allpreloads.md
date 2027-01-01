# 81B · The exact mean reserve for a free analyzer

[Index](README.md) · [Prior work and test design](allpreloads-protocol.md) · [Program](allpreloads.py) · [Data](allpreloads-data.csv) · [Wiring](allpreloads-wiring.csv) · [Menus](allpreloads-trials.csv) · [Quadrature](allpreloads-grid.csv) · [Controls](allpreloads-controls.csv) · [Design](allpreloads-risk.csv) · [Replay](README.md#replay)

**For a free choice of any direction, this sign model needs an average of exactly 1⅓ spare pulses to guarantee one local payment.** The incoming pulse is additional. A simpler shared balance can reproduce the ordinary single-reading rates with just one spare pulse. The extra third is the cost of requiring the *same point on the sphere* to decide the pad in every direction, within this particular budget model.

The key is to ask how little of the incoming pulse can reach a pad when the arrow nevertheless selects it. A point near the rim of the disk can select a pad receiving almost nothing. That pad must be prepared to make up almost the entire payment. The other pad still has to be ready for at least a half.

![One pad must be ready for half a unit, the other for up to a full unit. Increasing angular resolution approaches the continuum cost.](allpreloads.png)

## What is counted

Fix a known pure direction $s$. Before the setting choice draw an incoming arrow $x$ with [cosine law](../Receivers/hemisphere-proof.md) around $s$. A projective setting has two poles $a,-a$. Select the pole $b$ whose dot product with $x$ is positive. A fixed assignment at each setting maps the two poles to physical pads A and B. It may depend on $s$ but cannot use the hidden point. Allow the nonnegative preload of each pad to depend arbitrarily on $s,x$, the whole menu and additional private randomness. The actual setting is free and independent of those variables.

The calibration sends fraction $q_b=(1+s\cdot b)/2$ of one pulse to the pad for $b$. To deliver one unit locally it needs at least $1-q_b$ in its store. This is the [same supply model as 81A](unequalpads.md). Assume no extra supply until payment for the ideal guarantee. Count only the initial usable reserve. A reset, repeated operation, control work and recovery of unspent energy are separate questions. This cost has units of pulse energy, or of pulse action at a fixed carrier frequency. We have not derived the unit.

For a given menu and wiring the cheapest division is immediate. At each pad separately store the supremum of the demands on that pad, using zero if there are none. For an infinite menu the lower bounds below require only countably many questions. A statement of success almost surely at each of those questions suffices. No conditioning on a particular measure-zero arrow is needed.

## All directions, exact answer

Let $r=\sqrt{1-(s\cdot x)^2}$, the radius projected perpendicular to $s$. Then $r^2$ is uniform. For balanced settings $s\cdot a=0$, each answer needs half a pulse. Take $k$ equally spaced unoriented diameters of the transverse circle. Their signs cut the disk into $2k$ equal sectors with distinct sign words. Flipping any subset of assignments preserves this distinctness. Only two words can select the same pad every time. Thus outside a fraction at most $1/k$, **both** stores must have at least half. Use the countable union of these menus as $k$ increases. The exceptional probability for the whole family is zero.

Now minimize $s\cdot b$ over selected poles $b\cdot x>0$. Resolve $s$ parallel and perpendicular to $x$. The parallel part contributes nonnegatively and the transverse part is bounded below by $-r$. Approach this bound from the selected side by taking the pole almost opposite the transverse part. A countable dense set suffices by continuity on the open hemisphere. At least one pad must thus have reserve at least $(1+r)/2$, regardless of how the assignments vary. These bounds give

$$
 R_A+R_B\ge 1+r/2,\qquad
 E(R_A+R_B)\ge 1+\frac12\int_0^1 2r^2\,dr=\frac43.
$$

**Attainment.** Wire the less probable pole to A and the more probable to B, breaking an equal split in any fixed manner. Load $(1+r)/2$ at A and $1/2$ at B. The inequalities above verify every demand. A constant upper bound valid almost surely on the total must be at least $3/2$, also attainable. For example, radius .8 needs a total of 1.4. The bound describes a single payment with access to the incoming hidden point.

## Twelve settings and a finite margin

Use eight balanced axes at transverse azimuths $j\pi/8$, $0\le j<8$. Add four settings with a quarter-probability pole at azimuth $j\pi/2$, $0\le j<4$, with $s\cdot a=-1/2$. For any fixed wiring let $M$ be the sum of the two maximum demands. Each demand is at most .75. Let $H$ denote both pads occurring among the balanced settings and $G$ a rare outcome requested at least once among the four biased settings. Pointwise,

$$
 M\ge .5+.5\,1_H+.25\,1_G .
$$

At least one pad needs .5. On $G$ one needs .75 whether or not $H$ holds. The balanced sector argument gives $P(H)\ge7/8$. For the nearest of the four biased azimuths the angular difference $d$ is uniform in $[0,\pi/4]$ in absolute value and independent of radius. Its rare pole wins when $\sqrt3 r\cos d>\sqrt{1-r^2}$. Therefore

$$
 P(G)=\frac4\pi\int_0^{\pi/4}\frac{3\cos^2 d}{1+3\cos^2 d}\,dd
 =1-\frac2\pi\arctan(1/2)=.70483276\ldots .
$$

Consequently **$EM\ge1.11370819\ldots$**, rounded down at the last digit. This finite lower bound need not be sharp. It excludes a mean-one reserve even with no hard per-launch cap. The simpler [two-question bound](unequalpads.md) could not do that.

## A bounded test that includes missed payments

The physical meter need not estimate arbitrarily large values of stored energy. Read the preloads before the setting choice and clip each to $[0,.75]$. Choose each balanced setting with probability $.5/7$ and each biased setting with probability $.75/7$. This gives higher sampling weight to the largest potential deficits. Count a failure $F$ for missing, late, multiple, undersized or otherwise invalid payments, unreadable launches or excess incoming work or link transfer. Use the per-launch score

$$
 S=\min(.75,R_A)+\min(.75,R_B)+7\,1_F,\qquad 0\le S\le8.5 .
$$

Here the physical reserves are nonnegative. Log all trials including those with saturation. If the preloads cannot be read on a launch, flag it and use conservative bounds on its two contributions. A large preload outside the measurement range cannot inflate the mean silently.

To verify the inequality fix the hidden variables before choice. For each pad consider a setting requiring its maximum. These settings are distinct when both maxima are positive. If that pad's clipped reserve is below its maximum by more than $\epsilon$, the corresponding setting must fail whenever a successful payment requires at least nominal demand minus $\epsilon$ from the preload. The missing amount is at most .5 for a balanced witness and .75 for a biased one. It is covered by seven times its setting probability. Summing and averaging gives $ES\ge EM-2\epsilon$. This argument needs neither a joint measurement nor an actual record of the hidden arrow. With exact calibration and mean at most one the flag probability alone must exceed .0162.

### Prospective precision and rejection

Use one local apparatus with externally calibrated credits and load measurements, synchronized deadlines, charges for positive control work and independently randomized settings. For example require payments of at least .995, incident credits at most .005 above nominal and extra supplied energy at most .005 on unflagged launches. Then $\epsilon=.015$. Check meter response near clipping, leakage of settings and all energy paths including reset transients. An estimate of net flow that cancels opposite transfers does not suffice.

* Allow .006 error in the ideal lower bound on $EM$ from angular and preparation calibration. For example the [sign stability bounds in 81A](unequalpads.md) give $1.5(.001/2+12\cdot2\cdot.0004/\pi)<.006$ for .001 preparation chord error and .0004 radians per axis. The credits must independently meet their tolerances.
* Allow .004 error in mean clipped sum and .002 absolute flag probability for other faults. This leaves a floor above $1.113708-.030-.006-.004-.014=1.059708$. Use 1.058 conservatively. These conditions include a faithfully implemented sign rule and the stated free setting probabilities. A real qubit does not independently certify a hidden arrow.
* The [common threshold controller](resetprice.md) stores one pulse, splits it uniformly, and always selects a pad that can afford payment. Its ideal mean clipped sum is .9375. Even using only its upper bound one, with the meter and flag allowances the score mean is at most 1.018.
* For 400,000 independent identically calibrated launches, challenge the sign model at sample mean at most 1.038 and challenge the specified threshold device above 1.038. For a variable in $[0,8.5]$ the exponential moment is bounded by that of the endpoint coin with equal mean, by convexity. The corresponding Chernoff bounds using binary relative entropy on the scaled means give false challenges below .000037 and .000030. The two are separate, conditional hypotheses. Calibration errors beyond the allowances invalidate this decision.

## Checks and limits

Run `python3 -B LocalExchange/allpreloads.py` with the [replay environment](README.md#replay), seed 81002. Discrete search on up to 512 rings of 512 directions converges to the continuum construction. Direct dot products on a separate subset check the shortcut using nearest azimuth. Independent quadrature of the angular fraction at 2,048 points agrees within $10^{-7}$. Among 400,000 draws the mean continuum total was 1.333446. Scanning all 4,096 wirings of the twelve settings on the same sample gave a lowest sample mean 1.150011. This is a selected simulation result. The proof uses 1.113708, with no selection of wiring from data. The held-out three balanced and three biased settings give only .998139 by this analytic estimate, insufficient despite a higher empirical minimum.

A pure qubit and two independent half-loaded pads yield failure or top-up rate $3/28$ with the given choices, since only the rare biased outcomes lack enough. The projector law alone gives the signs. A controller told the setting before loading could instead prepare only the deficit of the chosen pad in the arrow model and use far less than one unit. The timing premise is essential.

**Decision.** The larger menu closes the mean-budget loophole for the proposed identification. The threshold controller is simpler if only the ordinary rates are wanted. Neither geometry explains the unit, the source, or the permanence of a record. The gap between the finite proof and the assignment scan suggests a smaller exact experiment might suffice.
