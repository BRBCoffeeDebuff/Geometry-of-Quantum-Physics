# Extending a weak square law by actual unions

[Reader version](fourports.md) · [Literature and design](fourports-protocol.md) · [Checks](fourports-check.md)

## The new premise

Fix one calibrated input list $X$ with $L(X)\le1$ and put $p(t)=q(\sqrt t\,X)$, $0\le t\le1$. This is the selected event rate after power transmission $t$. By [45E](darksum-proof.md), for $t<1/4$ every single component and pair is in the proved range. Hence $p(t)=\lambda t$, where $\lambda=c|S(X)|^2$. Alternatively take this weak law as separate calibration. These are ideal pre-background events.

In an equal $m$-port subdivision of that output, with the other splitter inputs empty, require actual binary records with
$$
 \Pr\left(\bigcup_{i\in A} E_i\right)=p(t|A|/m).
$$
This compares the chance of **at least one** report in the indicated group with one detector at the group's total transmission. It includes the whole group and the singletons. The records coexist in one run of that experiment. It is not required to have a common outcome assignment across incompatible settings. There is no independence or no-coincidence assumption. This comparison can fail for mismatched counters, unaccounted loss, incident light in other inputs or different dark exposures. It also presumes scalar attenuation multiplies each contribution as calibrated.

## Three suffice

If $p$ is linear through the fractions $t/3$ and $2t/3$, two detector events in the equal three-way split have intersection $2p(t/3)-p(2t/3)=0$. All three are disjoint up to probability zero. Thus $p(t)=3p(t/3)=\lambda t$. Starting at $[0,1/4)$ this extends the interval by $3/2$ per round, reaching one after four rounds. For the full input alone use the five total transmissions
$$
 8/27,\quad 1/3,\quad 4/9,\quad 2/3,\quad 1
$$
in that order. Every required smaller transmission is already known or below $1/4$. For any other target, scale this list by that target. No assumption of smoothness or of an exact total detection rate is needed. Once $p$ is linear, **any** subdivision obeying the same single and total comparisons has no multiple reports, since the sum of the marginals minus the union is $E[(K-1)_+]$ for the click count $K$.

## Two do not suffice even at arbitrary ratios

Here is an alternative compatible with all the dark tests and the fixed single and pair coefficients. For any allowed list set
$$
 q(X)=|S(X)|^2-\tfrac13\sum_{x\in X}(2|x|-1)_+^3 .
$$
At most one term can contribute. If its magnitude is $m>1/2$, then $|S|\ge2m-1$, ensuring $0\le q\le1$. Exact cancellations and every weak rate agree with the ordinary law. The change is to the isolated response only.

For this list $p(t)=t|S|^2-(2m\sqrt t-1)_+^3/3$ using the largest path magnitude $m$. The subtracted function is convex and zero at zero. On its positive region its derivative is $m(2m\sqrt t-1)^2/\sqrt t$ and is increasing. It is bounded by $m\sqrt t(2m-1)^2\le|S|^2$. Thus $p$ is increasing, concave and subadditive. At any split into $a,b\ge0$, $a+b\le1$, the overlap $p(a)+p(b)-p(a+b)$ lies between zero and the smaller marginal. This defines a valid two-output record, including probability $1-p(a+b)$ of neither. It even allows a tree checking only sibling unions. Sample a parent bit, then condition the two-bit law on the parent being their union and recurse. This does not guarantee consistency for arbitrary groups spanning the tree.

With a full-strength single input, $p(1)=2/3$, $p(1/2)=.47631$, $p(1/4)=.25$. These violate the following inequality. Thus three is the minimum number of simultaneous detectors for the universal inference in this class of tests, with arbitrarily many **separate** two-output runs allowed. Stronger assumptions connecting such runs could change the minimum.

## Four give a simple robust diagnostic

Write $C(t)=2p(t/2)-p(t)$. For four equal outputs, the intersection of the two half-group reports is the union of four pair intersections across the halves. Hence
$$
 C(t/2)\le C(t)\le4C(t/2).
$$
The upper factor four is attained by two identical incident photons with independent per-photon detection efficiency $\eta$, where $p(t)=1-(1-\eta t)^2$ gives $C(t)=\eta^2t^2/2$. This example satisfies union consistency while violating exact weak linearity. For the alternative at full strength the corresponding numbers are .285955 versus $4(.023689)=.094757$.

If each subset comparison has absolute error at most $\epsilon$ in probability then
$$
 -3\epsilon\le C(t)\le4 C(t/2)+15\epsilon .
$$
Each intersection costs at most three errors, including the two half groups. If $p$ is within $\delta$ of $\lambda t$ at $1/8,1/16$, then $C(1/8)\le3\delta$. Use four-way comparisons at $1/4,1/2,1$. Since $p(1)=8p(1/8)-4C(1/4)-2C(1/2)-C(1)$, we obtain the conservative bounds
$$
 \lambda-344\delta-525\epsilon\le p(1)\le\lambda+8\delta+21\epsilon .
$$
The chance of multiple clicks among the four at full strength is at most $6[C(1/2)+3\epsilon]\le288\delta+468\epsilon$, clipped to one. Exact weak calibration with uncontrolled group errors is insufficient.

## What carries the inference?

Comparing **sums of expected clicks** to the unsplit rate as well as comparing the union would impose no multiples directly. We only used the union. Conversely a coherent pulse with an ordinary on/off meter gives $1-e^{-\nu t}$, also consistent for unions and nonlinear for any $\nu>0$. Mere agreement of groups cannot pick single-photon optics. The geometric weak law, or another source-specific premise, is essential. The proof covers multiple subdivisions of one output. It does not yet assign joint probabilities to distinct original ports, explain an action unit or build a detector.
