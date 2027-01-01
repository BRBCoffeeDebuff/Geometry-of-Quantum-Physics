# 82D · Three fractions can settle a balanced split

[Index](README.md) · [Prior work and test design](threefractions-protocol.md) · [Program](threefractions.py) · [Data](threefractions-data.csv) · [Settings](threefractions-orbit.csv) · [Iteration](threefractions-iterate.csv) · [Controls](threefractions-controls.csv) · [Trials](threefractions-trials.csv) · [Replay](README.md#replay)

Start with the reference splitter of [82C](oneturntwice.md), which transmits $q=(\sqrt5-1)/2$, about 61.8% by wave intensity. To check a 50% setting, compare going directly to that setting with going first through the reference, then through a splitter transmitting about 80.9%. The product is 50%. Check the 80.9% setting by collecting the complement of a 19.1% route. That route is the reference followed by 30.9%. Finally 30.9% is the reference followed by 50%.

**Three comparisons make a closed loop.** If the equal-intensity alternatives give the same distribution and the second splitter responds like a fresh device with the amount that reached it, the loop has a unique answer. A smooth reference gives smooth division. A packet reference gives binomial division. We need not assume that the new splitter itself pays in whole steps.

![Fractions around two closed loops and the diminishing influence of an arbitrary initial response](threefractions.png)

## One rule for all fractions

Use nonnegative action at fixed frequency. For an accessible sharp amount $s$, let $K_x(s)$ be the distribution of a selected output in $[0,s]$ at reference wave fraction $x$. Treat $x$ as a squared wave gain calibrated independently. A fraction can be obtained from wave interference before the division. We have no derivation here of the incoming wave or its phase. Put

$$
 y=T(x)=\frac{\min(x,1-x)}{q}.
$$

Because $q>1/2$, $y$ is always a realizable fraction. Construct an indirect distribution $H_x(s)$ by drawing the transmitted amount $R$ from the reference at input $s$ and then $V$ with law $K_y(R)$. Return $V$ for $x\le1/2$, and $s-V$ otherwise. The latter adds the reference diversion and the other downstream output as separate measured amounts. Do not coherently remix those ports.

The required **test** is $K_x(s)=H_x(s)$ for the relevant settings and accessible inputs. It compares the selected distributions, including zero and all partial readings. A physical cascade realizes $H$ under scalar conditional reuse. Alternatively, given the reference kernel and fresh downstream preparations, form the mixture from independently calibrated tables. Check the physical cascade separately against that mixture. The equality of classical intensities is motivation for this test. It does not prove the equality of distributions.

## Why the loop works

Compare any two candidate families by the largest mean absolute distance under optimal pairing divided by initial action,

$$
 d(K,J)=\sup_{s>0,x}\frac{W_1(K_x(s),J_x(s))}{s}\le1.
$$

Here $W_1$ is the integral of the absolute difference of the two cumulative distributions. The supremum can be over any collection closed under the indicated setting and incident-amount transitions. Use the same $R$ in both indirect descriptions. Pair the next readings optimally by using equal quantiles. Complementing leaves their difference unchanged. Thus the distance at input $s$ after this construction is at most $E[R\mid s]\,d(K,J)=qs\,d(K,J)$. The map $K\mapsto H(K)$ contracts by $q$.

The usual solutions can be checked directly. For the smooth branch the selected amount is $xs$. For the packet branch $s=nb$ the selected amount in step units has law $\operatorname{Bin}(n,x)$. First thinning with probability $q$ then $y$ is thinning with probability $qy$, and complementation replaces that probability by $1-qy$. This is the [known forward calculation](threefractions-protocol.md). The contraction proves uniqueness among **all** supported real-valued output laws. No continuity in $x$ is needed. For the noisy reference the target output is therefore automatically on the same lattice for these preparations.

If $d(K,H(K))\le\epsilon$, the distance to the ideal solution is at most $\epsilon/(1-q)\approx2.618\,\epsilon$. For $h$ consecutive comparisons with individual uniform residual bounds $\epsilon_j$ the initial error is at most

$$
 q^h+\sum_{j=0}^{h-1} q^j\epsilon_j.
$$

This comes from iterating the triangle inequality. At depth ten the unexamined term is 0.00813. No actual long train is required. Each comparison is a direct versus two-stage circuit on the inputs reached in the recursion. If using an imperfect reference, include the discrepancy between the measured indirect law and the mixture with the ideal reference. On exact packet inputs a reference total variation error $\eta$ costs at most $\eta$ in normalized distance by coupling, with the same downstream kernel on matching amounts. A small displacement of the downstream *input* alone has no such guarantee without regularity. The distance controls normalized mean error and other Lipschitz scores. A threshold event near an atom needs its own calibration.

### Finitely many settings

For a balanced target the three successive fractions are $1/2,1/(2q),q/2$. For 7/10 this particular choice of branch repeats after 30. In fact each fraction in $\mathbb Q(\sqrt5)$ has an eventually repeating list. Write $\phi=1/q$. With a fixed positive integer denominator $d$ the numerators are in $\mathbb Z+\phi\mathbb Z$, since the two maps multiply $x$ or $1-x$ by $\phi$ and $\phi^2=\phi+1$. The ordinary values remain bounded. Under the conjugation $\phi\mapsto-q$, the absolute value of the conjugate next fraction is at most $q(1+|x'|)$, also bounded along the orbit. Therefore both integer coefficients are bounded by inverting the two embeddings. A repeat is inevitable. This is the standard [Pisot number argument](threefractions-protocol.md), with no special role for this number in nature.

The [exact orbit file](threefractions-orbit.csv) uses integer arithmetic to choose the sides. A finite list of fractions still requires all reachable input sizes. With a packet reference at most $n$ positive inputs occur below $nb$. With a smooth reference the powers of $q$ can require indefinitely many input sizes, or a finite residual bound.

## Trying to break the comparison

The [linear system](threefractions-data.csv) solves simultaneously for every probability on the cycles through five units, including the held-out thirds and tenths. The [independent iteration](threefractions-iterate.csv) starts with always returning zero. After 60 updates both wave and packet errors are below $3\times10^{-13}$. The exact integer-support linear solve and reference formulas agree within $10^{-9}$. This numerical check works on discrete arrays. The uniqueness proof is what excludes fractional outputs.

[Distorted controls](threefractions-controls.csv) include a meter using $x^2/(x^2+(1-x)^2)$ and another routing a whole pulse with probability $x$. The latter gets every mean right. Neither solves the equations. A 1.4% admixture of the whole-pulse response on the balanced loop gives maximum normalized error 0.004375 and bound 0.00922.

A history tag can fool a direct comparison to a physical cascade. Let the two-unit direct balanced output have probabilities $(0.3,0.4,0.3)$ on zero, one and two. In the cascade give the downstream meter the original input tag. If two units arrive, pass both with probability $0.3/q^2$. If one arrives, pass it with probability $0.4/[2q(1-q)]$. Otherwise pass nothing. Both probabilities are feasible and the balanced histogram is imitated exactly. The fresh-device rule at the downstream setting can remain conventional. This invalidates the conditional reuse inference even with perfect conservation. It does not satisfy the independently formed mixture.

## Finite two-rate comparison

At two calibrated units with vacuum auxiliaries, compare the direct balanced path with the reference followed by $1/(2q)$. For both paths record the event that all two units arrive at the selected output. Conventional count probability 0.25 each way. A whole-pulse target with a conventional reference gives 0.5 directly and $q/2=0.309017$ indirectly. With independent rate bias bounds 0.01 per path, the worst separation between the two hypotheses for the direct-minus-indirect contrast is $g=0.5-q/2-0.04$.

Use **809 independent launches per path** and reject path equality at 78 or more excess direct events. The one-sided Hoeffding bound at the midpoint is $\exp(-809 g^2/4)$, below 1% for each error direction. [20,000 simulations](threefractions-trials.csv) per control at seed 82004 give 3 rejections for the adverse null and 19,981 for the adverse alternative. These are conditional on verified input purity, attenuation, reference accuracy and detector resolution. Budget calibration failures separately. Count every launch including losses and unresolved outcomes, assigning ambiguity against rejection. The conventional comparison uses two units of a specified optical mode. The compensated error and sample sizes do not automatically carry over to photon clicks.

For a full cycle with $J$ input-setting pairs, two independent empirical distributions per comparison and $N$ launches per distribution, the standard [Dvoretzky–Kiefer–Wolfowitz bound with Massart's constant](https://doi.org/10.1214/aop/1176990746) gives simultaneous normalized distance uncertainty at most $2\sqrt{\log(4J/\alpha)/(2N)}$ with failure probability at most $\alpha$, by a union bound. This assumes actual independent samples of the required indirect law. With $J=6$, $\alpha=0.01$ and a desired final uncertainty 0.05 from sampling alone, $N\ge 2\log(4J/\alpha)/[0.05(1-q)]^2$ per distribution, about 42,700. This is much more expensive than the single diagnostic.

Run `python3 LocalExchange/threefractions.py`. The proof extends a chosen reference to every tested fraction. A tree of many outputs needs the corresponding conditional law at each branch and independent descendant responses given their inputs to conclude multinomial allocation. This is a conditional derivation for a single occupied input. It supplies neither a theory of interacting fields nor a new prediction for the same calibrated optical apparatus. We still need to know whether the reference result survives finite precision.
