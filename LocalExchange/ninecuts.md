# 86O · Nine splits and a finite error budget

[Index](README.md) · [Prior work and test design](ninecuts-protocol.md) · [Program](ninecuts.py) · [Data](ninecuts-data.csv) · [Synthetic gates](ninecuts-trials.csv) · [Power](ninecuts-power.csv) · [Stress cases](ninecuts-checks.csv) · [Replay](README.md#replay)

A meter with four shared instructions could fit a few splitters exactly and fail between them. We can look for this even when the overall efficiency is uncertain. Increase the share reaching A in small steps. If one common instruction occurs often, its contribution to A must move from small to large. The observed steps limit how far it can jump. Somewhere along the way both counters have a chance to fire on that instruction.

![Nine sampled splits. A maximum computed from the observed single rates can exceed every observed double rate even after errors.](ninecuts.png)

In a simulated photon experiment the two single rates force at least **2.02%** doubles somewhere if there are at most four labels. The double counts put every setting below **0.895%** with the specified joint allowance. A perfectly shared continuous threshold also passes as an excellent photon source by this criterion. The result tests the detector restriction.

## A bound using only the measured settings

For $m$ ordered settings let $A_i,B_i$ include both reports, $C_i$ count both, in each case divided by all triggers. Use the [86N](fewthresholds.md) label model, including independence given the label and fixed weights. Only A must be nondecreasing at each label. No shape, fitted efficiency or monotonicity assumption for B. Choose any $H\ge\max(0,\max_i(1-A_i-B_i))$. Define

$$
d=\max\{A_1,\max_{i<m}(A_{i+1}-A_i),1-H-A_m\}.
$$

Then for at most $K$ labels

$$
\max_i C_i\ \ge\ \frac K4\left[(1/K-H)_+^2-d^2\right]_+ .
$$

**Proof.** Take a largest label with mass $w\ge1/K$ and let $x_i$ be its contribution to A. The [single-label inequality](fewthresholds.md) is pointwise, so $C_i\ge x_i(w-H-x_i)_+/w$. Suppose $L=w-H>d$. Clip the sequence $x_i$ to $[0,L]$ and add endpoints 0 and $L$. Every step is at most $d$ by monotonicity and $x_m\ge w-1+A_m$. Hence some actual observation lies within $d/2$ of $L/2$. It must be interior to the clipping range. Completing the square gives $(L^2-d^2)/(4w)$. Where positive this increases with $w$ since its derivative is $(1-(H^2-d^2)/w^2)/4$. If $1/K-H\le d$ the claimed bound is trivial.

**Secondary weighted check.** Add formal endpoint triples $(0,1,0),(1,0,0)$ and let $D=\max_i\Delta A_i$ on the extended list. Then

$$
\sum_i\Delta A_i (C_i+C_{i+1})/2
\ \ge\ \frac{(1-KH)_+^3}{6K}-\frac{KD^2}{6}.
$$

For each label extend $x$ to $0,w$. The function $f(x)=x(w-H-x)_+/w$ plus $x^2/w$ is convex. Thus the integral of $f$ over a step of size $u$ is at most its trapezoid plus $u^3/(6w)$. Sum steps, using $\sum u=w$, $u\le D$ and the endpoint bounds on $C$. Sum over labels and apply the convexity calculation of 86N. These artificial endpoints are just a device in the proof. No assumed physical responses at unmeasured powers enter. The weighted comparison was weaker in the primary simulation.

## What would be tested

1. Fix identical wave packets, matched receiver modes and a verified empty unused port. Interleave the nine settings independently of any detector state, with equal totals. Verify local power ordering separately at the gate, including any phase changes. Count all four records with a fixed time window. Reset and wait longer than recovery. Check background, afterpulses, missed triggers and assignment errors independently. A total residual bias budget of .001 in each field is a design target. Failure to bound it, drift correlated with setting, or memory invalidates the quoted inference.
2. For the conventional benchmark, let $r=.001$ be the chance of two incident photons and otherwise use one. Each reaches A or B with probabilities $\eta p,\eta(1-p)$ including efficiency, $\eta=.95$. With $F(x)=(1-r)(1-x)+r(1-x)^2$ and independent dark probability $b=.0001$, $1-A=(1-b)F(\eta p)$, $1-B=(1-b)F(\eta(1-p))$, and neither is $(1-b)^2F(\eta)$. Inclusion-exclusion gives $C$. This is a calibrated source example. The test itself uses no photon-number assumption.
3. For $n$ independent launches per setting bound all 27 field errors simultaneously by $e=.001+\sqrt{\log(5400)/(2n)}$ at 99% by Hoeffding and a union bound. Use the sample expressions for $H$ with $2e$ added to each deficit, then **that same chosen H** for $d$, with $e$ added at the ends and $2e$ on internal jumps. Reject only if the resulting peak exceeds $\max_i\widehat C_i+e$. The other models are diagnostic controls. For the secondary check enlarge each step and each measured double separately.
4. At the registered $n=80,000$ the [synthetic run](ninecuts-trials.csv) rejects, with margin 0.01126. The conservative [power calculation](ninecuts-power.csv) does **not** guarantee this at that size. For a guarantee, place a second band of radius $e$ between nominal benchmark and data, allowing worst-case bias in both comparisons. The lower gap at 120,000 per setting is just 0.0000724. At 200,000 it is 0.00596. These sizes suffice for at least 99% power under the stipulated model and independent sampling.

## Attempts to break it

Run **python3 -B ninecuts.py** in a disposable copy. Seed 8615. [Raw tables](ninecuts-data.csv) use independent multinomial counts per setting. [12,000 constructed cases](ninecuts-checks.csv) include repeated powers, unequal weights and losses, arbitrary B and near-deterministic transitions. No bound failed at $10^{-10}$ tolerance. Some tests have zero floor and carry no information. Simulation is separate from the proof.

* At unit efficiency the three quarter cuts give $d=1/4$. Four equal bins give $C=0$ there. A coarser menu can be useless.
* With three labels of weights $1,2,4$ divided by seven, take each binary digit of the setting index at the six interior sevenths, B complementary. Marginals rise and fall perfectly but individual responses reverse. Doubles vanish despite a putative peak floor 0.06803. The aggregate trend cannot establish conditional monotonicity.
* Four ordinary bins and a 75% photon source do not trigger rejection. A continuous common hand does trigger it, just as expected for a resource outside this null.

**Decision.** This removes the need to fit an entire marginal curve. It leaves the unseen monotonicity assumption and says little about which settings extract the most information. Determine the exact smallest menu for zero doubles next.
