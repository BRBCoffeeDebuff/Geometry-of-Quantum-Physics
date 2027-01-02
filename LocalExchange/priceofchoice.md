# 81G · What the stores know before the choice

[Index](README.md) · [Prior work and test design](priceofchoice-protocol.md) · [Program](priceofchoice.py) · [Data](priceofchoice-data.csv) · [Spinor grid](priceofchoice-grid.csv) · [Trials](priceofchoice-trials.csv) · [Precision](priceofchoice-risk.csv) · [Replay](README.md#replay)

**One hundred units arrive. Fifteen go one way, eighty-five the other, to the nearest unit. Which side can pay out a hundred?** If the first side already has ninety units and the second ten, the answer is easy. Change the splitter after the stores have been read. A controller that always pays from the side that can afford it has left a clue to the answer in the early readings. With two settings this clue can be too good for an isolated qubit.

This is a test of the interface between a recorded energy and a later decision. A classical switch reading the balances reproduces the proposed geometry exactly. Such a switch can also be implemented within quantum mechanics.

![The least achievable qubit score at each reserve pair, and simulations with and without an isolated qubit.](priceofchoice.png)

## The experiment and the surprise

Measure energy in units of a prescribed pulse $E_0$, with corresponding action $E_0/\omega$ at fixed angular frequency. Write $c=1/\sqrt2$, $l=(1-c)/2$ and $h=1-l$. The two possible settings have rare Bloch poles $u=(c,0,-c)$ and $v=(-c,0,-c)$, at right angles. The nominal input is $s=(0,0,1)$. Both give rare probability $l=0.146447$ by the usual projector rule.

1. Record nonnegative reserves $A,B$ at two contacts before a private fair choice. The meter may change the state arbitrarily. No advance setting information.
2. For the first setting send external credits $(l,h)$, for the second $(h,l)$. These amounts stay fixed, even for a disturbed qubit. Read the sign. The rare sign names the first pad at setting one and the second pad at setting two. The common sign names the other pad.
3. A single named pad should pay one unit. Let $I$ indicate a rare sign, $d=l+c I$ and $D=(d-R)_+$ for the reserve $R$ at the named pad. This is the *nominal* shortfall calculated from the record. It lower bounds the extra supply needed for the specified payment. Measure gross incoming work after the choice and actual paid energy separately. A failed payment remains in the record.

In [the planar controller](balanceaxis.md), $A$ is uniform, $B=1-A$. Each question chooses the side able to pay. The [single chord](stretchdisk.md) gives exactly the same two signs, rare when $A>h$ on question one and $B>h$ on question two. Thus $D=0$ and both rare rates are $l$. At $A=.90$, question one wants the rare first pad and question two wants the common first pad.

Suppose instead the final sign comes from a calibrated qubit projector with no later use of the stores in choosing the sign. All early readings and previous history can inform the conditional qubit state. If both rare rates are exactly right, the average Bloch vector $r$ satisfies

$$
 s\cdot r=-(u+v)\cdot r/\sqrt2=1.
$$

Every conditional state must then equal $s$, since each projection on $s$ is at most one. Both rare outcomes are possible at **every** early reading, almost surely. Zero shortfall requires both reserves at least $h$, hence at least **1.707107** spare pulses in total. Giving both pads $h$ works. A perfectly undisturbed pure signal with independent uniform complementary reserves instead has mean deficit $lh/2=1/16$. These conclusions use two probabilities, with no state tomography assumption beyond the final qubit model.

## A sharp score away from perfect rates

Define
$$
 F=(3-\sqrt5)/4,\qquad \gamma=(F-l)/c,\qquad
 Y=I+D/c+\gamma[\min(A,h)+\min(B,h)-1].
$$

For an isolated calibrated qubit, **$E Y\ge F=0.190983\ldots$** for any loading. The geometric controller gives $l-\gamma l^2=0.145096\ldots$ since the two clipped excesses integrate to $l^2$. Without clipping its mean score is $l$, also a conservative upper bound here. The conditional bound needs no cap on any launch or even on the mean. In particular, with mean total reserve at most one, $E(I+D/c)\ge F$.

**Proof.** Condition on the early record. With $\Pi_u=(1+u\cdot\sigma)/2$ and likewise for $v$, define
$$
 w=1+(h-A)_+/c,\quad z=1+(h-B)_+/c,\quad
 x=(l-B)_+/c,\quad y=(l-A)_+/c.
$$
The minimum conditional expectation before adding the reserve charge is the smaller eigenvalue of
$$
 [w\Pi_u+x(1-\Pi_u)+z\Pi_v+y(1-\Pi_v)]/2,
$$
namely $(w+x+z+y-\|(w-x)u+(z-y)v\|)/4$. This is an ordinary [weighted uncertainty relation](priceofchoice-protocol.md).

It suffices to examine $l,h$ per reserve. Excess above $h$ changes nothing. A pad with less than $l$ is short every time it is named. Its naming probability is at least $(1-\|u-v\|/2)/2=l$, even for a state chosen to minimize it. Raising its reserve to $l$ lowers expected deficit cost at rate at least $l/c>\gamma$ for the same state. Between $l$ and $h$, the score for any fixed state is affine in each reserve, hence some corner does as well or better.

| Reserves | Least score including charge | Reason |
|---|---:|---|
| $h,h$ | $l+\gamma c=F$ | Both rare weights are one |
| $l,h$ or $h,l$ | $F$ | Weights two and one give vector length $\sqrt5$ |
| $l,l$ | $2l-\gamma c>F$ | Both weights are two |

At $(l,h)$ the pure state with Bloch direction $-(2u+v)/\sqrt5$ attains equality. This setting costs exactly one spare pulse. Perfect payment alone is weaker than the full comparison. With reserves $(h,l)$ use state $-v$ so the second rare outcome cannot occur. Payment always succeeds, but the two rare rates are $1/2$ and zero. Mixing with the mirrored design makes both rates $1/4$. A single setting without a state promise also allows early selection of its eigenstate.

## Checks, calibration and limits

Run `python3 LocalExchange/priceofchoice.py` with the [pinned environment](README.md#replay), seed 81007. Matrix diagonalization and rotations check the formula to $10^{-10}$. An independent spinor projection scans up to 3,072 angles and 1,025 levels per pad, minimizing the two separate reserve terms at the **same** angle. Random mixed states include excess reserves. A second pair at $l=.25$ uses transverse coordinates $\pm\sqrt{1-c^2}$, $c=.5$. Its corner checks use $\|2u+v\|=\sqrt{5+4u\cdot v}$. Only the orthogonal pair is primary.

In 480,000 simulated launches per control the disk gave .14488 and the independent qubit .23412. The target means were .14510 and .23348. The table reports sampling errors, and the grids have none. Knowing the choice early permits preparation in the affordable eigenstate. A classical selector after the choice can also implement the chord with no qubit. Both controls reproduce every simulated disk sign. They expose the importance of isolation.

**Prospective rule.** Use 100,000 independent starts and one preselected score. Its range lies in $[-\gamma,1+h/c+\gamma c]$. For a missing, double or unresolved sign or an unusable reserve record use the high endpoint when testing the qubit lower bound, the low endpoint for the geometric upper bound. Reject the isolated qubit comparison below .168715 using the high assignments, or the specified controller above .168715 using the low ones. With at most .008 systematic shift in the tested direction, each one-sided Hoeffding risk is below .00051 under its respective model, conditional on the calibration bounds. The rule can be inconclusive. Do not select the 25/75 control afterward.

Independently check pulse units and early meter offsets, choice timing and wiring, side inputs, single-mode preparation, and the two projector effects on separate known states. For example, reserve errors bounded by .001 each change the score by at most $.001(1/c+2\gamma)$. A uniform .002 error in conditional outcome probability costs at most .002 times the score range. Allocate the remainder to source contamination, bias of the choice and other systematic errors. Projector calibration **conditional on the early record** is a strong premise. A circuit that reads the stores can pass a test of just the two marginal rates. A polarization click does not itself measure the budget. Use a separate calibrated drive for the credits. Count a missing trigger against sensitivity and audit extraneous work, loss, dark signals, repeat counts and recovery across the full timing window.

**Decision.** Two directions suffice for this comparison because we changed the question from [a hidden point with arbitrary funding](smallmenu.md) to an early *measured* record and an isolated final system. It does not settle the four-direction question. The qubit derivation is shorter than the controller once we require only the rates. Neither it nor an energy ledger derives the pulse unit. Next test whether ordinary input calibrations can replace the assumption about the post-meter system.
