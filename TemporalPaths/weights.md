# 20 · What could an untouched detector tell us?

[Research record](README.md) · [Literature and frozen comparison](weights-protocol.md) · [Analysis code](weights.py)

Send a quarter of a wave's energy to detector 1. Choose how to divide the rest between detectors 2 and 3. Put that last switch far enough down the other two paths that it leaves the wave at detector 1 unchanged. Should its readings change?

The minimum model gets the total rate right. Detector 1 still wins a quarter of the time. Yet the *set of trials* on which it wins changes. Imagine a small lamp that turns on before the switch is set whenever hidden share 2 exceeds hidden share 3. Count trials where both the lamp lights and detector 1 wins. Swapping the other two gains changes this fraction from **16.94% to 8.06%**. A lamp indicating only that detector 1's own share is small would pass this test.

![Two winning regions of equal area with unequal overlap with the same marked half of the simplex](tags.png)

Each point inside the large triangle represents a possible division of the hidden shares. The dot marks the division of the wave's energy. Both orange shades together show where detector 1 wins. The dark orange part also lights the lamp. Moving the dot sideways keeps the orange triangle's base and height fixed while moving area across the dashed line.

**The lamp is hypothetical.** This is a restriction on what information a proposed detector can expose. No such signal has been seen or derived. An electronic simulation can display the lamp because it knows the random numbers. With an ordinary isolated detector, redistributing a wave elsewhere leaves all its local readings unchanged. The question matters for any attempt to turn the hidden adjustment into a clock.

## First earn the probabilities

A lossless network sends a unit preparation $\psi$ into complex output coordinates $g=M\psi$, where $M^\dagger M=I$. For a field, this expresses conservation of the norm in calibrated equal-flux modes. For a single photon it uses the usual one-excitation linear optics model. The network and couplings are inputs determined by separate transfer measurements. Geometry alone has not selected them.

Let $s_i=|g_i|^2$. The $s_i$ sum to one by the norm identity. Calling them energy fractions is classical. Interpreting them as individual event probabilities needs an argument. Assume at fixed $m\ge3$ that the following hold for all preparations of the output vector, including zero components.

1. Every trial has exactly one output. Thus the probabilities in **each** complete test sum to one. This is a substantive assumption about events.
2. An empty mode cannot win. An output's chance is unchanged by any manipulation of the rest at fixed local field and by the local phase origin. Hence it can be written $f_i(s_i)$ with $f_i(0)=0$. This requires the available settings to cover the whole unit sphere and equivalences to hold across them.

No equality of channel response functions is needed. Compare the complete distributions at two-mode splits $(x,1-x)$ using ports $i,k$ and $j,k$ with all others zero. The same $f_k(1-x)$ occurs, so $f_i(x)=f_j(x)=f(x)$. A third port is essential here. Compare $(x,y,1-x-y)$ with $(x+y,0,1-x-y)$. Then

$$
f(x)+f(y)=f(x+y),\quad x,y\ge0,\quad x+y\le1 .
$$

Nonnegativity gives monotonicity. Since $f(1)=1$, subdivision fixes $f$ on rationals, and rational bounds fix $f(x)=x$ everywhere. Thus $p_i=s_i$. This scalar form of the [standard additivity argument](weights-protocol.md) replaces a specified probability function with consistency across many complete experiments. It leaves the linear amplitude map, exhaustive single outcomes and invariances as physical premises. No spacetime shortcut appears.

**Removing assumptions.** With only two outputs $f(x)=x^2/[x^2+(1-x)^2]$ also works. A reversible, physically accessible embedding into three modes with the same untouched-port probability removes this freedom. Software relabeling adds no such physical test. With three or more outputs the alternative $p_i=s_i^2/\sum_j s_j^2$ keeps phase rotations and exhaustive outcomes, but a physical equal split of the .75 branch of $(.25,.75)$ changes the untouched port from .10 to $2/11$. Ordinary probability addition when labels are merged after a trial does not constrain what a newly built splitter will do. Dropping the empty-port condition allows, for example, a mixture of the squared rule and a uniform background.

### Analyzer and disturbance checks

[Computed cases](analyzers.csv) use no parameters fit to event rates.

* A binary rotation through $\pi/3$ of the input $(1,0)$ gives $1/4$ at port 1. A lossless split of port 2 leaves $1/4$ and divides $3/4$ equally. Ordinary optics uses the same squared projections.
* For three unit vectors $u_i$ at planar angles $0,2\pi/3,4\pi/3$, $\sum_i u_i u_i^\top=(3/2)I$. Use rows $\sqrt{2/3}\,u_i^\top$. An aligned input gives $(2/3,1/6,1/6)$. Choosing the closest endpoint instead gives 1 for the aligned port. The normalization of the three couplings is essential.
* Classical random preparation with known mixture probabilities gives $p_i=(M\rho M^\dagger)_{ii}$ by averaging, with $\rho=\sum_j r_j\psi_j\psi_j^\dagger$. It gives $1/3$ each for the trine on $I/2$. This step assumes ordinary mixture averaging. Equivalence of all ways to prepare a density matrix is a further question for a general hidden dynamics.
* A projection $P=|0\rangle\langle0|$ and a flip after that projection, $K=|1\rangle\langle0|$, have identical effects $K^\dagger K=P$. Complete either instrument with $I-P$ for the other outcome. For the tested state with population .7 in $|0\rangle$ both give first probability .7. The conditional repeat probabilities for that outcome are 1 and 0. The race selects a label and does not resolve this state-update ambiguity. The example assumes a surviving two-level system, as distinct from destructive photon absorption.

