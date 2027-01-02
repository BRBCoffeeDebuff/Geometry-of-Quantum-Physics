# 82G · Two brightnesses and a common amount

[Index](README.md) · [Prior work and test design](brightpair-protocol.md) · [Program](brightpair.py) · [Data](brightpair-data.csv) · [Order](brightpair-order.csv) · [Power](brightpair-power.csv) · [Trials](brightpair-trials.csv) · [Replay](README.md#replay)

Try two brightness settings. Give a reader two independent energy measurements from the same setting and ask which setting was used. Does it help to see the two numbers separately? Could a smaller total ever be stronger evidence for the brighter source?

**If only the total matters and larger totals never weaken the evidence for brightness, there is a sharp consequence.** Suppose a bright reading also has the distribution of the sum of two independent dim readings and the bright preparation cannot produce a class of records impossible at the dim setting. Except for an always empty device, the reading must be a whole number of equal units. The number is Poisson distributed and its mean doubles.

There is no assumed sharp input, prescribed smallest amount, photon state or initial probability of an empty reading. The cost is the exact condition on *information about brightness*. It must hold even for rare events. The proof concerns calibrated readings. A counter that generates numerical labels can also pass.

![Two distinct sizes reverse the ranking of brightness, and a continuous comparison leaks the setting through the fraction in the first slot](brightpair.png)

## What to compare

Use identically calibrated nonnegative finite amounts, for example energy divided by a common angular frequency. Let $P$ be the dim law and $Q$ the bright one. Use independent repetitions given the setting. Require

1. **Addition.** $Q=P*P$. Two independent dim records add in law to one bright record. A passive mixer that changes two identical in-phase wave amplitudes to one larger amplitude and a blank motivates this experiment. The equality of total **distributions** is extra physics.
2. **Overlap.** $Q\ll P$. Every set of zero dim probability has zero bright probability. In particular two deterministic signals of different positive sizes do not qualify.
3. **Ordered information.** Writing $L=dQ/dP$, for some nondecreasing $H$ we have $L(x)L(y)=H(x+y)$ for $P\otimes P$ almost every pair. This is precisely a likelihood ratio test on the sum, with the same ordering for every choice of prior odds. Equal totals give equal evidence even when the partitions differ.

Then either $P=Q=\delta_0$ or for some $b,\lambda>0$,

$$
 P=\mathcal L(b\,{\rm Poisson}(\lambda)),\qquad
 Q=\mathcal L(b\,{\rm Poisson}(2\lambda)).
$$

The converse holds. In the nonempty case $L(kb)=e^{-\lambda}2^k$. Neither moments, a probability density, nor a continuous intensity family are required. For an equal split conditional on the sum of two independent identical records being $nb$, the first contains $b\,{\rm Bin}(n,1/2)$. This follows immediately by dividing the product of two Poisson probabilities by their sum probability. It does not by itself identify a physical path before measurement.

## Proof for arbitrary probability measures

**First, a real probability of zero.** Suppose there is positive mass above zero. The essential upper endpoint must be infinite. Otherwise adding two independent readings near a finite positive upper endpoint violates overlap. We claim $L$ is bounded away from zero $P$-almost surely. Choose a finite total $t$ where $H(t)>0$, which exists since the likelihood integrates to one. By Fubini choose a fixed $x>t$ with finite likelihood where the pair identity holds for almost all $y$. Then $L(x)L(y)\ge H(t)>0$, proving the claim.

Write $F(u)=P([0,u])$. By nonnegativity $Q([0,u])\le F(u)^2$, while the lower likelihood bound gives $Q([0,u])\ge c F(u)$ for some $c>0$. Hence every strictly positive $F(u)$ is at least $c$. At the lower endpoint there must be an atom, by right continuity. A positive lower endpoint is impossible because addition doubles it, in conflict with the lower likelihood bound. Thus $a=P(\{0\})>0$ and $L(0)=a$.

**Next, an order on sums of any length.** The pair identity with a zero in one slot gives $H(x)=aL(x)$ almost surely. Use that version to make $M=L/a$ nondecreasing on the support up to null sets. Since $P*P\ll P$ the identity becomes

$$
 M(x+y)=M(x)M(y)\qquad(P\otimes P)\text{-almost surely}.
$$

Every positive convolution power is absolutely continuous with respect to $P$ by induction. Thus the product rule iterates for independent samples even though only two readings were compared. On positive amounts $M\ge2$ almost surely, since the two disjoint cases with exactly one blank contribute $2aP$ to $Q$ on that set.

**There is a gap.** If positive amounts arbitrarily close to zero had positive probability, fix $z>0$ with $M(z)<\infty$. For any $k$ there is positive probability that all $k$ independent samples belong to $(0,z/k)$. Their sum is below $z$ but has $M\ge 2^k$. This contradicts monotonicity. Write $b>0$ for the lower endpoint of the positive support.

**All elementary amounts coincide.** On $[b,2b)$ a sum can be positive only through one blank. Hence $M=2$ there almost surely, on a set of positive probability. On the entire set where $M=2$ the amount must be a single constant almost surely. Otherwise take two separated positive-probability bands there, the smaller at most $u$ and the larger at least $v>u$. Choose $k$ with $(k+1)u<kv$. The smaller total from $k+1$ low readings has evidence $2^{k+1}$ and the larger total from $k$ high readings has evidence $2^k$. Both use the same function $M$ on their sums. This reverses the order. The constant must therefore be $b$, with positive probability.

**No missing continuum.** Inductively suppose the only positive support below $nb$ consists of multiples of $b$. To land in $(nb,(n+1)b)$ with two positive summands requires two values below $nb$, which cannot do so. The one-blank terms would force $M=2$ on any mass in this gap. Only $b$ can have that value. The induction starts with $[b,2b)$ as just proved. Conversely each $kb$ occurs by convolution and overlap, with $M(kb)=2^k$.

Finally put $p_k=P(\{kb\})$. Then for $k\ge2$,

$$
 a(2^k-2)p_k=\sum_{j=1}^{k-1}p_jp_{k-j}.
$$

Setting $\lambda=p_1/a$ gives $p_k=a\lambda^k/k!$ by the binomial identity and induction. Normalization gives $a=e^{-\lambda}$. This proves the result. The argument uses the standard idea of comparing the ordering of many copies, with the two-reading and doubling assumptions supplying the extension to many copies. [Prior work and limits](brightpair-protocol.md).

## Removing assumptions

* **Keep addition and order for single readings only.** A unit-mean exponential dim reading and a shape-two, unit-scale gamma bright reading have $L(x)=x$. This increases with the amount. But $xy$ is not a function of $x+y$. Conditional on the sum, the fraction in the first slot is uniform for dim and has density $6u(1-u)$ for bright. The probability outside $[1/4,3/4]$ falls from 1/2 to 5/16.
* **Remove order.** Add independent Poisson numbers of pieces of sizes 1 and $\sqrt2$ with unit mean counts in the dim setting. Double both rates for bright. Every total identifies the two multiplicities, so the pair likelihood depends only on the total. But four small pieces weigh less than three large ones and give twice the evidence relative to the same baseline. The [table](brightpair-order.csv) shows the reversal. No single step works.
* **Remove addition.** Exponential laws with rates one and one half have increasing pair likelihood depending only on the sum, and the mean doubles. They do not meet the convolution condition.
* **Remove overlap.** A noiseless classical wave with levels one and two can be classified perfectly by pair total and has no common likelihood ratio on the dim law. Allowing perfect separation would trivialize the test.
* The result predicts an unbounded ladder in the model. An instrument with hard saturation cannot meet all premises exactly, however well a finite range agrees.

## A test that does not condition away the difference

Exact matching of real totals is generally impossible. In particular merely comparing fractions inside a wide total bin could confuse a brightness-dependent distribution of totals with a failure of sufficiency. The following **one-sided falsifier** uses an extra consequence of order. The choice of the band $[2,4]$ and orientation was made for this analytic alternative after the broad protocol and before the simulation. It is a design calculation.

In one set take one dim pair and one bright pair, independently, randomly ordering the settings. Keep all sets. Mark a comparison informative only when both totals lie in $[2,4]$, the higher pair has fraction outside $[1/4,3/4]$ and the lower pair has fraction inside. Count a plus if the **higher** pair is dim, minus otherwise. Under the ordered likelihood hypothesis, conditional on the unordered observations the probability of a plus is at most 1/2 because the two assignment weights are $H(\text{lower})$ and $H(\text{higher})$. The marking rule is label-blind. For $m$ informative sets use the upper tail of $\operatorname{Bin}(m,1/2)$ at the observed plus count. Reject at 1% or below. If none are informative there is no rejection. Report both counts and all uninformative or missing sets. Apply the rule only to label-blind missingness or use worst-case completion.

For the continuous alternative, the dim and bright totals are independent gamma variables of shapes two and four with scale one. Integrating the two ordered regions and multiplying by the independent fraction probabilities gives plus probability 0.017805 and minus probability 0.012721. The [exact count calculation](brightpair-power.csv) sums over random $m$. With 40,000 independent sets, power is 0.99976 for perfect readings. Rounding each amount to the nearest 0.01, use only measured total separations strictly above 0.02 to guarantee the true ordering. The other marks may be based on rounded values if the response given the true amounts is identical at both settings. Power is 0.99934 in this model, falling to 0.8104 at resolution 0.1. Independently calibrate the common gain and resolution, intensity ratio, source stability, pair independence, dead time and saturation. A setting-dependent readout can create the whole signal. A rejection targets ordered sufficiency, while a null at the stated sensitivity disfavors this particular gamma alternative. Addition requires its own experiment.

[Convolution checks](brightpair-data.csv) compare recursively combined rates with the direct Poisson formula and conditional division to better than $10^{-10}$ on the recorded levels. [Independent simulations](brightpair-trials.csv) use seed 82007 and one million sets per model. Run `python3 LocalExchange/brightpair.py`.

**Assessment.** Ordinary coherent-state optics gives Poisson counts immediately by expanding a coherent state in number states. A classical counter producing independent Poisson labels agrees. The inverse argument explains how a step can enter statistics without presupposing a sharp minimum input. It relocates the burden to a strong information condition and to calibration of deposited action. The optical origin of that condition and the value of $b$ are unresolved. Next remove the ordering and ask exactly what a meter could still hide.
