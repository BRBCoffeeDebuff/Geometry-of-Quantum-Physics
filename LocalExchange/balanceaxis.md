# 80Z · A chord that can pay a detector

[Index](README.md) · [Prior work and test design](balanceaxis-protocol.md) · [Program](balanceaxis.py) · [Data](balanceaxis-data.csv) · [Planar](balanceaxis-planar.csv) · [Transport](balanceaxis-grid.csv) · [Trials](balanceaxis-trials.csv) · [Design](balanceaxis-risk.csv) · [Replay](README.md#replay)

**Within a single plane the two calculations use exactly the same number.** Where a point sits along a chord can also be the fraction of a spare pulse waiting at detector A. The side picked by geometry then has enough to pay a full pulse. Restoring the balance for another reading performs precisely the stretch that restores the probabilities.

This works because we gave the equipment a full spare pulse and told it how much to pay. The geometry still owes us the size of the payment. And if the next direction can leave that plane, the two rules can disagree about which pad can afford it.

![Planar measurements move energy after each payment. Switching between two orthogonal transverse directions can require a transfer before payment.](balanceaxis.png)

## What is physically being equated?

Normalize energy by a fixed pulse energy $E_0$. For a single angular frequency $\omega$ the corresponding action is $E_0/\omega$. Work in the [79S receiver](conefill.md) with one incoming pulse split between A and B, and an extra preload of $R$ and $1-R$ in the two local stores. Here $R$ denotes a measured reserve fraction, distinct from the original score minimum. Each gate requires exactly one unit deposited in one load. Charge all supply and traffic before payment separately from the flow that restores readiness afterwards. Supplying a new probe for the next gate costs another incoming pulse. This is a driven analogue, with a continuing state label. A sequence of destructive absorptions does not by itself preserve a qubit.

### A fixed plane

Let all prepared and measured directions lie in a common plane with unit normal $k$. For current state $s$, the chord direction is $e=k\times s$. Use the [80Y coordinates](stretchdisk.md) and set $R=U$. Choose which reported sign names physical pad A so that its pole $b$ is $a$ or $-a$ with $e\cdot b\ge0$. If collinear, use $b=s$. This is a known wiring convention based on the state label and setting, independent of the hidden point. Send A the fraction $q=(1+s\cdot b)/2$. The **same comparison** $R>1-q$ both selects A by the hemisphere rule and makes A the only pad with at least one unit. For $R<1-q$ it is B. Ties are null for the uniform chord. Parallel deterministic outcomes require no stretch.

The remaining A balance $r$ and the target for the next gate are

| Paid from | $r$ | New A balance |
|---|---|---|
| A | $R+q-1$ | $r/q$ |
| B | $R+q$ | $(r-q)/(1-q)$ |

The right column is simultaneously the [minimum mean transfer of 79U](resetprice.md) and the [new chord coordinate of 80Y](stretchdisk.md), in the frame $k\times s'$ after updating the pole $s'$. Neither operation uses the next setting. For $q=.70,R=.58$ pad A keeps .28 after paying. Move .12 from B and the new coordinate is .40. The average crossing for this split is .21. No extra transverse coordinate is needed just to simulate the signs within this plane. The source of $q$, the controller, the uniform initial reserve and the payment size remain inputs.

## Two different planes

Fix a pure direction $s$. After loading, privately choose with equal odds one of two mutually perpendicular axes transverse to $s$. For both axes send half the input to each store. Allow either fixed sign-to-pad assignment at each axis. Couple $R$ with the hidden point in *any* way, but take $R$ uniform and keep the joint state independent of the choice. This is the preload forced by [79U](resetprice.md) under the wider split menu and isolated payments. A balanced menu alone does not imply it.

The two potential physical winners $B_1,B_2\in\{+1,-1\}$, positive for A, are independent fair bits. The two axes cut the projected disk into equal quadrants. This is a statement about simultaneous signs assigned by a single classical arrow. No joint quantum measurement is being assumed. A fixed preloaded balance can provide only the bit $\operatorname{sgn}(R-1/2)$ as the unique affordable pad. On the half of points where the two answers differ, one of the choices must disagree. This is the familiar [one-bit random access bound](balanceaxis-protocol.md).

For actual choice $J$ define the missing amount from the chosen pad's initial budget,

$$
 D=\max(0,B_J(1/2-R)).
$$

It is a **deficit**. To complete payment, at least $D$ extra units must reach that pad from a link or external supply. A payment failure is another possible record. Put $W=|R-1/2|$, $C=\{B_1\ne B_2\}$. The budget argument gives, for $g\ge0$,

$$
 P(D>g)\ge \tfrac12 P(C,W>g)
 \ge (1/4-g)_+,\qquad ED\ge \int_0^{1/4}(1/4-g)\,dg=1/32 .
$$

These bounds are simultaneously sharp. With $V$ independent uniform, set $R=.5+B_1(V+1_{C^c})/4$. The first bit is fair independently of conflict, so $R$ is uniform. All conflicts occur in the middle half of the reserve range. Moving exactly the missing amount when needed makes the commanded payment affordable. At an exact tie both may be affordable and the controller selects the commanded one. This is a one-gate optimum without any further readiness constraint.

If instead $R$ is the original chord for the first plane, the second sign is fair given $R$ by reflection of the other disk coordinate. This costs $ED=1/16$ and $P(D>.125)=.1875$. A balance-only controller simply picks the richer pad. It has the correct half rates without implementing the two simultaneous arrow signs. And a point mass at $R=.5$ makes both affordable, invalidating the uniform-law floor.

## How to look without observing the arrow

For an engineered test measure both stored energies before the random setting and the separate fractions of energy admitted to each pad. Record the actual payment labels and amounts, external work and gross link flow up to the deadline, and later reset traffic separately. Flag a missing, multiple or nonunit payment, or a measured deficit above .125. Every launch counts. The ideal uniform arrow floor is .125. The ideal balance-only flag rate is zero.

Standard qubit projections give equal signs. With a separately prepared independent uniform reserve meter and ideal readout, the label alone implies $P(D>.125)=.375$ for the nominal budget comparison. The quantum projector specifies no local power circuit. Achieving every payment in that independent design needs additional supply whenever there is a shortfall. A different physical correlation between meter and state requires a new prediction. None of these three calibrated joint readouts follows from the marginal 50/50 result.

As one prospective design, verify the absolute deficit error is at most .01 and $P(W\le.135)\le.28$. Require a fair choice independent of loading, with calibrated input and axis errors leaving conflict probability at least .49 in the specified model. These imply a floor $(.49-.28)/2=.105$. Allow .005 additional absolute error for misclassification and faults on both sides. At 400 independent launches, at most 12 flags challenges the .10 floor, more than 12 challenges the .005 balance-only ceiling. The binomial false challenges are below $7.2\times10^{-8}$ and $1.8\times10^{-7}$. Check calibration separately with known loads, monitored switch transients and padding of the readout window. No inference if the budget, signs, uncertainty or causal order cannot be established.

## Checks and assessment

Run `python3 -B LocalExchange/balanceaxis.py` with the [replay environment](README.md#replay), seed 80026. Nine adaptive planar gates on 320,000 samples used actual vector projections and separate energy ledgers. Mean transfer at .70 was .209885. A linear program coupled all four sign sectors to as many as 512 possible reserves, minimizing mean deficit and multiple threshold rates separately. Its threshold discretization is bounded by one grid cell here. The attaining example gave mean .031367, fraction short .25134 and fraction over .125 of .12506, against .03125, .25 and .125. The latter has sampling standard error .00058.

**Decision.** One planar variable has two jobs. It is a useful simplification inside a driven model that already assumes the packet. Movement to another plane breaks the interpretation with a fixed uniform preload. The next question is whether unequal incoming fractions force a conflict even for an arbitrary preload distribution.