## What the race inherits

Assume positive shares $X_i$ summing to one with a single setting-independent joint law and winner $w=\arg\min X_i/p_i$. On the full positive gain simplex, the requirement $\Pr(w=i)=p_i$ forces the shares to be uniform. This is [Sassoli de Bianchi, §7.2](https://arxiv.org/pdf/2612.07917), including the dependent-length case. Given a reference channel, querying all gains gives the entire joint survival function of the ratios $X_j/X_i$ via thresholds $p_j/p_i$. At ties one may approach from both sides. The smooth probability law makes the two limits agree. The unit sum recovers the shares from the ratios. This identification depends on a continuum of settings and gain independence. We use it as prior work.

It follows that imposing the two consistency requirements above on this race already fixes the residual share measure. This is a conditional inference, with no derivation of an actual fluctuating medium. A common positive multiplier on *unnormalized* lengths remains invisible to every winner. Thus these tests cannot fix an elapsed time or amount of action.

## Exactly which extra readings can coexist with unchanged local statistics?

Take $m\ge3$, uniform simplex shares and a standard Borel tag $Z$ with a common joint law with $X$ fixed before the gains are chosen. The tag may include noise. It may be read only when a channel wins. The observable for channel $i$ is the subprobability

$$
L_i(B;p)=\Pr\{w(p)=i,\ Z\in B\}
$$

per launch, for every measurable set $B$. Impose invariance of this entire sublaw under **all** changes of the positive gains that keep $p_i$ fixed, for **every** value of $p_i$. A single fixed value such as .25 does not suffice for the converse.

**One-port criterion.** This invariance holds if and only if the conditional law of $Z$ given all the shares depends on $X_i$ alone. Equivalently, given $X_i$, the tag is independent of the proportions in which the rest is divided.

**Proof.** Write

$$
Y_j=X_j/X_i\ (j\ne i),\quad r=\sum Y_j=(1-X_i)/X_i,\quad U=Y/r .
$$

Under uniform shares $U$ is uniform on the remaining simplex, independent of $X_i$. This follows by slicing the simplex at fixed $X_i$, whose cross-section scales by $(1-X_i)^{m-2}$ in volume. If the tag law only uses $X_i$, then $U$ remains uniform given $X_i,Z$. Requiring $Y_j>p_j/p_i$ clips a total fraction $\sum_{j\ne i}p_j/(p_i r)$ from the available simplex coordinates. Translation and rescaling give conditional win probability

$$
\left(1-\frac{1-p_i}{p_i r}\right)_+^{m-2} .
$$

No division of the other gains remains.

Conversely, condition on $Z\in B$ of positive probability. Every positive threshold vector $a$ is realized by $p_i=1/(1+\sum a_j)$, $p_j=a_jp_i$. The conditional joint survival $\Pr(Y_j>a_j\ \forall j\mid Z\in B)$ is $L_i(B;p)/\Pr(Z\in B)$. Under invariance it depends only on $\sum a_j$, extending to zero thresholds by limits. Boundaries are null even after conditioning since the original law is absolutely continuous. [McNeil & Nešlehová, Proposition 3.3 and Definition 3.1](https://arxiv.org/pdf/0908.3750) now give a uniform simplex direction $U$ independent of radius under that conditional law. Applied to every $B$, this factors the joint law of $(U,r,Z)$ as a uniform direction times the joint law of $(r,Z)$. Since $r$ determines $X_i$, this proves the criterion.

**Two-port consequence.** If the *same pre-existing tag* passes this test separately for two different ports, it must be independent of the entire vector $X$. Indeed for each event $B$ its conditional probability must equal both $h_i(X_i)$ and $h_j(X_j)$ almost surely. The two coordinates have positive joint density inside $u,v>0,\ u+v<1$. For almost every two values $u,u'$ their vertical sections overlap in a positive-length interval of $v$, so $h_i(u)=h_i(u')$ by Fubini. The common value is constant almost everywhere. This holds for every tag event. Independence suffices in return.

**Scope.** Two different local tags $Z_i=X_i$ and $Z_j=X_j$ are allowed separately. A setting-dependent timestamp is outside the premise. In particular on a win $R=X_i/p_i$ can be computed from the allowed local share and its gain. A common clock showing $R$ after the settings is not a pre-existing tag. The proof supplies no clock transducer.

**Finite settings cannot certify independence.** Any finite list of gain choices divides the simplex into cells with fixed winners for every choice. Within each positive-volume cell, color half its volume red, for example by a coordinate median. The red tag is deterministic given the shares and nonconstant. Every tested winner sees red exactly half the time. This counterexample prevents extrapolation from a finite successful scan.

## How large could the difference be?

Fix two gain lists $p,q$ with $p_i=q_i=a>0$, and let $d=\tfrac12\sum_j |p_j-q_j|$. For **any** tag event,

$$
|L_i(B;p)-L_i(B;q)|\le \frac{ad}{1+d}.
$$

To compare areas, draw the same mathematical point $X$ for both settings. This coupling is legitimate because the law of $(X,Z)$ is setting independent. It requires no repeatable laboratory access to the same hidden point. Winning both races means that each competitor clears the larger of its two thresholds. This is a single race against weights $\max(p_j,q_j)$ of total $1+d$. Its port-$i$ probability is $a/(1+d)$, the per-coordinate overlap in [Moulton & Jiang, Theorem II.1](https://arxiv.org/pdf/1809.04052). Each exclusive region therefore has mass $a-a/(1+d)$. Shared wins cancel, and any tag can select at most the whole of one exclusive region. Selecting that region attains equality for the chosen pair.

For three channels and $p=(a,b,c)$, $q=(a,c,b)$ with $b>c$, the fixed tag $X_2>X_3$ attains equality for every such swap. In a win at $p$ but not at $q$, $X_2>bX_1/a$ and $X_3\le bX_1/a$. The reverse region has opposite sign. Symmetry bisects common wins. Thus the rates are $a-a/[2(1+d)]$ and $a/[2(1+d)]$. A symmetric tag error of probability $e$ multiplies the difference by $1-2e$. For the own-share tag $X_1<h<a$, conditioning on $X_1=x$ and using the slice formula gives density $2(1-x/a)$ of wins on $0<x<a$, hence $a[1-(1-h/a)^2]$ in both settings.

| Fixed first gain .25 | Higher second gain | Lower second gain | Difference |
|---|---:|---:|---:|
| Rival tag, .65 vs .10 | .169355 | .080645 | .088710 |
| Same, 10% independent tag flips | .160484 | .089516 | .070968 |
| Own share below .10 | .160000 | .160000 | 0 |
| Rival tag, held-out .45 vs .30 | .141304 | .108696 | .032609 |
| Held-out with 10% flips | .138043 | .111957 | .026087 |

[All estimates and errors](tags.csv) · [Protocol](weights-protocol.md) · [Code](weights.py)

Polygon clipping using the two win inequalities and the tag boundary agrees with these formulas within $5.6\times10^{-17}$. Separate Monte Carlo sampling by sorted uniform cuts used the three frozen sample sizes and seed 200019. The largest absolute deviation was .317 of its simultaneous Hoeffding radius or less, with final radius .002058. For the main pair the final simulated rates were .169976 and .080390. These are synthetic checks of areas and sampling uncertainty. No physical response rates were measured.

## Instrument decision

A feasible **analogue** draws three shares in a controller, latches the tag before randomizing the gain setting and logs every trial. A comparator returns the winning channel, and a separate recorder counts joint events. Calibrate randomization, the joint share distribution, missed records, tag-flip rate, comparator resolution and thresholds independently. Test electrical cross-talk with the comparator bypassed. This tests the programmed mechanism only. The earlier finite-speed rotor does not supply the exact argmin readout.

For a **physical** test one would need a proposed noninvasive tag already present in the apparatus. Fix the source and mode 1, apply a passive unitary only to modes 2 and 3, and use unchanged local readout. Ordinary wave propagation leaves field 1 unchanged. In quantum theory even an initially correlated tag and mode 1 keep the same joint reduced state because tracing out the other modes removes their unitary. Include all missed, multiple and time records without selecting on the other modes. A shift would first call for investigation of leakage, scattering back to the source, changed efficiencies, gating or tag disturbance. The construction has no separated-setting or Bell claim.

For illustration use the two noisy swap contrasts above. At 300,000 independent launches **per setting**, a union bound over four event rates gives simultaneous 99% difference error at most $\sqrt{2\log(800)/300000}<.00668$. With independently guaranteed absolute systematic error at most .005 per contrast, reject a specified prediction only for a deviation above .01168. The smallest noisy gap .026087 exceeds twice this allowance. Include uncertainty in the calibration guarantee separately. A null within this resolution would challenge the proposed rival-share tag with the stated fidelity and race. It leaves untagged races intact. With no transducer or validated cross-talk bound, there is no justified fundamental experiment yet.

**Decision.** Keep squared probabilities as a conditional consequence of exhaustive records and untouched-port consistency. The gain-independent minimum adds a hidden sample and a rule for using it. The tag test makes that addition vulnerable to evidence if a readout becomes available. It gives no reduction in the assumptions for ordinary outcome rates, no stable record and no fixed action spacing.
